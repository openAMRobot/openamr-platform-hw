# Power calculation, rev24 (DRAFT)

> State in package rev 4.6 (28 December 2026): this paper was written for package rev 4.4 against the electrical BOM 7.17-K v5.3 and is carried as a DRAFT for the electrical lead. It is PRELIMINARY: not released for build and not a basis for making, cutting or wiring. Input since then: schematic v2 (8 sheets) and the electrical BOM 7.17-K v5.4 (17 Dec 2026) of the electrical lead, and for package rev 4.6 the electrical BOM v5.6 (proposal of the design team); where they differ from this paper, the difference is listed for the electrical lead (list of mismatches, delivered with the release report) and nothing is decided here. Layout of package rev 4.6 issue 7: the breaker block in the front bay has 10 positions and is PRELIMINARY, because the room for its wiring is not proven (open points register OP-149); power distribution (decisions of the owner of the design of 20 December 2026 for package rev 4.6; status Prototype candidate): power distribution block Weidmueller WPD 100 2X25/6X10 GY (1561910000) on a 35 mm DIN rail on XB-01 in the arch and pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row; main fuse F0 Blue Sea 5112 (110 A, Class T) in the holder 5007100, before -QS1; charge path with the SB50 inlet and the breaker -Q17 (5SY4132-7, C32), tap on the battery side of -QS1; the DC bus bars Blue Sea Systems 2301 and 2304 and the feed block Siemens 5ST2503 are not used; the key switch -QS1 is the Blue Sea 6004 behind the rear panel. Where this paper names a soldered board, a part that is soldered in assembly or another lift controller than the NUCLEO-G491RE, the release notes of this package hold (no soldering in assembly or service). Made parts of this layout: XB-01 (bracket of the DIN rail of the power distribution block Weidmueller WPD 100): PRELIMINARY (the places of the DIN rail of the distribution block -X1 and of the two cable tie mounts on this bracket are not final: the tool access to the clamp screws of the block is not measured, the routing of its conductors into the clamps of the block is not final and the cable tie mount is a candidate type (to confirm by the electrical lead). The four rivet nut holes of the main face follow these places); QB-01 (angle of the breaker rail): PRELIMINARY (the placement of the breaker block in the front bay is not final; the state stays as it is until the electrical lead confirms, by 9 January 2027): both sheet parts are fully drawn and shipped, and neither is made before the written release (numbered note and title block status of the drawing; the mechanical BOM and the sheet metal request carry the same status; decisions K-36, K-112). The feed block Siemens 5ST2503, its rail and its two end clamps are no longer part of the design (decision number 4 of the owner of the design of 20 December 2026); the DC bus bars Blue Sea Systems 2301 and 2304 are not used from package rev 4.6 on. Harness: this paper was written on the preliminary harness of an earlier revision. The harness papers of package rev 4.6 in this folder (wire list, labels, formboards, routing views, assembly steps) replace every route, cut length, fixing point and connector position of this paper; where they differ, the papers of rev 4.6 hold. The harness of rev 4.6 is PRELIMINARY and not released for build. Statement of the harness engineer at the hand-over (its lists "fail" and "open" are printed in the annex to OP-203 of the open points register): The harness check of rev 4.6 does not end with zero FAIL. The harness engineer names 12 places of the harness build that are not solved, each with its cable (listed in the open points register of the package); one place can cover more than one row of the check, so 12 is not a count of rows; nothing was relabelled. The independent harness check of the official run has 3 FAIL rows in configuration A1 and 7 in B1: A1: C09 bend under the data sheet radius at the turn into the power lane at the front lane yoke, C53 bend under the data sheet radius at 2 places at the chain end cover UPR-J03-2; B1: C108 no route in the path data of this build (rule IN3), C109 no route in the path data of this build (rule IN3), C110 no route in the path data of this build (rule IN3), C111 no route in the path data of this build (rule IN3), C09 bend under the data sheet radius at the turn into the power lane at the front lane yoke, C53 bend under the data sheet radius at 2 places at the chain end cover UPR-J03-2. The list of the harness check has 877 rows for A1, B1 and B1 with the Thor option kit together: 49 are cured in issue 7 and 828 stay open, each with its owner and its reason. The rows that the check itself leaves open are not failures of a rule: they wait for a fact that is not in the data (a terminal, a cable type, a route end point that the electrical lead has not drawn or confirmed) or for a check that is not finished; such a row is never counted as passed. Nine of these rows are open for another reason: the rows on the separation of the cable classes (sections X1, X2, X3, X4, X5, X6, X8, X9 and X10; a power cable against a cable of another class; in each of the nine sections a cable of the safety circuit with the function "emergency stop" or "safety RESET" or "safety control loom" is among the cables closer than the rule value to a power cable, by a calculation on the cable paths of the model with the method of the check; the text of each row gives the number of such pairs and the closest of them in its section) print clear distances below the rule value of 30 mm; the smallest is -6.9 mm in section X1, where the two tubes of the model overlap; these rows are not accepted and not passed, and they wait for the electrical lead (9 January 2027). One more place is not among these rows: the check counts it under the row of section X7 (energy chain), reported without a FAIL, but it lies outside the chain, 96 mm of C07 and 81 mm of C09 behind the moving end of the chain, at the guide point DU-3 of the chain bracket with duct UPR-J02, below the chain end cover UPR-J03-2, inside the boxes of the sections X8 and X9; there the route of the emergency stop cable C19 and the routes of the power cables C07 and C09 run through one another and the tubes overlap by 6.0 mm in the model, in A1 and in B1; this place is not accepted and not passed, and it waits for the electrical lead (9 January 2027) with the nine rows; the row of section X7 has no FAIL because a separating part is declared for the chain (chain separators, part igus 21.1), and that part is not confirmed (the separator of the chain and the shelf between its two layers are open, open point OP-159); inside the chain the emergency stop cable C19 is 1.7 mm from the power cable C31. The harness is PRELIMINARY: the routes are given as routing only and no cable is cut or built from it; the rows of the stop, brake, contactor and charge circuits are a copy of the schematic of the electrical lead and are not to be built before the electrical lead confirms them in writing. As from issue 2 of rev 4.5 on, no cable is released for cutting; every cable with a body has the cutting state "hold" or "not for build".


