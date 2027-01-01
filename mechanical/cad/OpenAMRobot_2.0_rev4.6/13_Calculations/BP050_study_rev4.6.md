Working paper of work package 1 of rev 4.6, state of 30 Dec 2026. Where it differs from the release notes, the open points register or a drawing of this package, those govern.

# BP050 study: the lift column on H9 to H12 of the lift base plate MEC-019 (study made on revision F of the plate; the plate of this package is rev G)

> Package copy of a working paper of the design team, with its text as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it. Numbers of the form K46-n are decisions of the design team in its decisions record, a project record; the release notes state those that a reader of this package needs. A script, printout or table that the paper names without a folder and that is not found in this package is a file of the working folder, a project record as well. Line numbers that the paper cites are those of the working files; in a package copy the same text can stand a few lines further down.

Work order M1 part 2, package rev 4.6. Model: released rev 4.5 issue 3 (dumps v24A1 and v24B1), with the plate body of 20 Dec 2026 in the place of the plate: revision F of the plate, 350 x 140 x 10 with the holes H1 to H12. Digital review only, nothing physically validated. Coordinates in mm, X forward, Y up, Z right. Decision K46-1: revision F is the plate the text of the design brief calls rev E.

State of 2026-12-22: this is the study of 20 Dec 2026 on the model of rev 4.5 issue 3 with revision F of the plate. Body numbers, body counts, cable ends and the content of lift box B are those of that model (project record). The arch and the cover were measured as they stood in that model; the cover of the study is the body that issue 1 and issue 2 of this package named revision R8 of the cover. In package rev 4.6 issue 3 the plate is MEC-019 rev G: 374 x 140 x 10, 24 mm longer at the rear (rear edge at model X -114, it was X -90), with the same twelve holes at the same places in the robot. The cover is OAMR2-COV-01 R9: its lift cut-out is 24 mm longer at the rear for that plate (new rear edge at X -118), nothing else of it changed. The arch is OAMR2-ARCH-01 R9, unchanged. For this study that means: the column, its screws and the holes H9 to H12 stand where the study has them, so the distances of sections 3 and 4 hold for rev G. Every X from C in this study counts from the rear edge of revision F (model X -90); on rev G datum C lies 24 mm further to the rear, so add 24.00. Where the study says that the plate ends at X -90 or that the arch top carries the plate from X -90, rev G reaches X -114; the cables of section 5 then cross 54 mm of plate at BP050 (the study says 30 mm). Look of 22 Dec 2026 at BP050 with the two changed bodies, by the boxes of the model: nothing that rides on the column comes as near to the new rear part of the plate or to the changed edge of the cover as the column itself is at BP000. Smallest distance to the new rear part of the plate: 30.0 mm at BP000 (fixed lift profile), 54.1 mm at BP050 (lift box A). To the changed edge of the cover: 34.8 mm at BP000 (column screws), 63.8 mm at BP050 (lift box A). The energy chain and the parts beside it travel forward over the rear part and stay 80 mm and more above it. Later papers of this package govern where they differ from this study. Strength, loads and the support edge under the plate: MEC-019_lift_base_plate_BP050_strength.md and BP050_support_structure_strength.md of 13_Calculations (the first takes the support edge at X 113.5, the bend line of the arch, and reads X 116.4 of sections 4 and 7 of this study as the end of the sheet inside the bend). Cable lengths at BP050: Wire_list_rev4.6.md of 12_Electrical_drafts and row OP-300 of the open points register. Lift box B as it is in this package, at BP050: Lift_box_B_mechanics_rev4.6.md of 12_Electrical_drafts, section 9.5. Machining of the countersinks: 04_Aluminium_plates/Machining_notes_aluminium_plates_rev4.6.md of 04_Aluminium_plates, section 3.

Verdict: with the lift foot covers left off (they are BP000 only by the owner decision), BP050 is free of interference between rigid bodies in A1 and in B1. Three of the nine foot cover parts cut the moved set at BP050, so they cannot be fitted there. Ten cables that run from the chassis onto the column must be checked for length by the harness engineer, and C27 and C49, which have no body at the column, as well (section 5). The released assembly shows BP000 and stays so: no body was moved in the model.

