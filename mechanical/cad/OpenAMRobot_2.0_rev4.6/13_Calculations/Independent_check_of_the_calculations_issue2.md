> State in package rev 4.6 issue 7 of 28 December 2026: independent check of package rev 4.5 issue 2 (calculation WHB-01 issue 6, Q27, Q28) by a second structural engineer of the design team, kept as the record of that check and taken into the package as written. The calculation WHB-01 was issued again as issue 7 under the acceptance criterion that the owner of the design set on 20 December 2026; the check of that issue is Independent_check_of_the_calculations_issue3.md. A file name marked "project record" is a file of the design team outside this package.

> Package rev 4.6, material of the sheet steel parts: this paper is history and stays word for word. Statement of the structural engineer of the design team: where this paper names a yield of 140 MPa, it is the value of the calculations of package rev 4.5; they were made with it and are not recalculated, and they stay valid with the sheet steel of package rev 4.6 (2.0 mm: S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required; minimum yield 235 MPa or more). Table of the yield value of each calculation: sheet_parts_yield_used.csv (project record).

VERDICT: WHB-01.md CONFIRMED WITH REMARKS (FAIL of cases (a) and (b) confirmed under the owner's rule read as stress at the critical section against yield / 1.5; no fasteners-only cure can be shown). Q28.md CONFIRMED WITH REMARKS (numbers confirmed; the PASS rests on a reading of the owner's rule that the owner has to confirm, CC-06). Q27.md CONFIRMED WITH REMARKS (PASS confirmed, margin large; two inputs are assumptions, CC-08, CC-09). Statement files whb01_statement.txt and whb01_statement_short.txt: every figure right; three claims too strong, corrected sentences in section 6 (CC-13 to CC-16).

# Independent check of the strength calculations WHB-01, Q28, Q27 (package rev 4.5 issue 2)

Checked on 19 Dec 2026, 11:03 to 11:17 PC clock. Checked state of the files (the three calculation files were written again at 11:04:47, see CC-12), SHA-256 first 12 digits: WHB-01.md 9CEC6C0A6254, Q28.md 7F498D00ED79, Q27.md A0AF13F08FE3, issue2_calc_out.txt D4FE150794EF, issue2_calc.py A4A95A1A81B0, whb01_statement.txt 34AF1FAE43B6 (11:10:21), whb01_statement_short.txt CB9195741ADE (11:10:21). Own script of the checker: chk.py (project record) and `v2.py`, output `chk_out.txt` and `v2_out.txt` in the same folder. The author's script was not run (it writes the calculation files) and not used. Line numbers of WHB-01.md are those of the 11:04:47 state.

## 1. Recomputed numbers

Own recomputation from the owner decisions and the geometry of the calculation of 18 Dec (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 63 to 75, 84 to 86, 166 to 197, 209 to 291). The net sections were integrated again by the checker from the hole geometry (dia 7.1, countersunk dia 8.5 x 0.7): whole flange A 435.93 mm2, I 144.893 mm4, W 144.519 mm3; end strip net W 26.1546 mm3; centre strip 38.8031 mm3; loss per hole 5.16 mm3. The base strip stiffness was recomputed from the section values of 18 Dec (J 177.44 mm4, I 2406.5 / 3621.1 mm4, arms 48.08 / 41.79, lengths 210 / 190): 116.8 and 171.4 N/mm. The section of the base strip itself was not measured again.

