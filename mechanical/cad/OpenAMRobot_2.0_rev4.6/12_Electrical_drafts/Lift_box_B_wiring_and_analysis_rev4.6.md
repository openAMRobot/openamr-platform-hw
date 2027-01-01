Working paper of work package 2 of rev 4.6, state of 31 Dec 2026. Where it differs from the release notes, the open points register or a drawing of this package, those govern.

# Lift box B, solderless build: wiring, analysis, electrical sequence, fallbacks, bench checks (rev 4.6, WP2)

> Package copy of a working paper of the design team, with its text as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it. Numbers of the form K46-n are decisions of the design team in its decisions record, a project record; the release notes state those that a reader of this package needs. A script, printout or table that the paper names without a folder and that is not found in this package is a file of the working folder, a project record as well. Line numbers that the paper cites are those of the working files; in a package copy the same text can stand a few lines further down.

Revised 2026-12-21 01:00 by the author, after the review record review_liftbox_mech_by_assembly.md (project record) (assembly engineer) and the ruling of the system architect of 21 Dec 2026: sections 1.6, 1.7 and 1.8 are new, section 4 is rewritten, lines of sections 1.5, 6 and 7 are changed. The table "finding, where changed" is Correction 2 at the end of this file. The copy before this revision is liftbox_B.md.before_A46_20261221_0050 (project record).
Written by the senior electronics engineer of the design team, 2026-12-21 01:00
Revised 2026-12-21 03:21 by the author, on the order of the system architect of 21 Dec 2026 03:18: the wiring choices A, B, C of the ground terminals (section 1.5) are now called "alternative A", "alternative B", "alternative C", because the word used before, followed by the letter A, is a forbidden string of release test T10 (old name of a robot configuration). The word only is replaced, in 35 places on 21 lines; no content is changed (Correction 3 at the end). The copy before this revision is liftbox_B.md.before_T10word_20261221_0321 (project record).
Written by the senior electronics engineer of the design team, 2026-12-21 03:21
Revised 2026-12-21 04:05 by the author, on the order of the system architect of 21 Dec 2026 04:01 (decision K46-33 item 6 on finding PO46-08 of the acceptance by the Product Owner): no wiring drawing of the three fallbacks exists; one sentence under the table of section 5 says so and names what has to be measured on a delivered unit before one can be drawn, and one sentence of section 7 is reworded to agree with it. No value, no pin and no terminal is changed (Correction 4 at the end). The copy before this revision is liftbox_B.md.before_K46-33_20261221_0405 (project record).
Written by the senior electronics engineer of the design team, 2026-12-21 04:05
Issue 6, 2026-12-21 09:52, by the author, for package rev 4.6 issue 2 (issues 1 to 5 are the first state of 20 Dec 2026 and Corrections 1 to 4): decision A7 of the owner of the design is entered in section 5 and in section 7: the wiring drawings of the three fallbacks follow after the delivered boards are measured (open point OP-329); closed for this run. No value, no pin and no terminal is changed (Correction 5 at the end). The copy before this issue is liftbox_B.md.before_i2_A7 (project record).
Written by the senior electronics engineer of the design team, 2026-12-21 09:52
Issue 7, 2026-12-22 15:06, by the author, for package rev 4.6 issue 3 (issues 1 to 6 are the first state of 20 Dec 2026 and Corrections 1 to 5): the statement of the electrical lead on the direction of the lift motor pins, passed on by the owner of the design on 22 December 2026, is entered in section 1.8 and in open point B-18; which core lands on U and which on V stays to confirm by the electrical lead. No status word, wiring or pin assignment changed.
Written by the senior electronics engineer of the design team, 2026-12-22 15:06
Issue 8, 2026-12-22 15:15, by the author, for package rev 4.6 issue 3 (issues 1 to 7 are the first state of 20 Dec 2026 and Corrections 1 to 6): the statement of the electrical lead on the supply used for bench tests of the lift, passed on by the owner of the design on 22 December 2026, is entered directly after the statement of gate 3 of the bench checks as a statement of what is used; gate 3 keeps its words. One question to the electrical lead stands in the same place. No status word, wiring, pin assignment or bench check changed.
Written by the senior electronics engineer of the design team, 2026-12-22 15:15
Issue 9, 2026-12-23 17:59, by the author, for package rev 4.6 issue 4 (issues 1 to 8 are the first state of 20 Dec 2026 and Corrections 1 to 7): new section of issue 4 on an alternative board for the lift controller at the end of this file (decision A7 of the owner of the design of 23 December 2026, decision K46-49), with the pin table, the sources and the item for the software lead; two rows B-21 and B-22 in section 7 (section and rows taken out in issue 12, see there). No wire, terminal, part value, pin assignment, status word or bench check changed. The copy before this issue is the backup of this file that was made before issue 9, in electronics (project record).
Written by the senior electronics engineer of the design team, 2026-12-23 17:59
Issue 10, 2026-12-23 22:43, by the author, for package rev 4.6 issue 4: words only, five places (Correction 9 at the end of this file). The source of the section of issue 4 on the alternative board is named as the decision of the owner of the design, not as an order inside the design team. The open points B-21 and B-22 have no entry in the open points register of issue 3; they are handed to the author of the register as new entries of issue 4. No wire, terminal, part value, pin assignment, status word, verdict or bench check changed. The copy before this issue is liftbox_B.md.before_i4_07b (project record).
Written by the senior electronics engineer of the design team, 2026-12-23 22:43
Issue 11, 2026-12-24 00:22, by the author, for package rev 4.6 issue 4: words only, section 6, gate 3 (Correction 10 at the end of this file; remark C12 of the independent safety review of package rev 4.6 issue 4). The ruling of the owner of the design of 23 December 2026 on the bench supply names the first stroke of the bare lift only; for the controller stack of gate 3 the current limit is a question to the electrical lead and is no longer worded as a settled condition of the gate. No wire, terminal, part value, pin assignment, status word, verdict or check line changed. The copy before this issue is liftbox_B.md.before_i4_07c (project record).
Written by the senior electronics engineer of the design team, 2026-12-24 00:22
Issue 12, 2026-12-25 03:32, by the author, for package rev 4.6 issue 5: words only (Correction 11 at the end of this file). Inputs of the electrical lead of 24 Dec 2026, decided by the owner of the design: the lift controller is the NUCLEO-G491RE only; approval of issue 4 superseded in issue 5, G491RE only. The section of issue 4 on the alternative board is taken out and the section "Issue 5: the lift controller is the NUCLEO-G491RE only" stands in its place; rows B-21 and B-22 are withdrawn; the two Hall lines read "pin to be set by electrical lead" (the words of issue 12; since issue 14 of this file the two Hall lines read "PA8 and PA9 as in firmware #30; confirmation is with the electrical lead"). No wire, terminal, part value, pin assignment, status word or check line changed. The copy before this issue is liftbox_B.md.before_i5_09 (project record).
Written by the senior electronics engineer of the design team, 2026-12-25 03:32
Issue 13, 2026-12-25 11:00, by the author, for package rev 4.6 issue 5: words only, three places (Correction 12 at the end of this file; an order of the system architect of 25 Dec 2026, finding F11 of the technical writer). The board of the withdrawn approval of issue 4 is named in this file only inside the sentence on the superseded approval, printed word for word as the package prints it (item 1 of the section "Issue 5: the lift controller is the NUCLEO-G491RE only"); one backup file and one working record are named by what they are, not by their file names. No wire, terminal, part value, pin assignment, status word or check line changed. The copy before this issue is liftbox_B.md.before_i5_26 (project record).
Written by the senior electronics engineer of the design team, 2026-12-25 11:00
Issue 14, 2026-12-26 17:40, by the author, for package rev 4.6 issue 6: words only, seven places (Correction 13 at the end of this file; ordered by the system architect on 26 Dec 2026 after the independent safety review of package rev 4.6 issue 6). The two Hall lines of the lift read "PA8 and PA9 as in firmware #30; confirmation is with the electrical lead" (data of the owner of the design for package rev 4.6 issue 6), as the paper OAMR2-DOC-030, the bench gates, the handover list and the open points register print it. The design team chose no pin and did not read the firmware. No wire, terminal, part value, pin of another signal, status word or check line changed. The copy before this issue is liftbox_B.md.before_i6_41 (project record).
Written by the senior electronics engineer of the design team, 2026-12-26 17:40
Issue 15, 2026-12-26 20:28, by the author, for package rev 4.6 issue 6: words only, three places (Correction 14 at the end of this file; ordered by the system architect on 26 Dec 2026). The head line of issue 14 and Correction 13 name the source of issue 14 in words, and Correction 13 names the source of the two Hall pins as the instruction of the owner of the design for issue 6. No wire, terminal, part value, pin, status word or check line changed. The copy before this issue is liftbox_B.md.before_i6_issue15 (project record).
Written by the senior electronics engineer of the design team, 2026-12-26 20:28
Issue 16, 2026-12-30 01:12, by the author, for package rev 4.6 issue 8: the round of the electrical lead of 29 Dec 2026 is entered (new section 1.0; Correction 15 at the end of this file): screw shield DFR0060 in place of the DFR0131, resistors RH1 and RH2 on every lift, changed bench check V-09d, CAN pair on PB8 and PB9 pending, per draft PR #30. The wire size of C16 in section 1.8 is 0.75 mm2, together with a breaker of 10 A. No row of the bridge inputs, of the supply or of the CAN pair changed. The copy before this issue is the backup of this file that was made before issue 16.
Written by the senior electronics engineer of the design team, 2026-12-30 01:12

Paper of the design team (senior electronics engineer).

Status of the whole package: Prototype candidate. It becomes "Awaiting physical validation" when the prototype set is on the bench. Nothing here is Production-approved. This is a digital review: no value in this file was measured.

Scope: this file defines the wiring of the loose parts of lift box B and analyses it. It does not change any enable, brake, E-stop, watchdog or lift-permit logic. Section 2 and section 3 are analysis for the electrical lead; where they end in a proposal, the proposal is marked and nothing was changed.

Sources of the decision: the design changes of the owner of the design for package rev 4.6 items 2, 3, 10 and section 3 (owner decisions, final). BOM v5.5.2 and the solderless decision file were not delivered (folder in46 does not exist), so the values 4.7 kOhm, 6.49 kOhm, 1 kOhm, 10 kOhm and BAT85 stand in the solderless decision of the owner of the design only.

Maker documents opened for this file (20 Dec 2026):
- [UM2505] ST, UM2505 Rev 7, May 2026, STM32G4 Nucleo-64 boards (MB1367): https://www.st.com/resource/en/user_manual/um2505-stm32g4-nucleo64-boards-mb1367-stmicroelectronics.pdf
- [DS13122] ST, data sheet STM32G491xC STM32G491xE, DS13122 Rev 4, 197 pages: https://www.st.com/resource/en/datasheet/stm32g491re.pdf
- [IFX-DS] Infineon, IFX007T Data Sheet Rev. 1.0, 2018-09-11, 25 pages: https://www.infineon.com/assets/row/public/documents/10/49/infineon-ifx007t-ds-en.pdf
- [IFX-LIB] Infineon Arduino library for the shield, default pin assignment: https://raw.githubusercontent.com/Infineon/IFX007T-Motor-Control/master/src/IFX007T-Motor-Control.cpp
- [BAT85] Vishay, BAT85S, document 85513, Rev. 2.2, 07-Nov-2024: https://www.vishay.com/docs/85513/bat85s.pdf
- [DFR-SCH] DFRobot, schematic of the DFR0131 (record of issue 7; the shield of issue 8 is the DFR0060), 7-Apr-2011: https://dfimg.dfrobot.com/enshop/image/data/DFR0131/ProtoScrewShield_sc.pdf
- [PTFIX] Phoenix Contact data sheet 3002781 (05/07/2020), copy at https://docs.rs-online.com/2f4f/A700000006839212.pdf; data sheet 3002765 (01/22/2019), copy at https://datasheet.octopart.com/3002765-Phoenix-Contact-datasheet-140323155.pdf
- [P-CO] Phoenix Contact data sheet 3036796 (05/14/2021), copy at https://amplify-stevens.s3.us-east-1.amazonaws.com/images/Products/Phoenix%20Contact/Phoenix-3036796.pdf
- Not readable: the Infineon user manual of the shield (maker login). Every statement about the resistors and the routing on the shield itself therefore rests on the electrical BOM v5.4 and schematic v2 and is marked "to confirm by the electrical lead".
Maker pages opened for the revision of 21 Dec 2026 (sections 1.7 and 1.8), with a generic client and the part number only:
- [HARWIN] Harwin product pages: cable housing M20-1060200, https://www.harwin.com/products/M20-1060200/ ; crimp contact M20-1180042, https://www.harwin.com/products/M20-1180042/
- [POLOLU] Pololu product pages: crimp connector housing 1 x 2, item 1901, https://www.pololu.com/product/1901 ; 1 x 4, item 1903, https://www.pololu.com/product/1903
- Opened without a result: https://github.com/Infineon/IFX007T-Motor-Control/wiki (the address shows the README of the maker library; it has no sentence on the power terminals of the shield; the pin-out of the shield is a picture only and was not read).
- UM2505 was not fetched again: Tables 7, 15 and 16 and section 8.4 are quoted from the text read on 20 Dec 2026.
Project records used: sch_v2.txt (project record) (schematic v2, sheet 6, lines 540 to 600; sheet 3, line 288), bom54__BOM.tsv (project record) (line 83, item 6.05 LFT-DIV; line 82, item 6.04), bom54__Validation_plan.tsv (project record) (V-09a to V-09f), controller_board_check.md (project record). For the revision of 21 Dec 2026 also: cable_table.csv (project record) (rows C16, C24, C53, C75), solder_audit.csv (project record) (rows SA-008, SA-009, SA-011), 12_Electrical_drafts/Harness_replacements_rev4.6.md (section 6), 06_BOM/ebom_v5.6_proposal.csv (lines CTL-017-RPD, CTL-017-RHALL, 6.05).
Mechanics of the box, places, tie points and the order of assembly: 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md (3D printing engineer). This file gives no place, no length and no order of the mechanical steps.
Dimensions of every part and the fit in the printed box: 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md (the fit table there is that of the box before rev 4.6; the box of rev 4.6 is in the mechanics paper).
Calculation: adc_overvoltage_calc.py (project record), output 13_Calculations/adc_overvoltage_calc.txt.

## 1. Wiring table, pin by pin

Names. Terminals of the DFR0131 (record of issue 7; the names on the DFR0060 stand in section 1.0) are named as on its schematic [DFR-SCH]: JP1 "Analog" (A0 to A5, GND, GND), JP2 (RST, 3V3, 5V, GND, GND, VIN), JP4 "Digital 0-7", JP5 "Digital 8-13" (D8 to D13, GND, AREF). The printed labels on the delivered board are to confirm on the delivered unit.
PTFIX blocks: BK1 and BK2 = analog GND (3002781, black), BK3 = third ground block, for the IN pull-downs (3002757, grey, label "GND"; fitted on every lift, section 1.0, item 3), RD = 3.3 V (3002765, red), GY = node A4 (3002757, grey, label "A4"). Pole 1 of every block is its feed.
Part designators are proposals for BOM v5.6: RP1 to RP6 pull-downs, RT0 to RT3 trims, RS4, DC1, DC2, RH1, RH2, wires W1 to W5.
G491 pins: UM2505 Table 15 "ARDUINO connectors pinout" (p. 30 and 31); solder bridges: UM2505 Table 12 (p. 26 and 27). I/O structure: DS13122 Table 12 "pin definition".

### 1.0 Package rev 4.6 issue 8: screw shield DFR0060 in place of the DFR0131

Source: round of the electrical lead of 29 December 2026 (message, BOM v5.8, cable list draft 4 with its sheet "Every wire"), approved by the owner of the design. It is printed here as his statement. Nothing was built or measured.

