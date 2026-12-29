# Harness routing findings (DRAFT, study of the rev 4.4 round, carried into package rev 4.6)

> State in package rev 4.6 (28 December 2026): this paper was written for package rev 4.4 against the electrical BOM 7.17-K v5.3 and is carried as a DRAFT for the electrical lead. It is PRELIMINARY: not released for build and not a basis for making, cutting or wiring. Input since then: schematic v2 (8 sheets) and the electrical BOM 7.17-K v5.4 (17 Dec 2026) of the electrical lead, and for package rev 4.6 the electrical BOM v5.6 (proposal of the design team); where they differ from this paper, the difference is listed for the electrical lead (list of mismatches, delivered with the release report) and nothing is decided here. Layout of package rev 4.6 issue 7: the breaker block in the front bay has 10 positions and is PRELIMINARY, because the room for its wiring is not proven (open points register OP-149); power distribution (decisions of the owner of the design of 20 December 2026 for package rev 4.6; status Prototype candidate): power distribution block Weidmueller WPD 100 2X25/6X10 GY (1561910000) on a 35 mm DIN rail on XB-01 in the arch and pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row; main fuse F0 Blue Sea 5112 (110 A, Class T) in the holder 5007100, before -QS1; charge path with the SB50 inlet and the breaker -Q17 (5SY4132-7, C32), tap on the battery side of -QS1; the DC bus bars Blue Sea Systems 2301 and 2304 and the feed block Siemens 5ST2503 are not used; the key switch -QS1 is the Blue Sea 6004 behind the rear panel. Where this paper names a soldered board, a part that is soldered in assembly or another lift controller than the NUCLEO-G491RE, the release notes of this package hold (no soldering in assembly or service). Made parts of this layout: XB-01 (bracket of the DIN rail of the power distribution block Weidmueller WPD 100): PRELIMINARY (the places of the DIN rail of the distribution block -X1 and of the two cable tie mounts on this bracket are not final: the tool access to the clamp screws of the block is not measured, the routing of its conductors into the clamps of the block is not final and the cable tie mount is a candidate type (to confirm by the electrical lead). The four rivet nut holes of the main face follow these places); QB-01 (angle of the breaker rail): PRELIMINARY (the placement of the breaker block in the front bay is not final; the state stays as it is until the electrical lead confirms, by 9 January 2027): both sheet parts are fully drawn and shipped, and neither is made before the written release (numbered note and title block status of the drawing; the mechanical BOM and the sheet metal request carry the same status; decisions K-36, K-112). The feed block Siemens 5ST2503, its rail and its two end clamps are no longer part of the design (decision number 4 of the owner of the design of 20 December 2026); the DC bus bars Blue Sea Systems 2301 and 2304 are not used from package rev 4.6 on. Harness: this paper was written on the preliminary harness of an earlier revision. The harness papers of package rev 4.6 in this folder (wire list, labels, formboards, routing views, assembly steps) replace every route, cut length, fixing point and connector position of this paper; where they differ, the papers of rev 4.6 hold. The harness of rev 4.6 is PRELIMINARY and not released for build. Statement of the harness engineer at the hand-over (its lists "fail" and "open" are printed in the annex to OP-203 of the open points register): The harness check of rev 4.6 does not end with zero FAIL. The harness engineer names 12 places of the harness build that are not solved, each with its cable (listed in the open points register of the package); one place can cover more than one row of the check, so 12 is not a count of rows; nothing was relabelled. The independent harness check of the official run has 3 FAIL rows in configuration A1 and 7 in B1: A1: C09 bend under the data sheet radius at the turn into the power lane at the front lane yoke, C53 bend under the data sheet radius at 2 places at the chain end cover UPR-J03-2; B1: C108 no route in the path data of this build (rule IN3), C109 no route in the path data of this build (rule IN3), C110 no route in the path data of this build (rule IN3), C111 no route in the path data of this build (rule IN3), C09 bend under the data sheet radius at the turn into the power lane at the front lane yoke, C53 bend under the data sheet radius at 2 places at the chain end cover UPR-J03-2. The list of the harness check has 877 rows for A1, B1 and B1 with the Thor option kit together: 49 are cured in issue 7 and 828 stay open, each with its owner and its reason. The rows that the check itself leaves open are not failures of a rule: they wait for a fact that is not in the data (a terminal, a cable type, a route end point that the electrical lead has not drawn or confirmed) or for a check that is not finished; such a row is never counted as passed. Nine of these rows are open for another reason: the rows on the separation of the cable classes (sections X1, X2, X3, X4, X5, X6, X8, X9 and X10; a power cable against a cable of another class; in each of the nine sections a cable of the safety circuit with the function "emergency stop" or "safety RESET" or "safety control loom" is among the cables closer than the rule value to a power cable, by a calculation on the cable paths of the model with the method of the check; the text of each row gives the number of such pairs and the closest of them in its section) print clear distances below the rule value of 30 mm; the smallest is -6.9 mm in section X1, where the two tubes of the model overlap; these rows are not accepted and not passed, and they wait for the electrical lead (9 January 2027). One more place is not among these rows: the check counts it under the row of section X7 (energy chain), reported without a FAIL, but it lies outside the chain, 96 mm of C07 and 81 mm of C09 behind the moving end of the chain, at the guide point DU-3 of the chain bracket with duct UPR-J02, below the chain end cover UPR-J03-2, inside the boxes of the sections X8 and X9; there the route of the emergency stop cable C19 and the routes of the power cables C07 and C09 run through one another and the tubes overlap by 6.0 mm in the model, in A1 and in B1; this place is not accepted and not passed, and it waits for the electrical lead (9 January 2027) with the nine rows; the row of section X7 has no FAIL because a separating part is declared for the chain (chain separators, part igus 21.1), and that part is not confirmed (the separator of the chain and the shelf between its two layers are open, open point OP-159); inside the chain the emergency stop cable C19 is 1.7 mm from the power cable C31. The harness is PRELIMINARY: the routes are given as routing only and no cable is cut or built from it; the rows of the stop, brake, contactor and charge circuits are a copy of the schematic of the electrical lead and are not to be built before the electrical lead confirms them in writing. As from issue 2 of rev 4.5 on, no cable is released for cutting; every cable with a body has the cutting state "hold" or "not for build".