| Number | Checker | Author | Result |
|---|---|---|---|
| Wheel load 1 g; allowable stress | 588.6 N; 93.33 MPa | 588.6 N; 93.3 MPa | agrees |
| Share of WHB-01 / WHB-02 from the model | 0.6655 / 0.3345 (74.4 and 37.4 of 111.8) | 0.6655 / 0.3345 | agrees |
| WHB-01, model split: 1 g, (a), (b), (c) | 391.7, 783.4, 654.9 N uplift; 195.8 N along X | same | agrees |
| WHB-01, 30 kg per mount: 1 g, (a), (b), (c) | 294.3, 588.6, 557.5 N; 147.2 N | same | agrees |
| Side force and its pair | 294.3 N; 263.2 N | same | agrees |
| Flange strip stiffness centre / end | 13912 / 9909 N/mm | same | agrees |
| Split by stiffness, four cases (centre, end) | 0.0058/0.4971; 0.0605/0.4697; 0.0085/0.4958; 0.0861/0.4569 | 0.0058/0.4971; 0.0607/0.4697; 0.0085/0.4958; 0.0859/0.4570 | agrees (4th digit) |
| Split by width (centre, end) | 0.4124 / 0.2938 | same | agrees |
| End screw, (a) model: tension, with prying | 389.4 N, 781.3 N | 389.4 N, 781.3 N | agrees |
| End strip net, (a) model, by stiffness | 187.3 MPa, 2.007 | 187.3 MPa, 2.01 | agrees |
| End strip net, (b) model, by stiffness | 156.6 MPa, 1.678 | 156.6 MPa, 1.68 | agrees |
| End strip net, (c) model (39.6 N from 195.8 x 42.9 / 212) | 19.1 MPa, 0.204 | 19.1 MPa, 0.20 | agrees |
| End strip net, 30 kg: (a), (b), (c) | 140.7 MPa 1.508; 133.3 MPa 1.428; 14.3 MPa 0.153 | 1.51; 1.43; 0.15 | agrees |
| By width, model: (a), (b) end strip; centre strip | 1.186, 0.992; 1.122, 0.938 | 1.19, 0.99; 1.12, 0.94 | agrees |
| By width, 30 kg: (a), (b) end strip | 0.891, 0.844 | 0.89, 0.84 | agrees |
| Fixings (a) model: pull-out estimate, thread, screw | 0.500, 0.102, 0.129 | 0.50, 0.10, 0.13 | agrees |
| Pull-out estimate M5 / M6 (no factor); allowable screw M5 tension / shear; M6 tension / shear | 2344 / 3004 N; 6059 / 3498 N; 8576 / 4951 N | same | agrees |
| Case (c) with 1 g, model split; 1 g at rest | 234.3 N, 112.7 MPa, 1.21; 93.7 MPa, 1.004 | 1.21; 1.00 | agrees (see CC-02) |
| End share for PASS, model: (a), (b) | 0.248, 0.296 | 0.248 (a) | agrees |
| Upper bound, whole flange, 5 screws equal | 73.4 MPa 0.79 (a), 0.66 (b) | 0.79, 0.66 | agrees |
| Five screws (added at X +/-53), end share, range | 0.412 to 0.494 (screws on the strip coupled) | 0.366 to 0.489 (not coupled) | differs, same verdict (CC-05) |
| Q28: m, widths, net W, prying | 8.28; 25.45 / 38.12; 11.806 / 20.255 mm3; 1.789 | same | agrees |
| Q28 model share: uplift (a), (b); braking | 393.8, 460.1 N; 98.5 N | same | agrees |
| Q28 model share, equal quarters: (a), (b), (c) | 69.0 MPa 0.740; 80.7 MPa 0.864; 10.6 MPa 0.114 | 0.74; 0.86; 0.11 | agrees |
| Q28 model share, by width: (a), (b) | 55.3 MPa 0.592; 64.6 MPa 0.692 | 0.59; 0.69 | agrees |
| Q28, 30 kg: equal quarters (a), (b); by width (a), (b) | 1.106, 1.047; 0.885, 0.839 | 1.11, 1.05; 0.89, 0.84 | agrees |
| Q28 lug screw, (a) model | 98.5 N and 246.8 N, resultant 265.7 N | 265.7 N | agrees |
| Q27: moment, screw tension, shear | 12066 Nmm, 134.1 N, 36.8 N | same | agrees |
| Q27 largest utilisation (pull-out estimate M6) | 0.067 | 0.067 | agrees |

No governing number differs. Not checked: the fit sections of Q28 and Q27 (tolerance stacks), the bearing rows other than the axle hole, the BOM rows, the line references into DECISIONS_rev4.5.md. The measure files beside the calculation of 18 Dec were not opened; the tables of that calculation were used. Holes of OAMR2-BASE-01 at Z +/-253.5 (six) and the quantities 2 and 2 in index.json (project record) (lines 2070, 2297) were found as cited.

## 2. The two modelling choices of WHB-01

**(i) Split by stiffness, 49.7 percent on each end screw: RIGHT in kind, slightly on the severe side in value, and it does not decide case (a).**
- The web (240 x 157 x 2.0 in its plane, more than 100 000 N/mm) lifts the three bend points equally. The paths are 9909 N/mm at an end and 116 to 170 N/mm at the centre (flange strip in series with the base strip in twist). The centre screw cannot carry its share by width; that would need a base as stiff as the flange strip under the centre.
- 49.7 percent is the upper end of the range 45.7 to 49.7 percent. With 45.7 percent: 1.84 (a) and 1.54 (b). Difference 8 percent, no change of verdict.
- Case (a) with the model split fails with every split: by width 1.19, equal thirds 1.35, by stiffness 1.84 to 2.01. The end share for PASS is 24.8 percent, below the 29.4 percent of the split by width. Case (b) passes only with the full split by width (0.99; end share for PASS 29.6 percent), which is not physical.