> Package rev 4.4, electrical BOM 7.17-K v5.3 (16 Dec 2026, 17:07): Architecture E. Safety relay Pilz PNOZ s3 750103; K1 and K2 = 2 x ABB AF26-30-00-11 with CA4-01 and CA4-10 (one CA4-01 each; one CA4-10 on K1 and two on K2); SD-50B-24 feeds the PNOZ through a 0.5 A fast fuse in a DIN fuse terminal and an overvoltage cut-off (type to follow, 22.5 mm reserved), and the brakes through the K1 and K2 NO auxiliary contacts in series; direct switch-on without a bypass resistor; Siemens 5SY4 breakers per the breaker map in the protection schedule (issue of this package: `Protection_schedule_rev4.6_DRAFT.md`). Wiring draft, written in the rev 4.4 round (issue of this package: `Wiring_step_by_step_rev4.6.md`; a draft as well, not an instruction for build). Places changed in package rev 4.4 (no device, rating, contact or connection is changed): the upper emergency stop, the USB hub and the screen supply sit in the lift-top enclosure UPR-J01 (rear module UPR-J01-R, front module UPR-J01-F, two lids); the USB hub stands on the aluminium plate HSP-01 on four polyamide spacers (owner decision O-7; open points register OP-17, OP-95 and OP-122); the negative stud bar sits on PT-01 rev E; K1 and K2 are 119.5 mm deep with a front CA4 block; the regeneration resistor HS100 has its place on bracket HSB-01 (hold point: the bracket is fitted, the resistor only after the release by the electrical lead; bare seat 69 x 51); the charger ends at 27.6 V (3.45 V per cell) and the Daly BMS cell overvoltage stays at 3.65 V as backup (set at the factory per order, adjustable in the Daly app); the lift homes to its internal bottom switch and no limit switch is wired. Where a table of this draft still gives an earlier place, route, length, rating or fuse name, that is the state of rev 4.3, not valid for rev 4.4 (owner: electrical lead). Superseded statements of earlier revisions are only in the History section at the end.

