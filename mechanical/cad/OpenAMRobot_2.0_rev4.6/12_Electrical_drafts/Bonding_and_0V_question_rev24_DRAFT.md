# Bonding and 0 V question, rev24 (DRAFT)

> State in package rev 4.6 (28 December 2026): this paper was written for package rev 4.4 against the electrical BOM 7.17-K v5.3 and is carried as a DRAFT for the electrical lead. It is PRELIMINARY: not released for build and not a basis for making, cutting or wiring. Input since then: schematic v2 (8 sheets) and the electrical BOM 7.17-K v5.4 (17 Dec 2026) of the electrical lead, and for package rev 4.6 the electrical BOM v5.6 (proposal of the design team); where they differ from this paper, the difference is listed for the electrical lead (list of mismatches, delivered with the release report) and nothing is decided here. Layout of package rev 4.6 issue 7: the breaker block in the front bay has 10 positions and is PRELIMINARY, because the room for its wiring is not proven (open points register OP-149); power distribution (decisions of the owner of the design of 20 December 2026 for package rev 4.6; status Prototype candidate): power distribution block Weidmueller WPD 100 2X25/6X10 GY (1561910000) on a 35 mm DIN rail on XB-01 in the arch and pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row; main fuse F0 Blue Sea 5112 (110 A, Class T) in the holder 5007100, before -QS1; charge path with the SB50 inlet and the breaker -Q17 (5SY4132-7, C32), tap on the battery side of -QS1; the DC bus bars Blue Sea Systems 2301 and 2304 and the feed block Siemens 5ST2503 are not used; the key switch -QS1 is the Blue Sea 6004 behind the rear panel. Where this paper names a soldered board, a part that is soldered in assembly or another lift controller than the NUCLEO-G491RE, the release notes of this package hold (no soldering in assembly or service). Made parts of this layout: XB-01 (bracket of the DIN rail of the power distribution block Weidmueller WPD 100): PRELIMINARY (the places of the DIN rail of the distribution block -X1 and of the two cable tie mounts on this bracket are not final: the tool access to the clamp screws of the block is not measured, the routing of its conductors into the clamps of the block is not final and the cable tie mount is a candidate type (to confirm by the electrical lead). The four rivet nut holes of the main face follow these places); QB-01 (angle of the breaker rail): PRELIMINARY (the placement of the breaker block in the front bay is not final; the state stays as it is until the electrical lead confirms, by 9 January 2027): both sheet parts are fully drawn and shipped, and neither is made before the written release (numbered note and title block status of the drawing; the mechanical BOM and the sheet metal request carry the same status; decisions K-36, K-112). The feed block Siemens 5ST2503, its rail and its two end clamps are no longer part of the design (decision number 4 of the owner of the design of 20 December 2026); the DC bus bars Blue Sea Systems 2301 and 2304 are not used from package rev 4.6 on. Harness: this paper was written on the preliminary harness of an earlier revision. The harness papers of package rev 4.6 in this folder (wire list, labels, formboards, routing views, assembly steps) replace every route, cut length, fixing point and connector position of this paper; where they differ, the papers of rev 4.6 hold. The harness of rev 4.6 is PRELIMINARY and not released for build. Statement of the harness engineer at the hand-over (its lists "fail" and "open" are printed in the annex to OP-203 of the open points register): The harness check of rev 4.6 does not end with zero FAIL. The harness engineer names 12 places of the harness build that are not solved, each with its cable (listed in the open points register of the package); one place can cover more than one row of the check, so 12 is not a count of rows; nothing was relabelled. The independent harness check of the official run has 3 FAIL rows in configuration A1 and 7 in B1: A1: C09 bend under the data sheet radius at the turn into the power lane at the front lane yoke, C53 bend under the data sheet radius at 2 places at the chain end cover UPR-J03-2; B1: C108 no route in the path data of this build (rule IN3), C109 no route in the path data of this build (rule IN3), C110 no route in the path data of this build (rule IN3), C111 no route in the path data of this build (rule IN3), C09 bend under the data sheet radius at the turn into the power lane at the front lane yoke, C53 bend under the data sheet radius at 2 places at the chain end cover UPR-J03-2. The list of the harness check has 877 rows for A1, B1 and B1 with the Thor option kit together: 49 are cured in issue 7 and 828 stay open, each with its owner and its reason. The rows that the check itself leaves open are not failures of a rule: they wait for a fact that is not in the data (a terminal, a cable type, a route end point that the electrical lead has not drawn or confirmed) or for a check that is not finished; such a row is never counted as passed. Nine of these rows are open for another reason: the rows on the separation of the cable classes (sections X1, X2, X3, X4, X5, X6, X8, X9 and X10; a power cable against a cable of another class; in each of the nine sections a cable of the safety circuit with the function "emergency stop" or "safety RESET" or "safety control loom" is among the cables closer than the rule value to a power cable, by a calculation on the cable paths of the model with the method of the check; the text of each row gives the number of such pairs and the closest of them in its section) print clear distances below the rule value of 30 mm; the smallest is -6.9 mm in section X1, where the two tubes of the model overlap; these rows are not accepted and not passed, and they wait for the electrical lead (9 January 2027). One more place is not among these rows: the check counts it under the row of section X7 (energy chain), reported without a FAIL, but it lies outside the chain, 96 mm of C07 and 81 mm of C09 behind the moving end of the chain, at the guide point DU-3 of the chain bracket with duct UPR-J02, below the chain end cover UPR-J03-2, inside the boxes of the sections X8 and X9; there the route of the emergency stop cable C19 and the routes of the power cables C07 and C09 run through one another and the tubes overlap by 6.0 mm in the model, in A1 and in B1; this place is not accepted and not passed, and it waits for the electrical lead (9 January 2027) with the nine rows; the row of section X7 has no FAIL because a separating part is declared for the chain (chain separators, part igus 21.1), and that part is not confirmed (the separator of the chain and the shelf between its two layers are open, open point OP-159); inside the chain the emergency stop cable C19 is 1.7 mm from the power cable C31. The harness is PRELIMINARY: the routes are given as routing only and no cable is cut or built from it; the rows of the stop, brake, contactor and charge circuits are a copy of the schematic of the electrical lead and are not to be built before the electrical lead confirms them in writing. As from issue 2 of rev 4.5 on, no cable is released for cutting; every cable with a body has the cutting state "hold" or "not for build".


