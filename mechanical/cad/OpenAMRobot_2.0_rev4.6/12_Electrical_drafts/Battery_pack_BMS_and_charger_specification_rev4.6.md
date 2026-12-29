# Battery pack, BMS and charger specification (OAMR2-DOC-031)

> This paper is new in package rev 4.6 issue 4: a DRAFT for the electrical lead, PRELIMINARY and not released for build; its section 8 is the requirement to the pack supplier, and the points of its section 9 are open and wait for the electrical lead.

> State in package rev 4.6 issue 4: DRAFT for the electrical lead and for the pack supplier. Not released for build and not a basis for making, cutting or wiring. The battery line of the electrical BOM is on HOLD (pack supplier, pack drawing). Nothing was built, measured or powered by the design team. A test is described here, never claimed as passed. No value in this paper is new: each one carries its source, and a figure that no source gives stands in the table "Open" (section 9).

Paper of the design team, written 23 December 2026 for package rev 4.6 issue 4 (decisions A4 and A9 of the owner of the design of 23 December 2026). Readers: the pack supplier, the electrical lead, the Use Case 1 team, the cable harness engineer, the author of the BOM. Brought on the same day to the harness and the BOM proposal of issue 4: the leads of section 4.2 and the link cable of section 6 are quoted from them as they stand. Wording corrected on 24 December 2026 after the independent safety review of issue 4: one name for the switch -QS1 (the name of the protection schedule), the lugs of the link cable (section 6), one wording for the cell overvoltage (section 4.3), one line on the BMS settings in the delivery state (8.1); section 9 names the entries of the open points register of this issue. No value was added or changed.
Valid for both configurations of the package, A1 and B1: the battery, the BMS and the charger are the same ([MBOM], sheet Purchased mechanical, row BMS: quantity 1 and 1).
This paper describes parts, leads and a delivery state. It does not write or change any logic of the BMS, of the charge path, of a cut-off or of the stop circuit.

Changed in package rev 4.6 issue 7 (2026-12-28 03:45, senior electronics engineer of the design team; words only; owner decisions of 27 Dec 2026): (a) the port of the BMS is described as its CAN port, with the two pins of the other serial bus not connected; that bus is not used anywhere in the robot (sections 4.1, 4.2, 4.4, section 9 row 3). (b) Whether pin 3 ISO_GND joins the reference of the CAN board of CAN2 is a question for the electrical lead. (c) Charging is manual only: the Daly charger 500GB2420 is plugged by a person into the SB50 inlet PWR-019 (section 5); no other way of charging is prepared in the robot. This paper carried no text on another way of charging, so nothing was taken out of it. (d) The warning of the electrical lead of 24 Dec 2026 stands in section 5, row "Charge path in the robot", and now names the breaker: the charge inlet and breaker -Q17 can be live with key switch -QS1 off; since 29 Dec 2026 section 11, row 6, prints it in full too, and both places say that breaker -Q17 off is no dead state of the charge path. No logic of the BMS, of the charge path, of a cut-off or of the stop circuit is written or changed.

Changed in package rev 4.6 issue 5 (25 December 2026, senior electronics engineer of the design team; words only): the inputs of the electrical lead of 24 Dec 2026 are entered as his statements, each with the words "input of the electrical lead of 24 Dec 2026". The design team sets no value and chooses no threshold, terminal or connector: where he gave no value the text says "to be set by the electrical lead". The inputs: (a) Daly, revision 3 of the lead data: P- lead M6 at the BMS end; B- lead M8 at both ends; 4 AWG cable rated at least 105 deg C; the charger lead comes with bare ends and gets its own crimped connector; the CAN leads stay open (sections 4.2 and 5; section 9, rows 1 to 4 and 17). (b) Voltages: BMS overvoltage 3.50 V per cell (28.0 V for the pack), charger 27.6 V (sections 2, 4.3 and 5; section 9, row 5). (c) The pack arrives ready-made from a battery shop; nobody on our side welds or solders cells; Botshare puts the pack into the printed battery box, fits the Daly BMS, connects the balance, NTC and power leads, does the first charge and writes the pack test record. With (c) the paper is split into two parts (next section). The section numbers of issue 4 are kept, because the open points register cites them. Where a text of issue 4 was replaced, it is kept as "Earlier text" or named as the state of issue 4.

Changed on 25 December 2026 after the independent safety review of issue 5 (senior electronics engineer of the design team; words only, no value added or changed): (1) the gate of issue 4 on the record of the pack is kept as a rule of issue 5: "A pack without its pack test record is not connected to the robot" (section 11; named in 8.1 and 8.2); the question whether the battery shop must also deliver a record of its own with each pack is new (section 9, row 23; open points register OP-480); (2) section 9, rows 19 to 22 name their entries of the open points register, OP-471 to OP-474, with owner and date as the register gives them; (3) section 9, row 5 carries one statement on the tolerance of the charger voltage, with its source, and names the register entry OP-455; it stands in the place of the sentence that began "For his judgement".

## The two parts of this paper (from package rev 4.6 issue 5 on; input of the electrical lead of 24 Dec 2026)

| Part | What it is | Where it stands |
|---|---|---|
| Part (1) | What the battery shop delivers: the specification that the shop gets. The "pack supplier" of this paper is this battery shop; it is not named | sections 2 and 3 (cells, pack, the two blocks) and section 8.1 (state in which the pack is delivered) |
| Part (2) | What Botshare does with the delivered pack: puts it into the printed battery box, fits the Daly BMS, connects the balance, NTC and power leads, does the first charge, writes the pack test record | section 11 (the work), with the parts of sections 4 (BMS and its leads), 5 (charger), 6 (link cable) and 7 (main fuse F0) and the content of the record in section 8.2 |
| Both parts | Sources, open points, limits of this paper | sections 1, 9 and 10 |

The steps of part (2), one action per step, are handed to the author of the assembly guide as a numbered block (project record i5_09_battery_steps_for_guide.md, a file of the design team outside this package).

## 1. Sources

