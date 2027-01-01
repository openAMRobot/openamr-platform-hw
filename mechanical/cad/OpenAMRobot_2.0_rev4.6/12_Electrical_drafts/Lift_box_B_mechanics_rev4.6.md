Working paper of work package 2 of rev 4.6, state of 31 Dec 2026. Where it differs from the release notes, the open points register or a drawing of this package, those govern.

# Lift box B for the solderless build: mechanical design (rev 4.6, WP2)

> Package copy of a working paper of the design team, with its text as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it. Numbers of the form K46-n are decisions of the design team in its decisions record, a project record; the release notes state those that a reader of this package needs. A script, printout or table that the paper names without a folder and that is not found in this package is a file of the working folder, a project record as well. Line numbers that the paper cites are those of the working files; in a package copy the same text can stand a few lines further down.

Issue 8 of 2026-12-30 04:12:37, signed in section 23 (corrected there on 2026-12-30 12:17:48, 2026-12-30 17:22:39 and 2026-12-31 00:30:44): body rev T, retainer rev B and the screw shield DFR0060 of package rev 4.6 issue 8. Sections 1 to 22 describe the box up to package issue 7, with the body rev S, the retainer rev A and the DFR0131 (record of issue 7). The table of section 3 has a column of its own for issue 8, and the print table of section 6 gives the parts of issue 8. Where section 23 gives another value, section 23 counts.
State in issue 8: MEC-024-B body rev T, MEC-024-B lid rev N, MEC-024-C rev B, MEC-024-D rev A: PRELIMINARY: do not print before the delivered shield DFR0060 is measured (bench gate 1). The CAN pair on the pins PB8 and PB9 of the NUCLEO-G491RE is pending, per draft PR #30; the body may change.
Issue 7 of 2026-12-25 12:45:11, signed in section 21; correction of 2026-12-25 23:23:31 in section 22 (this head: the present issue of the paper and the dumps of the model records). Issue 7 works in an order of the system architect of 25 Dec 2026: two places name the controller board without the name of the earlier board (table of section 8, list of section 10), and the body MEC-024-B is rev S in package rev 4.6 issue 5 (status line below, table of section 6, record of section 13); nothing else is changed by issue 7. Issue 6 of 2026-12-24 10:52:42, signed in section 20: the revisions in the two lists of section 18 stand in brackets as history (order of the system architect of 24 Dec 2026); nothing else is changed by issue 6.
Issue 5 of 2026-12-21 04:00:00, signed in section 19: point 3 of section 18 no longer lists the replaced names of neighbouring parts (order of the system architect of 21 Dec 2026 04:01: the paper goes into the package and names no old revision of a part); nothing else is changed by issue 5. Issue 4 of 2026-12-21 03:53:19, signed in section 18: the choices A, B and C of the ground terminal wiring are called alternative A, alternative B and alternative C (ruling of the system architect of 21 Dec 2026 03:16 for the whole team; 7 places in the table of section 5.4); no value, no finding and no state of the paper is changed by issue 4. Issue 3 of 2026-12-21 01:46:45, signed in section 15; correction of 2026-12-21 02:02:01 in section 16 (what the four drawings print: status cell, line under the title block, hold note) and of 2026-12-21 02:14:02 in section 17 (reference of the hold note). It works in the ruling of the system architect of 21 Dec 2026 on the hand-back of issue 2 (decision K46-29): the four printed parts of lift box B are PRELIMINARY; the order of assembly of section 7.2 is confirmed; no printed part is changed in this run; the feather edge of section 6, exception (d), is accepted for the prototype set with a check at the first print. Changed against issue 2: this head and the status line below, section 6 exception (d), the first line of section 7.2, section 11 points 5, 8, 10, 13 and 15, the first lines of section 13, the state column and the last paragraph of section 14. New: section 15. The state before is kept as liftbox_B_mech.md.before_K46-29 (project record).
Issue 2 of 2026-12-21 01:17:04, signed in section 14. It works in the findings A46-01 to A46-13 of the review by the assembly engineer (review_liftbox_mech_by_assembly.md (project record)) and the rulings of the system architect on them (K46-25 and the order of 21 Dec 2026). Changed against issue 1: this head, sections 1, 5, 6, 7, 8 and 11, three marked sentences in sections 9 and 10, the first lines of sections 12 and 13. New: sections 5.1 to 5.6, line 9.7 and section 14. The state before is kept as liftbox_B_mech.md.before_A46 (project record).
No geometry is changed in this issue. Every body, revision letter, size and count of issue 1 stands. Where a finding can only be cured by a change of a printed body, section 11 gives the size of the change and what it costs in the model; the system architect rules.

Record of issue 7: Status: Prototype candidate (prototype set; bench gates 1 to 7 before any further use): MEC-024-B body rev S, MEC-024-B lid rev N, MEC-024-C rev A, MEC-024-D rev A. Part release state of these four parts: PRELIMINARY (decision K46-29 of 21 Dec 2026; it replaces the state "released" of K46-18, section 13 R1). The sentence of the ruling, as the drawings, the print index and the printing guide carry it: "PRELIMINARY: do not print before the delivered shield DFR0131 is measured (bench gate 1). The landing on the pins CN7-6, CN7-8, CN10-12, CN10-14 of the NUCLEO-G491RE is not solved; the body may change." The print files (STL, 3MF), the STEP files and the drawings stay in the package with this mark, for review. After the measurement the team decides the landing and, if needed, a change of the body; then the parts are released for the prototype set (section 15). This paper names no later status: which status follows which bench gate is set by the system architect with 11_QA/bench_gates.md.
The model records are an Implemented change. In package rev 4.6 issue 5 they are in the dumps of the third staging of 2026-12-25 (index A1 19:03:40, B1 19:08:31), with the body as rev S. The measurements and tests of sections 5 and 9 were not read again on these dumps: they hold the values of 2026-12-20 (sections 5.2 to 5.6 and 9.7: the staged dumps A1 23:06, B1 23:13; sections 5.1 and 9.1 to 9.6: the build and the dumps of that day before the staging). Section 21, point 2, says what differs in the body since then. Staging and the release chain are run by the system architect.
No physical validation exists. Every size of a purchased board in this box is an assumed value (section 8).
All tests and measurements in sections 5 and 9 are the author's own, not the independent check.

Frame used below: X forward, Y up, Z to the right of the robot. The box sits on the rear face (X -60) of the fixed profile of the lift column. Depth of the box is X (lid to the rear), length is Y, width is Z. All values in mm. Where a level is given as h, it is the height above the floor of the box (X -63.0), towards the lid.

## 1. Result in short

- The box is 16 mm wider (left wall moved out) and its lid has a raised cover 14 mm high over the shield stack. Clear depth under the raised cover: 58.0 from the floor. Under the flat part of the lid: 44.0 as before.
- Fixing of the box to the robot, the seat of the controller board, the cable channel, the open lower end and the lid fixing principle are unchanged. No mating part and no load-bearing part is changed. No STOP ITEM.
- The five PTFIX blocks stand in a printed pocket under a printed terminal frame (new part MEC-024-D). No maker mounting article is needed. The blocks are held by form, not clamped (section 5.5).
- The two shields are stopped from lifting off by a printed retainer (new part MEC-024-C) on two posts. It comes off with two screws.
- No cable has a common volume with the contents of the box in the staged dumps (section 5.6).
- One decision is open for the system architect and the electrical lead: the right terminal row of an 80.5 mm wide shield has its wire room in the cable channel (section 4, item 3).
- Not solved in this box, each stated with its size and none changed in this issue: the landing of the four leads on the morpho pins (section 5.2, open point 10); the place of the power terminals of the IFX007T and the way of their cores (5.3, point 11); tie points at the level of the leads and beside the right terminal row (5.4, point 13); the play of the PTFIX blocks (5.5, point 12).

## 2. Part numbers and revision letters

| Part | Number | Revision | Before | Kind |
|---|---|---|---|---|
| Lift box B body | MEC-024-B | R | Q | changed, PETG |
| Lift box B lid | MEC-024-B | N | M | changed, PETG |
| Shield retainer | MEC-024-C | A | none | new, PETG |
| Terminal frame | MEC-024-D | A | none | new, PETG |
| Lift box A lid | MEC-024-A | L | L | not changed (rebuilt by the same script part "lids", same geometry) |

Letters I and O are not used. R and N were not released before for these parts.
New fasteners per robot: 4 heat-set inserts M3 x 5.7 (2 posts of the terminal frame, 2 posts of the retainer) and 4 screws ISO 10642 M3 x 8. The dry run of p45_new.py (project record) lists them in its fastener delta: the BOM must follow (technical writer).

## 3. Dimensions before and after

| Item | Released (body rev Q, lid rev M) | Rev 4.6 up to issue 7 (body rev R and S, lid rev N) | Issue 8 (body rev T, lid rev N, retainer rev B) |
|---|---|---|---|
| Outside of the body (X x Y x Z) | 50 x 175 x 101 (Z -50.5 to 50.5) | 50 x 175 x 117 (Z -66.5 to 50.5) | 50 x 175 x 120 (Z -66.5 to 53.5) |
| Outside with the lid | 50 x 175 x 101 (lid face X -110) | 64 x 175 x 117 (top of the raised cover X -124) | 64 x 175 x 120 (top of the raised cover X -124) |
| Compartment width | 74.0 (Z -47.5 to 26.5) | 90.0 (Z -63.5 to 26.5) | 90.0 beside the low wall (Y 570 to 674, Z -63.5 to 26.5); 86.5 below it (Y 532 to 566, up to Z 23.0); 88.0 above it (Y 675 to 683, up to Z 24.5) and 87.0 (Y 683 to 691, up to Z 23.5) |
| Width in the stack zone | 74.0 | 90.0 up to the channel wall; from Y 599 to Y 673 the channel wall is open above X -82, so the clear width there is 111.0 (to the outer wall Z 47.5) | as in issue 7, but the clear width above the low wall is 114.0 (Z -63.5 to the outer wall Z 50.5) |
| Compartment length | 159.0 (Y 532 to 691) | 159.0, unchanged | 159.0, unchanged |
| Depth, floor to lid | 44.0 (X -63 to -107) | 44.0 under the flat lid, 58.0 under the raised cover | unchanged |
| Raised cover, inside | none | top 77 x 62 (Y 597 to 674, Z -42 to 20) at X -121, sides 45 degrees, 105 x 90 at the lid plane | unchanged |
| Raised cover, outside | none | top 81 x 66 (Y 595 to 676, Z -44 to 22) at X -124, base 109 x 94 at X -110 | unchanged |
| Walls | 3.0 | 3.0; roof of the raised cover 3.0; its sloping sides 3.5 square to the face | 3.0; the channel wall is 2.0 thick beside the edge of the controller board (Y 675 to 683) |
| Cable channel | Z 29.5 to 47.5, open at both ends | unchanged | Z 26.0 to 50.5 over Y 524 to 566 (24.5 deep), Z 26.5 to 50.5 over Y 678 to 699 (24.0 deep), Z 29.5 to 50.5 beside the low wall (21.0 deep); open at both ends |
| Holes to the column | dia 6.6 at Y 544 and Y 689, Z 0 | unchanged (test PASS) | unchanged |
| Lid screws (Y, Z) | (528, -43.5) (695, -43.5) (528, 22) (695, 22.5) | (528, -59.5) (695, -59.5) (528, 22) (695, 22.5) | unchanged |
| Insert bores in the body | 5 (4 lid, 1 board boss) | 9 (4 lid, 1 board boss, 2 terminal frame, 2 retainer), each dia 4.0 x 6.7 | 10 (4 lid, 1 board boss, 2 terminal frame, 3 retainer), each dia 4.0 x 6.7 -0 / +0.3 (model 6.85) |
| Volume, solid PETG at 1.27 g/cm3 | body 142.3 cm3, 181 g; lid 48.6 cm3, 62 g | body 156.9 cm3, 199 g; lid 66.7 cm3, 85 g; retainer 4.8 cm3, 6 g; frame 4.6 cm3, 6 g | body 165.9 cm3, 211 g; lid 66.7 cm3, 85 g; retainer 14.7 cm3, 19 g; frame 4.6 cm3, 6 g |

## 4. Design reasons

1. Depth in a raised cover, not in a deeper box. Two energy chains hang behind the box on both sides: their bodies start at X -126, at Z 55 to 83 and Z -95 to -67. A box 58 deep over its full width would bring its rear left corner to 2 mm from the left chain. With the raised cover the flat lid stays at X -110 and the smallest distance from the lid to a chain link is 16.42 (measured, section 9.4). The raised cover stands between the chains (23 and 33 to the side).
2. Width added on the left only. The bracket MEC-013 sits on top of the box and its harness opening lies over the cable channel (about X -106 to -70, Z 24 to 43, measured on the released body). The channel and its wall therefore stay where they are; a harness cannot step 13 mm sideways within the 27 mm below that opening. MEC-013 is not changed.
3. Right terminal row. A shield 80.5 wide centred on the controller board reaches from Z -51.25 to 29.25. The channel wall stands at Z 26.5 to 29.5. The wall is therefore open to the lid beside the stack (Y 599 to 673, above X -82, edges with a bead R2), and the right terminal row and its wires pass over the low wall into the channel zone. The lower window of rev Q (Y 567 to 595, above X -76) lies directly below this opening; its upper bar would hang free at one end, so it is left out and the opening runs to the lid from Y 567 to Y 673. The wall has no bridge left for the print (rev Q had two windows with bridges 28 long). In the model the upper harness bundles lie 0.95 to 1.65 beside the assumed terminal row: for wiring and service they are tied to the outer wall of the channel (cable harness engineer). Alternative, prepared as parameter SEAT_DZ = -13 in the script and NOT built or tested: seat, raised cover and left wall 13 mm further left with a full channel wall. It needs the controller board assembly of the model moved by the model engineer and a new placement of the seat; it is not the state of this revision.
4. Left wire room 12.25 (wall Z -63.5, assumed edge of the terminal row Z -51.25). The dimension record asks for about 10 per side for side wire entry (12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 6); 12.25 follows from moving the wall by a whole 16 mm. The tie ribs at Y 599 and Y 673 reduce it to 6.25 over 4 mm of length each, below and above the terminal row.
5. Screwdriver. The terminal screws are assumed on the face towards the lid. In the model both terminal rows stand outside the outline of the IFX007T board (5.75 on the left, 6.35 on the right) and outside the retainer, so a screwdriver reaches them from the rear with the lid off. The rule stays: all terminals are wired before the IFX007T is stacked.
6. PTFIX fixing: printed pocket with a printed frame, no maker article. The flange 1049503 is not used because the position of its hole on a block is not in the documents at hand; an insert set in the wrong place means a new body, a frame that does not fit means a new frame of 6 g. The frame lies 0.3 above the block tops and covers their rim by 1.25 to 1.3; the wire entries stay open. Each block can be taken out after the two frame screws.
7. Retainer as a stop, not as a clamp. Two rails 2 wide lie over the two header rows of the IFX007T (Z -35.13 and 13.13, 48.26 apart: ST UM2505 Figure 6). Their stops end 0.3 above the assumed board face. The stack cannot lift off its headers by more than that; no force is put on the boards.
8. Left wall, lid screws: the two left lid screws and their inserts move 16 mm with the wall. Screws, inserts and countersinks are the same types as before.