**(ii) Cantilever from the bend to the screw line, net section through the countersunk hole, first yield: RIGHT as a check of first yield, not too severe; TOO SEVERE as a check of strength (collapse). The model is a hybrid (CC-01).**
- As an elastic model it is not on the severe side. The arm 12.58 puts the pin 1.92 mm outside the web face (convention for a hinge at the root). A true pin acts on the web mid-plane, arm 15.5: 2.47 (a), 2.07 (b). With the bend held elastically by the 2.0 mm web (factor 0.87 of the check of 18 Dec): 1.75, 1.46; with the lowest end share as well: 1.60, 1.34. With the bend fully clamped (factor 0.50, not physical for a 2.0 mm web): 1.003, 0.84. The working width 46.97 mm is a yield line length; the elastic peak at the nut is higher than the mean over this width.
- So under the owner's rule read as "stress at the critical section against 140 / 1.5": **no physically sound reading passes cases (a) and (b). The author's FAIL is confirmed.** The only elastic rows below 1.00 need 30 kg per mount together with the split by width (0.89, 0.84) or the clamped bend; neither is physical.
- The widths of the calculation come from EN 1993-1-8 table 6.4, whose method is plastic: plastic moment t2 x fy / 4 and two hinge lines (at the screw line and at the bend). If the owner's "factor 1.5 on yield" is read as factor 1.5 against the plastic limit load at the minimum yield of 140 MPa, the part passes as it is: end strip, net section at the screw line (plastic modulus 39.50 mm3, own value) plus gross section at the bend (46.97 mm3): 962 N per end screw; load on an end screw 389.4 N (a), 325.6 N (b), model split, end screws carry all: **utilisation 0.61 (a) and 0.51 (b)**; with 30 kg per mount 0.46 and 0.43. The second hinge needs the 2.0 mm web to take the moment at the bend out of its plane (same thickness, same plastic moment per length; reaction pair on the two flanges about 42 N). With one hinge only (440 N): 1.33 and 1.11, FAIL. DC01 has A80 of at least 28 percent, so the rotation is available.
- This is a physically sound reading, but it is another acceptance criterion than "stress at the critical section": it accepts local yielding at the two end rivet nuts from about 1.5 g on (first yield of the model at 2 g x 140 / 187.3) and a small permanent set at the first overload; at rest the strip is at 93.7 MPa, 0.67 of yield. Whether the owner's rule may be read so is the owner's decision, not the author's and not the checker's. It should be put to the owner with these numbers, together with the load test that the author names (WHB-01.md line 184).

## 3. Fasteners only: variants examined by the checker

Method: rigid web, every screw a flange strip (stiffness from its working width, lever 12.58) in series with the ground under it; screws on the base strip beside the wheel opening (X -105 to 105) on a flexibility matrix of the strip in twist (data of 18 Dec: arm 48.08, length 210, or arm 41.79, length 190; G x J 14.33e6 Nmm2), so that screws on the same strip load each other; end screws rigid or on 988 N/mm; local give under an added nut none, 988 or 2559 N/mm. Stress = force x lever / net W of the strip, model split, first yield, factor 1.5. All figures are hand estimates of low accuracy, as in the calculation of 18 Dec.

| Variant | Best utilisation that can be defended, (a) / (b) | Range | New holes in OAMR2-BASE-01 | Result |
|---|---|---|---|---|
| Existing three screws | 1.84 / 1.54 | to 2.01 / 1.68 | none | FAIL |
| v1: added nuts at X +/-88 to +/-95, Z 253.5 | 1.59 / 1.33 (X +/-88, the pair of an end taken as one strip of 64.97 mm with two holes, net W 32.99 mm3, ground under the new nut taken as stiff as under the end screw) | 1.66 / 1.39 at X +/-90; 1.85 / 1.55 at X +/-95; each strip taken alone 2.06 or more (the outer strip keeps 22 mm with its hole) | 4 holes dia 8.7 at X +/-88, Z +/-253.5 | FAIL |
| v2: second row nearer to the bend at the ends, X +/-90, Z 247.5 (lever 6.58) | 1.13 / 0.95 (stiff base model, 988 N/mm under the end screws and under the new nut) | 1.13 to 1.92 (a) with consistent ground | 4 holes dia 8.7 at X +/-90, Z +/-247.5, hole edge 3.15 mm from the free edge of the wheel opening | FAIL in (a); not buildable |
| v3: five screws (added at X +/-53) | 1.66 / 1.39 (author, without coupling: 1.48 / 1.24) | to 2.00 / 1.67 | 4 holes dia 8.7 at X +/-53, Z +/-253.5 | FAIL |
| v3: seven screws (added at X +/-35.3, +/-70.7) | 1.48 / 1.24 (stiff base model, 988 under the end screws, no local give under the added nuts); 1.57 / 1.31 with the same local give under all | to 1.99 / 1.66 | 8 holes dia 8.7 at X +/-35.3, +/-70.7, Z +/-253.5 | FAIL |
| Top flange: more M4 screws at Z 280 | 1.85 / 1.55 (top path at most 7.9 percent of the load: 1689 N/mm with all 240 mm working and a rigid panel, against 19818 N/mm) | | holes in the side panel flange, not in the base | FAIL |

Remarks to the variants:
- v1. The stiff ground under the flange is X 105 to 120 only; the end nut at X +/-106 fills it (end distance 14.0). A nut 16 to 18 mm inboard adds 16 to 18 mm of working width and takes one hole away: net W 26.15 to 31.7 or 33.0 mm3. PASS of case (a) needs 52.5 mm3 per end (43.9 mm3 for case (b)). Even on rigid ground the pair cannot reach it. A pitch of 11 mm (X +/-95) is below 2.2 hole diameters (15.6 mm, handbook value).
- v2. On stiff ground (X beyond 105) a second row has no room: 9.2 mm centre distance to the existing nut, 7 mm to the flange end. At X +/-90 the nut stands on the base strip. The variant shows 0.69 / 0.58 only with a pair of assumptions that contradict each other (soft plate under the end screws, which stand on the full floor, and no local give under the new nut on the strip, 5 mm from the end of the stiff model); that cannot be defended. The countersink edge would be 1.85 mm from the bend tangent line of WHB-01 (hole edge 2.55 mm).
- v3. The added screws stand on the strip that is 70 to 120 times softer than the flange strip. All added screws together take 1 to 26 percent; an end screw keeps 36.8 to 49.4 percent, PASS needs 24.8 percent.
- Combinations of v1, v2 and v3 were not calculated one by one; none removes the cause (soft ground under every position except the two ends). The upper bound of WHB-01.md section 5.1 (0.79 with five, 0.85 with seven equally loaded screws; checker: same) holds only on a base that is stiff along the whole flange. That is a matter of OAMR2-BASE-01, not of fasteners in WHB-01.
- A plate model of WHB-01 with the base strip could change these estimates; a hand calculation cannot.