| Tag | Source | What is taken from it |
|---|---|---|
| [Q22] | supplier data of 22 Dec 2026 (Daly), passed on by the owner of the design on 23 Dec 2026. The supplier file is not with the design team; its content is the statement of the owner of the design | BMS, leads, charger as stated by the supplier (sections 4 and 5) |
| [BOM54] | Electrical BOM 7.17-K v5.4 of the electrical lead (17 Dec 2026): sheet BOM, lines 1.01 to 1.08, 8.01.2, 9.01 to 9.03; sheet Notes; the two sheets of changes (v5 to v5.3, v5.3 to v5.4). The sheets of changes record the Daly specification A12 of 27 Nov 2026 for the DL-R10K-FTJ, the Daly specification of the charger series 500GB, V1.0 of 16 Mar 2026, and statements of the maker of 15 and 17 Dec 2026. Neither specification file is with the design team: the values are those that the electrical lead recorded | pack, cells, BMS data and protections, charger data, fuse |
| [BOM56] | Electrical BOM v5.6, proposal of the design team (06_BOM), in its state of issue 4: lines 1.01 to 1.08, PWR-002-PL, PWR-002-BL, 1.02.1, 1.02.2, 1.03 (PWR-018), PWR-005-L, 8.01.2 (EB-002), 8.01.12 (EB-020), 9.01, 9.02 | lines of the pack, the BMS leads, the link cable, the charger lead, the fuse |
| [MBOM] | Mechanical BOM rev 4.6 (06_BOM), with the row BMS in its text of issue 4: sheets Printed parts, Purchased mechanical, Cables, Electrical cross-check | trays, place of the BMS and of the fuse, cables |
| [SCH] | Schematic v2 of the electrical lead (17 Dec 2026), sheet 1 (main feed) and sheet 3 (CAN) | pack, fuse, switch, BMS, charger voltage, CAN2 |
| [WL] | Wire list rev 4.6 in this folder and the harness cable table behind it, in its state of issue 4: rows C00, C01, C02, C04a, C04b | ends, conductor and state of the battery cables |
| [LC] | Harness row of the link cable C00, issue 4: record of the cable harness engineer of 23 Dec 2026, 21:29 (project record link_cable_i4.md; a project record is a file of the design team outside this package). The same values stand in the row C00 of the harness cable table | every value of section 6 |
| [HOP] | Open points of the harness work of issue 4, H4-01 to H4-09: record of the cable harness engineer of 23 Dec 2026, 22:20 (project record harness_i4_open_points.md). They stand in the open points register of this issue as OP-342 to OP-350 ([REG]); owner of each: the electrical lead | what is open on the cables C00, C04a, C04b and on the lead C71 |
| [PS] | Protection schedule rev 4.6 (DRAFT) in this folder, row F0 and the line of the charge path | place of F0, charge path |
| [PC] | Power calculation rev24 (DRAFT) in this folder, table of inputs | energy, voltage points |
| [REG] | Open points register of this issue, package rev 4.6 issue 4 (OAMR2-DOC-003) | number, owner and date of each open point |
| [EVE] | Product page of the cell LF105 in the store that the site of the maker links as EVEMALL: https://www.evemall.eu/power-battery/prismatic-lfp-cell/lf105 (opened 23 Dec 2026). The site of the maker itself, https://www.evebattery.com/en/prismatic-lfp-cell , prints no value of a cell | cell values |
| [DALY-C] | Daly product page of the 500 W charger, https://www.dalybms.com/daly-charger-500w-multi-device-fast-chargingovercurrent-protection-chargerdaly-bms-compatible-portable-charging-product/ , and the news page of 12 Sep 2025, https://www.dalybms.com/news/daly-launches-new-500w-portable-charger-for-multi-scene-energy-solutions (both opened 23 Dec 2026) | charger: power, input, protection class |
| input of the electrical lead of 24 Dec 2026 | Inputs of the electrical lead of 24 Dec 2026, passed on by the owner of the design in the task for package rev 4.6 issue 5. No file of the electrical lead and no revision 3 file of Daly is with the design team: the content is the statement as passed on | Daly, revision 3 of the lead data; BMS overvoltage and charger voltage; the battery shop and the work of Botshare |

Maker pages that were opened and give no value for this paper: https://www.dalybms.com/smart-bms/ and the page of the K series (neither prints the code DL-R10K-FTJ nor a protection value); the page of the fuse at the site of its maker answered "403 Forbidden". The BMS protections of section 4.3 are therefore the values of the maker specification as the electrical lead recorded them, not values read by the design team in the maker file.

## 2. Cells and pack

| Item | Value | Source |
|---|---|---|
| Chemistry | lithium iron phosphate (LiFePO4) | [BOM54] line 1.01; [SCH] sheet 1 |
| Cell | EVE LF105, prismatic | [BOM54] line 1.01.1; [SCH] sheet 1 |
| Cell, nominal voltage and capacity | 3.2 V, 105 Ah | [EVE] |
| Cell, initial internal resistance | 0.32 mOhm +/- 0.05 mOhm | [EVE] |
| Cell, mass | 1980 g +/- 60 g | [EVE] |
| Cell, width x thickness x height | 130.3 x 36.35 x 200.5 mm | [EVE] |
| Cell, standard charge and discharge | 0.5C / 0.5C (52.5 A, computed from 105 Ah) | [EVE] |
| Cell, temperature | charging -10 to 65 deg C; discharging -35 to 65 deg C | [EVE] |
| Cell, nominal cycles | 5000, to 80 % state of health at 25 deg C and 0.5C / 0.5C | [EVE] |
| Cell terminals | versions with a threaded hole; the version is not chosen | [EVE]; [BOM54] line 1.01.2 "matched to LF105 terminal variant" |
| Series and parallel count | 8 in series, 1 in parallel (8S1P): one system, not two packs | [BOM54] sheet Notes, row PWR-001; [SCH] sheet 1 "2 x 4S EVE LF105" |
| Pack, nominal voltage | 25.6 V (8 x 3.2 V) | [BOM54] line 1.01; [SCH] sheet 1 |
| Pack, capacity | 105 Ah | [BOM54] line 1.01; [SCH] sheet 1 |
| Pack, energy | 2.69 kWh (computed: 105 Ah x 25.6 V = 2688 Wh) | [PC] table of inputs |
| Charge end voltage | 27.6 V (3.45 V per cell), set at the charger. Input of the electrical lead of 24 Dec 2026: charger 27.6 V | [Q22]; [BOM54] line 1.08; [SCH] sheet 1, note 4; [REG] OP-39; input of the electrical lead of 24 Dec 2026 |
| Cell overvoltage of the BMS | Input of the electrical lead of 24 Dec 2026: BMS overvoltage 3.50 V per cell (28.0 V for the pack). Stated once in full in this paper: section 4.3, row "Cell overvoltage" (his input, the values as shipped and the value named earlier for this robot, each with its source). What stays open: section 9, row 5 | section 4.3 |
| Lower voltage point of the design | 20.0 V (2.5 V per cell, under load) | [PC] table of inputs |
| Charge current | 20 A at most, from the charger | [Q22]; [BOM54] line 1.08 |
| Discharge current | BMS of 100 A; main fuse F0 110 A | [Q22]; [BOM54] lines 1.02 and 9.01 |
| Cell, charge and discharge cut-off voltage; highest continuous charge and discharge current | not printed by the source opened | open, section 9 |
| Pack, undervoltage values of the BMS | not on record | open, section 9 |
| Cell restraint | 300 +/- 20 kgf, as recorded by the electrical lead; the document of the cell maker behind it was not opened | [BOM54] sheet Notes, row PWR-028 |
| Pack, mass | 20 to 23 kg, provisional. The eight cells alone: 15.84 kg +/- 0.48 kg (computed from the cell mass) | [BOM54] sheet Notes, row PWR-028; [EVE] |
| Who builds the pack | a pack supplier, to this specification; not named. Input of the electrical lead of 24 Dec 2026: the pack arrives ready-made from a battery shop; nobody on our side welds or solders cells. The pack supplier owns the pack fuse, the links, the taps, the temperature sensors, the insulation and the production drawing ([BOM54]). By the same input Botshare fits the BMS and connects the balance and NTC leads: where the line lies between what the shop prepares on the cells and what Botshare connects is to be set by the electrical lead (section 9, row 19) | [BOM54] line 1.01 and sheet Notes, row PWR-001; input of the electrical lead of 24 Dec 2026 |