Status: DRAFT for the electrical lead. Not released for build and not for powered work. Rev 4.4 does not make this paper buildable. The harness is deferred in rev 4.4 (decision W5-13, open points register OP-42): this paper is not a basis for cutting cables or for connecting anything. Contradictions between the documents and the files of the electrical lead are stated once, in `Wiring_step_by_step_rev4.6.md`, section 7 (X-1 to X-13), with both values and no choice. Points X-1 to X-13 named in this paper are those of that section.
Written 16 Dec 2026 for package rev 4.1 and carried; status and known facts corrected for package rev 4.4 on 17 Dec 2026, after the trade review "electrical assembly". Configurations A1 and B1. All figures are calculated or estimated. None is measured.

Marks: [DS] datasheet or supplier page with URL, [DOC] project document, [EST] estimate or calculation of the electrical review, [STD] standard value quoted from memory by the review (IEC 60204-1:2016 Table 6, PVC 70 C conductors, 40 C ambient; not re-checked).

Tables are taken from `15_Role_reviews/electrical_review.md`, section 2. This draft replaces the rev23 compute calculation, which still used the 240 W converter of rev23 and a 29.2 V maximum.

---

## Package rev 4.6: what changes in this paper

Design changes of the owner of the design of 20 December 2026 for package rev 4.6 and his solderless decision of the same day, as far as they touch this paper. Each line ends with its status word (Verified design, Implemented change, Prototype candidate, Awaiting physical validation, Production-approved; nothing is Production-approved). The other sections of this paper are the text of the earlier revision and were not written again: where they differ from the lines below, these lines, the release notes of package rev 4.6 and the harness papers of package rev 4.6 hold. Nothing was built, wired or measured by the design team. The design team describes the stop, brake, contactor, watchdog, motor enable, charge inhibit and lift permit functions; it does not define or change them. The Pilz/ABB hardware stop chain never depends on the STM32 or the modules below; Y32 stays diagnostic only.

- Power distribution (design change 1): Power distribution block Weidmueller WPD 100 2X25/6X10 GY (1561910000) on a 35 mm DIN rail; pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row (accepted by the owner as a known risk at 24 V DC, up to 63 A). Main fuse F0: Blue Sea 5112 (110 A, Class T) in the holder 5007100, before -QS1. The DC bus bars Blue Sea Systems 2301 and 2304 of package rev 4.5 issue 3 are not used. XB-01 (rev D in this issue; rev C when decision K46-5 was taken) carries a perforated DIN rail 35 x 7.5, 125 mm long, with the WPD 100; its four M4 rivet nuts move to whole millimetres; outline, bends, cheeks and the fixing to ZB-01 stay; XB-01 is not load-bearing (decision K46-5). The rows of the harness that follow this change are built only after written confirmation by the electrical lead (decision K46-2). The feed terminal 5ST3768 has no place in the model: it needs 16.8 mm and 15.0 mm are free above the breakers. Nothing is moved in this release: the cables C61 and C64 land on the feed terminal 5ST3768 as drawn, and no connection, contact assignment or logic of the safety circuit is changed. The proposal (feed of the pin busbar through the line terminal of the first breaker, 5ST3768 dropped) is a question to the electrical lead; if he accepts it, the landing point of C61 and C64 moves to the line terminal of the first breaker in a later release, and he says with his answer whether that is a change of a connection of the circuit (decision A15 of the owner of the design of 21 December 2026; decision A8 of the owner of the design of 22 December 2026; open points register). Status: Prototype candidate.
- Charge path (design change 4): SB50 inlet, breaker -Q17 (Siemens 5SY4132-7, C32), tap on the battery side of -QS1 between F0 and -QS1. Built only after written confirmation by the electrical lead (decision K46-2). Status: Prototype candidate.
- Leads and rails (design change 5): Daly BMS leads as design change 5 asked for them: P- 7 AWG, 700 mm, M6/M8; B- 7 AWG, 200 mm, M6/M6. From package rev 4.6 issue 4 on both leads are 4 AWG at the same lengths, P- 700 mm and B- 200 mm (supplier data of 22 Dec 2026 (Daly); decision A9 of the owner of the design of 23 December 2026), and the lug size M6 at the BMS end of design change 5 is not the present state: the terminal size at the BMS end, M6 or M8, is open with the electrical lead (open points register OP-342). The ring terminal at the pack end of the B- lead is to confirm by him for the 4 AWG lead (OP-344). Charger lead 12 AWG with SB50 contacts 5915. DIN rails, read as lengths to buy per bay: front bay 231.0 mm (about 220 mm asked as a minimum), rear tower 152.0 mm and 119.0 mm in two rails (about 165 mm asked as a minimum; no single rear rail is 165 mm long; decision K46-4). Status: Implemented change.
- Option B bench robot (design change 11): Lead-acid battery and ZBLD drives: two DC breakers Siemens 5SY4110-7 (C10), one per drive, so that each drive can be cut on its own; they move to robots 1 and 2 later. On the ZBLD drives FWD/REV to COM means run, so there are no pull-downs there. Written into the Option B wiring. State of rev 4.6 issue 3 (addition 3 of the owner of the design of 22 December 2026): The per-drive DC cut-off (2 x Siemens 5SY4110-7) is not fitted yet (statement of the electrical lead of 21 and 22 December 2026): no powered base motion before it is fitted and tested. Status: Prototype candidate.

