# Technical report – working notes

Working notes for the final technical report that goes to Prof. Pajtim Vela (course *Programimi në PLC*, master's SKIA). This file keeps decisions, tasks and open questions about the report; the design itself stays in `docs/project-report.md`.

## Files

| File | What it is |
| --- | --- |
| `PLC_SKIA_Projekt_RaportiTeknik_26171024_GazmendHalili.docx` | The report itself (university template, Word). The deliverable. |
| `docs/project-report.md` | Design source of truth; the report's content comes from here. |
| `docs/project-description.md` | The professor's project description (original text): what the project must contain and the hand-in list. |
| `docs/report-ladder-plan.md` | Detailed plan for the ladder logic in 4.1 (common and unique parts, figures, renumbering), approved 2026-12-30. |
| `literature/` | All source PDFs (moved here 2026-12-04; keep out of git). |
| `literature/iec-61131-3.pdf` | IEC 61131-3:2003, 2nd edition (licensed copy, "no reproduction": cite, never attach or commit). |
| `literature/modbus-protocol-specification.pdf` | MODBUS Application Protocol Specification V1.1b3 (2012-04-26). |
| `literature/messaging-tcpip-implementation-guide.pdf` | MODBUS Messaging on TCP/IP Implementation Guide V1.0b (2006-10-24). |
| `literature/The-High-Performance-HMI-Overview-v2-01.pdf` | PAS white paper (Hollifield & Perez, 2012), not the ISA-101 standard. |
| `literature/Programmable Logic Controllers Fifth Edition.pdf` | Petruzella (2017), 5th ed. (copyrighted book: cite, never commit). Printed page = PDF page − 14 in chapter 1 (p. 2 = PDF 16, p. 6 = PDF 20). |
| `literature/industry-4.0-approach.pdf` | Kiangala & Wang (2019), *An Industry 4.0 approach to develop auto parameter configuration of a bottling process in a small to medium scale industry using PLC and SCADA*, Procedia Manufacturing 35, 725–730. Related work (A). |
| `literature/fluid-filling-mechanism-delta-plc.pdf` | Muralidharan et al. (2021), *An Automatic Fluid Filling Mechanism Using Delta PLC*, J. Phys.: Conf. Ser. 1937 012004, doi:10.1088/1742-6596/1937/1/012004. Related work (A). |
| `literature/automation-of-beverage-vending-machine.pdf` | Kumar, Rani & Anjali (2016), *Automation of Beverage Vending Machine using PLC and SCADA*, ABHIYANTRIKI (AIJET) 3(5). Related work (A). |
| `literature/OpenPLC_An_open_source_alternative_to_automation.pdf` | Alves, Buratto, de Souza & Rodrigues (2014), *OpenPLC: An open source alternative to automation*, IEEE GHTC. Related work (B). |
| `literature/securing-scada-app-using-openplc-end-to-end-encryption.pdf` | Alves, Morris & Yoo, *Securing SCADA Applications Using OpenPLC With End-To-End Encryption* (year / venue not yet read). Related work (B), optional: only for "OpenPLC follows IEC 61131-3, supports Modbus/TCP". |
| `literature/survey-on-the-virtual-commissioning-of-manufacturing-systems.pdf` | Lee & Park (2014), *Survey on the virtual commissioning of manufacturing systems*, JCDE 1(3), 213–222, doi:10.7315/JCDE.2014.021. Related work (C), core: "virtual plant + real controller". |
| `literature/A_digital_twin_emulator_of_a_modular_production_sy.pdf` | Mykoniatis & Harris (2021), *A digital twin emulator of a modular production system using a data-driven hybrid modeling and simulation approach*, J. Intelligent Manufacturing, doi:10.1007/s10845-020-01724-5. Related work (C). |
| `literature/virtual-prototyping-of-a-plc-based-using-dt.pdf` | Kampa & Michalski (2025), *Virtual prototyping and implementation of a PLC-based sorting line using digital twin simulation in FlexSim*, IJMMT XVII(2), doi:10.54684/ijmmt.2025.17.2.35. Related work (C): SIL / HIL terms. |

## Template structure

Cover page (filled: university, faculty, level, course, student, professor, ID, "Janar, Gjilan 2027", title), Table of Contents, Table of Figures, Tables, then:

1. Abstract – 150–250 words: aim, method, main results, conclusions
2. 1 Introduction – topic, goals and objectives, importance
3. 2 Literature review – existing literature, PLC methods, design / simulation from other sources
4. 3 Methodology – methods and steps, platforms and tools, why these were chosen
5. 4 Results – results of design / model / simulation: charts, diagrams, tables, schemes
6. 5 Discussion – analysis, comparison with initial expectations, problems met (was "4" in the template, renumbered)
7. 6 Conclusion – summary, goals vs achieved, future work (was "5")
8. References – APA style

Placeholder notes in the template are in Albanian, headings in English.

## Decisions

- 2026-12-02: **References**, APA 7, 10 sources, written into the .docx (Times New Roman 12 pt, hanging indent, titles in italics; template placeholders under "References" removed, example entry for Vela replaced by the real one):
  1. Autonomy Logic – OpenPLC documentation (web)
  2. Frangoteam – FUXA 1.3.5 documentation (web)
  3. Hollifield & Perez (2012) – PAS High Performance HMI white paper
  4. IEC 61131-3:2003, 2nd ed.
  5. Modbus Organization (2006) – TCP/IP implementation guide V1.0b
  6. Modbus Organization (2012) – application protocol specification V1.1b3
  7. Petruzella (2017) – *Programmable logic controllers*, 5th ed., McGraw-Hill Education (confirmed by the user)
  8. Pymodbus Developers – documentation, version 3.16.1 (from `simulator/uv.lock`)
  9. Textualize – Textual documentation, version 8.2.8 (from `simulator/uv.lock`)
  10. Vela (2026) – *Programimi në PLC: Ligjërata 1–12* (lectures); **replaced 2026-12-22** by the lectures actually cited: 2026a Ligjërata 1 (30.04.2026), 2026b Ligjërata 6 (26.11.2026), 2026c Ligjërata 9 (17.12.2026); the .docx gives the year only, because the date printed on lecture 1 (April) is before the course started in October
- 2026-12-02: **ISA-101 is not cited directly** (the standard is paid and was not read). The report says "following High Performance HMI principles (the basis of ISA-101)" and cites the PAS white paper.
- 2026-12-02: **Textual** is cited only where the report describes the simulator's control panel (Methodology), not in the Literature review.
- 2026-12-02: **Body text in Albanian** (user's decision).
- 2026-12-02: **Title:** "Automatizimi me PLC dhe mbikëqyrja SCADA e një linje prodhimi për pije të gazuara joalkoolike".
- 2026-12-02: **Headings stay in English** as in the template (Abstract, Introduction, Literature review, Methodology, Results, Discussion, Conclusion, References); the TOC entries "Abstrakti" / "Hyrje" come from the template and change to English when the TOC is updated.
- 2026-12-02: **No page limit.**
- 2026-12-02: **Maintenance counters are not shown on the HMI**; this is listed as a future improvement (`docs/project-report.md` sections 9.4 and 12), the report's Conclusion takes it from there.
- 2026-12-02: **Content map first**, before any section is written: per section the subsections, the content and its source in the repo, figures / tables, references.
- 2026-12-02: **Abstract is written last**, after all other sections are done.
- 2026-12-02: ~~Citations in drafts marked as unverified until the user checks them~~ – replaced by the 2026-12-03 rule below. (Found in the 1.1 draft: the PLC scan sentence cited Petruzella without a check.)
- 2026-12-03: **No citation until it is fully verified** (user's rule, stricter than "flag as unverified"): a citation goes into a draft only after the passage was found in the source and its page noted here.
- 2026-12-03: **Verified citations** (passage read in the PDF):
  - Petruzella, 2017, p. 2 (sec. 1.1): PLC = industrial-grade computer programmed to perform control functions; most widely used industrial process control technology; built for many I/O, extended temperatures, electrical noise, vibration and impact; a real-time system; first replaced relay logic, now also timing, counting, calculating, comparing, analog signals.
  - Petruzella, 2017, p. 6: the scan – the CPU reads the inputs, executes the program, updates all outputs, then diagnostics and communication; repeated continuously in run mode.
  - Vela, 2026 (1.1 paragraph 3, the project task: a real industry scenario from raw material to finished product, with its PLC program): confirmed by the user against the course material, 2026-12-03 (lecture / slide not recorded). **Citation removed 2026-12-22** (user decision): the task is not in lectures 1–9 or the syllabus; the sentence stays without a citation.
  - Vela lecture citations added 2026-12-22 (yellow, read in the slides): 3.4 self-holding (2026b p. 9) and MCR (2026c pp. 19, 21); 4.5 weekly topics (2026a pp. 6–7), jump (2026c p. 17), combinational / sequential learning outcome (2026a p. 3)
- 2026-12-03: **Technologies (OpenPLC, Docker, Python + pymodbus, Textual, FUXA, Modbus TCP) are described only in chapter 3**, not in 1.2 (user's decision).
- 2026-12-03: **Chapter 1 trimmed** (user's decision): no figure in 1.2 (the architecture with OpenPLC, Docker, Ladder, Modbus goes to chapter 3; the "Sistemi ka tri shtresa" paragraph shortened to two sentences), **1.5 Scope and limitations removed** (scope → 5 Discussion, limitations → 5 Discussion + 6 Conclusion), an **opening paragraph** under "1 Introduction" before 1.1 (a chapter never starts directly with a subchapter).
- 2026-12-03: **Readers may have no technical background; IMRaD builds the report step by step** (user's decision): the Introduction uses plain words, no internal names (C1–C3, %MW, Cmd, step numbers, tag names); a technical term is explained the first time it appears; the details come later (Methodology, Results).
- 2026-12-03: **Subchapter headings are in Albanian** (the user wrote 1.1–1.4 in the .docx: "1.1 Prodhimi i pijeve freskuese dhe automatizimi i tij" …); chapter headings stay in English.
- 2026-12-04: **Chapter 2 = related work** (user's decision): existing similar projects and studies, not PLC theory. The theory sources (Petruzella, IEC 61131-3, Modbus, PAS HMI) are cited in chapter 3 where the design uses them.
- 2026-12-04: **Literature set for chapter 2 is final, no more searching:** 8 related works in three groups (Files table): (A) beverage / bottling with PLC + SCADA – Kiangala & Wang 2019, Muralidharan et al. 2021, Kumar et al. 2016; (B) OpenPLC – Alves et al. 2014, Alves, Morris & Yoo (optional); (C) virtual commissioning / digital twin – Lee & Park 2014, Mykoniatis & Harris 2021, Kampa & Michalski 2025.
- 2026-12-04: **Dropped:** Vidya et al. 2021 (*Automatic Beverage Making Process (PLC & SCADA)*, IJERT) – its abstract copies Kumar et al. 2016 almost word for word; Pandey et al. 2025 (*Automated Bottle Filling and Capping Plant*, IJEPE) – DOI on the PDF is a placeholder (`10.70504/xxxx`), obscure journal, Arduino not PLC. Both PDFs removed from `literature/`.
- 2026-12-04: **Reading status:** the 8 related works have been read in full; the notes with pages are under "Literature notes". The other sources in `literature/` (IEC 61131-3, the two Modbus documents, the PAS HMI paper) belong to chapter 3 and are not read yet; Petruzella is read only where a passage is cited (user's decision: the book is not read in full).
- 2026-12-06 (**withdrawn 2026-12-13** by the user: the setup steps are not in the report): ~~**The report says how to set up FUXA from the GitHub repository**~~ (user's decision): `hmi/` is git-ignored and the Modbus plugin sits in the Docker volume `fuxa-plugins`, so a fresh clone opens an empty FUXA. Steps: install the `modbus-serial` plugin (editor → Settings → Plugins), import `docs/hmi/fuxa-project.json` (`curl -X POST … /api/project`), reload, check with `demo_check.py` (D4 for all five PLCs). Source: `docs/project-report.md` section 8.6. Where in the report: not decided yet (suggestion: 3.6 Sistemi SCADA, or a short "how to run the project" part in chapter 6 / an appendix).
- 2026-12-11: **The plain-language rule also holds in chapter 3** (user's decision, from 3.5): no internal names a reader cannot know (C1–C3 removed from 3.5); every term (model, physics, class, sensor / actuator, unit test, cycle, edge, time constant, file lock …) explained where it first appears, with a concrete example; numbered / bulleted lists allowed for steps and decisions (Word lists: added 2026-12-11 as numId 3 / 4; Word renumbered them when the user saved, since 2026-12-12 **bullet = numId 2** – check `numbering.xml` before adding list items).
- 2026-12-12: **Results ordered by result, not per machine** (user's decision, closes the content-map question): the five machines share one method, so per-machine sections would repeat; the order follows chapter 3 (programs → tests → line → SCADA → objectives); the line working as a whole is the main result and gets its own subchapter; differences between the machines go into one table in 4.1.
- 2026-12-12: **The course-topic table goes into 4.5 Arritja e objektivave**, not Discussion (user's decision): it is evidence that objective 6 of 1.3 was met; 4.5 maps all six objectives of 1.3 to where the report shows them. Discussion only comments on it (topics only mentioned, not used, and why).
- 2026-12-12 (**replaced 2026-12-30**, see the last entry): **No text on how the ladder was programmed beyond 3.4** (user): chapter 4 shows results only; the scripted rungs of the packer and blow moulder are not mentioned in 3.4 (user: ignore it).
- 2026-12-03 (**table part replaced 2026-12-23**, see next entry): **Captions follow the template:** figure and table captions below the object, template caption style, visible label in Albanian ("Figura", "Tabela"), Word SEQ fields "Figure" / "Table" so a Table of Figures can list them.
- 2026-12-23 (**figure part replaced 2027-01-01**: figure captions above the figure, APA 7, user's decision): **Table captions above the table, figure captions below the figure** (Prof. Vela, told to the user): all 14 table captions moved above their tables in the .docx, with "keep with next" so a caption stays on the page of its table. Caption style, numbering (SEQ fields) and figure captions unchanged. APA 7 itself puts figure captions above too; the professor's rule wins.
- 2026-12-30: **4.1 explains the ladder logic** (user's decision, replaces the one of 2026-12-12): 4.1.1 the parts all five programs share (commands, watchdog, `Outfeed_Full` filter, Stop latch, transitions, alarms, FAULT; the filler as example), 4.1.2 the unique part of each machine. Reason: the professor's project description asks for the ladder logic and its screenshots. Plan: `docs/report-ladder-plan.md`.
- 2026-12-31: **Words that are hard to translate into Albanian stay in English** (Prof. Vela, told to the user: "keep them in English"). The body text stays in Albanian. Term list agreed with the user and applied the same day, see "English terms (2026-12-31)".

## Literature notes (chapter 2, read in full 2026-12-04)

Pages are the journal's printed pages; the PDF page is given where it differs. These notes say where a passage is, but the passage still has to be checked again when the draft cites it.

**A1. Kiangala & Wang (2019)**, Procedia Manufacturing 35, 725–730, doi:10.1016/j.promfg.2019.06.015 (DOI printed on p. 725). Printed page = PDF page + 724. PDF page 1 has text layers on top of each other, so read the abstract in the PDF viewer.
- p. 726: the bottling process has four basic stages: feeding, filling, capping, packaging (wrap groups of bottles). A short review of earlier bottling automation: several bottles filled at once, VFD (variable-frequency drive) conveyor speed, PID filler, vision cap / level check, WAP remote monitoring.
- p. 726: aim = a Siemens S7-1200 program that reconfigures machine parameters and works towards a daily production target (Industry 4.0: decentralization, real-time data).
- p. 727: architecture = S7-1200 + ZENON SCADA over TCP/IP; the target is entered once a day and the parameters are generated by the PLC.
- p. 728: "doesn't focus in building any type of hardware". Hourly bottle counts come from a **random number generator inside the PLC** (not a plant model); the SCADA shows machine states and takes the daily target.
- p. 729–730: conclusion: production gets close to the target through automatic overtime; future work: remote monitoring over the internet.
- Contrast: one PLC, the logic is about **production planning (counts)**, not machine sequences or interlocks; no physical / simulated plant; no alarms or fault handling.

**A2. Muralidharan et al. (2021)**, J. Phys.: Conf. Ser. 1937, 012004, doi:10.1088/1742-6596/1937/1/012004. Printed page = PDF page − 1 (PDF page 1 is the IOP cover).
- p. 1 (abstract): a PLC system that fills water bottles automatically; a photoelectric sensor detects the bottle, the conveyor stops, the valve opens; **an analog timer sets the filling time**; for small-scale industry.
- p. 2: Delta DVP-SS PLC: 8 inputs, 6 outputs, 8000 steps, RS-232.
- p. 2–3: literature survey: earlier fillers with PLC, Arduino, Raspberry Pi; PLC + SCADA for monitoring; GRAFCET / GEMMA capping.
- p. 4: proposed system: conveyor, photoelectric sensor, analog timer, counter, solenoid valve; **auto / manual switch**.
- p. 5–6: results: fill volume set by time, found **by trial and error** (Table I: 50 ml = 3 s … 1000 ml = 68 s); working hardware model.
- p. 6 (conclusion): can be tested with other liquids such as soft drinks in the future.
- Contrast: one machine, open-loop filling by time (no level sensor), no SCADA, no alarms, tested only on the hardware model.

**A3. Kumar, Rani & Anjali (2016)**, ABHIYANTRIKI: An International Journal of Engineering & Technology 3(5), 78–84 (no DOI). Printed page = PDF page + 77.
- p. 78 (abstract): preparation, bottling and packaging of soft drinks with PLC + SCADA, aimed at small-scale industry.
- p. 79: PLC scan (read inputs, execute, write outputs); SCADA = supervisory level, not a full control system, on top of PLCs.
- p. 79: Allen-Bradley MicroLogix 1000 Analog (11 inputs / 8 outputs), RSLogix 500, RS-232.
- p. 80: process: the pump fills the water tank, valves dose water and concentrate **for a fixed time**, a stirrer mixes, the conveyor brings a bottle, a proximity sensor stops it, filling for a fixed time; the SCADA screen animates the process (Fig. 2).
- p. 81–84: ladder program (images only); p. 84 conclusion: SCADA can start / stop the plant from a distance; "helps in error detection".
- Contrast: one PLC for the whole plant, every dose timed (no level / ratio control), no packaging logic shown, no fault scenarios or alarms described. The paper names different drinks in different places (abstract: Fanta and Maaza; p. 78: orange and mango; p. 80: cold coffee and ice tea), so it is not cited for details.

**B1. Alves, Buratto, de Souza & Rodrigues (2014)**, *OpenPLC: An open source alternative to automation*, IEEE Global Humanitarian Technology Conference (GHTC 2014), pp. 585–589. Printed page = PDF page + 584. (The DOI is not printed in the PDF; look it up on IEEE Xplore before using it in References.)
- p. 585: industrial controllers are expensive and closed source; knowledge and cost are the barriers in less developed countries; OpenPLC is fully open source and open hardware.
- p. 585: the PLC loop: the logic is processed in an infinite loop, one cycle = scan time; digital / analog inputs and outputs.
- p. 586: the PLC must be real time; ladder logic is the most widely used language and follows IEC 61131-3; scan = read inputs, process rungs, write outputs.
- p. 587–588: IEC 61131-3 defines five languages (FBD, LD, ST, IL, SFC); the OpenPLC Ladder Editor is based on LDmicro; Modbus-TCP (FC01, 02, 03, 05, 15).
- p. 589: test: an elevator model run by a Siemens S7-200 and by OpenPLC with the same ladder logic; both showed the **same bug** and, after the fix, the same behaviour; Modbus-TCP tested with SCADA software from different vendors.
- Note: the 2014 OpenPLC is a hardware prototype (ATmega2560); the project uses the later OpenPLC Runtime v4 software. Cite only for "open source, standard-based, behaves like a commercial PLC, Modbus-TCP".

**B2. Alves, Morris & Yoo (2017)**, *Securing SCADA Applications Using OpenPLC With End-To-End Encryption*, ICSS 2017, December 5, 2017, Orlando, FL, USA, ACM, doi:10.1145/3174776.3174777. PDF pages 1–6 (no printed page numbers). (The PDF gives only "ICSS 2017"; look up the full proceedings name through the DOI before References.)
- PDF p. 1–2: OpenPLC has a development environment, supports Modbus/TCP and DNP3, comes with the ScadaBR HMI editor, and was built following IEC 61131-3 ("compatible with other PLCs that are compliant to the same standard").
- PDF p. 2: OpenPLC runs on Raspberry Pi, Arduino, ESP8266 …
- PDF p. 3: software: webserver for upload, MatIEC compiles the program into C, Network Layer (Modbus/TCP, DNP3), input / output image tables.
- PDF p. 5: lab: 3 physical models, each with its own OpenPLC, ladder logic, a ScadaBR HMI; **Modbus is unencrypted**: register values in clear text; injected commands changed setpoints and locked the pump in Manual.
- Use: one sentence on OpenPLC + Modbus/TCP + IEC 61131-3; optionally a remark (chapter 5) that Modbus/TCP has no security, which the project accepts on a closed local network.

**B3. OpenPLC versions (web, read 2026-12-05)** – for the version paragraph of 2.2; not yet in References.
- https://github.com/thiagoralves/OpenPLC_v3 – README: "This project has reached End of Life and is no longer maintained." / "It has been replaced by OpenPLC Runtime v4"; page: "This repository was archived by the owner on Apr 4, 2026. It is now read-only." No author name on the page (owner account "thiagoralves").
- https://github.com/Autonomy-Logic/openplc-runtime – README: "OpenPLC Runtime v4 is a headless industrial Programmable Logic Controller (PLC) runtime that can run IEC 61131-3 programs on standard computing hardware."; "developed and maintained by Autonomy Logic"; Docker "(Recommended)" `ghcr.io/autonomy-logic/openplc-runtime:latest`; Editor v4 = separate "desktop application" (github.com/Autonomy-Logic/openplc-editor); lists v3 as "Previous version". Modbus TCP not stated in this README.
- The existing reference "Autonomy Logic (n.d.) OpenPLC documentation" (edge.autonomylogic.com) describes the cloud platform Autonomy Edge, not Runtime v4 – do not use it for the v4 facts.

**C1. Lee & Park (2014)**, *Survey on the virtual commissioning of manufacturing systems*, Journal of Computational Design and Engineering 1(3), 213–222, doi:10.7315/JCDE.2014.021. Printed page = PDF page + 212.
- p. 213 (abstract): **real commissioning = real plant + real controller; virtual commissioning = virtual plant model + real controller**; benefit: less debugging during real commissioning; cost: building the plant model takes time and effort.
- p. 213: virtual commissioning needs the virtual plant to be described **at the level of sensors and actuators**; finds design flaws and operational faults before the real plant exists.
- p. 214: a study they cite (Koo et al. 2011) reports **real commissioning time reduced by 75%** (secondary source: cite it as "reported in Lee & Park").
- p. 214: four configurations: real (real plant + real controller), virtual / hardware-in-the-loop (virtual plant + real controller), reality-in-the-loop (real plant + virtual controller), constructive (virtual plant + virtual controller); virtual commissioning used to be limited to small cells, but now reaches whole lines.
- p. 214–215: most automated manufacturing systems are controlled by a PLC; scan cycle; ladder diagram.
- p. 218–219: logical device model; the PLC triggers virtual devices through output symbols and reads the status through input symbols (**I/O mapping**, Fig. 9).
- p. 219: conclusion: connect a virtual plant to a real controller to find program errors before real commissioning; modeling at sensor / actuator level is hard for control engineers.

**C2. Mykoniatis & Harris (2021)**, *A digital twin emulator of a modular production system using a data-driven hybrid modeling and simulation approach*, Journal of Intelligent Manufacturing, doi:10.1007/s10845-020-01724-5. **No volume or page numbers printed in the PDF** (online-first copy): look them up through the DOI before References; until then cite by PDF page or section.
- PDF p. 1–2 (Introduction): PLC code is hard to verify as it grows; testing on real equipment by trial and error can damage equipment or harm people; virtual commissioning lets engineers test PLC code before the equipment is installed.
- PDF p. 3 (Virtual commissioning): virtual commissioning can save up to 75% of the time (Zäh et al. 2006, secondary); three configurations: **HIL = real PLCs linked to a plant emulator**, RIL, **SIL = PLCs and plant both in a virtual environment**; both HIL and SIL reduce commissioning time and errors and the risk to equipment and people.
- PDF p. 4: Festo MPS with three Rockwell PLCs (distribution, testing, sorting): **one PLC per station**, as in this project.
- PDF p. 6: the emulator writes the PLC inputs (input cards inhibited so the simulation can write them) and reads the PLC outputs; each station is a state chart.
- PDF p. 8: synchronization every **100 ms** (`PLC_sync`): write inputs → run the PLC code → read outputs.
- PDF p. 9–10: validated with a two-sample t-test against the real MPS (no significant difference).
- Citing (checked 2026-12-05): the PDF is the online-first copy, 14 pages without numbers, so the page of the issue (1899–1911) cannot be matched; cite the section heading instead: "Introduction" (trial and error on real equipment can damage equipment / harm people; DTE usable for HIL with the real PLCs and for SIL), "Virtual commissioning" (VC = virtual plant model + virtual control system; HIL / RIL / SIL; up to 75% time saving, secondary; HIL and SIL reduce time, errors and risk), "Methodology of digital twin emulator" (Festo MPS, Rockwell PLCs, three stations: distribution, testing, sorting), "Hybrid simulation modeling approach" (input cards inhibited, simulation writes the inputs, reads the outputs), "Communication and time synchronization between the PLCs and the DTE" (PLC_sync every 100 ms per PLC), "Experimentation and results" (two-sample t-tests, p > 0.05, no statistical difference, DTE valid). Abstract: digital twin = "a dynamic, virtual representation of a corresponding physical system".
- Note: the terms do not agree. Lee & Park call "virtual plant + real controller" virtual commissioning; Mykoniatis & Harris define virtual commissioning more broadly and call it HIL when real PLCs are used. Chapter 2 should name both definitions.

**C3. Kampa & Michalski (2025)**, *Virtual prototyping and implementation of a PLC-based sorting line using digital twin simulation in FlexSim*, International Journal of Modern Manufacturing Technologies XVII(2), 35–40, doi:10.54684/ijmmt.2025.17.2.35. Printed page = PDF page + 34.
- p. 36: **SIL = virtual PLC (Siemens PLCSim Advanced) + simulation model, everything in software, no hardware needed**; early detection of logic errors, testing in different operating scenarios. HIL = a real S7-1200 PLC against the simulated process.
- p. 37: Fig. 2: SIL / HIL / digital twin diagrams.
- p. 38: virtual and simulation computers communicate over TCP/IP; this is "virtual prototyping or virtual commissioning".
- p. 38–39: **the virtual prototype sorted 100% correctly, the physical prototype first had problems (colour sensor calibration) and reached 91.6%** after changes, so simulation does not catch every real-world problem (supports 1.4 and the Discussion).
- p. 39: conclusion: SIL and HIL allow testing the control logic, including the response to emergencies, without risk to a live production system.

**Where the project fits (for the closing paragraph, to be agreed):** by Kampa & Michalski's and Mykoniatis & Harris's terms the project is **SIL**: a software PLC (OpenPLC Runtime in Docker) runs the real ladder programs against a Python plant model over Modbus TCP. By Lee & Park's table it is closest to "virtual plant + real controller" only if the OpenPLC runtime is counted as the real controller. Decide the wording with the user. Like Mykoniatis & Harris: one PLC per station and a ~100 ms cycle in which the plant model writes the PLC inputs and reads the outputs.

## Content map (draft, 2026-12-02 – to be reviewed and detailed)

The template is a research layout; the project is an engineering build. The map decides which content goes where. Numbering fixed: Discussion becomes 5, Conclusion 6.

| Section | Content | Main sources |
| --- | --- | --- |
| Abstract (written last) | Aim, five machines, OpenPLC + simulator + FUXA over Modbus TCP, test results, outcome | the finished report |
| 1 Introduction | Soft drink line as a real industry case, project overview, objectives, significance | `docs/project-report.md` 1–2, `docs/scope-options.md`, `docs/project-context.md` |
| 2 Literature review | Related work (decision 2026-12-04): opening ¶; (A) similar beverage / bottling projects with PLC + SCADA – single machine or small plant, proprietary PLCs, little fault handling; (B) open-source PLCs (OpenPLC); (C) virtual commissioning / digital twins – "virtual plant + real controller", SIL; closing ¶: the gap the project fills (whole line preform → pack, five cooperating PLCs, open-source tools, virtual commissioning incl. fault scenarios) | the 8 related works in `literature/` (Files table) |
| 3 Methodology | Theory where the design uses it (PLC, IEC 61131-3, Modbus, High Performance HMI; moved from chapter 2 on 2026-12-04), process and machines, architecture, address map and standard interface, design method per machine (I/O list → state diagram → ladder roadmap → stages), modes / alarms / E-stop, simulator (Textual cited here), HMI, test method, tools and why they were chosen | `docs/project-report.md` 3–9, `docs/<machine>/`, `docs/simulator/`, `docs/hmi/roadmap.md`, references 1, 2, 8, 9 |
| 4 Results | By result (decision 2026-12-12): 4.1 PLC programs (one table for the five machines: steps, sequencers, timers / counters, alarms, analog values, special part; one cycle per machine in plain words; screenshot of key rungs); 4.2 test results (Tabela 8 levels × checks per machine, all from one fresh run; errors the tests found: filler `Jobs_Done` rung order, packer push before the 6th bottle → `Settle_Timer`, I18); 4.3 the whole line (five PLCs closed loop, one measured run: syrup batch ~151 s by step, bottles / packs per minute; one fault walked through, e.g. web torn → Blocked up the line → Reset → resume; FUXA trends); 4.4 SCADA (screenshots Line / machine / alarms / trends; 287 tags, 42 alarms, 18 charts, H15 150 writes); 4.5 objectives (six objectives of 1.3 → evidence; course-topic table) | `docs/<machine>/progress.md`, test runners, screenshots, `docs/hmi/demo-script.md` |
| 5 Discussion | Expectations vs outcome (incl. the scope: option B committed, all five machines built – moved here from the removed 1.5), limitations (real hardware, reject station, line-wide Start/Stop, maintenance counters on the HMI), problems and fixes (`%MW` offset, I16, I18, late ticks, suspend → SAFE MODE), limitations, comment on the course-topic table in 4.5 (topics only mentioned and why) | `docs/project-report.md` 10–11, issue tables in `docs/hmi/roadmap.md`, progress logs |
| 6 Conclusion | Summary, goals met, future improvements (incl. the limitations above) | `docs/project-report.md` 11–12 |

**Chapter 1 Introduction (agreed 2026-12-02):**

1. 1.1 Soft drink production and its automation – the industry and why it is automated, the professor's task (a real industry scenario from raw material to product), the need for a simulator without hardware
2. 1.2 Project overview – the two flows (bottles, product), the five machines in the order a bottle passes them, in plain words ("shirit transportues", no C1–C3; Tabela 1), one PLC per machine and the hardwired signals, one closing sentence on the simulator and SCADA pointing to chapter 3; no figure, no technology list (chapter 3)
3. 1.3 Goals and objectives – one main goal + six objectives (five machines, Ladder Diagram, one line, testing without hardware, SCADA, course topics: "most topics used, the rest at least mentioned"); from `docs/project-report.md` section 1 in plain words
4. 1.4 Significance of the project – industrial (PLC, communication, operator supervision in one system), educational (course topics used together on a real problem), practical (testing without hardware; simulation reduces problems on the real line but does not remove them)

Opening paragraph under "1 Introduction" (before 1.1): what the chapter covers, design / tools / implementation in chapter 3.

Template check: topic = 1.1 + 1.2, goals and objectives = 1.3, significance = 1.4. No "structure of the report" subchapter and no 1.5 Scope and limitations (both removed by the user).

~~**Open for the map:** Results ordered per machine or per topic?~~ Decided 2026-12-12: by result (Decisions).

## Tasks

- [x] References section in the .docx
- [x] Report title on the cover page
- [x] Content map (all chapters written by 2026-12-13): review the draft above, ~~decide the Results order~~ (by result, 2026-12-12), detail subsections / figures / tables per section
- [x] 1 Introduction – written in the .docx (2026-12-03): opening paragraph, 1.1–1.4
  - [x] 1.1 written (in the .docx)
  - [x] 1.2 written (2026-12-03, in the .docx): text rewritten for non-technical readers, Tabela 1 + caption (Figura 1 removed)
  - [x] Chapter 1 opening paragraph (2026-12-03)
  - [x] 1.3 Goals and objectives (2026-12-03)
  - [x] 1.4 Significance of the project (2026-12-03)
  - [x] (gone, checked in the .docx 2026-12-27) Delete the template's example logo + "Test / Udhezime" table (now under 1.4; captions now read "Figure 1" / "Table 2"; still in the .docx 2026-12-06)
  - [x] (done: column now "Madhësitë kryesore që maten", names corrected; checked 2026-12-27) 1.2 still technical: Tabela 1 column "Vlera kryesore analoge" (drop or rename "Çfarë kontrollohet"), machine names without "e" in the table ("Makina fryrjes" …) (typo "Nivelt" fixed by the user, seen 2026-12-06)
  - [x] 2026-12-03: "Çdo makinë ka PLC-në e vet…" rewritten in plain words (no "sensori i mbushjes", "memorien", "PLC-të" chain); 1.4 "plotësisht" dropped
  - [x] Empty paragraphs between paragraphs (uneven gaps): 1.3 and 2.2 fixed 2026-12-12
  - [ ] 1.1 left open by the user (2026-12-03, "looks okay"): typos "më pë përdorur", "Petruyella" and the double space fixed by the user (seen 2026-12-06); font of chapter 1 set to 12 like the other chapters (2026-12-31, tables stay 11 everywhere); optional: one SCADA sentence, one term for the drinks, document language Albanian
- [x] 2 Literature review (written 2026-12-05, reviewed 2026-12-24)
  - [x] Literature collected in `literature/` (2026-12-04): 8 related works, Vidya 2021 and Pandey 2025 dropped
  - [x] Read the 8 papers in full, note the passages + pages to cite ("Literature notes", 2026-12-04)
  - [x] Add the related works to References (APA 7), 2026-12-04: 8 entries written into the .docx in alphabetical order (18 references in all), same format as the others. Missing details from Crossref: OpenPLC 2014 = doi:10.1109/GHTC.2014.6970342; ICSS 2017 = *Proceedings of the 3rd Annual Industrial Control System Security Workshop*, pp. 1–6; Mykoniatis & Harris = 32(7), 1899–1911. Author name of the OpenPLC 2014 paper written as "Alves, T. R." (Crossref has the family name "Rodrigues Alves"; Alves' later papers use "Alves"). Backup of the .docx before the change: scratchpad `report-before-refs-2026-12-04.docx`.
  - [x] Wording of where the project fits: SIL (Mykoniatis & Harris, Kampa & Michalski terms), written in 2.4 on 2026-12-05; 2.3 links SIL to Lee & Park's constructive commissioning
  - [x] Read the chapter 3 sources (IEC 61131-3, Modbus specification + TCP guide, PAS HMI) when chapter 3 starts
  - [x] Draft chapter 2 (opening ¶, A, B, C, closing ¶)
    - [x] Opening ¶ (inserted by the user)
    - [x] 2.1 inserted into the .docx 2026-12-04 (5 ¶, replaced the English placeholder; backup `report-before-2.1-2026-12-04.docx` in the session scratchpad). Open: "dhe" in running text vs "&" in parentheses; user to check "Asnjëri … nuk përshkruan në detaje" and Kumar's "dërgon për paketim" (Kumar f. 78/80)
    - [x] 2.1 verified against the papers 2026-12-05, 5 fixes applied: Kumar ladder f. 80, 84 (not 79); Kumar SCADA animation f. 78, 84; Muralidharan Delta PLC + working model f. 3–5; Kiangala: the line was simulated in ZENON SCADA (f. 725), so not "no model"; closing ¶ testing sentence per paper (Kumar does not say how it was tested). Fault claim checked: Kumar f. 84, Muralidharan f. 5, Kiangala f. 728 ("faults … not controlled"). Optional sentence citing Kiangala f. 728 not added
    - [x] 2.2 in the .docx 2026-12-05 (4 ¶, pasted by the user; I removed two leftover "**", put *Human–Machine Interface* and *setpoints* in italics and removed ¶5). Decisions: the comparison with the project's layout (one PLC per machine + one HMI, like Alves 2017 lab) goes to 2.4; the Modbus security weakness (accepted on a closed local network) goes to chapter 5; years 2014 / 2017 named; no lead-in sentence to 2.3
    - [x] Chapter 3 (in 3.1, both sources in References): the version paragraph removed from 2.2 (v3 end of life, archived 2026-04-04, replaced by v4; v4 by Autonomy Logic, runs IEC 61131-3 programs on ordinary computers, Docker, separate Editor v4; the project uses Runtime v4 + Editor v4) with its 2 sources (Literature notes B3) added to References then; the existing Autonomy Logic docs entry becomes n.d.-a
    - [x] 2.3 in the .docx 2026-12-05 (4 ¶, replaced the English placeholder, no empty lines between ¶ like 2.1; backup `report-before-2.3-2026-12-05.docx` in the session scratchpad): every claim checked against Lee & Park, Mykoniatis & Harris (by section), Kampa & Michalski
    - [x] 2.4 in the .docx 2026-12-05 (summary ¶, Tabela 2 with 6 works + this project, 6 columns: PLC type in brackets after the number, SCADA column widened; ¶ on where the project fits: SIL in Mykoniatis / Kampa terms, model at sensor / actuator level per Lee & Park f. 213, 100 ms cycle, 45 fault scenarios (`scenarios.SCENARIOS`: blow moulder 13, packer 10, labeler 8, filler 7, syrup 7; update the number if scenarios change), limitation per Kampa f. 38–39 → chapter 5). Caption SEQ "Table", stored value 2; Word gives 3 until the template table "Test / Udhezime" is deleted (LibreOffice shows every SEQ as 1). Backup `report-before-2.4-2026-12-05.docx` in the session scratchpad. **Chapter 2 complete.**
- [x] 3 Methodology (written 2026-12-09, reviewed 2026-12-24)
  - [x] Structure agreed and written into the .docx 2026-12-05 (headings 3.1–3.7, style para8, each with an English placeholder note; the template's three guide lines replaced; backup `report-before-ch3-headings-2026-12-05.docx` in the session scratchpad): opening ¶; 3.1 Mjetet e përdorura dhe arsyet e zgjedhjes; 3.2 Arkitektura e sistemit; 3.3 Ndërfaqja standarde dhe lidhjet ndërmjet makinave; 3.4 Metoda e programimit të PLC-ve; 3.5 Simulatori i fabrikës; 3.6 Sistemi SCADA; 3.7 Metoda e testimit
  - [x] Read Modbus spec + TCP guide (before 3.2/3.3), IEC 61131-3 (before 3.4, read 2026-12-09), PAS HMI paper (before 3.6, read 2026-12-09)
  - [x] Figures: architecture diagram (3.2, Figura 1), one state diagram (3.4, Figura 2: filler, 2026-12-09)
  - [x] Draft opening ¶ and 3.1–3.7 (done 2026-12-09)
    - [x] Opening ¶ (written by the user, 2026-12-09)
    - [x] 3.1 in the .docx 2026-12-09 (backup `report-before-3.1-2026-12-09.docx` in the session scratchpad): criteria ¶, Tabela 3 (tool / version / role; caption SEQ "Table" stored 3), OpenPLC v3 EOL → v4, Docker, Modbus TCP (Modbus Organization 2012 p. 2: application layer, client/server, de facto since 1979, port 502), simulator (Lee & Park p. 213; pymodbus and Textual docs self-descriptions checked 2026-12-09), FUXA (docs: "web-based … SCADA, HMI", "Modbus RTU/TCP"), alternatives. References: "Autonomy Logic (n.d.) OpenPLC documentation" (Autonomy Edge) replaced by the openplc-runtime GitHub repo; "thiagoralves (n.d.) OpenPLC_v3" added. **Open:** the alternatives sentence (ISPSoft / Factory I/O Windows only, CODESYS 3 / 4 limits, 2 h demo) has no source and is highlighted yellow – confirm on vendor pages or shorten
    - Pymodbus "latest" docs show 3.16.3; the reference keeps 3.16.1 (the version used)
    - [x] 3.2 in the .docx 2026-12-09 (backup `report-before-3.2-2026-12-09.docx` in the session scratchpad): three layers + Figura 1 (architecture, full text width, caption SEQ "Figure" 1), closed loop 100 ms (`simulator/config.py` TICK_S), SCADA reads state / writes commands, simulator and FUXA never talk, Modbus client/server (Modbus Organization 2006 p. 2, port 502 p. 6), six containers on one Docker network + simulator on the host via host ports, Editor 8443 → own loopback IP, Tabela 4 (ports and addresses, caption SEQ "Table" 4). `docs/project-report.md` sections 1, 3, 6.1 corrected the same day: the simulator is a host process, not a container
    - [x] 3.3 in the .docx 2026-12-09 (backup `report-before-3.3-2026-12-09.docx` in the session scratchpad): same layout on every PLC; IEC addressing (IEC 2003 p. 36: % + location + size prefix; p. 37: Table 15 I/Q/M, X/W; manufacturer specifies the mapping); Modbus four tables, discrete inputs / input registers read-only, coils / holding registers read-write (Modbus Organization 2012 p. 6) → sensors in %MX / %MW (OpenPLC %IX not writable by a client: project observation, %MW0 = HR 1024 verified by test); Tabela 5 (memory layout, caption SEQ "Table" 5); signals between machines (full sensor to the upstream machine, Blocked / Starved, Product_Available, E-stop), simulator as the wires, active-high, heartbeat 1 s / 3 s → alarm %MX5.3. Citations highlighted yellow, table refs red (user's convention since 2026-12-09)
    - [x] 3.4 in the .docx 2026-12-09 (backup `report-before-3.4-2026-12-09.docx` in the session scratchpad): method in four steps (I/O list → state diagram → ladder roadmap → stages, test before the next stage); LD per IEC 2003 (p. 139 networks like relay rungs between power rails; p. 140 contact = AND with the variable, coil stores the left link; p. 142 SET / RESET coils; p. 141 networks top to bottom); scan (Petruzella 2017 p. 6) → compute a value above its users (filler `Jobs_Done` bug), last writer wins (MOVE 900 last); program sections + FB_Motor / FB_Valve; sequencer: SFC steps / transitions (IEC p. 84), standard FBs = bistables, edge detection, counters, timers (p. 77–81) → no sequencer instruction → `Step` + EQ + MOVE, numbered 0/10/15/20/900, two sequencers in packer / blow moulder; Figura 2 (filler state diagram, `images/figure-2-filler-states.svg` → PNG with `rsvg-convert -z 2`, caption SEQ "Figure" stored 2, media/image3.png, rId12); timers TON / TOF definition (IEC p. 12, 1.3.56), TP (p. 81), CTUD (p. 80), uses (labeler 2 s / 3 s filter, door TP, packer blower TOF 30 s, CTU, CTUD packs in the oven); modes, Manual + 10 s jog watchdog, Stop latch at safe points, E-stop → `Master_Enable` (MCR replacement); alarms (5 s index jam, 10 s fill, SET / RESET only when the cause is gone, 900, warnings 2 min, waiting ≠ fault). Delta's SQO not named (no source)
    - [x] 3.5 in the .docx 2026-12-09 (backup `report-before-3.5-2026-12-09.docx` in the session scratchpad): one process, one class per machine + conveyor objects, sensor / actuator level, pure physics, only the link module knows Modbus; tick loop six steps, one link per PLC (a dead PLC = outputs OFF, reconnects); timing (PLC 20 ms scan vs 100 ms tick, deadline sleep 98–102 ms, sub-steps ≤ 0.1 s, pulses held one tick, slow tick > 0.3 s); physics (levels, first-order temperatures, conveyor slots, COOL 29 s vs 60 s timeout, buffer draw ×30 time compression); Tabela 6 (machine / modelled / fault examples / scenarios 13-7-7-8-10, caption SEQ "Table" stored 6); audit (bottle objects, packs, preforms); command queue + 45 scenarios (no Reset / Start from a scenario); panel = engineer's test bench, never commands / modes / setpoints; one writer per address + OS file lock per PLC. No new citations (3.1 / 2.3 / 2.4 already cite Lee & Park, pymodbus, Textual); all numbers from `docs/project-report.md` 7, `docs/simulator/design-notes.md`, `config.py`, `scenarios.SCENARIOS`
      - [x] 2026-12-11 rewritten for readers without background (backup `report-backup-before-3.5.docx` in the session scratchpad; render of pages 21–22 checked): ¶1 → 4 ¶ (model and physics defined, class = part of the code, three conveyors without C1–C3, shared conveyors + one clock, sensors / actuators with examples, fill valve example, events, link module, unit tests with an example); cycle as a numbered list of 6 steps; timing as 4 bullets (deadline "like an alarm clock", sub-steps, pulses / rising edge, slow tick); models as 3 bullets (level, first-order temperature with time constant, slots) + parameters ¶ + time compression ¶ with 590 L ≈ 1 180 bottles, 15 L instead of 0.5 L (`docs/project-report.md` 7); audit ¶; commands / scenarios split in 2 ¶ (scenario wait example "until the filler is in INDEX", from `scenarios.py`); panel ¶ + lock ¶. "Për çdo adresë … vetëm një shkrues" replaced by "the simulator never writes operator commands" (it contradicted 3.6: `Cmd` is written by SCADA and cleared by the PLC). Tabela 6 unchanged, "Tabela 6" still red. 3.5 is about one page longer: update the TOC
    - [x] 3.6 in the .docx 2026-12-09 (backup `report-before-3.6-2026-12-09.docx` in the session scratchpad): FUXA as a small SCADA (5 devices, never talks to the simulator, 287 tags generated from the address maps 44/48/53/71/71, checked by a test, project as JSON in git); PAS principles (Hollifield & Perez 2012, printed page = footer "Page N": p. 6 high performance list incl. gray backgrounds, limited colour, trends, hierarchy, no animation except alarms, minimise data entry mistakes, moving conveyors listed as distracting; p. 9 bright colours for abnormal, colour never the sole differentiator, green = on is improper; p. 10 brighter = on, darker = off; p. 12 lack of trends; p. 13 trends embedded; p. 15 four-level hierarchy; p. 16 L1; p. 17 L2 / L3; p. 18 L4); Tabela 7 (screens and their level, caption SEQ "Table" stored 7); two deliberate deviations named: green for Running, slot animation of conveyors; trends on separate screens (not embedded) named as a difference without a reason; commands as short writes, setpoint limits, Manual buttons, no line-wide Start (FUXA 1.3.5, issue I13); 42 alarms, Ack vs Reset; DAQ on 25 values, 18 charts. ISA-101 not mentioned (not read, decision 2026-12-02)
    - [x] 3.7 in the .docx 2026-12-09 (backup `report-before-3.7-2026-12-09.docx` in the session scratchpad): SIL in practice (Kampa & Michalski 2025 p. 36, PDF p. 2: SIL runs the controller code in simulation without physical hardware → early detection of logical errors, testing of control algorithms, behaviour in various operating scenarios); programs always run in OpenPLC Runtime, only the plant simulated; Tabela 8 (test levels: unit tests, ladder stage scripts, offline check, closed loop, 45 fault scenarios, SCADA tests, pre-demo check; caption SEQ "Table" stored 8); unit tests without PLC (local pymodbus server); stage scripts write sensors / commands, check outputs, PASS / FAIL, exit 0 / 1, one command per machine, quick variant (example: filler jam 5 s → FAULT, Start ignored, one Reset → IDLE); test rules (0.1 s after a step change, blocking sensor first, release forces; one-scan rules invisible over Modbus); offline check `tools/ladder` for the blow moulder incl. planted bugs, real PLC has the last word; closed loop (20 bottles, 2 packs, no audit warning, empty after Stop) + scenarios (alarm at the right time, outputs off, Reset refused while the cause lasts, restart); `test_hmi_tags.py` offline / live, browser checks, `demo_check.py`. No counts (chapter 4). **Chapter 3 complete.**
  - [x] Review of chapters 1–3 (2026-12-11), findings (fixes 2026-12-12, backup `report-backup-before-review-fixes-2026-12-12.docx` in the session scratchpad, render checked); all counts and thresholds checked against the repo and correct:
    - [x] 3.1 ¶ "Sipas zhvilluesit të saj, ), OpenPLC Runtime v4 …": stray "), " (fixed by the user, seen 2026-12-12)
    - [x] Figura 2 (filler states): the caption names WAIT_OUTFEED as a Stop safe point, but there is no dashed Stop arrow 15 → 0 (`docs/filler/state-diagram.md` section 2); add it to `images/figure-2-filler-states.svg` and re-export
      - [x] 2026-12-12: dashed Stop line from the top of 15 over WORK into the top of IDLE, label "Stop"; canvas 960 × 650 (viewBox from y = −30); PNG 1920 × 1300 replaces `word/media/image3.png` (rId10), height in the .docx 3838575 → 4024312 EMU
    - [x] Modbus client / server + port 502 told twice: 2026-12-12 kept in 3.2 (Modbus 2006 p. 2, 6); 3.1 keeps only "message protocol between devices, de facto standard since 1979" (Modbus 2012 p. 2) + "how the PLCs, simulator and FUXA use it: 3.2"
    - [x] Tabela 4 (2026-12-12: sentence after "…adresën 127.0.0.1." added): PLC 1–5 follow the line order, the addresses 127.0.0.1–5 the build order; one clause so "PLC 1 → .5" does not confuse
    - [x] 3.3 (2026-12-12: "Product_Available dhe E_Stop_OK, janë aktive …"): the heartbeat is called active-high with Product_Available / E_Stop_OK, but it toggles; name only the two level signals
    - [x] Empty paragraphs (2026-12-12): one removed in 1.3, three between the ¶ of 2.2; the empty ¶ before the next heading stays (as after 2.1, 2.3, 1.4)
    - [x] 3.1 alternatives (ISPSoft, Factory I/O, CODESYS 3 Windows only): checked by the user with a web search 2026-12-12; stays as the project's own observation, no citation
    - [x] (lists written, page numbers 58/58 on 2026-12-27) Word: Ctrl+A, F9 – Table of Figures and list of Tables are fields but not generated yet ("Përditëso fushën (F9)…"), TOC page numbers stale (only Word updates fields)
    - [x] Mixed languages (English chapter headings / front matter, Albanian subheadings): not a finding, decision 2026-12-03
    - [x] Consider the same plain-language rewrite for 3.1–3.4, 3.6, 3.7 (decision 2026-12-11): covered by the style review of 2026-12-26
- [x] 4 Results (written 2026-12-12, reviewed 2026-12-24)
  - [x] Structure agreed and written into the .docx 2026-12-12 (opening ¶ placeholder + headings 4.1–4.5, style para8, each with an English placeholder note; the template's two guide lines replaced; backup `report-before-ch4-headings-2026-12-12.docx` in the session scratchpad): 4.1 Programet PLC të pesë makinave; 4.2 Rezultatet e testimit; 4.3 Linja e plotë në punë; 4.4 Sistemi SCADA; 4.5 Arritja e objektivave
  - [x] 4.1 in the .docx 2026-12-12 (backup `report-before-4.1-2026-12-12.docx` in the session scratchpad; render checked): intro ¶; Tabela 9 (caption SEQ "Table" stored 9; per machine in line order: rungs, sequencers + steps incl. IDLE / FAULT, binary sensors / outputs, analog values, timers / counters, alarm bits; totals 527 rungs, 7 sequencers, 45 / 41 + %QW0, 10 analog, 70 TON / 3 TP / 1 TOF / 8 CTU / 1 CTUD, 38 alarm bits); ¶ 38 PLC alarm bits vs 42 FUXA alarms (4 warnings on sensor bits: labeler Roll_Low + Glue_Low, packer Film_Low, blow moulder Preform_Low); one cycle per machine as 5 bullets; figure ¶; Figura 3 (filler Stop_Request seal-in) + Figura 4 (filler last rung MOVE 900), cropped from `images/result/editor-filler-*.png` to the rung without its comment line (full width would print ~4 pt) → `images/figure-3-filler-stop-latch.png`, `images/figure-4-filler-fault.png`, same scale 1 px = 0.0217 cm (word/media/image4.png rId13, image5.png rId14, docPr 10 / 11). Counts from the `main.ld` declarations (rungs = `rungs` in the JSON part) and `docs/<machine>/state-diagram.md`; recount if a program changes
  - [x] Labeler program declares two unused timers `TP0`, `TP1` (Editor leftovers, no rung uses them; Tabela 9 counts only `Gate_TP`, `Cut_TP`): delete them in the Editor, compile, upload, `run_labeler.py --quick`
  - 2026-12-12: removed from `plcs/labeler/pous/programs/main.ld` together with 10 other declared-only leftovers (`Bottle_Ent`, `FB_MOTOR0`–`FB_MOTOR8`); compiled and uploaded by the user, `run_labeler.py --quick` 9 scripts, 188/188 checks, all passed (2026-12-12)
  - [x] Fresh full test run 2026-12-12 (18:30–20:24, script `run_all.sh` in the session scratchpad: five machine runners, labeler / packer scenarios + closed loops, live `test_hmi_tags.py`; same day `uv run pytest` 845, `test_hmi_tags.py --offline` 14/14, `bm_ladder.py all` 9/9, `demo_check.py` 0 FAIL / 2 WARN). Real PLCs 1 165/1 170. Failures, none in a PLC program: blow moulder closed loop C5 / C6 (the test pauses the simulator between its two loop runs, the PLC moved the arm, preform not in the mould → `Alm_HandlingJam`, correct) and as a consequence scenario B1a / B1b (started in that FAULT); re-run 6/6 and 26/26. Syrup scenarios 14/15 in both runs (S1 Starved first, S6 Blocked in the re-run): `State` follows `Step` one scan later because the step decode bits (rungs 25–28) keep their start-of-scan value and the State rungs (77–81) use them; the check reads both in one instant. Not fixed (user: write 4.2 with the results as they are); a fix would let those checks wait ~0.5 s for State
  - [x] 4.2 in the .docx 2026-12-12 (backup `report-before-4.2-2026-12-12.docx` in the session scratchpad; render checked): intro ¶; Tabela 10 (SEQ stored 10; levels × machines in line order: ladder scripts incl. link 211 / 175 / 177 / 193 / 237 = 993, closed loop 28/30, scenarios 144/147, total 1 165/1 170); 4 bullets on the tests without machines + SCADA + demo check; the 5 failures explained (2 bullets) with the re-run; errors the tests found during the build (5 bullets: filler Jobs_Done, packer Settle_Timer, syrup Batch_Dosed / Tank_Empty, FUXA writes I16, simulator I18); pointer to chapter 5. Uses "preformë" as in 4.1
  - [x] 4.3–4.5 in the .docx 2026-12-12 (backup `report-before-4.3-4.5-2026-12-12.docx` in the session scratchpad; render checked, pages 33–39). Figures cropped from `images/result/` to `images/figure-5-line-running.png`, `figure-6-syrup-trends.png`, `figure-7-line-fault.png`, `figure-8-filler-screen.png`, `figure-9-alarms.png`, `figure-10-blowmoulder-trends.png` (full width 5943600 EMU; word/media/image6–11.png, rId15–20, docPr 12–17). 4.3: line running (Figura 5), Tabela 11 syrup batch by step (148.5 s, from `closed-loop-syrup-20261212-193128.log`), Figura 6 syrup trends, throughput placeholder (English, in brackets), fault walk-through = scenario `web_torn` started from the simulator panel at 17:58 (log `run-20261212-172639.log`: alarm 1929.3 s, filler Blocked +8 s, blow moulder +12 s, no bottle lost; after Start the filler +2 s, blow moulder +6 s), Figura 7; `fuxa-line-recovered.png` described in the text only. 4.4: Figura 8 filler screen, Figura 9 alarm list, Figura 10 blow moulder trends, SCADA test bullets, 150 writes → points to 4.2. 4.5: Tabela 12 objectives → evidence, Tabela 13 course weekly topics → use, ¶ combinational vs sequential. Grounding / preventive maintenance left out of 4.5 (user, 2026-12-12)
  - [x] Chapter 4 opening paragraph in the .docx 2026-12-12 (order of 4.1–4.5, tests and FUXA screenshots dated 12 December 2026, method → chapter 3, meaning → chapter 5)
  - [x] Chapter 4 review 2026-12-12 (backup `report-before-ch4-review-2026-12-12.docx`): Tabela 11 total 148,5 → 148,0 s (the steps sum to 148.0); "rezervuari tampon" everywhere (4.3 had "rezervuari i furnizimit"); demo-check warning = the blow moulder's own outfeed blocked (not "before" it); syrup State delay worded as seen at the next reading (one scan = 20 ms); FUXA writes "nuk arrinin në PLC"; I18 described correctly (upstream kept pushing onto the stopped belt, full sensor now sees the belt entry); filler screen = entry + three stations incl. kapakimi (as 4.1); 4.2 intro and bullet intro say which tests were in the one run; syrup trend "not stopped since it started"; jump (week VIII) is not used in any program (checked in all five `main.ld`): 4.5 text, Tabela 12 row 6 and Tabela 13 row VIII say so
  - [x] Chapter 4 final check as a whole 2026-12-12 (backup `report-before-ch4-final-check-2026-12-12.docx`): figure / table numbers in order (Figura 3–10, Tabela 9–13), every reference red incl. those inside Tabela 12 / 13 cells; Tabela 12 objective 3 now points to 3.3, 3.4, 4.2, 4.3 (the E-stop is in 3.4 and the tests, not in 4.3); Tabela 10 last row "Gjithsej" and the text "1 170 kontrollet e Tabelës 10" (the 35 live SCADA checks also ran on the real PLCs). Left: Word F9 for the SEQ fields
  - [x] Throughput in 4.3 2026-12-12 (backup `report-before-throughput-2026-12-12.docx`): measured from `simulator/logs/run-20261212-172639.log` (the five-PLC run of the screenshots), window 1300–1900 s before the fault: 96 blown, 93 filled, 92 labelled, 15 packs → ~9 bottles / 1.5 packs per minute, ~6.5 s per bottle; the filler sets the pace (never waits; blow moulder Blocked 13×, labeler / packer Starved after every bottle / group); a second window 2100–2700 s gives 92 / 15
  - [x] Chapter 4 made more detailed 2026-12-12 (user: "more explanations"; plan of four points; backup `report-before-ch4-details-2026-12-12.docx`): (1) end of 4.3: Product_Available seen in the screenshot run (`run-20261212-172639.log`: Alm_LowSyrup 2603 s, ~25 min after production began; filler Starved 2905.6 s with bottle 260 at 476 ml, valve closed, no alarm; blow moulder Blocked, Alm_OutfeedBlocked 3029.4 s; log ends there) + emergency stop from today's tests on all five machines (IDLE within 0.1 s; blow moulder vents, closed mould stays closed; packer heater / blower / oven belt off; filler tops a 200 ml bottle up to 500 ml after Start; blow moulder resumes at EXHAUST); (2) 4.2: one measured example per level after Tabela 10 (filler jam 4.75 s / fill 9.74 s; closed loop 102.1 °C, film 855 mm, 8 labelled 0 lost; syrup CO2 overpressure 6.05 bar, peak 7.01 bar, relief 8 bar); (3) 4.1: new Figura 5 = the two P-controller rungs (`images/figure-11-blowmoulder-p-controller.png`, cropped from `images/result/editor-blowmoulder-lamps.png`, word/media/image12.png rId21 docPr 18) + 3 ¶ (blocks, LIMIT before MUL (Kp 30 × 1000 = 30 000 < 32 767), MUL before DIV, P offset 2.9 °C / 29 %, Bias 30 removes it); later figures shifted +1 (now Figura 6–11, text refs and Tabela 12 cells updated: Figura 3–5, 6–8, 9–11; stored SEQ numbers renumbered); (4) 4.4: operator steps through a fault (5 bullets: find the machine, read + Ack, remove the cause, Reset, Start). Also fixed 3.4: after an E-stop Start is enough, no Reset (the E-stop latches no alarm; filler test_estop_resume 4a / 5a, blow moulder M29)
  - [x] Screenshots taken 2026-12-12 (`images/result/`)
- [x] 5 Discussion (numbering fixed in the .docx: Discussion 5, Conclusion 6)
  - 2026-12-13 written (plan OK'd by the user: three subchapters, Tabela 14, problems 1/3/4/5/7 of the plan; backup `report-before-ch5-2026-12-13.docx` in the session scratchpad): opening ¶; **5.1 Rezultatet kundrejt pritjeve** (scope option B → all five built, Tabela 12; meaning of the 5 failed checks, Lee & Park p. 213; ~9 bottles/min paced by the filler; comparison with 2.1: five PLCs, sensors instead of timed valves (Kumar p. 80, Muralidharan p. 5), 45 scenarios, no physical model; jump not used and why, MCR / sequencer from standard elements); **5.2 Problemet e hasura** (Tabela 14 Problem / Cause / Fix / Lesson: filler rung order, FUXA lost writes I16, one write per click I13 (not tested whether the I16 fix also solves it), simulator full sensor I18, host sleep → SAFE MODE; ¶: four of five outside the PLC programs); **5.3 Kufizimet** (simulation ≠ hardware, Kampa & Michalski pp. 38–39; syrup buffer 30×; one-scan events; Modbus without security, Alves et al. 2017 p. 5, **the Modbus ports 5022–5025 are published on all host interfaces** (docker-compose.yml), so other devices on the local network can write; no reject station, no line-wide Start/Stop, maintenance counters not on the SCADA; filler entry latch and packer group count rely on memory; green / animation departures from the HMI guideline). Citations of existing sources highlighted yellow; ToC (5.1–5.3), list of tables (Tabela 14) and page numbers rebuilt
  - 2026-12-13 review of chapter 5, fixed (backup `report-before-ch5-review-2026-12-13.docx` in the session scratchpad): 5.3 sensors exact "except the faults the scenarios cause on purpose" (Tabela 6 breaks sensors); security sentence "if the computer has no firewall" (all five Modbus ports 502 / 5022–5025 and FUXA 1881 are published on all interfaces); narrative citations Muralidharan (2021) / Kampa & Michalski (2025) in 5.1 highlighted yellow; jump paragraph in 5.1 trimmed to the new point (reason → 4.5); "pa asnjë alarm" → "pa asnjë alarm defekti" (the 2 min blocked warning exists)
- [x] 6 Conclusion (incl. future work from `docs/project-report.md` section 12)
  - 2026-12-13 written (plan OK'd by the user: two subchapters; future work without real hardware and without MIL / SIL / PIL / HIL; backup `report-before-ch6-2026-12-13.docx` in the session scratchpad): opening ¶; **6.1 Përmbledhje** (what was built; 1 165 / 1 170, 45 scenarios, ~9 bottles/min, labeler fault and restart, 287 tags / 42 alarms / 18 charts; objectives met (Tabela 12), two machines committed and five built, main lesson: testing without hardware finds errors early but does not replace the real line, 5.3); **6.2 Punë e ardhshme** (numbered list numId 6 = abstractNum 4 restarting at 1: fill check + reject station, line-wide Start/Stop (first test whether the I16 fix solves I13), maintenance counters on the SCADA, sensors instead of memory, network security with Alves et al. 2017 p. 6 (yellow)); closing sentence. ToC (6.1, 6.2) and page numbers rebuilt, 50 pages
  - 2026-12-13 review of chapter 6, fixed (backup `report-before-ch6-fixes-2026-12-13.docx`): item 1 of 6.2 – a reject station at the filler cannot catch half-labelled bottles (the labeler is downstream), so now "one station after the labeler and another after the blow moulder" (the same slip is in `docs/project-report.md` section 12 item 2); 6.1 "u siguruan" → "u planifikuan si të detyrueshme"; "makinat para tij ndaluan" → "makinat para tij në rrjedhën e shisheve kaluan … në gjendjen Blocked" (the syrup room kept working)
  - 2026-12-13 whole-report review, contradictions 1–6 fixed (backup `report-before-contradictions-2026-12-13.docx`): 3.2 + 3.3 "without changing the PLC programs" → "without changing the logic", only the sensor addresses change (3.3); 3.5 "Në një rast koha u shkurtua" → "Disa kohë u shkurtuan" + the batch steps are much shorter than in a real syrup room (4.3 points to 3.5 for this); 3.4 Master_Enable turns off the outputs except the blow moulder's mould, which stays closed until the pressure drops (4.3); 4.3 E-stop: only the blow moulder keeps an output, the packer turns everything off, unlike FAULT where the fan keeps cooling; 3.6 no line-wide Start/Stop because of FUXA 1.3.5 (problem 3 of Tabela 14, red), same reason as 5.2 / 5.3; 6.2 intro without "left out to finish in one semester". Open from the same review: FUXA loss 1–2 % vs 10/300, "sipas sensorëve" after an E-stop, "disa orë" → about two hours, 5.1 "sigurohen", drink wording, "nëntë" in the Abstract
- [x] Abstract – last, after all sections above (150–250 words)
  - [x] re-read the Abstract against the finished chapters 5–6 (2026-12-13: still correct, no change)
  - 2026-12-12 drafted (227 words) from chapters 1–4 (backup `report-before-ch1-4-fixes-2026-12-12.docx`); re-read after chapters 5–6 are written
- [x] Figures and tables captioned, Table of Figures and Tables inserted (the template's two lists are placeholder text "No table of figures entries found.", not fields: References → Insert Table of Figures, once for "Figure", once for "Table")
  - 2026-12-03: Figura 1 and its caption removed from 1.2 again (user: the architecture belongs in chapter 3); Tabela 1 stays. Earlier note: "Figura 1. Arkitektura e sistemit: simulatori, pesë PLC-të dhe FUXA, të lidhura me Modbus TCP" (below the figure), "Tabela 1. Makinat e linjës" (below the table, as in the template); Word captions with SEQ fields "Figure" / "Table"; the figure was made inline (it floated at a fixed page position). Rendered 2026-12-03 (LibreOffice installed; render: `soffice --headless --convert-to pdf` in the scratchpad, then `pdftoppm`).
  - Architecture figure for chapter 3: `images/figure-1-architecture.svg`, drawn 2026-12-03, redrawn 2026-12-09 for the full 16.5 cm text width (960 × 500 px, text ~8–12 pt; ports and C1–C3 removed, layer column dropped), in the .docx as Figura 1 in 3.2 (Albanian labels; PNG: `rsvg-convert -z 2 images/figure-1-architecture.svg -o images/figure-1-architecture.png`)
- [x] HMI screenshots per screen (`images/result/`), complete 2026-12-27: `fuxa-filler.png`, `fuxa-syruproom.png`, `fuxa-labeler.png`, `fuxa-packer.png`, `fuxa-blowmoulder.png` (`fuxa-syrup.png` is a Trends page); the last four are for the presentation, not in the report
- [x] ~~Write the FUXA setup steps for someone who clones the GitHub repository~~ dropped 2026-12-13 (user: "ignore this decision completely"): not in the report
- [x] Before submitting: set the "Retrieved …" date of the four web sources to the day they were last opened
  - 2026-12-12: all seven web sources opened and live, every date set to December 12, 2026
- [x] Before submitting: update the Table of Contents (right-click → Update Field)
  - 2026-12-12: `w:updateFields` set in settings.xml, Word asks to update all fields (ToC, Table of Figures, list of Tables, SEQ numbers) when the file is opened: answer Yes, then save; also the entries themselves were written 2026-12-12 from the LibreOffice layout (ToC with 4.1–4.5, 11 figures, 13 tables, bookmarks on every caption and on 4.1–4.5, page numbers iterated until stable), so the lists are correct even without an update
  - 2026-12-22: the user edits in **TextMaker (FreeOffice)**, which breaks pages differently from LibreOffice (47 pages, not 50) and can update only the Table of Contents, not the lists of figures / tables. Page numbers of both lists rewritten from a PDF exported by TextMaker (58 / 58 entries in the three lists correct); redo them the same way after edits that move a figure or table
- [x] Verify references: Petruzella in WorldCat, formats against apastyle.apa.org reference examples (ZoteroBib for a second opinion on the web and book entries)
  - 2026-12-12: the local copy has no copyright page; booksellers list ISBN 978-0-07-337384-3, McGraw-Hill, 2016 (one repository 2017): WorldCat (OCLC 920966776) lists "Fifth edition, McGraw-Hill Education, New York, NY, 2017": 2017 is the copyright year, the reference stays as written
- [x] Keep `literature/` out of git (in `.gitignore`)
- [x] **Ladder logic of each machine in 4.1** (in the .docx 2026-12-30) (added 2026-12-29). The professor's project description asks for "Zhvillimi i logjikës së sistemit në Ladder Diagram" and for screenshots of the Ladder Diagram; Figura 4-6 show only the filler and the blow moulder. One key part per machine, not all 527 rungs:
  - Plan: `docs/report-ladder-plan.md` (approved 2026-12-30): 4.1.1 common parts, 4.1.2 unique parts, eight new figures
  - [x] find the exact rungs in the `main.ld` files (2026-12-30)
  - [x] user: nine screenshots in OpenPLC Editor, `images/result/editor-*.png`, all checked (2026-12-30)
  - [x] 4.1.1, 4.1.2 and the corrected `EQ` sentence of 3.4 written directly into the .docx at the user's request (2026-12-30)
  - [x] eight figures cropped: `images/ladder-*.png`
  - [x] wording review of 4.1.1 and 4.1.2: ten changes approved by the user and written into the .docx (2026-12-30)
  - [ ] user reads 4.1.1, 4.1.2 and the changed sentence in 3.4 once in full in TextMaker / Word
  - [x] back up the .docx, insert text and figures (new "heading 3" style)
  - [x] renumber the later figures (captions, text, list), add 4.1.1 / 4.1.2 to the contents
  - [x] verify: captions 1-20 in order, references, ids, LibreOffice render of the changed pages
- [ ] Finish the report, after the task above, in this order:
  - [x] user confirms the terms "këmbana qendërzuese", "kapësja", "ruli i ngjitësit" (OK 2026-12-30; highlighted yellow in the .docx at the user's request, five places)
  - [x] agree the list of terms that go back to English (professor's rule), change them in the .docx (text, tables, captions, lists) (2026-12-31)
  - [ ] user reads the changed sentences once in TextMaker / Word
  - [x] remove the yellow and red markings (10 yellow, 26 red; 2026-12-31, text unchanged)
  - [x] page numbers of the three lists: all 80 entries rewritten (2026-12-31; Abstract now on page 5, because the lists need a 4th page)
  - [ ] compare the three lists once with the PDF exported from TextMaker: the numbers come from LibreOffice with line spacing 240 instead of 259 and without its empty pages, which copies TextMaker's page breaks closely (57 / 58 on the verified version of 2026-12-27, 53 / 58 on 2026-12-22 and 2026-12-23, never more than one page off). Least certain: 3.6 (26 or 25) and Tabela 7 (24 or 23)
  - [ ] export the final PDF
- [ ] Presentation (separate from the report): structure approved by the user 2026-12-31, all slides built the same day: 11 slides (~14 min incl. a 5 min live demo) + 5 backup slides (line running, fault, recovered, rungs in the Editor, P controller), speaker notes with times and possible questions
  - The rungs on slides 6 and 7 are redrawn as large shapes (the Editor screenshots are too small for a projector); the screenshots are on backup slide 15
  - Open: the user's review and rehearsal; ask the professor how many minutes there are (10 min: skip slide 6 and the emergency stop in the demo, shorten the rest)
- [ ] Hand-in, as the project description asks:
  - [ ] video of the project running: normal run, one fault with recovery, emergency stop (before recording: restart FUXA, `demo_check.py`, add syrup in panel tab 2)
  - [ ] `PLC_ProjektiFinal_26171024_GazmendHalili.rar`: report (.docx and .pdf), .pptx, PLC files, simulator, screenshots, video; without `literature/`, `hmi/`, `.venv`, `.git`, `.claude`, `*.bak` and `simulator/logs/`

## Review of chapters 1–4 (2026-12-12)

Ratings: 1 = 8/10, 2 = 8.5/10, 3 = 7.5/10, 4 = 8.5/10. Fixed the same day (backup `report-before-ch1-4-fixes-2026-12-12.docx`):
- Kumar et al. (2016): 2.1 now says the title calls it a vending machine while the paper describes preparation, bottling and packaging (p. 78)
- 3.1 last paragraph: Windows-only claims now cited (new, yellow): Factory I/O "Windows 7 SP1+ or higher" (Real Games, n.d., docs.factoryio.com/manual/system-requirements), CODESYS Development System V3 "Windows 8 / 10" (CODESYS GmbH, n.d., data sheet p. 2); ISPSoft's OS could not be verified (Delta page shows none), so the sentence now says the Delta PLCs were not used because the line had to be built without hardware (requirement 1). **Removed 2026-12-22** (user decision): the whole paragraph (Factory I/O, CODESYS, Delta / ISPSoft) and the references Real Games and CODESYS GmbH are deleted from the .docx
- Names: 1.2 defines "makina e etiketimit (etiketuesi)" / "makina e paketimit (paketuesi)"; Tabela 4 uses Etiketuesi / Paketuesi
- Tabela 1 column "Vlera kryesore analoge" → "Madhësitë kryesore që maten"
- Plain language in 3.4 / 3.7: forcing, signal conditioning, step decode, function blocks, bistable / edge detection, MCR, exit codes explained
- "5s" / "10s" → "5 s" / "10 s"; run-on sentence in 3.7 split; Tabela 9 columns widened (header no longer breaks words)
- "( f. 1–2)" and "Harris ( 2021)" are PDF justification artefacts, the XML has no extra space
- Modbus Organization, Kumar, Hollifield: no live official URL found (modbus.org/docs links 404, aijet.in redirects elsewhere, PAS paper not hosted), entries left without URL

## Final citation check (2026-12-23)

All 21 references and every in-text citation checked against the source text (13 PDFs, 3 lectures, 5 web pages; 7 DOIs against Crossref): every cited page holds its passage. Fixed in the .docx:
- Pymodbus: `/en/latest/` now shows 4.0.0dev18, so the reference links the pinned `https://pymodbus.readthedocs.io/en/v3.16.1/`, retrieved December 23, 2026
- 2.1 last paragraph and 2.4 first point: dosing by time holds for two of the three works (Kumar et al., Muralidharan et al.); Kiangala & Wang do not describe how the liquid is dosed

## Chapter 1 review (2026-12-24)

The existing Petruzella citations in 1.1 (f. 2, f. 6) checked again: correct. Five changes approved by the user and written into the .docx (new citations yellow, each passage read in the PDF; backup `report-before-ch1-2026-12-24.docx` in the session scratchpad):
- 1.1 new paragraph after the PLC paragraph: PLC communication for supervisory control, data gathering, monitoring (Petruzella, 2017, f. 3); SCADA spelled out and explained (own wording, no citation)
- 1.1 last paragraph: testing on the real object carries the risk of errors, downtime, hardware failure (Kampa & Michalski, 2025, f. 36)
- 1.3 objective 2: ladder resembles relay schematics and is among the most popular PLC languages (Petruzella, 2017, f. 7)
- 1.4 last paragraph: real commissioning alone is expensive and slow, a virtual model finds faults without the real plant (Lee & Park, 2014, f. 213); virtual 100 %, physical prototype first had colour sensor problems (Kampa & Michalski, 2025, f. 38–39); "pa kosto" and "zvogëlon ndjeshëm" softened

Suggested, not applied: soften "nuk mund të punojnë pa automatizim" (1.1) and "secila makinë vjen nga furnitori" (1.2), split the last sentence of 1.1 ¶ on the task, link "pije freskuese" to "pije të gazuara", shorten objective 3, opening paragraph names only chapter 3.

## Chapter 2 review (2026-12-24)

All 8 papers read again on the cited pages: every page and section reference is correct; three sentences said more than their source. Approved by the user and written into the .docx (new citations yellow; backup `report-before-ch2-2026-12-24.docx` in the session scratchpad):
- 2.2: changing a commercial PLC "nuk është e mundur" → "është e vështirë" (Alves et al. 2017, f. 1 "challenging"), plus f. 2 (security can be embedded in the PLC only if its source code is available); last sentence added: the papers describe OpenPLC of 2014 and 2017, the project uses Runtime v4 (3.1)
- 2.3: trial and error is "one way" to test PLC code, not "often"; Mykoniatis & Harris compared the average total time in the system, not processing times
- 2.4: the "four differences" replaced: the features exist separately in the reviewed works (own PLC per station, open-source tools, SIL), the project's contribution is the combination in one drinks line; paragraph split into four
- Chapter opening + 2.4: SCADA in two of the three works of 2.1 (Muralidharan et al. describe none); 2.1 heading kept
- Tabela 2: new row Alves et al. (2014); one sentence why Lee & Park (2014) is not in the table (survey)
- 1.4: sorting-line example removed again (repeated 2.3), its citation kept (Kampa & Michalski, 2025, f. 38–39)

Suggested, not applied: cite Kiangala & Wang f. 728 for "faults not controlled" (2.1), name the gap that no paper covers blowing or labelling (2.1), "Jo" → "Nuk përmendet" for Muralidharan in Tabela 2, move the Alves et al. (2014, f. 585) citation to the first sentence of 2.2, "75%" → "75 %".

## Chapter 3 review (2026-12-24)

Every citation checked again against its source (IEC, both Modbus documents, PAS white paper, Petruzella, Lee & Park, Kampa & Michalski, Vela L6 / L9, five web pages): all correct. Approved by the user and written into the .docx (new citations yellow; backup `report-before-ch3-2026-12-24.docx` in the session scratchpad):
- Figura 2: note said Reset + Start after an E-stop, now only Start (as in 3.4 and the tests); `images/figure-2-filler-states.svg` / `.png` and the picture in the .docx replaced
- 3.3: the "broken wire reads FALSE = safe stop" sentence now follows the handshake signals; for the full sensors a broken wire means "not full" (unsafe), named with the usual remedy (sensor that gives a signal when the belt is free)
- 3.2 + Tabela 14 row 2: two clients on their own connections; only one of two simultaneous requests is answered on the same connection
- 3.6: two more departures from the HMI guideline: alarm colours used for Starved / Blocked (Hollifield & Perez, 2012, f. 9), commands on the level 1 screen (f. 16); 5.3 no longer says "two departures"
- 3.5: "disa orë" -> about two hours (1 180 bottles at 9 per minute)

Suggested, not applied: ~~one term each for spirale / coil and rezervuar akumulues / tampon~~ (done 2026-12-31: coil, buffer tank), cite lecture 8 for TON / TOF / CTU (new reference), split the two long paragraphs of 3.4, source for the Docker explanation.

**Done 2026-12-27** (page numbers redone from a TextMaker PDF): one page more since this edit (LibreOffice 50 -> 51, everything from 3.6 on moved by one).

## Chapter 4 review (2026-12-24)

Citations (Vela, 2026a, f. 3, f. 6–7; 2026c, f. 17) checked again: all correct. Tabela 9 / 10 / 11, the throughput, the fault delays and 102.1 °C checked against `main.ld` and the logs. Not traced to raw test output: 6.05 / 7.01 bar and the 0.1 s of the emergency stop. Approved by the user and written into the .docx (backup `report-before-ch4-2026-12-24.docx` in the session scratchpad):
- 4.3 fault: C2 is driven by the labeler and stops with its FAULT; the next bottle stays under the full sensor, so the filler is Blocked with only two bottles on the belt (as Figura 8 shows); the fault lasted ~86 s, after 2 min the blocked-outfeed warning would come
- 4.3 Figura 6: only C1 has bottles in the picture; the other two belts are empty because the labeler and packer are faster than the filler
- 4.1: 35 bar is the value to reach, the pressure rises to ~39 bar in HOLD (regulator; Figura 11)
- 4.4 Figura 11: lamps at 0 between two preforms
- 4.5: Tabela 13 now has weeks I, II, V and XII too (XIV–XV = review and exam, said in the text); MCR / sequencer: no instruction in the Ladder Diagram language, SFC named; 5.1 matched

Suggested, not applied: shorten the two failure bullets of 4.2 (overlap with 5.2); light-theme Editor screenshots for Figura 3–5.

**Done 2026-12-27** (same page-number task): one page more again (LibreOffice 51 -> 52, chapter 5 onwards moved by one).

## Chapter 5 review (2026-12-25)

Citations checked again against the sources (Lee & Park f. 213; Kumar et al. f. 80; Muralidharan et al. f. 5; Kampa & Michalski f. 38–39; Alves et al. 2017 f. 5): all correct. Approved by the user and written into the .docx (new citations yellow; backup `report-before-ch5-2026-12-25.docx` in the session scratchpad, which can be emptied: the Chapter 1–4 backups are already gone):
- 5.3: new limitation, the emergency stop is only simulated (a real line needs its own safety circuit, independent of PLC, program and network); no source, general engineering knowledge
- 5.3 security: ufw does not protect ports published by Docker (new reference Docker, n.d., page opened and checked 2026-12-25); FUXA opens without a password (from `hmi/settings.js`, `secureEnabled` commented out; confirmed by the user on the running FUXA 2026-12-25)
- 5.3: the full sensors would need fail-safe wiring (points to 3.3)
- 5.1: fill accuracy measured, 259 of 260 bottles 500–510 ml, one 476 ml when the drink ran out (`run-20261212-172639.log`); replaces "exact even when the flow changes" (never tested); "garantohen", "pothuajse të gjitha temat"
- 4.2 + Tabela 14: lost FUXA writes 1–3 % (2/140, 3/140, 10/300) instead of 1–2 %
- 5.2 first ¶: says what is new compared with 4.2 (cause and lesson)

Suggested, not applied: test whether the I16 fix also solves problem 3 (several writes per click); the result could change 5.2, 5.3 and 6.2.

Length unchanged in LibreOffice (52 pages).

## Chapter 6 review (2026-12-25)

Citation (Alves et al., 2017, f. 6) checked again: correct. Approved by the user and written into the .docx (backup `report-before-ch6-2026-12-25.docx` in the session scratchpad):
- **Term:** "PLC reale" now only means a physical PLC (2.3, 3.2); the project's own PLCs are "PLC-të në OpenPLC Runtime" (Abstract, Tabela 8, 3.7, 4.2, 4.3, 6.1), so SIL is not mistaken for HIL
- 6.2: ordered by importance (security, fill check + reject station, shared Start / Stop, sensors, maintenance counters); the intro says why real hardware and the E-stop safety circuit are not in the list (possible only with a physical line; keeps the decision of 2026-12-13)
- 6.2: FUXA login added to security, fail-safe full sensors added to the sensors item, new closing sentence (the virtual line as a tool for learning and testing)
- "kryesisht në Ladder Diagram" -> "në Ladder Diagram" in 6.1 and the Abstract (all five projects contain only Ladder); 1.3 keeps it (the plan)
- Abstract: "no bottle lost" named for the labeler fault only

**Open before submitting:**
- [x] FUXA really opens without a password (5.3 and 6.2 depend on it): confirmed by the user on the running FUXA 2026-12-25
- [x] test whether the I16 fix also solves problem 3: yes, 2026-12-27 (section below)
- [x] page numbers of the contents and the lists of figures / tables, from a TextMaker PDF (2026-12-27: 35 of 58 were off, mostly by one page; now 58/58, 47 pages)
- [x] remove the yellow highlights (2026-12-27)

## Style review of chapters 1 and 2 (2026-12-26)

Wording only (repetition, formulaic phrases, vague claims); approved by the user and written into the .docx. No citation added; sources not read again. Backup `report-before-deslop-ch1-2-2026-12-26.docx` in the session scratchpad.
- 1.1: "zakonisht automatizohen" instead of "nuk mund të punojnë pa automatizim"; "shumicën e temave" as in 1.3 (was "pothuajse të gjitha")
- 1.2: "makinat shpesh vijnë nga furnitori"; the simulator is no longer introduced a second time
- 1.3: objective 3 points to the signals in 1.2 instead of repeating them
- 1.4: opening sentence and the three "Nga ana ..." openings removed; industrial paragraph rewritten; the simulator sentence that repeated 1.1 removed
- 2.1: first sentence removed; last sentence now points to 2.3 (testing) and 2.4 (faults)
- 2.2: ATmega2560 / LDmicro details and the repeated reason why commercial PLCs are closed removed
- 2.4: opening summary shortened, contribution stated once, SIL paragraph gives the reason first
- Percentages in 2.3 with a space ("75 %")

## Style review of chapters 3 to 6 (2026-12-26)

Wording only, same method as chapters 1 and 2; written into the .docx. No citation or measured value removed; sources not read again. Backup `report-before-deslop-ch3-6-2026-12-26.docx` in the session scratchpad.
- 3 and 6: opening paragraphs shortened, subchapters named by number; 3.1 and 5.1 without "Së pari / Së dyti ..."
- 3.2-3.6: repeated statements kept once (the simulator makes no decisions, FUXA and the simulator never talk directly, wires on a real line); explanations of sensor / actuator / terminal removed from 3.5
- 3.4: the two long paragraphs split (before "Ndalesa emergjente, përkundrazi" and "Alarmi mbahet me")
- 3.7: "PLC-të e tjera reale" -> "në OpenPLC Runtime" (missed in the term decision of 2026-12-25); the SIL definition points to 2.3 instead of repeating it
- 4: the 150 FUXA writes are named twice instead of three times; the lesson about the one-scan delay stays only in 5.1
- 5.1: fault reaction in the works of 2.1 is "not described in detail" (was "not described"), as in 2.1; "shkon përtej" -> "dallon"
- 6: the original plan of two machines stays only in 5.1; the closing paragraph is one sentence
- Terms: pako (not paketë), rezervuar tampon (not akumulues), spirale SET / RESET (not coil-in)

LibreOffice counts 51 pages (52 before the style reviews), TextMaker 47; page numbers redone 2026-12-27.

## Shared Start / Stop: problem 3 tested (2026-12-27)

The I16 fix also solves I13 (`docs/hmi/roadmap.md`, I13): 400 simulated clicks, 0 of 1 700 writes lost. Written into the .docx (backup `report-before-i13-2026-12-27.docx` in the session scratchpad):
- 3.6 and 5.3: the shared Start / Stop was not built because of problem 3, which is now shown to be solved
- Tabela 14 row 3: the test and its result; the lesson is now "test again after a fix whether the limit still holds"
- 6.2: a button in FUXA instead of "first test whether ..."; still to be tested with commands and the line running

3.7: the unit tests take "më pak se dy minuta" (was "vetëm disa sekonda"; 860 tests, 105 s on 2026-12-27).

After any later edit that moves a page, check the page numbers of the three lists again with a TextMaker PDF.

## Inputs and outputs, X / Y notation (2026-12-29)

The professor's project description asks for the inputs and outputs and their addressing. Written into the .docx (backup `report-before-io-tables-2026-12-29.docx` in the session scratchpad):
- 3.4: new Tabela 6 (filler, 17 signals); old Tabela 6-14 are now 7-15 (captions, text, list). Table numbers in the notes above are the old ones
- Shtojca A after References: Tabela A1-A4 (blow moulder 26, syrup room 13, labeler 20, packer 25 signals). All 101 names and addresses checked against `main.ld`. Captions A1-A4 are plain text, not SEQ fields: updating the list of tables in Word drops them
- 4.1: one sentence pointing to Tabela 6 and Shtojca A
- 3.3: Delta's X / Y against %IX / %QX. Sources read: Vela 2026b p. 5; Delta Electronics (2013), *ISPSoft user manual*, p. 1-2 (new in References; the year is from the PDF's metadata, 18.01.2013)
- New citations yellow, new table / appendix references red
- page numbers of the new entries: rewritten 2026-12-31 (see Tasks)
- the three translated terms are English since 2026-12-31 (see "English terms")
- [x] screenshots of the simulator panel (section below)

## Simulator screenshots (2026-12-29)

Text approved by the user and written into the .docx (backup `report-before-simulator-figures-2026-12-29.docx` in the session scratchpad); images `images/result/simulator-*-tab.png` and `simulator-syrup-room.png`, taken 2026-12-29 with the line running:
- 3.5: new Figura 3 (filler tab) with two paragraphs: the parts of the panel, then the machine; old Figura 3-11 are now 4-12 (captions, text, list). Figure numbers in the notes above are the old ones
- Shtojca B: Figura B1-B4 (blow moulder, syrup room, labeler, packer), one paragraph each. Captions B1-B4 are plain text, not SEQ fields: updating the list of figures in Word drops them
- page numbers of the new entries: rewritten 2026-12-31 (see Tasks)

## Ladder logic in 4.1 (2026-12-30)

Written into the .docx after `docs/report-ladder-plan.md` (backup `report-before-ladder-2026-12-30.docx` in the session scratchpad). No citations (own work); new figure references red.
- 4.1.1 Pjesët e përbashkëta: commands, watchdog, `Outfeed_Full` filter, Stop latch, transitions, alarms, FAULT. 4.1.2 Pjesët e veçanta: P controller (old text), `Product_Available`, three stations, label mark, oven counter
- Eight new figures (4, 5, 6, 8, 9, 12, 13, 14) from `images/ladder-*.png`, at most 9.3 cm high; old Figura 4 / 5 / 6 are now 7 / 10 / 11, old 7-12 are 15-20. Figure numbers in the notes above are the old ones
- 3.4: step decode (`EQ`) and transition rungs (`MOVE`) are separate rungs, as in the programs
- New styles "heading 3" and "toc 3"; contents and list of figures extended, page numbers rewritten 2026-12-31 (see Tasks)
- LibreOffice shows every caption as "Figura 1" / "Tabela 1" (it recalculates the SEQ fields wrongly, also in the old file): do not export the final PDF from LibreOffice

Wording revised the same day (user approved ten changes; backup `report-before-deslop-ladder-2026-12-30.docx` in the session scratchpad): repeats of 3.3, 3.4 and 3.6 removed, announcing sentences and "jo X, por Y" removed, openings shortened. New fact in the transitions paragraph: `Seq_Enable` = Auto and `Master_Enable`. Figures and numbering unchanged.

Second wording pass the same day (user approved; backup `report-before-humanizer-2026-12-30.docx` in the session scratchpad): transitions, alarms, syrup room, labeler and packer paragraphs now say what the machine does instead of "Rreshti i parë / dytë ...". No fact, figure or page number changed.

## English terms (2026-12-31)

Applied to the .docx (backup `report-before-english-terms-2026-12-31.docx` in the session scratchpad). Replaces the older term choices "spirale SET / RESET", "rezervuar tampon", "këmbana qendërzuese", "kapësja", "ruli i ngjitësit". Prof. Vela's lectures use rung, coil, timer, counter, jump and seal-in themselves.
- English now: rung, coil, network, power rails, timer, counter, jump, seal-in, interlock, rising / falling edge, edge detection, step decode, function block, bistable, handshake, setpoint, tag (FUXA), gain, unit test, buffer tank, virtual / real / constructive commissioning, coils and holding registers (Modbus), centering bell, gripper, glue roller, stretch rod, wrap bar
- First use: italics with a short Albanian explanation, then normal text; the Abstract explains its three terms (timer, counter, interlock) on its own
- Endings with a hyphen: rung-u, rung-ët (as in lecture 9), coil-i, timer-ët, counter-ët, interlock-et, setpoint-et, tag-et
- Stay Albanian: skanim, histerezë, sekuencer, tufë, kallëp, preformë, shtytës, nxjerrës, ngarkues; "bllokim" only for a jam and the file lock; "rresht" only for a row on a screen
- Figura 2: "numëruesi CTU" is now "counter-i CTU" (`images/figure-2-filler-states.svg` / `.png` and the picture in the .docx)
- Also fixed: "paketat" -> "pakot" (Tabela 9), "tavolinë" -> "tryezë" (packer)
- LibreOffice: 65 pages before and after, every heading and caption on the same page

## List page numbers (2027-01-01)

- Table of Figures and Tables: page numbers rewritten (42 of 43 changed) after the table notes and the two-line table captions moved the report from 61 to 65 pages. Pages taken from a TextMaker PDF export of the .docx and checked in a second export; the contents list was already right
- Table captions are now two lines ("Tabela 1" / title): do not update the list of tables automatically, it would keep only "Tabela N" and drop A1-A4. After a change that moves pages, rewrite the numbers by hand
- The PDF in the repo root (10:25) is older than these changes: export it again from TextMaker before the hand-in

## Table notes and fixes (2027-01-01)

- Notes ("Shënim.", Calibri 9 pt like the captions) under Tabela 1, 2, 3, 5, 6, 8, 10, 12, 14; rule: only for other people's data, own measurements or unexplained symbols
- Citations corrected: 1.4 credits Kampa & Michalski (f. 38-39) only with the problems in the physical implementation, the rest is own reasoning; 2.1 Muralidharan et al. (f. 5) built a physical model and found the filling time by trial and error (the paper does not say the program was tested)
- Tabela 2: SCADA for Muralidharan "Nuk përmendet"; Tabela 5: SCADA also reads the binary sensors, %QW0 remark moved into the note, column widths changed so the note stays on page 19; Tabela 7: "Shembuj skenarësh"; Tabela 9, 3.5, 3.7: "pa alarm defekti"; Tabela 13 row 1: Tabela 6 and Shtojca A added; Tabela 15: problems numbered 1-5
- 4.3: the line speed comes from the run of the whole line, not from the batch test of Tabela 12; Shtojca A: how to read (0,1 °C) and (0,01 bar)
- Checked in a TextMaker export: 65 pages, all page numbers in the three lists right

## Figure captions in APA 7 style (2027-01-01)

- All 24 figure captions now look like the table captions: "Figura N" bold on its own line, title in italics on the next, Calibri 9 pt, black, left-aligned. Above the figure as in APA 7, pictures left-aligned (user's decision, 2027-01-01; replaces the figure part of the 2026-12-23 rule)
- Tabela 6's caption now uses the caption style like the other tables; Figura 1 is 6 % smaller so that it stays on page 17 with its caption
- Do not update the list of figures automatically either (it would keep only "Figura N" and drop B1-B4)
- Checked in a TextMaker export: 65 pages, all page numbers in the three lists right

## Open questions

- ~~Results order: per machine or per topic~~ – by result (2026-12-12).
- ~~Where the FUXA setup steps after a fresh clone go~~ – dropped 2026-12-13 (user): not in the report.
- How the sections get written (full draft by Claude section by section, or outline + key points for the user to write): the user decides per task.
