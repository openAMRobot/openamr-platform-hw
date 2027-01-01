# Measurement sheets for the held parts, rev 4.6 issue 8

Document OAMR2-DOC-032. Paper of the design team for package rev 4.6 issue 8. Author: quality engineer (incoming inspection and measurement), 23 December 2026.

Updated on 25 December 2026 for package rev 4.6 issue 5 (the paper was new in package rev 4.6 issue 4), from the task of the owner of the design for that issue (fabricator points of 24 December 2026, item "held parts"). Who measures: the team of our own build. When: after delivery, early January 2027. Hub motors: delivery expected around 31 December 2026 (section 4 and sheet 6). New with this update: the who and when lines of section 1 and of every sheet, section 4 (hub motors and the hold of the check at rated load), sheet 6 (readings on the delivered hub motors), the line on the missing maker drawing of the USB hub (sheet 1, section 1.1) and the controller board of sheet 3 (section 3.2: NUCLEO-G491RE only). No nominal, no band and no state of a part of sheets 1 to 5 changed.

Updated on 28 December 2026 for package rev 4.6 issue 7 by the test and validation engineer (decisions of the owner of the design of 27 and 28 December 2026). New with this update: sheet 7 (CAN board KAmod CAN TJA1051, for the printed CAN board carrier; the limit and the second reading of its row K7 were added later on the same day, for the board at the raised place of the control cartridge), sheet 8 (screw DIN 7500 form M M8 x 35), sheet 9 (lift column, with the values that the DOLD maker STEP Hexalift EB530 Hub350 gives), the sources S20 to S24, and in section 4 and in sheet 6 the maker drawing of the hub motor that is now on record: ZLTECH maker drawing ZLLG80ASM250-L-B2_V1.01_double_shaft.pdf (V1.00, dated 9 Oct 2026). Sheets 1 to 5 are unchanged; in sheet 6 no reading, band or method is changed. Nothing was delivered, measured or powered by the design team. Corrected on 29 December 2026: CBC-01 rev A is counted with the made parts that are not released (section 1), and when it is printed (sheet 7, section 7.5); the note numbers of the two drawings of MEC-024-B (section 3.1); the ribs and the two diameters of the screw channels (sheet 9, L5 and L8), read again from the maker model by the model engineer; the file and section of source S23.

Updated on 30 December 2026 for package rev 4.6 issue 8 by the technical writer (answer of the electrical lead of 29 December 2026, approved by the owner of the design; work of the mechanical engineer of 30 December 2026). Sheet 1 of issue 7 measured the StarTech ST7300USBME, which is no longer bought (record of issue 7): that sheet is void. A filled form of it is not used. Sheet 1 is written again for the hub EXSYS EX-1274HMV and gives the values for the rear box UPR-J01-R rev B; the plate HSP-01 is not made any more. Sheets 3 and 4 carry the screw shield DFRobot DFR0060, the body MEC-024-B rev T and the retainer MEC-024-C rev B. The rating of the motor wheel pair is 120 kg per pair, confirmed in writing by the maker. New with this update: sheet 10 (the two plugs of the lift lead, for the plug seat LFS-04), sheet 11 (trial print of the lead bar LFS-05) row B14 of sheet 3 (the four lever connectors in lift box B) and the sources S25 to S30.

> This paper releases no part. PT-01 rev E stays on HOLD. UPR-J01-R rev B, MEC-024-B (body rev T and lid rev N), MEC-024-C rev B, MEC-024-D rev A, CBC-01 rev A, LFS-04 rev A and LFS-05 rev A stay PRELIMINARY. Their states are those of package rev 4.6 issue 8, and no status word of a change is altered by this paper. Nothing was built, measured or powered by the design team: every nominal below is a drawing value, a maker value or an assumed value, and it is marked as such.

## 1. Purpose

Seven made parts are not released because one of their sizes follows a bought item that nobody has measured yet (sheets 1 to 5, sheet 7 and sheet 10; the sixth is the CAN board carrier CBC-01 rev A, the seventh the plug seat LFS-04 rev A). Each sheet says what is measured on the delivered item, with which instrument and how, and carries the form for the readings. Whoever has the delivered item first measures it (our own build or the Use Case 1 team); the part is released within 2 working days after the filled sheet arrives. Who and when, by the task of package rev 4.6 issue 5 (25 December 2026): who: the team of our own build (named in the sentence before); when: after delivery, early January 2027. No calendar day is set: the measurement follows the delivery of the item. Sheet 6 is of another kind: it holds no made part and releases none. It takes, on the delivered hub motors at rest, the readings that entries of the open points register wait for. Sheet 11 is of a third kind: the lead bar LFS-05 rev A waits for no size of a bought item. Its trial print is measured and tried on the delivered lift column, by the person who prints it.

| Sheet | Part | State | Delivered item to measure | Open points register | Dimensions | With a band / reading only |
|---|---|---|---|---|---|---|
| 1 | UPR-J01-R rev B, rear box with its lid, for the USB hub (what waits for this sheet: the print of both parts, the trial print too) | PRELIMINARY | USB hub EXSYS EX-1274HMV (BOM line CMP-009) | OP-17 | H1 to H8 | 0 / 8 |
| 2 | PT-01 rev E, insulating plate | HOLD | negative stud bar Blue Sea Systems 2127 (PWR-017) and Class T fuse block Blue Sea Systems 5007100 (PWR-003-H) | OP-62, OP-34 | P1 to P7 | 4 / 3 |
| 3 | MEC-024-B, lift box B, body rev T and lid rev N | PRELIMINARY | screw shield DFRobot DFR0060 (CTL-017-PSH) on the controller board NUCLEO-G491RE (CTL-017), with the power stage shield Infineon BLDCSHIELDIFX007TTOBO1 (CTL-017-BRIDGE); four lever connectors WAGO 221-412 and 221-413 | OP-324, OP-320, OP-532 | B1 to B14 | 9 / 5 |
| 4 | MEC-024-C rev B, shield retainer of lift box B | PRELIMINARY | the power stage shield on the stack of sheet 3 | OP-324, OP-320 | C1 to C4 | 2 / 2 |
| 5 | MEC-024-D rev A, terminal frame of lift box B | PRELIMINARY | five distribution blocks Phoenix Contact PTFIX 6X1,5 (CTL-017-TB-BK, -GY, -RD) | OP-324, OP-320 | D1 to D4 | 3 / 1 |
| 6 | Hub motors (DRV-001); no made part | no part held; open entries of the register | 2 hub motors ZLTECH ZLLG80ASM250-L-B2 V1.01 (BOM line DRV-001) | OP-168, OP-314, OP-205, OP-217 | HM1 to HM6 | 0 / 6 |
| 7 | CBC-01 rev A, printed CAN board carrier, one design for the four positions (new in package rev 4.6 issue 7) | PRELIMINARY | CAN board KamamiLabs KAmod CAN TJA1051, 4 per robot | OP-502, OP-499 | K1 to K10 | 1 / 9 |
| 8 | Screw joints of the lift column with DIN 7500 form M M8 x 35 (MEC-004 on the top of the moving profile, and the column foot); no made part | no part held; open entries of the register | screws DIN 7500 form M M8 x 35, 10 per robot | OP-496, OP-503 to OP-508 | F1 to F5 | 0 / 5 |
| 9 | Lift column; no made part | no part held; open entries of the register | lift column DOLD Hexalift EB530, stroke 350 mm, as delivered | OP-467, OP-496, OP-503 to OP-508 | L1 to L8 | 0 / 8 |
| 10 | LFS-04 rev A, plug seat of the lift lead (new in package rev 4.6 issue 8) | PRELIMINARY | the two plugs of the lift lead: plug of the 2 m lead of the lift column (MEC-018) and plug of the lead Molex 215328-2083 (electrical BOM v5.8, line A-14) | OP-326, OP-510 | LP1 to LP6 | 0 / 6 |
| 11 | LFS-05 rev A, lead bar of the lift lead (new in package rev 4.6 issue 8) | PRELIMINARY | no bought item: the trial print of the part, tried on the delivered lift column | no entry of its own | T1 to T8 | 7 / 1 |

BOM lines are those of the electrical BOM v5.6 proposal in folder 06_BOM. Sheets 3 to 5 carry the sizes of bench gate 1 (11_QA/bench_gates.md, section 4, steps 3, 7, 8, 10, 12 and 13) that decide the printed parts. For these sizes the filled and signed sheet is the record of the measurement that bench gate 1 asks for, whoever measured (our own build or the Use Case 1 team). Register entry OP-329 is the entry of the three fallback shields: if a fallback part takes the place of the DFR0060, sheets 3 and 4 are filled again for that part.

Of the 37 dimensions of sheets 1 to 5, 18 carry a band; the 6 readings of sheet 6 carry none. Where the band cell of a row reads "No band set" (19 rows of sheets 1 to 5 and the 6 rows of sheet 6), the reading alone is asked for, and the design team evaluates it within the 2 working days of the sentence above. The bands of the printed parts (sheets 3 to 5) are checked again against the first trial print (check X12 of the bench gates); this check is done by the design team, not by the person who measures.

Sheets 7 to 9, new in package rev 4.6 issue 7: of their 23 rows (K1 to K10, F1 to F5, L1 to L8) one carries a band, K7 of sheet 7, by its reading (b), for the board at the place CAN2; the other 22 rows carry none. Row K7 asks for two readings and is counted once. A nominal that a maker gives is printed with its source; where no source gives a value, the cell reads "to measure on the delivered unit". The design team evaluates the readings as the sentence above says.

Sheets 10 and 11, new in package rev 4.6 issue 8: the 6 rows of sheet 10 (LP1 to LP6) carry no nominal and no band. Of the 8 rows of sheet 11 (T1 to T8) 7 carry a band or a condition to answer with yes or no; T6 carries none. For these two sheets the 2 working days of the first paragraph count for the answer of the design team on the file. LFS-04 rev A and LFS-05 rev A stay PRELIMINARY until they are printed and checked.

## 2. Rules for all sheets

1. Pieces: at least the pieces that go into the first robot; each sheet gives the count. Further delivered pieces are measured too, each in its own column of the form.
2. Readings: in mm with two decimals. Every reading is written down as read; no mean value on the form. Three readings per dimension and piece unless the sheet says otherwise.
3. Instruments, as a workshop has them: digital calliper with a resolution of 0.01 mm (150 mm; 200 mm for sheet 2 and for H5), a set of pin gauges in steps of 0.05 mm or finer, feeler gauges 0.05 to 1.00 mm, a straight edge or steel rule, a thread pitch gauge, a flat plate (surface plate or thick float glass) with a height gauge or with the depth rod of the calliper. The zero of the calliper is checked with closed jaws and on one pin gauge of known size before and after the work. Kind and number of every instrument go on the form.
4. Item and instruments are at room temperature. Boards are handled with ESD protection and with no supply connected. Nothing is tightened, cut, bent or soldered for a measurement, and no housing is opened. The only parts that are taken off are the two that a sheet names, all removable parts of the delivered item: the insulating cover of the fuse block (sheet 2, section 2.2) and the axle nuts and axle washers of the hub motors, where they are delivered on the shaft ends (sheet 6, section 6.2).
5. Centre distance of two holes: a pin gauge that sits without play goes into each hole; measure over the two pins with the outside jaws and subtract one pin diameter (two pins of the same diameter). In a threaded hole use the largest pin that enters the thread.
6. Hole diameter: the largest pin gauge that enters under its own weight is the reading.
7. Band: the range of the reading inside which our part is released as it is drawn. It follows from the free distance or the fit that the drawing or the model gives round the bought item, and each band names its source. For the plate PT-01 the position tolerance of its own holes, as printed on the drawing, is deducted. For the printed parts the free distance of the model is used in full: the print tolerance is not deducted, because the first print is a trial print with its own check (measurement X12 of the bench gates). A distance that a paper of the package asks to keep (for example 10 mm of wire room) is kept.
8. "No band set" in the band cell of a row: the reading is taken and recorded like every other one, and the column "In the band" of the form gets the words "not set". Three of these rows state a limit all the same (P4, C1, D3). If the reading breaks that limit, the column gets "no" in place of "not set" and the remark column gets the words "limit broken"; such a reading is handled as a reading outside the band.
9. A reading at a limit of its band is marked "at the limit" in the remark column.
10. Photographs: the item with its label, and each measured feature with a rule beside it, square to the face. File names go on the form.
11. Form: the readings are written in the order in which the first column names them. Where a cell is too small, they go on an added page that carries the number of the sheet and of the dimension, the date and the signature.