Open questions of these changes, most of them one measurement or one yes or no for the electrical lead: open points register, entries OP-223 to OP-509.

No figure of this calculation was changed for package rev 4.6. The sum of the real continuous currents of -Q11 to -Q16 against the 63 A of the pin busbar is a measurement of the electrical lead (OP-233).

Option B bench robot (design change 11; Prototype candidate): two DC breakers Siemens 5SY4110-7 (C10), one per wheel drive, in the plus conductor of each drive, at the places that schematic v2, sheet 2, draws as "-F-L 10 A" and "-F-R 10 A" (to confirm by the electrical lead, OP-238); they are bought once, are the type of BOM line MCB-C10 and move to robots 1 and 2 when the bench robot is retired. On the ZBLD drives FWD/REV to COM means run, so no pull-downs are fitted there. Conductor size and the current of the drive: to confirm by the electrical lead; no figure is calculated here. The supply wiring is described in Wiring_and_fixing_rev24_DRAFT.md, section "Package rev 4.6: what changes in this paper".


## 1. Input data

| Item | Value | Mark and source |
|---|---|---|
| Battery | 8S LiFePO4, 105 Ah, 25.6 V nominal, 2.69 kWh | [DOC] FACTS; energy [EST] 105 Ah x 25.6 V |
| Voltage points | 20.0 V (2.5 V per cell, under load), 25.6 V, 27.6 V (charge limit) | [DOC] FACTS, design brief of the owner, section 4.1 |
| Hub motor ZLLG80ASM250-L-B | 24 V, rated 6.5 A, peak 19 A, 5.5 Nm rated, 16 Nm peak, 200 rpm | [DS] project file `openamr-platform-hw/datasheets/ZLTech/wheel_ZLLG80ASM250/ZLLG80ASM250-L-B2 V1.01 double-shaft.pdf` |
| ZLAC8015D | input 20 to 48 V, 15 A rated, 30 A peak per axis, over-voltage 75 V, under-voltage 16 V | [DS] project file `openamr-platform-hw/datasheets/ZLTech/drivers/ZLAC8015D_Manuals/ZLAC8015D Manual Version 1.03-20240325.pdf`, section 2.1 |
| Hub motor brakes | 24 V, 12.5 W each | [DOC] decisions.yaml line 542 |
| SD-50B-24 | input 19 to 36 V, output 24 V 2.1 A | [DS] https://uk.rs-online.com/web/p/dc-dc-converters/6783571 |
| RSD-60G-5 | input 9 to 36 V, output 5 V 12 A, 60 W, efficiency 88 to 89 % | [DS] https://pdf.elecfans.com/MEANWELL/RSD-60G-24.html |
| reComputer Robotics J401 (J4011) | input 19 to 54 V on XT30(2+2); recommended adapter 19 V 4.74 A (90 W) | [DS] https://wiki.seeedstudio.com/recomputer_jetson_robotics_j401_getting_started/ |
| RSD-300B-24 | input 16.8 to 31.2 V continuous, 14.4 to 33.6 V for 1 s; output 24 V 11.3 A, 271.2 W; efficiency 89 %; inrush 45 A typical; overload limit 105 to 135 % | [DS] https://manuals.plus/mean-well/rsd-300-series-railway-single-output-dc-dc-converter-manual |
| Jetson AGX Thor dev kit | Micro-Fit input 9 to 28 V, up to 8 A | [DS] https://docs.nvidia.com/jetson/agx-thor-devkit/user-guide/0.1.0/hardware_layout.html and https://forums.developer.nvidia.com/t/voltage-input-for-nvidia-jetson-agx-thor-development-kit-power-via-microfit-port/369186 |
| Arm supply range | 15 to 32 V, as stated by the arm supplier | [DOC] brief for package rev 4.1; the supplier document is not in this package |
| BMS | Daly DL-R10K-FTJ; the sheet covers 40 to 100 A versions; the fitted current version is not stated | [DOC] brief for package rev 4.1, mounting data sheet |
| OpenArm 2.0 motors | DM-J8009P-2EC: 24 V rated, 20 A rated, 50 A peak. DM4340: 24 V, 2.5 A rated, 8 A peak. DM-J4310-2EC: 24 V, 2.5 A rated, 7.5 A peak | [DS] https://abetomo.github.io/openarm/hardware/openarm-2.0/motor (mirror of the OpenArm documentation) |
| Charger | 500 W, 20 A, set to 27.6 V | [DOC] FACTS |

