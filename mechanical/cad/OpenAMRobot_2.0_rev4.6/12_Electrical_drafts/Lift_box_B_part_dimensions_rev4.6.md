Working paper of work package 2 of rev 4.6, state of 31 Dec 2026. Where it differs from the release notes, the open points register or a drawing of this package, those govern.

# Lift box B: real dimensions of the parts (rev 4.6, WP2, deliverable 1)

> Package copy of a working paper of the design team, with its text as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it. Numbers of the form K46-n are decisions of the design team in its decisions record, a project record; the release notes state those that a reader of this package needs. A script, printout or table that the paper names without a folder and that is not found in this package is a file of the working folder, a project record as well. Line numbers that the paper cites are those of the working files; in a package copy the same text can stand a few lines further down.

Author: senior electronics engineer; text for issue 8 of package rev 4.6: manufacturing technology engineer. For: the mechanical team (model, printed box MEC-024-B), 3D printing engineer, assembly engineer.
Digital review only. Nothing here is physically validated. Status of every item of this file: Prototype candidate.
Corrected for issue 8, 2026-12-31 06:17: the screw shield of lift box B is the DFRobot DFR0060. The sizes of the DFR0060 and of the four lever connectors WAGO 221-412 and 221-413 are entered with link and page. Everything that was written for the shield DFR0131 stands in section 9, "Record of issue 7 (DFR0131, not used any more)". The table of the changes stands at the end of the file. The earlier correction lines of this head stand in section 9.7.

Rule used in sections 0 to 8: every size has the maker document it came from, with link and page. Where the maker gives no value the cell says "to confirm on the delivered part" and no number is given. A value that is calculated from maker values or read from a model says so. Only section 9 holds values marked "assumed"; they are a record.
How the sources were read: maker HTML pages with WebFetch; PDF data sheets fetched once and read as text with pdftotext; the Phoenix Contact site answered HTTP 403 to a direct fetch, so the Phoenix data sheet was read from a distributor-hosted copy of the Phoenix PDF (URL given) and the Phoenix product page through a paid scrape service (generic part number only). The Infineon user manual is behind the maker login and was NOT read (see 3). The DFR0060 drawing and STEP model and the two WAGO data sheets were read for issue 8.

## 0. Result (read this first)

1. Screw shield: DFRobot DFR0060. The maker sells one panel of 66.03 x 41.37 mm; it is broken into two halves, one for each header side of the NUCLEO-G491RE. Board and screw terminals together are 10.4 mm high (section 2).
2. Stack NUCLEO-G491RE + DFR0060 + IFX007T: no maker document gives the height at which the DFR0060 sits over the controller board or the height of the IFX007T over the DFR0060. The total height of the stack is to confirm on the delivered parts (section 5).
3. Width over both plugged halves: 85.7 mm in the model, from the STEP model of the maker and the drawing of the controller board (section 2). To confirm on the delivered part.
4. Lever connectors: two WAGO 221-412 (13.1 x 8.3 x 18.6 mm) and two WAGO 221-413 (18.7 x 8.3 x 18.6 mm), sizes of the maker data sheets (section 4.1).
5. Box of this package: MEC-024-B body rev T with lid rev N, shield retainer MEC-024-C rev B and terminal frame MEC-024-D rev A, all four PRELIMINARY. Their sizes stand in 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md, section 23, and are not repeated here (section 6).
6. The DFR0131 is not used any more. What this file said about it, and about the box of package rev 4.5, is kept in section 9 as a record. No size of section 9 is used for a part of issue 8.

## 1. NUCLEO-G491RE (ST, Nucleo-64, board MB1367)