> Package rev 4.4, electrical BOM 7.17-K v5.3 (16 Dec 2026, 17:07): Architecture E. Safety relay Pilz PNOZ s3 750103; K1 and K2 = 2 x ABB AF26-30-00-11 with CA4-01 and CA4-10 (one CA4-01 each; one CA4-10 on K1 and two on K2); SD-50B-24 feeds the PNOZ through a 0.5 A fast fuse in a DIN fuse terminal and an overvoltage cut-off (type to follow, 22.5 mm reserved), and the brakes through the K1 and K2 NO auxiliary contacts in series; direct switch-on without a bypass resistor; Siemens 5SY4 breakers per the breaker map in the protection schedule (issue of this package: `Protection_schedule_rev4.6_DRAFT.md`). Wiring draft, written in the rev 4.4 round (issue of this package: `Wiring_step_by_step_rev4.6.md`; a draft as well, not an instruction for build). Places changed in package rev 4.4 (no device, rating, contact or connection is changed): the upper emergency stop, the USB hub and the screen supply sit in the lift-top enclosure UPR-J01 (rear module UPR-J01-R, front module UPR-J01-F, two lids); the USB hub stands on the aluminium plate HSP-01 on four polyamide spacers (owner decision O-7; open points register OP-17, OP-95 and OP-122); the negative stud bar sits on PT-01 rev E; K1 and K2 are 119.5 mm deep with a front CA4 block; the regeneration resistor HS100 has its place on bracket HSB-01 (hold point: the bracket is fitted, the resistor only after the release by the electrical lead; bare seat 69 x 51); the charger ends at 27.6 V (3.45 V per cell) and the Daly BMS cell overvoltage stays at 3.65 V as backup (set at the factory per order, adjustable in the Daly app); the lift homes to its internal bottom switch and no limit switch is wired. Where a table of this draft still gives an earlier place, route, length, rating or fuse name, that is the state of rev 4.3, not valid for rev 4.4 (owner: electrical lead). Superseded statements of earlier revisions are only in the History section at the end.