**A fasteners-only cure can be shown: no.**

## 4. Q28 and Q27

- Q28, verdict against the owner's rules: the utilisations 0.74 / 0.86 / 0.11 follow from the model share (33.5 percent, 20.1 kg) and the split in equal quarters. Agreed in every digit.
- Reading of "If the model shows a different number of mounts, use the model and say so": the model shows the same number of mounts per wheel (two) but two different parts with unequal lever arms. The statics split (66.5 / 33.5 percent, sum 100) is the physically right load and the author says what he did, so it is a defensible reading of the intent; it is not the literal case of the rule. For WHB-01 it raises the load (safe side). For WHB-02 it lowers the load below the owner's 30 kg, and with the author's own governing model the result turns: 1.11 / 1.05 at 30 kg. See CC-06. Checker's view: the PASS holds, because the foot stands on the full floor (45 mm from the wheel opening), where the split by stiffness is the split by width: 0.89 / 0.84 at 30 kg, 0.59 / 0.69 at the model share. Only the pairing of 30 kg with equal quarters fails, and that stacks two safe-side assumptions. The owner should confirm the reading.
- Q27: largest utilisation 0.067 confirmed (pull-out hand estimate of the M6 nut). The owner gives no castor load; 30 kg per castor is the author's assumption. Margin: 60 kg on a castor 0.13, 120 kg on one castor 0.27.

## 5. Sources

- DC01 yield 140 MPa: the catalogue page named in the files was read by the checker on 19 Dec 2026: DC01 per EN 10130, thickness 0.7 to 3 mm, Re 140 to 280 MPa, Rm 270 to 410 MPa, A80 at least 28 percent. Agrees. The standard itself was read neither by the author nor by the checker; the files say so. The checker recalls that the standard states the upper limit and allows 140 MPa as the lower value for design; this is from memory, not read: to confirm from the standard.
- Rivet nut M5 (maker page, part 1433712): thread breaking force 11500 N, tightening torque 8.00 Nm, thread length 6.50 mm, hole 7.10 mm, body 7 mm; no shear, pull-out or spin-out value, no test conditions. Agrees.
- Rivet nut M6 (maker page, part 1433713): thread breaking force 11500 N, 12.00 Nm, thread 8.00 mm, hole 9.10 mm, body 9 mm; no shear or pull-out value. Agrees (the equal figure for M5 and M6 is on the pages).
- Distributor page for the M5 nut: "Shear strength" 2200 N, without conditions; the 11500 N stands there under a wrong label. Agrees with what the files say.
- No invented value was found. Values that are not from a maker and are marked as such in the files: pull-out 2344 N (M5) and 3004 N (M6), hand estimates; shear of the M6 nut, stand-in from M5 (CC-09); castor load (CC-08); base stiffness 988 N/mm and 117 to 171 N/mm, estimates of 18 Dec. The owner's rule "pull-out and shear from the GESIPA data sheet" cannot be met from the maker's pages: no data sheet with these values was found (CC-10).

## 6. The two statement files (added at the request of the architect)

Checked against WHB-01.md (state 11:04:47) and the checker's own numbers. No figure in either file is wrong; the check changes no figure. Three claims are stronger than the calculation.

**whb01_statement.txt (project record) (full), sentence by sentence**

| No. | Sentence (start) | Judgement |
|---|---|---|
| F1 | "OAMR2-WHB-01 (R12 in package rev 4.5): HOLD." | right (stop item of the calculation) |
| F2 | "With the load cases of the owner ... does not pass at 2.0 mm." | right: 120 kg, 60 kg per wheel, factor 1.5, 140 MPa as in the calculation |
| F3 | "The model holds each driven wheel with one outboard bracket and one inboard bracket; ... 66.5 percent ..." | right (0.6655) |
| F4 | "Governing section: ... 49.7 percent of the uplift each ..." | right; 49.7 is the upper end of 45.7 to 49.7 percent (CC-03). Slightly too strong as a single figure. Exact wording: "which take 46 to 50 percent of the uplift each (49.7 percent used)" |
| F5 | "Utilisation: case (a) ... 2.01 (187 MPa), case (b) ... 1.68 (157 MPa), case (c) braking 0.5 g 0.20." | figures right (187.3, 156.6 MPa). The 0.20 is for the braking force alone; with 1 g vertical it is 1.21 (WHB-01.md line 36). Too strong for case (c), CC-13 |
| F6 | "With 30 kg per mount, as the owner assumed, it is 1.51, 1.43 and 0.15." | right |
| F7 | "Screws and rivet nuts pass (largest utilisation 0.50)." | figure right; too strong: the 0.50 is on a hand estimate of the rivet nut pull-out (2344 N), the maker states no value. CC-14 |
| F8 | "More rivet nuts or screws ... do not cure it: two added M5 at X +/-53 leave case (a) at 1.48 to 1.98 ..." | figures as in the calculation (checker for the same variant: 1.66 to 2.00). "do not cure it" is too strong for a hand estimate; the calculation says "cannot be shown by calculation". CC-15 |
| F9 | "The part stays as drawn at 2.0 mm, its revision is unchanged, and it waits for the written release of the owner of the design." | consistent with the owner's rule and the stop item; "release" assumes the outcome, the calculation says the owner "has to decide". CC-16, note |
| F10 | "Calculation WHB-01, issue 6 of 19 December 2026: hand calculation, no plate model, no test." | right. Too weak in one point: it does not say that the check is a check of first yield, not of collapse (CC-01) |

