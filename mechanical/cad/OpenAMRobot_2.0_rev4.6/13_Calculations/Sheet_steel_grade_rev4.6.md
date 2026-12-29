Working paper of work package 5 of rev 4.6, state of 24 Dec 2026. Where it differs from the release notes, the open points register or a drawing of this package, those govern.

# Sheet steel grade for the sheet metal parts of package rev 4.6

> Package copy of a working paper of the design team, with its text as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it. Numbers of the form K46-n are decisions of the design team in its decisions record, a project record; the release notes state those that a reader of this package needs. A script, printout or table that the paper names without a folder and that is not found in this package is a file of the working folder, a project record as well. Line numbers that the paper cites are those of the working files; in a package copy the same text can stand a few lines further down.

Subject: item 1 of the owner decision of 20 Dec 2026 (OWNER_DECISION_2026-12-20_steel_and_arch.md): one steel grade for all sheet metal parts, S235JR to EN 10025-2 with JIS SS400 as accepted equivalent, EN 10204 3.1 certificate required, a cold-rolled alternative with a guaranteed minimum yield only at a thickness where S235JR is not a normal stock grade, no geometry change.

Author: materials engineer (sheet steel).

Issue 4 of 23 Dec 2026. Change in issue 4 (an order of the system architect of 23 Dec 2026; item A8 of the design brief for package rev 4.6 issue 4, decision K46-49): for the 1.0 mm and 1.2 mm sheet the grades SPFC390 and SPFC440 of JIS G3135 are accepted alternatives to HC260LA; SPCC of JIS G3141 is not accepted; the choice among the three accepted grades is not critical for the 11 parts of these thicknesses. Changed in issue 4: this paragraph, the description of the two tables, the line "Package statement:", the rule of the run, section 1, the two csv tables, and the new section 16. Sections 2 to 15 are the text of issue 3 and stay as history; section 16.9 names the sentences of those sections that issue 4 supersedes. Order changes nothing for the 2.0 mm parts and the arch: their grades, yield values and material line are those of issue 3. The drawings of the nine 2.0 mm parts carry since package rev 4.6 issue 4 the sentence on the third choice at the end of their material note (an order; section 16.11, correction of 24 Dec 2026 by an order).

Issue 3 of 22 Dec 2026. Change in issue 3 (an order of the system architect, 22 Dec 2026): the closing clause of the line "Package statement:" now says that the choice of the steel grade changes neither the thickness nor the geometry of any part; grades, order of preference, yield figures and certificate are as in issue 2 (section 15). Issue 2 of 21 Dec 2026 (issue 1: signed 20 Dec 2026 21:13, with three one-line corrections until 21 Dec 2026 06:08). Change in issue 2: owner decision A5 of 21 Dec 2026 written in: for the 2.0 mm sheet the order of preference is S235JR, SS400, then HC260LA (EN 10268) with a 3.1 inspection certificate; the open point on HC260LA at 2.0 mm is closed (sections 1, 4, 5.4, 6, 12 and 14); by ruling of the system architect of 21 Dec 2026 09:46 the package statement and question 1 of section 9 name the third choice.

Machine-readable tables:

- sheet_steel_grade.csv (project record): one row per thickness in use (3 rows), columns thickness_mm, parts (number of steel parts), grade_to_print, guaranteed_min_yield_MPa, min_inside_bend_radius_mm, source_url, source_place. Form fixed by the system architect for the package generators. Issue 4: three columns are added behind these seven (accepted_alternatives, alternatives_source, not_accepted: the accepted grades of the thickness with their guaranteed minimum yield and source); the cell guaranteed_min_yield_MPa holds the lowest guaranteed yield of the grades named on the line (1.0 mm and 1.2 mm: 235, before 260).
- sheet_steel_grade_parts.csv (project record): one row per sheet part (21 rows, 31 columns) with thickness, present material, bends, the line to print and the result of the checks, for the sheet metal process engineer. Issue 4: ten cells in each of the 11 rows of 1.0 mm and 1.2 mm are new (section 16.7); the other 10 rows are unchanged.

Package statement: Steel parts of 2.0 mm thickness are S235JR (EN 10025-2) or SS400 (JIS G3101); if neither can be supplied, HC260LA (EN 10268) is approved for them, in the order of preference S235JR, SS400, HC260LA; steel parts of 1.0 mm and 1.2 mm thickness are cold-rolled HC260LA (EN 10268) with a guaranteed minimum yield of 260 MPa transverse and 240 MPa in the rolling direction, because S235JR is not produced below about 1.5 mm; accepted alternatives for the 1.0 mm and 1.2 mm parts are SPFC390 and SPFC440 (JIS G3135) with a specified minimum yield point of 235 MPa and 265 MPa on the transverse test piece, and the choice among these three grades is not critical for these parts; SPCC (JIS G3141) is not accepted, because its standard specifies no minimum yield and it cannot be used for a strength-checked part. An EN 10204 3.1 certificate is required for every sheet, and the choice of the steel grade changes neither the thickness nor the geometry of any part.

The line above is the proposal of issue 4 (23 Dec 2026); the system architect confirms it. The statement of issue 3 is kept word for word in section 16.6.

Rule of the run: every steel property below was read on 20 Dec 2026 in a document of a steel maker (source keys S1 to S15, section 10); the values of JIS G3135 and of JIS G3141 in its edition of 2021 were read on 23 Dec 2026 in the documents of two steel makers (source keys S18 and S19, section 16.2). The sentence on the certificate rests on two encyclopedia articles (S16, S17), said so in section 8. A value that could not be read is written "not read". Nothing is taken from memory.

## 1. Result

| Thickness | Steel parts | S235JR a normal stock grade | Grade to print | Guaranteed minimum yield | Sources |
|---|---|---|---|---|---|
| 2.0 mm | 9 | yes as a mill product (4 makers produce it, from 1.47 to 1.80 mm upward); stock as cut sheet at a stockholder: not established | S235JR (EN 10025-2) or SS400 (JIS G3101) | 235 MPa (S235JR), 245 MPa (SS400) | S1, S3, S4, S6 |
| 1.2 mm | 8 | no (below the smallest thickness of all 4 makers) | HC260LA (EN 10268), SPFC390 or SPFC440 (JIS G3135), cold-rolled; the choice among the three is not critical (issue 4) | HC260LA 260 MPa transverse, 240 MPa in rolling direction; SPFC390 235 MPa and SPFC440 265 MPa on the transverse test piece; lowest of the three 235 MPa | S10, S11, S12, S18, S19 |
| 1.0 mm | 3 | no (below the smallest thickness of all 4 makers) | HC260LA (EN 10268), SPFC390 or SPFC440 (JIS G3135), cold-rolled; the choice among the three is not critical (issue 4) | HC260LA 260 MPa transverse, 240 MPa in rolling direction; SPFC390 235 MPa and SPFC440 265 MPa on the transverse test piece; lowest of the three 235 MPa | S10, S11, S12, S18, S19 |

1.0 mm and 1.2 mm sheet, accepted grades (issue 4; item A8 of the design brief for package rev 4.6 issue 4): HC260LA (EN 10268), SPFC390 (JIS G3135) or SPFC440 (JIS G3135), with no order of preference. Not accepted: SPCC and SPCCT (JIS G3141). JIS G3141 specifies no minimum yield for SPCC and none for SPCCT (S18, S7, S19): it cannot be used for a strength-checked part. The steel grade is not critical for the 11 parts of these two thicknesses: none of them has a released strength calculation, so none of them needs more than 235 MPa, the lowest guaranteed yield of the three accepted grades (section 16.4). Rows of this table as they stood in issue 3: section 16.6.

2.0 mm sheet, order of preference (owner decision A5 for package rev 4.6 issue 2; approved by the owner of the design, 21 Dec 2026): first S235JR (EN 10025-2), second SS400 (JIS G3101), third HC260LA (EN 10268) if the fabricator cannot supply S235JR or SS400. An EN 10204 3.1 inspection certificate is required for each of the three. The material line of the drawings of the 2.0 mm parts does not change; the approval is stated in the package statement, in the reply to the material questions and in the cover letter of the request set (sentence in section 14) and, since package rev 4.6 issue 4, in that same sentence at the end of the material note on sheet 1 of the drawings of the nine 2.0 mm parts (section 16.11).