## 3. The two trays and how the pack is split

- The pack is split into two blocks of four cells in series (4S, 12.8 V nominal each), with the cells upright. The two blocks are in series and form the one 8S system ([BOM54] line 1.01 "2 x 4S trays"; sheet Notes, rows PWR-001 and PWR-028).
- Each block sits in one printed battery tray of the robot: BT-L rev C on the left (148 x 163 x 75 mm) and BT-R rev G on the right (185 x 140 x 148 mm), both PETG ([MBOM] sheet Printed parts). In the model each block is an envelope whose size is not verified ([MBOM] sheet Electrical cross-check, row PWR-001 / PWR-028). The size of a block follows the delivered cells and the pack drawing, which is not issued ([BOM54] sheet Notes, row PWR-028: "Dimensions are not released").
- Left block: its plus terminal is the plus of the pack (cable C01 to the main fuse F0); its minus terminal carries the link cable C00.
- Right block: its plus terminal carries the link cable C00; its minus terminal is the minus of the pack (lead B- to the BMS). The BMS sits in the holder of the right tray BT-R rev G, under the printed cap BMS-C01 rev C with two clips BMS-C02 rev B ([MBOM] sheets Purchased mechanical and Printed parts).
- Order of the path ([WL] rows C00, C01, C02, C04a, C04b; [SCH] sheet 1): pack minus (right block), lead B- (C04a), BMS, lead P- (C04b), negative stud bar; pack plus (left block), C01, main fuse F0, C02, key switch -QS1.
- The trays are removable ([BOM54] line 1.01.4: "2 removable insulated 4S trays"). How the balance lead and the temperature leads cross from the BMS in the right tray to the left block, and what is opened when a tray is taken out, is not on record: open, section 9.

## 4. BMS Daly DL-R10K-FTJ

### 4.1 As stated by the supplier

"BMS 8S 24 V 100 A with CAN" ([Q22]). Type: Daly DL-R10K-FTJ ([BOM54] line 1.02; [BOM56] line 1.02): smart BMS for LiFePO4, 4 to 8 cells in series, 40 to 100 A, common port (B- and P-), passive balance, Bluetooth built in, two UART ports and one port that carries CAN (the robot uses only the CAN pins of that port, section 4.4). The selection names the choices 8S, 100 A, Bluetooth and the communication option in the words of the row PWR-002, because the specification sheet leaves its selection boxes blank ([BOM54] sheet of changes v5 to v5.3, row PWR-002).
Body 125 x 65 x 13 mm with four holes dia 3.3 ([MBOM] sheet Purchased mechanical, row BMS). One BMS per robot.

### 4.2 Leads

| Lead | As stated by the supplier on 22 Dec 2026 ([Q22]) | BOM and harness of issue 4 | Far end |
|---|---|---|---|
| Temperature (NTC) lead | 1000 mm, included | [BOM56] line 1.02.2: NTC lead 1000 mm, included with the BMS; two sensors, 28 AWG, connector GH1.25 | sensors on the cells, places per the pack drawing |
| Balance lead | 1000 mm, included | [BOM56] line 1.02.1: balance lead 1000 mm, included with the BMS; 8S sampling lead, connector PHB2.0 9-pin with buckle, 24 AWG | the nine taps of the eight cells |
| P- cable (harness row C04b) | 4 AWG, 700 mm | [BOM56] line PWR-002-PL: 4 AWG, 700 mm, included with the BMS. [WL] row C04b: supplied BMS lead 4 AWG, 700 mm, bought with both ring terminals fitted; the route in the model needs 349 mm ([HOP] section 2) | negative stud bar Blue Sea 2127, studs 5/16 inch: ring terminal for stud M8 ([BOM54] line 1.05; [WL] row C04b) |
| B- cable (harness row C04a) | 4 AWG, 200 mm | [BOM56] line PWR-002-BL: 4 AWG, 200 mm, included with the BMS. [WL] row C04a: supplied BMS lead 4 AWG, 200 mm, bought with both ring terminals fitted; the route in the model needs 125 mm ([HOP] section 2) | minus terminal of the right block: stud M6 is on record as requested for the 7 AWG cable; for the 4 AWG cable to confirm by the electrical lead ([WL] row C04a; [HOP] H4-03); terminal size per the pack drawing |