## 3. Sources of the nominals

The addresses are those cited in the records of the design team; they were not opened again for this paper.

- S1: EXSYS, data sheet of the EX-1274HMV, https://www.exsys.de/NetiMedia/download?mediaId=0195681a1eeb7370a9ca3a57f78af1de (p. 2: 132.6 x 64.95 x 35.9 mm; no distance of the fixing holes is printed).
- S2: EXSYS, STEP model of the EX-1274HMV, https://www.exsys.de/NetiMedia/download?mediaId=0197ee2df3b3768789d2ddaafa5b15a7 (box of the body with the supply terminal 132.6 x 74.35 x 36.0 mm, read in the model).
- S3: Blue Sea Systems 2127, dimensioned drawing rev 3, https://d2pyqm2yd3fw2i.cloudfront.net/files/resources/dimensioned_drawing/2127.pdf (two mounting holes "clearance for #10 or M5" on 133.4 centres, base flange height 10.2); product page https://www.bluesea.com/products/2127.
- S4: Blue Sea Systems 5007100, dimensioned drawing rev 1, https://d2pyqm2yd3fw2i.cloudfront.net/files/resources/dimensioned_drawing/5007100.pdf (four mounting holes on 158.8 x 33.5, "mounting holes for 1/4 in or M6 hardware").
- S5: STMicroelectronics, user manual UM2505 Rev 7, https://www.st.com/resource/en/user_manual/um2505-stm32g4-nucleo64-boards-mb1367-stmicroelectronics.pdf (Figure 6, p. 11: outline 70.00 x 82.50, morpho rows 63.50 apart, Arduino rows 48.26 apart; Table 1, p. 3: board MB1367).
- S6: DFRobot DFR0060, page of the maker https://wiki.dfrobot.com/dfr0060, with its dimension drawing https://dfimg.dfrobot.com/wiki/17213/DFR0060_screw-shield-for-arduino_dimension_v0.zip and its STEP model https://dfimg.dfrobot.com/wiki/17213/DFR0060_screw-shield-for-arduino_stpfile_v0.zip (sizes read in the STEP model by the mechanical engineer; the model gives no height over the controller board).
- S7: Phoenix Contact, data sheet PTFIX 6X1,5 BK 3002781, read from https://docs.rs-online.com/2f4f/A700000006839212.pdf (p. 2: 12.5 x 21.6 x 17.7 mm).
- S8: Phoenix Contact, data sheet PTFIX 6X1,5 RD 3002765, read from https://datasheet.octopart.com/3002765-Phoenix-Contact-datasheet-140323155.pdf (same size). The data sheet of the grey block 3002757 was not opened.
- S9: Infineon, product page https://www.infineon.com/evaluation-board/BLDC-SHIELD-IFX007T (no board size read; the user manual is behind the login of the maker).
- S10: 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md (maker values and assumed values of the stack).
- S11: 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md (section 5.1: free distances of the model; section 8: which size hangs on which; section 11: open points). For the parts changed in issue 8, body rev T and retainer rev B, the places are those of the model of issue 8, read by the mechanical engineer on 30 December 2026.
- S12: 11_QA/bench_gates.md, section 4 (bench gate 1) and row X12 of section 12.
- S13: the drawings of the five parts in package rev 4.6 issue 3, and the open points register OAMR2-DOC-003.
- S14: record of the rear box UPR-J01-R rev B (project record of the mechanical engineer, 30 December 2026): places and free distances of the hub in the box.
- S15: record of the seat of the controller board (project record of the rev 4.5 round): hole places of the board model.
- S16: open points register OAMR2-DOC-003, entries OP-168, OP-205, OP-217, OP-314 and OP-367, and the closed entry OP-219.
- S17: assembly guide, steps "Outer wheel brackets WHB-01 onto the hub motors (bench)" and "Hub motors with WHB-01 into the base, inner brackets WHB-02, brake screws" (inner and outer shaft end; axle nut M14 x 1.5; hold point "axle nut torque"; gap of 7.80 between the web of WHB-02 and the brake face, measured in the model; spacer rule; note on the brake).
- S18: record of the brake gap (project record of the rev 4.5 round): web of WHB-02 to the brake face, 7.80 at the six screw places of the model.
- S19: electrical BOM v5.6 proposal, folder 06_BOM, line DRV-001 (item 3.01): maker and type of the hub motor.
- S20: KamamiLabs, page of the maker for the KAmod CAN TJA1051, https://wiki.kamamilabs.com/index.php?title=KAmod_CAN_TJA1051, with its dimension drawing https://wiki.kamamilabs.com/images/0/04/KAmod_CAN_TJA1051_dimm.png (read on 28 Dec 2026 by the electronics engineer: outline 32 x 19 mm; two holes dia 3.2 mm, 24 mm apart along the 32 mm side, 3.5 mm from the long edge on the side of the bus plug; switch SW1 marked "TERM ON/OFF"; bus plug 3-pin, pitch 3.81, marked CAN H, GND, CAN L; header 1 x 7 delivered loose). Not given there: distance of the holes from the short edges, board thickness, component height, overhang of the bus plug, position of the header pads, which position of the switch is ON.
- S21: CAN board change note of the electrical lead of 27 December 2026, approved by the owner of the design (four boards; termination switch set and recorded at assembly).
- S22: DOLD maker STEP Hexalift EB530 Hub350, a 3D model of the maker (350 mm stroke, retracted 530 mm), on record with the design team since 28 December 2026. The values of sheet 9 are those that the model engineer read from it on 28 December 2026 (a measurement in the model, not on a part). The file is the variant with mounting brackets; the column that the package selects is the variant without them.
- S23: calculation addendum of issue 7 to the calculation of the fixing of the arm post, file 13_Calculations/MEC-003_arm_post_fixing_addendum_issue7.md, section 3 (joint of MEC-004 to the top of the moving profile with 6 x DIN 7500 form M M8 x 35; depth of the screw in the profile), and the list of open questions of the structural engineer of issue 7 (question SQ-08: head height, head diameter, length and forming end of the delivered screw).
- S24: ZLTECH maker drawing ZLLG80ASM250-L-B2_V1.01_double_shaft.pdf (V1.00, dated 9 Oct 2026), on record with the design team since 28 December 2026 (one page; title block: Shenzhen Zhongling Technology Co., Ltd., "Robot hub motor").
- S25: supplier and part sheet of the lift column DOLD Hexalift V4, 350 mm, of 8 October 2026, on record with the design team since 28 December 2026: motor cable of 2,000 mm with a Molex Mini-Fit Jr. connector, 8 pins. No size of the plug and no diameter of the lead is given there.
- S26: electrical BOM v5.8 of the electrical lead of 29 December 2026, line A-14: lead Molex 215328-2083, plug with pins to eight open wires, 0.6 m; page of the maker https://www.molex.com/en-us/products/part-detail/2153282083. No size of the plug is on record; the sales drawing of the maker was not read.
- S27: record of the parts LFS-04 rev A and LFS-05 rev A (project record of the mechanical engineer, 30 December 2026): sizes and places in the model; slot opening of the lift column in the model, read by the independent quality engineer on 30 December 2026.
- S28: record of the small screw joints of issue 8 (project record of the structural engineer, 30 December 2026) and the assembly guide, step of the lift boxes, action 1: ISO 4762 M6 x 12 without washer, 1.0 Nm, dry, once more to 1.0 Nm after the first warm run, and the length check. Calculated, not tested.
- S29: drawing of LFS-05 rev A in this package: general tolerance ISO 2768-c.
- S30: WAGO, pages of the maker for the lever connectors 221-412, https://www.wago.com/us/wire-splicing-connectors/compact-splicing-connector/p/221-412, and 221-413, https://www.wago.com/us/wire-splicing-connectors/compact-splicing-connector/p/221-413 (width, height and depth 13.1 x 8.3 x 18.6 mm for the 221-412 and 18.7 x 8.3 x 18.6 mm for the 221-413; maker data sheets of 23.10.2020, page 1, dimension drawing, and page 3, read on 31 December 2026 as https://cdn.yesss.co.uk/documents/59447.pdf and https://cdn.yesss.co.uk/documents/59435.pdf; no tolerance is on record). Note: the seat of the 221-413 in the model was made for 18.8 x 8.4 x 18.6 mm, 0.1 mm wider and 0.1 mm higher than the data sheet. Seats: STEP file of the body MEC-024-B rev T and report of the fit check, OAMR2-DOC-033.

## 4. Hub motors: delivery, who and when, and the hold of the check at rated load

The readings on the delivered hub motors are those of sheet 6. None of the five held parts of sheets 1 to 5 follows a size of a hub motor. The table states what the task of package rev 4.6 issue 5 says about the hub motors and the state of the hold point that stands on them. Nothing in it is a measurement or a result.

| Field | Entry |
|---|---|
| Item | Hub motor with driven wheel (motor wheel), 2 per robot, BOM line DRV-001 (item 3.01) |
| Delivery | expected around 31 December 2026 |
| Who measures the delivered hub motors | the team of our own build |
| When | after delivery, early January 2027 |
| What is measured | Sheet 6, readings HM1 to HM6: type label, rating plate, papers of the box, axle nut torque if the maker gives it and the axle thread, place of the brake face, whether the shaft ends turn. No reading under supply or under load |
| Hold point on the hub motors | Assembly guide, step "First robot only: check at rated load of the wheel mounts (brackets WHB-01)" (step 35 of the guide of package rev 4.6 issue 4), open points register OP-217: no weight is added before the answer of the electrical lead on the rating of the hub motor pair is on record |
| State of the hold, 25 December 2026 | The hold of step 35 stays |
| Maker file, state of 28 December 2026 (package rev 4.6 issue 7) | On record with the design team: ZLTECH maker drawing ZLLG80ASM250-L-B2_V1.01_double_shaft.pdf (V1.00, dated 9 Oct 2026) (S24). Issue 6 of this paper named a maker drawing of the motor wheels of 24 November 2026 as missing; no file with that date is on record, and the note of the owner of the design with the maker files says that the files received again on 23 November 2026 have the same size as those on record. Rating of the pair, state of 30 December 2026: 120 kg per pair, confirmed in writing by the maker ZLTECH on 24 November 2026 (OP-219); the other figure on the drawing V1.00 of 9 October 2026 is an error of that drawing. The payload limits of the package are computed with it. This paper uses no rating as a nominal |
| What lifts the hold | The answer of the electrical lead on record (OP-217). The rating that the hold asks for is given: 120 kg per pair, confirmed in writing by the maker ZLTECH on 24 November 2026 (OP-219); the other figure on the drawing V1.00 of 9 October 2026 is an error of that drawing |
| State of the hold, 30 December 2026 | The hold of step 35 stays: no weight is added before the electrical lead has answered on record (OP-217). This paper lifts no hold |

<pagebreak>

## Sheet 1: UPR-J01-R rev B, rear box, for the USB hub

### 1.1 Part, state and reason of the hold

UPR-J01-R rev B, rear box at the top of the lift, with its lid UPR-J01-LID-R rev B, printed parts, 1 of each per robot. State: PRELIMINARY: rev B and its lid may be printed and fitted for a trial after the delivered USB hub EXSYS EX-1274HMV has been measured and its outline and hole pattern agree with the drawing; before that they are not printed. Both arms stay without power until the limits of joint 2 (1 to 167 deg, 0 deg = arm hanging, positive outwards) and joint 1 (-80 to 188 deg, 0 deg = arm hanging, positive to the front and up) are confirmed in writing and set for both arms. Support both arms before their supply is taken off. Full text: guide step of the rear box. A robot that already has rev A with HSP-01 keeps both as they are until its hub is changed. Not released by this paper.

