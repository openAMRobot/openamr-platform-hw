## What this page is
A record. The first edition of this book (rev 4.6 issue 6, 27 December 2026) was reviewed by three boards of AI review roles that did not write it (no person has reviewed it), against the package papers, the wire list A1 and the electrical BOM 7.17-K v5.5.2: (a) electronics, firmware, EMC and grounding; (b) cable harness, hardware integration, production, manufacturing technology, procurement, test and service; (c) system architect, technical lead, product owner, functional safety, quality assurance. They raised 74 findings, 6 of them blockers. The boards have not reviewed the present edition. What they asked for is kept in it; what changed since then stands at the end of this page.
## Blockers of the first edition and what was done
- Charge inlet: the warning of the electrical lead of 24 December 2026 (OP-449) stands on the cards of -Q17, the SB50 inlet and -QS1, with OP-227 and OP-481.
- K2 auxiliary contacts: the wire list names both CA4-10 blocks of K2 the same way (NO x3 / x4). The cards of K1 and K2 and the connector table carry "do not wire C69, C78, C92, C94 from this table; the electrical lead designates the blocks". The circuit is not changed.
- Grounding, 0 V and shields: chapter with the ten open decisions of the bonding paper and the recommendation of its AI review role, marked as not decided.
- Terminations: the connector tables show the wire list column "Terminals / ferrules" for every cable end.
- J-PWR-L: added as part E217 (no body in the model).
- Review chapter added.
## Major findings and what was done
- PNOZ supply: both states printed without a choice (schematic v2 with F13 PNOZ-OV; input of the electrical lead with PNOZ-CF 6 A gG and no PNOZ-OV), OP-478.
- Safety circuit column of the wire list carried into the tables; one page lists the stop chain rows exactly as the wire list gives them, "shown only".
- RESET: C39 marked "not in schematic v2, the electrical lead decides".
- C103 (3.3 V rail of the ultrasonic sensors): both inserts show the path as TBC.
- Head camera shown on the hub (U08), not on the computer. Arm CAN conflict of U11 against C45 / C46 named; far end termination in the arms: open; internal 120 Ohm of the BMS; bit rates.
- C24 lands on the lift end CAN board, not on G491 pins; LB-12 shown; lift permit on CAN3 marked (flag only). Six bridge pull-downs marked as the bridge enable path (flag only).
- WAGO carriers: node count too small for the conductors, 3.3 V source not in any source: marked open.
- 17-pole inverted plug of J-FS / J-RS not confirmed: fallback named; the answer on custom PCBs names this condition and SA-043.
- C106: type as in the wire list (Cat 5e, BOM HOST-ETH on HOLD); Cat 6A is only the harness proposal.
- Solder chapter: 158 joints with a decided route, 4 open (SA-035, only if the motor driver has no termination); SA-005 conditional; statuses per row (word per aspect for J-LIFT, J-CAN1, J-IO and the screen switch).
- Status words: a part with no word in the sources says so instead of a default "Prototype candidate".
- Fixings of the mechanical BOM added (RSD-60G-5 on ELP-R, motor driver on the ZB-01 web, F0 and stud bar on the PT-01 studs, LiDAR standoffs, sonar screws, DIN rail fixings).
- Part names: F0 fuse Blue Sea 5112, feed terminal 5ST3768 (L-44), lift actuator BS-HM240G350530; Hall pins PA8 / PA9; G491 jumper JP5; MB1240 serial is inverted logic per the maker data sheet (to confirm in firmware); Y32 "open wire reads stop" holds for 4 of 7 wires.
## Changed since the first edition (rev 4.6 issue 7)
- CAN boards: four KAmod CAN TJA1051, each on its own printed carrier CBC-01 rev A (PRELIMINARY; four column holes dia 4.3, two board holes nominal): three side by side on the cartridge ELP-R rev 10, one in lift box A MEC-024-A rev T. Which boards terminate is to confirm by the electrical lead.
- Host link: Ethernet C106 only. The wire list holds 106 rows and 103 cable IDs; three cable IDs of the first edition left it.
- BOM v5.5.2: the workbook of the electrical BOM 7.17-K was not available for this edition. Statements that name it are those of the first edition (rev 4.6 issue 6).
- CAN shields at one end or at both ends: shown as an open question for the electrical lead with both papers named, no choice made.
- Joint numbers are counted by the script from the solder audit of issue 7. The 28 joints of the loose CAN board headers (SA-056) stand in the second list, made by the supplier or a contract shop.
- Every cable ID of the wire list is in a table, also the cables with no end on a modelled part.
- Pictures, labels and tables come from the A1 assembly model and the wire list of issue 7. The status line stands on every page and every picture.
## Kept as open points
- Pin-by-pin page of the NUCLEO-H723ZG: the pin register is in schematic v2 sheet 3, a project record outside the package.
- Order numbers of the cartridge connector halves and crimp contacts, and the full list of what comes pre-terminated beyond the table in the solder chapter.
- Torque values: per the maker sheets; no value is printed here because the package gives none for most parts.
- The wire list still holds more than 5 power and 4 signal types; the type limit is applied in the harness design proposal (P1 to P5, S1 to S4).
