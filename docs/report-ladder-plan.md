# Plan: ladder logic in report section 4.1

Approved by the user on 2026-12-30. Carried out the same day: text and figures are in the .docx, the user's reading is still open; progress is ticked in `technical-report.md` (section "Tasks").

## Context

The professor's description (`docs/project-description.md`) asks for "Zhvillimi i logjikes se sistemit ne Ladder Diagram" and for Ladder Diagram screenshots. The report shows ladder only for the filler (Figura 4, 5) and the blow moulder (Figura 6). Section 4.1 gets two new parts: what all five programs share, and in more depth what is unique in each. All screenshots are taken and checked (2026-12-30).

## Structure

4.1 keeps its intro, Tabela 10, the alarm-count paragraph and the five machine cycles. After them come two subsections; 4.2-4.5 keep their numbers.

- **4.1.1 Pjesët e përbashkëta të programeve**
- **4.1.2 Pjesët e veçanta të secilës makinë**

Every part is one paragraph with the same order: what it does, how the rungs do it, why it is built that way. Then its figure.

## 4.1.1 Common parts (example: the filler)

Opening, 2-3 sentences: the five programs use the same building blocks; the filler is the example because its program is the shortest. The existing sentence that the rung comments are left out of the figures moves here.

| # | Part | Content | Why built that way | Rungs shown | Figure |
| --- | --- | --- | --- | --- | --- |
| 1 | Commands | `Cmd` 1 / 2 / 3 is compared (`EQ`) and gives `Start_Cmd`, `Stop_Cmd`, `Reset_Cmd`; then `MOVE` writes 0 into `Cmd` | Each click acts once. The clearing rung must stand below the three that read `Cmd` | filler 5-8 | 4 (new) |
| 2 | Watchdog | `Hb_Changed` = heartbeat differs from the last scan (XOR); no change for 3 s sets `Alm_CommLost`; Reset only when the heartbeat runs again; `Master_Enable` = `E_Stop_OK` AND NOT `Alm_CommLost` | A frozen TRUE looks healthy, only a changing bit proves the link. Refer to 3.3 | filler 9-13 | 5 (new) |
| 3 | `Outfeed_Full` filter | `TON` 2 s on the sensor, `TON` 3 s on NOT sensor, seal-in between them | Passing bottles must not switch the signal. 3.4 gives the times, here only the rungs | labeler 17-19 | 6 (new) |
| 4 | Stop latch | Existing text, shortened | Command lasts one scan, the stop waits for a safe point | filler 25 | 7 (old 4) |
| 5 | Transitions | `Seq_Enable` + step bit + condition -> `MOVE` the new number into `Step`. 10 -> 20: jobs done, bottles present, room at the outfeed. 20 -> 10: `S8` edge, belt moved one station | NOT `Stop_Request` in both: a requested stop goes to step 0 instead, so only one transition fires per scan | filler 38, 41 | 8 (new) |
| 6 | Alarms | INDEX longer than 5 s: `TON` -> SET `Alm_IndexJam`; RESET needs `Reset_Cmd` AND NOT `Jam_Timer.Q`. Warning: outfeed blocked for 2 min, the machine is not stopped | Latched, or the operator would never see a short fault | filler 69, 70, 73 | 9 (new) |
| 7 | FAULT | Existing text: alarm -> `MOVE` 900 into `Step`, last rung | The last writer wins, so the fault has priority | filler 75 | 10 (old 5) |

**Differences between the machines the text must respect** (checked in all five `main.ld`):

- Commands: blow moulder, labeler and packer also have `Cmd` 4 (reset of the counter).
- Filter: same 2 s / 3 s in four machines; not in the syrup room, which has no conveyor.
- Stop latch and FAULT: blow moulder and packer have two sequencers. The latch waits until both are idle, and FAULT writes 900 into both step variables.
- FAULT: the filler reads its two alarms directly; the other four first collect them in `No_Fault`.
- Alarm reset: do not write "every RESET rung checks the cause". Four blow moulder alarms and the packer's `Alm_AirflowLost` use `Reset_Cmd` alone.
- Alarms: some warnings follow their cause directly and are not latched (e.g. `Alm_LowSyrup`, `Alm_LabelEmpty`, `Alm_FilmEmpty`).

## 4.1.2 Unique parts (in line order)

Opening, 1-2 sentences: the rest of each program follows from its process.