Reason of this sheet: the USB hub hangs with the two flanges of its own case on the right wall of the box, two screws ISO 10642 M3 x 12. The distance of the two flange holes is known from the maker model only, and the maker prints three sizes for the body (S1, S2). Open points register, entry OP-17.

The plate HSP-01 is not made any more. A robot that has the rear box rev A with this plate is not measured with this sheet.

### 1.2 Delivered item to measure

USB hub EXSYS EX-1274HMV, 4 ports (2 x USB-C, 2 x USB-A), BOM line CMP-009, 1 per robot. Measure 1 piece at least: the hub that goes into the first robot. The hub is not opened and not powered. Fixing parts that lie in the box (brackets, screws) are kept and photographed.

### 1.3 Dimensions

View for H1 to H7: on the face of the hub that lies against the wall (the face of the two flanges), the hub lying on a soft pad. "None" means that no document of the maker gives the value.

| No | What is measured | Nominal that our part assumes, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| H1 | Distance of the two flange holes along the hub, centre to centre. | 122.6, maker model (S2); not printed (S1). | No band set: record the reading; the design team evaluates it. | Calliper 0.01; two pin gauges that fit the holes | Rule 5. 3 readings. |
| H2 | Diameter and form of each flange hole: round, slot, or with a countersink. | The box takes screws ISO 10642 M3 x 12 (S14). Hole size: none printed (S1). | No band set: record the reading; the design team evaluates it. | Pin gauges; new screw ISO 10642 M3 | Rule 6, 1 reading per hole. The screw is put in by hand: write down whether its head stands proud of the flange. |
| H3 | Thickness of each flange at the hole. | None printed (S1). | No band set: record the reading; the design team evaluates it. | Calliper 0.01 | 2 readings per flange. |
| H4 | Place of each flange hole: to the nearest end of the hub and to one long side; write down which side. | None printed (S1). | No band set: record the reading; the design team evaluates it. | Calliper 0.01 | 2 readings per hole and direction. |
| H5 | Length of the hub with its flanges, and of the body without them. | 132.6 (S1, p. 2; S2). | No band set: record the reading; the design team evaluates it. | Calliper 0.01 | 3 readings each. |
| H6 | Width of the body without and with the supply terminal. | 64.95 without (S1, p. 2); 74.35 with the supply terminal (S2). | No band set: record the reading; the design team evaluates it. | Calliper 0.01 | 3 readings each. |
| H7 | Mounting face: flatness, and everything that stands proud of it (feet, screw heads, label). | None. | No band set: record the reading; the design team evaluates it. | Straight edge and feeler gauges; depth rod of the calliper | 5 places; a photograph of the face. |
| H8 | Height of the body. Places of the 4 ports, of the USB-C input and of the supply terminal block, and the space that a plugged cable needs in front of each. | Height 35.9 (S1, p. 2), 36.0 (S2). Free in the box: 77.0 in front of the USB-C input, 82.5 in front of the other ports, 60.5 in front of the supply terminal (S14). | No band set: record the reading; the design team evaluates it. | Calliper 0.01; steel rule | Height at the 4 corners. Ports: from one end of the body to the middle of each port, with a photograph square to the face. Plug of the lead C40: its length from the face of the socket. |

### 1.4 Form, sheet 1 (UPR-J01-R rev B)

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery, early January 2027 |
| Measuring person: name and function | |
| Date of the measurement | |
| Item: maker and type as printed on it, serial or lot number, number of pieces measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Instrument 3: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Piece 1: readings, in the order of the first column | Piece 2, if at hand: readings in the same order | In the band: yes / no / not set | Remark; "at the limit" |
|---|---|---|---|---|
| H1: distance of the two flange holes, 3 readings | | | | |
| H2: diameter and form of each hole; does the screw head stand proud | | | | |
| H3: flange 1, 2 readings; flange 2, 2 readings | | | | |
| H4: hole 1, to the end and to the long side; hole 2, the same | | | | |
| H5: with the flanges, 3 readings; body, 3 readings | | | | |
| H6: without the supply terminal, 3 readings; with it, 3 readings | | | | |
| H7: feeler at the 5 places; proud features with height, size and place | | | | |
| H8: height at the 4 corners; places of the ports and of the terminal block; space of a plugged cable | | | | |

### 1.5 After the measurement

- Whoever has the delivered item first measures it (our own build or the Use Case 1 team); the part is released within 2 working days after the filled sheet arrives.
- Who and when, state of 25 December 2026: the team of our own build measures; after delivery, early January 2027.
- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- A reading outside the band is sent to the design team with the sheet. The design team changes what has to change (the part, the joint or the fastener) and reissues it; the held part is not released as it is.
- A dimension with no band set: the design team evaluates the reading within the same 2 working days.
- What waits for this sheet: the print of UPR-J01-R rev B and of its lid UPR-J01-LID-R rev B, the trial print too. Both may be printed and fitted for a trial after the design team has compared the filled sheet with the drawing and the outline and the hole pattern of the hub agree with it.
- Term in the open points register (entry OP-17): the sentence of the first line of this list; no other term applies.

<pagebreak>

## Sheet 2: PT-01 rev E, insulating plate

### 2.1 Part, state and reason of the hold

PT-01 rev E, insulating plate, FR4, 4 mm, 1 per robot (routed plate of the plate set, not a sheet metal part). State: HOLD. Not released by this paper.

Reason, as printed in the open points register (entry OP-62; for the stud bar also OP-34): "HOLD: do not make this plate before the written release of the sender for this drawing and revision. Reason: the mounting hole diameters of the delivered fuse block F0 and of the delivered negative stud bar are to confirm on the delivered unit". On the drawing: note 8 (the 2 holes dia 5.5, H3 and H4, for the stud bar; their spacing 133.4 is from the drawing of the maker, the mounting hole diameter of the bar is assumed) and note 9 (the 4 holes dia 6.6, H5 to H8, on the pattern 158.8 x 33.5 of the drawing of the maker; the mounting hole diameter of the fuse block is to confirm on the delivered unit).

How the plate carries the two items: countersunk screws go in from below (2 x ISO 10642 M5 x 25 and 4 x ISO 10642 M6 x 25) and each is locked by a thin nut ISO 4035 on top of the plate, so that they stand as studs. The item is laid over its studs, stands on the thin nuts and is held by nuts ISO 10511 from above.

### 2.2 Delivered items to measure

(a) Negative stud bar Blue Sea Systems 2127, BOM line PWR-017 (item 1.05), 1 per robot. (b) Class T fuse block Blue Sea Systems 5007100, holder of the main fuse F0, BOM line PWR-003-H (item 9.02), 1 per robot. Measure 1 piece of each at least: the pieces that go into the first robot. The cover of the fuse block is taken off for the measurement. No cable is connected and nothing is tightened. After the last reading the cover is put back on the fuse block as it was delivered, and this is marked on the form (section 2.4).

### 2.3 Dimensions

View for P1 to P7: on the mounting face of the item (the face that stands on the plate), the item lying on its top on a soft pad.

| No | What is measured | Nominal that our part assumes, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| P1 | Stud bar: diameter of its 2 mounting holes, at the mounting face. | 5.5, assumed (register OP-34). The drawing of the maker prints "clearance for #10 or M5" and no diameter (S3). Our stud is M5. | More than 5.2 and up to 5.5, together with P2. Lower limit: the stud dia 5.0 plus 0.2 for the hole positions of the plate (drawing note 3); the play above 5.2 is what P2 may use. Upper limit: the assumed 5.5, for which the register gives the seat of the bar on the thin nuts (bearing ring about 14 mm2 at M5, OP-34). | Pin gauges 5.00 to 6.00 | Rule 6. 2 readings per hole: one from the mounting face, one from the top. Then check that the pin passes through the full height of the base. |
| P2 | Stud bar: centre distance of the 2 mounting holes. | 133.4, drawing of the maker rev 3 (S3). On PT-01: holes H3 and H4 at X 16.30 and X 149.70 from datum C. | 133.4 +/- (P1 reading less 5.2): +/-0.3 at a hole dia 5.5, +/-0.1 at 5.3. The two studs dia 5.0 stand 133.4 +/-0.2 apart at worst (two holes of the plate, +/-0.1 each, drawing note 3); the play of the holes of the bar has to cover the rest. | Calliper 0.01 (200 mm); 2 pin gauges of the P1 size | Rule 5. 3 readings. |
| P3 | Stud bar, base at each mounting hole: (a) height from the mounting face to the face on which the nut sits; (b) diameter and depth of the recess round the hole, if the hole is recessed. | (a) 10.2, base flange height on the drawing of the maker (S3), if the hole runs through the full flange; the product page speaks of recessed mounting holes. (b) not published. | No band set: record the reading; the design team evaluates it. | Calliper 0.01: outside jaws, inside jaws, depth rod | (a) outside jaws over the base at the hole, or depth rod from the top face to the seat; 2 readings per hole. (b) inside jaws across the recess, depth rod to its floor. |
| P4 | Fuse block: diameter of its 4 mounting holes, at the mounting face. | Not printed by the maker: the drawing says "mounting holes for 1/4 in or M6 hardware" (S4). Our stud is M6; the holes of the plate are dia 6.6. | No band set: record the reading; the design team evaluates it. Lower limit 6.3, together with P5 and P6 (rule in P5). | Pin gauges 6.00 to 7.50 | As P1, 4 holes. |
| P5 | Fuse block: centre distance of the mounting holes along the length. Both rows. | 158.8, drawing of the maker rev 1 (S4). On PT-01: holes H5 to H8 at X 10.50 and X 169.30 from datum C. | Rule for P5 and P6 together: the square of the deviation of P5 plus the square of the deviation of P6 is not larger than the square of (P4 reading less 6.28). Examples: +/-0.2 on both at a hole dia 6.6; +/-0.1 on both at 6.45. Each stud dia 6.0 can stand 0.14 off its place (+/-0.1 in X and in Y, drawing note 3). | Calliper 0.01 (200 mm); 2 pin gauges of the P4 size | Rule 5. 3 readings per row, 2 rows. |
| P6 | Fuse block: centre distance of the mounting holes across. Both ends. | 33.5, drawing of the maker (S4). On PT-01: Y 148.25 and Y 181.75 from datum B. | See P5. | As P5 | Rule 5. 3 readings per end, 2 ends. |
| P7 | Fuse block, base at each mounting hole: height from the mounting face to the face on which the nut sits; diameter and depth of a recess, if any. | Not on record. | No band set: record the reading; the design team evaluates it. | Calliper 0.01 | As P3; 4 holes, 1 reading each. |

### 2.4 Form, sheet 2 (PT-01 rev E)

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery, early January 2027 |
| Measuring person: name and function | |
| Date of the measurement | |
| Items: maker and type as printed on each, serial or lot number, number of pieces measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Instrument 3: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Insulating cover of the fuse block after the last reading (mark one) | cover put back: yes / no (if no: the reason) |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Piece 1: readings, in the order of the first column | Piece 2, if at hand: readings in the same order | In the band: yes / no / not set | Remark; "at the limit" |
|---|---|---|---|---|
| P1: hole 1, 2 readings; hole 2, 2 readings; pin passes the full base: yes or no | | | | |
| P2: 3 readings; limit worked out from P1 | | | | |
| P3: (a) 2 readings per hole; (b) recess diameter and depth per hole | | | | |
| P4: holes 1 to 4, 2 readings each | | | | |
| P5: row 1, 3 readings; row 2, 3 readings | | | | |
| P6: end 1, 3 readings; end 2, 3 readings; rule of P5 met: yes or no | | | | |
| P7: seat height at holes 1 to 4; recess diameter and depth | | | | |

### 2.5 After the measurement

- Whoever has the delivered item first measures it (our own build or the Use Case 1 team); the part is released within 2 working days after the filled sheet arrives.
- Who and when, state of 25 December 2026: the team of our own build measures; after delivery, early January 2027.
- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- A reading outside the band is sent to the design team with the sheet. The design team changes what has to change (the part, the joint or the fastener) and reissues it; the held part is not released as it is.
- A dimension with no band set: the design team evaluates the reading within the same 2 working days.
- Term in the open points register (entry OP-62): the sentence of the first line of this list; no other term applies.