The two cables were raised from 7 AWG to 4 AWG to suit the 110 A fuse F0 ([Q22]). The BOM v5.6 proposal, the harness rows C04a and C04b and the row BMS of the mechanical BOM carry 4 AWG, 700 mm and 200 mm, and 1000 mm for the balance lead and the temperature lead.
Daly, revision 3 of the lead data (input of the electrical lead of 24 Dec 2026; the revision file is not with the design team): P- lead: M6 at the BMS end. B- lead: M8 at both ends. 4 AWG cable rated at least 105 deg C. The charger lead comes with bare ends and gets its own crimped connector (section 5). The CAN leads stay open.
What follows from it for the table above, without a choice of the design team: the P- cable (C04b) has a ring terminal for M6 at the BMS and, as on record before, for stud M8 at the negative stud bar; the B- cable (C04a) has a ring terminal for M8 at the BMS and for M8 at the minus terminal of the right block, so the words "stud M6 is on record as requested for the 7 AWG cable" in the row of the B- cable are the earlier state, and the minus terminal of the pack has to take a ring terminal for M8 (requirement to the battery shop, section 8.1; to confirm by the electrical lead with the pack drawing).
Terminal at the BMS end of the two cables, earlier text of issue 4: "M6 or M8. The supplier data and a second written source disagree (statement of the owner of the design; neither file is with the design team). It is not decided here: open, section 9." The lines PWR-002-PL and PWR-002-BL of [BOM56], the rows C04a and C04b of [WL] and the row BMS of [MBOM] printed "M6 or M8, open with the electrical lead" in issue 4 ([HOP] H4-01); their authors bring them to the input of 24 Dec 2026, not this paper.
Insulation temperature rating of the 4 AWG cables: at least 105 deg C (input of the electrical lead of 24 Dec 2026). Earlier text of issue 4: "no source gives it. Open, section 9 ([HOP] H4-02)." Still to confirm on the delivered leads: the print on the cable (section 9, row 4).
Outside diameter and smallest bend radius of the supplied 4 AWG cables: no value of the maker is on record; the body in the model is a placeholder of 10.5 mm ([HOP] H4-04). To confirm on the delivered unit: section 9, row 4.
Lead for CAN: whether it comes with the BMS is open, section 9 ([HOP] H4-05). Input of the electrical lead of 24 Dec 2026: the CAN leads with the BMS stay open. On record: the specification A12 lists the lead of the CAN port as an extra (26 AWG, 300 mm, GH1.25 5-pin) and "none" as the standard ([BOM54] line 1.02.4).
State of issue 3, for comparison only: the BOM v5.6 proposal and the harness rows named 7 AWG for the two cables; the specification A12 names 450 mm for the balance lead and 250 mm for the temperature lead.

### 4.3 Protections, as the maker states them

Source of every row, unless the row names another: the Daly specification A12 of 27 Nov 2026 and the statements of the maker of 15 and 17 Dec 2026, as the electrical lead recorded them in [BOM54] (sheet of changes v5 to v5.3, row PWR-002; sheet BOM, lines 1.02 and 9.01). The design team did not read the maker file.

| Function | Value as recorded | Remark |
|---|---|---|
| Over-current, 100 A version | alarm at 120 A after 1 s +/- 0.8 s; cut at 150 A after 2 s +/- 0.8 s; cut at 200 A after 1 s +/- 0.8 s; recovery after 30 s | specification A12 |
| Short circuit | specification A12: 10 to 500 microseconds, current not stated. Statement of the maker of 17 Dec 2026: threshold 1000 A, delay 320 microseconds | the electrical lead does not credit the BMS for the short circuit: the main fuse F0 is the short-circuit protection ([BOM54] line 9.01) |
| Start into a capacitive load | statement of the maker of 17 Dec 2026: start-up into 33 000 uF or less at 27.6 V without a short-circuit trip | [BOM54] line 1.02 |
| Cell overvoltage | Input of the electrical lead of 24 Dec 2026: BMS overvoltage 3.50 V per cell (28.0 V for the pack). Which setting of the BMS carries this value (alarm or protection), its release value and its delay: to be set by the electrical lead. Earlier text of issue 4: As shipped: alarm 3.65 V; protection 3.75 V and 3.80 V; total 29.6 V (specification A12 as recorded in [BOM54], sheet of changes v5 to v5.3, row PWR-002; the record lists them as values to change for charging to 27.6 V). Named for this robot: 3.65 V per cell as the backup of the charger ([SCH] sheet 1, note 4; 8 x 3.65 V = 29.2 V, computed), set at the factory per order and adjustable in the Daly app ([REG] OP-39) | the value 3.65 V named earlier is not the present state. The other values are not confirmed: open, [REG] OP-39 (section 9, row 5) |
| Charging at low temperature, values as shipped | alarm -30 deg C, protection -35 deg C | recorded by the electrical lead as a value to set "per the cell data sheet"; the cell page prints -10 deg C as the lowest charging temperature ([EVE]). The value to set is open, section 9 |
| Balance | passive, starts at 3.4 V with 20 mV or more between cells, 100 mA +/- 30 mA | specification A12 |
| Sleep | after 3600 s as shipped, can be set to "never" | value to set is open |
| Own consumption | 50 mA or less running, under 800 microamperes asleep | specification A12 |
| Main circuit resistance | under 20 mOhm | specification A12 |
| Working temperature of the BMS | -30 to 70 deg C | specification A12 |
| Undervoltage (over-discharge) values | not in the record | open, section 9 |
| First activation | by charging; no wake-up button | statement of the maker of 15 Dec 2026 |

### 4.4 Ports

CAN port of the BMS (described as its CAN port; owner decision of 27 Dec 2026): GH1.25 5-pin per the Daly manual, interface table 10.1: pin 1 485_B and pin 2 485_A not connected, pin 3 ISO_GND, pin 4 CAN_H, pin 5 CAN_L; CAN at 250 kbit/s with the protocol of the maker ([BOM54] line 1.02.4). Whether pin 3 ISO_GND joins the reference of the CAN board of CAN2 (KamamiLabs KAmod CAN TJA1051, not isolated) is a bonding decision: to confirm by the electrical lead (open questions sheet for the electrical lead). In the robot this port is CAN2 of the base controller, 250 kbit/s ([SCH] sheet 3), through the lead C71 of the BMS and the cable C105 ([MBOM] sheet Cables); both rows are PRELIMINARY and have no body in the model. Open with the electrical lead: [REG] OP-304 and OP-305.

## 5. Charger Daly 500GB2420