Corrected sentences for the full statement:
- F5: "Utilisation: case (a) vertical 2 g 2.01 (187 MPa), case (b) vertical 1 g plus side 0.5 g 1.68 (157 MPa), case (c) braking 0.5 g, the braking force alone, 0.20 (with 1 g vertical 1.21)."
- F7: "Screws and rivet nuts pass (largest utilisation 0.50, on a hand estimate of the rivet nut pull-out; the maker states no value: to confirm on the delivered unit)."
- F8: "More rivet nuts or screws in the existing flanges cannot be shown by calculation to cure it: two added M5 at X +/-53 leave case (a) at 1.48 to 1.98, and no other position examined (near the end screws, a second row, seven screws, the top flange) brings it below 1.1, because the base is stiff only where the end screws already sit."
- F10, addition: "The check is a check of first yield with factor 1.5; collapse is not calculated."

**whb01_statement_short.txt (project record) (short), sentence by sentence**

| No. | Sentence (start) | Judgement |
|---|---|---|
| S1 | "With the load cases of the owner ... 2.01 for 2 g vertical and 1.68 for 1 g with 0.5 g side load; braking passes with 0.20." | figures right. "braking passes" is too strong: 0.20 is the braking force alone, with 1 g it is 1.21. CC-13 |
| S2 | "More rivet nuts or screws in the existing flanges do not cure it, because ..." | right in substance, confirmed by the variants of section 3; too strong in form (hand estimate). CC-15 |
| S3 | "OAMR2-WHB-01 (R12 in package rev 4.5) is on HOLD: ... it waits for our written release." | right; "our" (short) against "of the owner of the design" (full): the two files name different releasers. CC-16, note |
| S4 | "Full statement and figures: calculation WHB-01, issue 6." | right |

Corrected sentences 1 and 2 for the answer to the fabricator:
- S1: "With the load cases of the owner of the design (robot mass 120 kg, safety factor 1.5 on the minimum yield of DC01) the bracket does not pass at 2.0 mm: the flange at the two end rivet nuts is at a utilisation of 2.01 for 2 g vertical and 1.68 for 1 g with 0.5 g side load; the braking force alone gives 0.20."
- S2: "More rivet nuts or screws in the existing flanges cannot be shown by calculation to cure it, because the base under the bracket is stiff only where the end screws already sit."

## 7. Findings