> Package rev 4.6 issue 3, cable C25 (removed in issue 7): Host link: by the ruling of the owner of the design of 27 December 2026 the host link from the Jetson to the NUCLEO-H723ZG is Ethernet, cable C106 in A1 (in B1 the landing port of the host link on the Thor is to confirm by the electrical lead). The UART lead C25 of the earlier issues was removed in issue 7, and the addition of 22 December 2026 on its baud rate no longer applies. The rows of this paper that name C25 are a record of package rev 4.4, in which C25 was the Ethernet patch cable to RJ45 CN14 of the NUCLEO-H723ZG; the host link of this package is cable C106 of configuration A1 in the wire list (Wire_list_rev4.6.md). Cables C27 and C49 (computer to the head camera and to the chest camera) were removed in issue 7 as well: the two cameras plug into the USB hub in the lift-top enclosure, and the rows of this paper that name C27 or C49 are a record.


Status: DRAFT for the electrical lead and the owner of the design. Study on the frozen model of rev 4.4, not released for build.
This paper holds study data of a deferred rework. It is not a build instruction: no cable may be cut, ordered or laid from it.
Date: 17 Dec 2026 (state of the study: 15:30). Model rev24, package rev 4.4. Writer of the study: harness engineer of the rev 4.4 round. Edited for the package in language and form only; no value was changed.
Digital work only: every value below is measured in the CAD model or read from a data sheet. Nothing was checked on a real cable, plug or part.

Schematic: no schematic of the electrical lead dated 17 Dec 2026 was received. The newest files of the electrical lead in the input folder are of 16 Dec 2026, 17:17: the input note of 16 Dec 2026, 17:07, and the electrical BOM 7.17-K v5.3. The study and the documents of this package use these two files, the safety architecture paper Architecture E of 16 Dec 2026 and the harness tables of rev 4.3. Every cable end that the schematic would fix is "to confirm by the electrical lead".

Words used in this paper:
- WP5: the harness work package of the rev 4.4 round. It is not the work pack WP-05 (3D printing) of the package.
- Released harness: the harness in the model and in the documents of package rev 4.4. It is the preliminary harness of rev 4.3 with the route changes of this round.
- Stage 1: the new harness that the study built once for both configurations. It is not in the model and not in the package.
- Open points H-1 to H-17 (section 5): numbered inside this paper only. The open points register of the package carries one entry for all of them: OP-42, "Harness rework deferred (WP5)". They are not register numbers and not the decision items of the owner.

Rule of the study: unknown data is OPEN, never PASS and never FAIL. A value marked "assumed" is not a data sheet value.

## 1. Summary

1. The harness rework of this round (WP5) is not in the release of rev 4.4. It is deferred to the next round (decision W5-13). The release carries the harness of the frozen model: the harness of rev 4.3 with the route edits of the work packages WP1 to WP3 of this round, status preliminary, plus a contact fix of two battery cables (decisions W5-14 and W5-15).
2. Reason: the new harness (stage 1) was built and checked once for both configurations. By its own build numbers it meets the rules on names, the split at connectors, chain compartments, the own run of the safety circuit cables, contacts with parts and rotor clearance. Tie points and service loops are placed, with 34 tie points and 7 loops OPEN in A1 and 3 loop findings of the independent check. It does not meet the bend rule: 274 bends at 175 corners in A1 and 289 bends at 177 corners in B1 are tighter than the rule radius of their cable.
3. About 180 to 210 of the 274 bends in A1 cannot be removed by routing. They sit at places where fixed parts leave 4 to 27 mm for a turn, or they fail only against an assumed rule because the cable type is not chosen. About 65 to 90 could be removed by a second routing round, which was stopped. The split is an estimate by place; not every corner was tested.
4. The three cable types that are chosen (C07 / C09, C19, C53) fail at 29 bends even with the smallest radius of their data sheets (fixed installation). At these bends the model gives 4 to 18 mm against 22.5 to 28 mm. A cable choice alone does not solve these places; they need angled plugs or more room in a part.
5. The released harness has the same limits at the same parts. Its builder reports 115 (A1) and 126 (B1) bends tighter than its own rule, and it counts bends on only 67 (A1) and 61 (B1) of its 83 and 77 cable bodies.
6. No build document may be made from stage 1. Stage 1 is kept complete in the working folder as the prepared basis for the next round (section 8).

## 2. What the release carries

### 2.1 Released harness

- Builder and table script of rev 4.3, unchanged; assembly name "Harness PRELIMINARY rev24 configuration ...".
- Harness specification: the text of the model freeze (17 Dec 2026, 08:37) with two route lines changed (C00, C04b) and two comment lines added, each marked "rev 4.4, W5-14: clear of the cover".
- A1: 88 harness bodies: 72 bundle bodies between branch points (5 of them flat, in the lane), 11 flat or side-by-side bodies (riser, lift boxes, chain, chain end duct, lift-top enclosure), 5 connector envelopes; 38 cables, sum of the route lengths 22.80 m. B1: 82 bodies (66 with 5 flat, 11, 5), 39 cables, 23.76 m.
- The builder counts bends only on the round bundle bodies: 67 of the 83 cable bodies in A1 and 61 of 77 in B1.
- Every body name starts with "Harness PRELIMINARY". Cable types, diameters and lengths of this harness are not confirmed by the electrical lead.

### 2.2 What the released harness does not show

| Point | Released harness | rev 4.4 model |
|---|---|---|
| C31, screen supply pair | body ends at lift box A, 440 mm; the table text names the removed fuse and relay unit of rev 4.3 (FB-A) as the source and "USB-C PD supply (box A)" as the end | the screen supply (Getac GAD6X4) sits in the lift-top enclosure, front module UPR-J01-F |
| C32, hub supply pair | body ends at lift box B, 576 mm; table text "-> USB hub (box B)" | the USB hub (StarTech ST7300USBME) sits in the lift-top enclosure, rear module UPR-J01-R |
| C40, hub uplink; C49, chest camera | bodies end at the riser connector R-SIG (1023 and 858 mm) | hub and camera are on the lift top; the cables must pass the lift boxes, the energy chain and the enclosure |
| C53, head light cable | no body | cable to the head light (SICK DOL-0804-G02MRN), route to confirm |
| Cables in the energy chain | C07, C09, C19 only | stage 1 needs C07, C09, C19, C31, C32, C40, C49, C53 in the chain (width question, section 5, H-5) |
| Source end of C07, C09, C14, C16, C31, C32, C34 | the table text names the removed fuse and relay unit of rev 4.3 (FB-A) as the source (text of rev 4.3) | source branch to confirm by the electrical lead |

The device places in the right column come from the cable table of stage 1, which was checked against the frozen model when it was written. Nobody should cut or order from these rows of the released cable table. The documents of the package mark the rows C31, C32, C40 and C49: "route and length of rev 4.3, not valid for the lift-top enclosure of rev 4.4; do not cut or build from this row; see open point Harness rework deferred (WP5)".

