# OpenAMRobot 2.0 rev24: spare parts list

Package rev 4.6, model rev24, 30 December 2026. Replaces the spare parts list of package rev 4.5.

State in package rev 4.6 issue 3: this list was written for package rev 4.4. It was checked line by line against the mechanical BOM, the change list and the parts of package rev 4.6 (decision A12 of the owner of the design of 21 December 2026); section 6c names what the check changed and how the rows that it left open were closed in this issue. For part numbers, revisions and quantities the mechanical BOM and the drawings of package rev 4.6 hold.

Based on: the mechanical BOM of package rev 4.4 (OAMR2-DOC-012, revision 4.4; not part of this package), the revision table of package rev 4.4 (not part of this package) and the decisions of the rev 4.4 round named in the rows (C24, C35, W1-19, W1-23, W1-24, W2-8, W2-20). Part numbers, revisions and fitted quantities are taken from these sources. Where a decision is newer than the BOM build that was read for this list, the row names the decision.

Status: document only. Spare quantities are proposals for one robot in the field. Adjust them after the first builds. No part of rev24 has been built or fitted. This list gives no price, no delivery time and no stock figure.

Rule for the two BOMs (decision C28): the mechanical BOM governs every mechanical item. The electrical BOM governs every electrical item: BOM 7.17-K v5.4 of the electrical lead and, where a row says so, the v5.6 proposal of the design team (design change 10 of the owner of the design); section 3 repeats the lines as the mechanical BOM of package rev 4.6 shows them (sheet "Electrical cross-check"). This list changes no circuit and no device.

Configurations: A1 Orin Base (standard build) and B1 Thor Base (reserved option, not bought). "all" means both.

## 1. Printed parts

### 1.1 Field spares

| Item | Part number and revision | Material and colour | Fitted per robot | Qty spare | Configuration | Where |
|---|---|---|---|---|---|---|
| Carrier (compute) | CAR-01 rev D | PETG orange | 1 | 1 | all | bay under the bridge, flat, 140 x 244 mm; two cross bars for the reComputer, one stop rim, two tie eyes |
| Clamp bar, Thor | STR-02 rev C | PETG orange | 2 (identical) | 1 | B1 | over the Thor on CAR-01 |
| Cable saddle | CS-01 rev C | PETG orange | 2 | 2 | all | BASE-01 holes at (X 272, Z 138) and (X 272, Z 175), holds cable C34 |
| Adapter holder | NAV-H01 rev D | PETG orange | 1 | 1 | all | bridge deck, left, under the NAV-003 adapter |
| BMS front cap | BMS-C01 rev C | PETG orange | 1 | 1 | all | BMS holder on the right battery tray |
| BMS clip with finger tab | BMS-C02 rev B | PETG orange | 2 | 2 | all | BMS holder on the right battery tray |
| Seam cap of the lift foot cover | LFS-02 rev A | PETG black | 4 | 2 | all | lift foot cover; pulled off by hand at every removal of the upper module |
| Rear lid of the lift-top enclosure (new in rev 4.4) | UPR-J01-LID-R rev B (45 mm wider on the right side; PRELIMINARY until printed and checked; not printed before the delivered hub is measured and agrees with the drawing, OP-17; a lid rev A does not fit the module rev B) | PETG black, printed solid (decision W1-19) | 1 | 1 | all | on the rear module, 4 x ISO 10642 M3 x 10 |
| Front lid of the lift-top enclosure (new in rev 4.4) | UPR-J01-LID-F rev A | PETG black, printed solid (decision W1-19) | 1 | 1 | all | on both modules, 4 x ISO 10642 M3 x 10; carries the second emergency stop |
| Duct cover (changed in rev 4.4 and again in rev 4.5: hood over the moving chain end) | UPR-J03-2 rev F | PETG black | 1 | 1 | all | snaps onto the duct UPR-J02, grip tab on the bend |

### 1.2 Printed parts that are exchanged on the bench only

These parts are named here with their revision because the replacement instructions send the reader to them. They are not carried as field spares.

| Item | Part number and revision | Fitted per robot | Why it is named |
|---|---|---|---|
| Lift-top enclosure, rear module (new in rev 4.4) | UPR-J01-R rev B (45 mm wider on the right side for the hub EX-1274HMV; PRELIMINARY until printed and checked; not printed before the delivered hub is measured and agrees with the drawing, OP-17). PRELIMINARY. Both arms stay without power until the limits of joint 2 (1 to 167 deg, 0 deg = arm hanging, positive outwards) and joint 1 (-80 to 188 deg, 0 deg = arm hanging, positive to the front and up) are confirmed in writing and set for both arms. Support both arms before their supply is taken off. Full text: guide step of the rear box. A robot that already has rev A with HSP-01 keeps both until its hub is changed | 1 | carries the heat-set inserts M3 x 5.7 of the lid, joint and collar screws; a turning insert means a new module (replacement instructions, section 0.6) |
| Lift-top enclosure, front module (new in rev 4.4) | UPR-J01-F rev A | 1 | carries 2 heat-set inserts M3 x 5.7 for the front lid |
| Chain bracket with duct (changed in rev 4.4) | UPR-J02 rev N | 1 | carries the moving end of the energy chain |
| Quarter shells and front plug of the lift foot cover | LFS-01-A rev C (2), LFS-01-B rev B (2), LFS-03 rev A (1) | 5 | taken off by hand at every removal of the upper module; print on demand |
| Plug seat of the lift lead (new in rev 4.6 issue 8) | LFS-04 rev A, PRELIMINARY until printed and checked | 1 | rear slot of the lift column, 1 x ISO 4762 M6 x 12 without washer, 1.0 Nm, dry (no thread locker, paint mark), and 1 T-slot nut M6 (length check: replacement instructions, section 26); print on demand |
| Lead bar of the lift lead (new in rev 4.6 issue 8) | LFS-05 rev A, PRELIMINARY until printed and checked | 1 | front slot of the lift column, 1 x ISO 4762 M6 x 12 without washer, 1.0 Nm, dry (no thread locker, paint mark), and 1 T-slot nut M6 (length check: replacement instructions, section 26); print on demand |
| Right battery tray with the BMS holder | BT-R rev G | 1 | tray and holder are one printed part |
| Left battery tray | BT-L rev C | 1 | |