| Item | Value | Source |
|---|---|---|
| Type | Daly 500GB2420, for LiFePO4 8S | [Q22]; [BOM54] line 1.08 (there also the code G11-603-102546) |
| Output | 27.6 V, 20 A. Input of the electrical lead of 24 Dec 2026: charger 27.6 V | [Q22]; input of the electrical lead of 24 Dec 2026 |
| Mains plug | EU plug | [Q22] |
| Place | outside the robot; charging is manual, with the key switch -QS1 off | [BOM54] line 1.08 and its note |
| Power | 500 W | [DALY-C]; [BOM54] sheet of changes v5 to v5.3, row PWR-005 |
| Mains input | "100~240V wide voltage input" on the product page; 100 to 264 V, 45 to 65 Hz, power factor 0.96 or more in the specification as recorded | [DALY-C]; [BOM54] sheet of changes, row PWR-005 |
| Accuracy of voltage and current | +/- 2 %: 27.6 V gives 27.05 to 28.15 V; ripple 3 % or less | [BOM54] sheet of changes, row PWR-005 |
| Setting | voltage set in the Daly app over Bluetooth, between 90 and 100 % of the full-charge voltage of the type (26.5 to 29.4 V) | [BOM54] sheet of changes, row PWR-005 |
| Protection class, cooling, temperature | IP67; fan cooled; -20 to +45 deg C | [DALY-C] (IP67); [BOM54] sheet of changes, row PWR-005 |
| Size and mass | 279 x 165 x 108 mm; under 2.8 kg | [BOM54] sheet of changes, row PWR-005 |
| DC output | a lead with bare ends; plus and minus, and the lines 485A, 485B, CAN-L, CAN-H | [BOM54] line 1.08, note (statement of the maker of 17 Dec 2026), and sheet of changes |
| Leads as the component list names them | AC lead 1.5 m; DC lead 1.2 m, 12 AWG, bare end. A request of the component list prepared by the electrical lead on 20 Dec 2026, not a statement of the maker; how the delivered unit is set and what it comes with: to confirm on the delivered unit | [BOM56] line 1.08, note |
| Charger lead to the robot | Input of the electrical lead of 24 Dec 2026 (Daly, revision 3 of the lead data): the charger lead comes with bare ends and gets its own crimped connector; the connector and the crimp tool go into the BOM and the harness (by their authors). On record from issue 4: 2 x 12 AWG with an Anderson SB50 housing and two contacts 5915. Whether that housing and that contact are the connector meant, the contact for the wire size of the delivered lead and the crimp tool: to be set by the electrical lead (section 9, row 17) | input of the electrical lead of 24 Dec 2026; [BOM56] lines PWR-005-L and PWR-019-C |
| Charge path in the robot | SB50 inlet, breaker -Q17 (Siemens 5SY4132-7, C32), tap on the battery side of the key switch -QS1, between F0 and -QS1; built only after written confirmation by the electrical lead. WARNING (input of the electrical lead of 24 Dec 2026): the charge inlet and breaker -Q17 can be live with key switch -QS1 off. Note of the design team: breaker -Q17 off is no dead state of the charge path; the dead state is to be named by the electrical lead (OP-98) | [PS] |

The setting 27.6 V: the maker answered on 15 Dec 2026 "possible but not really recommended" and on 17 Dec 2026 "factory 27.6 V" ([BOM54] line 1.08); the supplier data of 22 Dec 2026 names 27.6 V ([Q22]). The order code to print on the order is open. The wire size of the DC lead is 12 AWG in the component list and is to confirm on the delivered unit. Both: section 9, row 17.

## 6. Link cable between the two trays (cable C00)

| Item | Value | Source |
|---|---|---|
| Name and function | C00, series link of the two 4S trays: the two trays are one 8S system. From the left tray, tray terminal minus, to the right tray, tray terminal plus | [LC] section 2; behind it [BOM54] line 1.01 and sheet Harness, row C00 |
| Conductor, lugs, fuse, length | one conductor of 25 mm2, conductor class 5 or 6, insulation rated at least 105 deg C, black; at each end a cable lug for 25 mm2, entered in the harness row for stud M8 from the note of [BOM54] sheet Harness, row C00 ("lugs M8"); the stud size of the two tray terminals is not confirmed by a tray drawing and stays to confirm by the electrical lead (row "Lugs, not given"); no fuse in the link itself in any source (the main fuse F0, Class T, 110 A, stands in the same series string); route in the model 355 mm, cut length PRELIMINARY 420 mm (wire list of issue 7) | [LC] section 2: harness row C00 of package rev 4.6 issue 4 |
| Connector in the link | [BOM54] names a keyed, touch-protected connector of at least 100 A in the link (line PWR-018); its order code is open and the line is on HOLD. At which end it sits, or whether the cable is two halves with the connector between them, and with that the number of lugs: to confirm by the electrical lead | [LC] section 2; [HOP] H4-07 |
| Lugs, not given | lug type, maker and order code; the stud size of the two tray terminals ([BOM54] sheet Harness says M8; no tray drawing confirms it): to confirm by the electrical lead; date: before the harness is made, as [REG] OP-84 gives it for the lug sizes (section 9, row 10) | [LC] section 2; [HOP] H4-06 |
| Cable, not given | cable make and order code (line EB-002 is on HOLD); with it the outside diameter (10.2 mm for the example type of the model, 10.5 mm in [BOM54]) and the smallest bend radius (51 mm for the example type, 42 mm in [BOM54]): to confirm by the electrical lead | [LC] section 2; [HOP] H4-09 |
| Fuse, not given | whether a fault on the link is covered by F0, by the fuse inside the pack that the pack supplier owns (rating and place not given), or needs a fuse of its own: to confirm by the electrical lead | [LC] section 2; [HOP] H4-08 |
| Current rating as the BOM states it | 144.5 A at 50 deg C for the 25 mm2 cable with insulation of at least 105 deg C, above the 110 A of F0. A statement of [BOM54]; not checked by the harness role and not checked for this paper | [LC] section 2; behind it [BOM54] sheet of changes v4 to v5, line EB-002 |
| Length, how it is formed | route in the model 355.1 mm, the same in the configurations A1 and B1; cut length = route plus 30 mm at each end for the lug, rounded up to 10 mm (rule of the wire list of issue 7). [BOM54] sheet Harness gives a route of 354 mm and a cut length of 460 mm, both preliminary; the harness row carries the value of the model | [LC] section 2 |
| Route | four bends of the route in the model (radius 14.8, 8.0, 3.0 and 7.2 mm) are under the bend radius of the cable; the route between the trays is a placeholder until the tray drawing of the pack supplier exists | [LC] section 2; [HOP] section 2 |
| BOM lines behind the cable | EB-002 (line 8.01.2), the conductor: power cable 25 mm2, class 5 or 6, insulation 105 deg C or more, black; on HOLD. EB-020 (line 8.01.12), the lug set: ring lugs for 25, 10, 6 and 2.5 mm2, tinned, one lot; on HOLD; the line does not say which of its lugs are the two of C00. PWR-018 (line 1.03), the connector: tray series link connector, keyed, touch-protected, 100 A or more; order code not chosen; on HOLD | [BOM54] and [BOM56] lines 8.01.2, 8.01.12 and 1.03 |
| State | PRELIMINARY; cutting on hold; the link is not drawn in schematic v2 (mismatch item M-16 of the harness) | [LC] section 2 |