## 5. What is inside (places)

- Controller board NUCLEO-G491RE: seat as rev Q (boss with insert M3 x 5.7, two pegs dia 3.0, two hooks; 1 screw ISO 4762 M3 x 6). Not changed.
- DFR0131 on the controller board: board at X -87.2 to -85.6, Y 601.4 to 668.7, Z -51.25 to 29.25; terminal rows 7.5 wide along both long sides. Size and place assumed.
- IFX007T shield on the DFR0131: moved 12.6 mm to the rear against the released model (it stood directly on the controller board there). Size assumed.
- Five PTFIX 6X1,5 blocks in one row at Y 562 to 584, from the left wall: BK "AGND 1", GY "A4", BK "AGND 2", RD "3V3", BK "GND IN". Pocket inside 63.0 x 22.0, rim 2 wide and 6 high. Labels on the 9.5 wide rail of the terminal frame, in the order of the blocks. Free above the block tops to the lid: 26.3 (the dimension record asks for 15 for the conductors).
- Tie points, each for a cable tie 2.5 wide: four bridges on the floor at Y 594 (Z -52, -39, -26, 2) for the resistor and diode bodies in their sleeve; one bridge at (Y 581, Z 21.5) as strain relief of the wires that come from the channel; two ribs on the left wall at Y 599 and Y 673. A bridge is a beam 8 x 4, 5 high, with a passage 4 x 2.5 under it. A rib is 4 long, stands 6 from the wall and reaches h 29; its slot 3.0 x 1.6 lies at h 23 to 26, the level of the terminal rows (h 24.2 to 32.7). The four bridges at Y 594 lie in the slot between the terminal frame (Y 588) and the controller board (Y 599.45), 11.45 wide and about 21 deep: their ties are threaded before the boards and the blocks go in (section 7.2, step 2). No tie point exists at the level of the leads above the block row, and none beside the right terminal row (section 5.4, open point 13).
- Tie slot pairs of the channel wall: the lower pair is unchanged (Y 557.5 to 562.5). The upper pair moved from Y 657.5 to 662.5 to Y 679 to 684, because its old place is now open.
- Cable entries: at their places (channel open at both ends, open lower end between the lid insert pillars, entry from the channel at Y 567 to 595 above X -76, cable passage Y 622 to 650 above X -72). No new entry. The change of the channel wall is the opening to the lid from Y 567 to Y 673 (reason 3): the new wiring needs it for the right terminal row, and the lower entry lost its upper bar for the print.

Sections 5.2 to 5.6 are measured on the staged dump B1 (index 2026-12-20 23:13:11, tag r46h; 5.6 also on A1, 23:06:25) by a46_room.py (project record), output a46_room.out.txt beside it. Assumed envelopes in these measurements: the DFR0131 board (body 2095, 67.3 x 80.5 x 1.6), its two terminal rows (2096, 2097, 63.3 x 7.5 x 8.5), the IFX007T board (1842, 68.6 x 53.4 x 1.6) and its components (1843, 54 x 40 x 15). The controller board is the board model of the released assembly.

### 5.1 Free distances with the lid closed (model, assumed envelopes)

| From | To | Free |
|---|---|---|
| Tallest IFX007T part | roof of the raised cover | 6.20 |
| IFX007T board | lid | 17.82 |
| Terminal rows of the DFR0131 | lid | 12.26 |
| Left terminal row | left wall | 12.25 (6.69 to the tie rib) |
| Right terminal row | bead of the low channel wall | 5.20 |
| DFR0131 and IFX007T board | lower retainer post | 3.40 |
| Retainer rails | IFX007T component envelope, sideways | 2.13 (left), 4.13 (right) |
| Retainer stops | IFX007T board face | 0.30 |
| Retainer | lid | 1.00 |
| Retainer | DFR0131 terminal rows | 8.80 |
| Controller board edge | lower retainer post | 1.45 |
| Terminal frame | PTFIX block tops | 0.30 |

Cooling of the IFX007T: no retainer material stands over the component envelope (0.00 mm3 in the column behind it). The roof of the raised cover carries the four ventilation slots 3 x 40 of the old lid, now 6.2 above the tallest part.

### 5.2 Room round the morpho pins CN7-6, CN7-8, CN10-12, CN10-14 (finding A46-03)

Pin places. The model carries no pin numbers. Rows: counted from the upper (USB) end, two pins per row. This count is checked against the model at three pins of the pin list of 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md (section 5, from UM2505 Table 16) that also stand on the Arduino sockets: CN7-28 and A0, CN7-16 and 3V3, CN10-25 and D6 have the same Y within 0.01. Columns: which of the two columns of a row carries the even pin is in no record at hand and not in the model. It is taken here as the column next to socket CN6 for CN7 and the outer column for CN10 (layout of the ST manual UM2505, not opened in this work). Rows and columns: to confirm on the delivered unit. The room of the table holds for either column of a row; the one difference is named in the row "Place in the model".
Levels (h): lower pin tips 1.44; underside of the controller board 9.96; its top face 11.60; top of the plastic body of the pin header 14.14; upper pin tips 19.98; underside of the assumed DFR0131 22.60. Pins: bodies 1760 (CN7) and 1757 (CN10).

| Direction in which a lead can leave | CN7-6 and CN7-8 (logic supply of cable C24) | CN10-12 and CN10-14 (CAN cores of lead LB-12) |
|---|---|---|
| Place in the model | rows 3 and 4, Y 645.14 and 642.60; columns at Z -42.75 and -40.2. With the even pins in the column at Z -40.2, the pins CN7-5 and CN7-7 stand between them and the left wall | rows 6 and 7, Y 637.52 and 634.98; columns at Z 18.2 and 20.75. With the even pins in the outer column at Z 20.75, nothing stands between them and the channel wall |
| Top side, along the pin: above the pin tips | 2.62 to the assumed DFR0131 board (35.99 to the lid where no board covers the row) | 2.62 (36.00) |
| Top side: top face of the controller board to the assumed DFR0131 | 11.00; above the plastic body of the header 8.46 | 11.00; 8.46 |
| Top side, sideways outward | 19.47 to the left wall, nothing between. The first 7.22 lie under the assumed DFR0131 board, the last 12.25 are the left wire room, open to the lid | 3.98 to the beads of the channel wall. At these rows the wall is the cable passage (Y 622 to 650, open above h 9): a lead passes straight into the cable channel. There the model has the end of cable C16 at 4.98 and a harness bundle at 8.43 from the pins; outer wall at 25.48 |
| Top side, sideways inward | 2.50 to the next pin header, 2.59 to socket CN6 | 2.59 to socket CN5 |
| Top side, along the row beside the connector | strip 4 wide: free 49.6 upward and 53.3 downward (to the terminal frame) | strip 3.98 wide between the connector and the beads of the wall, free along the whole row |
| Bottom side, along the pin: below the pin tips | 1.44 to the floor | 1.44 |
| Bottom side: underside of the controller board to the floor | 9.96 | 9.96 |
| Bottom side, sideways outward | 19.47 to the left wall, nothing between | 3.98 to the low wall of the cable passage (it stands to h 9; the board edge ends 2.0 before it); 4.48 to the wall face at the floor |
| Bottom side, sideways inward | 7.70 to the first part on the underside of the board | 3.60 to the pins of socket CN5 |

Against the landings of 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 1.7.3:
- M1, a crimp housing 1 x 2 pushed on from the lid side (14.00 long along the pin as read there, plus the bend of its wires): it has 8.46 above the plastic body of the header under the assumed DFR0131. It does not fit: short by 5.54 before any wire bend. If the delivered DFR0131 does not cover the two morpho rows, the same place has 44.4 from the board face to the lid and the housing is reached from the rear with the lid off.
- M2, the same housing from the floor side: it has 9.96. It does not fit: short by 4.04 before any wire bend. What a cure in the printed body would mean: section 11, point 10.
- A contact not longer than 8.4 along the pin whose wire leaves sideways would have the sideways room of the table. No such part is on record.
- A lead on these pins can be neither fitted nor reached once the shield is plugged (top side) or the board is seated (bottom side).
- Tie point beside a housing: none. Nearest: the tie rib of the left wall at Y 673 (26 along and 17 across from CN7-6) and the upper slot pair of the channel wall at Y 679 to 684 (41 from CN10-12).

Result: with the assumed envelope no landing on record fits. Open point 10, with a measuring job on the delivered DFR0131 before the box is printed.

### 5.3 Room round the IFX007T for its power terminals and the ends of C16 and C53 (finding A46-05)

The model has no body for the power terminals. Their type, their place on the board, their screw face and their entry side are in no document at hand (12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 1.8). Stated here: the room round the two assumed envelopes with the retainer on and the lid closed. Board face at h 36.8, Y 601.4 to 670.0, Z -38.0 to 15.4; component envelope Y 607.4 to 661.4, Z -32.0 to 8.0, top at h 51.8. Retainer: plate at h 40.0 to 43.0; window Y 599 to 683, Z -34.13 to 12.13; rails Z -36.13 to -34.13 and 12.13 to 14.13 with stops from Y 611 to 661; cross members Y 589 to 599 and Y 683 to 695.

| Place or direction | Free | Bounded by |
|---|---|---|
| Above the component envelope | 6.20 | roof of the raised cover (h 58.0) |
| Above the board face inside the window of the retainer | 21.20 | roof |
| Above the rails of the retainer | 15.00 | roof |
| Under the rails, Y 611 to 661 | 0.30 | stops of the rails: closed for a wire |
| Under the rails outside the stops and under the cross members | 3.20 | plate of the retainer |
| Board strip between the component envelope and the board edge | right 7.4 wide, left 6.0, lower end 6.0, upper end 8.6 | the rails stand on the right and the left strip, 1.27 inside the board edge |
| From the right board edge outward (h 36.8 to 48.8) | 13.80 | sloping side of the raised cover; cable C19 of the channel at 14.7 |
| From the left board edge outward | 13.20 | sloping side of the raised cover; left wall at 25.5 |
| From the lower board edge downward | 2.4 to the lower cross member, 3.4 to the lower retainer post (Z -15 to -7) | retainer, post |
| From the upper board edge upward | 13.0 to the upper cross member, 13.2 to the sloping side of the raised cover | retainer, lid |
| Between the right board edge and the right terminal row of the DFR0131 | 6.35 wide; 32.1 above the DFR0131 face | lid |
| Above the right terminal row (top at h 32.7) | 16.3 at Y 625 to 640; 12.26 at the least (section 5.1) | sloping side of the raised cover |
| Above the left terminal row | 16.3; in the left wire room 11.3 above the level of the row tops | lid |

- Way of a power core in the model: from the cable channel over the low wall beside the stack (top at h 19) or through the cable passage (Y 622 to 650, above h 9), up past the outer face of the right terminal row (the harness bundles lie 0.94 to 1.65 beside that face), over the row, across the 6.35 between row and board edge, over the right rail (top at h 43.0, 6.2 above the board face) and down through the window to the terminal.
- The cores (12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 1.8): C16 two single wires of 2.5 mm2 with 3.7 outside diameter each (example type), C53 4.6 outside diameter, the motor lead of the actuator, type open. A core of 3.7 passes neither under the plate of the retainer (3.2) nor under a rail (0.3).
- If a terminal has its wire entry towards a rail, the rail stands in front of it between Y 611 and 661 (2.13 beside the component envelope on the left, 4.13 on the right, up to 6.2 above the board face): the core then has to leave towards the lid. To confirm on the delivered unit; a cure is in the retainer only (6 g).
- Ends of C16 and C53 in the model (harness of configuration B1, PRELIMINARY): body 3419 (C16) ends at h 10.6 to 18.0, Y 625.0 to 639.5, Z 27.0 to 41.5, that is 20.79 from the assumed IFX007T board; body 3506 (C53) ends 21.96 from it. Both end at the level of the controller board, where the IFX007T stood in the released model. The cable ends are not led to the IFX007T in the model (cable harness engineer).
- Tie point for the power cores between the channel and the terminals: none. Nearest: the tie block on the channel floor at Y 622 to 626 (h 0 to 5) and the slot pairs of the channel wall at Y 557.5 to 562.5 and Y 679 to 684.
- A stiff core on top of a stack that is held by its pins and a stop of 0.3 loads the stack: the cores need a tie before they reach the board.

Open point 11.

### 5.4 Table of lead lengths: ways and lengths of the leads (findings A46-02 and A46-04)

Rule (ruling of the system architect of 21 Dec 2026; 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 1.6): one lead or one wire per screw terminal and per PTFIX pole; wires with crimped ferrules; no solder and no joint inside a lead. A lead that is too short is made new. The sentence of issue 1 "a short lead gets a wire link" is deleted, and with it the single figure of 19 mm.

What is in the model and what is not. The places of the terminal rows, the blocks, the frame and the tie points are in the model. The place of each pole in a terminal row of the DFR0131, the direction of its wire entry and the place of the six poles on a PTFIX block are not published and not in the model. The table uses these assumed places:
- wire entry of a terminal on the outer face of its row (left row Z -51.25, right row Z 29.25), at mid height of the row envelope (h 28.45);
- a terminal stands beside the pin of the Arduino socket that it serves, at the same Y (socket pins in the model: A0 617.19, A1 614.65, A2 612.11, A3 609.57, A4 607.03, 3V3 632.43, GND of JP2-4 627.36, GND of JP2-5 624.81, D3 612.11, D5 617.19, D6 619.73, D9 628.88, D10 631.42, D11 633.96, GND of JP5-7 641.58); JP1-7 and JP1-8 have no socket pin and are taken at the lower end of the left row (Y 603.4);
- pole entry of a PTFIX block at the centre of its top face (Y 573.0, h 17.7); a pole lies at most 10.8 along and 6.25 across from that point.
Every mm that a terminal pole stands further up its row than assumed adds 1 mm; the rows run from Y 603.4 to Y 666.7. The last column gives the length for a pole at the lower and at the upper end of its row.