<pagebreak>

## Sheet 3: MEC-024-B, lift box B, body rev T and lid rev N

### 3.1 Part, state and reason

MEC-024-B, lift box B: body rev T and lid rev N, printed, PETG, 1 of each per robot. State: PRELIMINARY. Not released by this paper.

Reason, as in the open points register (entry OP-324, with OP-320): "PRELIMINARY: do not print before the delivered shield DFR0060 is measured (bench gate 1). The CAN pair on the pins PB8 and PB9 of the NUCLEO-G491RE is pending, per draft PR #30; the body may change." Every size that follows the shield stack is assumed or read in a maker model.

### 3.2 Delivered items to measure

The stack of the lift controller as delivered, loose boards; no printed part is needed. (a) Screw shield DFRobot DFR0060, BOM line CTL-017-PSH: one piece that is broken along its line into two halves; each half carries one row of screw terminals. (b) Controller board STMicroelectronics NUCLEO-G491RE, board MB1367, BOM line CTL-017 (item 6.03). The lift controller is the NUCLEO-G491RE only (decision of the owner of the design on the inputs of the electrical lead of 24 December 2026): this sheet measures that board and no other controller board, and the type printed on the delivered board is written on the form. (c) Power stage shield Infineon BLDCSHIELDIFX007TTOBO1, BOM line CTL-017-BRIDGE (item 6.04). (d) Lever connectors WAGO 221-412 (2 pieces) and 221-413 (2 pieces), as delivered. Measure 1 piece of each board at least: the boards that go into the first robot. Measure each of the four connectors.

### 3.3 Dimensions

Order of work. First the loose boards: B1, B12, B13 and the lengths of B7. Then the two halves of the DFR0060 plugged on the controller board with every pin fully in: B2 to B9. Then the power stage shield plugged on top: B4, B10, B11. The lever connectors (B14) are measured loose, at any time before the print. Sides: the CN7 side of the controller board (sockets CN6 and CN8) faces the left wall of the box, the CN10 side (sockets CN5 and CN9) faces the cable channel.

Heights are taken in one set-up: the board or the stack stands on the tips of its lower morpho pins on the flat plate, and each level is measured from the plate. h1 = top face of the controller board (taken before the shield is plugged on), h3 = top face of the DFR0060 board, h2 = h3 less the thickness of the DFR0060 board, h4 = top of the screw terminals, h5 = top face of the board of the power stage shield, h6 = top of the tallest part. The six levels go on the form.

| No | What is measured | Nominal that our part assumes, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| B1 | DFR0060: (a) size as delivered, before it is broken; (b) both halves plugged: width from outer edge to outer edge, across the two rows. | (a) 66.0 x 41.4; (b) 85.7 (S6; place on the controller board from the header rows). | (b) up to 86.0: the left edge may stand 0.36 further out, then it meets the lip of the left ledges of the body rev T (S11). (a): reading only. | Calliper 0.01 | Outside jaws over the board edges, not over the terminal blocks: both ends and the middle, 3 readings. |
| B2 | DFR0060 plugged: how far its edge stands out beyond the long edge of the controller board on the CN7 side. View from the USB end. | 7.84, model (S11): edge of the shield at Z -53.84, edge of the controller board at Z -46.0. | Up to 8.2: the lips of the two left columns of the body stand outside the edge (S11). | Flat plate; pin gauges or feeler gauges | Stand the stack upright on that long side on the flat plate. The gap under the board edge that does not touch is the reading: the largest pin gauge that passes, at both ends. Write which board touches. If the terminal blocks touch the plate first, write it down and measure with the steel rule. |
| B3 | The same on the CN10 side. | 7.84, model (S11): edge of the shield at Z 31.84, edge of the controller board at Z 24.0. | No band set: record the reading; the design team evaluates it. No lip stands on this side. | As B2 | As B2, the stack turned over. |
| B4 | Each of the two shields, plugged: place of its board end that lies away from the USB connector, against the end edge of the controller board at that end. | DFR0060: 2.50 inside the edge of the controller board, model (S11). Power stage shield: 1.95 inside, assumed. | No band set: record the reading; the design team evaluates it. | Flat plate; pin gauges or feeler gauges | Stand the stack on that end on the flat plate. The gap under the board that does not touch is the reading; write which board touches. 2 readings per shield. |
| B5 | DFR0060 plugged: are the morpho pins CN7-6 and CN7-8 (third and fourth pin pair of row CN7, counted from the USB end) and CN10-12 and CN10-14 (sixth and seventh pair of row CN10) covered by a half of the shield? Yes or no per pin. What stands on the underside of the shield over the two morpho rows. | To be read on the delivered board. In the model the two halves, each 20.69 wide, lie over both morpho rows (S6, S11). | No band set: record the reading; the design team evaluates it. | Eye; steel rule; photographs from above and from both long sides | Look square from above and from both sides. Which pin of a pair carries the even number is read from the print on the controller board and written down. |
| B6 | DFR0060 fully plugged: height of its underside (a) above the top face of the controller board, (b) above the top of the plastic body of the morpho pin header, (c) above the tips of the morpho pins. Length of the solder tails under the shield over the morpho rows. | (a) 11.0, assumed: the maker model gives no height. (b) 8.46 and (c) 2.62, model values at this height. The solder tails and pins of the maker model reach 1.74 below the underside. | (a) 11.0 to 11.3: the ledges of the body stand 0.3 under the board; above 11.3 a strip goes under it, below 11.0 the ledges are filed (S11). (c): more than 0, the shield does not touch the tips of the morpho pins (bench gate 1, criterion 1.3). | Flat plate with height gauge or depth rod; pin gauges or feeler gauges | (a) = h2 less h1, at the 4 corners. (b) and (c): the largest pin gauge that passes between the underside of the shield and the header body or the pin tip, from the side, 2 places per row. |
| B7 | DFR0060 plugged: the two rows of screw terminals along its long sides. From the end edge of the controller board (the end away from the USB connector) to (a) the first pole and (b) the last pole of each row. Number of poles, length and width of each row. | Row on the CN7 side: (a) 5.3, (b) 66.0, 16 poles. Row on the CN10 side: (a) 5.0, (b) 66.5, 18 poles. Model values (S6, S11). | No band set: record the reading; the design team evaluates it. | Calliper 0.01 (depth rod, outside jaws); steel rule | (a) and (b) along the long side with the depth rod or the rule, 1 reading each per row. Length and width with the outside jaws on the loose board. |
| B8 | DFR0060: height of the top of the screw terminals above the top face of its board. Which face carries the screws; on which side the wire enters. | 8.8, screws on the face towards the lid: 10.4 less 1.6 on the maker drawing, page 1; the maker STEP model agrees (S6). Wire entry on the outer side of each row, to be read on the board. | Up to 11.0 (S11). A screw face or an entry side other than assumed is recorded; the design team evaluates it. | Depth rod of the calliper, or h4 less h3 | 3 readings per row. Screw face and entry side are written down and photographed. |
| B9 | DFR0060: place of every terminal pole along its row from the near row end, pitch, clamping length, printed label of each pole. | Pitch 3.5; groups of poles: row on the CN7 side 6, 6, 2, 2; row on the CN10 side 8, 8, 2 (maker model, S6). | No band set: record the reading; the design team evaluates it. | Calliper 0.01; steel rule; a straight stripped wire end | Pitch: from the middle of the first pole to the middle of the last pole of a block, divided by the number of steps. Clamping length: push the wire end in to its stop, mark it at the entry, measure. |
| B10 | Complete stack: height of the top of the tallest part above the top face of the controller board. Which part it is, and where. This reading decides the lid rev N. | 40.2, assumed, with +3 / -2 assumed (S10 section 5). | Up to 43.2. The raised cover of the lid gives 58.0 above the floor of the box, 6.20 over the assumed stack; 3 are kept over the power stage shield (S10 section 6), and a stack up to 3 higher leaves 3.2 (S11 section 8). A lower stack is inside the band. | Flat plate with height gauge, or depth rod from a straight edge | h6 less h1. 3 readings on the tallest part, 1 on every other part higher than 12 above its board. |
| B11 | Complete stack: level of the top face of the board of the power stage shield above the top face of the controller board. | 25.2, assumed (S10 section 5), which is 36.8 above the floor of the box. | 25.2 to 25.5: the stops of the retainer rev B stand 0.3 above the board (S11). At any other value only the retainer changes; the body stays. The retainer itself: sheet 4, C1. | As B10 | h5 less h1, at the 4 corners of the board. |
| B12 | Controller board, loose: diameter of its 3 mounting holes and the 3 centre distances between them. Hole 1 lies near the end away from the USB connector; holes 2 and 3 lie near the middle, one beside each row of Arduino sockets. Also outline and thickness of the board. | Hole dia 3.2, model value (not printed in S5). Hole 2 to hole 3: 48.28; hole 1 to hole 2: 53.04; hole 1 to hole 3: 61.66 (calculated from the hole places of the board model, S15). Outline 70.00 x 82.50 (S5 Figure 6); thickness 1.6, model value. | Holes dia 3.2 or larger; each distance +/-0.2 at a hole dia 3.2. The seat of the body has two pegs dia 3.0 -0.1 and one screw M3: 0.1 of play at each hole (S15). The print tolerance of the seat is checked on the first print (X12). | Pin gauges 3.00 to 3.50; calliper 0.01 | Rules 5 and 6. 2 readings per hole and per distance. Outline and thickness: 2 readings each. |
| B13 | Controller board, loose: length of the morpho pins below the underside of the board, rows CN7 and CN10. | 8.52, model value (S11 section 11, point 10 c). S5 gives no height. | Less than 9.96: the seat holds the underside of the board 9.96 above the floor of the box; in the model the pin tips stand 1.44 above the floor (S11 section 5.2). | Depth rod of the calliper | End of the calliper on the pin tips, depth rod on the underside of the board beside the row. 3 places per row. |
| B14 | Lever connectors: body width and body length, each piece, 3 readings. | Seat in the model: 221-412 13.4 x 18.9; 221-413 19.1 x 18.9 (S30). | Limit: 221-412 up to 13.1 x 18.6; 221-413 up to 18.8 x 18.6. If a connector is larger: do not print, report to the mechanical design engineer. | Calliper 0.01 | Outside jaws over the body, levers closed. |

### 3.4 Form, sheet 3 (MEC-024-B body rev T and lid rev N)

This sheet, filled and signed, is the record of the measurement that bench gate 1 asks for these dimensions, whoever measured (our own build or the Use Case 1 team).

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery, early January 2027 |
| Measuring person: name and function | |
| Date of the measurement | |
| Boards: maker, type, board reference and revision as printed on each; serial or lot number; number of pieces measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Instrument 3: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Piece 1: readings, in the order of the first column | Piece 2, if at hand: readings in the same order | In the band: yes / no / not set | Remark; "at the limit" |
|---|---|---|---|---|
| Levels above the flat plate: h1, h3, thickness of the DFR0060 board, h2, h4, h5, h6 | | | | |
| B1: (a) length and width as delivered; (b) 3 readings | | | | |
| B2: 2 readings; which part touches the plate | | | | |
| B3: 2 readings; which part touches the plate | | | | |
| B4: DFR0060, 2 readings; power stage shield, 2 readings; which board touches | | | | |
| B5: covered, yes or no, for CN7-6, CN7-8, CN10-12, CN10-14; what stands under the shield | | | | |
| B6: (a) at the 4 corners; (b) 2 places per row; (c) 2 places per row; length of the solder tails | | | | |
| B7: row on the CN7 side: (a), (b), length, width; row on the CN10 side: (a), (b), length, width | | | | |
| B8: 3 readings per row; screw face; entry side | | | | |
| B9: pole places, pitch and clamping length per row; labels | | | | |
| B10: 3 readings; the tallest part and its place; other parts higher than 12 | | | | |
| B11: at the 4 corners | | | | |
| B12: hole 1, 2, 3, 2 readings each; distances 2 to 3, 1 to 2, 1 to 3, 2 readings each; outline; thickness | | | | |
| B13: row CN7, 3 places; row CN10, 3 places | | | | |
| B14: 221-412, piece 1: width, length, 3 readings each | | | | |
| B14: 221-412, piece 2: width, length, 3 readings each | | | | |
| B14: 221-413, piece 1: width, length, 3 readings each | | | | |
| B14: 221-413, piece 2: width, length, 3 readings each | | | | |