Motor currents in the motor sheets are phase currents. The bus current of an arm is lower and is not published. Every arm figure below is an estimate until an arm is measured with a current probe.

---

## 2. Branch currents

Current in A at 20.0 / 25.6 / 27.6 V bus voltage. "Continuous" is the highest steady load used for design. "Peak" is a load of a few seconds. Ampacity is given for installation methods B1 / C / E [STD].

### 2.1 Branches common to both configurations

| Branch | Basis | Continuous A | Peak A | Protective device | Conductor | Ampacity A [STD] | Result |
|---|---|---|---|---|---|---|---|
| Traction (ZLAC8015D) | [EST] 2 x 115 W shaft at rated point, 80 % chain efficiency = 288 W; peak 2 x 16 Nm at 200 rpm = 840 W | 14.4 / 11.3 / 10.4 | 42.0 / 32.8 / 30.4 | C32 5SY4132-7 [BOM 7.17-K v5.3] | C05 10 mm2, C06 2 x 10 mm2 (cable tables); the electrical BOM v5.3 names traction pairs of 6 mm2: OPEN, X-3 and X-4 | 44 / 50 / 52 (for 10 mm2) | Fits for 10 mm2; not computed for 6 mm2. Peak at 20 V touches the breaker rating for seconds only. |
| Brake supply SD-50B-24 | [DOC] 25 W of brakes; [EST] 82 % efficiency = 30.5 W; converter limit 50 W | 1.5 / 1.2 / 1.1 | 3.0 / 2.4 / 2.2 | not in any document | input cable not in the cable list; outputs C36a, C36b 0.75 mm2 | 8.6 / 9.8 / 10.4 | Open (E-09). Circuit owned by the electrical lead. |
| Lift | [EST] 5 A running, 15 A stall; no supplier value found | 5 | 15 | C16 5SY4116-7 [BOM 7.17-K v5.3] | C16 2 x 2.5 mm2 | 18.3 / 21 / 22 | Cable fits. Confirm stall current against the breaker. |
| 5 V converter RSD-60G-5 | [DS] 60 W / 0.88 = 68 W | 3.4 / 2.7 / 2.5 | same | C6 5SY4106-7, 5 V supply and hub [BOM 7.17-K v5.3] | C34 2 x 1.5 mm2, 1.32 m | 13.5 / 15.2 / 16.1 | Fits. Output C37 (2.5 mm2, 0.45 m) drops 0.08 V at 12 A [EST]. Cross-section of C37: OPEN, X-4 (the electrical BOM names 4 x 1.5 mm2). |
| USB hub (7 to 48 V input) | [EST] 7 ports x 0.9 A x 5 V / 0.88 = 36 W as maximum | 1.8 / 1.4 / 1.3 | same | C6 5SY4106-7, 5 V supply and hub [BOM 7.17-K v5.3] | C32 2 x 0.75 mm2 | 8.6 / 9.8 / 10.4 | Fits. Route and end point of C32 open (E-13). |
| Screen supply (USB-C PD) | [EST] 50 W input as maximum; supply rating not in the files | 2.5 / 2.0 / 1.8 | same | C6 5SY4106-7, panel, head light and fan [BOM 7.17-K v5.3] | C31 2 x 0.75 mm2 | 8.6 / 9.8 / 10.4 | 83 % of the breaker rating at 20 V if the supply draws 50 W. Confirm the rating. |
| Charge inlet | [DOC] charger 20 A, 500 W | 20 (charging only) | 20 | C32 5SY4132-7, charge inlet [BOM 7.17-K v5.3] | C11 2 x 6 mm2, C13 6 mm2 | 31 / 36 / 37 | Fits. |