Note 1: print spares only from the files of the revision named here (folder 02_Printed_parts of this package; the mechanical BOM, sheet "Printed parts", names the files).

Note 2: the foam strip under the band of each clamp bar (B1) is a consumable: 1 mm, self-adhesive, 20 mm wide, 0.5 m per robot, make open (BOM).

Note 3: the seat of the USB hub in the rear module is changed by decisions W1-22 and W1-23 (hub on an aluminium plate HSP-01 rev B on four polyamide standoffs). The plate, the standoffs and their screws are listed in section 2.2 (decision W1-24). They belong to the StarTech hub of the issues up to 7. The EXSYS hub of issue 8 is not fitted on this plate: see its row.

## 2. Fasteners, standoffs and inserts

### 2.1 Carried over and changed

| Item | Standard or type | Fitted per robot | Qty spare | Configuration | Where |
|---|---|---|---|---|---|
| Hex standoff M4 x 25, aluminium, male-female, thread 8 mm, across flats 7 | by dimension, make open | 4 | 2 | all | LiDAR plate LDR-04 on the tongue of ELB-01 |
| Heat-set insert M4 x 8.1 | ruthex RX-M4x8.1 or equal by dimension | 8 in the carrier, all from below (4 for the base screws, 4 for the clamp bars), 1 in each cable saddle | 10 | all | CAR-01, CS-01 |
| Screw ISO 7380-1 M4 x 10 | by standard | 4 carrier, 2 cable saddles, 3 riser duct RD-01, 4 rails R1 and R2 on TW-02, 1 in the rear module UPR-J01-R rev B | 5 | all | from below BASE-01; RD-01 to TW-01; TW-02 rivet nuts; rear module to MEC-004 under the USB hub (0.35 Nm, dry, no thread locker, paint mark at once) |
| Screw ISO 7380-1 M4 x 12 (issue 8; M4 x 10 at this place up to issue 7 is too short) | by standard | 4 | 2 | B1 | supply RSD-300B-24 to the deck rivet nuts of ELB-01; 1.2 Nm, not 2.0 Nm; dry (no thread locker, paint mark) |
| Screw ISO 4762 M3 x 8 | by standard | 4 | 4 | A1 | reComputer to CAR-01, from below into the nuts of the unit |
| Screw ISO 7380-1 M4 x 20 | by standard | 4 | 2 | B1 | clamp bars STR-02 into the carrier inserts |
| Washer ISO 7089 - 4 | by standard | 4 under the HS100 screws, 3 at PT-01; B1: 4 more under the base of the RSD-300B-24 | 4 | all | HSB-01, PT-01, deck rivet nut heads |
| Screw ISO 7380-1 M4 x 8 | by standard | 4 | 4 | all | LiDAR plate on the standoffs |
| Screw ISO 10642 M4 x 12, countersunk | by standard | 2 at the holder NAV-H01 (decision C24), 3 at PT-01 | 3 | all | holder NAV-H01 into the deck rivet nuts; PT-01 to TW-01 |
| Screw ISO 4762 M5 x 12 | by standard | 6 at the bridge feet, 4 at the TW-02 rear wall, 2 into MEC-004 | 4 | all | feet of the bridge ELB-01; cartridge TW-02 to TW-01; rear module and chain bracket UPR-J02 to MEC-004 (0.75 Nm, dry, no thread locker, paint mark at once; checks of the one at the chain bracket: replacement instructions, section 0.6, item 7) |
| Screw ISO 7045 M2.5 x 5 | by standard | 4 | 4 | all | LiDAR on plate LDR-04, from below (decisions C35 and C36: replaces M2.5 x 6 of the earlier packages) |
| Screw ISO 4762 M8 x 25, 8.8 zinc | by standard | 4 | 2 | all | lift base joint |
| Nord-Lock NL8 washer pair | Nord-Lock NL8 | 4 | 4 | all | lift base joint; replace a pair when the cams are worn |
| Screw ISO 4762 M6 x 16 with spring lock washer DIN 7980 - 6 and washer ISO 7089 - 6 | by standard | 16 (4 per castor) | 4 | all | castors, from below |
| Thumb screw M4, captive | type open (BOM) | 2 | 2 | all | cartridge ELP-R |
| Hex key 6 mm, ISO 2936 | by standard | 2 | 1 | all | stored in the shells LFS-01-A of the lift foot cover |