## 1. Method and files (all under model (project record)/, every step can be run again)

| Step | Script | Output |
|---|---|---|
| Split of the bodies into "moves with the column" and "stays", neighbours by boxes within 25 mm, no body loaded | `bp050_sets.py A1`, `bp050_sets.py B1` | `bp050_sets_A1.txt`, `bp050_sets_B1.txt`, `.json` |
| Exact smallest distance (BRepExtrema) and common volume of every neighbour that stays against the moved set at BP050 and at BP000; head clearance of the 4 screws; 31 bodies loaded per configuration | `bp050_dist.py A1`, `bp050_dist.py B1` (5 minutes each) | `bp050_dist_A1.txt`, `bp050_dist_B1.txt`, `.json` |
| Cables at the moved set, what the covers cover, cover opening, arch top, names | `bp050_extra.py`, `bp050_extra2.py` | `bp050_extra.txt`, `bp050_extra2.txt`, picture `MEC-019_rev_F_holes.png` |

BP050 = every body of the moved set translated by +50.000 mm in model X (to the front of the robot), no other change. Each script is run alone in the project environment, after the memory gate of the project.

## 2. What moves with the column (1396 bodies in A1 and in B1, all under "MMP.20 Upper body module")

Box of the set: BP000 X -214.7..365.4, Y 294.8..1252.0, Z -207.3..207.3; BP050 X -164.7..415.4. Full list with index ranges and boxes: `bp050_sets_A1.txt`, section "moved set by group". By function:

| Group | Bodies (index in v24A1) | Box at BP000 |
|---|---|---|
| Lift column DOLD Hexalift: fixed profile EZ00647 (705), moving profile EZ00140 (706), top plate EZ00199 (707), 4 Taptite screws (708 to 711), in the node "UPPER BODY" 660 to 1235 | 576 with the arms, the post and the head | X -60..319.8, Y 304..1184.2 |
| 4 screws DIN 7500 form M M8 x 35, column to MEC-019 | 1964 to 1967 | X -59.2..179.2, Y 294.75..329.75, Z +-27.2 |
| Lift boxes MEC-024-A (body 1912, lid 1917) and MEC-024-B (1918, 1919) on the rear slot of the column, their T-slot nuts, screws, inserts | 1912, 1917 to 1919, 1951 to 1954, 1979 to 1982, 1955.., 2065 to 2074 | X -110..-50, Y 349..699 |
| Boards in the lift boxes: controller board model (Nucleo-64 board MB1367, 585 bodies, 1238 to 1822; named NUCLEO-G491RE in this package), CAN transceiver SN65HVD230 (9 bodies, 1823 to 1831; the board of the model of this study and of the package up to issue 6 (record); issue 7 fits the KamamiLabs KAmod CAN TJA1051 on the carrier CBC-01 in its place), board envelopes MEC-024 rev K (1832 to 1834), 2 WAGO 221-415 (1236, 1237) | 599 | X -102..-63, Y 437..683 |
| Chain: bracket MEC-013 on the column (1950), energy chain igus 1500.068.075.0 (74 bodies, 1836 to 1909), chain bracket UPR-J02 (1941), duct cover UPR-J03-2 (1942), their screws and nuts | 85 | X -214.7..-50, Y 384..891 |
| Adapter plate MEC-004 (1911) and everything on it: lift-top enclosure UPR-J01 (2012 to 2015), hub plate HSP-01, USB hub, screen supply, emergency stop (lid), post MEC-003 with ducts, chest cover, screen pockets, head camera parts, both arms | rest | Y 824..1252 |

What stays (29 bodies of MMP.20 and every body of the other modules): MEC-019 (1913), MEC-022 (1835), the 4 screws ISO 4762 M8 x 25 (1928 to 1931) with 4 Nord-Lock NL8 (1996 to 1999) and 4 wire thread inserts (2061 to 2064), 4 screws ISO 7046-1 M3 x 10 (1960 to 1963), the 9 lift foot cover parts LFS-01-A, LFS-01-B, LFS-02, LFS-03 (1932 to 1940), 2 hex keys stored in the covers (2000, 2001).