### 3.5 After the measurement

- Whoever has the delivered item first measures it (our own build or the Use Case 1 team); the part is released within 2 working days after the filled sheet arrives.
- Who and when, state of 25 December 2026: the team of our own build measures; after delivery, early January 2027.
- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- A reading outside the band is sent to the design team with the sheet. The design team changes what has to change (the part, the joint or the fastener) and reissues it; the held part is not released as it is.
- A dimension with no band set: the design team evaluates the reading within the same 2 working days. The design team decides the landing of the +5 V supply and of the CAN pair from B5 and B6 (register OP-324).
- Term in the open points register (entries OP-324 and OP-320): the sentence of the first line of this list; no other term applies.

<pagebreak>

## Sheet 4: MEC-024-C rev B, shield retainer of lift box B

### 4.1 Part, state and reason

MEC-024-C rev B, shield retainer, printed, PETG, 1 per robot. State: PRELIMINARY. Not released by this paper.

Reason, as in the open points register (entry OP-324, with OP-320): "PRELIMINARY: do not print before the delivered shield DFR0060 is measured (bench gate 1). The CAN pair on the pins PB8 and PB9 of the NUCLEO-G491RE is pending, per draft PR #30; the body may change." The height of the stops follows the assumed stack height and is set after the delivered boards are measured. Register OP-320: the top face of the power stage shield along its header rows is not known, so the stops may have to move.

The retainer sits on three posts of the body MEC-024-B rev T, dia 8, tops 40.0 above the floor of the box, each with an insert M3 x 5.7. Two stops 2 wide lie over the two header rows of the power stage shield and end 0.30 above the assumed top face of its board. Two more stops lie over the free strips of the two halves of the DFR0060, 3.8 and 4.4 wide, and end 0.30 above its board. The part is released together with the body: sheet 3 is filled first.

### 4.2 Delivered item to measure

Power stage shield Infineon BLDCSHIELDIFX007TTOBO1, BOM line CTL-017-BRIDGE (item 6.04), plugged on the DFR0060 (CTL-017-PSH) on the controller board (CTL-017): the stack of sheet 3, the same pieces. Measure 1 piece at least: the shield that goes into the first robot.

### 4.3 Dimensions

View for C2 to C4: on the top face of the power stage shield (the face with the power parts), stack plugged; stretch (c) of C2 on the top face of the DFR0060. The two header rows are the two lines of pin strips along the long sides of the board; they are 48.26 apart (S5 Figure 6).

| No | What is measured | Nominal that our part assumes, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| C1 | Level of the top face of the board of the power stage shield above the top face of the controller board, stack fully plugged. This is reading B11 of sheet 3. | 25.2, assumed (S10 section 5). The stops of the retainer end 0.30 above this face (S11 section 5.1). | No band set: record the reading; the design team evaluates it. Upper limit 25.5: above it the stops press on the board. | As B11 | Copy the 4 readings of B11. |
| C2 | Top face of the shield along both header rows, a strip 2 wide over each row: height above the board face of what stands there (solder joints, pin ends, socket bodies). Two stretches of each row: (a) under the stops, from 11.55 to 61.55 from the end edge of the controller board at the end away from the USB connector; (b) the rest of the row. (c) On each half of the DFR0060: the free strip between the screw row and the inner edge, same length as (a). | 0, assumed. The top face along the rows is not known (S11 section 11, point 3). | (a) and (c) less than 0.30: the stops end 0.30 above the board face and run from Y 611 to Y 661. (b) less than 3.20: the plate of the retainer lies 3.20 above the board face (S11 sections 5.1 and 5.3). | Depth rod of the calliper; straight edge and feeler gauges; steel rule | The highest point of each stretch of each row, and the height at 5 places along each row (both ends, both quarter points, the middle). |
| C3 | From the centre line of each header row inward, towards the other row, to the nearest part beside the row: in stretch (a) of C2 every part higher than 0.3 above the board face counts, in stretch (b) every part higher than 3.2. | 3.13 at the row on the CN7 side and 5.13 at the row on the CN10 side, assumed: part envelope 40 wide, 2.13 and 4.13 from the rails (S11 sections 5.1 and 8). | 1.0 or more at each row: the rail is 2 wide and lies centred over the row (S11 section 5.3). | Calliper 0.01 (depth rod or inside jaws); steel rule | Along the whole row: the smallest distance and the part that gives it. 2 readings per row. |
| C4 | Power terminals of the shield (supply and motor): on which edge of the board, place along the edge, height above the board face, direction of the wire entry, face with the screws. Also the outline of the board. | No body and no place in the model; the type is not known (S11 section 11, point 11). Outline 68.6 x 53.4, assumed (S10 section 3). | No band set: record the reading; the design team evaluates it. | Calliper 0.01; steel rule | Place of each terminal from the board corner at the USB end on the CN7 side. Photograph square from above with a rule in the picture. |

### 4.4 Form, sheet 4 (MEC-024-C rev B)

This sheet, filled and signed, is the record of the measurement that bench gate 1 asks for these dimensions, whoever measured (our own build or the Use Case 1 team).

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery, early January 2027 |
| Measuring person: name and function | |
| Date of the measurement | |
| Board: maker, type and revision as printed on it; serial or lot number; number of pieces measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Piece 1: readings, in the order of the first column | Piece 2, if at hand: readings in the same order | In the band: yes / no / not set | Remark; "at the limit" |
|---|---|---|---|---|
| C1: the 4 readings of B11 | | | | |
| C2: per row (CN7 side, CN10 side): highest point in stretch (a), highest point in stretch (b), height at 5 places; per half of the DFR0060: highest point in stretch (c) | | | | |
| C3: row on the CN7 side, 2 readings and the part; row on the CN10 side, 2 readings and the part | | | | |
| C4: per terminal: edge, place, height, entry direction, screw face; outline of the board | | | | |

### 4.5 After the measurement

- Whoever has the delivered item first measures it (our own build or the Use Case 1 team); the part is released within 2 working days after the filled sheet arrives.
- Who and when, state of 25 December 2026: the team of our own build measures; after delivery, early January 2027.
- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- A reading outside the band is sent to the design team with the sheet. The design team changes what has to change (the part, the joint or the fastener) and reissues it; the held part is not released as it is.
- A dimension with no band set: the design team evaluates the reading within the same 2 working days.
- Term in the open points register (entries OP-324 and OP-320): the sentence of the first line of this list; no other term applies.

<pagebreak>

## Sheet 5: MEC-024-D rev A, terminal frame of lift box B

### 5.1 Part, state and reason

MEC-024-D rev A, terminal frame, printed, PETG, 1 per robot. State: PRELIMINARY. Not released by this paper.

Reason, as in the open points register (entry OP-324, with OP-320): "PRELIMINARY: do not print before the delivered shield DFR0060 is measured (bench gate 1). The CAN pair on the pins PB8 and PB9 of the NUCLEO-G491RE is pending, per draft PR #30; the body may change." The rim of the block top that is free of wire entries is assumed, to confirm on the delivered blocks.

The frame holds five distribution blocks in a pocket of the body MEC-024-B: it lies 0.30 above the block tops, and its window 60 x 19 covers the rim of the row by 1.25 at the two ends and by 1.3 at the two long sides. The part is released together with the body: sheet 3 is filled as well.

### 5.2 Delivered items to measure

Distribution blocks Phoenix Contact PTFIX 6X1,5: black 3002781 (BOM line CTL-017-TB-BK), grey 3002757 (CTL-017-TB-GY), red 3002765 (CTL-017-TB-RD). In the box five blocks stand in one row in the order black, grey, black, red, black. Measure the 5 blocks that go into the first robot: 3 black, 1 grey, 1 red.

### 5.3 Dimensions

View: on the top faces of the blocks (the faces with the six wire entries), the blocks standing on their feet on the flat plate.

| No | What is measured | Nominal that our part assumes, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| D1 | The five blocks side by side in the order of the box, pressed together by hand: width of the row (5 times the short side of a block). | 62.5 = 5 x 12.5 (S7 p. 2, S8). The grey block is assumed equal; its data sheet was not opened. | Up to 63.0, the inside length of the pocket of the body (play 0.5, S11 section 5.5). The pocket has no tolerance of its own: it is checked with the blocks on the first print (X12). | Calliper 0.01 (150 mm); straight edge | Blocks on the flat plate against the straight edge. 3 readings: near the top, at mid height, near the foot. |
| D2 | Each of the five blocks: length (the long side of the top face) and width (the short side). | 21.6 and 12.5 (S7 p. 2, S8). | Length up to 22.0, the inside width of the pocket (play 0.4, S11 section 5.5). Width: through D1. | Calliper 0.01 | 2 readings per block and size. |
| D3 | Each of the five blocks: height from the foot to the top face. | 17.7 (S7 p. 2, S8). | No band set: record the reading; the design team evaluates it. Upper limit 18.0: the frame lies 0.30 above the block tops (S11 section 5.5). | Calliper 0.01, or flat plate with height gauge | 2 readings per block. |
| D4 | Block top: width of the rim that is free of wire entries, test openings and release buttons, on the four sides of the row as it lies in the box (2 row ends, 2 long sides). Also the places of the six poles on one block. | Not in the maker documents at hand. Assumed to be at least as wide as the cover of the frame: 1.25 at the row ends, 1.3 at the long sides (drawing note 8). | 1.5 or more on every side: cover of the frame plus the play of the blocks in the pocket, 1.25 + 0.25 at the row ends and 1.3 + 0.2 at the long sides (S11 section 5.5). | Calliper 0.01 (depth rod or inside jaws); steel rule | From the outer edge of the block top to the nearest edge of an entry, an opening or a button, on each of the 4 sides, 2 readings per side. Photograph square from above with a rule in the picture. |

### 5.4 Form, sheet 5 (MEC-024-D rev A)

This sheet, filled and signed, is the record of the measurement that bench gate 1 asks for these dimensions, whoever measured (our own build or the Use Case 1 team).

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery, early January 2027 |
| Measuring person: name and function | |
| Date of the measurement | |
| Blocks: maker, type and order number as printed on each or on the bag; lot number; number of pieces measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Blocks of the first robot: readings, in the order of the first column | Further blocks, if at hand: readings in the same order | In the band: yes / no / not set | Remark; "at the limit" |
|---|---|---|---|---|
| D1: 3 readings of the row of five | | | | |
| D2: length and width, 2 readings each, for block 1 black, 2 grey, 3 black, 4 red, 5 black | | | | |
| D3: height, 2 readings, for block 1 to 5 | | | | |
| D4: free rim at row end 1, row end 2, long side 1, long side 2, 2 readings each; pole places | | | | |

### 5.5 After the measurement

- Whoever has the delivered item first measures it (our own build or the Use Case 1 team); the part is released within 2 working days after the filled sheet arrives.
- Who and when, state of 25 December 2026: the team of our own build measures; after delivery, early January 2027.
- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- A reading outside the band is sent to the design team with the sheet. The design team changes what has to change (the part, the joint or the fastener) and reissues it; the held part is not released as it is.
- A dimension with no band set: the design team evaluates the reading within the same 2 working days.
- Term in the open points register (entries OP-324 and OP-320): the sentence of the first line of this list; no other term applies.

<pagebreak>

## Sheet 6: Hub motors (DRV-001)

### 6.1 Item, state and reason

Hub motor with driven wheel (motor wheel) ZLTECH ZLLG80ASM250-L-B2 V1.01, hub motor with encoder and 24 V brake, BOM line DRV-001 (item 3.01), 2 per robot (S19). This sheet holds no made part, releases no part and lifts no hold. By the task of package rev 4.6 issue 5 the hub motors are expected around 31 December 2026 and the team of our own build measures them after delivery.