Status: DRAFT for the electrical lead. Not released for build and not for powered work. Rev 4.4 does not make this paper buildable. The harness is deferred in rev 4.4 (decision W5-13, open points register OP-42): this paper is not a basis for cutting cables or for connecting anything. Contradictions between the documents and the files of the electrical lead are stated once, in `Wiring_step_by_step_rev4.6.md`, section 7 (X-1 to X-13), with both values and no choice. Points X-1 to X-13 named in this paper are those of that section.
Written 16 Dec 2026 for package rev 4.1 and carried; status and known facts corrected for package rev 4.4 on 17 Dec 2026, after the trade review "electrical assembly". Configurations A1 and B1. Nothing was built, measured or powered by the design team. Findings E-01 and E-10 of the electrical review.

Marks: [DS] datasheet with URL, [DOC] project document, [EST] estimate of the review.

---

## Package rev 4.6: what changes in this paper

Design changes of the owner of the design of 20 December 2026 for package rev 4.6 and his solderless decision of the same day, as far as they touch this paper. Each line ends with its status word (Verified design, Implemented change, Prototype candidate, Awaiting physical validation, Production-approved; nothing is Production-approved). The other sections of this paper are the text of the earlier revision and were not written again: where they differ from the lines below, these lines, the release notes of package rev 4.6 and the harness papers of package rev 4.6 hold. Nothing was built, wired or measured by the design team. The design team describes the stop, brake, contactor, watchdog, motor enable, charge inhibit and lift permit functions; it does not define or change them. The Pilz/ABB hardware stop chain never depends on the STM32 or the modules below; Y32 stays diagnostic only.

- Power distribution (design change 1): Power distribution block Weidmueller WPD 100 2X25/6X10 GY (1561910000) on a 35 mm DIN rail; pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row (accepted by the owner as a known risk at 24 V DC, up to 63 A). Main fuse F0: Blue Sea 5112 (110 A, Class T) in the holder 5007100, before -QS1. The DC bus bars Blue Sea Systems 2301 and 2304 of package rev 4.5 issue 3 are not used. XB-01 (rev D in this issue; rev C when decision K46-5 was taken) carries a perforated DIN rail 35 x 7.5, 125 mm long, with the WPD 100; its four M4 rivet nuts move to whole millimetres; outline, bends, cheeks and the fixing to ZB-01 stay; XB-01 is not load-bearing (decision K46-5). The rows of the harness that follow this change are built only after written confirmation by the electrical lead (decision K46-2). The feed terminal 5ST3768 has no place in the model: it needs 16.8 mm and 15.0 mm are free above the breakers. Nothing is moved in this release: the cables C61 and C64 land on the feed terminal 5ST3768 as drawn, and no connection, contact assignment or logic of the safety circuit is changed. The proposal (feed of the pin busbar through the line terminal of the first breaker, 5ST3768 dropped) is a question to the electrical lead; if he accepts it, the landing point of C61 and C64 moves to the line terminal of the first breaker in a later release, and he says with his answer whether that is a change of a connection of the circuit (decision A15 of the owner of the design of 21 December 2026; decision A8 of the owner of the design of 22 December 2026; open points register). Status: Prototype candidate.
- Y32 status (solderless decision of 20 Dec 2026): Finder 38.91.7.024.9024 (A1 = Y32, A2 = PNOZ 0 V, output to PC8 and H723 GND) with a 2.2 kOhm pull-up to 3V3 in a Phoenix P-CO 3036796 on PT 2,5-TG 3210185; it replaces the SFH617A-3 board. Logic unchanged: PC8 low = Y32 high = run allowed; an open wire reads stop. The Pilz/ABB hardware stop chain never depends on the STM32 or the modules below; Y32 stays diagnostic only. Place: rear tower rail R2 beside the PNOZ (decision K46-4). On data sheet values the sentence "open wire reads stop" holds for four of the seven wires; the other three are questions for the electrical lead. Status: Prototype candidate.
- PA3 divider (solderless decision of 20 Dec 2026): 47 kOhm / 3.9 kOhm as two resistors in P-CO plugs on PT 2,5-TG, or an equivalent ready module if one is found; place: front bay rail (decision K46-4). Whether the pin needs a protection against a lost 3.9 kOhm path is to confirm by the electrical lead. Status: Prototype candidate.
- 3.3 V ultrasonic rail (solderless decision of 20 Dec 2026): Mean Well DDR-15G-3.3 on the DIN rail replaces the LM3940, its capacitors and the carrier PCB; 0 V bonded to logic GND at one point; place: front bay rail (decision K46-4). Its 24 V feed is not in schematic v2: to confirm by the electrical lead. Status: Prototype candidate.