| Machine | Content | Why built that way | Rungs shown | Figure |
| --- | --- | --- | --- | --- |
| Blow moulder | P controller: the three existing paragraphs, only the figure number changes | Already in the text (LIMIT before MUL, MUL before DIV) | already in the report | 11 (old 6) |
| Syrup room | `ADD`: `BufferMin` + `AvailBand`; two `GE`; seal-in: `Product_Available` on at 120 L, off below 100 L (default values) | With one limit, a level around it would switch the filler's permission on and off. No `Master_Enable`: the drink in the buffer stays good in a fault or E-stop | syrup 24-25 | 12 (new) |
| Filler | 1-2 sentences, no figure: three stations work at once, `Jobs_Done` joins them, the belt moves only when all are done | An empty station counts as done, so the machine also runs partly filled | - | - |
| Labeler | `Req_Feed` in step WRAP or by hand, only with `Bell_Down` AND `Glue_Ready`; `Mark_Edge` moves the step from 22 to 24 and the feed stops | Length is measured by the printed mark, not by time, so it does not depend on the web speed. The interlocks stand after the OR, so they also hold in Manual | labeler 66, 21, 41 | 13 (new) |
| Packer | `CTUD`: `Oven_Entry` counts up, `Oven_Exit` down -> `PacksInOven`; `GT` 0 -> `Packs_Inside`, which keeps the oven conveyor running; reset only after an oven jam | The PLC cannot see into the oven; without the count, packs could stop in the heat | packer 43-45 | 14 (new) |

## Figures

Sources in `images/result/`; crops go to `images/`. Same style as `images/figure-11-blowmoulder-p-controller.png`: only the rungs, comment bars cut out, a thin grey band between rungs. Existing scale is 7 812 EMU per pixel, at most the text width (5 943 600 EMU); height at most about 12 cm.

| New no. | Source | Crop file | Layout |
| --- | --- | --- | --- |
| 4 | `editor-filler-commands.png` | `ladder-filler-commands.png` | 2 x 2: Start, Stop / Reset, clear |
| 5 | `editor-filler-watchdog.png` | `ladder-filler-watchdog.png` | 5 rungs stacked |
| 6 | `editor-labeler-outfeed-filter.png` | `ladder-outfeed-filter.png` | 3 rungs stacked |
| 8 | `editor-filler-transition.png` | `ladder-filler-transitions.png` | 10 -> 20 above 20 -> 10 |
| 9 | `editor-filler-alarm.png` | `ladder-filler-alarm.png` | SET, RESET, warning |
| 12 | `editor-syrup-product-available.png` | `ladder-syrup-product-available.png` | 2 rungs stacked |
| 13 | `editor-labeler-feed.png`, `-outfeed-filter.png` (`Mark_Edge` rung), `-mark.png` | `ladder-labeler-feed.png` | feed, mark edge, transition |
| 14 | `editor-packer-oven-counter.png` | `ladder-packer-oven-counter.png` | 3 rungs stacked |

**Renumbering, in one pass** (captions, text, list of figures): 4 -> 7, 5 -> 10, 6 -> 11, and 7-12 -> 15-20. Figura 1-3 and B1-B4 stay. Ranges in Tabela 13: "Figura 4–6" -> "Figura 4–14", "Figura 7–9" -> "Figura 15–17", "Figura 10–12" -> "Figura 18–20". Tabela 14, the Stop row: Figura 4 -> Figura 7.

## Correction in 3.4

The report says the transition rungs compare `Step` with `EQ`. In the programs, separate decode rungs do that and the transitions use the resulting step bit; the new Figura 8 would contradict the text.

- Old: "Rreshtat e kalimit e krahasojnë Step me një vlerë (EQ) dhe, kur kushti i kalimit plotësohet, shkruajnë në të numrin e hapit të ri (MOVE)."
- Proposed: "Para rreshtave të kalimit, Step krahasohet me numrin e secilit hap (EQ) dhe rezultati ruhet në një bit, p.sh. Step_Index për hapin 20. Rreshtat e kalimit e përdorin këtë bit bashkë me kushtin e kalimit dhe, kur të dy plotësohen, e shkruajnë në Step numrin e hapit të ri (MOVE)."

## Writing rules

- Albanian, plain words; explain a term where it first appears; tag names only when they are visible in the figure.
- Refer to 3.3 and 3.4 instead of repeating them. No citations (own work).
- Report conventions: figure caption below the figure; new figure references red until the final clean-up.
- Expected length: about 5 pages more, over half of it figures.

## Work steps

1. Draft 4.1.1 in Albanian in the chat -> user approves.
2. Draft 4.1.2 and the 3.4 sentence -> user approves.
3. Crop the eight figures -> user looks at them.
4. Back up the .docx, then insert text and figures. Word and TextMaker closed. A "heading 3" style does not exist in the file yet and must be added (based on heading 2).
5. Renumber the figures; add the new entries to the list of figures and 4.1.1 / 4.1.2 to the contents.
6. Update `technical-report.md`. Then the remaining report tasks: terms (done 2026-12-31, technical terms now in English), markings (removed 2026-12-31), page numbers (rewritten 2026-12-31, comparison with a TextMaker PDF open), final PDF (open).

## Verification

- Every rung statement compared with `main.ld` again after the text is final.
- Script over the .docx: captions 1-20 in order, no gap or duplicate; every "Figura N" in the text points to the right caption; image and bookmark ids unique.
- Convert to PDF with LibreOffice and look at every changed page: figures readable, caption on the same page as its figure.
- User opens the file in Word or TextMaker and reads 4.1 once in full.