| No. | File, line | What | How serious |
|---|---|---|---|
| CC-01 | WHB-01.md lines 40, 53, 57, 180 to 184 | The model joins yield line widths of a plastic method with first yield on the elastic net W and one hinge. As a first yield check the FAIL is right. The file does not give the limit load reading with factor 1.5 (0.61 / 0.51 with two hinges, 1.33 / 1.11 with one; section 2 above), which is the one physically sound reading in which the part passes as it is. Section 5.3 should carry it as information for the owner's decision and say that it is another acceptance criterion (local yielding accepted). | should fix |
| CC-02 | WHB-01.md lines 1, 36, 149, 158, 229 | Case (c) is reported as PASS 0.20 for the force along X alone. Braking does not occur without 1 g: with 1 g it is 1.21, and 1 g at rest alone is 93.7 against 93.3 MPa (1.004, above the allowable). The file says this in lines 36 and 156 only. The verdict line and line 229 should say "case (c) passes for the force alone; with 1 g vertical 1.21", and the owner should be asked whether case (c) includes 1 g. | should fix |
| CC-03 | WHB-01.md line 51 | 49.7 percent is the upper end of the range; with 45.7 percent 1.84 / 1.54. Case (a) fails with every split (1.19 by width). No change of verdict. | note |
| CC-04 | WHB-01.md lines 40, 53 | The file gives the two milder strip models (0.87, 0.50) and not the more severe one (pin on the web mid-plane, arm 15.5: 2.47 / 2.07). Both sides should be named. | note |
| CC-05 | WHB-01.md lines 167 to 176 | Only two added nuts at X +/-53 are calculated, and without the coupling of screws on the same strip (end share 36.6 to 48.9 percent; with coupling 41.2 to 49.4 percent). The statement of line 178 is right, but it should rest on the variants of section 3 above (nuts near the ends, second row, seven screws, top flange). | should fix |
| CC-06 | Q28.md lines 1, 16, 140, 201 | The PASS is for the model share. The owner's rule names a different number of mounts; the model shows the same number. With the owner's 30 kg and the governing model of the file: 1.11 / 1.05 FAIL. The verdict line should say: PASS with the model share (0.86); with 30 kg per mount PASS with the split by width (0.89 / 0.84), FAIL with equal quarters; reading to confirm by the owner. | should fix |
| CC-07 | Q28.md lines 50, 63, 140 | The bound "two foot screws carry all" (1.48 / 1.73) is tied to the fit of section 4, which does not close in the worst case. The strength PASS holds for a foot seated flat with four screws in; this condition belongs in the verdict line. | note |
| CC-08 | Q27.md lines 1, 22 | 30 kg per castor is an assumption of the author, not an owner value. Label it so. Margin large (0.27 with 120 kg on one castor). | note |
| CC-09 | Q27.md line 38 | Shear rating of the M6 nut: the M5 value of a distributor page as a stand-in. Not sourced for M6: to confirm on the delivered unit. Utilisation 0.03, not decisive. | note |
| CC-10 | WHB-01.md lines 69, 159; Q28.md line 190; Q27.md line 37 | Rivet nut pull-out is a hand estimate in all three files (largest utilisation on it 0.50), and the shear value is from a distributor page. The owner's rule asks for the maker's data sheet values; the files say that none exists on the maker's pages, but the verdict lines do not. To confirm on the delivered unit, as the files say. | note |
| CC-11 | all three, material section | The standard EN 10130 was not read; 140 MPa is from a maker's catalogue page (confirmed by the checker). Mill certificate: to confirm on the delivered unit. | note |
| CC-12 | all three calculation files and the script | The files and the script were written again at 11:04:45 to 11:04:47, after the check had started (first state 11:00:14, script 11:03:29). Numbers and the output file are unchanged; text of WHB-01.md changed at lines 53, 156, 159, 176, 190 to 195, the issue number did not. The files must be frozen and the released state named. | should fix |
| CC-13 | whb01_statement.txt sentence F5; whb01_statement_short.txt sentence S1 | "braking passes with 0.20" / "case (c) braking 0.5 g 0.20": right for the braking force alone, too strong as a statement on braking (with 1 g vertical 1.21). Corrected sentences in section 6. The short sentence goes to the fabricator. | should fix |
| CC-14 | whb01_statement.txt sentence F7 | "Screws and rivet nuts pass (largest utilisation 0.50)": too strong, the 0.50 rests on a hand estimate of the pull-out, not on a maker value. Corrected sentence in section 6. | should fix |
| CC-15 | whb01_statement.txt sentence F8; whb01_statement_short.txt sentence S2 | "do not cure it": too strong in form for a hand estimate without a plate model; the calculation says "cannot be shown by calculation". Right in substance (section 3). Corrected sentences in section 6. | should fix |
| CC-16 | whb01_statement.txt sentence F9; whb01_statement_short.txt sentence S3 | "written release of the owner of the design" against "our written release", and "release" where the calculation says the owner has to decide. Not a figure; make the two files name the same step. | note |

No finding of the class "must fix". No number of the three calculation files or of the two statement files is wrong.

A fasteners-only cure of OAMR2-WHB-01 can be shown: no. Best variant: seven screws along the bottom flange (added at X +/-35.3 and +/-70.7, Z 253.5, eight new holes dia 8.7 in OAMR2-BASE-01): 1.48 in case (a) and 1.24 in case (b) with the most favourable ground, 1.57 / 1.31 with consistent ground; a second row at X +/-90, Z 247.5 reaches 1.13 / 0.95 on paper but cannot be built. The part as it is passes only if the owner accepts the limit load reading of CC-01 (0.61 / 0.51).

INDEPENDENT CHECKER (structural), 19 Dec 2026

## Corrections of 19 Dec 13:04

VERDICT: the corrections are CONFIRMED. No number of the calculation changed. One point of the order is not met to the letter (script: not strings only, see 4). Under the rule of decision K-129 item 4 three more limits of the same kind are still rounded to the unsafe side (R-1, fit limits in Q27.md, 0.001 to 0.002 mm, no effect on any verdict).

Checked 13:05 to 13:14 PC clock, order of the architect of 13:06 (decision K-129 item 4). Read only; nothing but this section was written; scratch in calcchk3 (project record). Record of the author: calc_corrections.md (project record) (f9d600889b7a). States, SHA-256 first 12 digits: WHB-01.md c50a24d0ef54, Q28.md 58a2e4315ce2, Q27.md 4471d2f369af, issue2_calc.py ef202b3674db, issue2_calc_out.txt d4fe150794ef (unchanged since 11:04:47). Backups in calc2 (project record)/: WHB-01.md 9cec6c0a6254, Q28.md 7f498d00ed79, Q27.md a0af13f08fe3, issue2_calc_before_K129_item4.py a4a95a1a81b0; these four are the states confirmed above at 11:17. The line numbers given for Q27.md and Q28.md in sections 4 to 7 above stay valid.