Open questions of these changes, most of them one measurement or one yes or no for the electrical lead: open points register, entries OP-223 to OP-509.


## 1. What is isolated from what today

| Item | State today | Mark |
|---|---|---|
| Battery negative to chassis | Not stated in any document. No bond, no bonding point, no FG wire in any cable table. | [DOC] search by the review |
| RSD-300B-24 (B1) | Isolated, 4 kV input to output. Thor 0 V floats against the battery negative. | [DS-RSD300] |
| Arms (A1, B1) | Fed from the battery bus through K1, K2 and one C13 breaker per arm (Architecture E). Arm 0 V is the battery negative. Returned energy goes onto the battery bus (open points paper, A1-22). | [DOC] brief for package rev 4.1 |
| RSD-60G-5 (5 V rail) | Isolated converter. | [EST from the review; isolation value not quoted] |
| SD-50B-24 (brake supply) | Isolated converter. | [EST from the review; isolation value not quoted] |
| Converter FG terminals | The RSD-300B-24 (B1) is bolted to the steel deck of ELB-01 with 4 x M4 x 10 into rivet nuts, with one washer under the base at each screw. The deck is coated. Whether the case has a defined metal path to the chassis through the screws and rivet nuts is not stated; no FG wire is in any cable table. | [DOC] brief for package rev 4.1 |
| Printed carrier CAR-01 | PETG, insulating. The reComputer is bolted to the carrier from below; the Thor lies under two clamp bars. Neither has a defined chassis contact. | [DOC] brief for package rev 4.1 |
| Sheet parts | Powder coated. Rivet nuts set before coating, threads masked. A masked thread is not a defined bond between two coated parts. | [DOC] FACTS |
| Upper body | No bonding conductor in the energy chain (C07, C09, C19 only). The sliding lift stages are not a bond. | [DOC] `h22/spec.py` |
| Arm CAN, can0 | No ground pin of its own on the XT30(2+2). | [DS-J401] |
| Reference paths that exist by accident | USB cable shields; the LiDAR adapter, which joins the compute ground to the 0 V of the 5 V rail through C38. | [DOC], review 3.5 |

Consequence per configuration:

| Configuration | Consequence | Severity in the review |
|---|---|---|
| A1 | Compute and arms share the battery negative. The 5 V rail and the brake supply outputs have no stated reference. | should fix |
| B1 | Thor 0 V floats. The arms sit on the battery negative, so the arm CAN has no guaranteed common reference with the Thor. The Thor CAN is unspecified as well. | blocker |

---

## 2. What must be decided by the electrical lead