## 3. Distances at BP050 (identical in A1 and B1: the two result files differ in no line)

87 bodies that stay have a box within 25 mm of a moved box at BP050: 70 harness bodies (section 5) and 17 others. Exact values for the 17:

| Body that stays | BP050 | BP000 | Remark |
|---|---|---|---|
| LFS-03 front plug rev A (1940) | INTERFERENCE: 8286.3 mm3 with the fixed profile 705, 3009.2 mm3 with the moving profile 706 | 1.400 | cover part, BP000 only |
| LFS-01-A quarter shell A, left rear (1934) | INTERFERENCE: 539.3 mm3 with lift box A body 1912, 507.0 mm3 with its lid 1917 | 1.000 | cover part, BP000 only |
| LFS-01-B quarter shell B, right rear (1933) | INTERFERENCE: 643.4 mm3 with lift box A body 1912, 396.5 mm3 with its lid 1917 | 1.000 | cover part, BP000 only |
| LFS-01-A quarter shell A, right front (1932) | 1.000 to the fixed profile | 1.000 | gap under 5, unchanged; cover part |
| LFS-01-B quarter shell B, left front (1935) | 1.000 to the fixed profile | 1.000 | gap under 5, unchanged; cover part |
| MEC-019 (revision F of the plate, the body of the study; rev G has the same holes and the same faces at the column) | 0.000, contact with the column foot, common volume 0.00; 0.389 to each screw in its hole H9 to H12, common volume 0.00 | the same on H3 to H6 | contact by design |
| OAMR2-ARCH-01 arch (283) | 0.750 to the heads of the rear screw pair (1964, 1965) | 0.750 | gap under 5, unchanged (section 4) |
| MEC-022 rev E (1835) | 2.750 to the same heads | 2.750 | gap under 5, unchanged |
| OAMR2-COV-01 cover (0) | 32.605 to the front screw pair | 34.750 | |
| Hex keys in the covers (2000, 2001) | 9.500 to the fixed profile | 9.500 | stored in the covers, so not on the robot at BP050 |
| Nord-Lock NL8 at H2 and H8 (1998, 1999) | 13.250 to the fixed profile | 13.250 | |
| Screws ISO 4762 M8 x 25 at H2 and H8 (1930, 1931) | 13.500 to the fixed profile | 13.500 | |
| Wire thread inserts at H2 and H8 (2063, 2064) | 20.326 | 20.326 | |

Every other body that stays (rigid) is more than 25 mm away from the moved set at BP050.

Interferences at BP050: three, all foot cover parts (LFS-03, LFS-01-A left rear, LFS-01-B right rear). Gaps under 5 mm at BP050: ARCH-01 0.75, MEC-022 2.75, the two front quarter shells 1.0 (all three the same as at BP000), and the contact of the column on the plate. No new gap under 5 mm appears.

Other facts of the move (boxes): the foremost point of the upper body (camera light housing ARM-012-1) goes from X 365.4 to X 415.4; the front panel module ends at X 430 (emergency stop in the front panel, X 429.5 by the maker model of issue 8). The centre of gravity of everything on the column moves 50 mm to the front: tipping and wheel loads are not part of this study (robotics engineer).

## 4. Head clearance of the four countersunk screws at H9 to H12

