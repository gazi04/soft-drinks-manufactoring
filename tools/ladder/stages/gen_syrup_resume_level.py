"""Syrup room change (2026-11-28): resume a dosed batch only when the tank really has liquid.

Rung 43 (5 -> 30) gets NOT Tank_Empty; rung 54 resets Batch_Dosed also in WAIT_DEMAND when the tank is
empty. Both rungs are replaced in place (same position, new ids). Without --write the result goes to
the temp folder (dry run); with --write into plcs/syrup/pous/programs/main.ld (Editor closed).

    python3 tools/ladder/stages/gen_syrup_resume_level.py [--write]
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bm_ladder as L  # noqa: E402

SY = L.ROOT / "plcs/syrup/pous/programs/main.ld"
RESUME, FORGET = 43, 54

head, body = L.split(SY)
rungs = body["rungs"]
assert rungs[RESUME]["comment"].startswith("Transition 5 -> 30"), rungs[RESUME]["comment"][:40]
assert rungs[FORGET]["comment"].startswith("Batch_Dosed (R)"), rungs[FORGET]["comment"][:40]

B = L.Builder(head, body)
r43 = B.series(
    "Transition 5 -> 30: a dosed batch is in the tank (Batch_Dosed AND NOT Tank_Empty), resume at MIX: re-mix, "
    "re-cool, re-carbonate, never dose water into it again. NOT Tank_Empty: the level sensor has the last word, "
    "an empty tank is never resumed (rung 54 then forgets Batch_Dosed). NOT Stop_Request: a requested stop goes "
    "to IDLE instead (Stop at a safe point), so at most one transition fires per scan",
    ["Seq_Enable", "!Stop_Request", "Step_Wait", "Batch_Dosed", "!Tank_Empty"],
    ("move", [("30", "Step")]))
r54 = B.rung(
    "Batch_Dosed (R): mixing tank empty at the end of TRANSFER (whether the sequencer goes on to WAIT_DEMAND or "
    "a Stop ends here) or in WAIT_DEMAND: a dosed batch that is no longer in the tank (drained while stopped, "
    "or a new simulator run with an empty tank) is forgotten, so rung 44 doses a new one. Without it a Stop "
    "after the transfer would resume an empty tank at MIX",
    [["Step_Transfer"], ["Step_Wait"]], ["Tank_Empty"], ("coil", "Batch_Dosed", "reset"))
# B.check() demands unique ids in the whole program, but the syrup project already has 8 duplicate rail ids
# (Editor copies from 2026-11-12, compile and upload fine). So: names + ids of the two new rungs only, and
# none of their ids may exist in the program already.
old_rungs, B.old_rungs = B.old_rungs, []
B.check([r43, r54])
B.old_rungs = old_rungs
old_ids = {n["id"] for r in rungs for n in r["nodes"]} | {r["id"] for r in rungs}
new_ids = {n["id"] for r in (r43, r54) for n in r["nodes"]} | {r43["id"], r54["id"]}
assert not old_ids & new_ids, "new id already used"

new = list(rungs)
new[RESUME], new[FORGET] = r43, r54
text = L.join(B.head, new)
L.split_text(text)  # parses back

if "--write" in sys.argv:
    assert not L.editor_open(), "close the OpenPLC Editor first (it overwrites main.ld when it saves)"
    SY.write_text(text)
    print(f"written {SY}")
else:
    out = Path(tempfile.gettempdir()) / "main.ld.syrup_resume"
    out.write_text(text)
    print(f"dry run: {out}")