### 2.2 New in rev 4.4

| Item | Standard or type | Fitted per robot | Qty spare | Configuration | Where |
|---|---|---|---|---|---|
| Screw DIN 967 M8 x 25 | by standard | 4 | 2 | all | cover to the rivet nuts M8 of the arch top; undone at every "cover off" |
| Screw DIN 967 M4 x 12 | by standard | per panel (front panel, rear panel): 3 from below, 2 from above | 4 | all | front and rear panel to the base edge and to the upper tabs of the corner supports |
| Screw DIN 967 M4 x 14 with washer ISO 7093-1 - 4 | by standard | 4 (2 from below per panel, at Z +/-180) | 2 | all | through the panel shelf and the base into the support feet |
| Screw ISO 10642 M3 x 10, countersunk | by standard | 8 (4 per lid) | 8 | all | lids UPR-J01-LID-R and UPR-J01-LID-F into heat-set inserts |
| Heat-set insert M3 x 5.7 | ruthex RX-M3x5.7 or equal by dimension | lift-top enclosure: 13 (11 in UPR-J01-R, 2 in UPR-J01-F; decision W1-24) | 4 | all | set on the bench only, before any assembly |
| Screw ISO 4762 M3 x 10 | by standard | 5 (3 module joint, 2 duct collar) | 2 | all | lift-top enclosure |
| Screw ISO 4762 M4 x 16 | by standard | 3 (4 on a robot with the rear module UPR-J01-R rev A) | 2 (proposal) | all | modules UPR-J01-R and UPR-J01-F to MEC-004; 0.35 Nm, dry, no thread locker, paint mark at once |
| Screw ISO 10642 M3 x 12 with washer ISO 7089 - 3 and lock nut ISO 10511 M3 (issue 8) | by standard | 2 | 2 (proposal) | all | USB hub EXSYS EX-1274HMV to the right wall of UPR-J01-R rev B; 0.2 Nm above the running torque of the lock nut, no thread locker (row "USB hub" in section 3) |
| Screw ISO 7380-1 M4 x 12 with washer ISO 7089 - 4 | by standard | 4 | 4 | all | regeneration resistor HS100 into the rivet nuts of HSB-01 |
| Screw ISO 7380-1 M3 x 10 with washer ISO 7089 - 3 and nut ISO 10511 M3 | by standard | 3 | 1 | all | bracket HSB-01 to the right rear support |
| Nut ISO 10511 M6 with washer ISO 7089 - 6 | by standard | 4 | 4 | all | fuse holder F0 on the studs of PT-01; undone at every PT-01 removal |
| Nut ISO 10511 M5 with washer ISO 7089 - 5 | by standard | 2 | 2 | all | negative stud bar on the studs of PT-01; undone at every PT-01 removal |
| Nut ISO 4032 M4 | by standard | 3 | 3 | all | loose nuts of the PT-01 screws under the TW-01 flange |
| Nut ISO 4032 M5 with washer ISO 7089 - 5 | by standard | 4 | 2 | all | cartridge TW-02 to the TW-01 rear flanges |
| Edge strip for the cable window of TW-02 rev K | Panduit GEE55N-C | 2 U pieces, cut 75 mm and 86 mm | 0.2 m | all | lower and upper passage of the window; none where rail R2 crosses |
| Hub plate (decision W1-24) | HSP-01 rev B, aluminium EN AW-5754 2.0 mm (EN AW-6061 permitted), 158.5 x 64.0, powder coated | 1 | 0 | all | rear module of the lift-top enclosure, between the USB hub and the right wall, only on a robot with the rear module rev A and the StarTech hub of the issues up to 7; not a field spare and not made any more: a robot that has it keeps it until its hub is changed; no supply is connected while it is fitted without the written release of the design team (first power-on paper, check 3.9, hold point 3-A) |
| Hex standoff M3 x 12, polyamide PA 6.6, female-female, 6 across flats (decision W1-24) | maker and part number open (procurement, mechanical design owner) | 4 | 4 per hub exchange (recommendation of the designer: new standoffs at every hub exchange) | all | only on a robot with the rear module UPR-J01-R rev A and the StarTech hub of the issues up to 7: between the hub plate and the right wall of the rear module |
| Screw ISO 7380-2 M3 x 8, black, with collar (decision W1-24) | by standard; black to confirm at purchase | 4 | 4 | all | only on a robot with the rear module UPR-J01-R rev A and the StarTech hub of the issues up to 7: from outside through the right wall of UPR-J01-R into the standoffs |
| Screw ISO 10642 M3 x 6 (decision W1-24) | by standard | 8 (4 plate to standoffs, 4 plate to hub) | 4 | all | only on a robot with the rear module UPR-J01-R rev A and the StarTech hub of the issues up to 7: hub plate; the 4 hub screws are on HOLD: thread and length to confirm on the delivered hub |

Rivet nuts are not field spares. They are set by the sheet shop before coating (GESIPA, one series: M4 1433711, M5 1433712, M6 1433713, M8 1433714). A rivet nut that turns in the sheet goes back to the sheet shop.

## 3. Electrical parts, with the lines of the electrical BOM as the mechanical BOM repeats them

Types and values are for the electrical lead to confirm. A device of the stop circuit is exchanged only by the same order code. Order through the electrical BOM, not twice.