Lines of the ways (centre lines): left wire room at Z -54.4, 3.15 beside the left row; channel zone at Z 32.4, 3.15 beside the right row; over the upper rail of the terminal frame at Y 586 and h 22.5 (frame top h 21.0); down into a pole at Y 573; body of a part on a floor bridge at h 6.5 (bridge top h 5.0).
- Way L, left row to a block: out of the terminal into the left wire room, down the wire room past the tie rib at Y 599, to the floor bridge and up again (parts only), over the upper rail of the frame, along the rail to the block, down into the pole.
- Way P, pole to pole: up out of the pole, over the upper rail of the frame to the floor bridge and back, down into the second pole. At lead level: straight over the block tops.
- Way R1, right row to right row: out into the channel zone, along the row, in.
- Way X, right row to left row round the lower end of the boards: out into the channel zone, down to Y 597, across over the upper rail of the frame at h 28.45 (below the lower retainer post, which stands at Y 590 to 598, Z -15 to -7), up the left wire room to the terminal.
- Way R, right row to a block: out into the channel zone, down to Y 597, in over the lower opening of the channel wall (sill at h 13) to the upper rail of the frame, along the rail to the floor bridge at Z 2 and up again, along the rail to the block, down into the pole.

Length: centre line from the wire entry of the terminal to the pole entry, plus 10 for each PTFIX pole (stripping length 8 to 10, PTFIX data sheet p. 3). Not included: the clamping length of a screw terminal of the shield (not published: to confirm on the delivered unit). Values in mm, rounded to 1.

| Lead | From | To | Way | Tie point of the body or the wire | Length along the tie point | Length at lead level (no tie point there today) | Pole at the lower / upper end of its row |
|---|---|---|---|---|---|---|---|
| RT0 | JP1-1 "A0" | BK1 pole 2 | L | floor bridge at Z -52 | 92 | 70 | 78 / 142 |
| RT1 | JP1-2 "A1" | BK1 pole 3 | L | floor bridge at Z -52 | 90 | 67 | 78 / 142 |
| RT2 | JP1-3 "A2" | BK1 pole 4 | L | floor bridge at Z -39 | 96 | 65 | 87 / 150 |
| RT3 | JP1-4 "A3" | BK1 pole 5 | L | floor bridge at Z -39 | 93 | 62 | 87 / 150 |
| W2 | JP1-5 "A4" | GY pole 1 | L | tie rib at Y 599 | 72 | 72 | 68 / 132 |
| W3 | JP1-7 GND | BK1 pole 1 | L | tie rib at Y 599 | 56 | 56 | 56 / 119 |
| W4 | JP1-8 GND | BK2 pole 1 | L | tie rib at Y 599 | 81 | 81 | 81 / 144 |
| W1 | JP2-2 "3V3" | RD pole 1 | L | tie rib at Y 599 | 122 | 122 | 93 / 157 |
| RS4 | GY pole 2 | BK1 pole 6 | P | floor bridge at Z -39 | 104 | 42 | no terminal pole |
| DC1 | GY pole 3 | RD pole 2 | P | floor bridge at Z -26 | 115 | 55 | no terminal pole |
| DC2 | GY pole 4 | BK2 pole 2 | P | floor bridge at Z -26 | 104 | 42 | no terminal pole |
| RP1 | JP4-7 "D6" | JP5-7 GND | R1 | none in reach | 28 | 28 | 6.3 plus the distance of the two poles |
| RP2 | JP4-6 "D5" | JP2-4 GND | X | tie rib at Y 599 | 159 | 159 | changes with both poles |
| RP3 | JP4-4 "D3" | JP2-5 GND | X | tie rib at Y 599 | 152 | 152 | changes with both poles |
| RP4, alternative B | JP5-4 "D11" | BK3 pole 2 | R | floor bridge at Z 2 | 145 | 104 | 114 / 178 |
| RP5, alternative B | JP5-3 "D10" | BK3 pole 3 | R | floor bridge at Z 2 | 142 | 101 | 114 / 178 |
| RP6, alternative B | JP5-2 "D9" | BK3 pole 4 | R | floor bridge at Z 2 | 140 | 99 | 114 / 178 |
| RP4, alternative C | JP5-4 "D11" | BK2 pole 3 | R | floor bridge at Z 2 | 166 | 129 | 136 / 199 |
| RP5, alternative C | JP5-3 "D10" | BK2 pole 4 | R | floor bridge at Z 2 | 164 | 126 | 136 / 199 |
| RP6, alternative C | JP5-2 "D9" | BK2 pole 5 | R | floor bridge at Z 2 | 161 | 124 | 136 / 199 |
| RP4 to RP6 in alternative A, W5, RH1, RH2 | a terminal of JP3 or JP6, or the terminal of a Hall pin | as the wiring table | not measured | - | - | - | the place of these terminals is not known (JP3 and JP6: 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 2; Hall pins not assigned) |

Is the way free in the model (a tube of dia 2.5 along each centre line against every body of the dump):
- Ways L and P: free.
- Every way that starts at the right row (RP1 to RP6): not free. The tube lies in the harness bundle "C24 C40 C45 C46" (body 3445) and, for RP1, also in the bundle "C40 C45 C46" (3483). These bundles lie 0.94 to 1.00 beside the outer face of the right row at h 23.5 to 34. The right row has no wire room of its own: its wires share the cable channel (open point 1). No other body is met.

What the table shows:
1. With the tie points as they are (floor bridges) a part between a terminal and a block needs 90 to 166, a part between two blocks 104 to 115. At lead level the same parts need 62 to 129 and 42 to 55.
2. The lead length of the bought resistors and diodes is not on record (12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 1.6, open point B-11). Whether a part reaches is decided at bench gate 1 against this table. A part that does not reach is replaced by one with longer leads; if none reaches, the case goes to the electrical lead (rule of that section).
3. RP2 and RP3 go round the boards: 152 and 159. RP4 to RP6 to a block: 99 to 166. For the senior electronics engineer: these are lengths of a wire rather than of a component lead.
4. The parts on the right row (every pull-down has a lead there, RP1 both) have no tie point. Their bodies lie in the channel zone beside the right row, among the harness (finding A46-04).

Tie points at lead level and beside the right row need a change of a printed part. Not changed in this issue; size and cost: section 11, point 13. With measured pole places the table is computed again by the section "leads" of a46_room.py (project record) (it writes a46_leads.json).

### 5.5 PTFIX blocks in the pocket and under the frame (finding A46-06)

Measured in the model: the five blocks stand on the floor inside the rim of the pocket (rim 6 high) with 0.25 at each end of the row (0.5 for the row; the blocks are drawn side by side without a gap, 5 x 12.5 = 62.5 in 63.0) and 0.20 on each long side (21.6 in 22.0). The terminal frame lies 0.30 above the block tops and covers their rim by 1.25 at the ends and 1.3 at the sides; its window is 60 x 19 (Y 563.5 to 582.5, Z -53 to 7).
Is this the intended clearance: yes. It is the allowance drawn by the author for a printed pocket round a purchased part. The printing guide has no clearance rule for such a pocket. Its rule for inside sizes stands on the page "Holes and tolerances": printed holes come out about 0.1 to 0.2 under size, X-Y hole compensation 0.1 mm, and the first print of each part is checked before the series. The general tolerance of the drawing (ISO 2768-c: +/- 0.8 on 63, +/- 0.5 on 22) is wider than the play, so the pocket is a fit without limits of its own: the first body is checked with five delivered blocks (section 11, point 8).
How the blocks are held: by form only. Floor below, rim on four sides, frame above. They are not clamped: a block can move 0.5 along the row (the five share it), 0.4 across and 0.3 towards the lid. The allowance of 1 mm between two blocks in 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 6 is a planning value of that file, not a maker value (its note of 21 Dec 2026); the pocket has no room for it.
The solid leads of the parts join these blocks to the fixed terminals of the shield and would carry a movement of a block. The blocks are not held against that movement: open point 12, no change now.

### 5.6 Cables against the assumed envelopes in the staged dumps

In the staged dumps A1 (index 2026-12-20 23:06:25) and B1 (23:13:11) no cable and no harness bundle has a common volume with the assumed DFR0131 board, its terminal rows, the IFX007T envelopes, the blocks, the frame or the retainer. The end segment of cable C24, which cut the assumed right terminal row in the dumps of 20 Dec before the staging (section 9.4), is no longer a body at the box. Smallest distances to the right terminal row in B1: bundle "C24 C40 C45 C46" 0.94, bundles "C40 C45 C46" and "C45 C46" 1.00, 1.00 and 1.65, bundle "C07 C09 C31 C32 C53" 2.08, cable C19 3.37.

## 6. Printing (input for the printing guide)

Material PETG, black matt, RAL 9005, all four parts: the colour of the lift boxes of package rev 4.5 (print index). Bed 256 x 256, longest part dimension 175.

| Part | Orientation | Support | Walls, infill | Size on the bed |
|---|---|---|---|---|
| MEC-024-B body rev T | back wall (X -60 face) on the bed, walls and posts upright, as the previous revision | none planned: the print index of 30 December 2026 15:41 lists no place that needs support. No bridge in the channel wall (rev Q: two of 28); tie passages 4 to 6 wide; the rounded beads overhang 0.5. Bed contact 203 cm2 by the print index | 5 perimeters, 35 percent (as rev Q, heavy list of print24.py (project record)) | 120 x 175, 50 high |
| MEC-024-B lid rev N | inner face on the bed, raised cover upwards | needed under the roof of the raised cover only (62 x 77 at 14 above the bed, 43.0 cm2 by the print chain); the 45 degree sides print free. Remove it from the inside | 4 perimeters, 20 percent | 114 x 175, 17 high |
| MEC-024-C retainer rev B | flat, stops upwards | none | 6 walls, 100 percent: printed solid | 64 x 106, 18.5 high |
| MEC-024-D terminal frame rev A | flat, countersinks upwards | none | 6 walls, 100 percent: printed solid | 34 x 80, 3 high |

Orientation words of the print data (print24.py (project record); "front" is the face with the largest X): body front face down; lid front face down, typed; retainer rear face down; terminal frame front face down. These are the orientations of the table.

Rules kept: wall 3 minimum on the enclosure; R2 on the three long outside edges of the body, on the long left edge of the lid and on the eight outside edges of the raised cover; beads R2 on every edge of the channel wall opening; heat-set inserts M3 x 5.7 with bores dia 4.0 x 6.7 (insert length + 1) and 1.6 or more of wall; whole millimetres for our own dimensions, with the exceptions of (g).
Stated exceptions:
(a) the lid needs support under the roof of its raised cover;
(b) withdrawn: the four roof edges and the four corner edges of the raised cover carry R2.0 (correction C1). The four lines where its 45 degree sides meet the lid face are inside corners and carry no radius;
(c) the end faces at Y 524 and Y 699 butt against box A and MEC-013 and are not rounded, as before;
(d) the 45 degree lip of the right wall over the lid edge ends in a feather edge 0.67 to 0.71 thick. It is the geometry of the released box (body rev Q, lid rev M), carried over. Accepted for the prototype set as carried geometry by the ruling of the system architect of 21 Dec 2026 (K46-29, point 7), with a check at the first print: the edge is whole and not sharp to the touch (section 11, point 8). It is on the list for the next change of body and lid, together with lift box A (section 11, point 15);
(e) the pocket rim, the tie ribs and the retainer rails are 2 thick: they are not walls of the enclosure;
(f) the bead at the upper end of the channel wall opening (Y 675) is set 0.45 towards the stack so that it stands only 0.05 proud of the channel face (cable C19 lies 0.26 from that face);
(g) dimensions that are not whole, each with its reason: the rails of the retainer at Z -35.13 and 13.13 (the two header rows of the purchased board, 48.26 apart about the board centre Z -11.0); the retainer outline 53.6 wide (from the outer edge of the left rail, Z -36.13, to the edge of the lug of the upper post, Z 17.5); the stop length 2.9 and the retainer height 5.9 (plate 3.0 and stops 2.9: the stops end 0.3 above the assumed board face, which lies 3.2 under the plate); the overlap of the frame on the block tops, 1.25 and 1.3 (block 12.5 x 21.6 in a window of 60 x 19);
(h) edges of the retainer and of the terminal frame: the four outline corners of each part carry R2.0; every other edge is square in the model and is broken by hand after printing (drawing note "As printed. Supports off, all edges broken"). Break with care the lower edges of the retainer stops (they end 0.3 above a board) and the window edges of the frame (the leads pass there).
Posts of the retainer are dia 8 and 40 high with an insert at the top: check their stiffness on the first print.

## 7. Assembly order and service

This section is the source for the mechanical order of lift box B (ruling K46-25). The electrical sequence inside the wiring steps is in 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 4; the assembly guide follows both.

### 7.1 Tools and tightening

| Screw | Where | Count | Key | Tightening |
|---|---|---|---|---|
| ISO 4762 M3 x 6 | controller board to the insert of the boss | 1 | hex key 2.5 | run down to the seat on the board; not over 0.7 Nm (value of the assembly guide for M3 into a heat-set insert with the head on metal, proposed there until the joint tests; here the head sits on the circuit board) |
| ISO 10642 M3 x 8 | terminal frame to its two posts | 2 | hex key 2 | run down to the seat. The head sits on printed PETG and no torque value is decided for this joint (open point 16). For comparison: the assembly guide uses 0.2 Nm for M3 with the head on printed PETG in the lift-top set, assumed, to confirm on the first build |
| ISO 10642 M3 x 8 | retainer rev B to its three posts (dia 8, 40 high) | 3 (rev A up to issue 7: 2) | hex key 2 | as the frame; then 0.3 at the stops with a feeler gauge; the retainer must not bend |
| ISO 10642 M3 x 8 | lid | 4 | hex key 2 | value of the assembly guide for the lids of the lift boxes (carried over from rev 4.3 and under review there: its table X, open points register OP-79). This paper sets no value |
| ISO 4762 M6 x 12 | box to the rear slot of the lift column (T-slot nuts) | 2 | hex key 5 | 1.0 Nm, proposed by the structural engineer (i8_small_joints.md (project record), ruling S86 of the system architect of 30 Dec 2026). No washer, no thread locker, no oil or grease; a paint mark shows the tightened screw. Length check first: put the screw without its nut through the hole of the box; its end must stand out behind the box by at least 3.5 mm more than the thickness of the slot lip, measured on the delivered lift profile (drawn: 7.0 mm, lip 3.0 mm); less: stop and report. Tighten once more to 1.0 Nm after the first warm run. The 6.0 Nm of the earlier issues is not allowed here |

