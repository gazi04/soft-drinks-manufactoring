# Technical report – working notes

Working notes for the final technical report that goes to Prof. Pajtim Vela (course *Programimi në PLC*, master's SKIA). This file keeps decisions, tasks and open questions about the report; the design itself stays in `docs/project-report.md`.

## Files

| File | What it is |
| --- | --- |
| `PLC_SKIA_Projekt_RaportiTeknik_26171024_GazmendHalili.docx` | The report itself (university template, Word). The deliverable. |
| `docs/project-report.md` | Design source of truth; the report's content comes from here. |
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
  10. Vela (2026) – *Programimi në PLC: Ligjërata 1–12* (lectures)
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
  - Vela, 2026 (1.1 paragraph 3, the project task: a real industry scenario from raw material to finished product, with its PLC program): confirmed by the user against the course material, 2026-12-03 (lecture / slide not recorded).
- 2026-12-03: **Technologies (OpenPLC, Docker, Python + pymodbus, Textual, FUXA, Modbus TCP) are described only in chapter 3**, not in 1.2 (user's decision).
- 2026-12-03: **Chapter 1 trimmed** (user's decision): no figure in 1.2 (the architecture with OpenPLC, Docker, Ladder, Modbus goes to chapter 3; the "Sistemi ka tri shtresa" paragraph shortened to two sentences), **1.5 Scope and limitations removed** (scope → 5 Discussion, limitations → 5 Discussion + 6 Conclusion), an **opening paragraph** under "1 Introduction" before 1.1 (a chapter never starts directly with a subchapter).
- 2026-12-03: **Readers may have no technical background; IMRaD builds the report step by step** (user's decision): the Introduction uses plain words, no internal names (C1–C3, %MW, Cmd, step numbers, tag names); a technical term is explained the first time it appears; the details come later (Methodology, Results).
- 2026-12-03: **Subchapter headings are in Albanian** (the user wrote 1.1–1.4 in the .docx: "1.1 Prodhimi i pijeve freskuese dhe automatizimi i tij" …); chapter headings stay in English.
- 2026-12-04: **Chapter 2 = related work** (user's decision): existing similar projects and studies, not PLC theory. The theory sources (Petruzella, IEC 61131-3, Modbus, PAS HMI) are cited in chapter 3 where the design uses them.
- 2026-12-04: **Literature set for chapter 2 is final, no more searching:** 8 related works in three groups (Files table): (A) beverage / bottling with PLC + SCADA – Kiangala & Wang 2019, Muralidharan et al. 2021, Kumar et al. 2016; (B) OpenPLC – Alves et al. 2014, Alves, Morris & Yoo (optional); (C) virtual commissioning / digital twin – Lee & Park 2014, Mykoniatis & Harris 2021, Kampa & Michalski 2025.
- 2026-12-04: **Dropped:** Vidya et al. 2021 (*Automatic Beverage Making Process (PLC & SCADA)*, IJERT) – its abstract copies Kumar et al. 2016 almost word for word; Pandey et al. 2025 (*Automated Bottle Filling and Capping Plant*, IJEPE) – DOI on the PDF is a placeholder (`10.70504/xxxx`), obscure journal, Arduino not PLC. Both PDFs removed from `literature/`.
- 2026-12-04: **Reading status:** the 8 related works have been read in full; the notes with pages are under "Literature notes". The other sources in `literature/` (IEC 61131-3, the two Modbus documents, the PAS HMI paper) belong to chapter 3 and are not read yet; Petruzella is read only where a passage is cited (user's decision: the book is not read in full).
- 2026-12-06: **The report says how to set up FUXA from the GitHub repository** (user's decision): `hmi/` is git-ignored and the Modbus plugin sits in the Docker volume `fuxa-plugins`, so a fresh clone opens an empty FUXA. Steps: install the `modbus-serial` plugin (editor → Settings → Plugins), import `docs/hmi/fuxa-project.json` (`curl -X POST … /api/project`), reload, check with `demo_check.py` (D4 for all five PLCs). Source: `docs/project-report.md` section 8.6. Where in the report: not decided yet (suggestion: 3.6 Sistemi SCADA, or a short "how to run the project" part in chapter 6 / an appendix).
- 2026-12-03: **Captions follow the template:** figure and table captions below the object, template caption style, visible label in Albanian ("Figura", "Tabela"), Word SEQ fields "Figure" / "Table" so a Table of Figures can list them.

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
| 4 Results | Per machine: sequence, key rungs, test counts; line integration; HMI screens and trends; demo run | `docs/<machine>/progress.md`, test runners, screenshots, `docs/hmi/demo-script.md` |
| 5 Discussion | Expectations vs outcome (incl. the scope: option B committed, all five machines built – moved here from the removed 1.5), limitations (real hardware, reject station, line-wide Start/Stop, maintenance counters on the HMI), problems and fixes (`%MW` offset, I16, I18, late ticks, suspend → SAFE MODE), limitations, syllabus coverage table | `docs/project-report.md` 10–11, issue tables in `docs/hmi/roadmap.md`, progress logs |
| 6 Conclusion | Summary, goals met, future improvements (incl. the limitations above) | `docs/project-report.md` 11–12 |

**Chapter 1 Introduction (agreed 2026-12-02):**

1. 1.1 Soft drink production and its automation – the industry and why it is automated, the professor's task (a real industry scenario from raw material to product), the need for a simulator without hardware
2. 1.2 Project overview – the two flows (bottles, product), the five machines in the order a bottle passes them, in plain words ("shirit transportues", no C1–C3; Tabela 1), one PLC per machine and the hardwired signals, one closing sentence on the simulator and SCADA pointing to chapter 3; no figure, no technology list (chapter 3)
3. 1.3 Goals and objectives – one main goal + six objectives (five machines, Ladder Diagram, one line, testing without hardware, SCADA, course topics: "most topics used, the rest at least mentioned"); from `docs/project-report.md` section 1 in plain words
4. 1.4 Significance of the project – industrial (PLC, communication, operator supervision in one system), educational (course topics used together on a real problem), practical (testing without hardware; simulation reduces problems on the real line but does not remove them)

Opening paragraph under "1 Introduction" (before 1.1): what the chapter covers, design / tools / implementation in chapter 3.

Template check: topic = 1.1 + 1.2, goals and objectives = 1.3, significance = 1.4. No "structure of the report" subchapter and no 1.5 Scope and limitations (both removed by the user).

**Open for the map:** Results ordered **per machine** (five subsections, long but clear) or **per topic** (sequencers, analog control, interlocks, communication, HMI; shows the syllabus better)?

## Tasks

- [x] References section in the .docx
- [x] Report title on the cover page
- [ ] Content map: review the draft above, decide the Results order, detail subsections / figures / tables per section
- [x] 1 Introduction – written in the .docx (2026-12-03): opening paragraph, 1.1–1.4
  - [x] 1.1 written (in the .docx)
  - [x] 1.2 written (2026-12-03, in the .docx): text rewritten for non-technical readers, Tabela 1 + caption (Figura 1 removed)
  - [x] Chapter 1 opening paragraph (2026-12-03)
  - [x] 1.3 Goals and objectives (2026-12-03)
  - [x] 1.4 Significance of the project (2026-12-03)
  - [ ] Delete the template's example logo + "Test / Udhezime" table (now under 1.4; captions now read "Figure 1" / "Table 2"; still in the .docx 2026-12-06)
  - [ ] 1.2 still technical (suggested, not applied): Tabela 1 column "Vlera kryesore analoge" (drop or rename "Çfarë kontrollohet"), machine names without "e" in the table ("Makina fryrjes" …) (typo "Nivelt" fixed by the user, seen 2026-12-06)
  - [x] 2026-12-03: "Çdo makinë ka PLC-në e vet…" rewritten in plain words (no "sensori i mbushjes", "memorien", "PLC-të" chain); 1.4 "plotësisht" dropped
  - [ ] Empty paragraphs between paragraphs (uneven gaps)
  - [ ] 1.1 left open by the user (2026-12-03, "looks okay"): typos "më pë përdorur", "Petruyella" and the double space fixed by the user (seen 2026-12-06); still open: font Times New Roman 11 (Normal style) instead of the template's 12; optional: one SCADA sentence, one term for the drinks, document language Albanian
- [ ] 2 Literature review
  - [x] Literature collected in `literature/` (2026-12-04): 8 related works, Vidya 2021 and Pandey 2025 dropped
  - [x] Read the 8 papers in full, note the passages + pages to cite ("Literature notes", 2026-12-04)
  - [x] Add the related works to References (APA 7), 2026-12-04: 8 entries written into the .docx in alphabetical order (18 references in all), same format as the others. Missing details from Crossref: OpenPLC 2014 = doi:10.1109/GHTC.2014.6970342; ICSS 2017 = *Proceedings of the 3rd Annual Industrial Control System Security Workshop*, pp. 1–6; Mykoniatis & Harris = 32(7), 1899–1911. Author name of the OpenPLC 2014 paper written as "Alves, T. R." (Crossref has the family name "Rodrigues Alves"; Alves' later papers use "Alves"). Backup of the .docx before the change: scratchpad `report-before-refs-2026-12-04.docx`.
  - [x] Wording of where the project fits: SIL (Mykoniatis & Harris, Kampa & Michalski terms), written in 2.4 on 2026-12-05; 2.3 links SIL to Lee & Park's constructive commissioning
  - [ ] Read the chapter 3 sources (IEC 61131-3, Modbus specification + TCP guide, PAS HMI) when chapter 3 starts
  - [ ] Draft chapter 2 (opening ¶, A, B, C, closing ¶)
    - [x] Opening ¶ (inserted by the user)
    - [x] 2.1 inserted into the .docx 2026-12-04 (5 ¶, replaced the English placeholder; backup `report-before-2.1-2026-12-04.docx` in the session scratchpad). Open: "dhe" in running text vs "&" in parentheses; user to check "Asnjëri … nuk përshkruan në detaje" and Kumar's "dërgon për paketim" (Kumar f. 78/80)
    - [x] 2.1 verified against the papers 2026-12-05, 5 fixes applied: Kumar ladder f. 80, 84 (not 79); Kumar SCADA animation f. 78, 84; Muralidharan Delta PLC + working model f. 3–5; Kiangala: the line was simulated in ZENON SCADA (f. 725), so not "no model"; closing ¶ testing sentence per paper (Kumar does not say how it was tested). Fault claim checked: Kumar f. 84, Muralidharan f. 5, Kiangala f. 728 ("faults … not controlled"). Optional sentence citing Kiangala f. 728 not added
    - [x] 2.2 in the .docx 2026-12-05 (4 ¶, pasted by the user; I removed two leftover "**", put *Human–Machine Interface* and *setpoints* in italics and removed ¶5). Decisions: the comparison with the project's layout (one PLC per machine + one HMI, like Alves 2017 lab) goes to 2.4; the Modbus security weakness (accepted on a closed local network) goes to chapter 5; years 2014 / 2017 named; no lead-in sentence to 2.3
    - [ ] Chapter 3: the version paragraph removed from 2.2 (v3 end of life, archived 2026-04-04, replaced by v4; v4 by Autonomy Logic, runs IEC 61131-3 programs on ordinary computers, Docker, separate Editor v4; the project uses Runtime v4 + Editor v4) with its 2 sources (Literature notes B3) added to References then; the existing Autonomy Logic docs entry becomes n.d.-a
    - [x] 2.3 in the .docx 2026-12-05 (4 ¶, replaced the English placeholder, no empty lines between ¶ like 2.1; backup `report-before-2.3-2026-12-05.docx` in the session scratchpad): every claim checked against Lee & Park, Mykoniatis & Harris (by section), Kampa & Michalski
    - [x] 2.4 in the .docx 2026-12-05 (summary ¶, Tabela 2 with 6 works + this project, 6 columns: PLC type in brackets after the number, SCADA column widened; ¶ on where the project fits: SIL in Mykoniatis / Kampa terms, model at sensor / actuator level per Lee & Park f. 213, 100 ms cycle, 45 fault scenarios (`scenarios.SCENARIOS`: blow moulder 13, packer 10, labeler 8, filler 7, syrup 7; update the number if scenarios change), limitation per Kampa f. 38–39 → chapter 5). Caption SEQ "Table", stored value 2; Word gives 3 until the template table "Test / Udhezime" is deleted (LibreOffice shows every SEQ as 1). Backup `report-before-2.4-2026-12-05.docx` in the session scratchpad. **Chapter 2 complete.**
- [ ] 3 Methodology
  - [x] Structure agreed and written into the .docx 2026-12-05 (headings 3.1–3.7, style para8, each with an English placeholder note; the template's three guide lines replaced; backup `report-before-ch3-headings-2026-12-05.docx` in the session scratchpad): opening ¶; 3.1 Mjetet e përdorura dhe arsyet e zgjedhjes; 3.2 Arkitektura e sistemit; 3.3 Ndërfaqja standarde dhe lidhjet ndërmjet makinave; 3.4 Metoda e programimit të PLC-ve; 3.5 Simulatori i fabrikës; 3.6 Sistemi SCADA; 3.7 Metoda e testimit
  - [ ] Read Modbus spec + TCP guide (before 3.2/3.3), IEC 61131-3 (before 3.4, read 2026-12-09), PAS HMI paper (before 3.6, read 2026-12-09)
  - [x] Figures: architecture diagram (3.2, Figura 1), one state diagram (3.4, Figura 2: filler, 2026-12-09)
  - [x] Draft opening ¶ and 3.1–3.7 (done 2026-12-09)
    - [x] Opening ¶ (written by the user, 2026-12-09)
    - [x] 3.1 in the .docx 2026-12-09 (backup `report-before-3.1-2026-12-09.docx` in the session scratchpad): criteria ¶, Tabela 3 (tool / version / role; caption SEQ "Table" stored 3), OpenPLC v3 EOL → v4, Docker, Modbus TCP (Modbus Organization 2012 p. 2: application layer, client/server, de facto since 1979, port 502), simulator (Lee & Park p. 213; pymodbus and Textual docs self-descriptions checked 2026-12-09), FUXA (docs: "web-based … SCADA, HMI", "Modbus RTU/TCP"), alternatives. References: "Autonomy Logic (n.d.) OpenPLC documentation" (Autonomy Edge) replaced by the openplc-runtime GitHub repo; "thiagoralves (n.d.) OpenPLC_v3" added. **Open:** the alternatives sentence (ISPSoft / Factory I/O Windows only, CODESYS 3 / 4 limits, 2 h demo) has no source and is highlighted yellow – confirm on vendor pages or shorten
    - Pymodbus "latest" docs show 3.16.3; the reference keeps 3.16.1 (the version used)
    - [x] 3.2 in the .docx 2026-12-09 (backup `report-before-3.2-2026-12-09.docx` in the session scratchpad): three layers + Figura 1 (architecture, full text width, caption SEQ "Figure" 1), closed loop 100 ms (`simulator/config.py` TICK_S), SCADA reads state / writes commands, simulator and FUXA never talk, Modbus client/server (Modbus Organization 2006 p. 2, port 502 p. 6), six containers on one Docker network + simulator on the host via host ports, Editor 8443 → own loopback IP, Tabela 4 (ports and addresses, caption SEQ "Table" 4). `docs/project-report.md` sections 1, 3, 6.1 corrected the same day: the simulator is a host process, not a container
    - [x] 3.3 in the .docx 2026-12-09 (backup `report-before-3.3-2026-12-09.docx` in the session scratchpad): same layout on every PLC; IEC addressing (IEC 2003 p. 36: % + location + size prefix; p. 37: Table 15 I/Q/M, X/W; manufacturer specifies the mapping); Modbus four tables, discrete inputs / input registers read-only, coils / holding registers read-write (Modbus Organization 2012 p. 6) → sensors in %MX / %MW (OpenPLC %IX not writable by a client: project observation, %MW0 = HR 1024 verified by test); Tabela 5 (memory layout, caption SEQ "Table" 5); signals between machines (full sensor to the upstream machine, Blocked / Starved, Product_Available, E-stop), simulator as the wires, active-high, heartbeat 1 s / 3 s → alarm %MX5.3. Citations highlighted yellow, table refs red (user's convention since 2026-12-09)
    - [x] 3.4 in the .docx 2026-12-09 (backup `report-before-3.4-2026-12-09.docx` in the session scratchpad): method in four steps (I/O list → state diagram → ladder roadmap → stages, test before the next stage); LD per IEC 2003 (p. 139 networks like relay rungs between power rails; p. 140 contact = AND with the variable, coil stores the left link; p. 142 SET / RESET coils; p. 141 networks top to bottom); scan (Petruzella 2017 p. 6) → compute a value above its users (filler `Jobs_Done` bug), last writer wins (MOVE 900 last); program sections + FB_Motor / FB_Valve; sequencer: SFC steps / transitions (IEC p. 84), standard FBs = bistables, edge detection, counters, timers (p. 77–81) → no sequencer instruction → `Step` + EQ + MOVE, numbered 0/10/15/20/900, two sequencers in packer / blow moulder; Figura 2 (filler state diagram, `images/figure-2-filler-states.svg` → PNG with `rsvg-convert -z 2`, caption SEQ "Figure" stored 2, media/image3.png, rId12); timers TON / TOF definition (IEC p. 12, 1.3.56), TP (p. 81), CTUD (p. 80), uses (labeler 2 s / 3 s filter, door TP, packer blower TOF 30 s, CTU, CTUD packs in the oven); modes, Manual + 10 s jog watchdog, Stop latch at safe points, E-stop → `Master_Enable` (MCR replacement); alarms (5 s index jam, 10 s fill, SET / RESET only when the cause is gone, 900, warnings 2 min, waiting ≠ fault). Delta's SQO not named (no source)
    - [x] 3.5 in the .docx 2026-12-09 (backup `report-before-3.5-2026-12-09.docx` in the session scratchpad): one process, one class per machine + conveyor objects, sensor / actuator level, pure physics, only the link module knows Modbus; tick loop six steps, one link per PLC (a dead PLC = outputs OFF, reconnects); timing (PLC 20 ms scan vs 100 ms tick, deadline sleep 98–102 ms, sub-steps ≤ 0.1 s, pulses held one tick, slow tick > 0.3 s); physics (levels, first-order temperatures, conveyor slots, COOL 29 s vs 60 s timeout, buffer draw ×30 time compression); Tabela 6 (machine / modelled / fault examples / scenarios 13-7-7-8-10, caption SEQ "Table" stored 6); audit (bottle objects, packs, preforms); command queue + 45 scenarios (no Reset / Start from a scenario); panel = engineer's test bench, never commands / modes / setpoints; one writer per address + OS file lock per PLC. No new citations (3.1 / 2.3 / 2.4 already cite Lee & Park, pymodbus, Textual); all numbers from `docs/project-report.md` 7, `docs/simulator/design-notes.md`, `config.py`, `scenarios.SCENARIOS`
    - [x] 3.6 in the .docx 2026-12-09 (backup `report-before-3.6-2026-12-09.docx` in the session scratchpad): FUXA as a small SCADA (5 devices, never talks to the simulator, 287 tags generated from the address maps 44/48/53/71/71, checked by a test, project as JSON in git); PAS principles (Hollifield & Perez 2012, printed page = footer "Page N": p. 6 high performance list incl. gray backgrounds, limited colour, trends, hierarchy, no animation except alarms, minimise data entry mistakes, moving conveyors listed as distracting; p. 9 bright colours for abnormal, colour never the sole differentiator, green = on is improper; p. 10 brighter = on, darker = off; p. 12 lack of trends; p. 13 trends embedded; p. 15 four-level hierarchy; p. 16 L1; p. 17 L2 / L3; p. 18 L4); Tabela 7 (screens and their level, caption SEQ "Table" stored 7); two deliberate deviations named: green for Running, slot animation of conveyors; trends on separate screens (not embedded) named as a difference without a reason; commands as short writes, setpoint limits, Manual buttons, no line-wide Start (FUXA 1.3.5, issue I13); 42 alarms, Ack vs Reset; DAQ on 25 values, 18 charts. ISA-101 not mentioned (not read, decision 2026-12-02)
    - [x] 3.7 in the .docx 2026-12-09 (backup `report-before-3.7-2026-12-09.docx` in the session scratchpad): SIL in practice (Kampa & Michalski 2025 p. 36, PDF p. 2: SIL runs the controller code in simulation without physical hardware → early detection of logical errors, testing of control algorithms, behaviour in various operating scenarios); programs always run in OpenPLC Runtime, only the plant simulated; Tabela 8 (test levels: unit tests, ladder stage scripts, offline check, closed loop, 45 fault scenarios, SCADA tests, pre-demo check; caption SEQ "Table" stored 8); unit tests without PLC (local pymodbus server); stage scripts write sensors / commands, check outputs, PASS / FAIL, exit 0 / 1, one command per machine, quick variant (example: filler jam 5 s → FAULT, Start ignored, one Reset → IDLE); test rules (0.1 s after a step change, blocking sensor first, release forces; one-scan rules invisible over Modbus); offline check `tools/ladder` for the blow moulder incl. planted bugs, real PLC has the last word; closed loop (20 bottles, 2 packs, no audit warning, empty after Stop) + scenarios (alarm at the right time, outputs off, Reset refused while the cause lasts, restart); `test_hmi_tags.py` offline / live, browser checks, `demo_check.py`. No counts (chapter 4). **Chapter 3 complete.**
- [ ] 4 Results (needs the screenshots below)
- [ ] 5 Discussion (numbering fixed in the .docx: Discussion 5, Conclusion 6)
- [ ] 6 Conclusion (incl. future work from `docs/project-report.md` section 12)
- [ ] Abstract – last, after all sections above (150–250 words)
- [ ] Figures and tables captioned, Table of Figures and Tables inserted (the template's two lists are placeholder text "No table of figures entries found.", not fields: References → Insert Table of Figures, once for "Figure", once for "Table")
  - 2026-12-03: Figura 1 and its caption removed from 1.2 again (user: the architecture belongs in chapter 3); Tabela 1 stays. Earlier note: "Figura 1. Arkitektura e sistemit: simulatori, pesë PLC-të dhe FUXA, të lidhura me Modbus TCP" (below the figure), "Tabela 1. Makinat e linjës" (below the table, as in the template); Word captions with SEQ fields "Figure" / "Table"; the figure was made inline (it floated at a fixed page position). Rendered 2026-12-03 (LibreOffice installed; render: `soffice --headless --convert-to pdf` in the scratchpad, then `pdftoppm`).
  - Architecture figure for chapter 3: `images/figure-1-architecture.svg`, drawn 2026-12-03, redrawn 2026-12-09 for the full 16.5 cm text width (960 × 500 px, text ~8–12 pt; ports and C1–C3 removed, layer column dropped), in the .docx as Figura 1 in 3.2 (Albanian labels; PNG: `rsvg-convert -z 2 images/figure-1-architecture.svg -o images/figure-1-architecture.png`)
- [ ] HMI screenshots per screen (`docs/hmi/screenshots/`, HMI stage 7.3, not taken yet)
- [ ] Write the FUXA setup steps for someone who clones the GitHub repository (decision 2026-12-06, `docs/project-report.md` 8.6); place still open
- [ ] Before submitting: set the "Retrieved …" date of the four web sources to the day they were last opened
- [ ] Before submitting: update the Table of Contents (right-click → Update Field)
- [ ] Verify references: Petruzella in WorldCat, formats against apastyle.apa.org reference examples (ZoteroBib for a second opinion on the web and book entries)
- [ ] Keep `literature/` out of git (not in `.gitignore` yet)
- [ ] Presentation (separate from the report)

## Open questions

- Results order: per machine or per topic (see the content map).
- Where the FUXA setup steps after a fresh clone go: 3.6, chapter 6 or an appendix (decision 2026-12-06).
- How the sections get written (full draft by Claude section by section, or outline + key points for the user to write): the user decides per task.