> HOLD: no SB50 plug is bought or fitted from this paper before one colour set is confirmed. The list of the electrical lead of 29 Dec 2026 uses another set (charging red, left arm blue, right arm grey). Housings of one colour mate: with mixed sets the charger plug fits an arm connector.

| Item | Type and number | Fitted per robot | Qty spare | Configuration | Where |
|---|---|---|---|---|---|
| Emergency stop | Schneider XB4BS8444 with collar ZB4BZ009, line SAF-001 | 2 | 1 | all | front panel; front lid UPR-J01-LID-F of the lift-top enclosure |
| RESET push button | Schneider XB4BA31 with collar ZB4BZ009 and ZBE101, line SAF-005 | 1 | 0 | all | front panel |
| Safety relay | Pilz PNOZ s3 750103, line PNOZ | 1 | 0 | all | rail R2 of the cartridge TW-02 |
| Contactor K1, K2 | ABB AF26-30-00-11, order code 1SBL237001R1100, line K1K2-AF | 2 | 1 | all | rail R1 of the cartridge TW-02 |
| Front auxiliary block, 1 NC | ABB CA4-01, 1SBN010110R1001 | 2 (one on K1, one on K2) | 1 | all | on K1 and K2 |
| Front auxiliary block, 1 NO | ABB CA4-10, 1SBN010110R1010 | 3 (1 on K1, 2 on K2) | 1 | all | on K1 and K2 |
| Main fuse F0, Class T 110 A | Blue Sea Systems 5112, line PWR-003 (BUY NOW in the electrical BOM of this package) | 1 | 1 | all | holder Blue Sea Systems 5007100 (line PWR-003-H) on PT-01 |
| Negative stud bar | Blue Sea Systems 2127, line PWR-017 | 1 | 0 | all | on PT-01, on two M5 studs |
| Fuse of the PNOZ feed, 0.5 A fast 5x20 | fuse-link Eaton Bussmann S501-500-R (32 V DC), line PNOZ-FF (HOLD in the electrical BOM of this package: question Q8-05) | 1 | 2 | all | fuse terminal -F12 Phoenix Contact UK 5-HESI 3004100 on rail R2 |
| Regeneration resistor | ARCOL HS100 5R0 F, line PWR-010; ordered with its two leads fitted by the supplier or a contract shop (decision A2 of the owner of the design of 21 December 2026); a service spare is ordered the same way, its two lead joints are never made by our assemblers or in service | 1 | 0 | all | bracket HSB-01 rev C, right rear pocket |
| Heat sink compound for the resistor seat | Fischer Elektronik WLPF 07 20, 10 ml, line HSC-01 (BOM v5.8 of the electrical lead, item A-24); one syringe serves all robots | 1 pack | not decided | all | bare seat 69 x 51 of HSB-01 (decision W2-20) |
| Screen supply | Getac GAD6X4, line PWR-008 (option, only for a robot with the tablet set) | 1 | 0 | all | front module UPR-J01-F |
| USB hub, 4 ports (issue 8) | EXSYS EX-1274HMV, 2 x USB-C and 2 x USB-A, supply 7 to 48 V DC at its terminal block, line CMP-009 | 1 | 0 | all | rear module UPR-J01-R; fixing: the hub hangs upside down on the right wall of the rear module by the two flanges of its own case (holes 122.6 mm apart in the maker model): 2 x ISO 10642 M3 x 12 from outside through the wall, inside on each flange a washer ISO 7089 - 3 and a nut ISO 10511 M3, held from above with a spanner 5.5 mm. Hold the nut and turn the screw. Before the head touches the wall, read the running torque of the lock nut on the torque screwdriver, then tighten to 0.2 Nm above this reading and write both readings into the build record. No thread locker. At least one full thread of the screw must stand out of the nut. If the reading goes above 0.5 Nm: stop and report. Because the hub is upside down, the marking of its supply terminal reads inverted: polarity by the marking of the maker, not by the position |
| Breakers Siemens 5SY4 | 3 x 5SY4106-7, 2 x 5SY4110-7 (-Q14, and -Q20 of the lift, always together with cable C16 at 2 x 0.75 mm2), 2 x 5SY4113-7, 2 x 5SY4132-7 (one of them the charge breaker -Q17, design change 4), 1 x 5SY4125-7 (line MCB-Z3); not a wear part | 10 | 0 | all | breaker rail in the front bay (-Q11 to -Q15) and rail of the bracket XB-01 (-Q19, -Q20, -Q17, -Q16, -Q18); replace only after a fault is found |
| Charge connector Anderson SB50, grey | line PWR-019 (HOLD in the electrical BOM v5.4: key and colour to confirm by the electrical lead); housing and contacts from the electrical BOM | 1 | 1 housing, 2 contacts | all | charge inlet in the rear panel insert, charger lead |
| Cover of the charge inlet | Anderson Power 134G1, red, line PWR-019-CV | 1 | 0 | all | charge inlet in the rear panel |
| Holder of an arm plug | Trailer Vision TVA-201426-50, line R-PWR-RH | 2 | 0 | all | at the lift; place: proposal of the design team, one on each side face of the lower lift profile, X 110 to 180 and Y 600 to 676, with 60 mm free below and above for the plug. The hole pattern of the holder is to confirm by Trailer Vision: no hole is made and no holder is fitted before that |
| USB-A plug or adapter, angled 90 degrees, for cable C42 | part number and angle direction after the check on the unit (BOM) | 1 | 1 | A1 | back face of the reComputer |
| Cable ties 3.6 x 200 | PA66 black, UV-stable | | 25 | all | deck slot pairs of ELB-01 |
| Cable ties 2.5 x 100 | PA66 black, UV-stable | | 25 | all | tie eyes E1, E2, cable saddles; 2 ties hold the NAV-003 adapter |
| Grommet edge strip for 1.2 mm sheet | U profile, make open (BOM) | about 1.4 m | 1 m | all | deck side slots, deck cable opening, U-cut window, rear flange edge of ELB-01, bridge front legs, top of the ZB-01 web |
| Power distribution block (new in rev 4.6, design change 1) | Weidmueller WPD 230 2X50/2X50 BN (2502610000), line DIST-FEED | 1 | not decided | all | 35 mm DIN rail on the bracket XB-01 |
| Pin busbar of the breaker row (new in rev 4.6, design change 1) | Siemens 5ST3730, cut into its pieces, line MCB-BUS of the electrical BOM v5.6 proposal; the feed terminal 5ST3768 of that line stays with the line as in issue 7; the electrical lead drops it in his papers of 29 December 2026, so no spare is bought | 1 | not decided | all | breaker row in the front bay |
| CAN board (rev 4.6, design change 3; board changed in issue 7) | KamamiLabs KAmod CAN TJA1051, kamami.pl reference 1202965 (PRELIMINARY; one line of the package BOM, flagged for the BOM of the electrical lead) | 4 (3 on the control cartridge ELP-R, 1 in lift box A MEC-024-A) | not decided | all | CAN1, CAN3 base end and CAN2 to the BMS on the control cartridge, CAN3 lift end in lift box A; each board on a printed CAN board carrier (PRELIMINARY) |
| Lift controller (rev 4.6, design change 2) | NUCLEO-G491RE, line CTL-017 | 1 | not decided | all | lift box B |
| Screw shield of the lift controller (rev 4.6, solderless decision; type of issue 8) | DFRobot DFR0060, one panel broken into two halves, line CTL-017-PSH | 1 | not decided | all | lift box B |
| Lever connectors of the lift lead | WAGO 221-412 (motor wires) and WAGO 221-413 (Hall wires) | 2 + 2 | not decided | all | floor of lift box B |
| Lead to the lift plug | Molex 215328-2083, 0.6 m, 8 positions, eight black wires; fit on the plug of the delivered lift to check first | 1 | not decided | all | from the lift foot into lift box B; HOLD on the lift plug: assembly guide, step for the lift base plate |
| Distribution blocks of lift box B (rev 4.6, solderless decision) | Phoenix Contact PTFIX 6X1,5, lines CTL-017-TB-BK, CTL-017-TB-RD and CTL-017-TB-GY | 5 | not decided | all | lift box B |
| Relay interface module of the status Y32 (rev 4.6, solderless decision) | Finder 38.91.7.024.9024, line H723-SENSE, with 2 separator plates Finder 093.01 (line H723-SENSE-SEP) | 1 | not decided | all | rail R2 of the cartridge TW-02 |
| Disconnect terminal blocks of the PA3 divider (rev 4.6, solderless decision) | Phoenix Contact PT 2,5-TG 3210185 (line H723-PTTG) with component plugs P-CO 3036796 (line H723-PCO) and one end cover D-PT 2,5-MT 3211003 (line H723-PTTG-EC) | 3 blocks, 3 plugs, 1 end cover | not decided | all | breaker rail in the front bay |
| 3.3 V supply of the sonar sensors (rev 4.6, solderless decision) | Mean Well DDR-15G-3.3, line PWR-032 | 1 | not decided | all | breaker rail in the front bay |