Source: ST user manual UM2505 Rev 7, May 2026, "STM32G4 Nucleo-64 boards (MB1367)", 48 pages,
https://www.st.com/resource/en/user_manual/um2505-stm32g4-nucleo64-boards-mb1367-stmicroelectronics.pdf
(The product page https://www.st.com/en/evaluation-tools/nucleo-g491re.html did not answer within 30 s.)

| Item | Value | Where in the source |
|---|---|---|
| Same footprint as the board of the source model | Confirmed. The board of the source model, the NUCLEO-G431RB and the NUCLEO-G491RE are all built on the one board reference MB1367. | UM2505 Introduction (p. 1) and Table 1 "List of available products" (p. 3) |
| Board outline | 70.00 x 82.50 mm | UM2505 Figure 6 "mechanical drawing (in millimeter)", p. 11 |
| ST morpho rows CN7 to CN10 | 63.50 mm between the two rows, so 3.25 mm from each long edge | Figure 6 (63.50 mm), my reading of the figure |
| Arduino rows (CN6/CN8 to CN5/CN9) | 48.26 mm between the two rows, each 10.87 mm inside a long edge (10.87 + 48.26 + 10.87 = 70.00) | Figure 6 (48.26 mm, 10.87 mm twice) |
| Other dimensions on Figure 6 | 27.93, 29.20, 3.80, 2.00, 5.04, 33.00, 26.11 mm (hole and edge-notch positions; not interpreted here) | Figure 6 |
| USB | Micro-B, CN1, on the ST-LINK end (short edge at the top of Figure 6) | UM2505 Figure 15 and Table 13 "USB Micro-B connector CN1" |
| Arduino connectors | CN5 (D8 to D15, 10 pins), CN6 (power, 8 pins), CN8 (A0 to A5, 6 pins), CN9 (D0 to D7, 8 pins) | UM2505 Figure 17, Table 15 |
| ST morpho connectors | "male pin headers accessible on both sides of the board" | UM2505 section 8.4 |
| Height with headers | Not in UM2505. Model value (ST board model in the released assembly of package rev 4.5 issue 3): PCB 1.6 mm; Arduino sockets 8.5 mm above the top face; morpho pins 8.4 mm above the top face and 8.6 mm below the bottom face; overall 18.7 mm. | index of the model, script nucleo_h.py (project record), output nucleo_h.out.txt; to confirm on the delivered part |

Position in the model (v24A1 and v24B1, read on 31 Dec 2026, body "Board, body"): X -74.6 to -73.0 (top face X -74.6, towards the lid), Y 599.5 to 682.0, Z -46.0 to 24.0. This is the same place as in issue 7. The floor of the box is at X -63.0, so the underside of the board stands 10.0 mm above the floor.

## 2. DFRobot DFR0060, Screw Shield

Sources:
- [D] maker drawing, file DFR0060_2D_CAD.pdf, one page, in https://dfimg.dfrobot.com/wiki/17213/DFR0060_screw-shield-for-arduino_dimension_v0.zip
- [S] maker STEP model, file DFR0060_3D_3DM.stp, in https://dfimg.dfrobot.com/wiki/17213/DFR0060_screw-shield-for-arduino_stpfile_v0.zip
- [W] maker wiki page https://wiki.dfrobot.com/dfr0060 (opened 31 Dec 2026)
- [P] maker product page https://www.dfrobot.com/product-71.html (as read for issue 7)

| Item | Value | Where in the source |
|---|---|---|
| Form as delivered | one panel with a break line along its middle; it is broken into two halves, one for each header side of the controller board | [D] page 1, dashed line in the view from above; [P] says that two shields are in the pack |
| Panel | 66.03 x 41.37 mm | [D] page 1, printed |
| One half | 66.03 x 20.7 mm, calculated: half of 41.37 mm. The wiki page prints 20 x 65 mm. The two maker values differ; the drawing is used. To confirm on the delivered part, after breaking | [D] page 1; [W] "Dimensions" |
| Thickness of the board | 1.6 mm | [D] page 1, printed |
| Height from the underside of the board to the top of the screw terminals | 10.4 mm | [D] page 1, printed |
| Top of the screw terminals above the top face of the board | 8.8 mm, calculated: 10.4 - 1.6. The STEP model gives the same 8.8 mm | [D] page 1; [S] |
| Solder tails and pins below the underside of the board | 1.74 mm in the STEP model. The drawing shows them and prints no size | [S]; [D] page 1, side view |
| Pins that plug into the controller board | Not shown: the drawing has no pin longer than the solder tails, and the STEP model has no pin under the sockets. The wiki page says that the shield plugs into the controller. Length and form of these pins: to confirm on the delivered part | [D] page 1; [S]; [W] |
| Screw terminals | 34 poles. One half has 18 (blocks of 2, 8 and 8), the other half has 16 (blocks of 2, 2, 6 and 6) | [D] page 1, counted in the view from above |
| Pitch of the poles | 3.5 mm inside a block | read from [S]; not printed on [D] |
| Side of the wire entry | the outer long edge of each half; the screws point up, away from the controller board | [D] page 1, my reading of the two views |
| Sockets on the top face | 10 + 8 positions on the half with 18 poles, 8 + 6 positions on the half with 16 poles, beside the break line | [D] page 1, counted |
| Mounting holes | none drawn | [D] page 1 |
| Width over both halves when they are plugged | 85.7 mm in the model of issue 8, where the two halves of [S] stand on the two Arduino rows of the controller board, 48.26 mm apart. Calculated from the middle of the two socket bodies in [S] it is 85.6 mm. To confirm on the delivered part | [S]; UM2505 Figure 6, p. 11 |
| Height of the underside above the top face of the controller board | Not published. To confirm on the delivered part | - |
| A second shield (IFX007T) on top | The maker does not state it. To confirm on the delivered part (bench gate 1) | [W], [P] |
| Wire range, stripping length, tightening torque and current of the screw terminals | Not published. To confirm on the delivered part | - |
| Names of the screws | The drawing prints none. To read on the delivered part before a wire goes in | [D] page 1 |

The wiring of the DFR0060 stands in 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md, section 1.0. The AREF position of the header is VREFP, the VREF+ of the G491 (UM2505 Table 15, CN5 pin 8): nothing may be connected to it.

## 3. Infineon BLDCSHIELDIFX007TTOBO1 (BLDC-SHIELD_IFX007T)

Sources: maker product page https://www.infineon.com/evaluation-board/BLDC-SHIELD-IFX007T (read through a scrape service; a direct fetch returned only the navigation);
maker Arduino library, https://github.com/Infineon/IFX007T-Motor-Control (README) and
https://raw.githubusercontent.com/Infineon/IFX007T-Motor-Control/master/src/IFX007T-Motor-Control.cpp (default pin assignment).
NOT read: the user manual https://www.infineon.com/assets/row/public/documents/10/44/infineon-motor-control-shield-with-ifx007t-for-arduino-usermanual-en.pdf (older address https://www.infineon.com/dgdl/Infineon-Motor_Control_Shield_with_IFX007T_for_Arduino-UserManual-v02_00-EN.pdf?fileId=5546d462694c98b401696d2026783556): both redirect to the maker login. No public copy was found.

| Item | Value | Source |
|---|---|---|
| Order code, status | BLDCSHIELDIFX007TTOBO1, "active and preferred" | product page |
| Supply | 8 V to 40 V; README: "8-40V nominal input voltage (optimized for 24V)" | product page, README |
| Current | README: average motor current 30 A, limited by the PCB | README |
| Format | "Compatible with Arduino Uno R3" | README |
| IN U / V / W | D11 / D10 / D9 | library source, "Default Pin Assignment" |
| INH U / V / W | D6 / D5 / D3 | library source |
| A0 | reference input of the library ("adc_Vneutral"); the electrical BOM v5.4 line 6.05 names it R-VS (supply sense) | library source; bom54__BOM.tsv (project record) |
| A1 / A2 / A3 | BEMF W / V / U (also read as the Hall inputs by the library) | library source |
| A4 / A5 | IS (current sense) / IS_RC (filtered current sense) | library source; schematic v2 sheet 6 "IS / filtered, CN8-5 PC1 / CN8-6 PC0" |
| Board size | No maker document that could be read gives it. To confirm on the delivered part. The model shows a stand-in body for the board; its size is not a maker value | - |
| Height of the parts on top | No maker document that could be read gives it. To confirm on the delivered part. The model shows a stand-in body for the parts; its size is not a maker value | - |
| Power terminals (VBAT, GND, U, V, W) | Statement of the electrical lead of 29 Dec 2026: METZ CONNECT 310591xx, wire of 1.0 mm2 at most, stripping length 5 mm (page 2 of the METZ data sheet, as cited there; the sheet was not read for this file). C16 is two single wires of 0.75 mm2. To confirm on the delivered part | 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md, section 1.0, item 8 |
| On-board divider and sense resistors | Not verified from the maker. Values on record only in the electrical BOM v5.4 (see 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md section 3). | - |

## 4. Phoenix Contact PTFIX 6X1,5 BK 3002781, RD 3002765, GY 3002757

Source: Phoenix Contact data sheet "Distribution block - PTFIX 6X1,5 BK - 3002781", generated from the online catalogue 05/07/2020, 11 pages, header URL https://www.phoenixcontact.com/gb/products/3002781, read from https://docs.rs-online.com/2f4f/A700000006839212.pdf.
Product page today: https://www.phoenixcontact.com/en-pc/products/distribution-block-ptfix-6x15-bk-3002781 (HTTP 403 to a direct fetch; read through a scrape service: summary line only).

| Item | Value | Where |
|---|---|---|
| Width x length x height | 12.5 x 21.6 x 17.7 mm | data sheet p. 2 "Dimensions" |
| Connections | 6 push-in points, 1 potential, bridged internally, test opening at every point | p. 1 |
| Conductor range | solid 0.14 to 2.5 mm2; flexible 0.14 to 1.5 mm2; with ferrule 0.14 to 1.5 mm2; AWG 26 to 14; stripping length 8 to 10 mm | p. 3 "Connection data" |
| Current | nominal 17.5 A; maximum load current 22 A; maximum total current 26 A | p. 2 |
| Voltage | nominal 450 V; rated surge voltage 6 kV; pollution degree 3 | p. 2 |
| Temperature (operation) | -60 to 85 deg C | p. 2 |
| Mounting | data sheet 2020: "for snapping onto a DIN rail adapter"; product page today: "for snapping onto a DIN rail adapter, Direct mounting with flange, Free-hanging". No self-adhesive version of this size is listed. | p. 1; product page |
| Flange | PTFIX 1,5-F, 1049503: screw-on, width 7.7 mm, height 17.7 mm | p. 10 "Mounting material" |
| DIN adapter NS 15 | PTFIX 1,5-NS15A, 1049500: 21.6 x 8 x 10.85 mm | p. 10 |
| DIN adapter NS 35 | PTFIX 1,5-NS35, 1049497: 58.1 x 21.6 x 11 mm; support bracket PTFIX 1,5-NS35AD, 1049498, width 8 mm | p. 10 |
| Direct mounting adapter | PTFIX 1,5-RZF, 1050613 | p. 10 |
| Weight, packing | 5.52 g; packing unit 20 pc, minimum order quantity 20 pc | p. 1 |
| RD 3002765 | 12.5 x 21.6 x 17.7 mm (width x length x height), 17.5 A, 450 V, red, packing unit 20 pc: the same as the BK block | Phoenix data sheet "PTFIX 6X1,5 RD - 3002765", 01/22/2019, 8 pages, header URL https://www.phoenixcontact.com/in/products/3002765, read from https://datasheet.octopart.com/3002765-Phoenix-Contact-datasheet-140323155.pdf, p. 1 and 2 |
| GY 3002757 | Same type PTFIX 6X1,5, colour only. Its data sheet was not opened in this run; its size was not read: to confirm on the delivered part. Product summary (search result of the maker page): 450 V, 17.5 A, 0.14 to 2.5 mm2. | search summary only |


Note for procurement: the minimum order quantity of 20 pc per colour is larger than the prototype set (3 + 1 + 1).
Wire entry of the PTFIX is on the top face (the 12.5 x 21.6 mm face). The data sheet gives no room for the conductors above the block: to confirm on the delivered part. The planning allowance of issue 7 is in section 9.4.

### 4.1 Lever connectors WAGO 221-412 and 221-413 (new in issue 8)

Sources: maker data sheets "Item number: 221-412" and "Item number: 221-413", both of 23.10.2020, 8 pages each. Maker pages: https://www.wago.com/221-412 and https://www.wago.com/221-413. The two sheets were read as distributor-hosted copies of the maker PDF: https://cdn.yesss.co.uk/documents/59447.pdf (221-412) and https://cdn.yesss.co.uk/documents/59435.pdf (221-413).

| Item | 221-412 | 221-413 | Where in the source |
|---|---|---|---|
| Pieces in lift box B | 2 | 2 | lines N-07 and N-08 of BOM v5.8 |
| Use | cable C75, the two motor wires of the lift | cable C76, the two Hall wires of the lift, each with one resistor to 3.3 V (RH1, RH2) | 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md, section 1.0 |
| Wires | 2 | 3 | data sheet p. 1 |
| Width x height x depth | 13.1 x 8.3 x 18.6 mm | 18.7 x 8.3 x 18.6 mm | data sheet p. 1, dimension drawing, and p. 3, "Physical data" |
| Solid and stranded conductor | 0.2 to 4 mm2 | 0.2 to 4 mm2 | data sheet p. 2 |
| Fine-stranded conductor | 0.14 to 4 mm2 | 0.14 to 4 mm2 | data sheet p. 2 |
| Stripping length | 11 mm | 11 mm | data sheet p. 2 |
| Rated current, nominal voltage | 32 A, 450 V | 32 A, 450 V | data sheet p. 2 |
| Wire entry | from the side, all wires on one face | the same | data sheet p. 2, "Side-entry wiring" |
| Fixing | no fixing hole is named; a mounting carrier is a separate part and is not used here. The seat in the box holds the connector by its sides | the same | data sheet p. 2, 4 and 5 |
| Swing of the open lever | Not printed. To confirm on the delivered part | the same | - |

The model and the seats of MEC-024-B body rev T are drawn for 13.1 x 8.3 x 18.6 mm (221-412) and 18.8 x 8.4 x 18.6 mm (221-413). For the 221-413 this is 0.1 mm wider and 0.1 mm higher than the data sheet above. Whether the delivered connectors sit firmly in their seats: to confirm on the first printed box.

## 5. Stack height NUCLEO-G491RE + DFR0060 + IFX007T

What the makers give, and what has to be read on the delivered parts:

| Part of the height | Value | Basis |
|---|---|---|
| Controller board: sockets above the top face | 8.5 mm, read from the ST board model, not from UM2505 | section 1, last row; to confirm on the delivered part |
| Gap between the top face of the controller board and the underside of the DFR0060 | Not published. To confirm on the delivered part | section 2 |
| DFR0060, board and screw terminals | 10.4 mm, of this 1.6 mm board | maker drawing, page 1 (section 2) |
| Seat of the IFX007T on the DFR0060 | Not published. To confirm on the delivered part | section 2 |
| Board and parts of the IFX007T | No document that could be read gives them. To confirm on the delivered part | section 3 |

The total height is not given, because three of the five lines are open. The limits that the printed parts of issue 8 set for these heights stand on the measurement sheets of lift box B; they are limits of our parts, not sizes of the makers. To measure on the delivered parts before the box is closed: the gap under the DFR0060, the height of the complete stack, whether the solder tails clear the pins of the controller board, and whether the pin strips of the IFX007T go in to their full depth.

## 6. The printed lift box of this package

| Part | Revision in issue 8 | Release state |
|---|---|---|
| MEC-024-B lift box body | T | PRELIMINARY |
| MEC-024-B lift box lid | N | PRELIMINARY |
| MEC-024-C shield retainer | B | PRELIMINARY |
| MEC-024-D terminal frame | A | PRELIMINARY |

- Sizes, posts, ledges, seats and free distances: 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md, section 23. They are not repeated here.
- Row of the five PTFIX blocks: five blocks side by side are 5 x 12.5 = 62.5 mm by the data sheet of section 4. No document read for this file asks for a gap between two blocks. An earlier table of this file (section 9.6) had 1 mm between two blocks; that was a planning allowance of this file, not a maker value. Whether five delivered blocks line up in their pocket: to confirm on the delivered part (bench gate 1).
- The comparison with the box of package rev 4.5, with the inside sizes that were asked for at that time, stands in section 9.6 as a record.

## 7. Fallback parts (sizes for the fallback drawings)

No fallback drawing exists, in this package or outside it (decision K46-33 item 6 of 21 Dec 2026): this table holds the published sizes of the two parts that stay as fallbacks, and what has to be measured on a delivered unit before a drawing can be made is named under the table of section 5 of 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md.

| Part | Size | Other data | Source |
|---|---|---|---|
| DFRobot DFR0224, Screwless Terminal Shield | 118 x 57 x 16 mm ("Size:11.8 x 5.7 x 1.6cm") | spring terminals ("Press to connect cables"), "Stackable shield layout supporting additional expansion boards"; pin list, wire range and count of GND terminals not published: to confirm on the delivered part | https://www.dfrobot.com/product-846.html |
| DFRobot DFR0060, Screw Shield | section 2 | no fallback any more: the screw shield of lift box B since package rev 4.6 issue 8 | section 2 |
| Phoenix Contact P-CO 3036796, component plug | width 5.1 mm, length 24.2 mm, height 33.2 mm, pitch 5.2 mm | 6 A (nominal and maximum load current); 250 V on the distributor page; "Components with a wire diameter from 0.5 mm up to 0.8 mm can be used"; "Can be used in all disconnect terminal blocks of the range ...-TG with 5.2 mm width or wider, from the PT, ST, QTC and UT series"; minimum order quantity 10 pc | Phoenix data sheet "Component connector - P-CO - 3036796", 05/14/2021, 4 pages, header URL https://www.phoenixcontact.com/us/products/3036796, read from https://amplify-stevens.s3.us-east-1.amazonaws.com/images/Products/Phoenix%20Contact/Phoenix-3036796.pdf; voltage from https://www.shortec.com/phoenix-contact/3036796-p-co |
| Phoenix Contact PT 2,5-TG 3210185, disconnect terminal block | width 5.2 mm, end cover 2.2 mm, height 62 mm, depth 35.3 mm; depth on NS 35/7,5 36.5 mm, on NS 35/15 44 mm | 20 A, 400 V ("Current and voltage are determined by the plug used"); 0.14 to 4 mm2, with ferrule 0.14 to 2.5 mm2; push-in | https://www.phoenixcontact.com/gb/products/3210185/pdf (search summary), https://www.shortec.com/phoenix-contact/3210185-pt-25-tg |
| DIN strip of fallback 3 | 15 components = 15 x 5.2 + 2.2 = 80.2 mm of terminals on a 35 mm rail, 62 mm high; add two end clamps (size not opened); depth with the P-CO plugged in: to confirm on the delivered part | does not fit the 74.0 mm width of the free zone in one row | calculation from the two lines above |

## 8. What is not verified (plain list)

- DFR0060: height above the controller board, pins that plug into the controller board, stacking of the IFX007T on top, wire range and torque of the screws, names of the screws, width of each half after breaking. The maker documents that were read give none of these, or two values that differ.
- IFX007T: board size, part height, power terminal type and on-board resistor values. The user manual of the maker was not read (section 3).
- NUCLEO-G491RE: height with headers is a value of the board model, not from UM2505.
- PTFIX GY: its data sheet was not opened.
- WAGO 221-412 and 221-413: swing of the open lever; grip of the printed seats.
- Nothing in this file was measured on a delivered part.

## 9. Record of issue 7 (DFR0131, not used any more)

This section is a record. The screw shield DFR0131 is not used in issue 8, and no size of this section is used for a part of issue 8. The text is the text of issue 7, word for word unless a line says otherwise; the words "today", "this package" and "this file" in it mean the state of its date. Values marked "assumed" were planning values and no maker values. References inside this section to a section number mean the part of the record with the same second number: "section 2" is section 9.2.

### 9.0 Result in five lines, as of issue 7

1. The stack NUCLEO-G491RE + DFR0131 + IFX007T does NOT fit the lift box B of package rev 4.5 (the MEC-024-B body of package rev 4.5 with its lid). Sizes and positions that this file gives for the box "today" are those of that box (model as read on 20 Dec 2026). The box of this package (MEC-024-B body rev S with MEC-024-B lid rev N, part release state PRELIMINARY; the body was rev R up to issue 4 of package rev 4.6, letter corrected on 26 Dec 2026) is in 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md; its sizes are not repeated here.
2. Depth: the top of the stack is about 51.8 mm above the box floor (40.2 mm above the Nucleo top face, tolerance +3 / -2 mm assumed). The box has 44.0 mm from the floor to the lid. Missing: 7.8 mm plus lid clearance. Needed inside depth: 55 mm minimum, 58 mm recommended (today 44).
3. Width: the maker publishes no size for the DFR0131, and two reseller listings disagree: 2.65 in x 3.17 in (67.3 x 80.5 mm, a distributor catalogue) and "about 66 x 53.4 mm" (a reseller page). Neither is a maker document. Planning value for the box: the larger one, 80.5 mm across the header rows (screw terminals outboard on both sides), assumed. The electronics compartment is 74.0 mm wide and the Nucleo sits 1.5 mm and 2.5 mm from its walls. If the 80.5 mm is confirmed on the delivered unit the shield alone hits both walls (by 3.75 mm and 2.75 mm) and the side-entry wires need about 10 mm more per side: compartment width about 102 mm in the stack zone (today 74). If the board turns out to be 53.4 mm wide it stays inside the Nucleo outline and only the wire exit of its terminals has to be checked. The width is the first thing to measure on the delivered unit.
4. Length: no change needed. The five PTFIX blocks (each 12.5 x 21.6 x 17.7 mm) fit side by side in the free floor zone under the Nucleo (67.5 x 74.0 mm, 44 mm deep).
5. An enlarged box of about 64 x 175 x 129 mm outside still fits the 256 x 256 mm bed. The decision how to enlarge belongs to the mechanical team; the two numbers that drive it (DFR0131 width and height, IFX007T component height) are "to confirm on the delivered unit".

### 9.1 Position of the controller board, as of issue 7

Position in the box today (v24A1 and v24B1, body 1238 "Board, body"): X -74.6 to -73.0 (top face X -74.6, towards the lid), Y 599.5 to 682.0, Z -46.0 to 24.0. USB connector CN1 at Y 677.7 to 683.1 (upper end). Board underside 10.0 mm above the box floor; the morpho pins leave 1.4 mm to the floor.

### 9.2 DFRobot DFR0131, Proto Screw Shield-Assembled

Sources: maker product page https://www.dfrobot.com/product-468.html (opened 20 Dec 2026, "In Stock");
maker schematic https://dfimg.dfrobot.com/enshop/image/data/DFR0131/ProtoScrewShield_sc.pdf (one sheet, dated 7-Apr-2011);
maker web sheet as hosted by a distributor https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2530/DFR0131_Web.pdf (same text as the product page).
The wiki pages https://wiki.dfrobot.com/dfr0131/ and the older wiki address answered HTTP 404.

| Item | Value | Source |
|---|---|---|
| Board size | Not published by the maker. Two reseller values that disagree: (1) 2.65 in x 3.17 in = 67.3 x 80.5 mm (distributor catalogue; a second catalogue of the same distributor says 2.7 in L x 3.2 in W); (2) "about 66 mm x 53.4 mm, similar to the Arduino Uno" (reseller page, search summary only). Planning value: 67.3 x 80.5 mm, assumed, with the 80.5 mm across the header rows (terminal blocks outboard of the headers). To confirm on the delivered unit. | not maker documents: (1) catalogue listing found by search, https://manuals.plus/m/cebd4780f73f7bb3f28437339c4d369e287d721885613e2b3f71f986fa15219b.pdf; (2) search result summary of a reseller listing of DFR0131, page not opened |
| Height above the Nucleo headers | Not published. Assumed for the stack below: underside 11.0 mm above the Nucleo top face (8.5 mm socket + 2.5 mm pin-strip body), PCB 1.6 mm. To confirm on the delivered unit. | assumption, same seat height as the rev 4.5 model used for the IFX007T |
| Screw terminal groups (schematic) | JP1 "Analog", 8 poles: A0, A1, A2, A3, A4, A5, GND, GND. JP2, 6 poles: RST, 3V3, 5V, GND, GND, VIN. JP4 "Digital 0-7", 8 poles: D0 to D7. JP5 "Digital 8-13", 8 poles: D8, D9, D10, D11, D12, D13, GND, AREF. | schematic; the nets of A1, 3V3 and AREF carry no name on the sheet (N$47, N$21, N$1) and are identified by their header position |
| More power points (schematic) | JP3, 4 poles: 5V, GND, GND, VIN. JP6, 2 poles: GND, GND. The sheet does not say whether these are screw terminals or solder pads. To confirm on the delivered unit. | schematic |
| GND screw terminals | 5 certain (JP1-7, JP1-8, JP2-4, JP2-5, JP5-7). 9 if JP3 and JP6 are screw terminals. | schematic |
| 3V3 screw terminals | 1 (JP2-2) | schematic |
| 5V screw terminals | 1 (JP2-3); 2 if JP3 is a screw terminal | schematic |
| Every Arduino pin on a terminal | D0 to D13, A0 to A5, RST, AREF, VIN: one terminal each | schematic |
| Terminal pitch and wire range | Not published. To confirm on the delivered unit (gate 1 pull test covers the 0.5 to 0.6 mm component leads). | - |
| Envelope of the terminal rows used in the model (line added 21 Dec 2026, review finding A46-09) | 63.3 x 7.5 x 8.5 mm per row (length along the board x width x height above the top face of the board), one row along each long side of the board; assumed. This is a value of the mechanics paper, not a maker value: the maker publishes no terminal type, pitch, row length or height for this board. To confirm on the delivered unit (bench gate 1: length, width and height of each terminal row and its place on the board). | no maker document gives it (product page, web sheet and schematic named above were read; none has a terminal size). Assumption of 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md sections 5 and 8 (bodies 2096 and 2097 of the staged configuration B1, named "assumed"), as read in review_liftbox_mech_by_assembly.md (project record) |
| Stacking headers for a shield on top | Not stated by the maker. The schematic has two parallel header sets per connector (J1/J2/J5/J6 and J3/J4/J7/J8). To confirm on the delivered unit (bench gate 1). | product page, schematic |
| Header format | 6-pin power, 6-pin analog, 8-pin and 8-pin digital: the Arduino layout before Uno R3 (no IOREF position, no SCL/SDA positions). If the IFX007T carries R3 pin strips (8 and 10 pins), four of its pins find no socket. To confirm on the delivered unit (gate 1 "IFX007T seats"). | schematic |
| Other parts on the board | LED on D13 with 330 Ohm to GND; button "Reset" on RST; button "General" from A5 to GND; solderable proto area | schematic, product page |

Two findings for the electrical lead and procurement (no change made):
- The button "General" (S2) connects A5 to GND when pressed. A5 is the filtered current sense input (PC0). Pressing it during operation pulls the reading to zero. To confirm by the electrical lead whether the button is covered or removed by the supplier.
- The maker's page recommends this board "only when a solderable prototyping area is required" and names its Gravity Screw Shield V2 (https://www.dfrobot.com/product-659.html) as the usual choice. That board is not in the owner's list; not evaluated.

### 9.3 IFX007T shield: rows of issue 7 with the sizes of the stand-in bodies

| Item | Value | Source |
|---|---|---|
| Board size | Not verified (manual not readable). Model envelope of rev 4.5 issue 3: 68.6 x 53.4 x 1.6 mm, assumed (Arduino Uno shield outline). To confirm on the delivered unit. | v24A1 body 1832 "[envelope]" |
| Height of the parts on top | Not verified. Model envelope 15.0 mm over 54 x 40 mm, assumed. To confirm on the delivered unit. | v24A1 body 1833 "[envelope]" |
| Power terminals (VBAT, GND, U, V, W) | Type and wire size not verified. To confirm on the delivered unit. Schematic v2 names the supply terminal J3 VBAT, cable C16 2 x 2.5 mm2. | sch_v2.txt (project record) |

### 9.4 PTFIX blocks: planning allowance of issue 7

Wire entry of the PTFIX is on the top face (the 12.5 x 21.6 mm face): keep about 15 mm above the block for the conductors, so a block needs about 33 mm of depth.

### 9.5 Stack height NUCLEO + DFR0131 + IFX007T, as of issue 7

Reference: Nucleo top face = 0 (X -74.6 in the model; 11.6 mm above the box floor at X -63.0).

| Level | Height above the Nucleo top face | Basis |
|---|---|---|
| Top of the Nucleo Arduino sockets | 8.5 mm | model of the ST board; to confirm on the delivered unit |
| Underside of the DFR0131 | 11.0 mm | assumed (8.5 + 2.5 mm pin-strip body) |
| Top face of the DFR0131 | 12.6 mm | assumed PCB 1.6 mm |
| Top of the DFR0131 screw terminals | not known from the maker. Assumed in the model: 21.1 mm (12.6 + 8.5 mm, envelope of the mechanics paper, see section 2) | to confirm on the delivered unit; they must stay under the IFX007T underside where they lie under that board (gate 1). In the model both rows stand outside the outline of the assumed IFX007T board (mechanics paper section 4, item 5) |
| Underside of the IFX007T | 23.6 mm | assumed: DFR0131 sockets of the same 8.5 mm type and the same 2.5 mm seat |
| Top face of the IFX007T | 25.2 mm | assumed PCB 1.6 mm |
| Top of the tallest IFX007T part | 40.2 mm | assumed: 15.0 mm model envelope |

Stack height above the Nucleo top face: 40.2 mm, tolerance +3 / -2 mm assumed (two plug joints, unknown socket type of the DFR0131, unverified part height of the IFX007T).
Above the box floor: 51.8 mm. Total height of the stack from the tips of the morpho pins under the Nucleo: 40.2 + 1.6 + 8.6 = 50.4 mm.
To confirm on the delivered unit: socket height and PCB thickness of the DFR0131; whether its screw terminals and their solder tails clear the IFX007T above and the Nucleo morpho pin tips below (model: morpho tips 8.4 mm above the Nucleo top face, DFR0131 underside at 11.0 mm: 2.6 mm gap before any solder tail); real height of the IFX007T parts; that the IFX007T pin strips reach full depth.

### 9.6 The lift box of package rev 4.5 and the fit, as of issue 7

Bodies (the same index and box in v24A1 and v24B1; only these two bodies were loaded, scripts find_box.py (project record) and box_faces.py with their outputs):
- i = 1918, the MEC-024-B body of package rev 4.5 (its name in the model lists names the seat of the controller board under its three holes: boss with M3 x 5.7 insert, two pegs dia 3.0, two retaining hooks at the top edge; lid insert bores 6.7 deep; 2 tie slot pairs in the channel wall; windows of the channel wall 28 mm high, window edges R2; the list of that package used the name of the board of the earlier firmware for the controller board), box X -110.0 to -60.0, Y 524.0 to 699.0, Z -50.5 to 50.5 (50 x 175 x 101 mm).
- i = 1919, the MEC-024-B lid of package rev 4.5 (its name in the model lists: 4 countersinks dia 6.6 x 90 deg for ISO 10642 M3; hole at Y 695 Z 22.5 full round; 4 ventilation slots 3 x 40), box X -110.0 to -107.0, Y 524.0 to 699.0, Z -50.5 to 47.2 (3 x 175 x 97.8 mm).
- For reference, box A: i = 1912 body rev R and i = 1917 lid rev L, Y 349.0 to 524.0, same section (model as read on 20 Dec 2026; the body of box A is rev S since issue 5 of package rev 4.6, the lid stays rev L).
- The present board envelopes: i = 1832 "IFX007T shield board on NUCLEO [envelope]" (X -87.2 to -85.6) and i = 1833 "IFX007T shield components [envelope]" (X -102.2 to -87.2): today 4.8 mm to the lid.

Inside size of the electronics compartment of box B today (planar faces of body 1918):
- Depth (X): floor X -63.0 to lid inner face X -107.0 = 44.0 mm.
- Width (Z): outer wall inner face Z -47.5 to channel wall Z 26.5 = 74.0 mm. Channel wall Z 26.5 to 29.5; cable channel Z 29.5 to 47.5 (18 mm).
- Length (Y): Y 532.0 to 691.0 = 159.0 mm (recess to Y 696.0 between Z -39.5 and 18.5 at the USB end).
- Free floor zone under the Nucleo: Y 532.0 to 599.5 = 67.5 mm long, 74.0 mm wide, 44.0 mm deep (a rim 2.5 mm high stands at Y 554.5 to 595.5, Z -46.5 to 22.5).

Fit with the lid closed:

| Check | Needs | Has | Result |
|---|---|---|---|
| Depth of the stack | 51.8 mm (+3 / -2) above the floor, plus 3 mm to the lid | 44.0 mm | NO: 7.8 mm too tall before clearance |
| Width of the DFR0131 | 80.5 mm (assumed) centred on the Nucleo: Z -51.25 to 29.25 | Z -47.5 to 26.5 | NO if the 80.5 mm is confirmed: 3.75 mm into the outer wall, 2.75 mm into the channel wall |
| Wire exit of the shield terminals | about 10 mm per side (side entry assumed) | 1.5 mm and 2.5 mm beside the Nucleo | NO |
| Five PTFIX blocks in one row | 5 x 12.5 + 4 x 1 = 66.5 mm wide, 21.6 mm long, 17.7 + 15 = 32.7 mm deep | 74.0 x 67.5 x 44.0 mm | YES: 7.5 mm spare in width, 45.9 mm of length left for the resistor and diode bodies and the wire loops, 11.3 mm spare in depth |
| Cable room over the IFX007T | 3 mm minimum (the power wires leave sideways) | none | NO |

Notes added 21 Dec 2026 (review of the mechanics paper by the assembly engineer):
- This section describes the lift box B of package rev 4.5 (the MEC-024-B body of package rev 4.5 with its lid) and what it lacked. The box of rev 4.6 (body rev S since issue 5 and rev R up to issue 4, lid rev N, retainer MEC-024-C, terminal frame MEC-024-D) is in 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md; its sizes are not repeated here.
- Row "Five PTFIX blocks in one row" (review finding A46-06): the 1 mm between two blocks is a planning allowance of this file. It is not a maker value: the data sheet gives the block width of 12.5 mm and no document read for this file asks for a gap between blocks. Five blocks side by side without a gap are 5 x 12.5 = 62.5 mm by the data sheet; the mechanics paper uses a pocket of 63.0 mm. Whether five delivered blocks line up within that pocket: to confirm on the delivered unit (bench gate 1).

Inside size the box needs (electronics compartment):
- Depth: 55 mm minimum (51.8 + 3.2), 58 mm recommended so that the +3 mm tolerance is covered (today 44).
- Width in the stack zone (Y about 595 to 675): about 102 mm if the DFR0131 is 80.5 mm wide with side wire entry (today 74). If the delivered board is narrower, width = board width + 2 x 10 mm.
- Length: 159 mm is enough.
- With 3 mm walls, a 3 mm lid and the present 18 mm channel the outside becomes about 64 x 175 x 129 mm. Footprint 175 x 129 mm: inside the 256 x 256 mm bed and under the 230 mm part length.
The lid screws are ISO 10642 M3 x 8 in M3 x 5.7 inserts; a deeper box changes the body only if the lid stays flat.

### 9.7 Corrections of this file up to issue 7

Lines of the head:
- Corrected 2026-12-21 01:00 by the author after the review record review_liftbox_mech_by_assembly.md (project record): one table row in section 2, one in section 5, two notes in section 6; table "finding, where changed" at the end. Signed: SENIOR ELECTRONICS ENGINEER.
- Corrected 2026-12-21 04:05 by the author on the order of the system architect of 21 Dec 2026 04:01 (decision K46-33 items 1 and 6; this paper goes into the package): the lift box B body and lid of package rev 4.5 are named without a revision letter (section 0 item 1; section 6, two body lines and one note), the box of this package with its current revisions; one sentence under the heading of section 7 says that no fallback drawing exists. No value changed; second table at the end. Signed: SENIOR ELECTRONICS ENGINEER.
- Corrected 2026-12-25 11:08 by the author on an order of the system architect of 25 Dec 2026 (input of the electrical lead of 24 Dec 2026: the lift controller is the NUCLEO-G491RE only; this paper goes into the package): two lines name the board of the source model and of the earlier firmware by what it is, not by its type (section 1, row on the footprint; section 6, first body line); table "reason, where changed" at the end. No value and no result changed. Signed: SENIOR ELECTRONICS ENGINEER.

Signatures and tables:

Written by the senior electronics engineer of the design team, 2026-12-20 17:53
Updated by the same author, 2026-12-20 18:09: second reseller value for the DFR0131 size added (the two disagree); PTFIX RD and P-CO values now from the Phoenix data sheets; AREF note; scripts moved to scripts (project record).

Correction of 2026-12-21 01:00, by the same author, after review_liftbox_mech_by_assembly.md (project record):

| Finding | Where changed |
|---|---|
| A46-09, the envelope of the terminal rows 63.3 x 7.5 x 8.5 has no source line | section 2, new table row "Envelope of the terminal rows used in the model" (assumed value of the mechanics paper; no maker document gives it; to confirm on the delivered unit); section 5, row "Top of the DFR0131 screw terminals" now names the assumed level |
| A46-06, source of the 1 mm between the PTFIX blocks | section 6, notes before "Inside size the box needs": planning allowance of this file, not a maker value |

No other value of this file was changed. No maker document was opened for this correction. The copy before it is dims_liftbox.md.before_A46_20261221_0050 (project record).
Written by the senior electronics engineer of the design team, 2026-12-21 01:00

Correction of 2026-12-21 04:05, by the same author, on the order of the system architect of 21 Dec 2026 04:01 (decision K46-33 items 1 and 6):

| Reason | Where changed |
|---|---|
| This paper goes into the package; a paper of the package names a part of an earlier package without its revision letter | section 0 item 1: the box that the stack does not fit is "the lift box B of package rev 4.5 (the MEC-024-B body of package rev 4.5 with its lid)"; two sentences added there: what "today" means for the box in this file, and where the box of this package is (MEC-024-B body rev R on that date and rev S since issue 5 of package rev 4.6, MEC-024-B lid rev N, part release state PRELIMINARY). Section 6: the two body lines and the first note of 21 Dec name the body and the lid of package rev 4.5 without the letter; the quotation marks around the two body names are gone because the names are no longer quoted in full (the full names as read from the model are in the copy before this correction) |
| Finding PO46-08 of the acceptance by the Product Owner, decision K46-33 item 6: the wiring drawings of the fallbacks are not drawn in this run | section 7: one sentence under the heading |

Counts: revision letters of the body and of the lid of package rev 4.5 in this file: 3 and 3 before, 0 and 0 after. Box A (body rev R, lid rev L) is not changed in issues 1 to 4 of this package and keeps its letters there; its body is rev S since issue 5. No value of this file was changed. No maker document was opened for this correction. The copy before it is dims_liftbox.md.before_K46-33_20261221_0405 (project record).
Written by the senior electronics engineer of the design team, 2026-12-21 04:05

Correction of 2026-12-25 11:08, by the same author, on an order of the system architect of 25 Dec 2026:

| Reason | Where changed |
|---|---|
| Input of the electrical lead of 24 Dec 2026: the lift controller is the NUCLEO-G491RE only; a paper of the package does not print the type of the board that the NUCLEO-G491RE replaced | section 1, row on the footprint: the item reads "Same footprint as the board of the source model" and the value names "the board of the source model" beside the NUCLEO-G431RB and the NUCLEO-G491RE; the confirmation and its source (UM2505 Introduction p. 1 and Table 1 p. 3) are unchanged |
| The same | section 6, body line i = 1918: the name of the body in the model lists is given as "names the seat of the controller board", with the remark that the list of package rev 4.5 used the name of the board of the earlier firmware; every feature and every number of the line is unchanged |

Counts: type of the replaced board in this file: 3 before, 0 after. No value and no result of this file was changed. No maker document was opened for this correction. The copy before it is dims_liftbox.md.before_i5_26b (project record).
Written by the senior electronics engineer of the design team, 2026-12-25 11:08

Correction of 2026-12-26 00:12, by the same author, on an order of the system architect of 26 Dec 2026: the body of MEC-024-B is rev S in issue 5 of package rev 4.6 (rev R in issue 4; change list of issue 4 to issue 5, row MEC-024-B lift box body: depth of the 9 blind bores dia 4 for heat-set inserts, model size 6.7 mm becomes 6.85 mm, the middle of the band 6.7 -0 / +0.3 of the drawing; the lid stays rev N; part release state PRELIMINARY). The body of MEC-024-A is rev S in issue 5 as well (same row kind, 4 blind bores); its lid stays rev L. Changed: the letter in section 0 item 1, in the reference line of box A in section 6 and in the note that begins "This section describes the lift box B of package rev 4.5", and the two places of the correction of 21 Dec 2026 04:05 that named the letters of that date. Letters only: no size, position or value of this file was changed, and no size of the box of rev 4.6 is quoted in this file. No maker document was opened for this correction. The copy before it is dims_liftbox.md.before_i5_75 (project record).
Written by the senior electronics engineer of the design team, 2026-12-26 00:12

### 9.8 List of what was not verified, as of issue 7

- Infineon user manual not read: IFX007T board size, part height, power terminal type, on-board resistor values.
- DFR0131: board size, height, terminal pitch, wire range, stacking headers, type of JP3 and JP6. The maker publishes none of these.
- Nucleo height with headers: model value, not from UM2505.
- PTFIX GY data sheet not opened (size taken from the BK and RD sheets).
- AREF terminal of the DFR0131 (JP5-8): on the Nucleo this position is VREFP, the VREF+ of the G491 (UM2505 Table 15, CN5 pin 8). Nothing may be connected to it.
- The CAN3 lift-end transceiver board is not a body inside the box B region of the model; its place in the box was not checked here.

### 9.9 Row of the fallback table for the DFR0060, as of issue 7

| Part | Size | Other data | Source |
|---|---|---|---|
| DFRobot DFR0060, Screw Shield | two boards ("Comes with two shields"), "Dimensions: 20mm x 65mm"; height not published | plugs into the Arduino headers; whether a shield can sit on top is not stated: to confirm on the delivered unit | https://www.dfrobot.com/product-71.html, https://wiki.dfrobot.com/dfr0060/ |

## 10. Changes of this file for issue 8

| Reason | Where changed |
|---|---|
| The screw shield of lift box B is the DFR0060; the file described the DFR0131 as the shield in use | section 0 and section 2 are new; sections 5, 6 and 8 are written for the parts of issue 8; the text on the DFR0131 is moved to section 9 |
| Four lever connectors WAGO are new in lift box B | section 4.1 is new, sizes from the two maker data sheets |
| Only values with a source stand in the sections in use | section 3: the sizes of the two stand-in bodies are moved to section 9.3 and the terminal row has the wire of issue 8; section 4: the size of the grey PTFIX block is open, the planning allowance is moved to section 9.4 |
| The DFR0060 is no fallback any more | section 7: the row points to section 2; the old row is in section 9.9 |

No part, no drawing and no model was changed for this correction. Nothing was measured. The copy before it is dims_liftbox.md.before_i8_dfr0060 (project record).
Written by the manufacturing technology engineer of the design team, 2026-12-31 06:17