Key sizes: fastinfo.py (project record). Other tools: the tool for setting the heat-set inserts (as the printing guide: inserts are set after printing and before any assembly); feeler gauge 0.3; cable ties 2.5 wide for the seven tie points and a side cutter; the screwdriver for the terminals of the DFR0131 (size to confirm on the delivered unit); the tool for opening a pole of a PTFIX block (push-in points, data sheet p. 1; tool to confirm on the delivered unit); ferrules and crimp tool as the electronics paper sets them.
The key hole dia 6 of the retainer over the upper screw M6 takes the hex key 5, which measures 5.77 over its corners: 0.11 per side by the drawn size, and printed holes come out 0.1 to 0.2 under size (printing guide). The first retainer is checked with the key (open point 8).

### 7.2 Order of assembly

Confirmed by the ruling of 21 Dec 2026 (K46-29, point 5): these 14 steps are the one order of assembly; the retainer goes on before the field cables (steps 11 and 12). No step is changed in issue 3.

On the bench, body off the lift:

1. Set the 9 heat-set inserts M3 x 5.7 in the body, flush.
2. Thread a cable tie through the passage of each of the five floor bridges (four at Y 594, one at Y 581, Z 21.5) and leave it open. After steps 3 to 5 the four bridges at Y 594 lie at the bottom of a slot 11.45 wide and about 21 deep and cannot be threaded.
3. Seat the controller board NUCLEO-G491RE: boss, two pegs, two hooks. Then set its screw ISO 4762 M3 x 6. This comes before step 5: the assumed DFR0131 covers 3.3 of the 5.5 of the screw head, and a straight key does not reach the screw once the shield is plugged. The USB connector is free at this point (firmware load of the assembly guide on the bench).
4. Put the five PTFIX blocks into the pocket in the order of section 5 and the terminal frame MEC-024-D over them: 2 screws. Check the labels against the block colours (GY is "A4").
5. Plug the DFR0131 onto the controller board, all pins fully in. Look from the side: no contact of the solder tails of its terminals with the tips of the morpho pins (2.62 in the model before any tail) and none with the USB connector. Hold point: if the board covers the morpho pins CN7-6, CN7-8, CN10-12 and CN10-14, the leads of step 12 have no landing on them (section 5.2, open point 10): stop and report before the box is wired.
6. Wire the box: every screw terminal of the DFR0131 and every PTFIX pole of the inner wiring, in the electrical sequence of 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 4, with the ways and lengths of section 5.4. Leads of resistors and diodes in insulating sleeve. Close the ties of step 2 round the bodies; tie the wires to the ribs of the left wall. One lead or one wire per terminal and per pole. Nothing is soldered. A lead that is too short is made new.
7. Checks before the IFX007T is stacked, as 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 4 and bench gates 1 and 2 set them (pull test, continuity, every body tied).
8. Plug the IFX007T onto the DFR0131. It seats fully and nothing under it is squeezed.

On the lift:

9. Fix the box to the rear slot of the lift column: 2 screws ISO 4762 M6 x 12 at Y 544 and Y 689, 1.0 Nm, no washer, length check first (table of the fasteners above). Both heads are free with the wired stack in the box and the retainer off (the terminal frame starts at Y 554, the controller board ends at Y 682).
10. Lay the harness in the channel and tie it (tie blocks, slot pairs). Beside the stack tie it to the outer wall of the channel: the right terminal row and its leads share the channel zone.
11. Fit the retainer MEC-024-C rev B: 3 screws (rev A up to issue 7: 2). Check 0.3 at the stops with the feeler gauge; the retainer must not bend. It goes on before the power cores: a core laid first can come to lie under a rail, and the retainer holds the stack while the stiff cores are handled.
12. Field cables last, in the electrical sequence of 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 4 (lead LB-12, motor lead, logic supply of C24, C16 last with -Q20 open). The power cores go over a rail of the retainer and down through its window (section 5.3, open point 11). Housings on the morpho pins: only when the landing is confirmed (open point 10).
13. Checks before power: 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 4.
14. Close the lid rev N: 4 screws.

### 7.3 Views for the assembly engineer

Figure numbers of 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md: B-1 view from the rear on the DFR0131 without the IFX007T, lid off; B-2 the block row with the terminal frame and its labels; B-3 side view of the stack with the lid in section (levels 22.6, 24.2, 35.2, 36.8, 51.8 above the floor, roof at 58.0); B-4 detail of a resistor between a terminal and a block with the tie bridge; B-5 closed box from the rear with the raised cover. A check picture of the author (rear view with the lid off, view from the rear left, side view with a slice of body and lid, closed box) is lb_box_b.png (project record). It is not a package figure.

### 7.4 Service with the box on the robot

Always first: supply off, -Q20 open and the logic supply of C24 off (rule of 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 4).

Pointer: how breaker -Q20 on the bracket XB-01 is switched with the cables in place, and in which switched-off state of the robot, is an open question to the electrical lead (open points register, OP-527). This line changes no step.

- Lid off: 4 screws, pull the lid 8 mm to the rear (the stack stands 7.8 inside the raised cover), then take it out. No rigid part stands behind the lid within 136 mm (index check); cables of the chain entry pass there from X -135 (box values).
- Lifting the IFX007T: unplug its power cores first, then the 3 retainer screws (rev A up to issue 7: 2), retainer off to the rear, pull the shield off its headers. With the retainer off no printed part holds the DFR0131 on the controller board: hold it down by hand on its two terminal rows, which stand outside the outline of the IFX007T by 5.75 and 6.35 in the model, and pull the IFX007T straight to the rear. If the DFR0131 has come up, press it fully home and repeat the checks of step 7. A printed hold for the DFR0131: open point 14.
- A screw terminal of the DFR0131 or a PTFIX pole (a loose lead): with the IFX007T lifted off as above, by the rule of the electronics paper. In the model both rows are free of the IFX007T board and of the retainer; whether work on a row is allowed with the IFX007T in place is to confirm by the electrical lead. The sentence of issue 1 that allowed it for the left row is withdrawn.
- A PTFIX block: leads out of its poles, 2 frame screws, frame off, block out of the pocket.
- Exchange of the DFR0131: IFX007T off as above; every lead out of the screw terminals of the shield (the leads stay in their poles and ties); pull the DFR0131 off; fit the new one and go on as steps 5 to 8.
- Exchange of the controller board: DFR0131 off as above (the board screw lies under the edge of the shield); leads off the morpho pins; screw ISO 4762 M3 x 6 out; board out of the hooks and off the pegs. New board in as steps 3 to 8; firmware and jumpers as the firmware and electronics papers set them.
- USB connector CN1 (Y 677.3 to 683.1, Z -15.1 to -6.9, h 10.9 to 14.5): 12.90 to the wall of the recess in the direction of the plug, as in the released box. The upper cross member of the retainer lies 25.5 above the connector, the lid 29.5. The model has no plug: whether a Micro-B plug with its cable goes in is to confirm on the delivered unit. Until then the firmware is loaded on the bench (step 3) or with the box off the lift. Open point 14.
- Box off the column: field cables off, retainer off (it covers the upper screw M6; the key hole dia 6 is for checking that screw only), then the 2 screws M6.

## 8. Assumed values, and which dimension hangs on which

| Dimension of the design | Value | Hangs on (assumed) | Measure on the delivered unit | If different |
|---|---|---|---|---|
| Left wall position, compartment width 90.0 | Z -63.5 | DFR0131 width 80.5, centred on the controller board (Z -11.0); side wire entry | board width, position of the outline against the header rows, direction of wire entry | narrower board: more room, nothing to change. Wider board: the wire room on the left shrinks by half of the excess |
| Opening of the channel wall beside the stack | Y 599 to 673 above X -82 | same; length of the terminal rows 63.3; level of the DFR0131 11.0 above the controller board face | length and height of the terminal rows | board 53.4 wide (the other reseller value): opening not needed, does no harm |
| Terminal row envelope of the DFR0131, length 63.3 | Y 603.4 to 666.7 | assumption of this paper: each row ends 2.0 before both ends of the assumed board length 67.3 | length and place of each row; place of each pole, pitch | the opening of the channel wall and the tie ribs (Y 599, Y 673) follow the row ends: body |
| Terminal row envelope, width 7.5 | Z -51.25 to -43.75 and Z 21.75 to 29.25 | assumption of this paper, no maker value. It carries: 5.75 and 6.35 outside the IFX007T board (screwdriver), 12.25 of left wire room, 5.20 to the bead of the low channel wall, 0.94 to the nearest harness bundle | width of the rows and their place on the board | wider rows: less of the row outside the IFX007T board and less than 8.80 to the retainer; body only if the board itself is wider |
| Terminal row envelope, height 8.5 | row tops at h 32.7 | assumption of this paper, no maker value. It carries: 12.26 to the lid, 8.80 to the retainer, 2.5 under the level of the IFX007T underside (h 35.2) | height of the terminals above the face of the DFR0131 | above 11.0 the rows reach the level of the IFX007T board, which they clear sideways by 5.75 and 6.35; lid: 12.26 left |
| Depth under the raised cover 58.0 | roof X -121 | stack top 51.8 above the floor, tolerance +3 / -2 (dims record section 5): socket heights, PCB thickness, IFX007T part height 15.0 | height of the complete stack above the controller board face | up to +3: 3.2 left. More: lid only (higher cover; space between the chains is free by index) |
| Raised cover footprint | 77 x 62 inside | IFX007T board 68.6 x 53.4, parts 54 x 40 | board outline and tallest part position | lid only |
| Retainer post height | X -103 (40 above the floor) | level of the IFX007T board face 36.8 above the floor | same stack measurement | posts are part of the body: a retainer with longer or shorter stops takes up to about 3 either way; more needs a new body |
| Retainer stop length and place | 2.9, on the header rows | board face level; height of solder joints or socket bodies on the top face of the IFX007T along the header rows (not known); place of the power terminals (not known, section 5.3) | top face of the IFX007T along both header rows; power terminals | retainer only (6 g) |
| Rail to component distance 2.13 / 4.13 | rails at Z -35.13 and 13.13 | component envelope 40 wide placed at Z -32 to 8 | outline of the power parts and heat sink against the header rows | retainer only |
| PTFIX pocket 63.0 x 22.0, rim 6 high | 5 x 12.5 x 21.6 x 17.7 | maker data sheet for BK 3002781 and RD 3002765; GY 3002757 assumed equal | GY block; real width of five blocks side by side | body (pocket); the frame alone if only the top differs |
| Frame overlap 1.25 to 1.3 on the block tops | window 60 x 19 | rim of the block top that is free of wire entries and release buttons (not in the documents at hand) | block top | frame only (6 g) |
| Lead ways and lengths | table of section 5.4 | assumed places: terminal poles of the DFR0131 beside their socket pins with side entry outward; PTFIX poles at the centre of the block top | place, entry direction and clamping length of every terminal pole; pole places of the blocks; lead length of the bought parts | the table is computed again with the measured places (a46_room.py (project record)); the tie points are in the body and the frame (open point 13) |
| Room round the morpho pins | table of section 5.2 | DFR0131 80.5 wide over both morpho rows, underside 11.0 above the controller board face | open point 10, items (a) to (e) | body and lid if a landing from the floor side is chosen; nothing if the shield leaves the pins free |
| Controller board outline and seat | as released | board model of the released assembly (it carries the name of an earlier board there; the delivered board is NUCLEO-G491RE) | hole pattern of the delivered NUCLEO-G491RE | body |

Sources of every purchased part size: 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md (maker documents with their URL, or the words "to confirm on the delivered unit"). One size is an assumption of this paper and not a maker value: the envelope of the terminal rows of the DFR0131, 63.3 x 7.5 x 8.5. It stands in section 2 of that file as an assumed line since its correction of 21 Dec 2026. No size was taken from memory. No web request was made in this work.
Each envelope with an assumed size carries the word "assumed" in its body name or its record note.

## 9. Tests (author's own, outputs in print (project record)/)