Riser connectors: the riser connection is not defined (OPEN, owner: electrical lead; open points register OP-89; assembly guide steps 36 and 50). The model shows two envelopes, R-PWR and R-SIG, both with the type open. The service documents up to rev 4.3 named three riser connectors (R-PWR-L red, R-PWR-R blue, type SB50, and R-SIG) and this list carried one red and one blue SB50 housing as spares. Number and type: to confirm by the electrical lead (open point). No spare housing is listed until then.

Regeneration resistor HS100: hold point. The assembly guide fits the bracket HSB-01 only. The resistor is fitted when the electrical lead has released the resistor. Heat sink compound: Fischer Elektronik WLPF 07 20, 10 ml.

The cover Blue Sea Systems 2719 of the negative stud bar is not fitted in rev 4.4 (decision W2-8). Do not order it before the open point on the touch protection of the studs is decided.

Architecture E: the branches are protected by Siemens 5SY4 breakers; the only fuses are the main fuse F0 and the PNOZ feed fuse (to confirm by the electrical lead, OP-147).

## 4. Purchased units

Their spares follow the supplier terms. The numbers are those of the BOM.

| Item | Type and number | Fitted per robot | Qty spare | Configuration | Remark |
|---|---|---|---|---|---|
| Castor | Blickle LPA-VSTH 35K, article 603175 | 4 | 1 | all | wheel 35 mm, total height 52 mm, plate 60 x 60 |
| Hub motor | ZLTECH ZLLG80ASM250-L-B2, line DRV-001 | 2 | 0 | all | comes with its axle nuts M14 x 1.5 with flange, 21 AF, and axle washers with D-hole |
| Motor driver | ZLTECH ZLAC8015D, line DRV-002 | 1 | 0 | all | |
| Brake supply | Mean Well SD-50B-24, line PWR-BRK-A | 1 | 0 | all | |
| BMS | Daly DL-R10K-FTJ, line PWR-002 | 1 | 0 | all | order through the electrical BOM |
| Lift column | DOLD Hexalift BS-HM240G350530-OFF24, stroke 350 | 1 | 0 | all | on request; order code ending -OFF24, without tabs |
| Energy chain | igus 1500.068.075.0, 24 links | 1 | 0 | all | the chain width is not decided (open point OP-41); do not stock before it is decided |
| LiDAR | SLAMTEC RPLIDAR S3, line NAV-001 | 1 | 0 | all | |
| LiDAR USB-UART adapter | line NAV-003 | 1 | 0 | all | |
| Computer, standard build | Seeed reComputer Robotics J4011 with Jetson Orin NX 8 GB (order code 114110309) | 1 | 0 | A1 | on hold in the state of purchasing (component list prepared by the electrical lead, 20 Dec) |
| Charger | Daly 500GB2420, smart charger 500 W, 8S, 27.6 V, 20 A; AC lead 1.5 m, DC lead 1.2 m, 12 AWG, bare end (component list of the electrical lead, Daly data; electrical BOM v5.6 proposal, line PWR-005, item 1.08; the cell of v5.4 adds SKU G11-603-102546; the earlier lists named SKU G11-602-102544). How the delivered unit is set to 27.6 V: to confirm on the delivered unit | 1 | 0 | all | external |