1. The screw shield between the NUCLEO-G491RE and the IFX007T is the DFRobot DFR0060. It comes as one panel and is broken into two halves, one for each header side. The DFR0131 is no longer used. Reason that he gives: this shield also has screws for the two CAN wires (SDA and SCL).
2. The parts and the pins of the bridge inputs and of the analog inputs stay. Only the screw where a wire lands has another name. The sections below were written for the DFR0131: where they name a terminal JP1 to JP6, the table here is the later state. The tables of the sections 1.1 and 1.7.1 stay as they are, because they describe the bridge inputs, the supply and the CAN pair of the lift controller; the electrical lead changes them in his own papers.
3. This wiring uses five ground screws of the DFR0060 (RP1, RP2, RP3, W3, W4). This is alternative B of section 1.5 with one difference: the feed W5 of block BK3 comes from BK2 pole 3 and not from a ground screw of the shield. BK3 is fitted on every lift. It is a grey block (3002757) with the label "GND": the box has two black, one red and two grey blocks (BOM v5.8 of the electrical lead, lines N-01 and E-34; to confirm by the electrical lead).
4. CAN pair on the pins PB8 (receive) and PB9 (transmit): pending, per draft PR #30. The CAN block of the controller and the lift permit messages stay the same, as he states it. Until that change is merged, the connection row of the CAN pair in section 1.7.1 stays.
5. Resistors RH1 and RH2 (10 kOhm) are fitted on every lift from the start, from the 3.3 V block to the joint of each Hall wire. This replaces "fitted only if the outputs are open collector". Reason that he gives: the catalogue of the lift maker of August 2022, page 73, calls the two sensor outputs open collector for the round plug; for the Molex plug the same page has the same wire colours without these words, so for this plug it is his reading.
6. Hall wires: green = Hall 1 to screw 7 (PA8), blue = Hall 2 to screw 8 (PA9), white = +5 V to a screw 5V, brown = 0 V to BK3 pole 6. The sensors share the 5 V feed of the controller board. The rule "never 5 V into a controller without power" stays.
7. Supply through cable C24: his note says to move jumper JP5 of the controller board from the pins 1-2 to the pins 5-6 before the first power-on, and to measure at least 4.75 V at the board while the lift moves with load. With JP5 on 5-6 the screw 5V and the pin CN7-6 are one net, as he reads the ST schematic MB1367, sheet 6. To program the board in the robot, 5 V is switched on first and the USB plug comes second (UM2505, 7.4.1).
8. Motor power C16: two single wires of 0.75 mm2 behind a 10 A breaker, bare ends of 5 mm in terminal J3, no ferrule. Reason that he gives: the terminals of the motor board take 1.0 mm2 at most (METZ CONNECT 310591xx, page 2). The wire cells of section 1.8 are changed with it; the connection cells stay as they were.

Wires and parts by terminal (written from the sheet "Every wire" of cable list draft 4; the lengths are in the harness papers):

| No. | Wire or part | Goes to | Conductor | Remark |
|---|---|---|---|---|
| 1 | W1: DFR0060 3V3 | RD pole 1 | 0.75 mm2, OELFLEX HEAT 125 SC | - |
| 2 | W2: DFR0060 A4 | GY pole 1 | 0.75 mm2, OELFLEX HEAT 125 SC | - |
| 3 | W3: DFR0060 GND next to VIN, 6-pole block | BK1 pole 1 | 0.75 mm2, OELFLEX HEAT 125 SC | - |
| 4 | W4: DFR0060 GND next to 5V, 6-pole block | BK2 pole 1 | 0.75 mm2, OELFLEX HEAT 125 SC | - |
| 5 | W5: BK2 pole 3 | BK3 pole 1 | 0.75 mm2, OELFLEX HEAT 125 SC | - |
| 6 | RP1 4.7 kOhm: DFR0060 D6 | DFR0060 GND next to AREF | leads of the part, insulated by the shop | - |
| 7 | RP2 4.7 kOhm: DFR0060 D5 | DFR0060 GND, 2-pole block with 5V | leads of the part, insulated by the shop | - |
| 8 | RP3 4.7 kOhm: DFR0060 D3 | DFR0060 GND, 2-pole block with VIN | leads of the part, insulated by the shop | - |
| 9 | RP4 4.7 kOhm: DFR0060 D11 | BK3 pole 2 | leads of the part, insulated by the shop | - |
| 10 | RP5 4.7 kOhm: DFR0060 D10 | BK3 pole 3 | leads of the part, insulated by the shop | - |
| 11 | RP6 4.7 kOhm: DFR0060 D9 | BK3 pole 4 | leads of the part, insulated by the shop | - |
| 12 | RT0 6.49 kOhm: DFR0060 A0 | BK1 pole 2 | leads of the part, insulated by the shop | - |
| 13 | RT1 6.49 kOhm: DFR0060 A1 | BK1 pole 3 | leads of the part, insulated by the shop | - |
| 14 | RT2 6.49 kOhm: DFR0060 A2 | BK1 pole 4 | leads of the part, insulated by the shop | - |
| 15 | RT3 6.49 kOhm: DFR0060 A3 | BK1 pole 5 | leads of the part, insulated by the shop | - |
| 16 | RS4 1 kOhm: GY pole 2 | BK1 pole 6 | leads of the part, insulated by the shop | - |
| 17 | DC1 BAT85 anode: GY pole 3 | cathode: RD pole 2 | leads of the part, insulated by the shop | - |
| 18 | DC2 BAT85 cathode: GY pole 4 | anode: BK2 pole 2 | leads of the part, insulated by the shop | - |
| 19 | RH1 10 kOhm: RD pole 3 | joint Hall 1 of C76 (N-08) | leads of the part, insulated by the shop | fitted on every lift from the start |
| 20 | RH2 10 kOhm: RD pole 4 | joint Hall 2 of C76 (N-08) | leads of the part, insulated by the shop | fitted on every lift from the start |
| 21 | joint Hall 1 of C76 (N-08) (HOLD on the lift plug: section 1.8) | DFR0060 D7 (PA8) | 0.75 mm2, OELFLEX HEAT 125 SC | lead of the lift, cable C76 |
| 22 | joint Hall 2 of C76 (N-08) (HOLD on the lift plug: section 1.8) | DFR0060 D8 (PA9) | 0.75 mm2, OELFLEX HEAT 125 SC | lead of the lift, cable C76 |
| 23 | plug of the lift lead, +5 V (HOLD on the lift plug: section 1.8) | DFR0060 5V, 6-pole block | Molex 215328-2083, 16 AWG, all black, 0.6 m | lead of the lift, cable C76 |
| 24 | plug of the lift lead, ground (HOLD on the lift plug: section 1.8) | BK3 pole 6 | Molex 215328-2083, 16 AWG, all black, 0.6 m | lead of the lift, cable C76 |
| 25 | J-LIFT pole 3 | DFR0060 5V, 2-pole block | 4 x 0.25 mm2 shielded, igus CFBUS.LB.020 | cable C24, supply of the controller |
| 26 | J-LIFT pole 4 | BK2 pole 4 | 4 x 0.25 mm2 shielded, igus CFBUS.LB.020 | cable C24, supply of the controller |
| 27 | CAN board box A, RXD | DFR0060 SCL (PB8, CAN RX) | shop-made, 0.25 mm2 | pending, per draft PR #30 |
| 28 | DFR0060 SDA (PB9, CAN TX) | CAN board box A, TXD | shop-made, 0.25 mm2 | pending, per draft PR #30 |
| 29 | RD pole 5 | CAN board box A, 3V3 | shop-made, 0.25 mm2 | lead U28 to the CAN board in lift box A |
| 30 | BK3 pole 5 | CAN board box A, GND | shop-made, 0.25 mm2 | lead U28 to the CAN board in lift box A |

To check on the delivered DFR0060 before the wires go in: the printed names of the screws; whether the IFX007T plugs fully onto it; whether the shield joins SDA to A4 or SCL to A5 on its own copper (with the CAN pair on SDA and SCL such a joint would put CAN signals on the two current readings); the wire range of its screws.