### 2.3 Contact fix of C00 and C04b (decision W5-14, accepted by decision W5-15)

The fine scan of the independent check found two cables of the frozen harness cutting the cover OAMR2-COV-01: C04b by 0.395 mm3 and C00 by 0.140 mm3. Both routes were moved; nothing else of the harness changed.

| Cable | Route before | Route in the release |
|---|---|---|
| C00 | (-150,272,-220) (-150,278.0,-220) (-160,288.0,-220) (-160,288.0,100) (-160,282.0,100) tray terminal | (-150,272,-220) (-150,278.3,-220) (-150,278.3,-214) (-160,288.3,-214) (-160,288.3,100) (-160,282.0,100) tray terminal |
| C04b | (-202,191,253) (-202,250.5,253) (-202,250.5,258) (-327,250.5,258) (-327,250.5,134) (-327,259,125.5) (-327,259,74) (-282.25,259,74) | (-202,191,253) (-202,246,253) (-202,246,254.5) (-330,246,254.5) (-330,246,134) (-330,259,121) (-330,259,74) (-282.25,259,74) |

Proof on the rebuilt bodies, the same numbers in A1 and B1:

| Check | C00 (segment 1) | C04b (segment 6) |
|---|---|---|
| Part bodies tested (every body whose box comes within 6 mm) | 14 | 40 |
| Common volumes above 1e-9 mm3 | 0 | 0 |
| Cover OAMR2-COV-01 | 0.450 mm (before: cut, 0.140 mm3) | 2.129 mm (before: cut, 0.395 mm3) |
| F0 fuse block envelope | 0.426 mm (before 0.126) | not near |
| Support MMP.05.00.00.001 | not near | 1.531 mm (before 0.558) |
| Cover flange | not near | 3.255 mm (before 0.786) |
| BMS front cap; battery tray, right | not near | 0.250 mm; 0.250 mm (both as before) |
| Negative stud bar (terminal end) | not near | 0.480 mm (as before) |
| Cell 3 | not near | 2.950 mm (as before) |
| Quarter shells LFS-01-A, LFS-01-B | 1.450 mm | not near |

- Changed harness bodies: segment 01 and segment 06, in A1 and in B1. The other 86 and 80 body files are byte-equal to a rebuild of the pure frozen state.
- Build log against the freeze log, 3 lines per configuration: "bends tighter than the rule" 115 (A1; freeze 114) and 126 (B1; freeze 125); C00 length 361 mm, 5 bends under the rule, volume 30725 mm3 (freeze 360, 4, 30872); C04b length 418 mm, 6 bends, volume 33080 mm3 (freeze 422, 6, 33171).
- Cable table, 2 lines: C00 route 361, cut 460 (freeze 360, 460); C04b route 418, cut 520 (freeze 422, 530).
- Pre-check of the model (harness against parts): harness hit lists as at the freeze, 8 lines in A1 and 9 lines in B1, 0 different lines.
- Cost of the fix, accepted in decision W5-15: one more bend under the rule on C00 (the 6 mm step at Z -214), and margins that stay small because the room is small. Both places stay open points (section 5, H-1 and H-2).

## 3. Bend radius, place by place

### 3.1 Terms and sources

- Rule radius: smallest allowed radius of the cable centreline.
  - "data sheet": value of the opened data sheet of the chosen type, with its URL (3.2).
  - "assumed, task value": the type is not chosen. Values of the task for this round: power cables 6 x OD, USB 3 and camera cables 10 x OD, every cable in the energy chain 10 x OD.
  - "assumed, own value": shielded signal, CAN and safety circuit cables without a chosen type: 6 x OD. The task gives no value for these classes; this one is an assumption of the harness engineer and must be replaced by a data sheet value. C42 (USB 2 lead of the LiDAR adapter) is in this group with 27 mm; with the task value for USB 3 it would be 45 mm.
- OD: for the three chosen types from the data sheet. For all other cables "assumed": the value of the earlier harness table, typical for the named gauge, type not chosen.
- Available radius: radius of the centreline as built in stage 1 at the corner. It is the largest arc that fits between the two fixed features named in the table.
- Counts are bends of single cables (one cable at one corner is one bend). Numbers are A1; B1 is the same unless a B1 value is given.
- "Released harness" in the last column: number of bends under the rule of the rev 4.3 builder at the same place, with their radius. That builder counts one bend per bundle body, not per cable, and takes the largest rule of the cables in the body (6 x OD, chain cables 10 x OD).

### 3.2 Chosen types and the data sheet radius that was used

| Cable | Type | OD, mm (source) | Moving in the chain | Flexible use | Fixed installation | Data sheet |
|---|---|---|---|---|---|---|
| C07, C09 (two cores each) | igus chainflex CF300.UL.60.01.D | 7.0 max (p. 6) | 7.5 x d = 52.5 mm | 6 x d = 42 mm | 4 x d = 28 mm | https://igus.widen.net/view/pdf/dqclihtqiv/EU_Data_sheet_chainflex_CF300.UL.D.pdf?u=ynfd0c (p. 2) |
| C19 | igus chainflex CF10.UL.05.04 | 7.5 max (p. 6) | 5 x d = 37.5 mm | 4 x d = 30 mm | 3 x d = 22.5 mm | https://igus.widen.net/view/pdf/zul4mj9pkj/EU_Data_sheet_chainflex_CF10.UL.pdf?u=ynfd0c (p. 2) |
| C53 | SICK DOL-0804-G02MRN | 4.6 (p. 2) | no chain value printed; flexible use value taken | more than 10 x d = 46 mm | stationary, more than 5 x d = 23 mm | https://www.sick.com/media/pdf/0/50/350/dataSheet_DOL-0804-G02MRN_6058510_en.pdf (p. 2) |

Which value at which section:

- Inside the energy chain (chain radius 75 mm, igus 1500.068.075.0, https://www.igus.com/product/series-1500?artnr=1500.068.075.0): the value for moving in the chain (C53: flexible use). 52.5, 37.5 and 46 mm against 75 mm: met by all three.
- Everywhere outside the chain: the fixed installation value (28, 22.5, 23 mm). This includes the stretch between each chain end and the next tie point, because both ends of that stretch sit on the same body (bracket MEC-013 at the fixed end, duct UPR-J02 at the moving end).
- Does the fixed installation value change the result? No. It is the smallest value of each data sheet and it is the value already used. With it, 29 bends of these four cables are under the rule in A1 and 29 in B1 (C07 8, C09 10, C19 8, C53 3). With the flexible value outside the chain the count would be higher; that count was not made.

The 29 bends of the chosen types (A1 and B1), all at places limited by parts:

| Place | Cable: available radius, mm | Rule, mm |
|---|---|---|
| Riser top | C07: 8, 18; C09: 8, 18; C19: 4 | 28; 22.5 |
| Power outputs window to R-PWR | C07: 12, 12, 17; C09: 12, 12, 17 | 28 |
| Chain exit into the duct of UPR-J02 | C07: 5; C09: 5; C19: 4.5, 10.9; C53: 4, 13.9 | 28; 22.5; 23 |
| Lift-top enclosure | C07: 17, 17; C09: 16, 17, 17, 17.1; C19: 6, 6, 16.2, 16.2 | 28; 22.5 |
| Window of lift box B | C53: 4 | 23 |
| Rear floor, J-STOP-R | C19: 15 | 22.5 |

### 3.3 Assumed cables

| Cables | OD, mm (assumed) | Rule, mm | Source of the rule |
|---|---|---|---|
| C00, C01, C02, C03, C04a, C04b | 10.5 | 63 | assumed, task value: power 6 x OD |
| C11 | 11.0 | 66 | assumed, task value: power 6 x OD |
| C06 | 14.0 | 84 | assumed, task value: power 6 x OD |
| C14, C14a, C16, C37 | 8.0 | 48 | assumed, task value: power 6 x OD |
| C05, C34 | 7.0 | 42 | assumed, task value: power 6 x OD |
| C31, C32, C36a, C36b | 6.0 | 36 (in the chain 60) | assumed, task value: power 6 x OD; chain 10 x OD |
| C13 | 5.5 | 33 | assumed, task value: power 6 x OD |
| C26, C40, C49 | 5.5 | 55 (also in the chain) | assumed, task value: USB 3 and camera 10 x OD |
| C24, C29f, C29r | 7.5 | 45 | assumed, own value: shielded signal 6 x OD |
| C20, C22, C45, C46 | 7.0 | 42 | assumed, own value: shielded signal 6 x OD |
| C18 | 6.5 | 39 | assumed, own value: shielded signal 6 x OD |
| C25, C38 | 6.0 | 36 | assumed, own value: shielded signal 6 x OD |
| C39, C41, C42 | 4.5 | 27 | assumed, own value: shielded signal 6 x OD |

### 3.4 Places

Group: P = limited by fixed parts; T = fails only against an assumed rule, a chosen type can remove it; R = can be improved by re-routing (stage 2, not done).
"What would remove it" lists candidate measures. They are arithmetic from the rule values and the measured room. None of them is designed or checked.

| Place | Bends / corners (A1) | Cables | Rule, mm | Available radius, mm | What limits it (two features, distance) | What would remove it | Same limit in rev 4.3; released harness | Group |
|---|---|---|---|---|---|---|---|---|
| Riser top: riser connectors R-PWR, R-SIG to the floor opening of lift box A | 17 / 5 | C07, C09, C16, C31, C32; C24, C40, C49; C19 | 28 (data sheet), 48, 36; 45, 55; 22.5 (data sheet) | power group 8 and 18; signal group 11 and 15; C19 4 | Top of the connector envelopes (Y 322) and floor opening of lift box A (Y 349, X -105 to -64, Z 25 to 46.5): 27 mm of height for two opposite turns, with 41 to 92 mm lateral offset. The two radii of a group add up to 26 mm. C19 enters at the lid side of the channel 4.5 mm under the box floor. | Connectors under the opening (no lateral offset), or 56 mm instead of 27 mm between connector top and box floor for C07 / C09 (2 x 28), 45 mm for C19, 72 to 110 mm for the assumed rules. Angled plugs at R-PWR and R-SIG take out one of the two turns; whether the other reaches the rule depends on the plug, which is not chosen. | Yes, same parts. 12 bends, radius 1.4 to 27.9 against 45 to 75. | P |
| Power outputs window to R-PWR, in the riser duct RD-01 at Y 228 | 17 / 4 | C07, C09, C16, C31, C32; C14, C34 | 28 (data sheet), 48, 36; 48, 42 | 12, 12 and 17; C14 / C34 13.5 | From the window of the duct back wall (at Y 228, Z 16) around the end of the RD-01 side wall (X -123, Z -2 to 0) to the axis of R-PWR (X -139, Z -28): legs of 26, 44 and 29 mm; two turns share the 29 mm leg (12 + 17). | Source ends of the power outputs fixed by the electrical lead, then a new path; with the present parts every leg with two turns would have to be 56 mm long for C07 / C09 (2 x 28), or the cables enter R-PWR in line with the connector. | Yes, same nodes. 3 bends, radius 8.7 to 22.1 against 70. | P |
| Riser foot: turn from the lane into RD-01 | 2 / 1 | C14, C34 | 48, 42 | 24 | Inner depth of the riser duct RD-01: 24 mm; lower edge of the duct wall at Y 86 above the lane run at Y 72.5. | Chosen type with a fixed installation radius of 24 mm or less, or a duct 42 to 48 mm deep at the foot. | Yes. 1 bend, radius 13.5 against 48. | P |
| Chain exit into the duct of UPR-J02 (moving chain end) | 12 / 11 | C07, C09; C31, C32; C53; C19; C40, C49 | 28 (data sheet); 36; 23 (data sheet); 22.5 (data sheet); 55 | lower layer 4 to 5; upper layer 9 to 9.5; C19 4.5; on the 36 to 45 degree parts 10.9 to 22.9 | Duct floor (top Y 843.0) and duct roof (underside Y 863.3): 20 mm inner height. The chain end points up into the duct, so every cable turns by 90 degrees inside 20 mm; two layers (power on the floor, data and lid stop cable above). | Chain end pointing along the duct (no turn), or an inner height of rule radius plus OD: 35 mm for C07 / C09 in one layer, 30 mm for C19, about 60 mm for the assumed USB rule. UPR-J02 is a printed part of this round; a change is a part change of the next round. | The duct is a part of rev 4.4. Released harness: flat and side-by-side bodies without bend count at this place (C07, C09, C19 only). | P |
| Chain end duct and spigot | 2 / 1 | C40, C49 | 55 | 31.1 (25 degree bend) | Comb and spigot of UPR-J02 and the entry pad of the rear enclosure module: legs of 20 to 30 mm. | USB type with a fixed installation radius of 31 mm or less. | Not routed there in rev 4.3. | T |
| Arch over the bracket MEC-013 (lift box channel to the fixed chain end) | 4 / 3 | C40, C49 | 55 | C40 32.5 to 33; C49 30 to 30.5 | Distance between the vertical leg in the lift box channel and the vertical leg at the fixed chain end: 65.8 mm for C40 and 60.7 mm for C49 (half of it is the largest U-turn). C07, C09 and C19 pass the arch at or above their rule. | USB type with a fixed installation radius of 30 mm or less. With the assumed 55 mm the legs would have to be 110 mm apart. | C40 and C49 were not routed there in rev 4.3. The parts are the same. | T |
| Windows of lift box B | 3 / 3 | C16; C24; C53 | 48; 45; 23 (data sheet) | 11; 13.5; 4 | Wall windows of lift box B, 16 mm high: the cable turns from the vertical channel into the window (turns at Y 636 to 644.5). | End devices and entry direction of C16 and C24 in box B confirmed by the electrical lead; a board connector that faces the channel, or a window of rule radius plus OD (about 28 mm for C53, 53 to 56 mm for the assumed rules). | Yes, same part. Released harness: side-by-side body without bend count. | P |
| Middle zone under ZB-01 (CAN drop to the drive controller) | 3 / 3 | C22 | 42 | 10, 15, 15 | Lane run at Y 70.5 and lower edge of ZB-01 at Y 83 (near X -86): 12.5 mm for the first turn; then legs of 13 to 30 mm between the lane yokes. | Chosen CAN type (the rule is assumed) and a path beside ZB-01 instead of under it; needs a tie point on ZB-01 or BASE-01 that does not exist. | Yes. 2 bends, radius 7.5 to 14.7 against 42. | P |
| Rear floor connectors J-STOP-F, J-STOP-R, J-RI | 9 / 5 | C18, C20; C19; C29r | 39, 42; 22.5 (data sheet); 45 | 14; 15; 5.5 to 15.1 | Connector faces at Y 85.6 and floor run at Y 70.5 to 80: 15 mm between the run and the connector. | Angled plugs at the three feed-throughs (cable leaves along the floor), or the connectors 7.5 mm higher for C19 and 24 to 30 mm higher for the assumed rules. | Yes. 3 bends at the connectors: radius 4.0 against 42 (C18, C20), 13.1 against 45 (C29r), 13.1 against 75 (C19). | P |
| Throat of RD-01 into the riser (rear floor zone) | 10 / 2 | C24, C40, C45, C46, C49 | 45, 55, 42, 42, 55 | 39.9 (47 degree bends) | Throat of the riser duct (Z about 48 between Y 270 and 286): the signal group shifts by 26 mm over 24 mm of height. | Chosen types with a fixed installation radius of 39.9 mm or less. | Yes. 2 bends, radius 10.2 (C19 alone) and 64.8 against 75. | T |
| Battery links C00, C01, C02, C03, C04a, C04b, C11, C13 | 23 / 23 | all eight | 63, 66, 33 | 3 to 44.5 | Terminals of the trays, the BMS, the fuse block F0, the key switch and the stud bars are 16 to 60 mm apart. C00 lies in a gap of 11.4 mm (fuse block envelope top Y 282.6, cover deck underside Y 294.0) with OD 10.5: 0.45 mm per side. C04b stands in a gap of 10.9 mm (tray wall Z 247.5, BMS front cap Z 258.4): 0.25 mm per side. | Chosen 25 mm2 type with its real OD and data sheet radius; angled lugs or bus bars for the short links; more room over F0 (cover) and at the BMS front cap for C00 and C04b. About 17 of the 23 are limited by the terminal distances. | Yes. 26 bends, radius 0.4 to 59.0 against 33 to 66. | P |
| Drive and brake leads C05, C06, C36a, C36b | 13 / 11 | all four | 42, 84, 36 | 4 to 20 | Legs of 20 to 40 mm between the driver, the brake converter and the hub motor leads; positions of rev 4.3. | Chosen types; C06 with OD 14 assumed has a rule of 84 mm, far above every leg. | Yes. 10 bends, radius 4.0 to 20.0 against 36 to 84. | P |
| Drop from the front bay into the lane | 17 / 4 (B1 18 / 5) | C18, C20; C22, C24, C29r, C40, C45, C46, C49; C34 | 39 to 55 | 18.5 to 41.5; C34 7 | Vertical leg of 60 to 68 mm between the spine under the ELB-01 deck (Y 138 to 150) and the lane (Y 70.5), with a turn at each end. | Chosen types (41.5 mm is reached at the lower turn); a longer drop needs the spine higher under the deck. | Yes. 2 bends (B1 3), radius 6.6 to 21.6 against 42 to 48. | P, T |
| Front bay junction under the ELB-01 deck | 75 / 34 (B1 70 / 28) | 16 cables of the signal spine and the device groups | 27 to 55 | 2.5 to 38 | Node positions of rev 4.3 under the deck (deck top Y 165.2, sheet 1.2 mm): legs of 12 to 60 mm between branch points. | Re-routing with fewer and longer legs (stage 2); chosen types. | Yes. 17 bends (B1 19), radius 2.0 to 28.4 against 27 to 48. | R |
| Front bay device stubs | 45 / 44 (B1 64 / 51) | device leads of the computer, the LiDAR adapter, the camera, the control cartridge, the 5 V converter, the stop and reset buttons | 27 to 55 | 1 to 48.3 | 5 to 30 mm between the connector face and the first corner; port face of the computer at Z -74.5 in A1 and at X 267.4 in B1; in B1 the clamp bar STR-02 (X 142.4 to 280, Y 67 to 134.9, Z -58 to -24) in front of the ports. | Angled plugs or plugs with a short body where the first corner is 5 to 15 mm from the port; chosen types; re-routing of the longer stubs. About 60 to 70 of the bends of the three front bay places are limited by plugs and parts. | Yes. 37 bends (B1 45), radius 0.7 to 32.3 against 27 to 48. | P, R |
| Lift-top enclosure | 22 / 19 | C07, C09; C19; C31, C32; C40, C49 | 28, 22.5 (data sheet); 36; 55 | 3.5 to 36.1 | Spine on the enclosure floor and short ends at the arm connectors, the hub, the screen supply and the lid stop: legs of 7.5 to 34 mm; the ports of the devices are to confirm on the units. | Ports and plug directions confirmed on the units; angled plugs at J-ARM-L and J-ARM-R; chosen USB type. | Enclosure is a part of rev 4.4. Released harness: flat and side-by-side bodies without bend count. | P, R |

Totals of stage 1: A1 274 bends at 175 corners, B1 289 at 177. The independent check, run on the stage 1 path file of A1 at 14:25 with its own method (local radius over 8 mm), counts 277 bends under the rule, 64 at or above it and 85 OPEN.

## 4. What stage 1 achieves against the released harness

Stage 1 numbers come from the builds of 17 Dec 2026 at 14:00 (A1) and 14:02 (B1) and from the pre-check of the bodies against the frozen model. A cancelled intermediate run built the same sources again at 14:33 and 14:34; the kept files are from that build and carry the same numbers. Rules that the independent check reads from the bodies of the staged model could not be confirmed by it, because stage 1 was never staged; where its number describes the frozen bodies, it stands in the middle column.

| Rule (item of the WP5 task) | Released harness (frozen, rev 4.3 builder) | Stage 1 |
|---|---|---|
| Names (item 6) | 83 cable bodies in A1, all named "Harness PRELIMINARY H<n> segment NN: ..."; independent check: 83 names outside the two patterns, 84 with the word PRELIMINARY | A1 132 cable bodies: 86 single cable bodies "Cable Cxx <function> <from> to <to>, <type>" and 46 bundle bodies "Harness bundle: <ids>"; B1 84 and 44. Names outside the patterns: 0. No body without the ids of its cables. |
| Split at connectors (item 6) | bodies end at branch points only; rule N4 of the independent check, run with the stage 1 path file on the frozen bodies: 20 places not split | split at every connector, where the cable set changes and at both chain ends |
| Colour class (item 6) | none | A1 bodies by class: power positive 55, power negative 2, safety circuit 16, CAN 18, signal 16, USB 25 |
| Centreline file (item 6) | none | one path file per configuration, format 1.0, every cable with path, body number, ties, loops, bend rule and sources |
| Tie points (item 2) | 12 tie places in a list (8 slot pairs in the ELB-01 deck, 2 tie eyes, 2 cable saddles), not assigned to cables | A1 175 tie points: 141 on a defined feature, 34 OPEN (no verified fixing type); B1 180: 145 and 35 |
| Span without tie, limit 150 mm (item 2) | not evaluated, no data | no span above 150 mm between two tie points; rule T1 of the independent check on A1: 249 PASS, 0 FAIL, 92 OPEN (spans that end at an OPEN tie point) |
| Service loops (item 2) | none in the path; the cut length adds 5 % and 100 mm per plug end, 40 mm per lug end | 51 loop places: 44 modelled in the path (bow of 30 to 50 mm beside the connector), 7 as allowance in the cut length only (C16, C19 at J-STOP-R, C24, C45, C46, C49, C53); 6 fixed links listed as exceptions (C01, C02, C03, C05, C11, C13). Rule V1 of the independent check: 20 PASS, 3 FAIL (C39, C42: loop more than 150 mm from the plug; C53: allowance only), 16 OPEN |
| Power and signal 30 mm apart, listed sections (item 1) | not evaluated; power and signal share bundle bodies in the lift boxes | 11 sections under 30 mm listed with reason; separation means defined in 2 (lane walls of the three lane yokes; chain separators) and in part in the riser duct (divider wall up to Y 231); OPEN in 9 |
| Power spine in the rear half (item 1) | not evaluated | rule S3 of the independent check: 22 PASS, 0 FAIL |
| Sharp edges (item 1) | one strip in the model (TW-02 cable window) | A1 46 places where a sharp sheet edge lies within 10 mm of a cable body, B1 51: 36 and 41 with strip type and length, 10 hole edges OPEN (grommet type not chosen) |
| Safety circuit run (decision W5-5) | rule F1 of the independent check: 23 bodies hold C18, C19 or C20 together with other circuits | C18, C19, C20 in 16 own bodies on own tie points over the whole route; own compartment in the chain |
| Energy chain: cable list (item 5) | C07, C09, C19 as five round pipes side by side | 8 cables, 10 cores: C07, C09 (2 cores each), C31, C32, C53 in the power compartment; C40, C49 in the data compartment; C19 in the safety circuit compartment |
| Energy chain: compartments (item 5) | none | 3 compartments, 2 separator lines (igus 21.1, wall 2.5 mm, 24 pieces; https://www.igus.com/product/21.1); separators are not bodies of the model |
| Energy chain: fill (item 5, target 60 %) | not evaluated | 22.3 % (318.8 of 1428 mm2); OPEN while four diameters are assumed |
| Energy chain: width in one layer, inner width 68 mm (item 5) | not evaluated | 68.1 mm with the cables touching, 74.4 mm with the 10 % clearance of the maker, 91.9 mm with a separator between every two cables: does not fit in one layer; C53 lies in a second layer on C31 and C32. OPEN (H-5) |
| Energy chain: strain relief at both ends (item 5) | none | tiewrap plates of both brackets, 7 teeth for 7 cables of the first layer; C53 has no tooth: OPEN |
| Energy chain: bend radius in the chain (item 5) | not evaluated | chosen types 52.5, 37.5, 46 mm against 75 mm: met; assumed types 55 and 60 mm: OPEN |
| USB (item 4) | C40 and C49 end at R-SIG (1023 and 858 mm); lengths to the devices not in the model | C40 route 2622 mm, cut 2960 mm; C49 2528 mm to the joint window of the enclosure, the part to the chest camera is not modelled; type on HOLD; plug clearance at the ports not evaluated (no plug chosen) |
| Rotor shells of the hub motors, limit 10 mm (decision W5-6) | smallest distance 16.0 mm (C36a, C36b), measured for this paper | smallest distance 16.0 mm |
| Lift travel 350 mm | not evaluated | 0 fixed parts in the travel of the cable bodies that move with the lift; 0 moving parts pass a fixed cable body |
| Contacts with parts, no volume threshold | freeze: C04b 0.395 mm3 and C00 0.140 mm3 with the cover; release: both 0 (2.3). The other bodies were not scanned by the harness engineer; the fine scan of the independent check covers them. Pre-check of the model: 8 (A1) and 9 (B1) hits at cable ends inside plug or device envelopes | 0 common volumes in 847 body pairs (A1) and 858 (B1), every volume above 0.0001 mm3 listed |
| Keep-out of the brake resistor HS100 | not evaluated | only the lead ends of C29r lie in the box |
| Bend radius (item 3) | 115 (A1) and 126 (B1) bends under the rule of the builder, counted on 67 and 61 bodies; 16 bodies without bend count | 274 (A1) and 289 (B1) bends under the rule, every cable and every corner counted |
| Cable count and length | A1 38 cables, 22.80 m; B1 39 cables, 23.76 m | A1 39 cables, 29.18 m; B1 40 cables, 30.08 m. The difference is C31, C32, C40, C49 routed to the lift top (1.4 to 1.7 m more each) and C53 (1.44 m). The other cables read 0 to 17 % shorter; one reason is that stage 1 measures along the rounded centreline and the rev 4.3 builder along the corner points |
| Rows without a body | not listed | 26 rows listed with the reason (section 5, H-12) |

## 5. Open points with proposed owner

Every point is "to confirm". Nothing of this section goes into the release documents of rev 4.4 as a released value.
The numbers H-1 to H-17 belong to this paper only. In the open points register of the package they stand together under OP-42.

### 5.1 Clearances and routes

| No | Point | Measured | Proposed owner |
|---|---|---|---|
| H-1 | C00 between the fuse block F0 and the cover | Gap 11.4 mm (fuse block envelope top Y 282.6, cover deck underside Y 294.0) for OD 10.5 assumed: 0.426 mm to the fuse block envelope and 0.450 mm to the cover in the release. One more bend under the rule on C00 (5 instead of 4). | mechanical designer (room); electrical lead (cable OD, lug) |
| H-2 | C04b at the BMS and under the cover | Gap 10.9 mm between the tray wall (Z 247.5) and the BMS front cap (Z 258.4) for OD 10.5 assumed: 0.250 mm per side; 0.480 mm at the negative stud bar; 2.129 mm to the cover, 1.531 mm to the support MMP.05.00.00.001 in the release. | mechanical designer; electrical lead |
| H-3 | Cable channel of the lift boxes | Channel X -107 to -63; free width 37 mm between the floor rib and the tie bridges; stage 1 puts 36 mm of cable there: power flat and signal flat 0.25 mm apart, lid stop cable 0.25 mm beside the signal flat. No room for a divider. | mechanical designer (channel width); electrical lead (cable list to the lift top) |
| H-4 | Riser top, chain exit, rear floor connectors, lift box B windows | Room of 27, 20, 15 and 16 mm for turns that need 22.5 to 28 mm with the chosen types (3.4) | mechanical designer; electrical lead (angled plugs) |
| H-5 | Width of the energy chain | The cable list of stage 1 needs 68.1 mm touching and 74.4 mm with the clearance of the maker, against 68 mm inner width; C53 in a second layer without a tooth on the tiewrap plates. Four diameters are assumed. The CAN cables of the arms (C45, C46) and the spare pair for the lift homing sensor are not in the list yet. | open point OP-41 (a wider chain is a choice between purchased parts); electrical lead (cable list and types) |
| H-6 | USB lengths of C40 and C49 | C40 cut 2960 mm; C49 2528 mm in the model plus the part to the chest camera that is not modelled. Limit of the task: 3 m passive. Type on HOLD. | electrical lead |
| H-7 | Bundle beside the rivet nuts of the NAV-003 holder (finding 18 of the trade review "rivet nuts" of this round) | Numbers of the reviewer, released harness: "In B1 the bundle of segment 58 passes 0.60 mm from the tail of the rivet nut at Z -72.0 and 0.44 mm from the line of a screw that would stand out of that nut. Segment 25 passes 1.56 mm from the nut at Z -48.0." In A1 the nearest bundle is 4.88 mm from both nuts. He asks for 5 mm (his shop rule) or a cap on the two tails, and the screw kept at M4 x 12. Stage 1 met the same nut in B1: the corner at (284, 150, -60) had to be limited to 10 mm to pass under it. | harness engineer of the next round; mechanical designer (cap) |
| H-8 | End stubs to places that are not known | C16 ends at the wall window of lift box B; C45 and C46 end at R-SIG; C49 ends at the joint window of the enclosure; C53 ends at the joint of the two enclosure modules. The far ends are not modelled. | electrical lead |

### 5.2 Purchased items and open values

| No | Item | State | To confirm | Proposed owner |
|---|---|---|---|---|
| H-9 | Cable types and ODs | Chosen: C07 / C09, C19, C53 (3.2). All other 35 (A1) cables carry an assumed OD and an assumed rule (3.3). | type, OD and bend radius from the data sheet for every cable | electrical lead |
| H-10 | Tie mounts | 32 OPEN tie points in A1 and 33 in B1 need a tie mount on an existing screw, a tie slot pair or a tie eye; no part number. 2 more OPEN at the chain tiewrap plates (C53). No new hole and no part change was allowed in this round (decision W5-3). | fixing type and part number per zone: rear zone (TW-01, TW-02), front bay under and above the deck, middle zone, upper zone | mechanical designer; electrical lead for the part choice |
| H-11 | Separation means | 9 of 11 listed sections have no verified separation part. The sleeve for the safety circuit group (braided sleeve or spiral wrap) has no type. | type per section, or an accepted reason | electrical lead |
| H-12 | 26 wire list rows without a body | Stage 1 lists them with their reason: kit leads of the arms, wrist and head camera cables, regen resistor leads, traction feeds and returns, contactor links, safety relay wiring, lift motor and Hall leads, BMS leads, sensor drops, spare pair. 19 of them are marked "to confirm by the electrical lead"; 7 have known ends or are kit parts. | ends, type and whether a body is wanted | electrical lead |
| H-13 | Grommets at hole edges | 10 places where a cable passes a hole edge: ELB-01 3, BASE-01 6, TW-02 1 (same count in A1 and B1). No grommet type. | grommet type per hole diameter and sheet thickness | electrical lead (type); mechanical designer (hole sizes) |
| H-14 | Edge protection strips, list of the study | A1: Panduit GEE62F-C 26 places, 875 mm (ELB-01 12 places 450 mm, TW-01 9 places 230 mm, ZB-01 4 places 160 mm, support MMP.05.00.00.001 1 place 35 mm); Panduit GEE55N-C 4 places, 370 mm (TW-02); HellermannTyton G51NA-PA6-NA 251-21110 3 places, 250 mm (cover, cover flange; 0.8 mm sheet); HellermannTyton G51NB-PA6-NA 251-21209 3 places, 125 mm (ARCH-01, BASE-01, LDR-04; 2.0 mm sheet). B1: GEE62F-C 31 places, 1175 mm (ELB-01 17 places 750 mm); the others as A1. A length is the part of the edge that lies within 10 mm of a cable body, rounded up to 5 mm, without waste. The strip type follows the bare sheet thickness (0.4 to 0.9 mm G51NA, 0.91 to 1.57 mm GEE62F-C, 1.58 to 2.1 mm G51NB; TW-02 as decided in W3-4). Only the strip of the TW-02 cable window is released (decision W3-4, with its own lengths). | type per edge, see H-15 and H-16; lengths on the first unit | electrical lead |
| H-15 | Clamp range of the strips against the coated sheet (finding C-08 of the trade review "coating" of this round) | The strips of the study were chosen for the bare sheet thickness. Numbers of the coating reviewer: film 60 to 100 micrometres per face; on 2.0 mm sheet (ARCH-01, BASE-01, LDR-04) the strip is G51NB-PA6-NA 251-21209 with a panel range of 1.3 to 2.1 mm; "The coated edge is 2.12 to 2.20 mm, outside the range by 0.02 to 0.10 mm, and 2.2 to 2.4 mm with the rim rule" (his rim rule: 0.1 to 0.2 mm per side at cut edges, a shop rule). He notes that the data line gives "B 2.4" for this strip: "if that is the slot width the edge may still enter: to confirm". For the 1.2 mm edges he gives 1.32 to 1.40 mm coated: inside the range of GEE55N-C (1.2 to 1.6 mm) and of GEE62F-C (0.91 to 1.57 mm). Not in his review, same arithmetic: 0.8 mm sheet coated 0.92 to 1.00 mm, inside the range of G51NA (0.4 to 1.3 mm). | When a strip type is fixed, its clamp range must cover sheet plus two films (60 to 100 micrometres each). At the three places on 2.0 mm sheet choose the strip by the coated thickness, or record a trial fit. | mechanical designer (sheet and film values); electrical lead (strip type) |
| H-16 | Temperature limit of Panduit GEE62F-C (side note of the coating reviewer) | His note: the study assigns GEE62F-C "to every other 1.2 mm edge (TW-01, ELB-01, ZB-01, support .001). Decision W3-4 rejected this strip for the TW-02 window because it is rated to 50 C and the window sits in the 55 C zone. TW-01 is in the same zone." In the study TW-01 carries 9 places, 230 mm, of this strip. The zone temperature of the ELB-01, ZB-01 and support places was not compared. | Strip type for the edges of TW-01 (GEE55N-C as on TW-02, or another type rated for the zone), and the zone temperature at ELB-01, ZB-01 and the support against the 50 C limit. | electrical lead (type); mechanical designer (zone temperatures from the thermal check) |
| H-17 | Loop places without room in the path | 7 loops exist as 50 mm allowance in the cut length only; the path beside the connector shows 5 to 13 mm. | place and fixing of each loop on the first unit | electrical lead; harness engineer of the next round |

## 6. What the next round needs before it starts

Decisions:

1. Chain: stay with igus 1500.068.075.0 (68 mm inner width) or take a wider chain; which cables go through it (C45, C46, spare pair). It is not decided (open point OP-41): it is a choice between purchased parts.
2. Whether new holes, tie slots and small part changes are allowed for tie points (they were not in this round, decision W5-3). Without them 34 tie points stay OPEN.
3. Whether the four parts that limit the turns may change: riser connector plate or lift box A floor (27 mm), duct of UPR-J02 (20 mm), rear floor feed-throughs (15 mm), windows of lift box B (16 mm). Or angled plugs at these places.
4. Room for C00 over the fuse block and for C04b at the BMS front cap, or accepted as they are with a real cable OD.
5. The bend rule for shielded signal, CAN and safety circuit cables without a chosen type (6 x OD was an assumption of the harness engineer), and for C42.
6. How the result is judged where a part limits the radius: a list of accepted places with the reached radius, or no release of the harness until the parts change.

Data:

1. The schematic of the electrical lead with every cable end (no file dated 17 Dec 2026 was in the input folder during this round).
2. Type, OD and data sheet bend radius of every cable; first the cables to the lift top (C16, C24, C31, C32, C40, C49), the 25 mm2 battery cables and the CAN cables.
3. Plug types with body and overmould dimensions at every device port of the front bay and of the lift-top enclosure; which plugs may be angled.
4. USB concept for C40 and C49 (active cable, other port, or hub place).
5. The 19 rows to confirm (H-12) and the far ends of C16, C45, C46, C49, C53 (H-8).
6. Fixing parts with part numbers: tie mounts, grommets, sleeves, edge strips with clamp range and temperature rating (H-10 to H-16).
7. Zone temperatures at the edges that carry strips.

## 7. Not done, not verified

- Stage 2 of the routing (re-routing of the front bay junction and the longer stubs) was stopped. The count "65 to 90 bends removable by routing" is an estimate.
- The split of the bends into the groups P, T and R is by place and by the reading of the model by the harness engineer. Not every corner was tested with an alternative path.
- The measures in the column "What would remove it" are not designed and not checked for collisions, assembly or cost.
- Stage 1 was never staged into the assembly model. The independent check did not see stage 1 bodies; its body rules (names, split, shared bodies, edges) are confirmed for stage 1 only by the build numbers of the harness engineer.
- B1 was not run through the independent check.
- The released harness was not checked by the harness engineer for tie spacing, segregation, edges, lift travel or chain fill; the rev 4.3 builder holds no data for these rules.
- Plug clearances at USB ports, real plug dimensions and loop places were not checked; no plug type is chosen.
- No pin-level wire list, formboard, routing view, label list or assembly step of the WP5 task (item 7) exists for the release. The documents made from stage 1 data are not release documents.
- Nothing was validated on hardware.

## 8. Sources in the working folder

These files are not part of the package. They are named so that the next round finds them.

| What | Where |
|---|---|
| Stage 1 sources, tools and how to install again | `rev44/wp5b/README.md` |
| Stage 1 results as installed (paths, declarations, bodies, own run of the independent check) | `rev44/wp5b/stage1_out/` |
| Stage 1 files beside the released ones, used by no script | `h24/spec_wp5_stage1.py`, `h24/build_wp5_stage1.py`, `h24/table_wp5_stage1.py`, `r7/stage24_wp5_stage1.py` |
| Released harness: specification, builder, table script, cable tables per configuration | `h24/spec.py`, `h24/build.py`, `h24/table.py` (the two scripts are byte-equal to `h24/build_rev43.py` and `h24/table_rev43.py`), `h24/A1/cable_table.json`, `h24/B1/cable_table.json` |
| Format of the path and declaration files | `rev44/checks/cable_paths_FORMAT.md`, version 1.0 |
| Data sheet values with page numbers | `rev44/datasheets_wp2_wp5.md` |
| Work record of the harness engineer and source of this paper | `rev44/wp5_notes.md`, `rev44/wp5_findings.md` |
| Trade reviews quoted in section 5 | `rev44/checks/review_coating.md` (finding C-08 and side note), `rev44/checks/review_rivet_nuts.md` (finding 18) |

Checks behind the numbers:

- Stage 1: builds of 17 Dec 2026 at 14:00 (A1) and 14:02 (B1); pre-check of every cable body against every part body of the frozen model (common volume, rotor shells, lift travel, keep-out, sharp edges); own run of the independent harness check on A1 at 14:25.
- Released harness: rebuild at 14:40 equal to the freeze logs in every line; rebuild with the two changed routes at 14:56; proof of 2.3; pre-check of the model at 15:13; bends by place from the segment lists of the builder; rotor shell distance measured at 15:20.