9.1 Build. `python p45_print_a.py (project record) bodyb lids`: exit 0. Body rev R: 1 solid, valid, 156948.36 mm3, box X -110 to -60, Y 524 to 699, Z -66.5 to 50.5; 9 insert bores dia 4.0 x 6.7 full round and blind: PASS; two fixing holes dia 6.6 at Y 544 and Y 689, Z 0, X -65 to -60 as rev Q: PASS. Lid rev N: 1 solid, valid, 66733.16 mm3; 4 holes dia 3.4 with countersink dia 6.6 x 90 degrees: PASS. Lid A rev L: unchanged, PASS. `python p46_liftbox.py (project record): exit 0; clashes between the new bodies and the box and among the new bodies: 0, PASS. (run_p45_print_a_bodyb_lids.txt, build_bodyb.txt, build_lids.txt, run_p46_liftbox.txt)

9.2 Printing (lb_check_print_wall.out.txt). All four parts: longest dimension 230 or less, fit the bed, closed mesh, 0 bad edges. Enclosure walls 3.0; the thinner places are listed in section 6 (d) and (e). Insert rules on all 9 bores (depth 6.70, ring of 1.6 filled, 1.6 behind the floor filled): PASS.

9.3 Stack fit with the lid closed (lb_stack.out.txt): table in section 5.1. No common volume anywhere.

9.4 Neighbours in A1 and in B1 (lb_check_near.out.txt, lb_near2.out.txt). Boxes first: 50 bodies within 8 mm of the box with lid and contents (the 585 bodies of the controller board assembly counted separately); exact measurement of the 34 nearest and of the board; the other 16 have box gaps of 2.0 to 8.0 (chain links, T-slot nuts, inserts and one screw of box A). Results are the same in A1 and B1.
- Contact by design, unchanged against rev Q: column profile EZ00647, box A body and lid, bracket MEC-013, the two M6 screws, lid inserts, the controller board on its seat (0.33 mm3, the same value with the rev Q body).
- One clash: cable C24, end segment (v24A1 body 3403, v24B1 body 3413), 214.38 mm3 common with the assumed right terminal row of the DFR0131. The cable end has to be routed to its new terminals by the cable harness engineer; the box does not touch it (5.25 to the body). (Sentence added in issue 2: this is the state of the dumps of 20 Dec 19:24. In the staged dumps the clash is gone: section 5.6.)
- Smallest five gaps of the new box to its neighbours: harness bundles in the channel 0.13 (two segments, 0.13 with rev Q as well); harness bundles and cable C19 segments 0.25 (0.25 with rev Q); cable C19 segment 77 to the bead of the opening 0.26 (0.22 with rev Q); screw M3 x 6 of the board 0.50 (unchanged); harness bundles 0.75 (unchanged). Then: lid screws of box A to the lid 0.80, cable C16 1.55, cable C40 to the lid 2.00, cable C53 2.95, energy chain links to the lid 16.42.
- New material of rev R against the controller board assembly: 7 bodies within 1.5 mm by box, smallest exact distance 1.45 (board edge to the lower retainer post), the others 6.15 and more.
- Found and corrected during the tests, each followed by a new build and a full repeat of 9.1 to 9.6: (1) the first build touched cable C19 segment 77 with the bead at Y 675 (0.03 mm3): bead set back (section 6, exception f), now 0.26 free; (2) the upper bar of the lower window hung free at one end beside the new opening: left out (section 4, reason 3); (3) the retainer covered the upper M6 screw of the box: key hole dia 6 added and the upper cross member made 12 wide.

9.5 Lift column position BP050 (lb_check_bp050.out.txt). The box sits on the fixed profile of the column and does not travel with the stroke. With the column 50 mm further forward the box, box A, MEC-013, the energy chains and the upper body module move together. Bodies that stay in place with a box within 30 mm of the moved box: 0 in A1, 0 in B1. BP050 changes nothing for the box; cable lengths below the box belong to the cable harness engineer.
What rides on the column with the box, new against the released model: DFR0131, five PTFIX blocks, retainer, terminal frame, 4 inserts, 4 screws, and 53 g more printed PETG counted as solid volume (body +18, lid +23, retainer 6, frame 6). Masses of the purchased parts (sentence changed in issue 2): on record only for the PTFIX block, 5.52 g each (data sheet p. 1, 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 4); the others are to weigh (section 11, point 6).

9.6 Dry run of the integrator script: `python p45_new.py (project record): RESULT OK, 0 errors, 1 warning (a record of another author, not of this work). It lists liftbox: add 18, move 2, and the changed records of print_a. (p45_new_dryrun.out.txt; the tool writes its own log to p45_new_dryrun.txt (project record))

9.7 Measurements of issue 2 on the staged dumps (a46_room.py, a46_room.out.txt, a46_leads.json; 2026-12-21, reading only, nothing built): sections 5.2 to 5.6.

Not tested: the alternative SEAT_DZ = -13; a print; anything on real boards.

## 10. Integration: what the system architect runs

Every command in PowerShell, one job at a time, after `. env45.ps1 (project record); . ramgate.ps1 (project record);`

1. `python p45_print_a.py (project record) bodyb lids` (already run; run again only if the script changes). Writes the records body_b, lid_b, lid_a, lidscr_1 to 8, lidins_b1, lidins_b2, bodyb_ins, bodyb_scr and the four remove records into print_a (project record)/ (the author folder of rev 4.5: one record per source body, so the folder cannot change). The manifest has 45 records (43 before; new: lidins_b1, lidins_b2). Compared field by field with the backup: body_b, lid_b, lidscr_5, lidscr_7 changed in geometry; bodyb_ins and bodyb_scr in name or note only; every other record that the two parts save again (lid_a, lidscr_1 to 4, 6, 8, the four remove records) differs in its time stamp only. Logs: build_bodyb.txt (project record), build_lids.txt.
2. `python p46_liftbox.py (project record) (after step 1: it reads the parameter block B46 of the first script and tests against the saved box). Writes manifest.json (project record) (20 records: add 18, move 2) and 20 BREP files.
3. `python p45_new.py (project record) (dry run): expected RESULT OK, 0 errors. Then the integration and staging steps of the architect.
4. Do not run `python p45_print_a.py (project record) without arguments unless all parts of author A are wanted: its logs now go to print (project record)/.

Backups of everything that existed before: printing (project record)/ (p45_print_a.py.before_rev46, print_a_manifest.json.before_rev46 and the seven BREP files of print_a that were rewritten).

For other roles:
- Model engineer: (a) the controller board is the board model of the released assembly: the assembly node of the Nucleo-64 board MB1367 under "MMP.20 Upper body module" of the source model (585 bodies, v24A1 bodies 1238 to 1831), which carries the name of an earlier board there. It belongs to no author script; its name NUCLEO-G491RE is a names table entry, and the delivered board is NUCLEO-G491RE. The author records of this work already say NUCLEO-G491RE. (b) The two IFX007T envelope bodies (rev 4.4 bodies 1812 and 1813) are moved by X -12.6 and renamed by p46_liftbox.py (project record). (c) New name families MEC-024-C and MEC-024-D: rows in the names table and in any list of own parts of the STEP checks.
- Cable harness engineer: C24 end (clash above; gone in the staged dumps, section 5.6; sentence part added in issue 2); ends of C16 and C53 at the IFX007T, which stands 12.6 further to the rear (in the staged model they end 20.8 and 22.0 short of it, section 5.3); upper tie slot pair now at Y 679 to 684; upper bundles tied to the outer channel wall beside the stack.
- Technical writer: BOM (4 inserts, 4 screws, DFR0131, 5 PTFIX, 2 new printed parts); printing guide texts.

Printing checks of the release chain that this change touches, with the expected result:
- print24.py (project record): picks up MEC-024-C and MEC-024-D through the name prefix "MEC-024-" (list PRE). Expected: two new index entries; body rev R with 9 inserts; lid rev N with no insert; orientation of the body "front face down" as before. To check by eye: the orientation chosen for the lid (expected inner face on the bed with support under the raised cover) and the reason text of key 'MEC-024-B' (line 429), which still fits.
- printcheck24.py (project record): the expected set of new and changed parts comes from the author manifests. It must read manifest.json (project record) as well as print_ (project record)*; if it reads only the rev 4.5 folders, MEC-024-C and MEC-024-D will be reported as unexpected. The check "lift box lids list no insert" (line 206) matches the name of lid rev N: expected PASS.
- printdwg24.py (project record) and print_dwg_check.py (project record): new drawings for body rev R, lid rev N, MEC-024-C, MEC-024-D; hole table of the body with 9 insert holes and 2 holes dia 6.6.
- ppguide24.py (project record): no revision text exists for ('MEC-024-B','R'), ('MEC-024-B','N'), ('MEC-024-C','A'), ('MEC-024-D','A') (list near line 206): to add by its owner; the support statement for the lid has to be in the guide.
- wall_table.py (project record) and guide_wall_figures.py: thinnest wall of the body 0.67 (lip, as rev Q), lid 0.71 (edge under the lip), retainer 2.0, frame 2.54 at the rounded ends.
- same_bodies.py (project record): the four parts are new or changed; all other printed parts must stay identical.

## 11. Open points

One list. Points 1 to 9 keep their numbers of issue 1 and correction C7; points 10 to 16 are new in issue 2.

1. Right terminal row in the channel zone, or the alternative SEAT_DZ = -13: decision of the system architect with the electrical lead after the DFR0131 is measured (first measurement of bench gate 1: its width). The same measurement decides point 10.
2. Cable C24 end segment against the assumed terminal row: closed as a clash. The staged dumps hold no common volume (section 5.6). Where the cores of C24 land is point 10.
3. Top face of the IFX007T along its header rows is not known: the retainer stops may have to move or change length (retainer only). The place of its power terminals: point 11.
4. The lid needs support under its raised cover. A print fact, stated in the printing guide; no job for the electrical lead.
5. Lead reach: the single figure of issue 1 is withdrawn; the table of section 5.4 takes its place. Open as a measurement at bench gate 1: lead length of the bought resistors and diodes and the place of every pole, against that table (the test and validation engineer takes the criterion from it). Ruled on 21 Dec 2026 (K46-29, point 6): the lengths of section 5.4 are planning values until the pole places are measured. From the same point: the cores of C24 (0.5 mm2) are too thick for the crimp contact named for the morpho landing; open with the landing (point 10), cable harness engineer.
6. Masses of the purchased parts in the box: weighing job for the electrical lead at bench gate 1. On record: PTFIX block 5.52 g each (data sheet p. 1), 27.6 g for five; printed parts as solid volume at 1.27 g/cm3: body 199.3 g, lid 84.7 g, retainer 6.1 g, frame 5.9 g. To weigh: DFR0131, IFX007T shield, NUCLEO-G491RE, the 13 components in their sleeves, the wires, 4 inserts and 4 screws.
7. Printing guide and print chain texts for the new revisions and the two new parts: closed. The print phase of the system architect ran on the staged dumps (run r46pr, 2026-12-20: print chain exit 0, phase ended 23:37:39 with failures 0; printcheck24: ALL CHECKS PASSED).
8. First print: stiffness of the two retainer posts; the hex key 5 passes the key hole dia 6 of the retainer (section 7.1); five delivered blocks go into the pocket and under the frame (section 5.5); the feather edge where the lid meets the right wall (section 6, exception d): the edge is whole and not sharp to the touch (check set by the ruling K46-29, point 7; body and lid). No first print before the state PRELIMINARY of the four parts has ended (head of this paper).
9. The word "lip" in the record notes of body rev R and lid rev N (correction C7): record job of this team for the next model round. No job for the electrical lead.
10. Landing of the four leads on the morpho pins (finding A46-03). With the assumed DFR0131 no landing on record fits (section 5.2). Measuring job on the delivered DFR0131 and NUCLEO-G491RE before the box is printed; it needs the boards only, no printed part:
   (a) width and length of the DFR0131 and the place of its outline against the two rows of Arduino sockets: does it cover the pins CN7-6, CN7-8, CN10-12, CN10-14;
   (b) with the DFR0131 fully plugged: height of its underside above the top face of the controller board (model 11.00) and above the tips of the morpho pins (model 2.62), and what stands on its underside over the morpho rows (solder tails of the terminals);
   (c) height of the plastic body of the morpho header (model 2.54), length of the pins above it (5.84) and below the board (8.52);
   (d) place of every terminal pole along its row, pitch, entry direction, screw face, clamping length;
   (e) length along the pin of the housing that the senior electronics engineer chooses, and the bend of its wires.
   What a cure in the printed parts would mean (not changed; for the ruling of the system architect): a landing from the floor side needs 14.0 plus the wire bend under the board in place of 9.96. The seat of the controller board (boss, two pegs, two hooks) goes up by at least 4.1 plus the bend, and with it every level of the stack, the two retainer posts and the raised cover of the lid: body and lid new, retainer and frame unchanged. In the model the controller board assembly (585 bodies, model engineer), the DFR0131 and IFX007T envelopes, the retainer with its screws and inserts and the cable ends move by the same amount; model phase, final phase and print chain again. If the delivered shield leaves the four pins free, no part changes.
   Recommendation of the author to the system architect: state PRELIMINARY for the four parts of the box until (a) to (c) are on record, and no print of body and lid before. Reasons: under the assumed envelope the room along the pin is 8.46 above and 9.96 below and no landing on record fits; the same unmeasured board decides point 1, the pole places of section 5.4 and the tie points of point 13, each of which can change the body; the measurement needs no printed part, so nothing waits for the box; a body and a lid printed before it are 284 g that may be printed twice. The state is ruled by the system architect.
   Ruled on 21 Dec 2026 (K46-29, points 2 and 3): the four parts are PRELIMINARY and are not printed before the delivered DFR0131 is measured at bench gate 1. The measurement needs the boards only and must give: width and outline of the DFR0131 against the two socket rows; whether it covers the four morpho pins; the height of its underside over the pin tips; the place of every terminal pole, the pitch, the entry side and the clamping length (tasks a, b and d above). After it the team decides the landing and, if needed, a change of the body; then the parts are released for the prototype set. Moving FDCAN1 to other pins is not an option.
11. Power terminals of the IFX007T; ends of C16, C53 and the motor lead (finding A46-05). No body and no place in the model, type not known (12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 1.8, open point B-18 there). Room: section 5.3. To record at bench gate 1 when the IFX007T is measured: board edge and place of each terminal, entry direction, screw face, clamping length. After that: an assumed body for the terminals in the model (this author); the ends and the tie of C16 and C53 (cable harness engineer; in the model they end 20.8 and 22.0 short of the board); a check of the retainer rails against the entries (retainer only).
12. PTFIX blocks held by form, not clamped (finding A46-06): play 0.5 along the row, 0.4 across, 0.3 towards the lid (section 5.5). To check with the delivered blocks at bench gate 1 and at X12: real size of five blocks side by side, and whether a block moves under the frame. A cure after that measurement, not made now: terminal frame rev B with its underside lower by the measured gap, so that it presses the blocks on the floor (frame only, 5.9 g; it can be the same revision as point 13 a). The pocket itself is part of the body.
13. Tie points (findings A46-02 and A46-04). Missing: a tie point at the level of the leads above the block row; a tie point beside the right terminal row; a tie point beside each housing on the morpho pins and one for the power cores (points 10 and 11). Not changed. Two changes would cure the first two (for the ruling of the system architect):
   (a) Terminal frame MEC-024-D rev B: tie slots 3.0 x 1.6 in its upper rail (Y 582.5 to 588), clear of the block tops. The bodies of RT0 to RT3, RS4, DC1, DC2 and RP4 to RP6 are then tied on the frame at lead level: the lengths of the column "at lead level" of section 5.4, 22 to 62 shorter, and the ties are reached from the rear at any time. One printed part of 5.9 g; no other body moves; outline, posts and screws unchanged. In the model: one record of liftbox (project record) (p46_liftbox.py (project record)), model phase and final phase, print chain for one part (index entry, drawing, guide line).
   (b) Body rev S: two tie ribs like those of the left wall on the channel face of the low channel wall beside the right terminal row (4 long, slot 3.0 x 1.6 at h 23 to 26); or the alternative of point 1 (a full channel wall, on which ribs like those of the left wall can stand). On the low wall the ribs stand in the cable channel, where the harness bundles lie 0.94 from the row in the model: the cable harness engineer moves the bundles to the outer wall first. The body of 199 g is new; lid, retainer and frame stay for the ribs. In the model: record body_b (p45_print_a.py (project record)), the harness segments beside the stack, model phase, final phase, harness phase, print chain for the body.
   Both can wait for the measurement of point 10, which may change the body in any case.
   Ruled on 21 Dec 2026 (K46-29, point 4): no geometry is changed in this run. (a) tie slots in the frame, (b) two tie ribs in the body and (c) the higher seat of the controller board (point 10, "What a cure in the printed parts would mean") stay options for after the measurement. The finding A46-04 stays open and is stated as open.
14. Service (finding A46-07): (a) no printed part holds the DFR0131 when the IFX007T is pulled off; (b) 12.90 of room for a USB plug whose size is not on record: can the firmware be loaded with the box on the robot. Both to confirm on the delivered unit (service engineer, 10_Service/Service_notes_rev4.6.md).
15. Feather edge 0.67 to 0.71 where the lid meets the right wall (section 6, exception d): geometry of the released box, carried into body rev R and lid rev N. Closed by the ruling of 21 Dec 2026 (K46-29, point 7): accepted for the prototype set as carried geometry (body rev Q, lid rev M). Check at the first print: the edge is whole and not sharp to the touch (point 8). The edge is on the list for the next change of body and lid, together with lift box A, which is built the same way; nothing is changed in this run.
16. Tightening (finding A46-08): no torque value is decided for the screws ISO 10642 M3 x 8 of the terminal frame and of the retainer (head on printed PETG, insert in a post). The value of the lid screws is that of the assembly guide and under review there (OP-79). The screws M6 x 12 of the box get 1.0 Nm since issue 8 (ruling S86). Assembly engineer with the electrical lead.

Files of this work:
- p45_print_a.py (project record) (changed: parts bodyb and lids, parameter block B46, functions bodyb46, bodyb46_window, lidb46; the rev Q build is kept as bodyb_revq)
- p46_liftbox.py (project record) (new), liftbox (project record)/ (manifest.json, 20 BREP files, checks/p46_liftbox_build.txt)
- print_a (project record)/ (records and BREP files of the parts named in section 10 step 1, rewritten; backups in printing (project record)/)
- print (project record)/: lb_index, lb_measure, lb_probe013, lb_probe013b, lb_base, lb_check, lb_near2, lb_stack, lb_rear, lb_pic (each .py with its output), lb_box_b.png, the build and run logs, p45_new_dryrun.out.txt; issue 2: a46_room.py, a46_room.out.txt, a46_leads.json
- this file

Scratch of issue 1 is deleted: the private test model folder _test_model (project record) and five files in print46 (project record). Nothing was written to C:, nothing was sent, ordered or uploaded, no staging or release tool was run.

Signed (issue 1): 3D PRINTING ENGINEER, 2026-12-20 19:28:38. Issue 2: section 14. Issue 3: section 15.

## 12. Correction 1 of 2026-12-20, 21:00 (work order P2, written after the signature of issue 1)

State of that time. Issue 2 has worked C1 to C3 into section 6 and C7 into section 11; where this section and a section of issue 2 differ, issue 2 is valid. Body rev R, retainer MEC-024-C rev A and terminal frame MEC-024-D rev A: geometry unchanged since the build of 19:19. Revision letters, box sizes, hole and insert counts and the fixing of every part: unchanged.

C1. Lid MEC-024-B rev N, raised cover (section 6, exception (b); section 9.1). The four roof edges and the four corner edges of the outside of the raised cover carry R2.0 since the build of 19:51 (p45_print_a.py (project record), function round8 inside lidb46; it stops the build when it does not find exactly these 8 edges). Exception (b) no longer applies: the rule "no sharp edges or corners" is met on the raised cover by the radius. The four lines where the 45 degree sides meet the lid face are inside corners and carry no radius. Lid rev N now: 1 solid, valid, 66687.41 mm3 (was 66733.16), surface 45069.43 mm2, 84.7 g at 1.27 g/cm3 (66.7 cm3 and 85 g of section 3 stand); box X -124 to -107, Y 524 to 699, Z -66.5 to 47.2 unchanged (113.7 x 175, 17 high); 4 holes dia 3.4 with countersink dia 6.6 x 90 degrees: PASS; lid A rev L unchanged: PASS. The record note of the lid names the radius.

C2. Walls and infill of MEC-024-C and MEC-024-D (section 6, table rows 3 and 4). The print data carry "6 walls, 100 percent infill" (list of the parts printed solid in print24.py (project record)), not "4 perimeters, 100 percent". Both parts are 3.0 to 5.9 thick; the printed part is solid in both cases.

C3. Orientation words of the print data (print24.py (project record); "front" is the face with the largest X). Body: front face down (the back wall X -60 on the bed), also the choice of the orientation rule without a typed value. Lid: front face down, typed (the inner face X -107 on the bed, raised cover upwards; the rule without the typed value would stand the lid on an edge); support under the roof of the raised cover only, 62 x 77 mm at 14 mm above the bed, measured by the print chain as 43.0 cm2 at one place; none under the 45 degree sides. Retainer: rear face down (flat, stops upwards). Terminal frame: front face down (flat, countersinks upwards). These are the orientations of section 6.

C4. Record note of the terminal frame, wording only: `Labels "AGND 1", "A4", "AGND 2", "3V3", "GND IN" on the label rail, in the order of the blocks.` Label order and geometry unchanged.

C5. p45_print_a.py (project record), block of the former body rev Q (function bodyb_revq): board name corrected to NUCLEO-G491RE at three places (lines 365, 374, 377). No script calls this function in rev 4.6; its docstring says so.

C6. Tests repeated on the final records (print_a manifest 19:51:35, liftbox manifest 19:53:07; outputs with "_P2" in print (project record)/). Builds: `python p45_print_a.py (project record) lids` exit 0, `python p46_liftbox.py (project record) exit 0, clashes 0: PASS. Print and wall check 19:57: lid 175 x 113.7 x 17, fits the bed, closed mesh, 0 bad edges; body, retainer and frame as in 9.2. Stack check: identical to 9.3. Neighbour check 19:58 to 20:01: identical line for line to the run of 19:24 (one clash, open point 2). Dry run of p45_new 20:03: RESULT OK, 0 errors, 1 warning, text identical to 19:26.