Reason: entries of the open points register wait for the delivered motors (S16). Each reading of this sheet belongs to one of them, and the sheet takes nothing else. OP-168: the tightening torque of the axle nut, for which the maker publishes no value, and the value of the maker for the gap at the brake spacer. OP-314: the tightening torque of the axle nut M14 x 1.5. OP-205: whether the shaft turns on the delivered unit. OP-217: the check at rated load of the wheel mounts; the rating of the motor wheel pair is 120 kg per pair, confirmed in writing by the maker ZLTECH on 24 November 2026 (section 4).

Package rev 4.6 issue 7: the maker drawing of this motor is on record with the design team, ZLTECH maker drawing ZLLG80ASM250-L-B2_V1.01_double_shaft.pdf (V1.00, dated 9 Oct 2026) (S24). The rows HM2 and HM3 and section 6.5 name the two values that are on record for the pair and the paper that is still missing (section 4); the readings HM1 to HM6 are taken as before. For HM3: a paper in the box is compared with the drawing on record by its file name, version and date (V1.00, 9 Oct 2026), and a difference is written on the form. The whole hub motor is treated as one purchased unit (statement of the owner of the design; OP-487); reading HM6 stays, because OP-205 waits for it.

Not on this sheet, because a measurement sheet takes readings on a part at rest, without supply and without load: the check at rated load of the wheel mounts (OP-217, and OP-367 on the state of the axle nuts at that check), the tightening of the axle nuts (hold point "axle nut torque" of the assembly guide; OP-168, OP-314) and every test of the motor or of the brake under supply. OP-367 waits for a decision and for no reading.

### 6.2 Delivered items to measure

The 2 hub motors that go into the first robot, as delivered, with everything that is in their boxes: nuts, washers, papers. Measure both motors. No supply is connected, neither to the motor nor to the brake; the motors are not opened; no nut is tightened with a tool. If axle nuts and axle washers are delivered on the shaft ends, they are taken off, kept per motor and per shaft end in the order in which they came off, and put back by hand after the last reading; this is marked on the form (section 6.4). In this sheet the inner shaft end is the end with the brake and the cable, and the outer shaft end is the end without them (S17).

### 6.3 Readings

View for HM4 and HM5: the motor lies on a soft pad on the flat plate, wheel flat, the inner shaft end up; for the outer shaft end of HM4 it is turned over. For HM6 the motor is held as the method of that row says.

| No | What is measured | Nominal that our part assumes, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| HM1 | Type label of each motor: maker, type, version, serial number, date or lot and every other line of the label. Register: OP-217 (the rating on record belongs to a named motor wheel). | ZLTECH ZLLG80ASM250-L-B2 V1.01, as BOM line DRV-001 names the motor (S19). | No band set: record the reading; the design team evaluates it. | Eye; camera | Read from the delivered part and written down word for word, per motor. Photograph of each label, square to it. |
| HM2 | Rating plate of each motor, or the ratings on its type label: every rating that is printed (voltage, power, current, speed, load). If no load rating is printed, the words "no load rating printed" go on the form. Register: OP-217. | Load: 120 kg per pair, confirmed in writing by the maker ZLTECH on 24 November 2026 (OP-219); the other figure on the drawing V1.00 of 9 October 2026 is an error of that drawing (S16: OP-217, OP-219). The other ratings: read from the delivered part and written down. | No band set: record the reading; the design team evaluates it. | Eye; camera | As HM1. |
| HM3 | Papers in the boxes of the motors (drawing, data sheet, manual, test record): title, number, date and revision of each. Whether one of them is a drawing of the motor wheels, and its date. Register: OP-217. | The maker has confirmed the rating of 120 kg per pair in writing (S16: OP-219; section 4). The maker drawing on record is S24. Which papers are in the boxes: read from the delivered part and written down. | No band set: record the reading; the design team evaluates it. | Eye; camera or scanner | Read and written down. Every page is photographed or scanned; the papers stay with the motors, the pictures go to the design team with the sheet. |
| HM4 | Axle nut: the tightening torque as the maker gives it with the delivered motor (label, tag, print on the nut or on the shaft, paper of HM3), with the place where it is printed. If none is given, the words "no torque given" go on the form. With it the thread that the value belongs to: size and pitch of the thread of both shaft ends and of the nuts in the box. Register: OP-168, OP-314. | Torque: none on record, the maker publishes none (S16: OP-168, OP-314; S17): read from the delivered part and written down. Thread: M14 x 1.5 (S16: OP-314; S17). | No band set: record the reading; the design team evaluates it; expected thread M14 x 1.5. | Eye; thread pitch gauge; calliper 0.01 | Torque: read and written down; no nut is tightened and no torque is measured. Thread: pitch gauge on the thread of each shaft end; outside diameter of the thread with the outside jaws, 2 readings per shaft end; one nut of the box runs on each shaft end by hand for at least 3 turns: yes or no. |
| HM5 | Inner shaft end of each motor: place of the brake face on the axle. Distance along the axle from the brake face (the face with the 3 threaded holes for the brake screws) to the shoulder of the shaft against which the inner wheel bracket WHB-02 will lie, taken beside each of the 3 threaded holes. If the shaft has no such shoulder: write it down, and take the distance from the brake face to the first thread turn and to the tip of the shaft end. Register: OP-168 (value of the maker for the gap at the brake spacer). | 7.80, model value: gap between the web of WHB-02 and the brake face at all six screw places of the model (S17, S18); the web lies 7.80 nearer to the tip of the shaft end than the brake face. That the web lies against a shoulder of the shaft is assumed: the axle sets the gap (S17, spacer rule). | No band set: record the reading; the design team evaluates it. | Calliper 0.01 (depth rod), or flat plate with height gauge; straight edge | Depth rod from the shoulder to the brake face, or a straight edge across the shoulder and the depth rod beside it; 1 reading beside each threaded hole, 3 per motor. A photograph with a rule in the picture shows which faces were used. |
| HM6 | Shaft ends of each motor: does the inner shaft end turn when the wheel is turned, yes or no; the same for the outer shaft end. What stands out beyond the thread of the inner shaft end towards the middle of the robot (nothing, a shaft, a cap, the cable): what it is, its diameter and its length, and whether it turns with the wheel. Register: OP-205. | None on record: the model does not say whether the shaft turns (S16: OP-205). Read from the delivered part and written down. | No band set: record the reading; the design team evaluates it. | Hand; marker pen; calliper 0.01; camera | The motor is held by its two shaft ends, by a second person or on two wooden blocks. A pen mark on each shaft end and on the tyre. Turn the tyre by hand a quarter turn each way, without force, and watch the marks. If the wheel does not turn by hand, write that down and stop: no force and no supply are applied, and the answer is "not seen, wheel held" (whether the brake holds the wheel without supply is a point for the electrical lead, S17). |

### 6.4 Form, sheet 6 (hub motors DRV-001)

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery, early January 2027 |
| Measuring person: name and function | |
| Date of the measurement | |
| Motors: maker and type as printed on each, serial or lot number, number of pieces measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Axle nuts and axle washers after the last reading (mark one) | not delivered on the shaft ends / taken off and put back by hand as delivered: yes / no (if no: the reason) |
| Photographs and scans: file names | |
| Signature | |

| No. and readings to write (mm, where a length is read) | Motor 1: readings, in the order of the first column | Motor 2: readings in the same order | In the band: yes / no / not set | Remark |
|---|---|---|---|---|
| HM1: the label, word for word | | | | |
| HM2: every rating printed; the load rating, or "no load rating printed" | | | | |
| HM3: papers of the box: title, number, date, revision; a drawing of the motor wheels: yes or no, and its date | | | | |
| HM4: torque as given and where it is printed, or "no torque given"; thread and pitch of the inner and of the outer shaft end; outside diameter, 2 readings per shaft end; nut runs on by hand: yes or no | | | | |
| HM5: shoulder found: yes or no; distance beside threaded hole 1, 2, 3; without a shoulder: distance to the first thread turn and to the tip | | | | |
| HM6: inner shaft end turns with the wheel: yes / no / not seen, wheel held; outer shaft end: the same; what stands out on the inner side, its diameter and length, and whether it turns | | | | |

### 6.5 After the measurement

- Whoever has the delivered item first measures it (our own build or the Use Case 1 team); the part is released within 2 working days after the filled sheet arrives.
- Who and when, state of 25 December 2026: the team of our own build measures; after delivery, early January 2027. Delivery of the hub motors: expected around 31 December 2026.
- The filled sheet goes, with its photographs and the pictures of the papers, to the design team through the owner of the design.
- This sheet has no part to release, and it lifts no hold. The hold of step 35 stays: no weight is added before the electrical lead has answered on record (section 4, OP-217). The axle nuts stay under the hold point "axle nut torque" of the assembly guide until a value of the maker is on record (OP-168, OP-314).
- A dimension with no band set: the design team evaluates the reading within the same 2 working days. All six readings of this sheet are of that kind.
- Terms in the open points register (entries OP-168, OP-314, OP-205, OP-217): those that the register prints for each entry; this sheet sets no term.

<pagebreak>

## Sheet 7: CBC-01 rev A, printed CAN board carrier (CAN board KAmod CAN TJA1051)

### 7.1 Part, state and reason

New in package rev 4.6 issue 7. Each of the four CAN boards of the robot (CAN1, CAN2, CAN3 base end on the control cartridge ELP-R; CAN3 lift end in lift box A, MEC-024-A) sits on the printed CAN board carrier CBC-01 rev A, one design for the four positions, PRELIMINARY (S21; OP-177, OP-502). Three carriers stand side by side on ELP-R rev 10, four bosses each: CAN1 at the rear place, CAN3 base end at the front place and CAN2 at the raised place beside the 5 V converter; the fourth stands on four bosses of MEC-024-A rev T. Both parts stay released; the board is held on the carrier by screws ISO 7045 M2 x 10 with washer, spacer M2 x 3 and nut M2 (model of issue 7). The maker dimensions the outline and the two holes of the board (S20) and gives no distance of the holes from the short edges, no board thickness and no component height. The drawing of the carrier gives its two board holes at nominal positions (note 9), and no board hole is drilled. The rows SA-011 and SA-032 to SA-034 of the solder audit stay open until the places of the two holes are measured here and the design team has confirmed the files or issued a new revision (OP-502). This sheet releases no part.

### 7.2 Delivered items to measure

The 4 boards KamamiLabs KAmod CAN TJA1051 of the first robot, as delivered, each with its bus plug and its loose 1 x 7 header. Measure all four. Rule 4 of section 2 applies: ESD protection, no supply connected, nothing soldered for a measurement; the header is measured loose, as delivered. The switch SW1 is not moved for a reading: its position is written down as delivered.

### 7.3 Dimensions

View: the board lies flat, component side up, the bus plug towards the person; "long edge" is a 32 mm edge, "short edge" a 19 mm edge.