**(1) Diff of the three papers against the backups: confirmed.** Compared line by line (line counts 232, 204, 106, unchanged).
- WHB-01.md: lines 181 and 183 only. Line 181: "60 kg (case (a)) and 72 kg (case (b))" became "59 kg (case (a); 59.8 kg by calculation, rounded down) and 71 kg (case (b); 71.5 kg by calculation, rounded down)". Line 183: "24.8 percent or less" became "24.7 percent or less (24.77 percent by calculation, rounded down)", and the reference became "question Q1 (addition 3) of the decisions record of rev 4.5". Against the state between the two corrections (26735b0b0d94) only line 183 differs.
- Q28.md: line 5 only (reference wording). Q27.md: line 5 only (reference wording).

**(2) The three values and their rounding: confirmed.**
| Limit | By calculation (checker) | In issue2_calc_out.txt line 21 | Printed limit | Side |
|---|---|---|---|---|
| Mass for PASS, case (a) | 59.796 kg (120 / 2.00684) | 59.8 kg | 59 kg | safe |
| Mass for PASS, case (b) | 71.524 kg (120 / 1.67776) | 71.5 kg | 71 kg | safe |
| End share for PASS, case (a) | 24.770 percent (93.333 x 26.1546 / (783.40 x 12.58)) | 0.248 (the figure 24.77 is not in the output file) | 24.7 percent | safe |
The values "by calculation" in the brackets are rounded to the nearest (59.796 as 59.8, 24.770 as 24.77); the limits beside them are rounded down. Yields needed, line 182: 281 MPa (280.96) and 235 MPa (234.89): lower limits rounded up, safe.

**(4) Diff of issue2_calc.py against its backup: no number and no formula of the calculation changed; not strings only.** Five old lines are replaced by six new ones (707 to 708 lines), no other line differs.
- Lines 325, 327, 470, 629: text only (the two limit sentences, the two references).
- Lines 331 and 332 (was 331): the argument list of that text block. New: `math.floor(M_PASS_A)`, `math.floor(M_PASS_B)`, `math.floor(1000 * E_PASS_A) / 10.0` beside the unrounded values. This is code, not a string; it rounds the printed limits down and touches no variable of the calculation (M_PASS_A, M_PASS_B, E_PASS_A are assigned in lines 181 to 185, unchanged; `math` is imported in line 4).
- Proof by a run: a copy of the corrected script with line 6 only changed (BASE to root (project record)) was run once at priority BelowNormal, exit code 0. Its four output files are byte for byte equal to the corrected papers and to the output file: WHB-01.md c50a24d0ef54, Q28.md 58a2e4315ce2, Q27.md 4471d2f369af, issue2_calc_out.txt d4fe150794ef. So the corrected script writes the corrected papers, and the numbers of the run of 11:04 are reproduced. The author's files were not written (times unchanged: 13:01:39, 12:58:09, 12:58:08, 11:04:47, 13:02:04). This closes the open point of the author's record ("not proven, because nothing was run").

**(3) Other limits, masses and shares in the three papers.** Every sentence with "or less", "or more", "up to", "at least", "no more than", "allowed", "needed", "about" was read.

| No. | File, line | Printed | By the figures of the file | Side | Proposed text |
|---|---|---|---|---|---|
| R-1 | Q27.md line 61 | "6.48 mm for a perfect plate" (needed hole, a lower limit) | 6.482 (6.0 + 2 x 0.241) | unsafe by 0.002 mm | "6.49 mm for a perfect plate" |
| R-1 | Q27.md lines 61 and 65 | "6.6 mm covers e up to 0.06 mm"; "up to 0.06 ... mm" | 0.059 (0.30 - 0.241) | unsafe by 0.001 mm | "up to 0.05 mm (0.059 by calculation, rounded down)" |
| R-1 | Q27.md lines 61 and 65 | "7.0 mm covers e up to 0.26 mm"; "... or 0.26 mm" | 0.259 (0.50 - 0.241) | unsafe by 0.001 mm | "up to 0.25 mm (0.259 by calculation, rounded down)" |
| R-2 | Q27.md line 43 | "factor of about 15 or more on every rating" | 14.9 (1 / 0.0669, against the allowable) | unsafe by 0.4 percent, with "about" | "factor of 14 or more (14.9 by calculation)" |
| R-3 | WHB-01.md line 156 | "utilisation 1.00 (at the allowable stress of 93.3 MPa)" for 1 g at rest | 93.65 against 93.33 MPa, 1.003 | reads as "at the limit", is above it; no PASS is stated | "utilisation 1.00 (93.7 against 93.3 MPa: just above the allowable, not a pass)", as line 53 says for the same figure |
| R-4 | WHB-01.md lines 20, 51 | 66.5 percent, 39.9 kg; 49.7 percent | 66.55 percent, 39.93 kg; 49.71 percent | loads printed to the nearest, 0.01 to 0.05 low; the calculation uses the unrounded values; not limits | none |

- R-1 are limits of the fit, not of strength, and far below what can be measured on a part. They are of the same kind as the corrected DC-04, so the rule of K-129 item 4 as worded ("never") covers them: to fix by that rule. The sum 0.241 in Q27.md line 55 carries 0.141 for 0.1414 (0.0004 mm).
- Found safe: WHB-01.md line 182 (yields, rounded up), line 165 (0.79 and 0.66 for 0.786 and 0.657), line 53 (the 1.00 is called "not a pass"), line 150 (0.99 for 0.992, a comparison row); Q28.md line 16 (33.5 percent and 20.1 kg for 33.45 and 20.07: up), lines 158, 164, 165 (0.10, +/-0.40, +/-0.15: exact sums), the "with prying up to" rows (rounded up); Q27.md line 65 ("7.4 mm" for 7.332: up), line 66 (0.01 to 0.10 for 0.015 and 0.105: less play, and not counted).
- If R-1 to R-3 are corrected, the same texts stand in issue2_calc.py (Q27 block near lines 647, 665, 669; WHB-01 block near line 294) and must be corrected there as well, or a later run writes the old text again.
- Not part of this order and not checked again: whb01_statement.txt and whb01_statement_short.txt (written again at 11:17:54, after the check of section 6).