Every value of this table is the value of the harness row ([LC]); this paper adds none. What the harness row marks "to confirm by the electrical lead" stays open: section 9, row 10.
State of issue 3, for comparison only ([LC] section 1): the row C00 gave the ends, the conductor and the length; the lug size read "to confirm by the electrical lead" and the row said nothing on a fuse.
The main fuse F0 sits at the plus of the pack (section 7). The fuse inside the pack is named in [BOM54] (sheet Notes, rows PWR-001 and PWR-028) as a part that the pack supplier owns; its type, rating and place are not on record: open, section 9.

## 7. Main fuse F0

| Item | Value | Source |
|---|---|---|
| Fuse | Blue Sea Systems 5112, Class T, 110 A | [BOM54] line 9.01; [BOM56] line 9.01; [SCH] sheet 1 |
| Rating as recorded | 20 kA at 125 V DC | [BOM54] line 9.01 |
| Holder | Blue Sea Systems 5007100, Class T, with cover, for 110 to 200 A; 177.8 x 50.8 x 58.4 mm | [BOM54] line 9.02; [MBOM] sheet Purchased mechanical |
| Place in the circuit | in the plus line, between the plus of the pack (cable C01) and the key switch -QS1 (cable C02) | [SCH] sheet 1; [WL] rows C01, C02; [PS] |
| Place in the robot | on the insulating plate PT-01 rev E, on four M6 studs, under the cover: reached only with the upper module and the cover off | [PS] row F0; [MBOM]; [REG] OP-90 |
| State of the plate | PT-01 rev E is on HOLD | [REG] OP-62 |
| When fitted | the fuse is not in its holder until the first power-on checklist; one spare fuse is a line of the BOM (F0-SPARE) and is not fitted | [MBOM] sheet Purchased mechanical; [BOM54] line 9.03 |
| Torque | the maker gives a maximum of 8.13 Nm for the terminal studs; the value to use is open | [REG] OP-99 |

Open on F0: [REG] OP-04 (coordination with the over-current data of the BMS), OP-279 (texts of the maker on the holder), OP-99 (change of the fuse and delivery state).

## 8. Part (1), what the battery shop delivers. Delivery state of the pack: requirement to the pack supplier

Changed in issue 5 (input of the electrical lead of 24 Dec 2026): the pack arrives ready-made from a battery shop; nobody on our side welds or solders cells; the BMS is fitted and its leads are connected by Botshare (part (2), section 11), not by the pack supplier as the text of issue 4 said.

### 8.1 State in which the pack is delivered

1. The pack is delivered ready-made by the battery shop: the eight cells of section 2 are joined by the shop into the one 8S1P system, in two blocks of four cells (section 3). Welding and soldering on the cells is work of the shop only: nobody on our side welds or solders cells (input of the electrical lead of 24 Dec 2026).
2. The shop owns the pack fuse, the links, the taps, the temperature sensors, the insulation and the production drawing ([BOM54] line 1.01 and sheet Notes, row PWR-001). Type, rating and place of the pack fuse are open (section 9, row 9).
3. The Daly BMS, its balance lead, its temperature (NTC) lead and the P- and B- cables are not fitted by the shop: Botshare fits and connects them (section 11; input of the electrical lead of 24 Dec 2026). How the shop brings out the nine balance taps and prepares the places of the temperature sensors, so that Botshare connects the leads of the BMS without a weld or a soldered joint on a cell: to be set by the electrical lead (section 9, row 19).
4. Terminals of the pack as this paper needs them: the plus of the left block for the cable C01; the minus of the right block for the B- cable with a ring terminal for M8 (it follows from the input "B- lead M8 at both ends", section 4.2); the two terminals of the series link C00, whose stud size is not confirmed (section 6). All of them: to confirm by the electrical lead with the pack drawing (section 9, rows 8 and 10).
5. BMS settings: in issue 4 the pack was to be delivered with the BMS settings as confirmed in writing by the electrical lead. The BMS is now fitted by Botshare, so the settings are not part of the delivery of the shop. Who enters them and when, and the settings themselves beyond the overvoltage of section 4.3, are to be set by the electrical lead (section 9, rows 5, 6 and 22): no written confirmation is on record, and this paper gives no setting to use in its place. The settings as found on the BMS are listed in the test record (8.2, entry 1).
6. With the pack the shop gives the pack drawing and the data sheet of the delivered cells (section 9, rows 7 and 8). Size and mass of the two blocks: section 3 names the trays that take them; the pack drawing is not issued and the blocks are envelopes in the model. State of charge at delivery, matching of the cells and the tests of the shop before delivery are not on record: to be set by the electrical lead (section 9, row 20).

Earlier text of issue 4, replaced by the items above and kept for comparison only: "1. The BMS Daly DL-R10K-FTJ is fitted to the pack by the pack supplier. 2. The balance lead is connected to the cells and to the BMS by the pack supplier, and tested by the pack supplier. 3. The temperature leads are fitted to the cells and connected to the BMS by the pack supplier, and tested by the pack supplier. 4. The pack supplier gives a test record with every pack (8.2). A pack without its record is not accepted. 5. The pack is delivered with the BMS settings as confirmed in writing by the electrical lead. Nothing in items 1 to 4 is done by the assemblers of the robot: they open no balance or temperature connection and solder nothing." The gate of item 4 of that text is not weakened in issue 5: the rule of issue 5 stands in section 11 ("A pack without its pack test record is not connected to the robot").

### 8.2 What the test record must hold

From issue 5 on the pack test record is written by Botshare (input of the electrical lead of 24 Dec 2026; part (2), section 11), not by the pack supplier. The entries of the table are those of issue 4. Rule of issue 5: A pack without its pack test record is not connected to the robot (section 11).

| No. | Entry | What is written down |
|---|---|---|
| 1 | Identification | number of the pack; type of the cells; type of the BMS and its number; the list of the BMS settings as delivered |
| 2 | Cell voltages | the voltage of each of the eight cells and the voltage of the pack, with the instrument used |
| 3 | Balance check | that each of the nine taps of the balance lead reads its own cell (cell voltage at the BMS against the voltage measured at the cell, per cell), and the result of the check of the balance function |
| 4 | Temperature sensor reading | the reading of each temperature sensor at the BMS, the room temperature at that time, and the place of each sensor on the pack |
| 5 | Protection function test | each protection function that was tested, how it was tested, the value at which the BMS acted, and the result |
| 6 | Date | the date of the test |
| 7 | Signature | name and signature of the person who tested |