C7. Open points. Point 4 stands (support under the roof of the raised cover). Point 7: the print chain and the printing guide are prepared and were rehearsed in a private folder on a test index (work order P2); the run on the staged dumps is the print phase. New point 9: the notes of body rev R and lid rev N call the 45 degree edge of the right wall a "lip". printcheck24.py (project record) reports this word as a leftover of an older design of another part; the two phrases of the notes are entered in its list of allowed phrases. To take the word out of the notes the records must be built again (next model round).

Signed: 3D PRINTING ENGINEER, 2026-12-20 21:00

## 13. Record of 2026-12-20, 22:00 (after the dumps were staged at 21:25)

State of that time; the dumps were staged again at 23:06 and 23:13 with the same body numbers for the four parts in B1. Where this section and a later issue differ, the later issue is valid. The part release state "released" of R1 is replaced by PRELIMINARY (decision K46-29, head of this paper and section 15); the status word "Prototype candidate" and its remark stand.

R1. Ruling of the system architect, for the record: the parts of lift box B (MEC-024-B body (rev R on that day) and lid rev N, MEC-024-C rev A, MEC-024-D rev A) keep the part release state "released" (the files may be printed for the prototype set) and the status word "Prototype candidate". Where a document prints a state for them, the remark "prototype set; bench gates 1 to 7 before any further use" belongs next to it. The print index and the printing guide print no state per part (the guide carries the status of the document in its footer); the only state printed for these parts by the print documents is the status cell of the title block of their four drawings. The remark is not printed there yet: it needs a typed remark per part number in the drawing script, which is not added.

R2. Bodies in the staged dumps: body rev R 1928, lid rev N 1929, terminal frame 2103, shield retainer 2104 (configuration B1). Private run of the print chain on the staged dumps (nothing written to the output folders; records p3_private_ (project record)*): 48 index entries, 44 carried over byte for byte, 4 generated; heat-set inserts per configuration M3 x 5.7: 44 in the dump and in the index; body 9 inserts.

R3. Wall table on the staged dumps (wall_table.py (project record)): body rev R 11 holes, lid rev N 4, terminal frame 2, shield retainer 3; no hole of the four parts has a wall under the limit of 1.6 mm (0 rows). The table of the package: 22 NOT OK rows, all in the accepted list, all in parts carried over from package rev 4.5.

R4. Drawing of the body rev R, note 6: the list of mating parts was cut after 10 names and did not name the lid rev N, MEC-024-C and MEC-024-D. The drawing script now prints up to 14 names; note 6 names 14 parts, the notes stay at 16 lines.

Signed: 3D PRINTING ENGINEER, 2026-12-20 22:00

## 14. Issue 2: the review findings, where changed, or why not

| Finding | Where changed in this paper, or why not | State |
|---|---|---|
| A46-01, order of assembly | section 7.2: one order as ruled (K46-25): bench first, board screw before the shield, ties threaded before the boards, box to the lift with the wired stack, retainer, field cables last | closed; confirmed by K46-29, point 5 |
| A46-02, lead reach | section 5.4 (table per lead, ways, assumed pole places named); section 8, row "Lead ways and lengths"; the wire link is deleted; open points 5 and 13 | closed as a table; open: the measurement at bench gate 1 and tie points at lead level (no geometry change in this issue) |
| A46-03, leads on the morpho pins | section 5.2 (room table against the landings of the electronics paper); section 7.2, step 5 (hold point) and step 12; open point 10 with the measuring job | open: no landing on record fits the assumed envelope. Ruled (K46-29): the four parts are PRELIMINARY until the delivered DFR0131 is measured |
| A46-04, tie point at the right terminal row | section 5 (tie points), section 5.4 (results 3 and 4), open point 13 (b) | open and stated as open (K46-29, point 8): cure only by a change of the body, not made in this run; option after the measurement |
| A46-05, power terminals of the IFX007T, ends of C16 and C53 | section 5.3 (room table, way, cable ends in the model), section 7.2 steps 11 and 12, open point 11 | open and stated as open (K46-29, point 8) |
| A46-06, play of the PTFIX blocks | section 5.5 (play, which rule, how held), open point 12 | open and stated as open (K46-29, point 8): intended clearance, blocks held by form and not clamped; no change; check with the delivered blocks (first print list, point 8) |
| A46-07, service list | section 7.4 (supply off first, power cores off, hold of the DFR0131, exchange of the DFR0131 and of the controller board, USB room); the sentence on the left row is withdrawn; open point 14 | closed in the text; two points to confirm on the delivered unit |
| A46-08, tools and torques | section 7.1 (keys 2.5, 2 and 5, tightening per screw with its source, other tools, key hole check); open points 8 and 16 | closed for keys and tools; torque of the frame and retainer screws open and stated as open (K46-29, point 8) |
| A46-09, envelope of the terminal rows | section 8: three rows for length, width and height, new sentence on the sources. The line in 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 2 exists (correction of its author of 21 Dec 2026, 01:00) and agrees with the model | closed |
| A46-10, open points | section 11: one list, points 1 to 9 keep their numbers, 10 to 16 new; point 6 as a weighing job with the figure on record; point 7 closed; point 9 as a record job; section 9.5 sentence on the masses corrected | closed |
| A46-11, status wording | head: one wording, that of the ruling K46-18; no status after a bench gate is named here. What the drawings print: below this table | closed: ruled by K46-29 (state PRELIMINARY, status word unchanged). Head of this paper in issue 3; the four drawings, the print index and the printing guide carry the state and its sentence after the next print phase (section 15) |
| A46-12, design rules | section 6: colour; exception (g) for the dimensions that are not whole, with reasons; exception (h) for the edges of retainer and frame; exception (b) withdrawn as correction C1; exception (d) to open point 15 | closed; (d) closed by K46-29, point 7: accepted for the prototype set, check at the first print (point 8), on the list for the next change of body and lid |
| A46-13, guide against paper | not in this paper: the guide follows section 7 (assembly engineer). The sentence "the terminals lie under it": section 4 item 5 and section 5.1 stand (rows outside the IFX007T outline by 5.75 and 6.35) | no change here |

What the drawing script prints for these four parts (A46-11). printdwg24.py (project record) prints in the status cell of the title block of every generated drawing the text "Released for build, pkg 4.6", and under the title block the line of release.json (project record) ("Released for build, digital review only, not physically validated"). It has no state per part. The remark "prototype set; bench gates 1 to 7 before any further use" can be printed from the part data without a geometry or model run: pkgfacts45.py (project record) holds it since K46-18 (LIFTB_REMARK, LIFTB_STATUS), and the title block code (drawlib.py (project record)) already prints a text given as m['approval'] in the line under the title block in place of the release line. Needed: three lines in printdwg24.py (project record) with the part numbers MEC-024-B, MEC-024-C and MEC-024-D typed there (the part data hold the words, not a list of part numbers). Not made in this issue. After it the print chain draws these four drawings again (printdwg24), then printcheck24 and print_dwg_check; no check of the print chain reads that line; print24 and the model are not touched. Issue 3: this is made, with the state and the sentence of K46-29 in place of that remark and with the list of the four revisions in print24.py (project record) (the print index carries the state): section 15.

Files of issue 2: this file (backup liftbox_B_mech.md.before_A46 (project record)); new records a46_room.py (project record), a46_room.out.txt, a46_leads.json. No other file was written. No model script was run, no manifest rewritten, no pipeline phase and no print chain run. Scratch under print (project record) is deleted. Nothing was written to C:, nothing was sent, ordered or uploaded.

Signed: 3D PRINTING ENGINEER, 2026-12-21 01:17:04

## 15. Issue 3: the ruling K46-29 worked in

The ruling (the decisions record of rev 4.6 (project record), K46-29, 21 Dec 2026), and where it stands in this paper:

| Point of the ruling | Where in this paper |
|---|---|
| Release state of the four printed parts: PRELIMINARY; the status word stays "Prototype candidate"; the files stay in the package with the mark | head (status line); section 13, first lines; section 14, row A46-11 |
| What the measurement of the delivered boards must give; after it the landing is decided and, if needed, a change of the body; then release for the prototype set | section 11, point 10 |
| No geometry change in this run; tie slots in the frame, tie ribs in the body and a higher board seat stay options for after the measurement | section 11, point 13 |
| The 14 steps of section 7.2 are the one order; retainer before the field cables | section 7.2, first line; section 14, row A46-01 |
| Lead lengths of section 5.4 are planning values; cores of C24 against the crimp contact | section 11, point 5 |
| Feather edge accepted for the prototype set; check at the first print | section 6, exception (d); section 11, points 8 and 15 |
| Open and stated as open: A46-04, A46-05, A46-06, torque of A46-08 | section 14, state column |

No body, no revision letter, no size and no count is changed in issue 3. No model script was run and no manifest rewritten.

What the print documents carry for the four parts. It is in the scripts; the files in print (project record) and the printing guide are those of run r46pr until the system architect runs the print phase again, and until then the four drawings there still read "Released for build, pkg 4.6".

1. Print index (print24.py (project record)): the list of the four revisions (body rev R, lid rev N, MEC-024-C rev A, MEC-024-D rev A) is typed there once. Their index entries carry the keys "state" and "state_remark". Word and sentence are read from pkgfacts45.py (project record) (LIFTB_STATE, LIFTB_HOLD) and are typed in no print script. A revision of the list that the index no longer holds stops the run, so that the hold cannot end without a decision on the revision that follows. STL, 3MF and STEP are written as for every other part.
2. Drawings (printdwg24.py (project record)): for a part with a state the status cell of the title block reads PRELIMINARY and the line under the title block carries the sentence in place of the release line, on every sheet. The title block code sets that line at 3.05 pt (the release line is 4.4 pt): it is readable on the A3 sheet and small. The index of the drawings carries the new key "status_cell" for every generated drawing. The 44 other drawings are carried over byte for byte and keep their status cell.
3. Printing guide (ppguide24.py (project record)): page 1, head line; the page of the new or changed parts (a paragraph with the sentence, and the state in the heading of each of the four parts); the card of each of the four parts (state in its head, the sentence as its second line); a line above the plate plan that names the plates with these parts (3 and 7). The guide carries no ruling number. It has 34 pages (33 before).
4. Checks: printcheck24.py (project record) has five new checks (the state stands on the typed set with the constants and on no other part; every sheet of the four drawings; the guide; the files of the four parts are in the folder; no word of the guide ends at or beyond the right edge of its page). print_dwg_check.py (project record) checks the status cell of every generated drawing.
5. No other list of this author prints a state of a printed part (filament statement, insert audit, wall table and its accepted list, preview table).

Found on the way and cured: the head line of page 1 of the guide of run r46pr is cut at the right edge of the page (it ends "the new and changed pa"). Cause: a bold paragraph was wrapped with the character count of the regular face. Cured in the paragraph function of pguide24.py; the new check of item 4 finds such a line.

Private test of 21 Dec 2026 (scratch folder, switches PRINT_OUT, PGUIDE_OUT and PRINT_CHECK_OUT; nothing written to print (project record), to the guide folder or to print (project record)):

| Step | Result |
|---|---|
| print24.py | exit 0, 149 s, 48 entries, 4 with the state |
| mfg24.py | exit 0, 55 s |
| printdwg24.py | exit 0, 32 s, 4 drawings drawn, 44 carried over |
| pguide24.py | exit 0, 36 s, 34 pages |
| printcheck24.py | ALL CHECKS PASSED: PASS 92, FAIL 0, REMARK 3 (87, 0, 3 in run r46pr) |
| print_dwg_check.py on the scratch folder | PASS 124, FAIL 0, OPEN 1 (the open line is the one of run r46pr) |
| guide_rev_mentions.py (copy, scratch guide), guide_wall_figures.py | PASS; PASS 0, FAIL 0, OPEN 5 as in run r46pr |

Read back from the PDF text of the four drawings (pdftotext): status cell "PRELIMINARY" on each of the 5 sheets (lid 2, the others 1), the sentence on each sheet, "Released for build" on none. Against the folder of run r46pr by sha256: 44 drawings, 44 STEP files, 48 STL files and 44 3MF files are byte-identical. The four drawings differ from those of run r46pr in two text lines per sheet, the status cell and the line under the title block. The four STEP files differ in the time stamp line only; the four STL files are byte-identical; the four 3MF files are written again. The four index entries differ by the two new keys only, the index of the drawings by "status_cell" only. Not run in the test: same_bodies.py, plate_check.py and wall_table.py, which do not read the new keys.

Files of issue 3: this file; print24.py (project record), printdwg24.py (project record), printcheck24.py (project record), ppguide24.py (project record), print_dwg_check.py (project record) (backups of all six: print (project record)/<name>.before_K46-29); records k29_cmp.py (project record), k29_cmp.out.txt, k29_printcheck24.txt, k29_print_dwg_check.md. pkgfacts45.py (project record) and drawlib.py (project record) are read, not written. No pipeline phase and no print chain was run; the print phase is run by the system architect. Scratch under print (project record) is deleted. Nothing was written to C:, nothing was sent, ordered or uploaded.

Signed: 3D PRINTING ENGINEER, 2026-12-21 01:46:45

## 16. Correction to section 15 (orders of the system architect of 21 Dec 2026, 01:50 and 01:55)

Written after the signature of issue 3; the paper as signed is kept as liftbox_B_mech.md.issue3_as_signed_0146 (project record). Items 2 and 4 of section 15 and the figures of its test are replaced by this section; items 1, 3 and 5 stand. No geometry, no body and no revision letter is touched.

1. Line under the title block. The whole sentence came out at 3.05 pt there and was refused: a hold that cannot be read on a printed A3 sheet is no hold. The line now carries the first sentence only, cut by code at the first ". " of the constant: "PRELIMINARY: do not print before the delivered shield DFR0131 is measured (bench gate 1)." It prints at 4.4 pt, the size of the release line of the other drawings, on every sheet.
2. Hold note. The whole sentence stands as the last note of sheet 1 of each of the four drawings (note 9 on all four), at the size of the other notes of that sheet, followed by the reference "(decision K46-29; open points register OP-320, OP-324)". Sizes read from the PDF: body rev R 4.0 pt, lid rev N 4.3 pt, MEC-024-C and MEC-024-D 4.9 pt. The notes of the body were at 4.0 pt before and stay there; the block of the notes starts 0.8 mm higher (y 62.8) so that the 17 lines end above the frame. The notes of the lid went from 4.6 to 4.3 pt for the one line more; the block of MEC-024-C starts at y 63.4. The band up to y 65 is free on every sheet.
3. Status cell. It reads "PRELIMINARY (note 9), pkg 4.6", the form of the other drawings with the package number of release.json (project record) and the note number as on the sheet metal drawings. The release test T13 (state_check.py (project record)) reads the state of a made part from this line and does not read the bare word. Probed with the regex and the text reader of that test, read only, on all 5 sheets of the four drawings: one status line per sheet, part number, revision, state PRELIMINARY. T13 is not changed.
4. Checks. printcheck24.py (project record): the drawing check follows (status cell in the new form, first sentence on every sheet, whole sentence with reference once on sheet 1 and on no other sheet), a new line states the type sizes read from the PDF and fails when the line under the title block is smaller than the release line of the other drawings, and a new line checks the first-print lines of the guide; 7 new checks in all against run r46pr. print_dwg_check.py (project record): four lines per drawing of a part with a state (status cell; first sentence and its size; whole sentence as note N and its size; the regex of T13 on every sheet). The ordered reference of the hold note is taken out of the text before the rule "no internal reference" is applied.
5. Printing guide. The cards of the body rev R and of the lid rev N carry the first-print checks of the box from section 11 point 8: the edge where the lid meets the right wall (both cards), five delivered PTFIX blocks in the pocket and under the frame with the play of section 5.5, the hex key 5 through the key hole dia 6 of the retainer, the posts of the retainer (body card). No value is new.
6. Private test, ended 21 Dec 2026 02:00 (scratch, as in section 15): print24 exit 0, mfg24 exit 0, printdwg24 exit 0, pguide24 exit 0 (34 pages), printcheck24 ALL CHECKS PASSED (PASS 94, FAIL 0, REMARK 3), print_dwg_check PASS 136, FAIL 0, OPEN 1, guide_rev_mentions PASS, guide_wall_figures as in run r46pr. Against the folder of run r46pr by sha256: 44 drawings, 44 STEP, 48 STL and 44 3MF byte-identical; the four drawings lose only the words of the release status and gain the status cell, the line and note 9.

Files changed again: printdwg24.py (project record), printcheck24.py (project record), ppguide24.py (project record), print_dwg_check.py (project record) (their backups before_K46-29 stand). New records: k29b_cmp.py (project record), k29b_cmp.out.txt, k29b_printcheck24.txt, k29b_print_dwg_check.md; the records k29_* show the state of section 15. No pipeline phase and no print chain was run. Scratch under print (project record) is deleted. Nothing was written to C:.

Signed: 3D PRINTING ENGINEER, 2026-12-21 02:02:01

## 17. Correction to section 16, item 2 and item 4 (order of the system architect of 21 Dec 2026, 02:04)

Written after the signature of section 16; the paper as signed then is kept as liftbox_B_mech.md.section16_as_signed_0202 (project record).

1. A decision number is an internal reference and does not stand on a drawing. Note 9 of sheet 1 of the four drawings ends "(open points register OP-320, OP-324)", without the decision number that item 2 of section 16 names. Everything else of section 16 stands: status cell, line under the title block at 4.4 pt, note sizes 4.0 to 4.9 pt, first-print lines of the guide.
2. The exception that item 4 of section 16 names is taken out of print_dwg_check.py (project record): its rule "no internal reference" reads the whole text of these four drawings as of all others. printcheck24.py (project record) expects the reference in the new form.
3. Private test (scratch, as before): printdwg24.py (project record) exit 0 on a fresh scratch copy of the print data (print24.py and mfg24.py exit 0 before it), no error line and no warning line. print_dwg_check.py (project record) on that folder: PASS 136, FAIL 0, OPEN 1 (the open line is the one of run r46pr and is not on a hold drawing); its rule "no internal reference in the drawing text" is PASS for all four drawings with no exception. The text of the four drawings holds neither "decision" nor "K46" on any sheet, and note 9 of sheet 1 ends "(open points register OP-320, OP-324)" once on each (pdftotext). With the shorter note the notes of the lid fit at 4.6 pt again (4.3 pt in section 16); sizes read from the PDF: body 4.0 pt, lid 4.6 pt, MEC-024-C and MEC-024-D 4.9 pt; top of the notes block at y 62.8 (body), 63.3 (lid), 63.4 (MEC-024-C), 62.0 (MEC-024-D). Unchanged against section 16: status cell "PRELIMINARY (note 9), pkg 4.6" on every sheet, read by the regular expression of release test T13 as one status line per sheet with state PRELIMINARY; line under the title block at 4.4 pt on all 5 sheets; no "Released for build" on the four drawings. The other 44 drawings and the 44 STEP, 48 STL and 44 3MF files are byte-identical to run r46pr (sha256). Run on the same scratch beyond the order, because the print chain runs them: pguide24.py exit 0, printcheck24.py (project record) ALL CHECKS PASSED, PASS 94, FAIL 0, REMARK 3. The outputs of run r46pr in print (project record) and the guide PDF were not touched (file times 23:30:49, 23:33:37, 23:34:23).

Files changed: printdwg24.py (project record), printcheck24.py (project record), print_dwg_check.py (project record). Records: k29c_cmp.out.txt (project record), k29c_print_dwg_check.md, k29c_printcheck24.txt (the records k29b_* show the state of section 16). No pipeline phase and no print chain was run. Scratch under print (project record) is deleted. Nothing was written to C:.

Signed: 3D PRINTING ENGINEER, 2026-12-21 02:14:02

## 18. Issue 4: wording of the wiring choices; revisions of neighbouring parts on the drawings of the printed parts (order of the system architect of 21 Dec 2026, 03:16)

Written after the signature of section 17; the paper as signed then is kept as liftbox_B_mech.md.section17_as_signed_0214 (project record).

