"""Filler change (2026-11-29): manual interlocks for the door and the fill valve.

Found 2026-11-04 (HMI stage 7.3): in Manual, Man_Door (hold-to-run) let a second bottle into a loaded
entry pocket, and Man_Fill had no upper limit (811 ml seen). Auto was already safe and does not change.

- Rung 45 (Fill request): the Manual branch gets NOT Fill_Reached (rung 28: FillLevel >= FillSetpoint),
  so a bottle is filled by hand only up to the setpoint.
- Rung 49 (Door 1/2): Door_TP is also started in Manual, by the rising edge of Man_Door, and both branches
  sit behind NOT Entry_Load: one pulse = one bottle per press, never into a loaded pocket.
- Rung 50 (Door 2/2): Req_Door = Door_TP.Q only (the hold-to-run branch is gone). NOT Entry_Load can't go
  on a hold-to-run branch: rung 51 sets Entry_Load in the scan the door opens, so the door would close
  again after one scan. The TP keeps its 0.5 s pulse although its IN drops.

The three rungs are replaced in place (same position, new ids), the rung count stays 75. Without --write
the result goes to the temp folder (dry run); with --write into plcs/filler/pous/programs/main.ld
(Editor closed).

    python3 tools/ladder/stages/gen_filler_manual_interlocks.py [--write] [--plant <bug>]

--plant drops one interlock on purpose (fill | door) to show that the offline tests catch it.
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bm_ladder as L  # noqa: E402

FI = L.ROOT / "plcs/filler/pous/programs/main.ld"
FILL, DOOR_TP, DOOR = 45, 49, 50
plant = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None

head, body = L.split(FI)
rungs = body["rungs"]
assert len(rungs) == 75, len(rungs)
assert rungs[FILL]["comment"].startswith("Fill request = Auto branch"), rungs[FILL]["comment"][:40]
assert rungs[DOOR_TP]["comment"].startswith("Door 1/2"), rungs[DOOR_TP]["comment"][:40]
assert rungs[DOOR]["comment"].startswith("Door 2/2"), rungs[DOOR]["comment"][:40]
assert "Mode_Manual" in {n["data"].get("variable", {}).get("name") for n in rungs[DOOR]["nodes"]}, \
    "rung 50 has no Manual branch any more: the change is already in main.ld"

DECLS = {
    "(* HMI manual button (hold-to-run): entry door *)":
        "(* HMI manual button: entry door, one 0.5 s pulse (one bottle) per press, not into a loaded entry pocket (Entry_Load) *)",
    "(* HMI manual button (hold-to-run): fill valve, only with a bottle at S4 (interlock) *)":
        "(* HMI manual button (hold-to-run): fill valve, only with a bottle at S4 and up to FillSetpoint (interlocks) *)",
}
for old, new in DECLS.items():
    assert head.count(old) == 1, old
    head = head.replace(old, new)

B = L.Builder(head, body)
manual_fill = ["Mode_Manual", "Man_Fill", "!Jog_Block", "S4"] + ([] if plant == "fill" else ["!Fill_Reached"])
r45 = B.rung(
    "Fill request = Auto branch (WORK, bottle at S4, not full, product available) OR Manual branch (Man_Fill "
    "held, hold-to-run). INTERLOCKS in Manual: only with a bottle at S4 (otherwise product goes on the floor) "
    "and only up to the setpoint (NOT Fill_Reached, rung 28: FillLevel >= FillSetpoint), so a bottle can be "
    "topped up by hand but never overflows. No product in Auto = valve closed, machine waits (Starved). "
    "Manual branch also needs NOT Jog_Block (jog watchdog).",
    [["Mode_Auto", "Step_Work", "S4", "!Fill_Done", "Product_Available"], manual_fill],
    [], ("coil", "Req_Fill"))
r49 = B.rung(
    "Door 1/2: Door_TP gives one 0.5 s pulse = one bottle. Auto: at the start of INDEX (P = rising edge of "
    "Step_Index) if a bottle waits at S2. Manual: at the press of Man_Door (P = rising edge, so holding it "
    "longer lets no more bottles through; NOT Jog_Block = jog watchdog). INTERLOCK for both: only if the "
    "entry pocket is empty (NOT Entry_Load). The pulse length is fixed even if IN drops: rung 51 sets "
    "Entry_Load in the first scan of the pulse. A bottle arriving mid-INDEX waits for the next one.",
    [["Mode_Auto", "^Step_Index", "S2"], ["Mode_Manual", "^Man_Door", "!Jog_Block"]],
    [] if plant == "door" else ["!Entry_Load"], ("tp", "Door_TP", "T#500ms"))
r50 = B.series(
    "Door 2/2: door request = Door_TP pulse, in Auto and in Manual (rung 49). No hold-to-run branch: with "
    "it the door would stay open as long as Man_Door is held and let a second bottle into the pocket.",
    ["Door_TP.Q"], ("coil", "Req_Door"))

# B.check() demands unique ids in the whole program, but the filler project already has 64 duplicate ids
# (Editor copies, compile and upload fine). So: names + ids of the new rungs only, and none of their ids
# may exist in the program already.
new_rungs = [r45, r49, r50]
old_rungs, B.old_rungs = B.old_rungs, []
B.check(new_rungs)
B.old_rungs = old_rungs
old_ids = {n["id"] for r in rungs for n in r["nodes"]} | {r["id"] for r in rungs}
new_ids = {n["id"] for r in new_rungs for n in r["nodes"]} | {r["id"] for r in new_rungs}
assert not old_ids & new_ids, "new id already used"

new = list(rungs)
new[FILL], new[DOOR_TP], new[DOOR] = new_rungs
text = L.join(B.head, new)
L.split_text(text)  # parses back

if "--write" in sys.argv:
    assert plant is None, "never write a planted bug into the project"
    assert not L.editor_open(), "close the OpenPLC Editor first (it overwrites main.ld when it saves)"
    FI.write_text(text)
    print(f"written {FI}")
else:
    out = Path(tempfile.gettempdir()) / f"main.ld.filler_interlocks{'.' + plant if plant else ''}"
    out.write_text(text)
    print(f"dry run: {out}")