| No | What is measured | Nominal, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| K1 | Outline of the board: length and width. | 32 x 19, maker (S20). | No band set: record the reading; the design team evaluates it. | Calliper | Each size at 2 places. Write whether a corner is rounded and, if so, its radius by eye against a radius gauge or "not measured". |
| K2 | Diameter of the two fixing holes. | 3.2, maker (S20). | No band set: record the reading; the design team evaluates it. | Pin gauges | Largest pin that enters each hole without force. |
| K3 | Centre distance of the two fixing holes, along the long edge. | 24, maker (S20). | No band set: record the reading; the design team evaluates it. | Calliper | Outer edges and inner edges of the two holes; the centre distance is the mean of the two readings. Write both readings. |
| K4 | Distance of each hole centre from the long edge on the side of the bus plug. | 3.5, maker (S20). | No band set: record the reading; the design team evaluates it. | Calliper | From the edge to the near and to the far side of the hole; the mean is the reading. Both holes. |
| K5 | Distance of each hole centre from its near short edge. | Not given by the maker: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper | As K4, from each short edge. Both holes; write which hole is on the side of the maker logo. |
| K6 | Thickness of the bare board. | Not given by the maker: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper | At a free place of the edge, 2 places. |
| K7 | Two readings. (a) As delivered: height of the highest part above the component side, and of the highest point below the other side. (b) With the header fitted and the mating contacts of its leads plugged: height of the highest point above the component side. | Not given by the maker: to measure on the delivered unit. | CAN2 on ELP-R: at most 14.2 mm above the board face, the fitted header with its mating contacts included (the board face stands at 200.8 mm in the model, and nothing on the deck may stand above 215 mm, rule of the LiDAR). To confirm on the delivered unit, by reading (b). The three other places: no band set, record the readings; the design team evaluates them. | Calliper (depth rod) or height gauge on the flat plate | Board on the flat plate. Write which part is the highest on each side. (a) The loose header is not fitted for this reading. (b) Taken later, when the header is fitted by the route that the electrical lead names (OP-502); nothing is soldered for a measurement. The bus plug is fully in for reading (b). A board with more than 14.2 is not fitted at the place CAN2 before the answer of the design team. |
| K8 | Bus plug: how far the plug, fully in, stands out beyond the edge of the board, and its height above the component side. Printing at the plug. | Not given by the maker: to measure on the delivered unit. Printing: CAN H, GND, CAN L (S20). | No band set: record the reading; the design team evaluates it. | Calliper; eye | Plug fully in its socket, no wire in it. Write the printing word for word and its order from left to right in the view above. |
| K9 | Switch SW1: its place (distance of its body from the nearest long and short edge), the printing beside it, towards which printing or edge the slider stands as delivered, and whether the board prints which position is ON. | Printing "TERM ON/OFF" (S20). Which position of the slider is ON: not stated by the maker: to confirm on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper; eye; camera | Read and written down word for word; photograph of each board square to the component side. The slider is not moved. |
| K10 | Header: row of 7 pads, distance of the centre of the first and of the last pad from the nearest long and short edge; whether the header is delivered loose or fitted. | Position of the pads: not given by the maker: to measure on the delivered unit. Delivered loose (S20). | No band set: record the reading; the design team evaluates it. | Calliper; eye | Pad centres from the edges as K4. Write the printing at each pad in its order. |

### 7.4 Form, sheet 7 (CBC-01 rev A; CAN board KAmod CAN TJA1051)

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery of the item; date not set |
| Measuring person: name and function | |
| Date of the measurement | |
| Boards: maker and type as printed, number of pieces measured, marking of each board (1 to 4) | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Board 1 / board 2 / board 3 / board 4: readings in this order | In the band: yes / no / not set | Remark |
|---|---|---|---|
| K1: length; width; corners | | not set | |
| K2: hole 1; hole 2 | | not set | |
| K3: outer edges; inner edges; centre distance | | not set | |
| K4: hole 1; hole 2 | | not set | |
| K5: hole 1 (logo side: yes or no); hole 2 | | not set | |
| K6: thickness, 2 places | | not set | |
| K7 (a): above, and which part; below, and which point | | not set | |
| K7 (b), header fitted and mating contacts plugged: above, and which part | | CAN2, at most 14.2: yes / no; other places: not set | |
| K8: overhang; height; printing in its order | | not set | |
| K9: place of SW1; printing; slider as delivered; ON printed: yes or no, and where | | not set | |
| K10: first pad; last pad; loose or fitted; printing at the pads | | not set | |

### 7.5 After the measurement

- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- CBC-01 rev A is PRELIMINARY and is not printed before the delivered board KAmod CAN TJA1051 is measured (OP-502). The two board holes dia 2.6 in the files are nominal; their final place follows from the positions measured on the delivered unit (K2 to K5 of this sheet): the design team then confirms the files or issues a new revision. Until then the four rows of the solder audit stay open.
- Reading (b) of K7 decides whether a delivered board fits the raised place CAN2 as the model has it (OP-502). It changes no part: with a reading above 14.2 the design team says what is done.
- K9 is the reading that the note on the termination switch of the commissioning document (OAMR2-DOC-030, section 9.6) needs; which boards have their termination on is the answer of the electrical lead, not a reading of this sheet.
- Terms in the open points register: those that the register prints for OP-499 and OP-502; this sheet sets no term.

<pagebreak>

## Sheet 8: Screw DIN 7500 form M M8 x 35

### 8.1 Item, state and reason

New in package rev 4.6 issue 7. The plate MEC-004 is fixed to the top of the moving profile of the lift column with 6 x DIN 7500 form M M8 x 35 in the six screw channels of the profile, and the foot of the column takes 4 screws of the same kind: 10 per robot (S23; OP-496). The calculation needs the depth of the screw in the profile, and with it the head height, the length and the forming end of the delivered screw. The records of the design team hold two values for the head height and two for the head diameter, and no opened source gives the length of the forming end (S23, question SQ-08). This sheet holds no made part, releases no part and lifts no hold. The tightening torque into the screw channels is to confirm by DOLD (OP-496, OP-503 to OP-508) and is no reading of this sheet.

### 8.2 Delivered items to measure

The screws DIN 7500 form M M8 x 35 delivered for the first robot. Measure 5 screws taken from the lot at random. No screw is driven into a part for a reading.

### 8.3 Readings

| No | What is measured | Nominal, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| F1 | Head height. | 4.0 or 4.65: two values are on record with the design team (S23, question SQ-08); which one the delivered screw has is the reading. | No band set: record the reading; the design team evaluates it. | Calliper | From the top face of the head to the end of the head cone, where the thread or the shank begins. 5 screws. |
| F2 | Head diameter. | 14.5 or 15.8: two values are on record with the design team (S23, question SQ-08). | No band set: record the reading; the design team evaluates it. | Calliper | Largest diameter of the head, 2 directions. 5 screws. |
| F3 | Length of the screw. | 35, nominal of the designation. | No band set: record the reading; the design team evaluates it. | Calliper | Overall, from the top face of the head to the tip, and from the end of the head cone to the tip. Write both. 5 screws. |
| F4 | Forming end: length from the tip to the first full thread turn, and the diameter at the tip. | Not given in any source that the design team opened: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper; eye with a magnifier | The first full turn is the first turn with the full outside diameter of F5. 5 screws. |
| F5 | Outside diameter of the full thread; drive (kind and size); every marking on the head; printing on the box (standard, form, size, material or class, coating, maker, lot). | M8; DIN 7500 form M, as the designation says. The rest: read from the delivered part and written down. | No band set: record the reading; the design team evaluates it. | Calliper; eye; camera | Diameter at 2 places of the full thread. Markings and box label word for word; photograph of the box label. |

### 8.4 Form, sheet 8 (screw DIN 7500 form M M8 x 35)

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery of the item; date not set |
| Measuring person: name and function | |
| Date of the measurement | |
| Screws: designation on the box, maker, lot, number of pieces in the lot and measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Screw 1 / 2 / 3 / 4 / 5: readings in this order | In the band: yes / no / not set | Remark |
|---|---|---|---|
| F1: head height | | not set | |
| F2: head diameter, 2 directions | | not set | |
| F3: overall length; length from the end of the head cone to the tip | | not set | |
| F4: forming end length; diameter at the tip | | not set | |
| F5: thread diameter; drive; markings; box label | | not set | |

### 8.5 After the measurement

- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- The structural engineer evaluates F1, F3 and F4 against the depth that the calculation needs (S23); this sheet sets no limit.
- Terms in the open points register: those that the register prints for OP-496; this sheet sets no term.

<pagebreak>

## Sheet 9: Lift column DOLD Hexalift EB530, stroke 350 mm

### 9.1 Item, state and reason

New in package rev 4.6 issue 7. A model of the maker is on record: DOLD maker STEP Hexalift EB530 Hub350 (S22). The nominals of this sheet are the values that this model gives, read in the model by the model engineer; they are not values of a 2D drawing of the maker, which is still not on record (OP-467), and the model is the variant with mounting brackets. The six screw channels of the moving profile take the six screws of MEC-004 (sheet 8; OP-496). This sheet holds no made part, releases no part and lifts no hold; the questions to the maker are the register entries OP-503 to OP-508.

### 9.2 Delivered item to measure

The lift column of the first robot, as delivered, fully retracted, lying on a soft pad or standing on the flat plate. No supply is connected and the column is not driven; no screw is driven into a channel and no cover is opened. "Top" is the end of the moving (inner) profile.

### 9.3 Readings

| No | What is measured | Nominal, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| L1 | Type label: maker, type, order code, stroke, serial number and every other line. Whether mounting brackets are fitted. | Hexalift EB530, stroke 350 (S22). The model of the maker on record is the variant with mounting brackets; the column that the package selects is the variant without them. | No band set: record the reading; the design team evaluates it. | Eye; camera | Read and written down word for word; photograph of the label. |
| L2 | Retracted height of the column, without brackets and screws. | 530.0, DOLD maker STEP Hexalift EB530 Hub350 (S22). | No band set: record the reading; the design team evaluates it. | Steel rule or tape, read to 0.5 mm | Between the two end faces, at 2 places. Write which faces. |
| L3 | Section of the outer profile: width and depth. | 240.0 x 60.0, DOLD maker STEP Hexalift EB530 Hub350 (S22). | No band set: record the reading; the design team evaluates it. | Calliper (300 mm) or steel rule for the width; calliper for the depth | Each size at 2 heights. |
| L4 | Section of the moving (inner) profile at the top: width and depth. | 209.5 x 53.3, DOLD maker STEP Hexalift EB530 Hub350 (S22). | No band set: record the reading; the design team evaluates it. | Calliper (300 mm) or steel rule for the width; calliper for the depth | Each size at the top end. |
| L5 | Top of the moving profile: number of screw channels, number of ribs in each, and the two diameters of its wall: over the crests of the ribs (the smallest) and in the grooves between them (the largest). | Six channels with eight ribs each: 6.8 over the rib crests, 8.0 in the grooves (grooves 0.6 deep per side), DOLD maker STEP Hexalift EB530 Hub350 (S22). | No band set: record the reading; the design team evaluates it. | Pin gauges; calliper; eye | Count the channels and the ribs. The largest pin that enters a channel without force gives the diameter over the rib crests. The diameter in the grooves: inner jaws of the calliper in two opposite grooves; write "not reached" if the jaws do not enter. |
| L6 | Top of the moving profile: places of the six channels. Centre distance of the two outer pairs along the width, of the middle pair along the width, and of the two channels of an outer pair across the depth. | 198 (outer pairs, 2 x 99), 174 (middle pair, 2 x 87) and 40 (2 x 20) about the centre of the profile, DOLD maker STEP Hexalift EB530 Hub350 (S22); equal to the six holes of MEC-004 in the model of the robot. | No band set: record the reading; the design team evaluates it. | Calliper (300 mm) | Outer edges and inner edges of the two bores; the centre distance is the mean. Write both readings. Also the distance of one outer channel from the two nearest outer faces of the profile. |
| L7 | Free depth of each of the six channels from the top face. | Not given as a value on record: to measure on the delivered unit. The calculation needs 20.0 of depth of the screw in the profile (S23). | No band set: record the reading; the design team evaluates it. | Pin gauge or depth rod of the calliper | Pin lowered into the channel by hand until it stops, or to 60 mm if it does not stop; write "more than 60" then. |
| L8 | Foot of the outer profile: number of screw channels, their ribs and the two diameters as in L5, and their places. | Four channels with eight ribs each: 6.8 over the rib crests, 8.0 in the grooves; centre distances 224 (2 x 112) and 40 (2 x 20), DOLD maker STEP Hexalift EB530 Hub350 (S22). | No band set: record the reading; the design team evaluates it. | Pin gauges; calliper (300 mm) | As L5 and L6. |

### 9.4 Form, sheet 9 (lift column)

| Field | Entry |
|---|---|
| Who measures | the team of our own build (another party only under the rule of section 1: its name here) |
| When | after delivery of the item; date not set |
| Measuring person: name and function | |
| Date of the measurement | |
| Column: maker, type and order code as printed, serial number | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Readings, in the order of the first column | In the band: yes / no / not set | Remark |
|---|---|---|---|
| L1: the label, word for word; brackets fitted: yes or no | | not set | |
| L2: height at 2 places; faces | | not set | |
| L3: width, 2 heights; depth, 2 heights | | not set | |
| L4: width; depth | | not set | |
| L5: number of channels; ribs per channel; largest pin per channel 1 to 6; diameter in the grooves or "not reached" | | not set | |
| L6: outer pairs; middle pair; across; one outer channel to the two faces | | not set | |
| L7: free depth per channel 1 to 6 | | not set | |
| L8: number; pin per channel; the two centre distances | | not set | |