### 2.2 Branches that differ by configuration

| Branch | Configuration | Basis | Continuous A | Peak A | Protective device | Conductor | Ampacity A [STD] | Result |
|---|---|---|---|---|---|---|---|---|
| Arm, each, direct on the bus | A1, B1 | [EST] 150 W continuous, 600 W peak | 7.5 / 5.9 / 5.4 | 30.0 / 23.4 / 21.7 | C13 5SY4113-7 per arm [BOM 7.17-K v5.3] | C07, C09 2 x 6 mm2 chain cable, cut 2.45 and 2.36 m [DOC cable tables of rev 4.4; lengths of the preliminary harness, do not cut] | 31 / 36 / 37 | Fits. Pigtail and plug behind it: E-11. |
| Compute, J4011 | A1 | [DS] 90 W adapter rating as design maximum; [EST] typical 40 W | 4.5 / 3.5 / 3.3 | same | C10 5SY4110-7 [BOM 7.17-K v5.3] | C14 2 x 2.5 mm2 0.70 m, C14a 0.27 m (cable tables; cross-sections OPEN, X-4) | 18.3 / 21 / 22 | Fits. Breaker at 45 % at 20 V. |
| Compute, RSD-300B-24 and Thor | B1 | [DS] Thor input limit 24 V x 8 A = 192 W, / 0.89 = 216 W; converter rating 271.2 W / 0.89 = 305 W | 10.8 / 8.4 / 7.8 (Thor limit); 15.2 / 11.9 / 11.0 (converter rating) | 20.6 / 16.1 / 14.9 (converter overload limit 135 %) | C10 5SY4110-7 [BOM 7.17-K v5.3], valid for a load of at most 8 A at 24 V | C14 0.70 m and C43 0.36 m, 2 x 2.5 mm2; C44 4 x 0.75 mm2 | 18.3 / 21 / 22 | Fits for the Thor load (72 % at 20 V). Does not fit the converter at full rating at 20 V. |

Voltage drops of the compute path [EST]: C14 plus C43 at 15.2 A, 0.24 V; C44 at 8 A, 0.10 V.

### 2.2a Arm branch on the direct supply

The arms run from the 8S battery bus through their C13 breakers and K1, K2. Two points remain from the earlier discussion of a regulated supply.

1. Breaker rating against the motor peak currents. The motor sheets give phase currents: DM-J8009P 20 A rated and 50 A peak, DM4340 2.5 A rated and 8 A peak, DM-J4310 2.5 A rated and 7.5 A peak (section 1). The bus current of an arm is lower and is not published. The estimate of 600 W peak gives 30.0 A at 20.0 V, 23.4 A at 25.6 V and 21.7 A at 27.6 V per arm. At an empty battery the estimated peak (30 A) is above the rating of the C13 arm breaker; the electrical lead keeps the arms on restricted duty until the arm current data are in (BOM 7.17-K v5.3) and checks the peak against the 5SY4 C trip curve. A protective device carries its rating for a long time before it opens, so a peak of seconds does not open it; the time-current curve of the chosen device must be laid over the measured peak (test EO-T1 of the open points paper). No value is changed here.
2. Returned energy. A braking or lowering arm feeds current back onto the battery bus. The battery takes it as long as the BMS charge path is closed. With the charge path open, the bus voltage rises until the brake resistor acts. The arm supplier states a motor supply range of 15 to 32 V; the charge limit stays 27.6 V. The thresholds are in the voltage ladder of the open points paper (A1-01, A1-22). No energy value is calculated here: the arm inertia and speed data are not in the documents.