Entries 2 to 7 are the list of the owner of the design; entry 1 ties the record to one pack. Which protection functions are tested and by which method: to be set by the electrical lead, from the procedure of the BMS maker; this paper sets no threshold and no method (open, section 9, row 12). Earlier text of issue 4: "is stated by the pack supplier from the procedure of the BMS maker". The record is a statement of Botshare (in issue 4: of the pack supplier); the design team did not witness any test. A test is described in this paper, never claimed as passed.

## 9. Open

Owner and date as the open points register of this issue gives them ([REG]); each row names its entry there. "date not set in the register" are the words of the register where it gives no date. A part of a row that has no entry says "no entry in the register of this issue".

| No. | Open point | Owner | Date | Register |
|---|---|---|---|---|
| 1 | Terminal at the BMS end of the P- and B- cables. Answered by the input of the electrical lead of 24 Dec 2026 (Daly, revision 3 of the lead data): P- lead M6 at the BMS end; B- lead M8 at both ends. Earlier text of issue 4: "M6 or M8. The supplier data of 22 Dec 2026 and a second written source disagree. Not decided by the design team". The entry of the register is brought to this input by its author | electrical lead | date not set in the register | OP-342; the same point as H4-01 of the harness |
| 2 | Insulation temperature rating of the 4 AWG cables P- and B-. Answered by the input of the electrical lead of 24 Dec 2026: rated at least 105 deg C. To confirm on the delivered leads: the print on the cable (row 4). The entry of the register is brought to this input by its author | electrical lead | date not set in the register | OP-343; the same point as H4-02 of the harness |
| 3 | Whether the CAN lead comes with the BMS (the question of earlier issues on a second serial lead is closed: that bus is not used, owner decision of 27 Dec 2026). Input of the electrical lead of 24 Dec 2026: the CAN leads stay open | electrical lead | date not set in the register | OP-346; the same point as H4-05 of the harness |
| 4 | Lugs of the 4 AWG cables at both ends, checked on the delivered leads: lug holes against the studs, palm width, marking, pull test, outer diameter of the wire, print of the temperature rating. Sizes to check against, by the input of the electrical lead of 24 Dec 2026: P- cable M6 at the BMS end; B- cable M8 at both ends; the stud M8 of the negative stud bar is on record from before | electrical lead | on the delivered parts | OP-309; OP-84 (before the harness is made); OP-344 (ring terminal at the pack end of the B- cable) and OP-345 (outside diameter and bend radius): H4-03 and H4-04 of the harness |
| 5 | Charge values of the BMS for charging to 27.6 V. Input of the electrical lead of 24 Dec 2026: BMS overvoltage 3.50 V per cell (28.0 V for the pack), charger 27.6 V (wording and sources: section 4.3, row "Cell overvoltage"). Still open: which setting of the BMS carries the 3.50 V (alarm or protection), its release value and its delay, and the other values. Tolerance of the charger voltage: +/- 2 %, 27.05 to 28.15 V at a setting of 27.6 V. Source: electrical BOM 7.17-K v5.4 of the electrical lead (17 Dec 2026), sheet of changes v5 to v5.3, row PWR-005, which records the Daly specification of the charger series 500GB, V1.0 of 16 Mar 2026; the design team did not open that specification. Whether the charger at 27.6 V, with its tolerance, stays below the pack overvoltage of 28.0 V: question to the electrical lead (open points register OP-455). The same figure in this paper: section 5, row "Accuracy of voltage and current" ([BOM54]). Delivery state: 8.1, item 5 | electrical lead | before the battery is ordered | OP-39; the voltages of the input of 24 Dec 2026 and the question on the tolerance of the charger: OP-455 |
| 6 | Other BMS settings that the record names as values to set: charging at low temperature, sleep time; and the undervoltage values, which are not in the record. Delivery state: 8.1, item 5 | electrical lead | date not set in the register | OP-351 |
| 7 | Cell values that no source opened gives: charge and discharge cut-off voltage, highest continuous charge and discharge current, terminal version and its thread; the document of the cell maker behind the restraint of 300 +/- 20 kgf | electrical lead, with the data sheet of the delivered cells from the pack supplier | date not set in the register | OP-352 |
| 8 | Pack supplier not named; pack drawing not issued; size and mass of the two blocks (mass 20 to 23 kg is provisional) | electrical lead (requirement and approval); procurement manager (supplier) | date not set in the register | OP-353; the line is on HOLD in the electrical BOM |
| 9 | Fuse inside the pack: type, rating and place | electrical lead, with the pack supplier | date not set in the register | OP-354 |
| 10 | Link cable C00, what the harness row of issue 4 leaves open: lug type, maker and order code, and the stud size of the two tray terminals; the link connector PWR-018: order code, its place in the cable and with that the number of lugs; whether a fault on the link is covered by F0, by the fuse inside the pack, or needs a fuse of its own; cable make and order code, with them the outside diameter and the smallest bend radius; the link is not drawn in schematic v2; the route between the trays waits for the tray drawing | electrical lead (route: cable harness engineer, when the tray drawing exists) | lug sizes: before the harness is made; the rest: date not set in the register | OP-347 (lugs; the lug sizes belong to OP-84), OP-348 (link connector), OP-349 (fuse), OP-350 (cable): H4-06 to H4-09 of the harness. The link in schematic v2 is item M-16 of the list of mismatches that OP-01 names: no entry of its own in the register of this issue. The route between the trays: no entry in the register of this issue |
| 11 | How the balance lead and the temperature leads cross between the two trays; what is opened when one tray is taken out; in which order the link cable and the balance connector are made and opened; whether the pack travels with the link cable fitted | electrical lead, with the pack supplier | date not set in the register | OP-355; service of the BMS and the pack: OP-108 (before the first service work) |
| 12 | Scope of the protection function test for the pack test record: which functions, by which method. In issue 4 the test was at the pack supplier; from issue 5 on the record is written by Botshare (section 11; input of the electrical lead of 24 Dec 2026) | electrical lead, with the pack supplier | date not set in the register | OP-356 |
| 13 | Main fuse F0 against the over-current data of the BMS | electrical lead | 17 Dec 2026 as printed in the register; the entry is still open | OP-04 |
| 14 | Holder of F0: the texts of the maker on the highest current and on the stud size do not agree | electrical lead | before F0 is fitted | OP-279 |
| 15 | F0: instruction for the change of the fuse, torque to use, whether the robot is delivered with F0 out | electrical lead; owner of the design | before delivery | OP-99 |
| 16 | CAN2 to the BMS: transceiver not isolated against the ISO_GND pin of the BMS port; how CAN2 enters the control cartridge | electrical lead | before the CAN2 cable is built | OP-304, OP-305 |
| 17 | Charger: order code to print on the order (the mechanical BOM marks it "to confirm by the electrical lead"); wire size of its DC lead on the delivered unit (the component list names 12 AWG). Input of the electrical lead of 24 Dec 2026: the charger lead comes with bare ends and gets its own crimped connector. To be set by the electrical lead: the connector (the record of issue 4 names an Anderson SB50 housing with two contacts 5915), the contact for the wire size of the delivered lead and the crimp tool | electrical lead | date not set in the register | OP-357 |
| 18 | Thermal inputs: cell temperature limit, losses of the cells and of F0, real resistance of the BMS | electrical lead | the register prints "open" as the date | OP-47 |
| 19 | Line between the battery shop and Botshare on the cells: how the shop brings out the nine balance taps; who fixes the two temperature sensors of the BMS lead to the cells, and where. [BOM54] puts the taps and the temperature sensors with the pack supplier; the input of 24 Dec 2026 has Botshare connect the balance and NTC leads | electrical lead | date not set in the register | OP-471 (new in issue 5) |
| 20 | Delivery by the battery shop: state of charge at delivery, matching of the cells, tests of the shop before delivery | electrical lead | date not set in the register | OP-472 (new in issue 5) |
| 21 | Work of Botshare at the BMS: order of the connections of the balance lead, the NTC lead and the B- and P- cables (the procedure of the BMS maker is not with the design team); tightening torques at the M6 and M8 terminals; whether the "printed battery box" of the input is the two trays BT-L and BT-R or a further part | electrical lead | date not set in the register | OP-473 (new in issue 5); order of the link cable and the balance connector: OP-355 |
| 22 | First charge by Botshare: through which connection it is made, when it ends, what is watched and written down; who enters the BMS settings, and when | electrical lead | date not set in the register | OP-474 (new in issue 5); charge values: OP-39 |
| 23 | Record of the battery shop: whether the battery shop must also deliver a record of its own with each pack, beside the pack test record of part (2) that Botshare writes (section 11). The rule of section 11 does not wait for the answer | electrical lead | date not set in the register | OP-480 (new in issue 5) |