- The heads sit in the countersinks of the lower face, head face 0.75 mm above the lower face of the plate (Y 294.75 against Y 294.00), exactly as today in H3 to H6. Distance screw to plate in the new holes 0.389 mm all round, common volume 0.00.
- Rear pair H9, H11 (model X -2, Z +-20): the arch top sheet (Y 292..294) lies under them, 0.750 mm below the head face; MEC-022 2.750 mm below. The arch top has six holes dia 16 on a circle R 30 around (0, 0); the holes at (-15, +-25.98) reach under part of the two heads (hole edge 6.3 mm from the screw axis), so 9 % of the 17.5 square under each head is open down to MEC-022. Nothing stands up through these holes: no body other than the arch and MEC-022 is within 25 mm below the heads.
- Front pair H10, H12 (model X 222, Z +-20): nothing lies under the plate there. The arch top sheet ends at X 116.4 (MEC-022 at X 114), the plate runs on to X 260 inside the opening of the cover (opening of the cover top sheet X -94..264, Z -74..74, 4 mm around the plate). Nearest body to these heads: the edge of the cover opening, 32.6 mm away. The front pair of BP000 (H4, H6 at X 172) is in the same free overhang today.
- Consequence for the guide step (assembly engineer): the four screws are put in from below, and the rear pair is over the arch top once the plate is mounted. Moving the column therefore means: take the plate with the column off the arch (4 x M8 x 25 with Nord-Lock), move the column on the plate, fit the plate again. The four holes of the unused position stay empty.
- Observation, not a change: the drawing note 6 of rev E says a countersunk head sits flush or up to 0.2 mm below the face; the model has 0.75 mm. The screw body of the model has a head of dia 14.5 (its box is 14.5 x 35.0 x 14.5, `bp050_dist_A1.txt` lines 56 to 76) in a countersink dia 17.5, and it stands 0.389 mm clear of the plate all round, so it does not rest on the cone: 0.75 is the place of the body in the model, not the seat depth of a delivered screw. Head diameter and seat depth of the delivered screws: to confirm on the delivered unit. To settle by the CNC machining engineer in note 6 of rev F (the countersink size is the owner value and stays). Corrected 2026-12-21: this item named a head dia of 16.0 before; 16.0 is the diameter of the 90 deg countersink at the level of the head face (17.5 - 2 x 0.75), not the head.

## 5. Cables that end on the moved set (cable numbers of spec.py (project record) and cables45.py (project record))

Model evidence (`bp050_extra.txt`): the harness bodies whose box overlaps a moved body today carry these numbers, in A1 and in B1 alike; no other cable comes within 5 mm of the moved set at BP050.

| Cable | From (chassis) | To (on the moved set) | Bodies on the moved set |
|---|---|---|---|
| C07 | K2 terminal 4 | J-ARM-L in UPR-J01-F | 17 of 19 |
| C09 | Q19 breaker 13 A | J-ARM-R in UPR-J01-F | 16 of 34 |
| C16 (2 x 0.75 mm2, single wires) | Q20 breaker 5SY4110-7, 10 A | lift driver in lift box B | 3 of 18 |
| C19 | J-STOP-R | lid stop on the lift-top enclosure (safety circuit cable: route and length only) | 8 of 10 |
| C24 | J-LIFT on the control cartridge | lift controller in lift box B | 3 of 9 |
| C31 | Q13 breaker 6 A | screen switch in lift box A | 12 of 33 |
| C32 | Q12 breaker 6 A | USB hub in UPR-J01-R | 12 of 34 |
| C40 | computer | USB hub in UPR-J01-R | 10 of 21 (A1) |
| C45 | computer | arm L CAN | 11 of 19 (A1) |
| C46 | computer | arm R CAN | 11 of 19 (A1) |
| C53 | lift driver in lift box B | head light | 11 of 11: both ends on the moved set, no length change |

The connector envelopes J-ARM-L and J-ARM-R (bodies 3493 and 3494 in A1, in the harness node) sit in UPR-J01-F and ride with the column. From the cable list, without a body at the column in the model, to check as well: C27 (USB head camera, computer to head camera) and C49 (USB chest camera, no body). C56, C72, C75, C76 have both ends on the moved set.

Where the length changes: all ten cables from the chassis come up through the cable opening of the cover behind the plate (opening X -151..-112.5, Z -50..50 in the cover top sheet) and enter lift box A from below (floor of the box at Y 349; bodies 3342, 3363, 3388, 3401 in A1). Lift box A stands at X -110..-60 today and at X -60..-10 at BP050, so the entry point of every cable moves 50 mm to the front and the cables cross the rear 30 mm of the plate (plate edge X -90) between Y 304 and Y 349. Each of the ten cables needs up to 50 mm more free length between its last tie on the chassis and the lift box, or a second tie position; the path inside the lift boxes, the chain and the lift-top enclosure moves with the column and does not change. Length check: harness engineer.