Not listed: battery packs, arms, cameras, the Jetson AGX Thor and the RSD-300B-24 (both reserved, not bought).

## 5. Not field spares

1. Sheet metal parts, among them the parts changed or new in rev 4.4: TW-02 rev K (rear wall with deck), HSB-01 rev C (resistor bracket). They are made to drawing by the sheet shop. The hub plate HSP-01 is not made any more (see its row in section 2.2).
2. PT-01 rev E (insulating plate, FR4 4 mm): made to drawing. It carries the studs of F0 and of the negative stud bar, locked on the bench.
3. Rivet nuts (section 2).
4. The battery trays and the modules of the lift-top enclosure (section 1.2).

## 6c. Check of this list in package rev 4.6 issue 2

By decision A12 of the owner of the design of 21 December 2026 the list was read line by line against the mechanical BOM (as it stood in issue 1 of package rev 4.6), the change list and the parts of this issue. Every part number that sections 1, 2 and 5 name with a revision carries the revision of the change list of package rev 4.6. What the check changed:

1. Head and section 3: the electrical BOM is v5.4 of the electrical lead with the v5.6 proposal of the design team.
2. Main fuse F0: READY in the electrical BOM. Fuse of the PNOZ feed: fuse-link and fuse terminal named. Screen supply and charge connector: their HOLD in the electrical BOM is named.
3. Regeneration resistor PWR-010: its two leads are fitted by the supplier or a contract shop, also on a service spare (decision A2 of the owner of the design of 21 December 2026).
4. Breakers: 10 positions with the 5SY4125-7 of line MCB-Z3; one 5SY4132-7 is the charge breaker -Q17.
5. New rows for the parts of rev 4.6: power distribution block (WPD 230 since issue 8), pin busbar, CAN boards, lift controller NUCLEO-G491RE, proto screw shield, distribution blocks of lift box B, relay interface module, disconnect terminal blocks of the PA3 divider, 3.3 V supply. Their spare quantities are not decided: fleet quantities wait for the bench gates.
6. Brake supply: line PWR-BRK-A. Computer: on hold in the state of purchasing. Charger: type and SKU of the electrical BOM.
7. Note 1 of section 1, section 6 item 2 and section 7 item 1: worded for this package.

Not rows of this list: the DC bus bars Blue Sea Systems 2301 and 2304 of package rev 4.5 issue 3 are not used in package rev 4.6. A made part with the state HOLD or PRELIMINARY (release notes, change list) is not made as a spare.

Section 2, column "Fitted per robot": it counts the pieces at the places of the column "Where"; the total of a standard part per robot is in the mechanical BOM, sheet "Fasteners". Second pass (21 December 2026) against the mechanical BOM workbook of this issue: no row of this list changed; the rows of section 3 that the check changed or added carry the lines, types and quantities of the BOM. Left open: the charger carries the SKU of the BOM (G11-603-102546), and the SKU and the 27.6 V setting are to confirm by the electrical lead; the row "Screw ISO 7380-1 M4 x 10" counts 4 pieces for the rails R1 and R2, 2 each as the BOM says, and the BOM row of these rails gives 4 as the count of the design note and 6 (A1) and 6 (B1) pieces in the model and does not name the place of the further pieces (open with the BOM author). Issue 3 (22 December 2026), the two rows that the second pass left open: the charger is Daly 500GB2420, 8S, 27.6 V, 20 A, AC lead 1.5 m, DC lead 1.2 m, 12 AWG, bare end, as the component list of the electrical lead names it (Daly data, 4 pieces; electrical BOM v5.6 proposal, line PWR-005, item 1.08; state: "component list prepared by the electrical lead, 20 Dec"); the cell of v5.4 of that line adds SKU G11-603-102546, which the component list does not name; how the delivered unit is set to 27.6 V (by the maker or in the app) is to confirm on the delivered unit; the row "Screw ISO 7380-1 M4 x 10" stays at 4 pieces for the rails R1 and R2: the model carries 2 at rail R1 and 2 at rail R2 of the cartridge TW-02, and the 2 further pieces of the BOM row are the screws of the DIN rail of -X1 on the bracket XB-01 (the same in A1 and B1), a place that this row does not list. The BOM total of this screw is 24 (A1) and 28 (B1) per robot; it holds the places of the brackets XB-01 and QB-01, which this row does not list.