### 2.3 Main path

| Item | Value | Mark |
|---|---|---|
| Continuous sum at 20 V | 43 A (A1), 49 A (B1) | [EST] |
| Coinciding peak at 20 V | 131 A (A1), 137 A (B1), theoretical | [EST] |
| Main fuse F0 | 110 A Class T | [DOC] decisions.yaml:1192 |
| BMS | Daly DL-R10K-FTJ, 40 to 100 A versions in its sheet, fitted version not stated; 150 A in the register | [DOC] |
| Conductors C00 to C04b | 25 mm2; 77 / 84 / 88 A | [DOC], [STD] |
| Result | Fuse above the PVC ampacity of 25 mm2; theoretical peaks above a 100 A BMS rating (E-15) | |

---

## 3. Totals per configuration [EST]

Continuous design load: traction at rated point, brakes released, both arms at the estimated continuous load, compute and rails at their maximum, lift at rest.
Peak: traction peak, lift stall, both arms at peak, everything else at maximum. The peak sum assumes that all peaks coincide. It is an upper bound.

| Configuration | Continuous W | A at 20.0 V | A at 25.6 V | A at 27.6 V | Peak W | A at 20.0 V | A at 25.6 V | A at 27.6 V |
|---|---|---|---|---|---|---|---|---|
| A1 Orin Base (standard) | 863 | 43.1 | 33.7 | 31.3 | 2 615 | 130.7 | 102.1 | 94.7 |
| B1 Thor Base | 988 | 49.4 | 38.6 | 35.8 | 2 740 | 137.0 | 107.0 | 99.3 |

Reading:
- Continuous load is 31 to 49 A. This is inside a 100 A BMS, the 110 A main fuse and the 25 mm2 cables.
- The coinciding peak is above a 100 A BMS rating at a low battery in both configurations. Whether that matters depends on the BMS over-current setting and delay. No document states them.

---

## 4. Run time estimate [EST]

Energy 2.69 kWh (105 Ah x 25.6 V) divided by the continuous design load. Per configuration:

| Configuration | Continuous W | Run time h |
|---|---|---|
| A1 | 863 | 3.1 |
| B1 | 988 | 2.7 |

Limits of this estimate:
- The continuous design load is a design maximum, not a duty cycle. Real run time depends on the task and will differ.
- The full nominal energy is used. A charge limit of 27.6 V and a low-battery stop above 20 V reduce the usable energy by a few percent [EST, design brief of the owner, section 4.1 and E-06].
- No ageing and no temperature effect.

---

## 5. Open values in this calculation

| Value | Why open | Who |
|---|---|---|
| Arm bus current, continuous and peak | not published; estimate 150 W / 600 W | measurement, see open points paper, test EO-T1 |
| Lift stall current | no supplier value found | electrical lead |
| Screen PD supply rating | not in the files | electrical lead |
| J4011 real input power | wiki gives the adapter class only | measurement on the first unit |
| Thor real power under load | only the 8 A input limit is known | measurement on the first unit |
| BMS over-current setting and delay | not stated in any document | electrical lead |
| Efficiency of RSD-300B-24 and RSD-60G-5 | table rows partly garbled in the copies read; 89 % and 88 % used | check the original Mean Well PDF |

## History (superseded, for reference only)
- Withdrawn in package rev 4.1: the configurations A2 and B2 with two DDR-480B-24 arm supplies, because Mean Well allows that unit only upright on a rail (about 185 mm needed, 110 mm clear under the bridge). The cases with a regulated arm supply are removed from this calculation.