## 10. What this paper does not do

- It names no pack supplier, no price and no delivery date.
- It decides none of the points of section 9. The sizes M6 and M8 of section 4.2, the rating of at least 105 deg C and the voltages 3.50 V, 28.0 V and 27.6 V are inputs of the electrical lead of 24 Dec 2026, not choices of the design team.
- It changes no row of the harness and no line of a BOM: the 4 AWG cables and the link cable stand there as their authors entered them for issue 4, and their authors bring them to the inputs of 24 Dec 2026.
- It holds no test result. The record of 8.2 is filled in by Botshare (in issue 4: by the pack supplier).
- It gives no procedure of the BMS maker and no charging instruction: section 11 names the work and what is open in it.

## 11. Part (2): what Botshare does (input of the electrical lead of 24 Dec 2026)

Limits of this section: Botshare makes no weld and no soldered joint on a cell. The section describes work on parts and leads. It writes and changes no logic of the BMS, of the charge path, of a cut-off or of the stop circuit, and it sets no value. A test is described, never claimed as passed. Nothing was built, measured or powered by the design team.

| No. | Work, in the words of the input | Parts and places on record | Not on record: to be set by the electrical lead |
|---|---|---|---|
| 1 | Puts the ready-made pack into the printed battery box | left block into the printed tray BT-L rev C, right block into the printed tray BT-R rev G (section 3; [MBOM] sheet Printed parts); the link cable C00 joins the two blocks (section 6) | whether the "printed battery box" of the input is these two trays or a further part; when the link cable C00 is fitted (section 9, rows 11 and 21) |
| 2 | Fits the Daly BMS | Daly DL-R10K-FTJ (section 4.1) in the holder of the right tray BT-R rev G, under the printed cap BMS-C01 rev C with the two clips BMS-C02 rev B ([MBOM] sheets Purchased mechanical and Printed parts) | the BMS settings, who enters them and when (section 9, rows 5, 6 and 22) |
| 3 | Connects the balance lead | balance lead of the BMS, 1000 mm, connector PHB2.0 9-pin with buckle, 24 AWG, to the nine taps of the eight cells (section 4.2) | how the shop brings out the taps; how the lead crosses to the left block (section 9, rows 11 and 19) |
| 4 | Connects the NTC lead | temperature lead of the BMS, 1000 mm, two sensors, 28 AWG, connector GH1.25 (section 4.2) | who fixes the two sensors to the cells, and where (section 9, row 19) |
| 5 | Connects the power leads | B- cable (C04a), 4 AWG, 200 mm, from the minus terminal of the right block to B- of the BMS, M8 at both ends; P- cable (C04b), 4 AWG, 700 mm, from P- of the BMS (M6) to the negative stud bar (stud M8) (section 4.2) | order of the connections at the BMS; tightening torques; lugs checked on the delivered leads (section 9, rows 4 and 21) |
| 6 | Does the first charge | charger Daly 500GB2420, 27.6 V, 20 A at most (section 5); the BMS is first activated by charging and has no wake-up button (section 4.3); BMS overvoltage 3.50 V per cell, 28.0 V for the pack (section 4.3); cell temperature for charging -10 to 65 deg C ([EVE]); charging is manual, with the key switch -QS1 off ([BOM54] line 1.08); WARNING: the charge inlet and breaker -Q17 can be live with key switch -QS1 off (section 5); breaker -Q17 off is no dead state of the charge path, the dead state is to be named by the electrical lead (OP-98) | through which connection the first charge is made; when it ends; what is watched and written down (section 9, row 22) |
| 7 | Writes the pack test record | content of the record: section 8.2, entries 1 to 7; the record is a statement of Botshare; a pack without it is not connected to the robot (rule under this table) | which protection functions are tested, and by which method (section 9, row 12) |

Rule of issue 5 (the gate of issue 4, "A pack without its record is not accepted", is not weakened): A pack without its pack test record is not connected to the robot. The record is the pack test record of this part (2), written by Botshare (row 7; content: section 8.2; input of the electrical lead of 24 Dec 2026). Open question to the electrical lead (section 9, row 23; open points register OP-480): whether the battery shop must also deliver a record of its own with each pack.

The same work, one action per step, is the numbered block for the author of the assembly guide (project record i5_09_battery_steps_for_guide.md).