## 6. Lift foot covers (LFS-01-A x 2, LFS-01-B x 2, LFS-02 x 4, LFS-03): BP000 only

- At BP050 the front plug LFS-03 and the two rear quarter shells cut the column and lift box A (section 3), so the cover set cannot be fitted. The two front quarter shells and the four seam caps would clear (1.0 mm to the column as today), but a half set is not a cover.
- Read from the boxes and the distances: the column opening of the shells reaches to about X 234.5 at the front and LFS-03 (box X 181.4..234.5) fills that front part at BP000; the rear shells leave room for lift box A at X -110..-60 only.
- Left open at BP050 (box of the cover set X -186.5..306.5, Z -96.5..96.5, Y 295..377.5): the plate MEC-019 with its bare upper face; the 4 screw heads M8 x 25 with the Nord-Lock washers at H1, H2, H7, H8; the empty bores of BP000: H3 and H5 (model X -52) stand open behind the column foot, blind on the arch top; H4 and H6 (X 172) are under the column foot and open downwards into the chassis; the 4 mm gap between the plate and the cover opening all round; the cable opening of the cover behind the plate (X -151..-112.5, Z +-50, 3836 mm2) with the ten cables rising about 54 mm (Y 295 to Y 349) in the open to lift box A; the front overhang of the plate. The two hex keys size 6 that are stored in the covers are not on the robot.
- Not designed here: a cover for BP050 (the owner decision keeps the covers BP000 only). Open point for the robotics engineer and the safety reader: finger access to the cable opening and to the gap at BP050.

## 7. Section data for the strength role (plate with twelve holes)

Net section table, weakest planes and the support facts: model_M1_notes.md (project record) section 2.4 and p46_plate_build.json (project record) (keys `sections`, `scan`, `holes`). Short form:
- Planes across the plate through a countersunk pair (X 38, 88, 262, 312 from C): net width 122.00 at the bores, 105.00 at the rims, area 1183.88 mm2, I 9652.4 mm4, W 1889.2 (lower face) and 1973.6 mm3 (upper face). X 88 and X 312 were full sections in rev E (1400 mm2, W 2333.3).
- Weakest plane across the plate: X 34 from C (cuts H1, H3, H5, H7), area 1182.06 mm2, W lower 1843.0 mm3: unchanged by rev F.
- Planes along the plate through a row of four countersunk holes (Y 50 and Y 90 from B): area 3283.88 -> 3067.75 mm2, W lower 5389.8 -> 4945.5 mm3.
- Support: clamped by H1, H2, H7, H8 (model X -60 and 60); arch top sheet under the plate from X -90 to X 116.4 only; plate end X 260. Column foot 240 x 60: X -60..180 at BP000, X -10..230 at BP050, so 113.6 mm of the foot stand in front of the arch top edge at BP050 (63.6 mm at BP000) and the front screw pair is 162 mm in front of the front clamp pair (112 mm at BP000).

Written by the role senior mechanical design engineer of the AI-assisted design team, 2026-12-20 18:20. No person has reviewed or signed this study.

Changed 2026-12-21 (words only, no value of the study measured again): state paragraph at the head; verdict, count of the cables to check (ten and two, as section 5 lists them; it read eleven); section 1, run line without paths; section 2, name of the controller board; section 3, arch and cover named without a revision; section 4, last item, head diameter of the screw body (14.5; it read 16.0).
Written by the role senior mechanical design engineer of the AI-assisted design team, 2026-12-21 04:07.

Changed 2026-12-22 (words only, no value of the study measured again; one look added): title, first paragraph, state paragraph and the plate row of the table in section 3 name the plate of the study as revision F and say what the plate and the cover are in package rev 4.6 issue 3 (rev G and R9); the state paragraph gives the look of 22 Dec 2026 at BP050 with the two changed bodies (boxes of the model, not solids)
Written by the role senior mechanical design engineer of the AI-assisted design team, 2026-12-22 03:46.