1. Wording. The three choices of the ground terminal wiring are called alternative A, alternative B and alternative C (ruling of the system architect for the whole team). The word "variant" stood for them in 7 rows of the table of section 5.4 (RP4 to RP6 in B, RP4 to RP6 in C, the row of the leads that are not measured) and is replaced there. The word "option" is not used for them in this paper. No value, no finding and no state changes.
2. Finding on the print documents (all printed parts, recorded here because this paper is the record of the print documents of this run). The check of the built package found drawings of printed parts that name neighbouring parts with their revisions of package rev 4.5. Cause: a printed part that keeps its revision keeps its released drawing byte for byte, and that drawing names its neighbours with the revisions of its own package. The step that draws such a drawing again with the names of the running package was run by hand in rev 4.5 and was not run in rev 4.6. Read on the drawings of the last print run: 24 of the 44 carried-over drawings name 16 old revisions. The 24 drawings, each part with the revision that it carried in that print run (history; a part can carry a later revision in a later issue): BMS-C01 (rev C in package rev 4.6 issue 1), BMS-C02 (rev B in package rev 4.6 issue 1), BT-L (rev C in package rev 4.6 issue 1), BT-R (rev G in package rev 4.6 issue 1), CAR-01 (rev D in package rev 4.6 issue 1), CS-01 (rev B in package rev 4.6 issue 1), ELP-R (rev 7 in package rev 4.6 issue 1), LFS-01-A (rev C in package rev 4.6 issue 1), LFS-01-B (rev B in package rev 4.6 issue 1), LFS-02 (rev A in package rev 4.6 issue 1), LS-01 (rev D in package rev 4.6 issue 1, 3 drawings), MEC-009 (rev A in package rev 4.6 issue 1), MEC-013 (rev K in package rev 4.6 issue 1), MEC-024-A lid (rev L in package rev 4.6 issue 1) and body (rev R in package rev 4.6 issue 1), NAV-H01 (rev D in package rev 4.6 issue 1), RD-01 (rev E in package rev 4.6 issue 1), SNS-F01-A (rev J in package rev 4.6 issue 1), SNS-F01-B (rev J in package rev 4.6 issue 1), SNS-R01-A (rev R in package rev 4.6 issue 1), SNS-R01-B (rev R in package rev 4.6 issue 1), STR-02 (rev C in package rev 4.6 issue 1). The four drawings of lift box B were drawn in this package and name current revisions. The printing guide and the text files of the print folder name no old revision.
3. Names of the neighbours. On the carried-over drawings of the printed parts the names of neighbouring parts were brought to the revisions of this package: 16 names on 24 drawings. The list of the replaced names, with the revision before and the revision now, is a project record (k32_replaced_names.txt (project record)) and is not repeated in this paper.
4. Cure. No revision of a neighbouring part is typed in the print documents. A drawing reads the name of a neighbour, with its revision, from the body names of the dumps of this package (v24A1, v24B1). printdwg24.py (project record) now starts printdwg_k115.py (project record) --auto before it draws: that step reads the released PDF of every carried-over drawing and draws again each one that names a made part with a revision that the model no longer carries. The list is read, not typed. Each drawing is drawn by the generator that drew it (the rev 4.4 generator for 6 of the 24, the rev 4.5 generator for 18; the rev 4.5 generator and its three modules are frozen as printdwg24_rev45.py (project record), drawlib_rev45.py, fits44_rev45.py, pchk_rev45.py). What is drawn is kept in print_k115 (project record) and taken again by a later run while it still fits. The printed parts keep their revision letters and their STEP, STL and 3MF files (decision K46-32: the name of a neighbour is a reference, not content of the printed part). The note of the revision keeps the package in which the part got its revision; status cell and date are those of this package. A name longer than 60 characters without a comma ends at its last whole word (nbrev.py (project record), cut_name); before, it was cut inside a word.
5. Check. print_dwg_check.py (project record) has a new block "revisions of neighbouring parts" with five lines: the revision file of the package is read (current_revisions_rev46.txt (project record)) and agrees with the print index and the plates index; a self-test of the text reader; no drawing, no page of the printing guide and no text file of the print folder names a made part with a revision that is not the current one. The check reads the revision file and the generator reads the model, so a model that is behind the change list fails. Run on the outputs of the last print run it fails with the 24 drawings of point 2 (record k32_print_dwg_check_on_r46pr.md). printcheck24.py (project record): the remark on carried-over drawings with an old name is a check now (FAIL).
6. Trial (scratch, six small drawings, both generators): CS-01 (rev B in package rev 4.6 issue 1), NAV-H01 (rev D in package rev 4.6 issue 1) and the three drawings of LS-01 (rev D in package rev 4.6 issue 1) with the rev 4.5 generator, LFS-02 (rev A in package rev 4.6 issue 1) with the rev 4.4 generator (revisions of that print run, history). Against the released drawings the words differ only in the date, the package number and the names of the neighbours (record k32_trial_cmp_6_drawings.out.txt); pages, rows, scale, envelope and datum corner are as released; the note of the revision is unchanged. On LS-01 lane yoke x-5 the neighbour XB-01 also carries its new name: "XB-01 rev C bracket for the DIN rail of the distribution" (66 characters in the model, ended at the last whole word within 60). The automatic step was run through printdwg24.py for two part numbers (one drawing found in the folder and kept, one drawn). A scratch run of printdwg24.py for all parts with the first three of these drawings, then pguide24.py, printcheck24.py and print_dwg_check.py: printcheck24 PASS 96, FAIL 1, REMARK 2 and print_dwg_check PASS 146, FAIL 1, OPEN 1; both FAIL lines name only drawings that were not drawn at that time. Not tested: the other 18 drawings. They are drawn for the first time in the print phase; a drawing that cannot be drawn stops printdwg24.py with exit 15 and its line names the drawing.
7. For the owners of other files: relrev245.py (project record) (lines 284 to 297) and change_list.py (project record) (lines 714 to 717) read the key "drawing" of index.json (project record). The sentence of relrev245.py says that such drawings were drawn again in issue 2 of package rev 4.5; with 24 drawings drawn again in rev 4.6 that sentence needs the package of the drawing (key "drawing_pkg" of the same entry).

Files changed: printdwg24.py (project record), printdwg_k115.py (project record), printcheck24.py (project record), ppguide24.py (project record) (the words "(issue 2)" of the sentence on these drawings stand only in rev 4.5), print_dwg_check.py (project record); backups print (project record)/<name>.before_K46-32. New files: nbrev.py (project record) and the four frozen files of point 4. Records: k32_cmp.py (project record), k32_trial_cmp.out.txt, k32_trial_cmp_6_drawings.out.txt, k32_k115_trial_lines.txt, k32_k115_trial_lines_ls01.txt, k32_print_dwg_check_on_r46pr.md, k32_print_dwg_check_trial.md, k32_printcheck24_trial.txt. No pipeline phase and no print chain was run; print (project record), print_k115 (project record) and the guide PDF were not written. Scratch under print (project record) is deleted. Nothing was written to C:.

Signed: 3D PRINTING ENGINEER, 2026-12-21 03:53:19

## 19. Issue 5: point 3 of section 18 without the replaced names (order of the system architect of 21 Dec 2026, 04:01)

Written after the signature of section 18; the paper as signed then is kept as liftbox_B_mech.md.issue4_as_signed_0353 (project record). This paper goes into the package, so it names no part with a revision that is not the current one. Point 3 of section 18 listed the replaced names with their old revisions; it now states what was done and where the list is kept (k32_replaced_names.txt (project record)). No other line of the paper is changed.

Signed: 3D PRINTING ENGINEER, 2026-12-21 04:00:00

## 20. Issue 6: revisions in the lists of section 18 written as history (order of the system architect of 24 Dec 2026)

Written after the signature of section 19; the paper as signed then is kept as liftbox_B_mech.md.before_i4_add1 (project record). In section 18 the list of the 24 drawings (point 2) and the list of the six trial drawings (point 6) name each part with the revision that it carried in the print run of that day. Each of these revisions now stands in brackets after its part number, and both points say that it is history. No other word of this paper is changed. Reason: in package rev 4.6 issue 4 the model of a printed part with a one-sided tolerance is moved to the middle of the tolerance band of its drawing and the part takes its next revision (MEC-009 becomes rev B). A list of an earlier day that names such a part must show that its revision is the one of that day. Sections 1 to 17 name the four parts of lift box B with the revisions that they carry in this issue; no letter is changed there.

Signed: 3D PRINTING ENGINEER, 2026-12-24 10:52:42

## 21. Issue 7: the controller board without the name of the earlier board; the body in package rev 4.6 issue 5 (an order of the system architect of 25 Dec 2026)

Written after the signature of section 20; the paper as signed then is kept as liftbox_B_mech.md.before_i5_33 (project record).

1. The controller board. From package rev 4.6 issue 5 on the lift controller is the NUCLEO-G491RE only. Two places of this paper named the board model of the source assembly by the name it carries there: the row "Controller board outline and seat" of the table of section 8 and item (a) of the first entry of the list "For other roles" in section 10. Both now say what the fact is without that name: the board model is the one of the released assembly, its node in the source model carries the name of an earlier board, and the delivered board is NUCLEO-G491RE. No size and no finding is changed by this.

2. The body. In package rev 4.6 issue 5 the model of each printed body with heat-set inserts is moved to the middle of the tolerance band of the depth of its blind insert bores, and the body takes its next revision. MEC-024-B body becomes rev S (record of the model engineer, i5_14_revs.csv (project record)): the nine blind insert bores are 6.85 deep in the model instead of 6.7; the drawing keeps the depth 6.7 with the deviations -0 / +0.3; the smallest wall under a bore at the deepest allowed bore is 5.96 mm. Nothing else of the body is changed. The lid stays rev N, MEC-024-C and MEC-024-D stay rev A. In this paper the status line at the head and the row of the body in the table of section 6 now name rev S, and the record of the ruling R1 in section 13 names the revision of its day in brackets. Every other place that says rev R describes the body as it was designed, built and tested on its day (sections 1 to 5, 9 and 11 to 19): the sizes, the tests and the findings there stand for rev S as well, with the one difference of the depth of the bores in the model. The depth 6.7 in sections 3 and 6 is the depth of the drawing (insert length + 1), which is not changed. The tests of section 9 were not repeated on rev S by the author of this paper.

No other word of the paper is changed.

Signed: 3D PRINTING ENGINEER, 2026-12-25 12:45:11

## 22. Correction of the head (an order of the system architect of 25 Dec 2026)

Written after the signature of section 21; the paper as signed then is kept as liftbox_B_mech.md.before_i5_68 (project record). Two lines of the head were behind the paper. The first line of the head named issue 5 as the present issue, although sections 20 and 21 hold issue 6 and issue 7: a new first line names issue 7 with the time of its signature and issue 6 after it; the lines of the issues 5 to 2 stand below it as they were. The sentence on the model records named the staged dumps of 2026-12-20 as the place of the model records: it now names the dumps of package rev 4.6 issue 5 (third staging of 2026-12-25, index A1 19:03:40, B1 19:08:31) and says in plain words that the measurements and tests of sections 5 and 9 hold the values of 2026-12-20 and were not read again. No number, no size, no revision letter and no part state is changed, and no other word of the paper is changed.

Signed: 3D PRINTING ENGINEER, 2026-12-25 23:23:31

## 23. Issue 8: body rev T, retainer rev B, screw shield DFR0060 (an order of the system architect of 30 Dec 2026)

The paper as signed before is kept as liftbox_B_mech.md.before_i8_05 (project record). Script of the bodies: p48_liftbox.py (project record). All values are read from the model. Nothing is printed, measured or tested. State of MEC-024-B body rev T and MEC-024-C rev B: PRELIMINARY until printed and checked.

| Part | Revision before | Revision now | What changed |
|---|---|---|---|
| MEC-024-B body | S | T | lower retainer post and its bar gone; two new posts; ledges for the shield; seats for four lever connectors; two more tie slot pairs; cable channel 24 mm deep instead of 18 (ruling S88), so the outside is now 50 x 175 x 120 (Z -66.5 to 53.5); volume 156.9 to 165.9 cm3 |
| MEC-024-C retainer | A | B | sits on three posts, frame 106 x 63.8 x 3 |
| MEC-024-B lid, MEC-024-D frame | N, A | N, A | not changed |

1. Screw shield. The DFR0060 takes the place of the DFR0131. The maker sells one piece of 66.0 x 41.4 that is broken into two halves; plugged, they are 85.7 wide over both (Z -53.84 to 31.84), Y 601.95 to 667.99. Each half lies on two ledges 0.3 under the board and is held by the retainer. Terminal pitch 3.5; left row 16 poles, right row 18 poles. The height of the board above the controller board (11.0) is assumed, as it was for the DFR0131. All sizes with the limit that decides the printed parts: dfr0060_sizes.tsv (project record).
2. Posts of the retainer: dia 8, top 40.0 above the floor, at Y 594, Z -35.1 and Y 594, Z 13.1, and the upper post as before. The room Z -16 to -3, Y 585 to 600, 34 to 46 above the floor in front of the motor terminal J2 is free.
3. Lever connectors: two WAGO 221-412 and two 221-413 stand on the floor, wire entry up, levers to the lid. Free in front of the wire entries 9 (motor plus) and 16 (the three others). The harness request of 25 is not met; whether it is enough is to confirm by the cable harness engineer.
4. Molex lead of the lift: an opening of 12 x 12 through the lower window of the channel is free. Cable channel (ruling S88): inside face of the right outside wall Z 50.5 (before 47.5), stepped back at 45 degrees to the lid seat, so lid rev N stays; face of the inner wall Z 26.0 over Y 524 to 566 and Z 26.5 over Y 678 to 699 (before 29.5); the low wall between them keeps its face at Z 29.5. Depth 24.5 below and 24.0 above, before 18.0. Free space between the 14 wires of the channel, the lift lead and the walls by calculation (b_channel3.py (project record)): 1.0 or more with the lead on its way in the channel (Y 524 to 586, sleeve of 10 or flat 13 x 7), 1.2 or more without the lead above that (worst height Y 623). Limit 1.0: passed by calculation, without reserve; to confirm on the first lift box.
5. Fasteners: one more heat-set insert M3 x 5.7 and one more screw ISO 10642 M3 x 8 for the third post, so 5 and 5 per robot for the posts.
6. Box screw at Y 544, Z 0: the way of the key and the pad are free. The two box holes dia 6.6 are where they were.
7. Open: the landing of the leads on the pins CN7-6, CN7-8, CN10-12 and CN10-14 (open point 10) has to be read again on the delivered DFR0060. The distance tables of sections 5.2 to 5.6 were measured with the DFR0131 and were not measured again.

Written by the senior mechanical and hardware engineer of the design team, 2026-12-30 04:12:37

Correction of 2026-12-30 12:17:48: tightening of the two screws M6 x 12 (ruling S86) and cable channel (ruling S88), in the fastener table, in step 9, in open point 16 and in this section (table and point 4). The paper before it is kept as liftbox_B_mech.md.before_i8_s86 (project record). SENIOR MECHANICAL AND HARDWARE ENGINEER.

Correction of 2026-12-30 17:22:39: the numbers that moved with the body rev T (ruling S88 and the retainer rev B) stand now also in the table of section 3, in a column of their own, and in the print table of section 6, which gives the body rev T and the retainer rev B in place of rev S and rev A. Outside of the body 50 x 175 x 120 (Z -66.5 to 53.5), before 50 x 175 x 117. Mass as solid PETG at 1.27 g/cm3: body 210.7 g (rev S 199.3 g), retainer 18.6 g (rev A 6.1 g), lid 84.7 g and frame 5.9 g as before; the four parts together 319.9 g, 23.9 g more than in issue 7. These values take the place of the values of rev S and rev A in section 9 and in open point 6. Sources: body files of issue 8, print files of 30 December 2026 15:41, walls read on the STL of rev T. The place of the low wall (Z 26.5 to 29.5) in section 4 point 3 is still right. No print time is stated in this paper: it comes from the slicer. The paper before it is kept as liftbox_B_mech.md.before_i8_outside120 (project record). SENIOR MECHANICAL AND HARDWARE ENGINEER.

Correction of 2026-12-31 00:30:44: the retainer rev B is held by three screws, as point 5 of this section says. The fastener table (section 7.1), step 11 (section 7.2) and section 7.4 still said two; they now say three. No order of steps changes. The paper before it is kept as liftbox_B_mech.md.before_i8_three_screws (project record). SENIOR MECHANICAL AND HARDWARE ENGINEER.