Design yield for every sheet steel part: 235 MPa, from S235JR (EN 10025-2, thickness up to 16 mm; S1, S3, S4). It is the lowest guaranteed yield of all grades allowed at any thickness: SS400 has 245 MPa (S6), HC260LA has 260 MPa transverse and 240 MPa in rolling direction (S10, S11, S12). HC260LA is not the lowest. Issue 4: SPFC390 has 235 MPa and SPFC440 has 265 MPa on the transverse test piece (S18, S19); SPFC390 is equal to the design yield, with no margin, and JIS G3135 as the two makers reproduce it gives no value for the rolling direction. Lowest guaranteed tensile strength of the grades allowed at 2.0 mm: 350 MPa transverse, from HC260LA (340 MPa in rolling direction, one maker's table, S10); S235JR has 360 MPa, SS400 400 MPa. The aluminium part HSP-01 (2.0 mm, EN AW-5754, on HOLD) is outside the steel decision and stays as it is.

Material line to print (column grade_to_print of the csv):

- 2.0 mm parts: "S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required"
- 1.0 mm and 1.2 mm parts (issue 4, proposal of 23 Dec 2026; the system architect confirms it before it is printed; 131 characters): "HC260LA (EN 10268), SPFC390 or SPFC440 (JIS G3135), choice among these three grades not critical, EN 10204 3.1 certificate required". Line of issues 1 to 3: "HC260LA (EN 10268), EN 10204 3.1 certificate required".
- OAMR2-ARCH-01: the owner fixed the wording of the note himself (item 3 of the decision): "Material S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate. Strength verified in calculation note <number>."

Strength: every sheet steel part passes with the new grades by comparison (section 6.1; the three grades of the 1.0 mm and 1.2 mm sheet: section 16.4). Bending: passes against the maker values that were read for S235JRC and HC260LA, and against the bend test of JIS G3135 for SPFC390 and SPFC440 (section 16.5); three points go to the fabricator (section 6.2, questions 4 to 6).

## 2. Thicknesses in use

Source: partdata.json (project record) (sheet_parts.list, 21 parts, key material) and the feature records features (project record)/<part number>.json (thickness and bends measured on the body), read on 20 Dec 2026 (last read at about 21:12, when the csv files were written). The file sheet_parts_material_inventory.csv (project record) of the sheet metal process engineer did not exist at 21:03 and at 21:13, so the count is my own.

| Thickness | Parts | Part numbers | Present material text (partdata.json, materials) |
|---|---|---|---|
| 1.0 mm | 3 | OAMR2-COV-01, MMP.01.00.00.002, MMP.00.00.00.003 | Steel DC01 (EN 10130, 1.0330) or SPCC (JIS G 3141) |
| 1.2 mm | 8 | MMP.05.00.00.001, MMP.05.00.00.002, OAMR2-WHB-03, TW-02, TW-01, ELB-01, ZB-01, QB-01 | Steel DC01 (EN 10130, 1.0330) or SPCC (JIS G 3141) |
| 2.0 mm | 9 | OAMR2-BASE-01, OAMR2-WHB-01, OAMR2-WHB-02, OAMR2-ARCH-01, OAMR2-LDR-04, MMP-FRONT-PANEL, MMP-REAR-PANEL, HSB-01, XB-01 | Steel DC01 (EN 10130, 1.0330) or SPCC (JIS G 3141) |
| 2.0 mm | 1 | HSP-01 (on HOLD) | Aluminium EN AW-5754; alternative EN AW-6061 (not steel, unchanged) |

Bends per thickness (all values from the feature records; the list per part is in sheet_steel_grade_parts.csv, columns bends, smallest_inside_radius_mm, smallest_r_over_t, hems):

| Thickness | Inside radius | Ratio radius to thickness | Parts |
|---|---|---|---|
| 1.0 mm | 1.2 mm (bends of 34 to 132 degrees) | 1.20 | all three |
| 1.0 mm | closed hem, 180 degrees | hem | OAMR2-COV-01 (2 hems), MMP.01.00.00.002 (3 hems) |
| 1.2 mm | 1.5 mm (45 and 90 degrees) | 1.25 | all eight |
| 2.0 mm | 2.4 mm (90 degrees) | 1.20 | OAMR2-BASE-01, OAMR2-WHB-01, OAMR2-WHB-02, MMP-FRONT-PANEL, MMP-REAR-PANEL |
| 2.0 mm | 1.5 mm (90 degrees) | 0.75 | OAMR2-ARCH-01 (12 bends), HSB-01 (2), XB-01 (2) |
| 2.0 mm | no bend | | OAMR2-LDR-04 |

## 3. S235JR (EN 10025-2) and SS400 (JIS G 3101): values from the documents

### 3.1 S235JR, hot-rolled

| Property | Value | Source |
|---|---|---|
| Minimum yield strength, thickness up to 16 mm | 235 MPa | S1 table "Mechanical properties" (1.5 to 16 mm, transverse); S3 table of mechanical properties, EN 10025-2:2004 (t up to 16); S4 (e up to 16) |
| Minimum yield strength above 16 mm | 225 MPa | S1 (16 to 20 mm), S3 (16 to 25 mm), S4 |
| Tensile strength, thickness below 3 mm | 360 to 510 MPa | S3 (t below 3), S4 (e below 3); S1 gives 360 to 510 for 1.5 to 20 mm |
| Tensile strength, 3 mm and above | 360 to 510 MPa | S3, S4 |
| Minimum elongation, gauge length 80 mm, transverse, thickness over 1.5 to 2 mm | 17 percent | S1, S3; S4 gives 19 longitudinal and 17 transverse |
| Impact energy | 27 J at 20 degrees C, for thickness above 6 mm only | S1 (6 to 20 mm), S3 footnote |
| Chemical composition (cast analysis) | C 0.17 max, Mn 1.40 max, P 0.035 max, S 0.035 max, N 0.012 max, Cu 0.55 max, carbon equivalent 0.35 max | S1 table "Chemical composition" |
| Steel number | 1.0038 | S4 |
| Thickness range produced | 1.50 mm to below 20 mm mill finish, 1.50 mm to below 13 mm pickled | S1 tables "Dimensions" |
| | 1.50 to 25.00 mm, width 50 to 2030 mm | S2 |
| | 1.47 to 25.00 mm non-pickled (1.47 to 1.50 mm non-pickled only), 1.50 to 15.25 mm pickled; at 2.00 to 2.20 mm width 1000 to 1700 mm | S3 dimension tables |
| | 1.80 to 20.00 mm (product that meets S235JRC) | S5 |
| | producible sizes are given as graphs only: not read | S4 dimension pages |
| Surface conditions | mill finish or pickled | S1 |
| | pickled or unpickled | S2 |
| | non-pickled, pickled, pickled and oiled (oil 0.5 to 2.5 g/m2) | S3 |
| | non-pickled or pickled, surface to EN 10163-2 class A subclass 3 | S5 |
| Cold forming | guaranteed only when ordered as an option: suitability for cold forming, suffix C (S235JRC) | S3 (text on cold forming), S4, S1 (option "+C" after agreement) |
| Smallest inside bend radius, 90 degree bend | 0.2 x thickness at 1.80 to 3.00 mm (0.4 mm at 2.0 mm), 0.3 x t at 3.01 to 6.00 mm, both directions; product of one maker that meets S235JRC | S5 (one source) |
| Flanging table of EN 10025-2 (smallest recommended inside radius per thickness) | not read: no maker page that was reached prints it | |
| Thickness tolerance | standard EN 10051:2010 named; values not read | S3 |

### 3.2 SS400, hot-rolled

All values from S6, excerpt of JIS G 3101-2020 on printed page 25 (PDF page 27), read by me in the text of the catalogue.

| Property | Value |
|---|---|
| Yield point or yield strength, thickness 16 mm or under | 245 N/mm2 minimum |
| Yield point or yield strength, over 16 up to 40 mm | 235 N/mm2 minimum |
| Tensile strength | 400 to 510 N/mm2 |
| Elongation, thickness 5 mm or under, test piece No. 5 | 21 percent minimum |
| Bend test | 180 degrees, inside radius 1.5 times the thickness, test piece No. 1 (No. 3 allowed for 5 mm or under) |
| Chemical composition | P 0.050 max, S 0.050 max; C and Mn not specified |
| Thickness range of the maker's hot strip | 1.2 to 25.4 mm, width 610 to 2175 mm (printed page 1, PDF page 3) |
| Size charts (printed pages 16 and 18, PDF pages 18 and 20) | drawn per tensile strength class (270 and 440 N/mm2), SS400 is not named in them; both classes start at 1.2 mm with narrow widths (610 to 1350 mm and 610 to 1000 mm); at 2.0 mm the charts show widths up to 1950 mm (270 class, non-pickled), 1700 mm (440 class, non-pickled) and 1650 mm (pickled) |
| Surface conditions | non-pickled and pickled |
| Thickness tolerance of JIS G 3101 products | not read |

For comparison, the hot-rolled forming grade SPHC (JIS G 3131-2018, S6 printed page 24, PDF page 26): tensile strength 270 N/mm2 minimum, no yield point specified.

## 4. Normal stock grade per thickness

"Normal stock grade" is judged from the production ranges of the makers. No stock list of a stockholder could be read (section 11), so stock as cut sheet is "not established" everywhere and goes to the fabricator as question 1.

| Thickness | S235JR | SS400 | Sources |
|---|---|---|---|
| 1.0 mm | no: below the smallest thickness of all four makers read (1.50, 1.50, 1.47 and 1.80 mm) | no: below the hot strip range of the maker read (from 1.2 mm) | S1, S2, S3, S5, S6 |
| 1.2 mm | no: below the smallest thickness of all four makers read | not established: 1.2 mm is the lower limit of the hot strip range of the one maker read, in narrow widths only | S1, S2, S3, S5, S6 |
| 2.0 mm | yes as a mill product: inside the range of all four makers, all four offer it pickled; stock as cut sheet: not established | not established: inside the hot strip range of the maker read; stock at exactly 2.0 mm: question to the fabricator | S1, S2, S3, S5, S6 |

Consequence: the cold-rolled alternative is needed at 1.0 mm and at 1.2 mm. At 2.0 mm the owner's grade stands; if the fabricator cannot supply S235JR or SS400 at 2.0 mm, HC260LA (EN 10268) with a 3.1 inspection certificate is the third choice (approved by the owner of the design, 21 Dec 2026).

## 5. Cold-rolled alternative for 1.0 mm and 1.2 mm

### 5.1 What the documents say about the present grades

| Grade | Guaranteed minimum yield | What the document states | Source |
|---|---|---|---|
| DC01 (EN 10130:2006) | none | The maker's table gives only a maximum yield of 280 N/mm2; a footnote says that for design purposes a lower yield strength of at least 140 N/mm2 can be assumed. Tensile strength 270 to 410 N/mm2, elongation 28 percent. Thickness 0.37 to 3.00 mm. | S9 |
| DC01 (EN 10130:2006) | none stated as guaranteed | The table prints Re 140 to 280 MPa (0.7 to 3 mm), but the text names only a guaranteed maximum yield and tensile strength and a guaranteed minimum ductility. Thickness 0.40 to below 3.00 mm. Corresponding JIS grade in the maker's table: SPCC. | S8 |
| SPCC (JIS G 3141, edition 2002 as printed in the catalogue) | none | The table of the standard has no yield point at all. Tensile strength 270 minimum and the elongation values stand in parentheses: as a rule the tensile test does not apply to SPCC; the values apply only when the buyer orders SPCCT. | S7 printed pages 27 and 28 (PDF 29 and 30), Table 1 remark 1 and Table 4 remark 1 |
| Maker grade equivalent to SPCC (JFE-CC) | none | Yield point 125 N/mm2 at 1.0 to 3.2 mm, printed in parentheses as a reference value. This is below the 140 MPa that the released calculations use. | S7 printed page 8 (PDF 10) |

So neither DC01 nor SPCC has a guaranteed minimum yield. The released calculations wrote that the 140 MPa of DC01 was taken from the lower end of a range and that no note on a design value had been read; the footnote of S9 is that note: 140 N/mm2 is a value that may be assumed for design, not a guaranteed one.

### 5.2 Candidates with a guaranteed minimum yield

| Candidate | Standard | Guaranteed minimum yield | Tensile strength | Thickness range | Bending | Judgement |
|---|---|---|---|---|---|---|
| HC260LA | EN 10268:2006+A1:2013 | 260 MPa transverse (range 260 to 330); 240 MPa in rolling direction (range 240 to 310, one maker) | 350 to 430 MPa transverse; 340 to 420 MPa in rolling direction | 0.40 to 3.00 mm (S11, S12); mechanical table 0.5 to 3 mm (S10) | inside radius at least 0.0 x t for a 90 degree bend, both directions (S12); bending ratio at least 0 for the maker's variant, the row of EN 10268 gives no value (S10) | Proposed. The lowest EN 10268 grade that each of the three makers lists, a standard grade, yield above 235 MPa in both directions, made at 1.0 and 1.2 mm by all three makers. Elongation 26 percent minimum (gauge length 80 mm). |
| HC300LA and higher | EN 10268 | 300 MPa and more | 380 to 480 MPa and more | 0.50 to 3.00 mm (S11) | not needed | Not proposed: stronger than needed. |
| HC180, HC200, HC220 "AM FCE" | none (maker grades, marked on the page as not included in the standard) | 180, 200, 220 MPa | 300 to 380 MPa | 0.5 to 3 mm | not on the page | Not proposed: not a standard grade and below 235 MPa (S13). |
| S250GD+Z | EN 10346 | 250 MPa (rolling direction) | 330 MPa minimum | 0.25 to below 6.00 mm | not read | Not proposed: hot-dip zinc coated sheet only; it would change the finish under the powder coat. To use only if no uncoated sheet can be had. S220GD (220 MPa) is below 235 MPa (S14). |
| JIS G 3135 grades (symbol SPFC) | JIS G 3135 | not read | not read | not read | not read | The JIS cold-rolled counterpart. The maker catalogue names the standard and its symbol SPFC (printed pages 4 and 5) and pairs it with its own series JFE-CA, but does not print the table of the standard. Values of the maker series (transverse, yield point minimum at 1.0 to 3.2 mm, tensile strength minimum): JFE-CA390 225 and 390 N/mm2; JFE-CA440 265 and 440 N/mm2 (S7 printed page 10, PDF 12). The 390 class of this maker is below 235 MPa, the 440 class is above. |

Sources of the HC260LA values: S10 table "Mechanical properties" (both directions; the page says that the direction is to be stated in the order), S11 (transverse; lower yield point if pronounced), S12 (transverse).

### 5.3 Proposal

- 1.0 mm and 1.2 mm: HC260LA to EN 10268, cold-rolled, guaranteed minimum yield 260 MPa on the transverse test piece and 240 MPa in rolling direction. Line to print: "HC260LA (EN 10268), EN 10204 3.1 certificate required".
- No JIS grade is named on the line, because the table of JIS G 3135 was not read. Option for the system architect, if a JIS route is to be open from the start: add ", or a cold-rolled steel to JIS G3135 with a certified minimum yield point of 235 MPa or more". Without this addition a JIS grade is accepted only after the fabricator has named it with its certified yield point (questions 1 and 2).
- EN 10204 3.1 certificate for HC260LA: no maker page read says which inspection document is delivered with it: not read. Question 3 to the fabricator.

### 5.4 HC260LA at 2.0 mm (issue 2, owner decision A5)

HC260LA (EN 10268) with a 3.1 inspection certificate is the third choice for the 2.0 mm sheet, after S235JR and SS400, if the fabricator cannot supply either of them. Approved by the owner of the design, 21 Dec 2026. Values of the grade, all from the maker documents of section 10 (read on 20 Dec 2026; the text of EN 10268 itself was not read):

| Property | Value | Source |
|---|---|---|
| Standard | EN 10268:2006+A1:2013 | S10, S11 |
| Minimum yield, transverse test piece | 260 MPa (range 260 to 330) | S10 table "Mechanical properties" row T; S11 property table; S12 |
| Minimum yield, rolling direction | 240 MPa (range 240 to 310) | S10 table "Mechanical properties" row L (one maker) |
| Tensile strength, transverse | 350 to 430 MPa | S10, S11, S12 |
| Tensile strength, rolling direction | 340 to 420 MPa | S10 (one maker) |
| Minimum elongation, gauge length 80 mm, transverse, 0.7 to 3 mm | 26 percent | S10, S11, S12 |
| Thickness range | 0.40 to 3.00 mm; mechanical table 0.5 to 3 mm | S11, S12; S10 |
| Smallest inside bend radius, 90 degree bend | 0.0 x t, both directions | S12 (one maker) |

2.0 mm is inside the range of all three makers. No value of this table is without a source. Thickness tolerance and surface of the cold-rolled 2.0 mm sheet against the hot-rolled sheet: not read (section 11, item 6); question 7 covers it.

## 6. Check of the parts with the new grades

### 6.1 Strength

Not one calculation was run again by me. The check is a comparison of the yield values:

- Every released check of a sheet steel part uses the design value of DC01, 140 MPa, with the allowable 140 / 1.5 = 93.3 MPa or the plastic moment from 140 MPa: 13_Calculations of package rev 4.5 issue 3 (WHB-01_calculation_issue7.md lines 17 and 345, Q27 lines 74 and 91, Q28 lines 192 and 207, Proof_test_of_the_wheel_mounts.md line 108, both independent checks) and the notes of this run in calc (project record) (13_Calculations/BP050_support_structure_strength.md line 49, 13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md line 93). Where these notes use 280 MPa in a check, it is twice the minimum yield (elastic working after the first loads); no check depends on an upper limit of the yield.
- New guaranteed values: 235 MPa (S235JR), 245 MPa (SS400), 260 and 240 MPa (HC260LA, transverse and rolling direction). All are above 140 MPa. A check that passed with 140 MPa passes with each of them with the same or a larger margin. A stiffness or deflection result, where a note has one, does not depend on the yield strength.

| Thickness | Parts named in a released calculation | Result with the new grade |
|---|---|---|
| 1.0 mm | none with a strength check (OAMR2-COV-01 is named in 13_Calculations/BP050_support_structure_strength.md as a neighbour only) | PASS by comparison, HC260LA 260 / 240 MPa against 140 MPa |
| 1.2 mm | OAMR2-WHB-03, TW-01, TW-02, ELB-01, ZB-01 (WHB-01 calculation issue 7, Calculations_rev24.md) | PASS by comparison, HC260LA 260 / 240 MPa against 140 MPa |
| 2.0 mm | OAMR2-BASE-01, OAMR2-WHB-01, OAMR2-WHB-02, OAMR2-ARCH-01, XB-01 | PASS by comparison, 235 MPa (S235JR), 245 MPa (SS400) and 260 / 240 MPa (HC260LA, third choice) against 140 MPa |

Not covered here: the arch top sheet behind MEC-019 at BP000 (owner item 2). It has its own calculation note (13_Calculations/ARCH-01_calculation_issue2.md, structural engineer). The yield to use there is 235 MPa, the value of S235JR, which is the lowest of the three grades allowed at 2.0 mm (SS400 245 MPa; HC260LA 240 MPa in rolling direction and 260 MPa transverse): a calculation made with 235 MPa covers all three grades. The six notes of calc (project record) were searched on 21 Dec 2026 for a tensile strength: the only place is line 98 of 13_Calculations/ARCH-01_calculation_issue2.md, which says that only the yield value is used. The lower tensile strength of HC260LA (350 MPa transverse, 340 MPa in rolling direction, against 360 MPa of S235JR) therefore changes no result; a later check that uses the tensile strength has to take the HC260LA value.

### 6.2 Bending (no geometry change)

| Thickness and grade | Radii on the parts | Guidance read | Result |
|---|---|---|---|
| 2.0 mm, S235JR ordered with the cold forming option (S235JRC) | 1.5 mm (0.75 x t) and 2.4 mm (1.2 x t), 90 degrees | 0.2 x t at 1.80 to 3.00 mm, both directions (S5, one maker) | PASS against the maker value |
| 2.0 mm, S235JR without the option | same | two makers: cold forming is guaranteed only when ordered (S3, S4) | to confirm by the fabricator (question 4) |
| 2.0 mm, SS400 | same | bend test of the standard: 180 degrees at inside radius 1.5 x t = 3.0 mm (S6). This is an acceptance test, not a forming limit; the part radii are smaller than the test radius, the bend angle is 90 and not 180 degrees | to confirm by the fabricator (question 4) |
| 2.0 mm, HC260LA (third choice, owner decision A5) | same | 0.0 x t, 90 degrees, both directions (S12) | PASS against the maker value |
| 1.2 mm, HC260LA | 1.5 mm (1.25 x t), 45 and 90 degrees | 0.0 x t, 90 degrees, both directions (S12) | PASS against the maker value |
| 1.0 mm, HC260LA | 1.2 mm (1.2 x t), 34 to 132 degrees | 0.0 x t, 90 degrees, both directions (S12) | PASS against the maker value for the bends up to 90 degrees; the 124 and 132 degree bends and the 5 closed hems are not named in any document read: to confirm by the fabricator on the first piece (question 5) |

In sheet_steel_grade.csv the cell min_inside_bend_radius_mm is 0.0 for 1.0 and 1.2 mm (S12) and "not read" for 2.0 mm: the line of that thickness names S235JR and SS400, and for neither of the two as named was a forming limit read (the 0.4 mm of S5 holds for the variant S235JRC of one maker).

The bend allowance of the flat patterns uses K 0.47 (partdata.json, bending.k_factor). No document read gives a K factor for any of the grades: not read. Question 6.

## 7. Equivalence of S235JR and SS400

| Property | S235JR (EN 10025-2) | SS400 (JIS G 3101-2020) | Difference |
|---|---|---|---|
| Minimum yield, thin sheet | 235 MPa (thickness up to 16 mm) | 245 N/mm2 (16 mm or under) | SS400 is 10 MPa higher |
| Tensile strength | 360 to 510 MPa | 400 to 510 N/mm2 | lower limit of SS400 is 40 MPa higher, upper limit equal |
| Minimum elongation at 2.0 mm | 17 percent (gauge length 80 mm, transverse) | 21 percent (test piece No. 5) | different test pieces, not comparable one to one |
| Bend requirement | flanging table: not read; maker product S235JRC 0.2 x t | bend test 180 degrees at 1.5 x t | different kinds of statement |
| Chemical composition | C, Mn, P, S, N, Cu and carbon equivalent limited (section 3.1) | only P and S limited (0.050 max each) | S235JR is the tighter specification; this matters for welding, not for the strength of a bent and riveted part |
| Impact energy | 27 J at 20 degrees C above 6 mm | none in the excerpt | no effect at 2.0 mm |

Stated plainly: the two grades are not identical. On yield and on the lower tensile limit SS400 is the higher one, so a part calculated with 235 MPa is covered by SS400. One maker's own correspondence table pairs S235JR with JIS G 3101 SS 330 (yield 205 N/mm2 minimum, tensile strength 330 to 430 N/mm2, values of S6) and prints SS 400 against its S275 rows (S1, table "Brand correspondence", read twice; in the plate catalogue of the same maker the JIS column of S235JR is empty, S15). The owner named SS400 as accepted; the numbers above support that for strength. SS330 would not be acceptable (205 MPa is below 235 MPa) and must not be offered in place of SS400.

## 8. EN 10204 3.1

An inspection certificate 3.1 to EN 10204:2004 is a document in which the manufacturer confirms that the delivered products comply with the order and states the results of specific inspection, that is of tests on the delivered material; it is validated by the manufacturer's inspection representative, who is independent of the manufacturing department (S16, S17). A type 2.2 test report (results of non-specific inspection) or a type 2.1 declaration (no results) is not a 3.1 certificate.

Use on the drawings and in the RFQ: "EN 10204 3.1 certificate required" means that the fabricator hands over, with the parts, a copy of the mill's inspection certificate 3.1 of the coil or sheet that the parts were cut from, with the heat or coil number, the grade and standard, the chemical analysis and the tensile test results (yield, tensile strength, elongation). Limits of this statement: the text of EN 10204 itself was not read; S16 and S17 are encyclopedia articles that cite DIN EN 10204:2005-01 and BS EN 10204:2004, not documents of a maker or of a standards body. One maker states that certificates to EN 10204 can be supplied with its hot-rolled structural steels, without naming the type (S4).

## 9. Questions for the fabricator (only he can answer)

1. Which of the named grades do you hold or can you buy at each thickness: 2.0 mm S235JR (EN 10025-2) or SS400 (JIS G3101); 1.0 mm and 1.2 mm HC260LA (EN 10268)? Name the grade, the standard and the mill for each thickness. The sheet thickness of the drawings does not change. If neither grade can be supplied in 2.0 mm, HC260LA (EN 10268) with a 3.1 certificate is approved; please say which grade you quote.
2. If you offer another cold-rolled grade at 1.0 mm and 1.2 mm (for example a grade of JIS G3135): which grade, and what is its specified minimum yield point at that thickness? It must be 235 MPa or more.
3. Can the mill certificate of each sheet be an inspection certificate 3.1 to EN 10204 (heat or coil number, chemical analysis, yield point, tensile strength, elongation of the delivered material)?
4. 2.0 mm parts: can you bend 90 degrees at inside radius 1.5 mm (OAMR2-ARCH-01, HSB-01 and XB-01 (PRELIMINARY, for pricing only)) and 2.4 mm (the other bent parts) in the grade you supply without cracks? Is your S235JR ordered with suitability for cold forming (S235JRC)?
5. 1.0 mm parts: can the closed hems of OAMR2-COV-01 and MMP.01.00.00.002 and the bends above 90 degrees be made in HC260LA without cracks?
6. What bend deduction or K factor do you use for each grade and thickness? The flat patterns use K 0.47.
7. Surface before powder coating: is the 2.0 mm hot-rolled sheet pickled (and oiled) or non-pickled with mill scale, and how do you prepare it for the powder coat? Which thickness tolerance does your 2.0 mm sheet have?

## 10. Sources (all read on 20 Dec 2026)

HTML pages were read through the fetch tool of the session, which returns the content of the page as extracted by a helper model. The two PDF catalogues (S6, S7) were read by me directly as text (pdftotext). A value marked "one source" or "one maker" rests on a single page.

| Key | Maker and document | URL | Part used |
|---|---|---|---|
| S1 | ArcelorMittal Europe Flat Products, Industry catalogue, sheet A30 "Structural steels" (hot-rolled, EN 10025-2:2004), last update 2026-02-03 | https://industry.arcelormittal.com/catalogue/A30/EN | tables "Mechanical properties", "Dimensions" (mill finish, pickled), "Brand correspondence" (read twice), "Chemical composition", list of options |
| S2 | thyssenkrupp Steel, product page "Structural steel" (hot strip) | https://www.thyssenkrupp-steel.com/en/products/hot-strip/structural-steel/structural-steel.html | table of thickness and width, sentence on the surface |
| S3 | Tata Steel, product page "Hot-rolled structural steel coil and sheet products" | https://products.tatasteelnederland.com/products/engineering/hot-rolled/structural-steel | section S235JR/J0/J2: table of mechanical properties (EN 10025-2:2004), dimension tables non-pickled and pickled, surface table, text on cold forming |
| S4 | Salzgitter Flachstahl, page "Non-alloy structural steels" (hot-rolled) | https://www.salzgitter-flachstahl.de/en/products/hot-rolled-products/steel-grades/non-alloy-structural-steels.html | property tables of S235JR, sentences on cold forming and on certificates |
| S5 | SSAB, product page "SSAB Domex 240YP" (meets S235JRC, S235J0C or S235J2C of EN 10025-2) | https://www.ssab.com/en/brands-and-products/ssab-domex/product-offer/240yp | table of mechanical properties with the smallest inner bending radius, thickness range, surface |
| S6 | JFE Steel, catalogue "Hot Rolled Steel Sheet", Cat.No.B1E-001-08, 36 pages | https://www.jfe-steel.co.jp/en/products/sheets/catalog/b1e-001.pdf | printed page 1 (PDF 3) size range; printed 16 and 18 (PDF 18 and 20) size charts; printed 24 (PDF 26) JIS G 3131-2018; printed 25 (PDF 27) JIS G 3101-2020 |
| S7 | JFE Steel, catalogue "Cold Rolled Steel Sheet", Cat.No.B1E-002-05, 32 pages | https://www.jfe-steel.co.jp/en/products/sheets/catalog/b1e-002.pdf | printed 1 (PDF 3) size range 0.14 to 3.2 mm; printed 4 and 5 (PDF 6 and 7) standards; printed 8 (PDF 10) JFE-C; printed 10 (PDF 12) JFE-CA; printed 27 and 28 (PDF 29 and 30) JIS G 3141 (2002) Tables 1 and 4 |
| S8 | ArcelorMittal, Industry catalogue, sheet B10 "Steels for cold forming" (EN 10130:2006), last update 2026-08-11 | https://industry.arcelormittal.com/catalogue/B10/EN | tables "Mechanical properties", "Dimensions", "Brand correspondence", text "Properties" |
| S9 | Tata Steel, product page cold-rolled "Steel for forming" (EN 10130:2006) | https://products.tatasteelnederland.com/products/engineering/cold-rolled/forming | DC01: property table with footnotes 1, 2, 6; dimension table |
| S10 | ArcelorMittal, Industry catalogue, sheet B20 "HSLA - High Strength Low Alloy steels" (EN 10268:2006+A1:2013), last update 2026-02-03 | https://industry.arcelormittal.com/catalogue/B20/EN | table "Mechanical properties" (both directions, bending ratio), table "Dimensions" |
| S11 | Tata Steel, product page cold-rolled "High-strength steel" (EN 10268:2006+A1:2013) | https://products.tatasteelnederland.com/products/engineering/cold-rolled/high-strength-steel | HC260LA: property table, dimension table 0.40 to 3.00 mm |
| S12 | SSAB, product page "SSAB Domex 260LA" (meets HC260LA of EN 10268) | https://www.ssab.com/en/brands-and-products/ssab-domex/product-offer/260la | properties, bending radius, thickness range |
| S13 | ArcelorMittal, Industry catalogue, sheet B30 "Structural steels" (cold-rolled maker grades HC180, HC200, HC220) | https://industry.arcelormittal.com/catalogue/B30/EN | table "Mechanical properties" |
| S14 | ArcelorMittal, Industry catalogue, sheet E20 "Hot dip galvanised steels" (EN 10346) | https://industry.arcelormittal.com/catalogue/E20/EN | structural steels S220GD to S350GD: properties, thickness |
| S15 | ArcelorMittal, Industry catalogue, sheet H30 "Structural steels" (plates) | https://industry.arcelormittal.com/catalogue/H30/EN | table "Brand correspondence", row S235JR |
| S16 | Wikipedia (German edition), article "EN 10204", citing DIN EN 10204:2005-01 | https://de.wikipedia.org/wiki/EN_10204 | table of the document types 2.1, 2.2, 3.1, 3.2 |
| S17 | Wikipedia (English edition), article "Mill test report", citing BS EN 10204:2004 | https://en.wikipedia.org/wiki/Mill_test_report | description of type 3.1 and 3.2 |

Web requests: 45 fetch calls in total. 2 PDF files were fetched (S6 and S7, 2.0 and 1.8 MB; the application kept one copy of each in its tool-results folder on drive C:, about 3.9 MB together; I did not write them and did not delete them). 12 calls gave no content: 10 returned an error (among them 2 further PDF addresses, which left no copy) and 2 returned a redirect to another host, which was then fetched by hand. One request to a public search page was refused by the permission system of the session and was not made; every address was therefore taken from a maker's own navigation or typed from the known structure of a maker's site. No paid tool was used. No request contained a name, a company, the project or a part number of this project; only grade names and standard numbers.

## 11. Not read, not established

1. The texts of EN 10025-2, EN 10268, EN 10130, EN 10346, JIS G 3101, JIS G 3135, JIS G 3141 and EN 10204 themselves. All values are from maker documents that print them.
2. The flanging table of EN 10025-2 (smallest recommended inside bend radius per thickness for the grades with suffix C): no page reached prints it. The only bend radius read for S235JRC is the value of one maker's product (S5).
3. JIS G 3135: grade names and values (yield point, tensile strength, bend test, thickness range). Only the maker's own series JFE-CA was read.
4. Stock lists of stockholders, in Europe and in Asia: three stockholder sites were tried and gave no product data (one refused the request, one redirected to a page without products, one shop was not available). "Normal stock grade" therefore rests on the production ranges of five makers.
5. Whether a 3.1 certificate is the normal document for HC260LA, S235JR and SS400 coil: no maker page read names the type.
6. Thickness tolerances of the hot-rolled and of the cold-rolled sheet (the standards EN 10051:2010 and EN 10131:2006 are named on S3 and S11; values not read).
7. Producible sizes of one maker (S4): given as graphs only.
8. K factor or bend deduction for any grade; behaviour of HC260LA in a closed hem.
9. Density of the new grades: not in any document read. The present entry of partdata.json (7.85e-06 kg/mm3, source sheet24.py (project record)) is not touched by this file.

## 12. Open points for the system architect

1. Cold forming option at 2.0 mm. Two makers guarantee cold forming of S235JR only when it is ordered (designation S235JRC). All 2.0 mm steel parts but OAMR2-LDR-04 are bent, three of them at 0.75 x t. Proposal: keep the owner's wording on the drawings and add to the RFQ and to the reply the sentence "S235JR is to be ordered with suitability for cold forming (S235JRC)". Ruling needed: system architect. Owner of the text: sheet metal process engineer.
2. SS400 and the 1.5 mm radius. The bend test of JIS G 3101 is made at 1.5 x t (3.0 mm at 2.0 mm). Whether SS400 takes a 90 degree bend at 1.5 mm on 2.0 mm sheet is not shown by any document read. No geometry is changed; question 4 goes to the fabricator. Owner: system architect (reply), the fabricator (answer).
3. Closed in issue 2 by owner decision A5 (approved by the owner of the design, 21 Dec 2026): if the fabricator cannot supply S235JR or SS400 at 2.0 mm, HC260LA (EN 10268) with a 3.1 inspection certificate is used. It is made from 0.40 to 3.00 mm (S11, S12) and has 260 / 240 MPa, above the 235 MPa of the calculations.
4. JIS counterpart of HC260LA: not named (section 5.3). If a named JIS grade is wanted on the drawing, JIS G 3135 has to be read first or the fabricator has to name the grade with its certified yield point. Owner: system architect.
5. The design rule "sheet DC01 or SPCC 1.0 / 1.2 / 2.0" of the common brief and the material entry "DC01" of partdata.json (project record) are replaced by this decision for the grade; the thicknesses stay. Two material entries are needed (one for 2.0 mm, one for 1.0 and 1.2 mm), chosen by the thickness of the part. Owner: sheet metal process engineer (partdata.json, drawings, RFQ, sheet metal list), technical writer (BOM, reply xlsx, change list).
6. SS330 must not be accepted in place of SS400 (section 7).
7. The yield of HC260LA is 260 MPa on the transverse test piece and 240 MPa in rolling direction (one maker's table). The csv prints 260 as the guaranteed value of the grade; a calculation uses 235 MPa for every sheet steel part.

## 13. What I did not do

- I edited no file of another role and no pipeline file, ran no pipeline phase, changed no geometry.
- I ran no strength calculation; section 6.1 is a comparison of yield values against the value used in the released notes.
- I did not check the drawings, the RFQ, the BOM or the reply for the new text: they are written by their owners from this file and the two csv files.
- Scratch folder steel (project record) (text of the two catalogues and small scripts): deleted on 20 Dec 2026 at 21:13. The generator of the two csv files was a scratch script and is not kept; the csv files are the record.

## 14. Issue 2 (21 Dec 2026): owner decision A5 on the 2.0 mm sheet

Order of the system architect. Owner decision A5 for package rev 4.6 issue 2, final: if the fabricator cannot supply S235JR or SS400 for the 2.0 mm sheet, HC260LA (EN 10268, 3.1 certificate) is approved, and the reply to the material questions says so.

What changed in this paper:

- Section 1: order of preference for the 2.0 mm sheet (S235JR, SS400, then HC260LA to EN 10268 with a 3.1 inspection certificate), approved by the owner of the design, 21 Dec 2026; the line on the design yield names the value and its grade; the lowest tensile strength is named.
- Section 4: the consequence sentence names the third choice.
- Section 5.4, new: values of HC260LA for the use at 2.0 mm, each with its source.
- Section 6.1: the 2.0 mm row and the paragraph on the arch note; section 6.2: one row for HC260LA at 2.0 mm.
- Section 12, point 3: closed. No sentence of the paper leaves HC260LA at 2.0 mm as a question for the owner.
- sheet_steel_grade_parts.csv: the column order_note of the nine 2.0 mm steel rows names the third choice (9 cells; no other cell, no column).
- Changed by ruling of the system architect of 21 Dec 2026 09:46 (his words): the line "Package statement:" names the third choice for the 2.0 mm parts and the order of preference, and question 1 of section 9 has one closing sentence on the third choice. Questions 2 to 7 are word for word as in issue 1.

What did not change, and why:

- sheet_steel_grade.csv: no cell. The material line of the 2.0 mm drawings stays "S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required", because the decision puts the approval of HC260LA into the reply and not on the drawings; the cell guaranteed_min_yield_MPa of 2.0 mm stays 235, the lowest value of the three grades.

Yield value for the calculations (one line for the structural engineer and the system architect):

Lowest guaranteed yield of the grades allowed for the 2.0 mm sheet: 235 MPa, from S235JR (EN 10025-2, thickness up to 16 mm; sources S1, S3, S4); SS400 has 245 MPa (S6) and HC260LA has 260 MPa transverse and 240 MPa in rolling direction (S10, S11, S12), so HC260LA is not the lowest and a calculation made with 235 MPa covers all three grades.

Tensile strength, for completeness: here HC260LA is the lowest of the three (350 MPa transverse, S10, S11, S12; 340 MPa in rolling direction, S10, one maker), against 360 MPa of S235JR and 400 MPa of SS400. The six notes of calc (project record) use no tensile strength (searched on 21 Dec 2026; 13_Calculations/ARCH-01_calculation_issue2.md line 98 says that only the yield value is used), so no result changes.

Sources of the HC260LA values: every value has a source (section 5.4). The values in rolling direction (240 MPa yield, 340 MPa tensile strength) rest on one maker's table (S10). All were read on 20 Dec 2026; no page was read again on 21 Dec 2026. The text of EN 10268 itself was not read.

Sentence for the reply to the material questions and for the cover letter of the request set (37 words, one line):

Reply sentence: For the 2.0 mm sheet steel parts, HC260LA (EN 10268) with an EN 10204 3.1 inspection certificate is approved if neither S235JR (EN 10025-2) nor SS400 (JIS G3101) can be supplied; order of preference: S235JR, SS400, HC260LA.

Open after issue 2:

1. HC260LA at 2.0 mm is cold-rolled sheet. Its thickness tolerance and surface against hot-rolled sheet were not read (section 11, item 6). Whether the mill gives a 3.1 certificate for it is question 3.
2. Points 1, 2 and 4 of section 12 are unchanged.

The two points of 09:39 on the package statement and on question 1 are closed by the ruling of 09:46 named above.

Scratch folder materials (project record): deleted on 21 Dec 2026 at the end of this order.

## 15. Issue 3 (22 Dec 2026): closing clause of the package statement

Order of the system architect of 22 Dec 2026 (finding S3-01 of the independent sheet checker; ruling: fifth addendum to K46-48, item 4, extended by the order).

- Until issue 2 the last sentence of the line "Package statement:" closed with a clause on every part of the package as a whole. In package issue 3 the cover OAMR2-COV-01 is revision R9 with a longer lift cut-out, so that clause, read on its own, was no longer true.
- The last sentence now reads, word for word as ordered: "An EN 10204 3.1 certificate is required for every sheet, and the choice of the steel grade changes neither the thickness nor the geometry of any part." It says what the steel decision does, and that holds: no part changed its thickness or its geometry because of the grade.
- Nothing else of the statement changed: grades, order of preference, yield figures and certificate are as in issue 2. No other sentence of the paper quoted the closing clause, so no other section changed. Both csv tables are untouched.
- The change of OAMR2-COV-01 is not a subject of this paper. Its feature record of 22 Dec 2026 shows revision R9, thickness 1.0 mm, material HC260LA: thickness and material line are as in issue 2. The column rev_in_record of sheet_steel_grade_parts.csv holds the revisions of 20 Dec 2026 and is not updated.

Scratch folder materials (project record): deleted on 22 Dec 2026 at the end of this order.

Signed: MATERIALS ENGINEER (SHEET STEEL), 2026-12-22 20:39

## 16. Issue 4 (23 Dec 2026): alternatives for the 1.0 mm and 1.2 mm sheet (JIS G3135 SPFC390 and SPFC440, JIS G3141 SPCC)

Order of the system architect of 23 Dec 2026. Item A8 of the design brief for package rev 4.6 issue 4 (decision K46-49): if the fabricator cannot get HC260LA (EN 10268) with an EN 10204 3.1 certificate, three alternatives are checked with the minimum properties that their standards specify: JIS G3135 SPFC390, JIS G3135 SPFC440 and JIS G3141 SPCC. Order changes nothing for the 2.0 mm parts and the arch (grades, yield values, material line); what package rev 4.6 issue 4 adds to the drawings of the 2.0 mm parts is in section 16.11. The line signed "2026-12-22 20:39" above closes the text of issue 3.

### 16.1 Result

| Grade | Standard | Specified minimum yield | Strength, against the design yield 235 MPa | Bending of the 11 parts | Result |
|---|---|---|---|---|---|
| HC260LA | EN 10268 | 260 MPa transverse, 240 MPa in rolling direction | PASS, margin 25 MPa transverse, 5 MPa in rolling direction | PASS | accepted (as in issues 1 to 3) |
| SPFC390 | JIS G3135 | 235 N/mm2, transverse test piece | PASS, margin 0 MPa | PASS | accepted |
| SPFC440 | JIS G3135 | 265 N/mm2, transverse test piece | PASS, margin 30 MPa | PASS | accepted |
| SPCC, and SPCC with guaranteed tensile test (SPCCT) | JIS G3141 | none | FAIL: no value to compare | PASS against the bend test of the standard, if the test is agreed | not accepted |

- JIS G3141 specifies no minimum yield for SPCC, and none for SPCCT: it cannot be used for a strength-checked part. SPCC is not accepted for any of the 11 parts (reasons in section 16.4).
- The steel grade is not critical for the 11 parts of 1.0 mm and 1.2 mm. None of them has a released strength calculation, so none of them needs more than 235 MPa, which is the lowest guaranteed yield of the three accepted grades (SPFC390) and the design yield of the package.
- No order of preference is set among the three accepted grades. SPFC440 and HC260LA have a margin on the design yield; SPFC390 meets it with no margin.
- No part changes its thickness or its geometry.

### 16.2 Sources read on 23 Dec 2026 (the keys continue section 10)

| Key | Maker and document | URL | Part used |
|---|---|---|---|
| S18 | China Steel Corporation, product manual of the cold-rolled products "Cold Rolled Steel" (file spec_cr_e_2025.pdf, 36 PDF pages, file created 5 Aug 2025); it is the link "Specification" on the maker's page "Cold-rolled Products", https://www.csc.com.tw/csc_e/pd/mlg/mlg_p4.html | https://www.csc.com.tw/csc/pd/doc/spec_cr_e_2025.pdf | section 6.1.1 (1) "JIS G3141:2021 SPCC/SPCD/SPCE/SPCF/SPCG", printed page 13 (PDF page 10): table, note 2, remarks 2 and 3; section 6.1.2 (1) "JIS G3135:2018", printed page 17 (PDF page 14): table; section 6.1.2 (8), the maker's own grades CF370R, CF390R, CF440R, printed page 20 (PDF page 17) |
| S19 | Kobe Steel, catalogue "Cold Rolled Steel Sheets" (file reien_en_220506.pdf, 11 PDF pages, each PDF page a spread of two printed pages, print code 2022050000PR-F); linked on the maker's page https://www.kobelco.co.jp/english/products/sheet/ | https://www.kobelco.co.jp/english/products/steel-aluminum/sheet/pdf/reien_en_220506.pdf | table "Cold-rolled steel sheets" with the column "JIS Standards" (SPCC to SPCG), PDF page 5 (printed pages 6 and 7); table "Cold-rolled high-tensile strength steel sheets for processing" with the column "JIS Standards (JIS G 3135)" and remarks 3 and 4, PDF page 6 (printed pages 8 and 9) |

How they were read: both are PDF files. The fetch tool of the session returned no text for them, so the copy that the application keeps of each fetched file was read by me directly as text (pdftotext with the layout option), as on 20 Dec 2026 for S6 and S7. The page numbers come from that text (page breaks of the PDF, printed page number at the foot of the page). S18 states at the foot of its pages that the contents of the catalogue are for reference only and that customers are to consult the specifications published by the corresponding associations. The texts of JIS G 3135 and JIS G 3141 themselves were not read. S7 (read on 20 Dec 2026) is used again for JIS G 3141 in its edition of 2002.

### 16.3 Minimum properties that the standards specify, at 1.0 mm and 1.2 mm

Both thicknesses fall into the same thickness column of each table: "1.0 <= t <= 2.3" mm in the table of JIS G3135 (S18; "1.0 or more, but no more than 2.3" in S19) and "1.00 <= t < 1.60" mm in the table of JIS G3141 (S18).

| Property | SPFC390 (JIS G3135) | SPFC440 (JIS G3135) | SPCC (JIS G3141) | SPCCT (JIS G3141) | Source and place |
|---|---|---|---|---|---|
| Edition of the standard that the document reproduces | 2018 (S18); not printed (S19) | 2018 (S18); not printed (S19) | 2021 (S18); 2002 (S7); not printed (S19) | 2021 (S18); 2002 (S7) | heads of the tables |
| Yield point or proof stress, minimum | 235 N/mm2 | 265 N/mm2 | none | none | JIS G3135: S18 printed page 17, column "Yield Proof Stress (N/mm2)"; S19 PDF page 6, column "Yield point or 0.2% Yield strength (minimum)". JIS G3141: the table of S18 (printed page 13) has no row for a minimum yield; its only yield row is "Yield Point N/mm2 (max.)", and there the cells of SPCC and SPCCT are "-". S7 printed pages 27 and 28: no yield point in the table. S19 PDF page 5: the table has no yield column |
| Tensile strength, minimum | 390 N/mm2 | 440 N/mm2 | none: the cell is "-" (S18, S19); 270 N/mm2 in parentheses, applies only when SPCCT is ordered (S7) | 270 N/mm2 | same places; S18 row "Tensile Strength N/mm2 (min.)" |
| Elongation, minimum, at 1.0 mm and 1.2 mm | 31 percent | 27 percent | none: the cell is "-" | 37 percent | S18 and S19, same tables. For 0.6 mm up to but not including 1.0 mm the table of JIS G3135 gives 30 and 26 percent |
| Tensile test piece | JIS No. 5, perpendicular to the rolling direction | JIS No. 5, perpendicular to the rolling direction | no tensile test | No. 5, rolling direction | S18; S19 remark 3 |
| Bend test | 180 degrees, inside radius: flat on itself; test piece JIS No. 3, perpendicular to the rolling direction | the same | 180 degrees, flat on itself; test piece No. 3, rolling direction; the test may be omitted and can be specified by agreement | the same as SPCC | JIS G3135: S18 printed page 17 ("Flat on itself"), S19 PDF page 6 ("Adhesion", remark 4). JIS G3141: S18 printed page 13, remark 3 |
| Upper limit of the yield | none printed | none printed | none | none | S18: an informative upper limit in brackets stands only for SPCD to SPCG (240 to 190 N/mm2, remark 2) |

- SPCCT is the designation of the standard for "SPCC that guarantees tensile strength and elongation" (S18, note 2 of the table; S7: the values in parentheses apply only when SPCCT is ordered, section 5.1). It guarantees a tensile strength and an elongation, not a yield.
- A maker's reference value for a grade equivalent to SPCC is 125 N/mm2, printed in parentheses (S7 printed page 8, section 5.1): a reference value, not a guaranteed one, and below the 235 MPa of the design.
- The values of the two makers for SPFC390 and SPFC440 agree in every cell (yield, tensile strength, both elongation columns). The inside radius of the bend test is printed "Flat on itself" in S18 and "Adhesion" in S19; I read both as the same, the test piece folded flat on itself.
- A maker grade of the same strength class is not the grade of the standard. Read: 225 N/mm2 minimum yield for the 390 class of two makers (JFE-CA390, S7 printed page 10; KBCF390R "for drawing", which has no JIS grade in its row, S19 PDF page 6) and 255 N/mm2 for the 440 class of one maker (CF440R, S18 printed page 20). The JIS grade has to be ordered and certified under its own designation (question 2 of section 16.8).
- HC260LA for comparison (section 5.4): 260 MPa transverse and 240 MPa in rolling direction, tensile strength 350 to 430 MPa transverse, elongation 26 percent on a gauge length of 80 mm. The elongation values of the two standards are measured on different test pieces and are not comparable one to one.

### 16.4 Strength check (the comparison of section 6.1, for the 11 parts)

Yield actually used per part: sheet_parts_yield_used.csv (project record) of the structural engineer (file of 22 Dec 2026 20:54, read on 23 Dec 2026). Its rows with a yield value are all rows of 2.0 mm parts: 140 MPa in six rows (calculations released before the material decision) and 235 MPa in the two rows of the arch. Its last row names the 11 parts of 1.0 mm and 1.2 mm (with four 2.0 mm parts) under "no calculation on record": "no released calculation names a yield value for these parts".

My own search on 23 Dec 2026: 19 calculation papers (13 of the 14 papers of 13_Calculations of the working package, that is all but the copy of this paper, and the 6 notes of calc (project record)) for a line that names one of the 11 parts together with a stress, a yield, a utilisation or a safety factor. One figure was found: the leg of ZB-01 (1.2 x 58.5 mm) carries 40.1 MPa at 3 g, given as information in the independent check of the structural record of package rev 4.5 issue 3 (13_Calculations/Independent_check_of_the_calculations_issue3.md, line 155; 0.43 against 140 / 1.5 = 93.3 MPa; "ZB-01 is not otherwise calculated"). With 235 / 1.5 = 156.7 MPa the figure is 0.26. Nothing else: the csv of the structural engineer is confirmed.

Correction to section 6.1 (text of issues 1 to 3): its table lists OAMR2-WHB-03, TW-01, TW-02, ELB-01 and ZB-01 as "parts named in a released calculation". They are named there, but they are not strength-checked: calculation WHB-01 issue 7 says in line 125 that the other brackets are not calculated, and Calculations_rev24.md gives for them masses and a deflection of the deck edge of ELB-01 (a stiffness result, which does not depend on the yield). The result of section 6.1 does not change.

Criterion: the design yield of the package for every sheet steel part, 235 MPa (section 1), which is also the limit of ruling K46-16 ("the certified minimum yield point is 235 MPa or more at every thickness"). Margin = specified minimum yield of the grade minus 235 MPa.

| Part | Rev in the feature record | Thickness | Yield used in a released calculation | HC260LA | SPFC390 | SPFC440 | SPCC |
|---|---|---|---|---|---|---|---|
| OAMR2-COV-01 | R9 | 1.0 mm | none | PASS, +25 MPa transverse, +5 MPa rolling direction | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| MMP.01.00.00.002 | E | 1.0 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| MMP.00.00.00.003 | F | 1.0 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| MMP.05.00.00.001 | E | 1.2 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| MMP.05.00.00.002 | E | 1.2 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| OAMR2-WHB-03 | R12 | 1.2 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| TW-02 | K | 1.2 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| TW-01 | J | 1.2 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| ELB-01 | R | 1.2 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| ZB-01 | K | 1.2 mm | none (information figure 40.1 MPa, see above) | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |
| QB-01 | B | 1.2 mm | none | PASS, +25 / +5 MPa | PASS, 0 MPa | PASS, +30 MPa | FAIL, no specified yield |

Is the steel grade critical for these 11 parts? No. No part of the 11 has a released calculation that uses a yield value, so no part needs more than the lowest guaranteed yield of the accepted grades, 235 MPa. All three accepted grades are also above the 140 MPa that the calculations released before the material decision used. A stiffness or deflection result does not depend on the grade. The mass of no part changes (steel in every case; the density entry of the part data is not touched).

Why SPCC is not accepted although the 11 parts have no released strength calculation:

- The owner decision of 20 Dec 2026 asks for a cold-rolled grade with a guaranteed minimum yield, and the package gives every sheet steel part the design yield 235 MPa; ruling K46-16 prints the limit of 235 MPa for every thickness in the request set. SPCC has no value that could be certified against it: for SPCC the standard asks for no tensile test at all, for SPCCT it asks for tensile strength and elongation only. A 3.1 certificate of SPCC would therefore show no yield requirement of the standard.
- Five of the eight 1.2 mm parts are load-bearing parts by the common brief of the team (ELB-01, TW-01, the two corner supports MMP.05.00.00.001 and MMP.05.00.00.002, and OAMR2-WHB-03 as one of the parts WHB-0x). A later strength check of one of them needs a guaranteed yield.

Limits of this check, stated plainly:

- SPFC390 has no margin on the design yield (235 against 235 MPa).
- The yield of JIS G3135 is specified on the transverse test piece. For the rolling direction the tables of S18 and S19 give no value: not read. For HC260LA one maker gives 240 MPa in rolling direction against 260 MPa transverse (S10). If a later calculation of a 1.0 mm or 1.2 mm part needs 235 MPa in the rolling direction, SPFC390 is not covered by a specified value. No such calculation exists today.
- No calculation was run by me; this is a comparison of specified values, as in section 6.1.

### 16.5 Bending check (the comparison of section 6.2, for the 11 parts)

Bends: feature records features (project record)/<part number>.json of 22 Dec 2026 (20:49 to 20:50), read on 23 Dec 2026. The 11 parts have 67 bends: 20 bends with inside radius 1.2 mm on the 1.0 mm sheet (34 to 132.4 degrees), 42 bends with inside radius 1.5 mm on the 1.2 mm sheet (45 and 90 degrees), and 5 closed hems (180 degrees, inside radius 0.05 mm) on the 1.0 mm sheet. They are the bends of 20 Dec 2026 (section 2); the cover R9 has the bends of R7. No body was loaded.

| Part | Rev | Bends in the record | Smallest inside radius | HC260LA: allowed 0.0 x t at 90 degrees (S12, one maker) | SPFC390 and SPFC440: bend test 180 degrees, flat on itself (S18, S19) |
|---|---|---|---|---|---|
| OAMR2-COV-01 | R9 | 5 x 90 and 2 x 41.9 degrees; 2 closed hems | 1.2 mm = 1.20 x t | PASS, margin 1.2 mm; hems: not named in a document | PASS, margin 1.2 mm; hems: equal to the test, no margin |
| MMP.01.00.00.002 | E | 2 x 124, 1 x 132.4 and 2 x 34 degrees; 3 closed hems | 1.2 mm = 1.20 x t | PASS for the bends up to 90 degrees, margin 1.2 mm; 3 bends above 90 degrees and the hems: not named in a document | PASS, margin 1.2 mm, also for the bends above 90 degrees; hems: equal to the test, no margin |
| MMP.00.00.00.003 | F | 4 x 90 and 4 x 45 degrees | 1.2 mm = 1.20 x t | PASS, margin 1.2 mm | PASS, margin 1.2 mm |
| MMP.05.00.00.001 | E | 4 x 90 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |
| MMP.05.00.00.002 | E | 4 x 90 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |
| OAMR2-WHB-03 | R12 | 2 x 90 and 4 x 45 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |
| TW-02 | K | 6 x 90 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |
| TW-01 | J | 6 x 90 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |
| ELB-01 | R | 8 x 90 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |
| ZB-01 | K | 7 x 90 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |
| QB-01 | B | 1 x 90 degrees | 1.5 mm = 1.25 x t | PASS, margin 1.5 mm | PASS, margin 1.5 mm |

- Margin = inside radius of the part minus the smallest inside radius that the document allows (0 for all three grades).
- SPCC (not accepted for strength): the bend test of JIS G3141 is the same, 180 degrees and flat on itself, but it may be omitted unless it is agreed (S18, remark 3).
- The bend test of a standard is an acceptance test on a prepared test piece, not a forming limit of a laser-cut part. Here every bend of the parts is milder than the test (larger radius, smaller angle), and the closed hems are equal to it. The 5 closed hems and the 3 bends above 90 degrees stay "to confirm by the fabricator on the first piece" (question 5 of section 9), for every grade.
- K factor: no document read gives a K factor or a bend deduction for SPFC390 or SPFC440: not read. Question 6 of section 9 stands. The flat patterns are not changed.
- The cell min_inside_bend_radius_mm of sheet_steel_grade.csv stays 0.0 for 1.0 mm and 1.2 mm: it holds for each of the three accepted grades.

### 16.6 Line for the drawings and package statement (proposal; the system architect confirms both)

Line for the material note of the drawings of the 1.0 mm and 1.2 mm parts, 131 characters, in the column grade_to_print of sheet_steel_grade.csv (rows 1.0 and 1.2) and in the column material_line_to_print of sheet_steel_grade_parts.csv (11 rows):

Line of issue 4: HC260LA (EN 10268), SPFC390 or SPFC440 (JIS G3135), choice among these three grades not critical, EN 10204 3.1 certificate required

Line of issues 1 to 3: HC260LA (EN 10268), EN 10204 3.1 certificate required

Why this form: the line starts with HC260LA, so the key of the material entry of the part data, its short name and its standard stay as they are (the tools take them from the first word and the first bracket of the line) and the table by thickness does not change; it has commas only, because the package papers join the lines of the thicknesses with semicolons; "these three grades" ties the words "not critical" to the named grades, so that the line cannot be read as "any steel".

The line "Package statement:" at the head of this paper carries the statement of issue 4. Changed against issue 3 is only the part on the 1.0 mm and 1.2 mm sheet: two clauses are added behind "because S235JR is not produced below about 1.5 mm" (the two accepted alternatives with their yield and the words on the choice; SPCC not accepted, with the reason). The part on the 2.0 mm sheet and the last sentence are word for word those of issue 3.

Statement of issue 3 (history): Steel parts of 2.0 mm thickness are S235JR (EN 10025-2) or SS400 (JIS G3101); if neither can be supplied, HC260LA (EN 10268) is approved for them, in the order of preference S235JR, SS400, HC260LA; steel parts of 1.0 mm and 1.2 mm thickness are cold-rolled HC260LA (EN 10268) with a guaranteed minimum yield of 260 MPa transverse and 240 MPa in the rolling direction, because S235JR is not produced below about 1.5 mm. An EN 10204 3.1 certificate is required for every sheet, and the choice of the steel grade changes neither the thickness nor the geometry of any part.

Rows of the table of section 1 as they stood in issue 3 (history), for 1.2 mm (8 parts) and for 1.0 mm (3 parts) alike: grade to print "HC260LA (EN 10268), cold-rolled"; guaranteed minimum yield "260 MPa transverse, 240 MPa in rolling direction"; sources S10, S11, S12.

The reader of the release tooling (steel46.py (project record)) was run on 23 Dec 2026 after the change: it reads the three lines of the table and the statement and gives no warning.

What follows for the files of other roles (information; none of it done by me):

- The drawing note of the 11 parts changes, so the request set has to be issued again (issue 14, as the addendum to the brief expects).
- Part data (partdata.json (project record), sheet metal process engineer): at the next run of partdata_sheet_rev46.py (project record) the entry HC260LA gets the new line as its text and 235 as its minimum yield cell (before 260); the key HC260LA and the table by thickness stay.
- The drawing generator prints the material line in the title block (sheet24.py (project record)). The line has 131 characters, before 53: whether it fits is for the sheet metal process engineer to check on the drawings.
- The package copy of this paper (13_Calculations/Sheet_steel_grade_rev4.6.md) is made again by its owner.

### 16.7 What changed in the files

- 13_Calculations/Sheet_steel_grade_rev4.6.md: the paragraph on the issue, the description of the tables, the line "Package statement:", the rule of the run, section 1 (two rows of the table, the paragraph under it, one sentence on the design yield, the line for the 1.0 mm and 1.2 mm parts, the closing lines) and this section. Sections 2 to 15 are untouched.
- sheet_steel_grade.csv (project record): rows 1.0 and 1.2: grade_to_print (the line of issue 4), guaranteed_min_yield_MPa (235, before 260), source_url and source_place (S18, the source of the value 235); min_inside_bend_radius_mm unchanged (0.0). Three new columns behind the seven old ones, filled in all three rows: accepted_alternatives, alternatives_source, not_accepted. The seven old cells of the row 2.0 are unchanged.
- sheet_steel_grade_parts.csv (project record): in each of the 11 rows of 1.0 mm and 1.2 mm ten cells are new (accepted_equivalent, equivalent_standard, guaranteed_min_yield_MPa, tensile_MPa, material_line_to_print, order_note, strength_check, bend_guidance, bend_check, value_sources): 110 cells. The other 21 columns of these rows and the 10 other rows are unchanged (asserted by the script that wrote the file). The column rev_in_record still holds the revisions of 20 Dec 2026; the revisions of the feature records of 22 Dec 2026 are in the tables of sections 16.4 and 16.5 and in the cell bend_check.
- Backups of the state of issue 3: sheet_steel_grade.md.before_i4 (project record), sheet_steel_grade.csv.before_i4, sheet_steel_grade_parts.csv.before_i4.
- Both csv files keep their form: UTF-8 without byte order mark, CRLF, ASCII only.

### 16.8 Questions for the fabricator that follow (three)

1. Which of the three grades do you supply for the 1.0 mm and 1.2 mm parts: HC260LA (EN 10268), SPFC390 (JIS G3135) or SPFC440 (JIS G3135)? Name the mill. Does the mill issue an inspection certificate 3.1 to EN 10204 for that coil (heat or coil number, chemical analysis, yield point, tensile strength, elongation of the delivered material)? If it issues an inspection document to another standard, name the standard and the type of the document.
2. Is the sheet ordered and certified under the designation of the standard itself (JIS G3135 SPFC390 or SPFC440) and not as a mill's own grade of the 390 or 440 class? A mill grade is accepted only with a certified yield point of 235 MPa or more.
3. If you can supply none of the three grades with such a certificate: which cold-rolled grade with a specified minimum yield point of 235 MPa or more can you supply at 1.0 mm and 1.2 mm? SPCC (JIS G3141) is not accepted, because its standard specifies no minimum yield point.

Section 9 is not changed (text of issue 3; the request set reads exactly seven questions from it). Its questions 1, 2 and 5 name HC260LA alone for the thin sheet. If the request set prints that block again, the system architect rules whether these three are replaced; wording ready for that, the other four unchanged:

- Question 1: Which of the named grades do you hold or can you buy at each thickness: 2.0 mm S235JR (EN 10025-2) or SS400 (JIS G3101); 1.0 mm and 1.2 mm HC260LA (EN 10268), SPFC390 or SPFC440 (JIS G3135)? Name the grade, the standard and the mill for each thickness. The sheet thickness of the drawings does not change. If neither grade can be supplied in 2.0 mm, HC260LA (EN 10268) with a 3.1 certificate is approved; please say which grade you quote.
- Question 2: If you can supply none of the three named grades at 1.0 mm and 1.2 mm: which cold-rolled grade do you offer, and what is its specified minimum yield point at that thickness? It must be 235 MPa or more. SPCC (JIS G3141) is not accepted, because its standard specifies no minimum yield point.
- Question 5: 1.0 mm parts: can the closed hems of OAMR2-COV-01 and MMP.01.00.00.002 and the bends above 90 degrees be made in the grade you supply without cracks?

### 16.9 Sentences of sections 2 to 15 that issue 4 supersedes

- Section 5.2, last row of the table ("JIS G 3135 grades: not read"), section 11 item 3 and section 12 point 4: the table of JIS G3135 is now read in two maker documents (S18, S19); SPFC390 and SPFC440 are named. The text of the standard itself is still not read (section 11 item 1 stands).
- Section 5.3, second bullet ("No JIS grade is named on the line"): two JIS grades are named on the line.
- Section 5.1: its result on SPCC stands and is confirmed with the edition of 2021 (S18).
- Section 6.1, table, rows 1.0 mm and 1.2 mm: extended and corrected by section 16.4. Section 6.2, rows 1.0 mm and 1.2 mm: extended by section 16.5.
- Section 9, questions 1, 2 and 5: see section 16.8.
- Section 12 point 7 and the cell of the csv: the csv now prints 235 for 1.0 mm and 1.2 mm, the lowest value of the three grades of the line.
- Section 14, the bullet on sheet_steel_grade.csv ("the decision puts the approval of HC260LA into the reply and not on the drawings") and the heading line of its sentence for the reply: since package rev 4.6 issue 4 that sentence also stands on the drawings of the nine 2.0 mm parts (section 16.11). The sentence itself is unchanged; it is read from section 14 by the tool of the sheet metal process engineer.
- Section 2 (count of parts, thicknesses, bends) and sections 3, 4, 7, 8 and 15 are not affected.

### 16.10 Not read, open points, what I did not do

Not read:

1. The texts of JIS G 3135 and JIS G 3141 themselves. All values are from two maker documents that reproduce the tables; S18 calls itself a reference.
2. A yield value of SPFC390 or SPFC440 in the rolling direction.
3. Whether a mill issues an inspection certificate 3.1 to EN 10204 for SPFC390 or SPFC440 coil, and which inspection document is usual for a JIS grade: no document read says it. Question 1 of section 16.8.
4. Which mill makes SPFC390 or SPFC440 at 1.0 mm and 1.2 mm and in which widths: the size tables of the makers were not opened.
5. K factor, bend deduction and springback of the two JIS grades.

Open points for the system architect:

1. Confirm the line of the drawings (131 characters) and the package statement of section 16.6. Both stand in the sources now (csv cells, head of this paper); the backups hold the state of issue 3.
2. Section 9, questions 1, 2 and 5: ruling whether the wording of section 16.8 replaces them in the request set of issue 14. Until then the block "Questions on the material" asks for HC260LA alone at 1.0 mm and 1.2 mm.
3. The requirement sentence of ruling K46-16 in the request set names SPCC among the examples of a grade that is not accepted without a written answer from us. It agrees with this result and needs no change.
4. SPFC390: no margin on the design yield, and no specified value for the rolling direction (section 16.4). Accepted because the limit of the package is "235 MPa or more" and no part of the 11 is calculated. If the owner wants a margin, SPFC390 is dropped from the line; that is his decision.
5. SPCC for the three 1.0 mm parts alone (cover, cover flange, side panel: no load path in any released calculation, not in the list of load-bearing parts) is a question that only the owner of the design can decide. It is not proposed here: the order asks for one line for both thicknesses, and the owner decision of 20 Dec 2026 asks for a guaranteed minimum yield.
6. Title block: the material line grows from 53 to 131 characters (section 16.6); owner: sheet metal process engineer.

What I did not do:

- I edited no file of another role and no pipeline file, ran no pipeline phase, changed no geometry and loaded no body.
- I ran no strength calculation.
- I did not look for the old line "HC260LA (EN 10268), EN 10204 3.1 certificate required" in the drawings, the request set, the BOM, the reply or the change list: they are written by their owners from the csv and from the line "Package statement:". A text typed by hand in one of those papers is not found by this note.
- Section 9 was not changed. The seven cells of the 2.0 mm row of sheet_steel_grade.csv that existed before issue 4 and the 2.0 mm rows of sheet_steel_grade_parts.csv were not changed.

Web requests of 23 Dec 2026: 25 fetch calls. 2 PDF files were fetched (S18, 7.6 MB; S19, 1.9 MB; of 4 allowed); the application kept one copy of each in its tool-results folder on drive C: (about 9.5 MB together; I did not write them and did not delete them). 8 calls returned an error (HTTP 404), among them 2 further PDF addresses, which left no copy. The other 15 calls were HTML pages of four makers, used to find the two documents; none of them printed a table of the standards. No search tool and no paid tool was used. No request contained a name, a company, the project or a part number of this project; only maker addresses, grade names and standard numbers.

Scratch folder materials (project record) (text of the two PDF files, the script that wrote the two csv files, one test script): deleted on 23 Dec 2026 at the end of this order. The script is not kept; the csv files and their backups are the record.

Signed: MATERIALS ENGINEER (SHEET STEEL), 2026-12-23 18:14 (issue 4)

### 16.11 Correction of 24 Dec 2026 (an order)

Order of the system architect of 24 Dec 2026 (finding C5 of the independent sheet metal check, i4_sheet_metal_check.md (project record)): in sheet_steel_grade.csv, row 2.0 mm, the cell accepted_alternatives said that the third choice HC260LA is "named in the package statement and not on the drawing" and closed with "Not changed in issue 4"; that was the state of issue 3. Since package rev 4.6 issue 4 the sentence of section 14 on the third choice stands at the end of the material note on sheet 1 of the drawings of the nine 2.0 mm steel parts (OAMR2-BASE-01, OAMR2-WHB-01, OAMR2-WHB-02, OAMR2-ARCH-01, OAMR2-LDR-04, MMP-FRONT-PANEL, MMP-REAR-PANEL, HSB-01, XB-01; an order; read by me in the sheet drawing index index.json (project record) of 24 Dec 2026 00:22, key material_third: nine entries with that one sentence), with the material line and the title block unchanged. The cell now says so and closes with "Grades and yield values not changed in issue 4". The same statement is corrected in this paper at five places: the paragraph on issue 4 at the head, the paragraph on the 2.0 mm sheet in section 1, the first paragraph of section 16, section 16.9 (new bullet on section 14) and the last bullet of section 16.10. Nothing else is changed: grades, yield values, the line of the drawings, the line "Package statement:", the statement on SPCC, the seven questions of section 9 and the sentence for the reply in section 14 are as they were, and sheet_steel_grade_parts.csv is untouched (its nine 2.0 mm rows name the third choice without a word on the drawings). Backups: sheet_steel_grade.csv.before_i4_05b (project record) and sheet_steel_grade.md.before_i4_05b. The package copy of this paper (13_Calculations/Sheet_steel_grade_rev4.6.md in the working package) is still the text of issue 3 of 22 Dec 2026 and is made again by its owner.

Signed: MATERIALS ENGINEER (SHEET STEEL), 2026-12-24 01:30 (issue 4, correction by an order)