Question to the electrical lead and to the firmware owner: PB8 is also the boot pin of the controller (UM2505, Table 16, note 2). The CAN receive line rests at 3.3 V. If the option byte nSWBOOT0 leaves the boot choice to the pin, a reset with this line high can start the ST bootloader and not the lift firmware. The electrical lead asks in his cable list draft 4 (cable U28): set the option bits nSWBOOT0 = 0 and nBOOT0 = 1 when the board is flashed, because PB8 is also the start pin (ST RM0440, section 2.6). Still open: who sets the bits and where the step is written (draft PR #30 or the flashing instruction), and whether a cold start with the CAN bus connected is part of the bench check. The draft was not read for this paper.

### 1.1 Bridge inputs (six pull-downs 4.7 kOhm)

| Signal | Arduino pin | G491 pin | I/O structure | DFR0131 terminal | Part | Other end of the part |
|---|---|---|---|---|---|---|
| INH U | D6 (CN9-7) | PB10 | TT_a | JP4-7 "D6" | RP1, 4.7 kOhm | GND terminal JP5-7 (same edge of the board) |
| INH V | D5 (CN9-6) | PB4 | FT_c | JP4-6 "D5" | RP2, 4.7 kOhm | GND terminal JP2-4 |
| INH W | D3 (CN9-4) | PB3 | FT | JP4-4 "D3" | RP3, 4.7 kOhm | GND terminal JP2-5 |
| IN U | D11 (CN5-4) | PA7 | TT_a | JP5-4 "D11" | RP4, 4.7 kOhm | alternative A: a GND terminal of JP3 or JP6; alternative B: BK3 pole 2; alternative C: BK2 pole 3 |
| IN V | D10 (CN5-3) | PB6 | FT_c | JP5-3 "D10" | RP5, 4.7 kOhm | alternative A: JP3 or JP6; alternative B: BK3 pole 3; alternative C: BK2 pole 4 |
| IN W | D9 (CN5-2) | PC7 | FT | JP5-2 "D9" | RP6, 4.7 kOhm | alternative A: JP3 or JP6; alternative B: BK3 pole 4; alternative C: BK2 pole 5 |

Note of issue 8: the table above is the record of issue 7 and stays as it is. Its column "DFR0131 terminal" and the names JP2, JP3, JP5 and JP6 in its last column belong to the DFR0131, which is no longer used: no wire and no resistor is landed by these names. The screw shield of issue 8 is the DFR0060; the later state is in section 1.0, rows 6 to 11 of the table (cable list draft 4 of the electrical lead). The printed names of the screws are checked on the delivered DFR0060 before a wire goes in.

Pin use of the shield on top (IN U/V/W on D11/D10/D9, INH U/V/W on D6/D5/D3): [IFX-LIB] default pin assignment; the same in schematic v2 sheet 6 ("U / V input CN5-4 PA7 / CN5-3 PB6", "U / V enable CN9-7 PB10 / CN9-6 PB4", "W in / enable CN5-2 PC7 / CN9-4 PB3").

### 1.2 Analog inputs

| Signal | Arduino pin | G491 pin (ADC channel) | I/O structure | DFR0131 terminal (record of issue 7) | Part | Other end of the part |
|---|---|---|---|---|---|---|
| A0, supply sense (BOM "R-VS"; library "Vneutral") | A0 (CN8-1) | PA0 (ADC12_IN1) | TT_a | JP1-1 "A0" | RT0, 6.49 kOhm 1 % | BK1 pole 2 |
| A1, phase W | A1 (CN8-2) | PA1 (ADC12_IN2) | TT_a | JP1-2 "A1" | RT1, 6.49 kOhm 1 % | BK1 pole 3 |
| A2, phase V | A2 (CN8-3) | PA4 (ADC2_IN17) | TT_a | JP1-3 "A2" | RT2, 6.49 kOhm 1 % | BK1 pole 4 |
| A3, phase U | A3 (CN8-4) | PB0 (ADC3_IN12 or ADC1_IN15) | TT_a | JP1-4 "A3" | RT3, 6.49 kOhm 1 % | BK1 pole 5 |
| A4, current sense IS | A4 (CN8-5) | PC1 (ADC12_IN7); SB35 ON, SB34 OFF as shipped, so PB9 is not on A4 | TT_a | JP1-5 "A4" | W2, one wire | GY pole 1 |
| A5, filtered current sense | A5 (CN8-6) | PC0 (ADC12_IN6); SB36 ON, SB37 OFF as shipped, so PA15 is not on A5 | FT_a | JP1-6 "A5" | none | terminal stays empty |

Solder bridges: UM2505 Table 12, p. 27, default state in bold on the page: SB34 OFF ("PB9 not connected to ARD_A4"), SB35 ON ("PC1 connected to ARD_A4"), SB36 ON ("PC0 connected to ARD_A5"), SB37 OFF ("PA15 not connected to ARD_A5"). No bridge is changed.
Which phase sits on which of A1 to A3: [IFX-LIB] gives BEMF U / V / W = A3 / A2 / A1 and the reference input = A0. Schematic v2 says only "bus / phases, PA0 PA1 PA4 PB0, A0 to A3". To confirm by the electrical lead; the wiring is the same for all four.

### 1.3 Node A4 on the PTFIX GY (label "A4")

| GY pole | Part | Other end |
|---|---|---|
| 1 | W2, feed | shield terminal JP1-5 "A4" |
| 2 | RS4, 1 kOhm | BK1 pole 6 (analog GND) |
| 3 | DC1, BAT85, anode on GY | cathode on RD pole 2 (3.3 V) |
| 4 | DC2, BAT85, cathode on GY | anode on BK2 pole 2 (analog GND) |
| 5, 6 | free | - |

### 1.4 Analog GND blocks and the 3.3 V block

| Block | Pole 1 (feed) | Pole 2 | Pole 3 | Pole 4 | Pole 5 | Pole 6 |
|---|---|---|---|---|---|---|
| BK1 (3002781) | W3 from GND terminal JP1-7 | RT0 | RT1 | RT2 | RT3 | RS4 |
| BK2 (3002781; issue 8: for poles 3 and 4 section 1.0 holds, the cells of this row are the state before) | W4 from GND terminal JP1-8 | DC2 anode | free (alternative C: RP4) | free (alternative C: RP5) | free (alternative C: RP6) | free |
| BK3 (3002757, grey, label "GND"; issue 8: fitted on every lift; for poles 1, 5 and 6 section 1.0 holds, the cells of this row are the state before) | W5 from a GND terminal (JP3 or JP6) | RP4 | RP5 | RP6 | free | free |
| RD (3002765) | W1 from the 3V3 terminal | DC1 cathode | RH1, 10 kOhm (every lift) | RH2, 10 kOhm (every lift) | 3V3 core of the CAN board lead | free |

Hall pull-ups RH1 and RH2 (10 kOhm to 3.3 V): Prototype candidate; fitted on every lift from the start (electrical lead, 29 Dec 2026; section 1.0 item 5). Their second lead goes to the joint of each Hall wire, a lever connector. Hall 1 and Hall 2, both lines: PA8 and PA9 as in firmware #30; confirmation is with the electrical lead (data of the owner of the design for package rev 4.6 issue 6; before it, the input of the electrical lead of 24 Dec 2026, an exception approved by the owner of the design: the two lift Hall sensor inputs go to 5 V tolerant pins that the electrical lead chooses; board and shield stay the same). This file names and proposes no pin of its own. Schematic v2 sheet 6 prints "Hall 1/2 pins: HOLD" and "Hall 1 / 2, unassigned, DOLD 2 / 7, 5 V levels". RH1 and RH2 stay on the 3.3 V block (electrical lead, 29 Dec 2026; open point B-8 answered).

Wires W1 to W5: one wire per PTFIX feed. Cross section to confirm by the electrical lead inside the PTFIX range (flexible 0.14 to 1.5 mm2, with ferrule 0.14 to 1.5 mm2, solid 0.14 to 2.5 mm2, stripping length 8 to 10 mm, [PTFIX] p. 3) and inside the range of the shield terminals (not published: to confirm on the delivered unit). Component leads go into the PTFIX as solid conductors; a lead of 0.5 mm diameter has 0.20 mm2 and one of 0.6 mm has 0.28 mm2, both above the 0.14 mm2 minimum. The lead diameters of the resistors and of the BAT85 bought are to confirm on the delivered unit (BOM 6.05 gives no MPN).

### 1.5 Count of GND terminals: needed against what the DFR0131 has (record of issue 7)

| | GND terminals needed | Split |
|---|---|---|
| Alternative A, all six pull-downs straight into shield GND terminals | 8 | 6 pull-downs + feeds of BK1 and BK2 |
| Alternative B, the owner's rule for too few terminals: INH straight, IN on one PTFIX BK | 6 | 3 INH pull-downs + feeds of BK1, BK2, BK3 |
| Alternative C, proposal: INH straight, IN on three free poles of BK2 | 5 | 3 INH pull-downs + feeds of BK1 and BK2 |

The DFR0131 has, by its schematic (record of issue 7; the wiring of issue 8 uses five ground screws of the DFR0060, section 1.0, item 3): 5 GND screw terminals that are certain (JP1-7, JP1-8, JP2-4, JP2-5, JP5-7). JP3 (5V, GND, GND, VIN) and JP6 (GND, GND) add 4 more only if they are screw terminals; the schematic does not say so: to confirm on the delivered unit (gate 1).
Result:
- 9 GND terminals on the delivered board (JP3 and JP6 both screw terminals): alternative A is possible (8 needed).
- 7 GND terminals (only JP3 or only JP6 is a screw terminal block): alternative B (6 needed).
- 5 only: alternative B is one terminal short (6 needed). Alternative C closes with exactly 5. Alternative C puts the three IN pull-downs on BK2, which then carries only the anode of DC2 besides them; the trims and RS4 stay alone on BK1. Alternative C is a proposal: it departs from "one PTFIX for the IN pull-downs" and is to confirm by the electrical lead. BK3 is then spare.
- If the Hall supply of the DOLD column (schematic v2: "Hall +5 V 4, GND 3 (50 mA)") is landed on the shield, it takes the 5V terminal JP2-3 and one more GND terminal: add 1 to every figure above.
- If the GND core of cable C24 or the GND core of lead LB-12 lands on a GND screw terminal of the shield and not on a free pole of a GND block (section 1.7): add 1 for each.
3V3 terminals: 1 needed (W1), 1 present (JP2-2).
Terminals that stay empty: A5 (JP1-6); AREF (JP5-8), which on the Nucleo is VREFP, the VREF+ of the G491 (UM2505 Table 15, CN5 pin 8); VIN (JP2-6) and RST (JP2-1) unless the electrical lead uses them; D0, D1, D2, D4, D7, D8, D12, D13 unless assigned.
Rule kept in all alternatives: one lead or one wire per screw terminal and per PTFIX pole.

### 1.6 Lead list and lead lengths (review finding A46-02)

Rules for every lead and wire inside the box:
- One lead or one wire per screw terminal and per PTFIX pole. No joint inside a lead, no wire link between a component lead and a wire, no solder.
- The wires W1 to W5 are flexible wires with a crimped ferrule at both ends. A wire that is too short is made new in the right length.
- Resistor and diode leads are used in one piece, as solid conductors in insulating sleeve, without a ferrule (the PTFIX takes solid conductors from 0.14 mm2, [PTFIX] p. 3). A part whose lead does not reach is not lengthened: it is replaced by a part with longer leads. If no part reaches, the case goes to the electrical lead; the places of the blocks and of the tie points belong to the mechanics paper.
- This file gives no length. Every length is the "length from the mechanics paper, table of lead lengths" (12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md; measured in the model by the 3D printing engineer, with the place of each body).
- The lead length and lead diameter of the bought resistors and diodes are in no document at hand: the eBOM proposal v5.6 names "metal film 0207, 1 %" and "BAT85 (DO-35)" without a maker number (lines CTL-017-RPD, CTL-017-RHALL and 6.05). To confirm on the delivered unit against the table of lead lengths, at bench gate 1 (open point B-11).

The names JP1 to JP6 in this table and in the note on RP2 and RP3 are the record of issue 7; the screws of the DFR0060 stand in the table of section 1.0.

| Lead | From | To | Kind | Length |
|---|---|---|---|---|
| RP1, two leads | JP4-7 "D6" | JP5-7 GND | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RP2, two leads | JP4-6 "D5" | JP2-4 GND (see the note below the table) | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RP3, two leads | JP4-4 "D3" | JP2-5 GND (see the note below the table) | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RP4, two leads | JP5-4 "D11" | section 1.0, table row 9 | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RP5, two leads | JP5-3 "D10" | section 1.0, table row 10 | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RP6, two leads | JP5-2 "D9" | section 1.0, table row 11 | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RT0 to RT3, two leads each | JP1-1 "A0", JP1-2 "A1", JP1-3 "A2", JP1-4 "A3" | BK1 poles 2, 3, 4, 5 | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RS4, two leads | GY pole 2 | BK1 pole 6 | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| DC1, two leads | GY pole 3 (anode) | RD pole 2 (cathode) | diode, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| DC2, two leads | GY pole 4 (cathode) | BK2 pole 2 (anode) | diode, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| RH1, RH2 (every lift, section 1.4; second end at the lever connector of the Hall wire, section 1.0) | RD pole 3, RD pole 4 | screw terminal of each Hall pin (PA8 and PA9 as in firmware #30; confirmation is with the electrical lead; open point B-7) | resistor, solid leads in sleeve | length from the mechanics paper, table of lead lengths |
| W1 | JP2-2 "3V3" | RD pole 1 | flexible wire, ferrule at both ends | length from the mechanics paper, table of lead lengths |
| W2 | JP1-5 "A4" | GY pole 1 | flexible wire, ferrule at both ends | length from the mechanics paper, table of lead lengths |
| W3 | JP1-7 GND | BK1 pole 1 | flexible wire, ferrule at both ends | length from the mechanics paper, table of lead lengths |
| W4 | JP1-8 GND | BK2 pole 1 | flexible wire, ferrule at both ends | length from the mechanics paper, table of lead lengths |
| W5 (issue 8: every lift) | section 1.0, item 3 | BK3 pole 1 | flexible wire, ferrule at both ends | length from the mechanics paper, table of lead lengths |

Count: 13 components with 26 lead ends and 4 wires with 8 ends, 34 ends; with W5 (2 ends) and RH1 and RH2 (4 ends), on every lift from issue 8 on, 40 ends.
Ferrules and cross section of W1 to W5: inside the PTFIX range with ferrule (0.14 to 1.5 mm2, stripping length 8 to 10 mm, [PTFIX] p. 3). The wire range and the clamping length of the shield terminals are not published: to confirm on the delivered unit (open point B-13).

Note on RP2 and RP3 (GND end). By the maker schematic the only GND screw terminal that is certain in the digital terminal groups of the shield is JP5-7, and RP1 takes it. JP2-4 and JP2-5 belong to the power group. The review record gives 65.5 mm between the two assumed terminal rows in the model, with the stacking sockets of the shield across the straight way, so these two resistors go round an end of the board. What follows:
- The way and its length are in the table of lead lengths of the mechanics paper. Whether the leads of the bought part reach is to confirm on the delivered unit.
- First choice if they do not reach: a GND screw terminal beside the digital terminals, if JP3 or JP6 of the delivered shield gives one there (bench gate 1 counts and places them, open point B-2). Then RP2 and RP3 land there and nothing crosses the board.
- Not proposed by this file: the GND ends of RP2 and RP3 on poles of a GND block. All parts on one block share one feed wire; a single open feed would then take away the pull-down of two enable inputs at once (INH V with its internal pull-up, section 2). The decision puts the INH pull-downs straight into GND terminals of the shield. If no terminal can be reached, the case goes to the electrical lead (open point B-19).

### 1.7 Leads on the ST morpho pins and their landing without solder (review finding A46-03)

#### 1.7.1 What the records put on the morpho pins

| Lead | Signal | Pin today | Source of the pin | Function; described only, nothing is moved by this file |
|---|---|---|---|---|
| Cable C24, supply core +5 V | E5V | CN7-6 | schematic v2 sheet 6 ("E5V / GND", "CN7-6 / CN7-8, JP5 5-6", "C24 logic supply"); UM2505 Table 7: E5V, CN7 pin 6, 4.75 V to 5.25 V, 500 mA, jumper JP5 on pins 5-6 | logic supply of the lift controller. Whether this supply passes a contact of the stop chain is not in the records read for this file |
| Cable C24, supply core GND | GND | CN7-8 | schematic v2 sheet 6; UM2505 Table 16 | return of the logic supply |
| Lead LB-12, two CAN cores | FDCAN1 on PA12 and PA11 | CN10-12 (PA12), CN10-14 (PA11) | schematic v2 sheet 6 ("FDCAN1", "CN10-14 PA11 / -12 PA12", "CAN3 network, C24"); UM2505 Table 16 | CAN3 between the base controller and the lift controller through the CAN board of the lift end (CTL-017-CAN, in lift box A). Schematic v2 sheet 3 line 288: "lift permit RPDO3 0x410, 50 ms / 200 ms" on CAN3. These two pins carry the lift permit |
| Lead LB-12, cores 3V3 and GND | supply of the CAN board | no pin named in a record | mechanical BOM LB-12 as quoted in the solder audit row SA-008 ("3V3, GND, FDCAN TX, FDCAN RX") | supply of the CAN board from the controller |

The type of both leads is open (solder audit row SA-008; cable table row C24: "CAN shielded with 2 x 0.5", type open).

#### 1.7.2 Can the signal be taken on a screw terminal of the DFR0131, so that no morpho lead is needed

Arduino pins: UM2505 Table 15. Terminals: [DFR-SCH].

| Signal | On an Arduino pin (UM2505 Table 15) | Screw terminal of the DFR0131 | Result |
|---|---|---|---|
| GND | yes: CN6-6 and CN6-7 "GND", CN5-7 "GND" | JP2-4, JP2-5, JP5-7, and the GND terminals JP1-7 and JP1-8 of the analog group | Yes. The GND core of C24 and the GND core of LB-12 need no morpho pin: they can land on a GND terminal or on a free pole of a GND block (BK2 poles 3 to 6 in alternatives A and B, also BK3 poles 5 and 6 in alternative B; in alternative C only BK2 pole 6 is free). Never on BK1, which is full and is the reference of the trims |
| 3V3 (for the CAN board) | yes: CN6-4 "3V3", function "3V3 input / output" | JP2-2, taken by W1 | Yes, through the 3.3 V block: the 3V3 core of LB-12 lands on RD pole 5 or 6 (free in section 1.4) |
| +5 V logic supply in (E5V) | no. E5V is on CN7 pin 6 only (UM2505 Table 7 and Table 16). CN6-5 "5V" has the function "5 V output". CN6-8 "VIN" has the function "7 V - 12 V input power" | JP2-3 "5V": an output of the board by the maker document, not a supply input. JP2-6 "VIN": takes 7 V to 12 V with jumper JP5 on pins 3-4, not the 5 V of C24 | No for the circuit as it is. A supply through the VIN terminal means another supply voltage in the control cartridge and another jumper position: that is a change of the supply, not a landing (section 1.7.4, way S2) |
| FDCAN1 on PA12 and PA11 | no. Table 15 lists PC5 or PA3 (D0), PC4 or PA2 (D1), PA10, PB3, PB5, PB4, PB10, PA8 (D2 to D7), PA9, PC7, PB6, PA7, PA6, PA5 (D8 to D13), PB9, PB8 (D14, D15), PA0, PA1, PA4, PB0 (A0 to A3), PC1 or PB9 (A4), PC0 or PA15 (A5). PA11 and PA12 are not among them | none | No. These two cores need a contact on the morpho pins CN10-12 and CN10-14. Putting FDCAN1 on other pins of the controller would be a re-assignment of the function that carries the lift permit: not examined and not proposed. This file stops at that point |

Note of issue 8: the heading and the table above are the record of issue 7 and stay as they are. The column "Screw terminal of the DFR0131" and the terminal names JP1-7, JP1-8, JP2-2 to JP2-6 and JP5-7 in it belong to the DFR0131, which is no longer used: no wire is landed by these names. The screw shield of issue 8 is the DFR0060; the later state is in section 1.0. The printed names of the screws are checked on the delivered DFR0060 before a wire goes in.

#### 1.7.3 Landings on a morpho pin without solder and without a proto area

Model values (review record, staged dump B1; all to confirm on the delivered unit): pin tips 8.4 mm above the top face of the controller board and 8.6 mm below its underside; underside of the DFR0131 as assumed (record of issue 7) 11.0 mm above the top face, so 2.6 mm above the pin tips; 1.4 mm from the lower pin tips to the box floor (board underside 10.0 mm above the floor). The assumed DFR0131 (80.5 mm wide) covers both morpho rows over their full length. UM2505 section 8.4: the morpho connectors "are male pin headers accessible on both sides of the board". UM2505 gives no pin size and no pin length.

| No. | Landing | Part (maker number) | Room it needs | Result against the model |
|---|---|---|---|---|
| M1 | Crimp socket housing 1 x 2 on two neighbouring pins, pushed on from the lid side. One housing on CN7-6 and CN7-8 (C24 supply), one on CN10-12 and CN10-14 (CAN cores of LB-12); both pairs are neighbours in the even row (UM2505 Table 16) | Harwin M20-1060200, "2 Pos. Female Receptacle SIL Straight Cable Housing", pitch 2.54 mm, mating pin "0.64mm square", "3A per contact"; with crimp contacts Harwin M20-1180042, "22 to 30 AWG", hand tool Z20-320 ([HARWIN]). Or Pololu item 1901 (housing 1 x 2) with wires with pre-crimped terminals, the family of the housing 1 x 4 (item 1903) that the harness paper names for the board end of LB-12 ([POLOLU]) | Above the top face of the controller board: height of the insulator of the pin header (not in UM2505: to confirm on the delivered unit) + length of the housing + bend of the two wires above it. Length of the Harwin housing: the page gives "5.28 x 2.50 x 14.00" without a unit and without naming the axes; read here as millimetres with 14.00 along the pin. Length of the Pololu housing: not on the page (it gives 2.54 and 5.08 only): to confirm on the delivered unit. Bend of the wires: follows the lead type, which is open | Does not fit under the assumed DFR0131: 2.6 mm above the pin tips, 11.0 mm above the board in all. Possible only if the delivered shield leaves these four pins free (for example a board of the 53.4 mm reseller value, 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 2): to confirm on the delivered unit. Neither maker page names a latch: the housing holds by friction and has to be tied so that it cannot back off (risk of row SA-008) |
| M2 | The same housing pushed on from the floor side (pins accessible on both sides) | as M1 | Below the underside of the controller board: length of the housing (14.00 for the Harwin part, read as above) + bend of the wires | Does not fit: the box has 10.0 mm between the board underside and the floor, 1.4 mm under the pin tips. It would need a change of the printed body (mechanics; not proposed here) |
| M3 | Two-row insulation displacement socket with flat cable, wires leaving sideways | no part named, no maker document opened | not determined | Not followed: a two-row socket also contacts the neighbours CN7-5 (VDD) and CN7-7 (BOOT0), or CN10-11 (PA5) and CN10-13 (PA6) (UM2505 Table 16), and the other end of LB-12 is a single-row header (12_Electrical_drafts/Harness_replacements_rev4.6.md section 6) |
| M4 | Wire wrap on the pins | no part named | none above the pin | Ruled out: no maker document gives these pins as wrap posts, and the wrap wire is not a conductor for a ferrule or a terminal of this box |
| M5 | Test clips or hooks on the pins | none | - | Ruled out: not a permanent connection |

Note of issue 8: row M1 above is the record of issue 7 and stays as it is. The DFR0131 is no longer used; the screw shield of issue 8 is the DFR0060 (section 1.0). Whether the DFR0060 leaves the four pins free is not known: item 5 of section 1.7.5 decides it on the delivered unit.

Wire sizes for M1: the Harwin contact takes 22 to 30 AWG. The supply cores of C24 are 0.5 mm2 in the cable table (type open); that is thicker than 22 AWG, so they cannot be crimped into this contact. With M1 the C24 supply therefore needs a short lead with the housing at one end, joined to the two cores of C24 without solder (a connector of the harness replacement list): to name by the cable harness engineer. The cores of LB-12 can be chosen to fit the contact; the two cores that go into PTFIX poles (3V3, GND) need 0.14 mm2 or more ([PTFIX] p. 3).

#### 1.7.4 Ways for the logic supply without a morpho pin (changes of the supply; decision of the electrical lead)

| No. | Way | What the maker document says | Part and room |
|---|---|---|---|
| S1 | Through the USB connector CN1 with a lead that ends in a Micro-B plug | UM2505 names two supplies through CN1: from the ST-LINK USB with jumper JP5 on pins 1-2 (default; Figure 10, "5 V, 500 mA max") and "5V_CHGR (5 V)" (Table 8, Figure 13, "with USB charger"). The conditions of Table 8 were not read line by line for this file: to read before this way is chosen | Lead with a moulded Micro-B plug: no part named. Room: length of the plug and its bend at the USB end of the board; the model has 12.9 mm from the connector to the wall of the recess (12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 9.6), and the review record says that the upper cross member of the retainer now lies over this room. Plug length: to confirm on the delivered unit |
| S2 | Through the screw terminal JP2-6 "VIN" of the DFR0131 (Arduino pin CN6-8) | "7 V - 12 V input power" (Table 15); Table 6 "External power sources: VIN (7 V - 12 V)", Figure 11 "800 mA max"; jumper JP5 on pins 3-4 | No new part in the box: two cores with ferrules, 7 V to 12 V on JP2-6 and GND on JP2-5. Needs a 7 V to 12 V source in place of the 5 V in the control cartridge |

Both ways change how the controller is fed (source or jumper JP5). Neither moves a pin of the bridge inputs or of CAN3. Whether the logic supply of the lift controller belongs to a safety function is not in the records read here: to confirm by the electrical lead before either is taken.

#### 1.7.5 Recommendation, and where it stops

1. Lead LB-12: its 3V3 core on RD pole 5 and its GND core on a free pole of a GND block (section 1.7.2). Only its two CAN cores stay on morpho pins.
2. The two CAN cores in one housing 1 x 2 on CN10-12 and CN10-14, the two supply cores of C24 in one housing 1 x 2 on CN7-6 and CN7-8 (landing M1): four morpho contacts in two housings in place of six single contacts. The pins are those of schematic v2; no pin and no function is moved.
3. Both housings belong to the field cables: they are plugged last, with the box on the lift, from the rear with the lid off (order of the mechanics paper section 7). Each housing is tied, and its position is checked against UM2505 Table 16 before the supply is switched on (a housing one pin off puts 5 V on a signal pin: risk of row SA-008).
4. Condition: M1 needs the four pins free, with the room of section 1.7.3 above them. With the assumed 80.5 mm DFR0131 this room does not exist, and M2 does not fit either. In that case there is no solderless landing for the CAN pair in this stack. This file stops there. The ways out are named, none is chosen: (a) a screw shield that does not cover the morpho rows (the fallbacks DFR0224 and DFR0060 of the decision; their outline against the rows is not published: to confirm on the delivered unit); (b) a change of the printed body that gives landing M2 its room (mechanics); (c) FDCAN1 on other pins, which changes the pin assignment of the function that carries the lift permit and is not proposed. For the supply alone, S1 or S2.
5. First measurement that decides: whether the delivered DFR0060 covers the pins CN7-6, CN7-8, CN10-12 and CN10-14, and the free height above their tips (bench gate 1, section 6 of this file).

Note of issue 8: item 4 above is the record of issue 7 and stays as it is. The DFR0131 is no longer used; the screw shield of issue 8 is the DFR0060 (section 1.0). Whether the DFR0060 leaves the four pins free is not known: item 5 decides it on the delivered unit.

To confirm by the electrical lead: the landing itself (M1, or one of the ways out); the type of lead LB-12 and the joint of the C24 cores; the supply input of the controller (E5V, S1 or S2); the GND block pole for each GND core. Open point B-15.
For the mechanics paper: M1 needs, above the four pins, the height of the header insulator plus the length of the housing (14.00 for the Harwin part as read) plus the bend of two wires, and a tie point beside each housing. This file gives no place.

### 1.8 Power terminals of the IFX007T and the ends of C16, C53 and the motor lead (review finding A46-05)

What the records say about which core goes to which terminal:

| Cable, core | Terminal of the IFX007T shield (name in the records) | Conductor | Source | Open |
|---|---|---|---|---|
| C16, positive core, from the load side of -Q20 | J3 "VBAT" | 0.75 mm2 single wire, LAPP OELFLEX HEAT 125 SC, red | schematic v2 sheet 6 ("from -Q20 C16", "J3 VBAT"); cable table row C16 (to_connector J3, to_pin VBAT) | - |
| C16, negative core | the GND terminal of the supply connector; its name is not in a record | 0.75 mm2 single wire, LAPP OELFLEX HEAT 125 SC, black | cable table row C16: "negative core: landing not shown in schematic v2" | terminal name on the shield: to confirm on the delivered unit; far end at the breaker row: to confirm by the electrical lead |
| Motor lead of the lift actuator (C75, LIFT-MOT; lead of the actuator, type open) | U and V | as delivered with the actuator | schematic v2 sheet 6 ("U/V = motor", "motor 1 / 8": HOLD, not confirmed) | HOLD on the lift plug (text below this table). Direction, as reported by the electrical lead, passed on by the owner of the design on 22 December 2026 and not witnessed by the design team: +24 V on pin 1 and 0 V on pin 8 = up; the pins of this report are not confirmed. Which core lands on U and which on V: electrical lead, 29 December 2026, draft 4 cable C75: yellow to U, grey to V, each over a lever connector WAGO 221-412, bare end of 5 mm in the terminal, no ferrule. WARNING: go by the colour of the lift lead, found with a meter, never by pin number (text below this table) |
| C53 (AUX-003, head light; dashed in schematic v2: not wired yet) | W | SICK DOL-0804-G02MRN, outside diameter 4.6 mm (cable table) | schematic v2 sheet 6 ("W = head light", "24 V, W low-side, unplugged"); cable table row C53 (from_connector W) | which core lands on W and where the 24 V core of the lamp lands: to confirm by the electrical lead |

The Hall cores of the actuator are not power terminals: open point B-7.

Direction of the motor pins, statement entered for package rev 4.6 issue 3: Bench evidence reported by the electrical lead and passed on by the owner of the design on 22 December 2026 (not witnessed by the design team; no status word is changed by it): the lift moved under power on 18 December 2026, with +24 V on pin 1 and 0 V on pin 8 for the direction up, over the full stroke of 350 mm, supplied from the LRS-200-24; current and speed were not measured. Since package rev 4.6 issue 8 the pins 1 and 8 of this report are on HOLD and answer nothing (next paragraph). It does not say which core lands on U and which on V.

Package rev 4.6 issue 8: The electrical lead writes in his cable list draft 4 (29 December 2026, cable C75): never go by pin number, the maker papers contradict each other; the wires are found with a meter and labelled before the lift is bolted down. The two sources: schematic v2 sheet 6 and the reported lift run of 18 December 2026 name pins 1 and 8 as the motor pins; the supplier sheet of the lift V4 (8 October 2026) names pins 1 and 7 motor plus (yellow), 2 and 4 motor minus (grey), 3 +5 V (white), 5 GND (brown), 6 Hall 2 (blue) and 8 Hall 1 (green). If the second list is right, 24 V on position 8 goes into a sensor output. The Molex lead 215328-2083 between the lift and this box has eight black wires: each is labelled with the colour of the lift wire that it meets. HOLD: no voltage on the lift plug before the electrical lead has found and labelled the two motor wires (yellow, grey) with a meter on the delivered lift. No other pin pair is printed as right. The HOLD covers motor voltage and sensor voltage. The steps that connect or power the plug (the motor lead of the table above, lines 21 to 24 of the wiring table of section 1, checks V-09d to V-09f) are not carried out before this paper is printed again with the positions that the electrical lead has named in writing in the place of 1 and 8.

What no maker document read for this file gives: the type of the power terminals (screw or spring), their conductor range, the ferrule and its length, the screw face, the board edge on which each terminal sits and the side from which the conductor enters. The user manual of the shield is behind the maker login, the README of the maker library names no terminal, and the pin-out of the maker is a picture only. All of these: to confirm on the delivered unit. No assumed entry side is given here, because no document supports one.
- Conductor size: answered by the electrical lead on 29 Dec 2026. The terminals of the motor board take 1.0 mm2 at most (METZ CONNECT 310591xx, page 2), so C16 is two single wires of 0.75 mm2, bare ends of 5 mm, no ferrule at the shield, behind breaker -Q20 with 10 A (Siemens 5SY4110-7). Wire size and breaker change together, never one alone. C16 carries the mark "safety circuit, per schematic v2, changed against rev 4.4: build only after written confirmation by the electrical lead" in the cable table and is fed after K2 (schematic v2 sheet 6, "Lift (zone 3, after K2)"). The connection of the minus wire at the far end (negative bar, stud 2, in his cable list draft 4) is entered by the electrical lead himself.
- Ferrule: one ferrule per core, crimped, in the size and length that the delivered terminal asks for; no value is given here.
- To record at bench gate 1 when the IFX007T is measured (11_QA/bench_gates.md gate 1 step 10 records type and wire range): also the board edge and the position of each terminal, the entry direction of the conductor, the screw face and the clamping length. The mechanics paper gives the terminals a place and the cables a way after that.
- Sequence: the power wires land on the IFX007T after it is stacked, with the field cables, C16 last and with -Q20 open. For service they come off first (section 4).

For the mechanics paper, as facts of the records: four conductors arrive at the top board of the stack: the two wires of C16 (0.75 mm2 each), the motor lead of the actuator (type open), and later C53 (4.6 mm outside diameter). Open point B-18.

## 2. Why all six pull-downs are needed (analysis; no change of any enable logic)

The electrical lead wrote on 20 Dec 2026: PB4 pulls up at reset, PB3 is JTDO/SWO after reset, PB10 and PB6 float. Each statement checked against the ST data sheet:

| Pin | Statement | Found in DS13122 Rev 4 | Verdict |
|---|---|---|---|
| PB4 (D5, INH V) | pulls up at reset | Table 12, PB4, FT_c, notes (5)(6). Note 6: "After reset, these pins are configured as JTAG/SW debug alternate functions, and the internal pull-up on PA15, PA13, PB4 pins and the internal pull-down on PA14 pin are activated." Pull-up value: Table 53, RPU 25 / 40 / 55 kOhm. | confirmed |
| PB3 (D3, INH W) | is JTDO/SWO after reset | Table 12, PB3, FT, note (6), first function "JTDO/TRACESWO"; note 6 as above. No pull resistor is named for PB3. | confirmed |
| PB10 (D6, INH U) | floats | Table 12, PB10, TT_a, no note. Table 11, row "Notes": "Unless otherwise specified by a note, all I/Os are set as floating inputs during and after reset". Section 3.11.5: the I/O state under and after reset is "analog state". | confirmed |
| PB6 (D10, IN V) | floats | Table 12, PB6, FT_c, note (5): a 5.1 kOhm pull-down of the UCPD function "can be activated" on PB6 by a high level on PA9, and on PB4 by a high level on PA10. Without that, floating as PB10. | confirmed, with the remark that the level depends on PA9 (D8) |
| PA7 (D11, IN U) | - | Table 12, PA7, TT_a, no note: floating | not in the statement; same result |
| PC7 (D9, IN W) | - | Table 12, PC7, FT, no note: floating | not in the statement; same result |

What the IFX007T does with these levels ([IFX-DS] Table 11): low level voltage of IN and INH is 1.1 V minimum (typical 1.3 V); high level 2.0 V maximum; input current at low level 15 / 25 / 50 uA into the pin at 0.4 V. Absolute maximum of the logic inputs: 5.3 V (Table 2).
- INH V (PB4): after reset the internal pull-up delivers 3.3 V / 55 kOhm to 3.3 V / 25 kOhm = 60 to 132 uA. This is more than the 15 to 50 uA that the IFX007T input sinks, so without a pull-down the input can rise above 1.1 V: INH V high. With 4.7 kOhm the pin stays at 0.26 to 0.52 V (0.57 V at VDD 3.6 V), 0.53 V below the 1.1 V limit. The pull-down is needed. (Calculation part 4.)
- INH W (PB3): after reset the pin is a debug output function. On the Nucleo it is also wired to the ST-LINK: UM2505 Table 12, SB15 ON as shipped, "T_SWO connected to PB3". A pull-down defines the level whenever the pin is not driven. It cannot hold the line low if the pin drives high as JTDO or SWO. The data sheet does not say when the pin drives after reset (the reference manual RM0440 was not opened in this run). This is the reason for bench gate 3: reset, power-up, debug halt and watchdog reset with the scope on D3. Question to the firmware engineer (WP6): at which point of the start-up code PB3 is taken out of the debug function, and whether SWO is ever enabled in the debug configuration.
- INH U (PB10), IN U (PA7), IN V (PB6), IN W (PC7): high-impedance after reset. The only thing that defines the level is the input current of the IFX007T itself (15 uA minimum) and whatever sits on the shield lines (not verified, manual not readable). A pull-down of 4.7 kOhm makes the level independent of that. With the shield unplugged or a pin not seated the IFX007T input is no longer tied to the pull-down: the pull-downs sit on the DFR0131 side of the plug joint. To confirm by the electrical lead whether this case needs a statement in the test (gate 1 "IFX007T seats").
- Load of a pull-down on a driven pin: 3.3 V / 4.7 kOhm = 0.70 mA, against 20 mA per pin (DS13122 Table 15). Six pins: 4.2 mA.
- Why IN as well as INH: with INH low both switches are off whatever IN does ([IFX-DS] Table 9, truth table). The IN pull-downs make the state defined (low side on, no high side) at the moment INH is first raised by the firmware. This is the electrical lead's decision; the data sheet supports it.

Conclusion: all four statements are confirmed by DS13122. Six pull-downs is the correct count. Nothing in the enable chain is changed by this file.

## 3. ADC overvoltage with numbers

### 3.1 Input values and where they stand

| Value | Used | Where it stands |
|---|---|---|
| Divider on the shield, high side | 47 kOhm | BOM v5.4 item 6.05 (line 83): "Sense-divider resistors 47 kOhm / 3.9 kOhm"; to confirm by the electrical lead on the shield |
| Divider on the shield, low side as delivered | 10 kOhm | BOM v5.4 item 6.05, note: "Replaces the 10 kOhm low side: 2.24 V at 29.2 V (was 5.12 V)"; to confirm by the electrical lead |
| That all four inputs A0 to A3 carry this divider | assumed | BOM v5.4 item 6.05 "R-VS, R-U/V/W", quantity 4; to confirm by the electrical lead |
| Trim to analog GND | 6.49 kOhm | the solderless decision of the owner of the design. In parallel with the 10 kOhm it gives 3.936 kOhm, the solderless equivalent of the 3.9 kOhm low side |
| Bus voltage | 24.0 V nominal; 29.2 V; 32 V "decided peak"; 35.7 V test point | schematic v2 sheet 6; BOM 6.05 note; validation plan V-09a |
| Resistor on A4 | 1 kOhm to analog GND | the solderless decision of the owner of the design |
| IS resistor on the shield and how many IS outputs are joined on A4 | not on record | to confirm by the electrical lead |
| IS fault current, sense ratio, offset | IIS(lim) 4.1 / 5 / 6.1 mA; dkILIS 15 / 19.5 / 24 x 1000; IIS(offset) 30 / 170 / 385 uA | [IFX-DS] Table 11, P_5.4.6, P_5.4.7, P_5.4.9 |
| Lift motor current | 8 A maximum | schematic v2 sheet 6 ("24 V, 8 A max") |
| VDD, VDDA of the G491 | 3.3 V | UM2505 Table 15 (CN6-4 "3V3"); VDDA is fed from VDD (UM2505 Table 12, SB8 and ferrite L1) |
| VREF+ of the Nucleo | 3.25 V as shipped (3.258 V by the formula of the manual) | UM2505 section 7.6.3: JP8 on [1-2] by default feeds VREF+ from VREF; Table 12, SB14 OFF: "VREF = 3.25 V" |
| Operating limit of a pin with the ADC input active | min(VDDA, VREF+) + 0.3 V = 3.55 V | ST AN4899 Rev 4 sections 5.2.1 (TT_a) and 5.2.2 (FT_a); see Corrections at the end |

Limits of the G491 (DS13122 Rev 4):
- Table 14 "Voltage characteristics" (section 5.2): input voltage on TT_xx pins, VSS - 0.3 V to 4.0 V. On FT_xxx pins except FT_c: to min(VDD, VDDA) + 4.0 V. PA0, PA1, PA4, PB0 and PC1 are TT_a; PC0 is FT_a (Table 12).
- Table 17 "General operating conditions": TT_xx input voltage -0.3 V to VDD + 0.3 V, that is 3.6 V. With the ADC input active the limit is lower: min(VDDA, VREF+) + 0.3 V (AN4899 Rev 4 section 5.2.1), that is 3.55 V on this board. 3.55 V is the operating limit used below for A0 to A5.
- Table 15 "Current characteristics": injected current on FT_xxx, TT_xx and NRST pins "-5/0" mA; total injected current +/-25 mA. Note 3: "Positive injection (when VIN > VDD) is not possible on these I/Os and does not occur for input voltages lower than the specified maximum value." So the allowed positive injection is 0 and the pin has no path that would limit the voltage by itself below 4.0 V.
- Table 52 "I/O current injection susceptibility" (section 5.3.13): TT_a pins, negative -5 mA, positive 0 mA.
BAT85 ([BAT85], maximum forward voltage): 0.24 V at 0.1 mA, 0.32 V at 1 mA, 0.40 V at 10 mA, 0.50 V at 30 mA, 0.80 V at 100 mA; forward current 200 mA; reverse current 2 uA at 25 V.

### 3.2 A0 to A3

| Bus | Normal, trim fitted | (a) trim open: pin voltage, open circuit | Current the divider can push into a node held at 4.0 V / at 3.55 V / at 3.3 V |
|---|---|---|---|
| 24.0 V | 1.854 V | 4.211 V | 0.026 / 0.080 / 0.110 mA |
| 29.2 V | 2.256 V | 5.123 V | 0.136 / 0.191 / 0.221 mA |
| 32.0 V | 2.473 V | 5.614 V | 0.196 / 0.250 / 0.281 mA |
| 35.7 V | 2.758 V | 6.263 V | 0.274 / 0.329 / 0.359 mA |

Source resistance at the pin: 3.63 kOhm with the trim, 8.25 kOhm with the trim open.

(a) Open trim resistor (a lead out of its terminal, a broken resistor). The input falls back to the 47 kOhm / 10 kOhm divider of the shield. The open-circuit voltage passes the operating limit of 3.55 V at a bus of 20.2 V and the absolute maximum of 4.0 V at 22.8 V. At every bus voltage from 22.8 V upward the single fault puts a TT_a pin above its absolute maximum: 5.12 V at 29.2 V. The current behind it is small, 0.14 mA into a node at 4.0 V and never more than 0.22 mA at 29.2 V, but the data sheet allows no positive injection at all and gives no figure for what the pin does above 4.0 V. The decision of section 3 puts no clamp on A0 to A3. Result: an open trim is a single fault that breaks the absolute maximum rating of the G491. Detection: the reading of that channel rises by the factor 2.27 (5.123 / 2.256) and saturates at full scale (3.25 V).

(b) Lost analog GND (feed wire W3 of BK1 open, or its screw loose). All four trims then meet at a floating node.
- Worst case, all four inputs at the same level (supply present and all phases high or floating up): no current flows in the trims and every pin behaves as in (a): 5.12 V at 29.2 V on four pins at once; together 0.55 mA into nodes at 4.0 V, 0.76 mA into nodes at 3.55 V (limit of the sum: 25 mA, but positive injection allowed: 0).
- Other states: the channels load one another through 2 x 6.49 kOhm. Example at 29.2 V on A0 with the three phases at 0 V: A0 reads 2.973 V instead of 2.256 V, the phase inputs read 0.717 V instead of 0 V. No limit is exceeded in this state but all four readings are wrong.
- RS4 also sits on BK1: with BK1 floating the current sense node A4 is tied to the trims through 1 kOhm and its reading is wrong as well; the clamps DC1 and DC2 keep A4 inside 3.3 V + VF.

What the BAT85 clamps do here: nothing. DC1 and DC2 are on A4 only.

Proposals to the electrical lead (not applied; the owner's decision names 4 x 6.49 kOhm and two BAT85):
1. A0 to A3 single-fault proof without a clamp: two resistors of 13 kOhm in parallel per input instead of one 6.49 kOhm (13 kOhm in parallel twice = 6.5 kOhm; with 10 kOhm: 3.94 kOhm, 2.258 V at 29.2 V). With one of the two open the low side is 10 kOhm in parallel with 13 kOhm = 5.65 kOhm: 3.13 V at 29.2 V, 3.43 V at 32 V, below 3.55 V up to a bus of 33.1 V. At the 35.7 V test point of V-09a it is 3.83 V: above the operating limit, below the absolute maximum of 4.0 V. Costs 4 more resistors and 8 more poles.
2. Or one BAT85 from each of A0 to A3 to the 3.3 V block: with the trim open the diode carries 0.18 to 0.19 mA at 29.2 V and the pin stays at 3.54 to 3.62 V: below the absolute maximum by 0.38 V, but up to 0.07 V above the operating limit of 3.55 V while the fault lasts (the clamp rail is 3.3 V and the limit is tied to VREF+ = 3.25 V). Costs 4 diodes and one more PTFIX RD (the RD block has 2 free poles).
3. Lost analog GND: join BK1 and BK2 with one wire between two free poles (or the plug-in bridge FBS 2-4, 3030116, named as accessory in [PTFIX]). Each block then has two paths to GND and a single open feed changes nothing. BK1 is full in the table above, so RS4 would move to BK2.
These three are to decide by the owner of the design or the electrical lead. Until then the wiring of section 1 stands as decided.

V-09a criterion with the trim network: 2.256 V at 29.2 V (criterion 2.24 V +/- 2 %, that is 2.195 to 2.285 V: inside). At 35.7 V: 2.758 V nominal against the criterion "2.80 V or less"; with all three resistors at the unfavourable end of 1 % the value is 2.810 V. The criterion has 42 mV of margin at nominal values and none at the tolerance corner; the pin limit of 3.55 V is far away. To confirm by the electrical lead whether the criterion becomes 2.82 V.
ADC full scale: VREF+ is 3.25 V on the Nucleo as shipped, so full scale corresponds to a bus of 42.1 V with the trim network. For the firmware engineer (WP6).

### 3.3 A4 (PC1) and A5 (PC0)

Circuit: the IS outputs of the IFX007T are current sources ([IFX-DS] section 5.4.4): in normal operation IL / dkILIS + offset, in a fault the fixed current IIS(lim); "The maximum voltage at the IS pin is determined by the choice of the external resistor and the supply voltage." The node has RS4 = 1 kOhm to analog GND, DC1 to 3.3 V and DC2 from GND. The resistor on the shield itself is not on record.

| Case | Node without clamp | With DC1 (pin voltage, clamp current) |
|---|---|---|
| Normal, 8 A, typical (0.58 mA) | 0.58 V on 1 kOhm (0.29 V if the shield also has 1 kOhm) | clamp idle |
| Normal, 8 A, highest ratio and offset (0.92 mA) | 0.92 V (0.46 V) | clamp idle |
| Fault of one half bridge, 6.1 mA, RS4 fitted, no resistor on the shield | 6.1 V | 3.70 V or less; 2.4 mA |
| Fault of one half bridge, RS4 fitted, 1 kOhm also on the shield | 3.05 V | clamp idle |
| (a) RS4 open, fault of one half bridge | up to the supply | 3.70 V or less; 6.1 mA |
| (a) RS4 open, normal operation, no resistor on the shield | rises to the clamp | 3.54 to 3.62 V; 0.6 to 0.9 mA: the reading stands at full scale (3.25 V), which the firmware can detect |
| (b) analog GND of RS4 and DC2 lost | as RS4 open; no clamp to GND | as (a); negative transients go into the pin, allowed down to VSS - 0.3 V and 5 mA (Tables 14 and 15) |
| Three IS outputs joined and all in fault, 18.3 mA | up to the supply | 3.80 V or less; 10.9 to 18.3 mA |

Against the limits: with DC1 in place the pin stays below the absolute maximum of 4.0 V in every case of the table (0.2 V of margin in the worst one). It goes above the operating limit of 3.55 V by up to 0.15 V (0.25 V with three outputs) for the time of the fault, by the maximum forward voltage figures; a clamp to the 3.3 V rail holds the pin inside 3.55 V only up to about 0.1 mA of clamp current (VF 0.24 V). Without DC1 a single IS fault with only 1 kOhm at the node gives 6.1 V: above the absolute maximum. DC1 is needed. The forward current of a BAT85 (200 mA) is far above 18.3 mA.
DC2 (GND to A4): limits negative transients to -0.24 V at 0.1 mA and -0.32 V at 1 mA; above about 0.5 mA its maximum forward voltage is more than 0.3 V and the pin shares the current, allowed up to 5 mA.
Where the clamp current goes: into the 3.3 V rail of the Nucleo. The rail has to consume at least the clamp current (6.1 mA, or 18.3 mA) or it rises. With the G491 running this is to confirm on the bench (gate 4, "clamp current"). With the G491 unpowered and 24 V on the shield: INH is low through the pull-downs, the IFX007T is in stand-by and its IS leakage is 1 uA or less ([IFX-DS] Table 11, P_5.4.8), so DC1 feeds nothing into the dead rail. The dividers of A0 to A3 can deliver 29.2 V / 47 kOhm = 0.62 mA each into an unpowered pin; DS13122 Table 15 note 3 says the pins take no positive injection; V-09c measures it (limit 1 mA into the unpowered rail, no rail above 0.3 V).
If the feed W1 of the RD block opens, DC1 has no rail and A4 is unprotected; the Hall pull-ups then hang on the same floating block. The continuity check of gate 2 covers W1.
A5 (PC0, FT_a) has no part of its own. By the library it is the filtered copy of the IS signal ("IS_RC"); if that filter sits between A4 and A5 on the shield, A5 cannot exceed the clamped A4. To confirm by the electrical lead on the shield. Limits of PC0: Table 14, min(VDD, VDDA) + 4.0 V; Table 17, 5.5 V. These hold only while no analog function is enabled on the pin: with the ADC input active the operating limit of PC0 is min(VDDA, VREF+) + 0.3 V = 3.55 V, the same as for A0 to A4 (AN4899 Rev 4 section 5.2.2; answer of the firmware engineer in 12_Electrical_drafts/G491RE_port_notes_rev4.6.md sections 2.1 and 2.2).
The button "General" of the DFR0131 (record of issue 7) connects A5 to GND when pressed ([DFR-SCH]): it must not be reachable in service; to confirm by the electrical lead.

## 4. Electrical sequence of the wiring (the order of assembly is in the mechanics paper)

Order of assembly: one order for all papers, the one of section 7 of 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md (ruling of the system architect of 21 Dec 2026 after review finding A46-01). In short, as ruled: on the bench the NUCLEO-G491RE is seated in the body and screwed before the shield is plugged on; the PTFIX blocks go into the pocket; the box is wired on the bench; then the box goes on the lift; the field cables last. This file does not repeat the mechanical steps and gives them no numbers. It gives only the electrical sequence inside the step "the box is wired on the bench" and inside the step "field cables", and what is checked before power. The earlier text of this section, which wired the stack "before the box" and seated it afterwards, is withdrawn: it cannot be built (the blocks stand in the pocket of the body, and the screw of the controller board lies under the edge of the shield).

Rules:
- Every screw terminal of the DFR0060 and every PTFIX pole of the inner wiring (section 1.6) is wired before the IFX007T is stacked. This is the rule of the owner decision and it stays. In the model both terminal rows stand outside the outline of the IFX007T board, by 5.75 and 6.35 mm (record of issue 7, with the DFR0131; mechanics paper section 4, item 5), so the earlier sentence of this file "the terminals lie under the IFX007T" is withdrawn; the real outline and the screw face are to confirm on the delivered unit.
- Service on any loose part: disconnect the supply, unplug the power wires of the IFX007T, lift the IFX007T straight off, work, put it back. Whether work on a terminal row is allowed with the IFX007T in place: to confirm by the electrical lead.
- Nothing is soldered. The proto area of the DFR0131 is not used. (Record of issue 7. The same holds for the DFR0060 of issue 8.) The solder bridges of the Nucleo stay as shipped.
- One lead or one wire per terminal and per pole; lengths from the mechanics paper, table of lead lengths (section 1.6).

Preparation (electrical):
1. Check the delivered boards against gate 1 and gate 6 (section 6) and write the measured sizes into the gate sheet. This includes the lead length of the resistors and diodes against the table of lead lengths, and whether the shield covers the four morpho pins of section 1.7.
2. Cut insulating sleeve for every bare lead: the sleeve covers the lead from the component body to 8 to 10 mm before its end for a PTFIX pole (stripping length of the PTFIX), and to the clamping length of the shield terminal for a shield terminal (to confirm on the delivered unit).
3. Check the labels of the blocks against section 1: BK1 "AGND 1", BK2 "AGND 2", RD "3V3", GY "A4", BK3 "GND" (grey block).

Electrical sequence on the bench (controller board screwed in the body, blocks in the pocket, both halves of the DFR0060 plugged on, IFX007T not yet stacked):
The names JP1 to JP6 in the steps below are the record of issue 7; the screws of the DFR0060 stand in the table of section 1.0.
1. Look from the side: all pins of the DFR0060 fully in, no contact with the morpho pins and the USB connector (gate 1).
2. INH pull-downs first: RP1 between D6 (JP4-7) and the GND terminal JP5-7; RP2 between D5 (JP4-6) and GND (JP2-4); RP3 between D3 (JP4-4) and GND (JP2-5); see the note on RP2 and RP3 in section 1.6. No body over the proto area more than needed.
3. IN pull-downs RP4, RP5, RP6 on D11 (JP5-4), D10 (JP5-3), D9 (JP5-2); second leads: section 1.0, table rows 9 to 11.
4. Feeds: W3 (GND JP1-7 to BK1 pole 1), W4 (GND JP1-8 to BK2 pole 1), W1 (3V3 JP2-2 to RD pole 1), W2 (A4 JP1-5 to GY pole 1), W5 (section 1.0, item 3).
5. Trims RT0 to RT3 from A0, A1, A2, A3 (JP1-1 to JP1-4) to BK1 poles 2 to 5.
6. Node A4: RS4 from GY pole 2 to BK1 pole 6; DC1 with the anode in GY pole 3 and the cathode (ring) in RD pole 2; DC2 with the cathode (ring) in GY pole 4 and the anode in BK2 pole 2.
7. Hall pull-ups RH1, RH2: on every lift (sections 1.0 and 1.4).
8. Checks before the IFX007T is stacked: pull test by hand on every lead and wire; continuity check of gate 2 with the supply off; A5 terminal and AREF terminal empty; every component body tied at the tie points of the mechanics paper, no body hangs on its leads.
9. After the IFX007T is stacked (step of the mechanics paper): it seats fully and nothing under it is squeezed; A0 to A3 to GND read about 3.94 kOhm (gate 2).

Electrical sequence of the field cables (box on the lift, last step of the mechanics paper):
1. Lead LB-12: 3V3 core and GND core on their block poles, the two CAN cores on CN10-12 and CN10-14 (section 1.7; landing to confirm by the electrical lead).
2. Hall lead of the actuator: open point B-7; both Hall lines: PA8 and PA9 as in firmware #30; confirmation is with the electrical lead (data of the owner of the design for package rev 4.6 issue 6; before it, the input of the electrical lead of 24 Dec 2026); nothing is landed before he has confirmed the pins.
3. Motor lead on U and V of the IFX007T (section 1.8).
4. Logic supply of C24 (section 1.7). Before it is landed: the voltage between its two cores is measured at the open end and lies between 4.75 V and 5.25 V (UM2505 Table 7); jumper JP5 of the Nucleo is on the position of the supply input used (pins 5-6 for E5V; a configuration step, no solder).
5. C16 last, with -Q20 open: positive core on J3 "VBAT", negative core on the GND terminal of the supply connector (section 1.8). C53 is not wired yet (dashed in schematic v2).

Pointer: how breaker -Q20 on the bracket XB-01 is switched with the cables in place, and in which switched-off state of the robot, is an open question to the electrical lead (open points register, OP-527). This line changes no step.

Checks before power (supply off, -Q20 open):
- Position of each housing on the morpho pins against UM2505 Table 16, and its tie.
- Polarity of C16 at the terminals of the IFX007T, with a meter, against the breaker end.
- No strand outside a terminal, no bare lead outside its sleeve, nothing touching the retainer or the lid.
- Gates 1, 2 and 6 signed. The first power-up is the work of gate 3 and belongs to the electrical lead; this file sets no sequence for it. For a PC on the USB connector while the board is fed from E5V, UM2505 gives an order (jumper JP5, then the external source, then power on); to read there before the debugger is used.

Figures for the guide (to be drawn from the model):
- Figure B-1 (record of issue 7), top view of the DFR0131 on the Nucleo without the IFX007T: the four terminal groups with their names, the six pull-downs drawn as coloured lines (INH red, IN orange), the feed wires, the empty A5 terminal marked "leave empty".
- Figure B-2, the block row under the stack: BK1, BK2, RD, GY (and BK3) side by side with pole numbers 1 to 6, each pole with the designator of its part; DC1 and DC2 with the cathode ring shown.
- Figure B-3, side view of the stack with the three boards and the note "wire everything before this board goes on" at the IFX007T; arrow "lift off for service".
- Figure B-4, detail of one lead: body, sleeve, bare end with the dimension 8 to 10 mm at the PTFIX, tie at the body.
- Figure B-5, the closed box with the cable exits.

## 5. Fallbacks, in the order of the decision

Sizes: 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 7. None of the three is a drop-in: each needs its own check on a delivered unit.

| Order | Part | What changes in the wiring table | Size for the fallback drawing | What blocks it today |
|---|---|---|---|---|
| 1 | DFRobot DFR0224, Screwless Terminal Shield (when back in stock, about 4 Jan 2027) | Column "DFR0131 terminal" is replaced by the spring terminals of the DFR0224; parts, PTFIX blocks and poles unchanged. Leads are pushed in with the lever pressed instead of screwed. The count of GND and 3V3 terminals is not published: section 1.5 has to be redone on the delivered unit. | 118 x 57 x 16 mm (maker page https://www.dfrobot.com/product-846.html); "Stackable shield layout" | terminal list, wire range, height under the IFX007T: to confirm on the delivered unit |
| 2 | DFRobot DFR0060, Screw Shield. From package rev 4.6 issue 8 on this is the shield of the design and no fallback (section 1.0) | Two separate boards, one per header side. Same columns as fallback 1. | 2 boards, each 20 x 65 mm (maker wiki https://wiki.dfrobot.com/dfr0060/); height not published | The maker does not say that a shield can be plugged on top. If it cannot, the IFX007T cannot be stacked and this fallback is not usable: to confirm on the delivered unit |
| 3 | DIN strip: Phoenix P-CO 3036796 in PT 2,5-TG 3210185 | No screw shield: the IFX007T sits directly on the Nucleo as in rev 4.5. Every component sits in its own P-CO plug in its own terminal: 15 terminals (6 pull-downs, 4 trims, RS4, DC1, DC2, RH1, RH2). Column "terminal" becomes the terminal number; one side of each terminal goes to the signal, the other side to GND, 3.3 V or A4, commoned on the strip. The signals are taken from the morpho pins of the Nucleo with factory-crimped socket leads: PA7 CN10-15, PB6 CN10-17, PC7 CN10-19, PB10 CN10-25, PB4 CN10-27, PB3 CN10-31, PA0 CN7-28, PA1 CN7-30, PA4 CN7-32, PB0 CN7-34, PC1 CN7-36, PC0 CN7-38, 3V3 CN7-16, GND CN7-20 and CN7-22, AGND CN10-32 (UM2505 Table 16). | strip 15 x 5.2 + 2.2 = 80.2 mm plus two end clamps, 62 mm high, 36.5 mm deep on NS 35/7,5 without the plug; P-CO: 5.1 x 24.2 x 33.2 mm, 6 A, 250 V, lead diameter 0.5 to 0.8 mm | Depth with the plug in; a secure, solderless socket lead for the morpho pins (part to name, cable harness engineer); the strip does not fit the 74 mm width of the present free zone in one row |

No wiring drawing of any of the three fallbacks exists, in this package or outside it (decision K46-33 item 6 of 21 Dec 2026): the column "Size for the fallback drawing" holds the published sizes only, and before a drawing can be made the following has to be measured or read on a delivered unit: for the DFR0224 the count, the labels and the positions of its spring terminals (GND and 3V3 above all), their wire range and the height of the board with its sockets under the IFX007T; for the DFR0060 the count, the labels and the positions of the screw terminals of both boards, the height of the boards and whether a shield can be plugged on top; for the DIN strip the depth of the PT 2,5-TG with the P-CO plugged in (the size of the end clamps and the socket lead for the morpho pins are not on record either). Decision A7 of the owner of the design for package rev 4.6 issue 2: the wiring drawings of the fallbacks are made after the delivered boards are measured (open point OP-329 of the open points register); the point is closed for this run.

## 6. Bench gate checklist for this box (for the test and validation engineer)

Gates of the solderless decision of the owner of the design that belong to lift box B: 1, 2, 3, 4, 6, 7. Gate 5 belongs to the H723 (Y32). The V-09 checks are those of the validation plan of BOM v5.4 (lines 34 to 39). All are physical work of the electrical lead. Status of each: Awaiting physical validation.

Gate 1, shield as delivered (before any wiring):
- [ ] DFR0060: stacking sockets present on top; type and height of the sockets recorded.
- [ ] Board length, width, PCB thickness, height of the screw terminals above the board, terminal pitch, wire entry direction recorded (values missing in 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md).
- [ ] DFR0060: number of GND, 3V3 and 5V screw terminals counted; the five ground screws of section 1.0, item 3, are there. (JP3, JP6 and the choice of alternative A, B or C: record of issue 7.)
- [ ] Printed terminal labels match the schematic names used in section 1.
- [ ] Plugged on the Nucleo: all pins fully in; no contact of the terminal solder tails with the morpho pin tips (model: 2.6 mm gap before the tails) or with the USB connector.
- [ ] IFX007T on the DFR0060: seats fully; if it has 8-pin and 10-pin strips, state what happens to the four pins without a socket; nothing touches the screw terminals below; height of the tallest part and board size recorded.
- [ ] Button "General" (A5 to GND) and LED D13 noted; decision on the button recorded.
- [ ] Every lead and wire holds a pull test by hand in its screw terminal and in its PTFIX pole (resistor leads, BAT85 leads, W1 to W5).
- [ ] Added 21 Dec 2026 (section 1.7): with the DFR0060 plugged on, are the morpho pins CN7-6, CN7-8, CN10-12 and CN10-14 covered by the shield board; free height above their tips; height of the insulator of the pin header; pin length above the insulator.
- [ ] Added 21 Dec 2026 (section 1.6): lead length and lead diameter of the delivered resistors and diodes against the table of lead lengths of the mechanics paper; whether RP2 and RP3 reach their GND terminals.
- [ ] Added 21 Dec 2026 (section 1.8): power terminals of the IFX007T: type, conductor range, clamping length, screw face, board edge and position of each terminal, entry direction of the conductor. For C16: 0.75 mm2, stripped 5 mm, twisted, no ferrule; pull test of both wires, the minus wire at both ends (electrical lead, 29 Dec 2026: if the minus wire comes loose, the motor current takes the thin ground wire of C24).

Gate 6, Nucleo solder bridges as shipped (do this with gate 1):
- [ ] SB35 ON and SB34 OFF: A4 is PC1, not PB9. SB36 ON and SB37 OFF: A5 is PC0, not PA15. (UM2505 Table 12, p. 27.)
- [ ] No bridge changed. For the record only: SB15 ON (T_SWO on PB3), SB14 OFF (VREF+ 3.25 V), SB39 ON (IOREF on 3V3).

Gate 2, continuity, supply off, IFX007T not yet stacked:
- [ ] Each of D6, D5, D3, D11, D10, D9 to GND: 4.7 kOhm.
- [ ] Each of A0 to A3 to GND with the IFX007T off: 6.49 kOhm; with it stacked: about 3.94 kOhm (10 kOhm of the shield in parallel; this also confirms the 10 kOhm).
- [ ] A4 to GND: 1 kOhm (RS4); diode test DC1 from A4 to 3V3 and DC2 from GND to A4, both directions.
- [ ] W1: 3V3 terminal to RD pole 1; W2: A4 terminal to GY pole 1; W3 and W4: GND to BK1 and BK2 pole 1; W5 (every lift; section 1.0, item 3). BK1 to BK2 reads a short only through the board GND.
- [ ] A5 terminal empty; AREF terminal empty (it carries VREF+ of the G491).
- [ ] V-09a: bench supply 0, 29.2, 35.7 V; meter at the ADC pins: 2.24 V +/- 2 % at 29.2 V (calculated 2.256 V); 2.80 V or less at 35.7 V (calculated 2.758 V, tolerance corner 2.810 V: see section 3.2); ADC within 1 % of the meter.
- [ ] V-09b: scope on the ADC pins during PWM start, stop and reverse; no excursion below -0.3 V or above 3.6 V in 10 captures per case (text of the validation plan). The limit for a pin with the ADC active on this board is 3.55 V (section 3.1): record every peak above 3.55 V; whether the criterion of V-09b becomes 3.55 V is to confirm by the electrical lead.
- [ ] V-09c: back-powering both ways; less than 1 mA into the unpowered rail; no rail above 0.3 V; no contention on A4 and A5.
- [ ] V-09d (HOLD on the lift plug, section 1.8: no sensor voltage on the plug before it is ended), as changed by the electrical lead on 29 Dec 2026: RH1 and RH2 are fitted before the test and the sensors share the 5 V feed of the controller board. Hall levels at the pins 0 to 3.3 V; pulses per mm within 1 % over 100 mm. If a sensor line shows more than 3.6 V, stop: the electrical lead looks for the cause before the lift is used. The step that measured the outputs without pull-up and the step with the sensor supply on and the controller off are taken out.
- [ ] V-09e (HOLD on the lift plug, section 1.8: the lift stays unplugged before it is ended): IN U, IN V, IN W and the three INH at reset: INH low from reset until enable; PWM only on the planned pins.

Gate 3, start-up states, scope on all six bridge inputs (D6, D5, D3, D11, D10, D9), lift motor connected; whether a current limit is used here is a question to the electrical lead:

Statement of what is used on the bench, not a change of this gate: For bench tests the lift is run directly from a Mean Well LRS-200-24 power supply through a 10 A fuse, in short strokes with 1 minute on and 9 minutes off (statement of the electrical lead of 21 and 22 December 2026, passed on by the owner of the design). The ruling of the owner of the design of 23 December 2026 on this supply names the first stroke of the bare lift only: for that stroke no adjustable current limit is required. Gate 3 puts the supply on the controller stack, which the ruling does not name. Beside the ruling stands note 3 of sheet 6 of the schematic v2 of the electrical lead: "First lift motion only on a current-limited lab supply (DOLD)." Question to the electrical lead (open points register OP-169): is gate 3 run from this supply through the 10 A fuse or from another supply, and is a current limit used for this gate? He writes the device and its setting, or that none is used, into the record of the gate. Up to issue 10 of this file the first line of this gate read "lift motor connected through a current-limited supply"; from issue 11 on the limit stands as the question above and not as a settled condition.

- [ ] Power-up of the logic supply with the 24 V present, and in the other order.
- [ ] Reset button and reset by the debugger.
- [ ] Debug halt at the first instruction and at a breakpoint after the pins are configured; debugger attached and detached; SWO on and off if it is used. Watch D3 (PB3) in particular.
- [ ] Watchdog reset (IWDG 100 ms, schematic v2 sheet 6).
- [ ] In every case: all six inputs below 1.1 V at the IFX007T (limit of [IFX-DS] Table 11); expected at D5 0.26 to 0.52 V during reset; no motion of the lift.

Gate 4, analog transients and clamp, motor running:
- [ ] A4 and A5 on the scope during start, stop, reversal and stall: A4 never above 3.3 V plus the diode drop and never below -0.3 V.
- [ ] Clamp current of DC1 measured during a forced IS fault if the electrical lead allows one; the 3.3 V rail does not rise.
- [ ] G491 unpowered, 24 V present: no back-feed through DC1 or the dividers (with V-09c).
- [ ] Optional, on the electrical lead's decision: one trim lifted at reduced bus voltage (below 20.2 V the open-trim voltage stays under 3.55 V) to see the reading rise by the factor 2.27.

Gate 7, lift:
- [ ] V-09f (HOLD on the lift plug, section 1.8: not before it is ended), controlled lift test with load hold: E-stop during up and down travel, then 5 minutes hold; stops both ways; drift 1 mm or less in 5 minutes. Only after gates 1 to 4 and 6 are signed and after the existing approvals.

## 7. Open points

| No. | Open point | What blocks it | Who closes it |
|---|---|---|---|
| B-1 | The stack does not fit the present box: depth 51.8 mm needed against 44.0 mm. Width: 80.5 mm (planning value, assumed) against 74.0 mm; two reseller listings disagree (80.5 mm and 53.4 mm) | Real size of the shield (these widths: DFR0131, record of issue 7; the DFR0060 comes as two halves of 65 x 20 mm, page of the maker) and real height of the IFX007T parts are not published or not readable | mechanical team for the enlarged box (12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md); the electrical lead for the sizes on the delivered units (gate 1) |
| B-2 | Closed in rev 4.6 issue 8 (open points register, OP-256; answer of the electrical lead of 29 December 2026 in BOM v5.8, cable list draft 4 and the covering message; approved by the owner of the design): the screw shield is the DFRobot DFR0060; the count of the GND terminals of the DFR0131 falls away with that board. The ground cores land as section 1.0 says, PRELIMINARY. Record of issue 7: count of GND screw terminals: 5 certain, 9 possible; alternative A, B or C | JP3 and JP6 of the DFR0131 not identified in the maker data (record of issue 7; wiring of issue 8: section 1.0, item 3) | closed; record of issue 7: the electrical lead on the delivered unit; then the technical writer fixes the alternative in the guide |
| B-3 | An open trim on A0 to A3 puts 5.12 V (29.2 V bus) on a pin with a 4.0 V absolute maximum; no clamp there in the decision | Owner decision names 4 x 6.49 kOhm and two BAT85 only | the owner of the design or the electrical lead: accept, or take proposal 1 or 2 of section 3.2 |
| B-4 | Lost analog GND of BK1 puts the same on four pins | as B-3 | the owner of the design or the electrical lead: proposal 3 of section 3.2 |
| B-5 | Resistors and routing on the IFX007T shield (47 kOhm / 10 kOhm on all of A0 to A3, IS resistor, IS outputs joined on A4, A5 as filtered A4, series parts on IN and INH, board size, terminals) | Infineon user manual is behind the maker login | the electrical lead (has or can open the manual; gate 2 measures the 10 kOhm) |
| B-6 | PB3 as JTDO/SWO: when the pin drives after reset, debug halt and with SWO on; SB15 ties it to the ST-LINK | RM0440 not opened; needs the firmware start-up code | embedded firmware engineer (WP6), then gate 3 |
| B-7 | Hall inputs, Hall 1 and Hall 2: PA8 and PA9 as in firmware #30; confirmation is with the electrical lead (data of the owner of the design for package rev 4.6 issue 6; before it, the input of the electrical lead of 24 Dec 2026: the two lines go to 5 V tolerant pins that he chooses; this file names no pin of its own); open collector or not; a Hall node needs three connections (cable core, pull-up lead, pin terminal), which one terminal per lead does not give; Hall +5 V and GND need a 5V and one more GND terminal | DOLD pin-out and levels (V-09d); the pins, to be set by the electrical lead | the electrical lead (pins); the firmware engineer for the timer inputs on the pins that he names; cable harness engineer for the landing of the Hall cable |
| B-8 | Hall pull-ups RH1, RH2: answered by the electrical lead on 29 Dec 2026: fitted on every lift from the start, on the 3.3 V block (section 1.0). Left over: the levels on the delivered unit | V-09d | the electrical lead |
| B-9 | Button "General" on A5 and the LED on D13 of the DFR0131 (record of issue 7): both fall away with it (section 1.0); whether the DFR0060 has a button or an LED on a pin: look at the delivered board | maker board feature | the electrical lead |
| B-10 | Header format of the DFR0060 halves against the IFX007T pin strips (the DFR0131 has 6 and 8 pins, before Uno R3: record of issue 7) | to confirm on the delivered unit | the electrical lead (gate 1) |
| B-11 | Lead length, lead diameter and maker number of the resistors and BAT85 (the BAT85 data used here is the Vishay BAT85S). The length each lead needs is in the mechanics paper, table of lead lengths (section 1.6) | BOM 6.05 and the eBOM proposal v5.6 name the form (metal film 0207, 1 %; BAT85 in DO-35) without a maker number; no lead length in a document at hand | procurement manager for BOM v5.6 (parts with leads long enough for the table); the electrical lead confirms the parts bought at gate 1 |
| B-12 | Minimum order quantity of the PTFIX blocks is 20 pc per article; the prototype set names 3 + 1 + 1 | Phoenix packing unit | procurement manager |
| B-13 | Wire cross section of W1 to W5: 0.75 mm2 with ferrule (electrical lead, cable list draft 4). Open: the wire range of the shield terminals | not published for the DFR0060 | the electrical lead (gate 1) |
| B-14 | V-09a upper criterion (2.80 V at 35.7 V) has no margin at the 1 % tolerance corner (2.810 V) | criterion was written for 3.9 kOhm | the electrical lead |
| B-15 | Leads on the morpho pins (C24 supply on CN7-6 and CN7-8, CAN cores of LB-12 on CN10-12 and CN10-14; solder audit row SA-008): landings and their room in section 1.7. Recommended: two crimp housings 1 x 2 from the lid side (M1), the 3V3 and GND cores of LB-12 on block poles. With the assumed 80.5 mm DFR0131 no landing has room: 2.6 mm above the pin tips, 1.4 mm below | whether the delivered shield covers the four pins; type of LB-12; joint of the 0.5 mm2 cores of C24 to the lead of the housing | the landing itself: to confirm by the electrical lead; the electrical lead at gate 1 (pins covered or free); cable harness engineer (lead type, joint, ties); 3D printing engineer (room and step in the mechanics paper); the owner of the design and the electrical lead if the pins are covered (ways out of section 1.7.5 item 4) |
| B-16 | Fallbacks 1 to 3: terminal lists and stacking not published; fallback 3 needs a named socket lead for the morpho pins (a candidate is the housing of section 1.7.3, M1) | maker data missing | procurement manager and the electrical lead when a fallback is called |
| B-18 | Power terminals of the IFX007T and the ends of C16, C53 and the motor lead (section 1.8): type, conductor range, ferrule, board edge and entry side of the terminals; name of the GND terminal for the negative core of C16; motor cores on U and V (HOLD: the pins 1 and 8 that the electrical lead reported for the direction are not confirmed, section 1.8; the landing on U and V is answered on 29 December 2026: yellow to U, grey to V, found with a meter and never by pin number); cores of C53 | Infineon user manual behind the maker login; schematic v2 shows "J3 VBAT" only | the electrical lead on the delivered unit (gate 1); cable harness engineer for the ends and ties; 3D printing engineer for place and way after the measurement |
| B-19 | Record of issue 7 (terminals of the DFR0131; for the DFR0060 section 1.0 holds, table rows 7 and 8): RP2 and RP3 reach their GND terminals JP2-4 and JP2-5 only round an end of the board (section 1.6) | lead length of the bought resistors not on record; place of JP3 and JP6 on the delivered shield not known | the electrical lead at gate 1; if no GND terminal of the shield can be reached, the electrical lead decides (a GND block pole shares one feed among enable pull-downs and is not proposed) |
| B-20 | Supply input of the lift controller if the morpho pins are covered: E5V needs CN7-6; the ways S1 (USB connector) and S2 (VIN terminal, 7 V to 12 V) change the supply (section 1.7.4) | decision on the landing (B-15) | the electrical lead |
| B-21 | Withdrawn in issue 12 of this file (package rev 4.6 issue 5). The point named the variant and revision of the boards of the alternative lift controller board of issue 4. Approval of issue 4 superseded in issue 5, G491RE only (input of the electrical lead of 24 Dec 2026). What is looked at on the delivered NUCLEO-G491RE stays in gates 1 and 6 of section 6 | nothing | withdrawn; the author of the open points register for its entry |
| B-22 | Withdrawn in issue 12 of this file (package rev 4.6 issue 5). The point named a firmware build for the alternative lift controller board of issue 4. Approval of issue 4 superseded in issue 5, G491RE only (input of the electrical lead of 24 Dec 2026) | nothing | withdrawn; the author of the open points register for its entry |

Note of issue 8: what row B-15 above says about the DFR0131 is the record of issue 7. The DFR0131 is no longer used; the screw shield of issue 8 is the DFR0060 (section 1.0). Whether the DFR0060 leaves the four pins free is not known: item 5 of section 1.7.5 decides it on the delivered unit.

What was not done in this file: no model change, no drawing, no BOM edit, no firmware change. No fallback drawing exists (section 5, sentence under the table); the published sizes for one are in 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 7. The drawings follow after the delivered boards are measured (decision A7 of the owner of the design, open point OP-329). The Infineon shield manual, RM0440 and the PTFIX GY data sheet were not opened.

Written by the senior electronics engineer of the design team, 2026-12-20 18:06
Updated by the same author, 2026-12-20 18:09: GND count lines for 7 and 9 terminals, empty terminals (AREF), sources of the RD and P-CO data sheets, open point B-1 with both reseller sizes.

## Corrections

Correction 1, 2026-12-20 18:23, by the author, after the review of 12_Electrical_drafts/G491RE_port_notes_rev4.6.md section 4.5 (embedded firmware engineer).

What was wrong: sections 3.1 to 3.3 and two lines of the checklist in section 6 used VDD + 0.3 V = 3.6 V (DS13122 Table 17) as the operating limit of the ADC pins. That limit applies to a TT pin that is not used as an analog input. With the ADC input active the limit is min(VDDA, VREF+) + 0.3 V (ST AN4899 Rev 4, section 5.2.1 for TT_a, section 5.2.2 for FT_a; I read both sections in the copy the firmware engineer opened). On this board VDDA = 3.3 V and VREF+ = 3.25 V as shipped (UM2505 Rev 7 section 7.6.3: JP8 on [1-2] by default, SB14 not fitted; 3.258 V by the formula of the manual), so the limit is 3.55 V.

What I changed (the calculation was run again: adc_overvoltage_calc.py (project record) and .txt):

| Place | Before | Now |
|---|---|---|
| Section 3.1, input table | VDD and VDDA 3.3 V; VREF+ 3.25 V | same values with their sources; new row "operating limit with the ADC active 3.55 V" |
| Section 3.1, limits | operating limit 3.6 V | 3.55 V for A0 to A5 |
| Section 3.2, table, middle column | current into a node at 3.6 V: 0.074 / 0.185 / 0.244 / 0.323 mA | into a node at 3.55 V: 0.080 / 0.191 / 0.250 / 0.329 mA |
| Section 3.2 (a) | operating limit passed at a bus of 20.5 V | at 20.2 V |
| Section 3.2 (b) | 0.74 mA into four nodes at 3.6 V | 0.76 mA into four nodes at 3.55 V |
| Section 3.2, proposal 1 | "below 3.6 V" at 29.2 V and 32 V | below 3.55 V up to a bus of 33.1 V; 3.83 V at the 35.7 V test point (new line, was not stated before) |
| Section 3.2, proposal 2 | pin at 3.54 to 3.62 V | same values; now stated: up to 0.07 V above the operating limit |
| Section 3.2, V-09a paragraph | "the pin limit of 3.6 V is far away" | 3.55 V |
| Section 3.3, table and "Against the limits" | above the operating limit by up to 0.1 V (0.2 V) | by up to 0.15 V (0.25 V with three outputs); a clamp to the 3.3 V rail holds 3.55 V only up to about 0.1 mA |
| Section 3.3, A5 (PC0) | limit with the ADC active: open question | 3.55 V (AN4899 section 5.2.2) |
| Section 6, V-09b line | 3.6 V | plan text kept, 3.55 V added as the value to record against |
| Section 6, gate 4 optional step | below 20.5 V, under 3.6 V | below 20.2 V, under 3.55 V |

What did not change: the absolute maximum (4.0 V, DS13122 Table 14) and every result that rests on it (an open trim breaks it from a bus of 22.8 V; DC1 keeps A4 below it); the PB4 pull-down values (the internal pull-up goes to VDD); the V-09a values; the ADC full scale (3.25 V, 42.1 V at the bus) which the file already used; the wiring table, the assembly order, the fallbacks; 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md.

New open point B-17: the criterion of V-09b in the validation plan reads "above 3.6 V". With the ADC active the limit on this board is 3.55 V. Whether the plan line becomes 3.55 V: to confirm by the electrical lead; the change belongs to the writer of the validation plan (BOM v5.6).

Status of the proposals in this file: Prototype candidate. Nothing was measured.

Written by the senior electronics engineer of the design team, 2026-12-20 18:23

Correction 2, 2026-12-21 01:00, by the author, after the review of the mechanics paper by the assembly engineer (review_liftbox_mech_by_assembly.md (project record), 13 findings) and the ruling of the system architect of 21 Dec 2026. Line numbers of the review record refer to the copy before this correction: liftbox_B.md.before_A46_20261221_0050 (project record).

Finding, where changed:

| Finding | What the review found in this file | Where changed |
|---|---|---|
| A46-01, order of assembly | section 4 wired the stack "before the box", plugged the shield first and seated the stack at the end; this cannot be built | Section 4 rewritten: it cites section 7 of 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md for the one order and keeps the electrical sequence (which lead on which terminal, checks before the IFX007T is stacked, field cables, checks before power). Title of the file and of section 4 changed |
| A46-02, lead lengths | lead length not on record (old line 80, B-11); RP2 and RP3 cross the board; a "wire link" for a short lead names no joint without solder | New section 1.6: rules (one lead per terminal, ferrules on the wires, no joint in a lead, no wire link, a wire that is too short is made new, a part that does not reach is replaced), lead list with "length from the mechanics paper, table of lead lengths" in every row, note on RP2 and RP3. B-11 rewritten, B-19 new. This file never named a wire link; the remedy is ruled out here in words. Figure B-1: "coloured lines" in place of "coloured links" |
| A46-03, leads on the morpho pins | B-15 said "not part of this file" | New section 1.7: what is on the pins, which signal has a screw terminal, landings M1 to M5 with part, room and result, supply ways S1 and S2, recommendation and the point where the file stops. B-15 rewritten, B-20 new. One line added to section 1.5 and one to gate 1 in section 6 |
| A46-05, power terminals of the IFX007T, ends of C16 and C53 | not in this file | New section 1.8: which core on which terminal by the records; type, conductor range, ferrule and entry side "to confirm on the delivered unit" (no maker document readable). B-18 new. One line added to gate 1 in section 6 |
| A46-07 and A46-13, sentence "the terminals of the DFR0131 lie under the IFX007T" (old line 201) | differs from the mechanics paper (rows outside the outline by 5.75 and 6.35 mm) | Section 4, rules: sentence withdrawn; the rule "wired before the IFX007T is stacked" and the service rule (supply off, power wires off first) stay; work on a row with the IFX007T in place: to confirm by the electrical lead |
| A46-09, envelope of the terminal rows | no source line in 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md | Not in this file: line added in 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 2 and section 5 (assumed value of the mechanics paper; to confirm on the delivered unit) |
| A46-06, gap of 1 mm between the PTFIX blocks | asked for the source | Not in this file: note in 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md section 6 (planning allowance of that file, not a maker value) |

What did not change: the wiring table (sections 1.1 to 1.5 except the one added line), sections 2 and 3, the fallbacks, gates 2, 3, 4, 6 and 7, Correction 1. No pin, no terminal and no function of the stop chain, of the bridge enable or of the lift permit was moved or re-assigned. Web requests of this correction: the four maker pages and the one address without a result named at the top of the file; nothing was saved from the web.

Status: Prototype candidate. Nothing was measured.

Written by the senior electronics engineer of the design team, 2026-12-21 01:00

Correction 3, 2026-12-21 03:21, by the author, on the order of the system architect of 21 Dec 2026 03:18: the wiring choices A, B, C of the ground terminals are called "alternative A", "alternative B", "alternative C". Changed: the word used before is replaced by "alternative" in 35 places on 21 lines (section 1 before 1.1, sections 1.1, 1.4, 1.5, 1.6, 1.7.2, 4, 6 and 7), in its lower case, capital and plural forms. Reason: the word used before, followed by the letter A, is a forbidden string of release test T10 (old name of a robot configuration). Nothing else changed: no value, no pin, no terminal, no pole and no function; the meaning of A, B and C is the one of section 1.5. The copy before this correction is liftbox_B.md.before_T10word_20261221_0321 (project record).

Written by the senior electronics engineer of the design team, 2026-12-21 03:21

Correction 4, 2026-12-21 04:05, by the author, on the order of the system architect of 21 Dec 2026 04:01 (decision K46-33 item 6, finding PO46-08 of the acceptance by the Product Owner: fallback drawings of lift box B do not exist; the wiring drawings of the three fallbacks are not drawn in this run, because the count and the height of the terminals of DFR0224 and DFR0060 are not published). Changed: section 5, one sentence added under the table (no drawing exists; what has to be measured or read on a delivered unit before one can be drawn); section 7, in the paragraph "What was not done in this file" the sentence on the fallback drawings now says that none exists. Nothing else changed: the table of section 5, its column "Size for the fallback drawing" and every value stand as before. The copy before this correction is liftbox_B.md.before_K46-33_20261221_0405 (project record).

Written by the senior electronics engineer of the design team, 2026-12-21 04:05

Correction 5, 2026-12-21 09:52, by the author, issue 6 of this file for package rev 4.6 issue 2 (order of the system architect of 21 Dec 2026): decision A7 of the owner of the design: the wiring drawings of the fallbacks of lift box B come after the delivered boards are measured (open point OP-329); closed for this run. Changed: section 5, one sentence added after the sentence under the table; section 7, one sentence added in the paragraph "What was not done in this file". Nothing else changed. The copy before this correction is liftbox_B.md.before_i2_A7 (project record).

Written by the senior electronics engineer of the design team, 2026-12-21 09:52

Correction 6, 2026-12-22 15:06, by the author, issue 7 of this file for package rev 4.6 issue 3 (order of the system architect of 22 Dec 2026 on the additions of the owner of the design of 22 Dec 2026): section 1.8 states the bench evidence of the electrical lead on the direction of the lift motor pins (+24 V on pin 1 and 0 V on pin 8 = up; not witnessed by the design team) in the row of the motor lead and in one paragraph below the table; open point B-18 points to it. The question on the direction is answered by that statement; which core lands on U and which on V stays to confirm by the electrical lead. No status word was raised; no wiring, pin assignment, value or bench check changed. (Superseded in package rev 4.6 issue 8, 30 December 2026: the pins 1 and 8 are on HOLD, section 1.8, and the direction is not answered by pin numbers.)
Written by the senior electronics engineer of the design team, 2026-12-22 15:06

Correction 7, 2026-12-22 15:15, by the author, issue 8 of this file for package rev 4.6 issue 3 (ruling of the system architect of 22 Dec 2026): directly after the statement of gate 3 of the bench checks one paragraph states, word for word, what the electrical lead uses as the supply for bench tests of the lift (statement passed on by the owner of the design on 22 December 2026). Gate 3 keeps its words "lift motor connected through a current-limited supply" and its five check lines. This file does not judge whether the supply of the statement is a current-limited supply: no rating of that supply is on record with the design team. One question to the electrical lead stands in the same place. No status word was raised; no wiring, pin assignment, value or check line changed.
Written by the senior electronics engineer of the design team, 2026-12-22 15:15

## Issue 5: the lift controller is the NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026)

Issue 12 of this file, for package rev 4.6 issue 5. Words only. Nothing was built, measured or powered by the design team. No enable, brake, E-stop, watchdog or lift-permit logic is written or changed here, and this file chooses no pin, no terminal and no value.

Source of what is entered: the inputs of the electrical lead of 24 Dec 2026, as the owner of the design passed them on in his order for package rev 4.6 issue 5 (decision of the owner of the design, frozen).

1. The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). The approval that is superseded is decision A7 of the owner of the design of 23 December 2026 (decision K46-49); issues 9 and 10 of this file had entered it. No other controller board is offered in this file, neither as lift controller nor as alternative nor as fallback.
2. Board and shield stay the same: the NUCLEO-G491RE with the screw shield DFR0131 (record of issue 5) and the IFX007T shield, as sections 1 to 6 describe them. No wire, terminal, part value, solder bridge, status word or bench check of sections 1 to 6 changes.
3. One exception, approved by the owner of the design: the two lift Hall sensor inputs go to 5 V tolerant pins that the electrical lead chooses. Since package rev 4.6 issue 6 (issue 14 of this file) both Hall lines read "PA8 and PA9 as in firmware #30; confirmation is with the electrical lead": the two pins are data of the owner of the design for package rev 4.6 issue 6, and the design team chose no pin and did not read the firmware. This file names no pin of its own and proposes none. Places of this file that carry the words: section 1.4 (paragraph on RH1 and RH2), section 1.6 (row RH1, RH2 of the lead list), section 4 (field cables, item 2), section 7 (open points B-7 and B-8).

Taken out of this file in issue 12: the section of issue 4 that compared the two boards (I4.1 to I4.9: sources, the board, pin table, solder bridges and jumpers, shield stack, mechanics, differences D1 to D8, item for the software lead, points to confirm on the delivered unit). The open points B-21 and B-22 of section 7 read "withdrawn". The text of issue 4 stays on record in package rev 4.6 issue 4 and in the copy liftbox_B.md.before_i5_09 (project record); it is no part of package rev 4.6 issue 5.

Where the Hall inputs stood in this file before issue 12, for the record: no issue of this file put a Hall input on PB2. Sections 1.4, 1.6, 4 and 7 said "not assigned" and quoted schematic v2 sheet 6 ("Hall 1/2 pins: HOLD", "Hall 1 / 2, unassigned"). The section of issue 4 listed PA9, PA10 and PA8 as candidates of the firmware paper, on HOLD; that row is taken out with the section. The pin name PB2 stands in one paper only, the notes on the port of the firmware (12_Electrical_drafts/G491RE_port_notes_rev4.6.md, section 1.2), as one of the TIM5 channel pins of the 64-pin package of the earlier MCU and not as an assigned input. Which document of the electrical lead carries PB2 as the Hall input is a question to the electrical lead.

Not done: no firmware was read, written or built; no board was seen; no BOM, drawing, model, register or guide was edited by this file. The lines that other authors take out are listed in two working records of the design team outside this package: the record of the withdrawn lines of issue 4 in wp2 (project record) (state of issue 5) and i5_09_fragments.md (project record).

Correction 8, 2026-12-23 17:59, by the author, issue 9 of this file for package rev 4.6 issue 4 (an order of the system architect): the section of issue 4 on the alternative board was new; rows B-21 and B-22 were new in section 7; one line in the head of the file. Nothing else changed. (The section and the two rows were taken out in issue 12, Correction 11.)
Written by the senior electronics engineer of the design team, 2026-12-23 17:59

Correction 9, 2026-12-23 22:43, by the author, issue 10 of this file for package rev 4.6 issue 4: words only, five places. (1) Head line of issue 9, (2) first line of the section of issue 4 on the alternative board and (3) the paragraph on the reason before its first subsection: the source is named as decision A7 of the owner of the design of 23 December 2026 and as his design changes 2 and 10 for package rev 4.6; (4) row B-22 of section 7 and (5) its subsection on the mechanics: another word in place of one that reads like an order inside the design team. One line in the head of the file. No value, pin, verdict or open point changed. (The section and row B-22 were taken out in issue 12, Correction 11.)
Written by the senior electronics engineer of the design team, 2026-12-23 22:43

Correction 10, 2026-12-24 00:22, by the author, issue 11 of this file for package rev 4.6 issue 4 (remark C12 of the independent safety review of package rev 4.6 issue 4): words only, section 6, gate 3, two places. (1) The first line of the gate ends "lift motor connected; whether a current limit is used here is a question to the electrical lead" (was: "lift motor connected through a current-limited supply"). (2) The paragraph below it says that the ruling of the owner of the design of 23 December 2026 names the first stroke of the bare lift only, that gate 3 puts the supply on the controller stack, that note 3 of sheet 6 of the schematic v2 of the electrical lead stands beside the ruling, and asks the electrical lead whether a current limit is used for this gate (open points register OP-169; was: "which current limit is set for this gate?"). The statement of the electrical lead on his bench supply is unchanged, word for word. The five check lines of gate 3 are unchanged. One line in the head of the file. No value, pin, status word or open point changed.
Written by the senior electronics engineer of the design team, 2026-12-24 00:22

Correction 11, 2026-12-25 03:32, by the author, issue 12 of this file for package rev 4.6 issue 5 (order of the system architect of 25 Dec 2026 on the inputs of the electrical lead of 24 Dec 2026): words only. (1) The section of issue 4 on the alternative lift controller board is taken out; in its place stands the section "Issue 5: the lift controller is the NUCLEO-G491RE only", with the sentence "Approval of issue 4 superseded in issue 5, G491RE only (input of the electrical lead of 24 Dec 2026)". (2) Rows B-21 and B-22 of section 7 read "withdrawn". (3) Hall lines: section 1.4, the row RH1, RH2 of section 1.6, item 2 of the field cables in section 4 and rows B-7 and B-8 of section 7 read "pin to be set by electrical lead" in place of "not assigned" (since issue 14 of this file, Correction 13, the Hall lines read "PA8 and PA9 as in firmware #30; confirmation is with the electrical lead"); one question on RH1 and RH2 is added to B-8. (4) The head lines of issues 9 and 10 and Corrections 8 and 9 name the section of issue 4 by what it was, not by its title. One line in the head of the file. No wire, terminal, part value, solder bridge, status word or check line changed; no pin named. The copy before this issue is liftbox_B.md.before_i5_09 (project record).
Written by the senior electronics engineer of the design team, 2026-12-25 03:32

Correction 12, 2026-12-25 11:00, by the author, issue 13 of this file for package rev 4.6 issue 5 (an order of the system architect of 25 Dec 2026; finding F11 of the technical writer; input of the electrical lead of 24 Dec 2026: NUCLEO-G491RE only): words only, three places. (1) Section "Issue 5: the lift controller is the NUCLEO-G491RE only", item 1: the sentence on the superseded approval stands word for word as the technical writer prints it in the package; the half sentence that named the board of that approval as an alternative board is taken out, and one sentence says that no other controller board is offered in this file, neither as lift controller nor as alternative nor as fallback. (2) Head line of issue 9: the copy before that issue is named as the backup made before issue 9, not by its file name. (3) Paragraph "Not done" of the same section: the record of the withdrawn lines of issue 4 is named by what it is, not by its file name. One line in the head of the file. No wire, terminal, part value, solder bridge, status word or check line changed; no pin named. The copy before this issue is liftbox_B.md.before_i5_26 (project record).
Written by the senior electronics engineer of the design team, 2026-12-25 11:00

Correction 13, 2026-12-26 17:40, by the author, issue 14 of this file for package rev 4.6 issue 6 (ordered by the system architect on 26 Dec 2026 after the independent safety review of package rev 4.6 issue 6; ruling of the system architect of 26 Dec 2026 17:26 on where the words on the Hall pins stand): words only, seven places. The two Hall lines of the lift read "PA8 and PA9 as in firmware #30; confirmation is with the electrical lead" in place of the words of issue 12 for a pin that is not set. The two pins are data of the owner of the design for package rev 4.6 issue 6 (the instruction of the owner of the design for issue 6 names them: Hall inputs on PA8 and PA9 as in firmware #30, lift controller frozen); the design team chose no pin, did not read the firmware and measured nothing. (1) Section 1.4, paragraph on RH1 and RH2; the sentence behind it now ends "no pin of its own". (2) Section 1.6, row RH1, RH2 of the lead list. (3) Section 4, field cables, item 2; it ends "nothing is landed before he has confirmed the pins" (was: "before he has set the pins"). (4) Section 7, row B-7; "this file names no pin of its own". (5) Section "Issue 5: the lift controller is the NUCLEO-G491RE only", item 3. (6) Head line of issue 12 and (7) Correction 11: the words of issue 12 stay there as the record of that issue, and the words of this issue stand beside them. The cable table and the wire list map of the harness are frozen as package rev 4.6 issue 5 and keep their sentence that schematic v2 does not assign the two pins (HOLD); that sentence stays true. One line in the head of the file. No wire, terminal, part value, solder bridge, pin of another signal, status word or check line changed. The copy before this issue is liftbox_B.md.before_i6_41 (project record).
Written by the senior electronics engineer of the design team, 2026-12-26 17:40

Correction 14, 2026-12-26 20:28, by the author, issue 15 of this file for package rev 4.6 issue 6 (ordered by the system architect on 26 Dec 2026): words only, three places. (1) Head line of issue 14 and (2) first bracket of Correction 13: the source of issue 14 reads "ordered by the system architect on 26 Dec 2026 after the independent safety review of package rev 4.6 issue 6"; the numbers of the working papers of the design team that stood there are taken out. (3) Correction 13: the source of the two Hall pins reads "the instruction of the owner of the design for issue 6 names them". One line in the head of the file. No wire, terminal, part value, solder bridge, pin, section, status word or check line changed. The copy before this issue is liftbox_B.md.before_i6_issue15 (project record).
Written by the senior electronics engineer of the design team, 2026-12-26 20:28

Correction 15, 2026-12-30 01:12, by the author, issue 16 of this file for package rev 4.6 issue 8 (round of the electrical lead of 29 Dec 2026, approved by the owner of the design). (1) New section 1.0: screw shield DFR0060 in place of the DFR0131, with the table of wires and parts by terminal from cable list draft 4, the words on the CAN pair ("pending, per draft PR #30") and one question on the boot pin. (2) RH1 and RH2 on every lift: section 1.4 (table and paragraph), section 1.6 (row RH1, RH2), section 4 (step 7), section 7 (row B-8). (3) Section 6, check V-09d in the words of the electrical lead. (4) Section 5, fallback 2: marked as the shield of the design. (5) Section 7, rows B-9 and B-13. (6) Section 1.8 and gate 1: wire size of C16, 0.75 mm2, with the breaker of 10 A. Not changed: every row of the bridge inputs, of the supply and of the CAN pair of the lift controller, and the connection cells of C16. Nothing was measured.
Written by the senior electronics engineer of the design team, 2026-12-30 01:12

Correction 16, 2026-12-30 02:51, by the author, for package rev 4.6 issue 8 (rulings S23 and S28 of the system architect of 30 Dec 2026): HOLD on the lift plug. No pin number of the lift plug is confirmed; no voltage goes on it before the electrical lead has found and labelled the two motor wires (yellow, grey) with a meter on the delivered lift. Changed: section 1.0 (table rows 21 to 24), section 1.8 (HOLD with the two sources side by side), section 4 (field cables), section 6 (checks V-09d, V-09e and V-09f) and section 7 point to this HOLD. Not changed: wires, parts, values, every row of the bridge inputs, of the supply and of the CAN pair. Nothing was measured.
Written by the senior electronics engineer of the design team, 2026-12-30 02:51

Correction 17, 2026-12-30 04:18, by the author, for package rev 4.6 issue 8 (rulings S4 and S43 of the system architect of 30 Dec 2026): words only. Persons are named by their role (section 3.2 and rows B-3, B-4 and B-15). Lines that describe the DFR0131 carry the words "record of issue 7"; the bench steps and bench checks name the DFR0060, which is the shield that is delivered (sections 4 and 6, gate 1; row B-10). The table of section 1.1 stays word for word, with the DFR0131 in its head: it holds rows of the safety path. Not changed: wires, parts, values, every row of the bridge inputs, of the supply and of the CAN pair. Nothing was measured.
Written by the senior electronics engineer of the design team, 2026-12-30 04:18

Correction 18, release date 2026-12-30, by the author, for package rev 4.6 issue 8: one pointer to the open point OP-527 before the list "Checks before power" of section 4. No step, value or connection is changed.
Correction 19, release date 2026-12-30, by the author, for package rev 4.6 issue 8: one note line below each of the tables of the sections 1.1 and 1.7.2 (record of issue 7; the shield of issue 8 is the DFR0060). The heading and the column name of section 1.7.2 have the words of issue 7 again. Row M1 of section 1.7.3, item 4 of section 1.7.5 and row B-15 have their words of issue 7 on the shield again, each with a note line. No row, value or connection is changed.
Written by the senior electronics engineer of the design team, release date 2026-12-30