### 9.5 After the measurement

- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- The design team compares L5 to L7 with the holes of MEC-004 and with the calculation (S23) and L1 with the column that the package selects; this sheet sets no limit and changes no drawing.
- The check of the lift under supply and the check at rated load are not part of this sheet.
- Terms in the open points register: those that the register prints for OP-467, OP-496 and OP-503 to OP-508; this sheet sets no term.

<pagebreak>

## Sheet 10: LFS-04 plug seat: the two plugs of the lift lead, as delivered

### 10.1 Part, state and reason

New in package rev 4.6 issue 8. The plug seat LFS-04 rev A is a printed tray at the foot of the lift column. It holds the two plugs of the lift lead: the plug at the end of the 2 m lead of the lift column and the plug of the lead Molex 215328-2083. The size of the two plugs and of the leads behind them stands in no source on record (S25, S26), so the tray has no plug shape. As drawn it has 23.6 mm of clear width between its lip and its wall, 36 mm of free height above its floor, and three pairs of tie slots, one of them within 50 mm of each plug (S27). These are sizes of our part; they are not nominals and not limits for the plugs. LFS-04 rev A is PRELIMINARY and is not printed before this sheet is filled. This sheet releases no part and lifts no hold.

### 10.2 Delivered items to measure

1. The 2 m lead of the delivered lift column (BOM line MEC-018) with its plug, connector Molex Mini-Fit Jr., 8 poles (S25). The lead stays whole.
2. The delivered lead Molex 215328-2083: plug with pins to eight open wires, 0.6 m (electrical BOM v5.8, line A-14; S26).

Measure the plugs of the first robot, each on its own. No supply is connected and the column is not driven. The two plugs are not joined for a reading: the hold point "lift plug" of the assembly guide stays (OP-510).

### 10.3 Readings

| No | What is measured | Nominal, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| LP1 | Plug at the end of the 2 m lead of the lift column: length, width and height of the housing. Depth of the opening on the mating face, or length of the part that goes into the other plug. | No nominal: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper (depth rod for the opening) | Length along the lead, from the mating face to the end of the housing on the side of the lead; width and height across it, each at its widest place, the latch not included. Write what stands out at that place. Write whether the plug has an opening or a part that goes into the other plug. |
| LP2 | Plug of the lead Molex 215328-2083: length, width and height of the housing. Depth of the opening on the mating face, or length of the part that goes into the other plug. | No nominal: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper (depth rod for the opening) | As LP1. |
| LP3 | Latch: on which of the two plugs it sits, on which side of the housing, and how far it stands out beyond the housing. The same for every other part that stands out. | No nominal: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper; eye; camera | With the latch at rest, not pressed. Photograph of each plug from the side and from the mating face. |
| LP4 | Lead behind the plug of LP1: outside diameter. | No nominal: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper | Close behind the plug and 50 mm behind it, 2 directions each. The jacket is not pressed flat. Write whether a sleeve or a strain relief sits behind the plug, and its length. |
| LP5 | Lead behind the plug of LP2: number of wires, outside diameter of one wire, width and height of the bundle as delivered. | No nominal: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Calliper; eye | Close behind the plug and 50 mm behind it. Write whether the wires lie in a sleeve, and its outside diameter if they do. |
| LP6 | Printing on both plugs, on the jacket of the lift lead and on the label of each bag; number of poles of each plug. | No nominal: to measure on the delivered unit. | No band set: record the reading; the design team evaluates it. | Eye; camera | Read and written down word for word; photograph of each label. |

### 10.4 Form, sheet 10 (LFS-04 rev A; the two plugs of the lift lead)

| Field | Entry |
|---|---|
| Who measures | The person who receives the delivered lift lead (party under the rule of section 1: its name here) |
| When | after delivery of the lift lead, before LFS-04 is printed; date not set |
| Measuring person: name and function | |
| Date of the measurement | |
| Leads: maker, type and order code as printed, number of pieces measured | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Readings, in the order of the first column | In the band: yes / no / not set | Remark |
|---|---|---|---|
| LP1: length; width; height; depth of the opening or length of the part that goes in | | not set | |
| LP2: length; width; height; depth of the opening or length of the part that goes in | | not set | |
| LP3: plug and side; how far it stands out; other parts | | not set | |
| LP4: at the plug, 2 directions; 50 mm behind it, 2 directions; sleeve or strain relief | | not set | |
| LP5: number of wires; one wire; bundle at the plug; bundle 50 mm behind it; sleeve | | not set | |
| LP6: plug of the lift lead; plug of the Molex lead; jacket; labels; poles | | not set | |

### 10.5 After the measurement

- The filled sheet goes, with its photographs, to the design team through the owner of the design.
- The design team compares the readings with the tray and confirms the file of LFS-04 rev A or issues a new revision. After that the part is printed. It stays PRELIMINARY until it is printed and checked.
- Not on this sheet: the smallest bend radius of the two leads (to confirm by DOLD and by Molex) and the size of the two plugs when they are joined. The design team estimates the joined length from LP1 and LP2. The fit of the joined pair is looked at after the electrical lead has cleared the hold.
- Terms in the open points register: those that the register prints for OP-326 and OP-510; this sheet sets no term.

<pagebreak>

## Sheet 11: Trial print of LFS-05 rev A: fit on the printed part

### 11.1 Part, state and reason

New in package rev 4.6 issue 8. The lead bar LFS-05 rev A is a printed bar on the front slot of the lift column; the rest of the 2 m lift lead is tied to it (S27). The part waits for no size of a bought item. The printed part itself is measured and then tried on the delivered lift column. LFS-05 rev A stays PRELIMINARY until this sheet is filled, signed and evaluated. The nominals are values of the model and of the drawing: nothing is printed or measured yet.

### 11.2 Items to measure

The trial print of LFS-05 rev A, 1 piece, printed as the printing guide says. It is measured after it has cooled to room temperature and before the part for the robot is printed. For T4, T7 and T8 also the delivered lift column (BOM line MEC-018), with no supply connected, and 1 screw ISO 4762 M6 x 12 with its drop-in T-slot nut M6. The one screw of T8 is the only exception to rule 4 of section 2 on this sheet.

### 11.3 Dimensions and fit

| No | What is measured | Nominal, and its source | Band for release without change, and where it comes from | Instrument | Method |
|---|---|---|---|---|---|
| T1 | Outline of the bar: length and height. | 96.0 x 38.0, model (S27). | 95.2 to 96.8 and 37.2 to 38.8: general tolerance of the drawing, ISO 2768-c (S29). | Calliper | Each size at 2 places. |
| T2 | Thickness of the bar at the screw hole, without the keys. | 5.0, model (S27). | 4.7 to 5.3: general tolerance of the drawing, ISO 2768-c (S29). | Calliper | At 2 places beside the hole. |
| T3 | Diameter of the screw hole. | 6.6, model (S27). | 6.1 to 7.1: general tolerance of the drawing, ISO 2768-c (S29). | Pin gauges | Largest pin that enters without force. |
| T4 | The two keys on the back: width, height above the back face, length of each, free distance between them. Beside them: opening of the front slot of the delivered lift column. | Width 7.6, height 1.5, length 9.0 each, 20.0 free between them, model (S27). Slot opening 8.2 in the model of the column (S27). | Width: both keys enter the front slot of the delivered column without force. The general tolerance is not the band here: a key of 8.1 would be inside it and could jam. Height 1.3 to 1.7, length 8.5 to 9.5, free distance 19.5 to 20.5: general tolerance of the drawing, ISO 2768-c (S29). | Calliper (depth rod for the height) | Width of each key at 2 places. Slot opening at the place of the bar, 2 readings. Then set the bar on the slot by hand, without its screw. |
| T5 | The eight tie slots: length and width of each; distance of the two rows; distance across of the inner four and of the outer four. | 5.0 x 2.0; rows 26.0 apart; across 66.0 (inner four) and 86.0 (outer four), model (S27). | 4.7 to 5.3 and 1.8 to 2.2; 25.5 to 26.5; 65.2 to 66.8 and 85.2 to 86.8: general tolerance of the drawing, ISO 2768-c (S29). And the cable tie that is used for the lift lead passes every slot. | Calliper; the cable tie | Distances from centre to centre: near edges and far edges of the two slots, the mean is the reading. Push the tie through each slot: yes or no. Write the size of the tie. |
| T6 | Flatness of the back face. | No nominal. | No band set: record the reading; the design team evaluates it. | Straight edge and feeler gauges | Straight edge along the bar, once above and once below the keys. Write the thickest gauge that passes and where. |
| T7 | Length check of the screw ISO 4762 M6 x 12: how far its end stands out behind the bar; thickness of the slot lip of the delivered column. | 7.0 behind the part and 3.0 for the lip, as drawn (S28). | The end stands out by at least 3.5 more than the thickness of the lip (S28). Less: stop and report. | Calliper (depth rod) | Screw through the hole without its nut and without a washer, head seated by hand. Lip at the front slot, 2 readings. Write both readings and their difference. |
| T8 | Fit on the column with 1 screw ISO 4762 M6 x 12 and 1 drop-in T-slot nut M6: (a) after the first tightening, (b) after the second tightening that follows the first warm run. | 1.0 Nm, dry, no washer (S28). | The back face lies flat on the column, the bar does not turn by hand, and there is no crack and no dent under the head: yes or no for each, at (a) and at (b). | Torque key; eye; hand | Fitted as the step of the lift boxes in the assembly guide says. For (b) write which piece is on the column: the trial print or the part for the robot. |

### 11.4 Form, sheet 11 (LFS-05 rev A, trial print)

| Field | Entry |
|---|---|
| Who measures | The person who prints the trial part (party under the rule of section 1: its name here) |
| When | after the trial print has cooled to room temperature, before the part for the robot is printed; T8 (b) after the first warm run; date not set |
| Measuring person: name and function | |
| Date of the measurement | |
| Trial print: file name, revision, material, printer, date of the print | |
| Lift column: type and serial number as printed | |
| Instrument 1: kind, maker, resolution, instrument number | |
| Instrument 2: kind, maker, resolution, instrument number | |
| Zero check of the calliper before and after: reading on a pin gauge of known size | |
| Photographs: file names | |
| Signature | |

| No. and readings to write (mm) | Readings, in the order of the first column | In the band: yes / no / not set | Remark |
|---|---|---|---|
| T1: length, 2 places; height, 2 places | | | |
| T2: 2 places | | | |
| T3: largest pin | | | |
| T4: width of key 1; of key 2; height; length; free distance; slot opening; both keys enter without force: yes or no | | | |
| T5: slots 1 to 8, length and width; rows; across, inner; across, outer; the tie passes slots 1 to 8: yes or no; size of the tie | | | |
| T6: above the keys; below the keys; where | | not set | |
| T7: end behind the part; lip; difference | | | |
| T8 (a): lies flat; does not turn; no crack or dent | | | |
| T8 (b): lies flat; does not turn; no crack or dent; which piece; date | | | |

### 11.5 After the measurement

- The filled sheet goes, with its photographs, to the design team through the owner of the design as soon as T1 to T8 (a) are written. T8 (b) follows on an added page after the first warm run.
- With T1 to T8 (a) the design team confirms the file of LFS-05 rev A or issues a new revision, before the part for the robot is printed.
- A reading outside its band, or a "no": the part for the robot is not printed before the design team has answered.
- Open points register: LFS-05 has no entry of its own; this sheet sets no term.

Written by the role quality engineer of the AI-assisted design team, 2026-12-26 00:14. No person has checked this paper.

Update of 28 December 2026 for package rev 4.6 issue 7 (sheets 7 to 9, sources S20 to S24, section 4 and section 6.1):

Changed by the role test and validation engineer of the AI-assisted design team, 2026-12-29 01:48; sheets 1, 10 and 11 by the role technical writer, 2026-12-30 (issue 8). The sizes and bands of sheet 11 were given by the role independent quality engineer.