Findings of this section:
| No. | What | How serious |
|---|---|---|
| CC-17 | R-1: three fit limits in Q27.md lines 61 and 65 rounded to the unsafe side (0.001 to 0.002 mm) | must fix by the rule of K-129 item 4; no effect on a verdict |
| CC-18 | R-3: WHB-01.md line 156, 1.003 printed as "1.00 (at the allowable stress)" | should fix |
| CC-19 | R-2: Q27.md line 43, "about 15 or more" for 14.9 | should fix |
| CC-20 | The order said "strings only" for the script; lines 331 and 332 add three `math.floor` terms for printing. No number, no formula of the calculation. The record of the author states it (rows 6 to 8). | note |

INDEPENDENT CHECKER (structural), 19 Dec 2026, 13:14

### Second pass, 13:26 to 13:30: the fixes of CC-17, CC-18, CC-19 (order of the architect of 13:27)

VERDICT: CONFIRMED. CC-17, CC-18 and CC-19 are closed. No number of the calculation changed. No new finding of the class "must fix" or "should fix".

States, SHA-256 first 12 digits: WHB-01.md 6fe4ee009c6d, Q27.md b5c7a2fcfd25, issue2_calc.py d2b45820ea04, Q28.md 58a2e4315ce2 (unchanged), issue2_calc_out.txt d4fe150794ef (unchanged since 11:04:47). Backups in before_1317 (project record)/: WHB-01.md c50a24d0ef54, Q27.md 4471d2f369af, Q28.md 58a2e4315ce2, issue2_calc.py ef202b3674db; these are the states confirmed at 13:14. Record of the author: calc_corrections.md (project record) (551625a8b94a), rows 11 to 17.

**Diff against the backups, line by line: only the named lines.**
- WHB-01.md (232 lines): line 156 only.
- Q27.md (106 lines): lines 43, 61, 65 only.
- Q28.md: no line. issue2_calc_out.txt: same file.
- issue2_calc.py (708 lines by the checker's count, unchanged): lines 294, 647, 665, 669 and 703 only.

**Each limit and its rounding.**
| Finding | File, line | New text | By calculation (checker) | Side |
|---|---|---|---|---|
| CC-17 | Q27.md line 61 | "6.49 mm for a perfect plate (6.482 by calculation, rounded up)" | 6.482 with 0.241; 6.483 with 0.1414 | safe (needed hole, lower limit, rounded up) |
| CC-17 | Q27.md lines 61, 65 | "up to 0.05 mm (0.059 by calculation, rounded down)" | 0.059 (0.0586 with 0.1414) | safe |
| CC-17 | Q27.md lines 61, 65 | "up to 0.25 mm (0.259 by calculation, rounded down)" | 0.259 (0.2586 with 0.1414) | safe |
| CC-19 | Q27.md line 43 | "factor of 14 or more on every rating; 14.9 by calculation, rounded down" | 14.94 (1 / 0.06695) | safe |
| CC-18 | WHB-01.md line 156 | "utilisation 1.00 (93.7 against 93.3 MPa: just above the allowable, not a pass)" | 93.65 against 93.33 MPa, 1.003 | right; no PASS is read from it |

**Script.** Lines 294, 647, 665, 669: text only. Line 703: the argument `1.0 / u27` became `math.floor(1.0 / u27), math.floor(10.0 / u27) / 10.0` (whole number and first decimal of the printed factor, rounded down). This is code for printing; `u27` (line 621) and every other variable, constant and formula of the calculation are unchanged.

**Proof by one run.** A copy of the corrected script with line 6 only changed (BASE to root (project record)) was run once, one process, priority BelowNormal, exit code 0. Its four output files are byte for byte equal to the papers: WHB-01.md 6fe4ee009c6d, Q28.md 58a2e4315ce2, Q27.md b5c7a2fcfd25, issue2_calc_out.txt d4fe150794ef. So the corrected script writes the corrected papers, and the numbers of the run of 11:04 are reproduced again. The author's files were not written (times unchanged: 13:18:41, 12:58:09, 13:18:26, 11:04:47, 13:20:09).

Notes, no action asked:
- In line 294 of the script the figures "93.7 against 93.3 MPa" stand as fixed text beside a formatted value. They are right for this issue; if an input changes in a later issue this text must be changed by hand.
- The record of the author gives 709 lines for the script; the checker counts 708 (the last line end). No effect.
- R-4 (loads of WHB-01.md lines 20 and 51 printed to the nearest) stays as it is, as agreed: not limits.
- The two statement files were not part of this pass.

INDEPENDENT CHECKER (structural), 19 Dec 2026, 13:30