## 6b. Changes against the list of package rev 4.5

Design changes of the owner of the design of 20 December 2026 for package rev 4.6 and his solderless decision, as far as they touch this list. The rows of the sections above were not written again; for part numbers and quantities the mechanical BOM, the electrical BOM v5.6 (proposal of the design team) and the procurement list of package rev 4.6 hold. Each line ends with its status word.

Package rev 4.6 issue 8 replaces in this list: the distribution block and its rail (WPD 230 on 152 mm of rail, with the breakers -Q19, -Q20, -Q17, -Q16 and -Q18 beside it on XB-01), the screw shield of lift box B (DFR0060, shield retainer on three posts) and the size of -Q20 (10 A); where a line below says otherwise it is a record of issue 7.

- Power distribution (design change 1): Power distribution block Weidmueller WPD 230 2X50/2X50 BN (2502610000) on a 35 mm DIN rail; pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row (accepted by the owner as a known risk at 24 V DC, up to 63 A). Main fuse F0: Blue Sea 5112 (110 A, Class T) in the holder 5007100, before -QS1. The DC bus bars Blue Sea Systems 2301 and 2304 of package rev 4.5 issue 3 are not used. XB-01 (rev D in this issue; rev C when decision K46-5 was taken) carries a perforated DIN rail 35 x 7.5, 152 mm long, with the WPD 230 (rail length and block of issue 8, round of the electrical lead of 29 December 2026); its four M4 rivet nuts move to whole millimetres; outline, bends, cheeks and the fixing to ZB-01 stay; XB-01 is not load-bearing (decision K46-5). The rows of the harness that follow this change are built only after written confirmation by the electrical lead (decision K46-2). The feed terminal 5ST3768 has no place in the model: it needs 16.8 mm and 15.0 mm are free above the breakers. Nothing is moved in this release: the cables C61 and C64 land on the feed terminal 5ST3768 as drawn, and no connection, contact assignment or logic of the safety circuit is changed. The proposal (feed of the pin busbar through the line terminal of the first breaker, 5ST3768 dropped) is a question to the electrical lead; if he accepts it, the landing point of C61 and C64 moves to the line terminal of the first breaker in a later release, and he says with his answer whether that is a change of a connection of the circuit (decision A15 of the owner of the design of 21 December 2026; decision A8 of the owner of the design of 22 December 2026; open points register). Status: Prototype candidate.
- Lift controller (design change 2): NUCLEO-G491RE in every document and list (same Nucleo-64 footprint as the board named before); the firmware port is an analysis of the firmware engineer, no firmware was changed. Status: Implemented change.
- CAN (design change 3): Four CAN boards per robot, KamamiLabs KAmod CAN TJA1051 (board changed in issue 7 by the electrical lead, approved by the owner of the design): CAN1, CAN3 base end and CAN2 to the BMS on the control cartridge ELP-R, CAN3 lift end in lift box A MEC-024-A; each board on a printed CAN board carrier CBC-01 (PRELIMINARY: not printed before the delivered board is measured, OP-502). Supply and SLNT level of the boards are to confirm by the electrical lead. Status: Prototype candidate.
- Lift base plate (design change 7): MEC-019 rev G carries both lift column positions: BP000 (holes H3 to H6) and BP050 (holes H9 to H12, dia 9.0 through, countersink 90 deg to dia 17.5 on the lower face; the coordinates are in the hole table of the plate drawing). Design change 7 added the holes H9 to H12 with rev F (decisions K46-1, K46-8); from issue 3 on the plate is MEC-019 rev G, 374 x 140 x 10 mm: it replaces rev F and is 24 mm longer at the rear (decision A1 of the owner of the design of 21 December 2026), material, thickness and hole patterns unchanged, every hole restated from the datums. Revision F (350 x 140 x 10 with H9 to H12) was drawn in package rev 4.6 issues 1 and 2, was on hold in issue 2, was not sent to a maker and was never made. A plate made to rev E cannot be reworked to rev G: rev G is a new part. The assembly guide has a step for moving the column; the lift foot covers stay BP000 only. The strength check of the plate with the column at BP000 and at BP050 by the structural engineer passes with safety factor 1.5 (13_Calculations/MEC-019_lift_base_plate_BP050_strength.md; decision K46-8). The nine cables with a body that run onto the column carry 50 mm more cut length for BP050. Status: Implemented change.
- Electrical BOM (design change 10): The design team is the only writer of the electrical BOM (v5.6, a proposal); the electrical lead sends measurements and corrections. Fleet quantities: NUCLEO-H723ZG 5 and NUCLEO-G491RE 5 (4 robots and 1 spare each). State of purchasing (component list prepared by the electrical lead, 20 Dec): the prototype set of the solderless decision, the controller boards, the shields, the IMU boards and the bench parts stand on that list; the procurement list and the BOM follow it, and no line says that a part was bought. The Jetson reComputer J4011 is on hold. Purchasing is handled by the owner of the design; the Jetson stays on hold (addition 5 of the owner of the design of 22 December 2026, from statements of the electrical lead of 21 and 22 December 2026). Status: Implemented change.
- Option B bench robot (design change 11): Lead-acid battery and ZBLD drives: two DC breakers Siemens 5SY4110-7 (C10), one per drive, so that each drive can be cut on its own; they move to robots 1 and 2 later. On the ZBLD drives FWD/REV to COM means run, so there are no pull-downs there. Written into the Option B wiring. State of rev 4.6 issue 3 (addition 3 of the owner of the design of 22 December 2026): The per-drive DC cut-off (2 x Siemens 5SY4110-7) is not fitted yet (statement of the electrical lead of 21 and 22 December 2026): no powered base motion before it is fitted and tested. Status: Prototype candidate.
- Solderless rule (solderless decision of 20 Dec 2026): We do not solder in assembly or service. Where a part has no solderless option, it is bought pre-terminated or soldered by the supplier or a contract shop, never by our assemblers. The proto area of any shield is never used: wires go to screw terminals instead of solder pads. The solder audit lists every BOM line and drawing item that needs soldering, a custom PCB, a solder-cup connector, an unsecured board or a jumper. Status: Implemented change.
- Harness and loose parts (solderless decision of 20 Dec 2026): CTL-016-01 to 08: cable-to-cable pairs with screw termination in the place of the PCB headers (part numbers, mating parts, coding, flange and current rating as far as the replacement list could verify them). J-ARM: factory-terminated XT30(2+2) leads; Jetson XT30 lead as supplied. UI-SW Pololu 2812: the maker sells the bare board only, so the terminals are soldered by a contract shop or a ready module is bench-tested. SNS-002 MaxBotix MB1240: factory cable option (ordering code to confirm with the maker) or supplier soldering. PWR-010 braking resistor: the ARCOL HS100 5R F stays; its two lead joints are made by the supplier or a contract shop, never by our assemblers, and the bracket HSB-01 stays as released (decision A2 of the owner of the design of 21 December 2026; the ARCOL HS100F 5R F M372 with a body of 140.0 mm is not adopted: decision K46-11). MIKROE-191 and SparkFun COM-21337 were identified and are not part of the design. No replacement is a drop-in until its data sheet says so. Status: Prototype candidate.