| No. | Decision | Answer |
|---|---|---|
| 1 | Battery negative: floating, one bond to the chassis, or bond through an impedance? | |
| 2 | Where is the 0 V star point? | |
| 3 | For each converter (RSD-300B-24 in B1, RSD-60G-5, SD-50B-24): is the output negative tied to the star point? With which conductor? | |
| 4 | Arm CAN reference in B1: through the star-point tie of the RSD-300B-24 output, or through a reference conductor in the CAN cable? | |
| 5 | FG terminals of the converters: wired to which bond point? | |
| 6 | Which coated sheet parts get a bare bond spot or a stud? | |
| 7 | Bonding conductor to the upper body through the chain: yes or no, which cross section? | |
| 8 | Shield ends: CAN, USB at panel couplers, sensor cables. Stop cable shields are the lead's own decision. | |
| 9 | Bond resistance limit and where it is recorded (QA-EL-01). | |
| 10 | Is the bond link removable for the insulation test QA-EL-01? | |

The SD-50B-24 belongs to the brake supply circuit. Its feed and switching are owned by the electrical lead. Row 3 asks only about the 0 V reference of its output.

---

## 3. Options for the battery negative (from review section 3.8)

| Option | Effect | Weak point |
|---|---|---|
| Floating | No fault current on a first fault to chassis. | The first fault goes unnoticed. Chassis potential is set by stray paths. Poor for EMC and ESD unless every path is controlled. |
| One deliberate bond | A positive-to-chassis fault blows a fuse. Chassis potential is defined. | Every other 0 V point must stay insulated from the chassis. |
| Bond through an impedance (resistor with parallel capacitor) | Limits fault current and still drains static. | More parts, more to explain. |

---

## 4. RECOMMENDATION OF THE REVIEWER (not a decision)

Everything in this section is a recommendation of the electrical review. It is not decided. The electrical lead accepts, changes or rejects it.

1. One deliberate bond from the negative stud bar to the chassis: one bolted and labelled link, removable for QA-EL-01. Every other 0 V point stays insulated from the chassis.
2. One 0 V star point at the negative stud bar. Each converter output negative tied to it with its own conductor, sized as the output conductor.
3. Arm CAN reference (B1) through the star-point tie. The second pair of the 2 x 2 x 0.34 cable stays spare, or is used as reference through a 100 ohm resistor at the arm end. Not both ties without thought: with both, about 6 % of the arm return current (1.2 A at 20 A [EST]) flows through the thin reference wire.
4. Bond points [EST]:
   - one star stud M6 next to the negative stud bar on the rear tower, bare metal, toothed washer;
   - one bare spot of about 15 mm, or a welded or pressed stud, on each coated sheet part that carries electrical parts or forms the shell: BASE-01, ELB-01, tower plates, front and rear panels, cover supports;
   - a bonding conductor of 4 to 6 mm2, green-yellow, chain-rated, through the energy chain to UPR-J01 metal, the arm base plates and the lift carriage;
   - FG terminals of RSD-300B-24, RSD-60G-5 and SD-50B-24 wired to the nearest bond point;
   - the case of the ZLAC8015D and, if metal, the compute enclosure.
5. Shields: CAN at the compute end only. USB shields are not cut; a panel coupler is mounted insulated unless that panel is a bond point. Sensor cable shields (C29f, C29r) at the control cartridge end only.
6. Acceptance: at most 0.1 ohm from every bonded part to the star stud [EST, usual limit], recorded in QA-EL-01.

Effect on the mechanical parts if the recommendation is taken: bare spots or studs are a change to coated sheet parts that are already reissued for rev24. A bonding conductor adds one cable to the energy chain (finding E-14). Neither is in rev24.

---

## 5. Sources

| Key | Source |
|---|---|
| DS-RSD300 | https://manuals.plus/mean-well/rsd-300-series-railway-single-output-dc-dc-converter-manual |
| DS-J401 | https://wiki.seeedstudio.com/recomputer_jetson_robotics_j401_getting_started/ |
| Review | `15_Role_reviews/electrical_review.md`, findings E-01, E-10, sections 3.4 and 3.8 |

## History (superseded, for reference only)
- Withdrawn in package rev 4.1: the configurations A2 and B2 with two DDR-480B-24 arm supplies, because Mean Well allows that unit only upright on a rail (about 185 mm needed, 110 mm clear under the bridge). The arms run directly from the 8S battery bus, so each arm shares the battery negative with the rest of the robot; the question of an isolated arm supply output no longer exists.