A spare module of these changes is exchanged without soldering. Which of the new parts are stocked as spares is not decided: fleet quantities wait for the bench gates.


## 6. Changes against the list of package rev 4.3

1. Header, sources and revisions carried to package rev 4.4.
2. State of package rev 4.4, kept as history: carrier CAR-01 is rev D, the right battery tray BT-R is rev F, the seam cap LFS-02 rev A is black, BASE-01 is R11. The revisions of this package are in the tables above and in the revision table.
3. The holder NAV-H01 is fixed with 2 x ISO 10642 M4 x 12 (decision C24). The LiDAR screws are ISO 7045 M2.5 x 5 (decision C35).
4. New rows for the parts of rev 4.4: lids, modules, duct and duct cover of the lift-top enclosure, lid screws, inserts M3 x 5.7, hub plate with standoffs and screws, emergency stop, screen supply, USB hub, regeneration resistor with its screws, bracket HSB-01, contactors with their front blocks, safety relay, main fuse number, negative stud bar, edge strip of the TW-02 window, cover screws, panel screws.
5. Riser connectors: the red and the blue SB50 housing of the earlier list are taken out. The model shows two envelopes, R-PWR and R-SIG, with the type open, and the assembly guide leaves the riser connection open (open points register OP-89); what the earlier documents said is kept in the note under the table of section 3 and in the open point for the electrical lead. The grey SB50 of the charge inlet stays.
6. No person is named. Roles only.
7. Note under the table of section 3: the statement on the breakers and the fuses of Architecture E is to confirm by the electrical lead (open points register OP-147).

## 7. Not verified

1. Fitted quantities are those of the BOM build of 17 Dec 2026 that was read for this list. The order totals are in the BOM of package rev 4.4. Package rev 4.6 issue 2: the rows were read against the mechanical BOM of package rev 4.6 (section 6c).
2. No spare was test fitted.
3. The M3 x 8 length for the reComputer depends on the penetration check QA-M-34.
4. The rows of the hub seat follow decision W1-24. Open there: maker and part number of the standoff, ISO 7380-2 M3 x 8 in black, and the hub screws (HOLD: thread and length to confirm on the delivered hub).
5. The numbers of the electrical BOM were read from the mechanical BOM, not from the workbook of the electrical lead.

## History (superseded, for reference only)
- Withdrawn in package rev 4.1: the configurations A2 and B2 with two DDR-480B-24 arm supplies, and with them the spares CAR-02, CAR-03, the rail stubs, the keepers DDR-K01, the straps STR-01 and STR-03, the tray RSD-T01 and their screws and inserts, because the supply may only stand upright on a rail and the bay is too low for that.
