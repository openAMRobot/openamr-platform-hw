> State in package rev 4.6 issue 8 of 30 December 2026: independent check of the structural record of package rev 4.5 issue 3 (calculation WHB-01 issue 7, calculation Q28, proof test paper with 120 kg on each driven wheel) by a second structural engineer of the design team, kept as the record of that check and taken into the package as written. Its findings on the proof test belong to the paper of that issue (Proof_test_of_the_wheel_mounts.md), which Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md replaces in package rev 4.6. A file name marked "project record" is a file of the design team outside this package.

> Package rev 4.6, material of the sheet steel parts: this paper is history and stays word for word. Statement of the structural engineer of the design team: where this paper names a yield of 140 MPa, it is the value of the calculations of package rev 4.5; they were made with it and are not recalculated, and they stay valid with the sheet steel of package rev 4.6 (2.0 mm: S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required; minimum yield 235 MPa or more). Table of the yield value of each calculation: sheet_parts_yield_used.csv (project record).

VERDICT: CONFIRMED WITH REMARKS. Every number of the record is right (recomputed, table 1). The PASS under the owner's criterion stands in every reading the checker could build. Seven findings are substantive: one lower mechanism on paper (0.62 and 0.52 in place of 0.61 and 0.51), two facts on the two support conditions that the record does not state, and four points of the proof test paper (hub motor rating, ballast, stop limit, safety of the person). None is a wrong number.

# Independent check of the structural record of package rev 4.5 issue 3

Checked 19 Dec 2026, 23:42 to 23:50 PC clock. The owner's decisions 1 and 2 are final and are not judged here. Checked states, SHA-256 first 12 digits: 13_Calculations/WHB-01_calculation_issue7.md b77bdb8c52f7, 13_Calculations/Q28_WHB-02_foot_calculation.md 54b8f6d89d07, 13_Calculations/Proof_test_of_the_wheel_mounts.md 704990d91cac, register_sentences.md (project record) 8064aa163eb2, issue3_calc.py (project record) 9430f0a7d7f9 (not run, not used), its output issue3_calc_out.txt (read). Own script: chk3.py (project record), output `chk3_out.txt`.

Kept issues: WHB-01.md lines 121 to 352 are equal line by line to the calculation WHB-01, issue 6 of 19 Dec 2026 (earlier issue, project record) (232 lines, 6fe4ee009c6d, the state confirmed on 19 Dec 13:30). Q28.md lines 19 to 222 are equal line by line to Q28_issue1_of_19Dec.md (project record) (204 lines, 58a2e4315ce2). Confirmed.

## 1. Recomputed numbers

| Number | Checker | Record | Result |
|---|---|---|---|
| Lever m; tip distance n; working width (smallest of four patterns: 79.0, 67.5, 65.9, 46.972) | 12.58; 12.5; 46.972 mm | same (the pattern pi m + 2 e1 = 67.5 is not listed, it does not govern) | agrees |
| Net section on the screw line: area, plastic axis, plastic modulus | 79.255 mm2, 1.0062 mm, 39.495 mm3 | 79.25, 1.006, 39.495 | agrees |
| Gross plastic modulus at the bend | 46.972 mm3 | 46.972 | agrees |
| Plastic moments H1, H2 | 5529.3, 6576.1 Nmm | 5529, 6576 | agrees |
| Collapse load per end screw: two hinge lines; H1 only; H2 only; nut mode | 962.3; 439.5; 522.7; 1430.4 N | same | agrees |
| Prying force and screw force at collapse | 442.3 N; 1404.6 N | 442; 1405 | agrees |
| Load on an end screw (a), (b), (c), model split | 389.4, 325.6, 39.6 N | same | agrees |
| Utilisation with 1.5, two hinge lines | 0.6070, 0.5075, 0.0618 | 0.607, 0.507, 0.062 | agrees |
| One hinge line on the screw line (a), (b) | 1.3290, 1.1110 | 1.329, 1.111 | agrees |
| One hinge line at the bend (a), (b) | 1.1174, 0.9342 | 1.117, 0.934 | agrees |
| Without the factor 1.5: (a) of M-2, M-1, M-1b | 0.405, 0.886, 0.745 | same | agrees |
| 30 kg per mount: M-2 (a), (b), (c); M-1 (a) | 0.4561, 0.4320, 0.0464; 0.9985 | same | agrees |
| Elastic stress (a), (b); ratio to 140 | 187.3, 156.6 MPa; 1.338, 1.119 | same | agrees |
| Onset of yield | 0.7474 of case (a), 1.495 g, 89.69 kg on the wheel | 1.49 g; 89.6 kg (rounded down) | agrees |
| Screw line fully plastic with factor 0.87 | 505.2 N | 505 | agrees |
| Hold of the bend: pair; J; shear stress; twist; web strip alone; lift | 41.8 N; 624.5 mm4; 21.1 MPa; 0.79 deg; 3.00 deg; 0.17 to 0.66 mm | same | agrees |
| WHB-02 foot: net and gross plastic modulus; collapse loads | 17.971, 25.450 mm3; 734.2, 303.9 N | same | agrees |
| WHB-02 foot, two hinge lines (a), (b), (c) | 0.2011, 0.2350, 0.0309 | 0.201, 0.235, 0.031 | agrees |
| WHB-02 foot, one hinge line | 0.4860, 0.5679, 0.0747 | 0.486, 0.568, 0.075 | agrees |
| Proof test: wheel, WHB-01, WHB-02 | 1177.2 N; 783.4 N, 79.86 kg; 393.8 N, 40.14 kg | 1177 N; 79.9 kg; 40.1 kg | agrees |
| Proof test: share of the collapse load; elastic lift | 0.405 and 0.886; 0.039 mm (flange strip), 0.410 mm (with 988 N/mm under the end screw) | 0.405, 0.886; 0.04 to 0.41 mm | agrees (see C3-06) |

No number differs.

## 2. The mechanism and its two support conditions

**Condition (1), the flange tip bears on the base.**
- A base surface under the flange tip exists as drawn: the flange reaches from Z 239.0 to 266.0 with its lower face at Y 54.1; the base floor (upper face Y 54.0) runs beside the wheel opening from Z 240.0 to the rim at Z 288.0 and goes on beyond X +/-105 (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 69, 84, 256 to 259). Holds.
- Contact at rest: cannot be shown from the files. As modelled the two faces are 0.1 mm apart (same file, line 451: "flange lower face Y 54.1, base upper face Y 54.0 ... 0.1 between them as modelled"). If this gap is real on the part, the tip bears after the strip has turned by 0.46 degrees (lift of the bend line 0.1 mm); until then the reading M-1b applies (522.7 N). This is inside the 0.2 to 0.7 mm of lift that the record itself needs for M-2, so the condition holds for the collapse state. The record does not name the 0.1 mm (C3-02).
- That the base floor carries the prying force (442 N down at the tip, 1405 N up at the screw): cannot be shown from the files; OAMR2-BASE-01 is not calculated (the record says so).

**Condition (2), the bend is held by the web.**
- The top flange is screwed as drawn: 4 x M4 at Z 280.0 into the 1.0 mm return flange of the side panel (same file, lines 75, 80). The axle clamp exists as drawn: D-washer dia 23 x 4 on the wheel side, flange nut M14 x 1.5 on the inside face of the web (line 82). Holds as drawn.
- What cannot be shown from the files: the torque of the axle nut. The calculation of 18 Dec counts no help from this clamp "because the nut torque is not known yet (item E6)" (line 324). Issue 7 counts on it for the twist path and does not say that E6 is open (C3-03). The other path (pair of 42 N through the top flange) needs the side panel fitted; the 1.0 mm panel itself is not calculated.
- The moment to hold is small (6576 Nmm per end strip; 21 MPa in twist; 42 N as a pair). The checker agrees that the 2.0 mm web cannot turn freely and that M-1 is a lower bound, not the mechanism.

**Lower mechanisms looked for by the checker.**

| Mechanism | Number | Lower than 962.3 N |
|---|---|---|
| Other yield line patterns of the end screw (circular 79.0, corner pi m + 2 e1 = 67.5, inner 65.9 mm) | longer than 46.972 mm | no |
| Shear (tearing) of the net section on the screw line at collapse | 12.1 MPa against 80.8 MPa | no |
| Bearing of the rivet nut body in the 1.3 mm plain hole, case (b) x 1.5 | 221 N against 1274 N at yield | no |
| Rivet nut pulled through at the prying force | screw force 1405 N at collapse against the hand estimate 2344 N. M-2 can form only if the pull-out force is at least 1405 N; PASS of case (a) with factor 1.5 needs at least 646 N. No maker value | no, on a hand estimate (C3-08) |
| Hinge line in the base floor in place of H1: the base is a 2.0 mm sheet of the same grade list (DC01 or SPCC, index.json (project record)) with a plain hole dia 8.7 and carries the same couple (1405 N up, 442 N down, 12.5 mm apart). Same line length 46.972 mm, washer ISO 7093-1 - 5 under the base not counted | plastic modulus 38.27 mm3, 5358 Nmm, collapse load **948.7 N: 0.616 (a), 0.515 (b)** | **yes, by 1.4 percent** (C3-01) |
| Case (c) together with 1 g (end screw 234.3 N) | 0.365 on M-2, 0.800 on M-1 | no (C3-09) |

The lowest collapse load found is 948.7 N (base floor hinge, washer not counted; with the washer it is higher, not calculated). Utilisation 0.62 and 0.52: PASS. Repeated yielding: the elastic stress range of case (a), 187.3 MPa, is 0.67 of twice the minimum yield (280 MPa), so after the first bumps the strip works elastically again (C3-10).

## 3. Proof test paper

- Test load and what the mounts see: right (table 1). 120 kg per driven wheel is the load of case (a); the reading of "static share (model value)" as 60 kg is the engineer's and is stated with its basis; the model holds no centre of mass (calculation of 18 Dec, line 132), so no other model value exists.
- Prediction for the test: right. Onset of yield 89.69 kg (printed 89.6, rounded down); 0.405 of the collapse load; no visible bend predicted.
- Values and their origin: from the calculation or from the owner, except the scale range of 150 kg, the reading step of 0.5 kg and the load steps 60, 90, 120 kg, which are the engineer's own choice and are not marked as such (C3-12). The stop limit of 0.5 mm is marked as his choice, but its basis is wrong (C3-06).
- Can the acceptance be looked at as written: "fasteners still tight" yes (paint marks and torque check; the torques other than 4.0 Nm are marked to confirm). "No visible bend": only in part. The bottom flange is hidden from above by the side panel and from below by the base; with the side panel fitted, which the test needs, only the web face in the wheel opening and the two ends of the bracket can be seen. A straight edge cannot lie on the bottom flange (rivet nut bulges and the ends of the M5 x 16 stand 10.7 mm above it). The paper marks the access "to confirm on the delivered unit" (C3-11).
- Safety of the person: see C3-04, C3-05, C3-07.

## 4. Sentences for the register and the decision record

True in every figure (0.61, 0.51, 0.06; 1.33, 1.11; 187 and 157 MPa; 120 kg, 1177 N; 0.74, 0.86, 0.11; 33.5 percent). Not complete: C3-13.

## 5. Findings

| Id | Place | Class | What is wrong | What must be written instead |
|---|---|---|---|---|
| C3-01 | WHB-01.md lines 3, 39, 58, 64, 69 | substantive | "M-2 is the governing one": not shown for the second sheet of the joint. A hinge line in the 2.0 mm base floor through its hole dia 8.7 gives a lower load than H1 in the flange. | Add to I7.3 and I7.4: "If the base floor yields on the screw line in place of the flange (plain hole dia 8.7, same line length, washer under the base not counted) the collapse load is 948.7 N: 0.616 (a), 0.515 (b), PASS. OAMR2-BASE-01 is not calculated beyond this." The owner's two values then read 0.62 and 0.52 for this reading. |
| C3-02 | WHB-01.md lines 34, 64 | substantive | Condition (1) is stated without the fact that the model shows 0.1 mm between flange and base (calculation of 18 Dec, line 451). | Add: "As modelled the flange lower face is 0.1 mm above the base. If this gap is real, the tip bears after a lift of the bend line of 0.1 mm (0.46 degrees); until then M-1b applies (522.7 N). To confirm on the delivered unit: the flange lies on the base at the two end screws after tightening." |
| C3-03 | WHB-01.md lines 59, 60, 65 | substantive | The axle clamp is counted to hold the web; the torque of the axle nut is an open item (E6; calculation of 18 Dec, line 324 counts no help from it for this reason). | Add to condition (2): "The twist path needs the axle nut tightened to a stated torque; this torque is open (item E6, to confirm by the electrical lead). Without it the hold is the pair of 42 N through the top flange and the side panel alone." |
| C3-04 | proof_test_WHB.md lines 32, 89; register_sentences.md line 7 | substantive | "the rated loads of the hub motor wheel ... were not read". The project files hold them (calculation of 18 Dec, line 134); the maker rates the hub motor pair at 120 kg (confirmed in writing by the maker ZLTECH on 24 November 2026). The test puts 240 kg on the pair, 2.0 times this rating. The owner is not told. | Add to section 7 and to the register the rating of the pair by the maker and: "The test load is 120 kg on each hub motor wheel, 240 kg on the pair. Whether the hub motor may carry twice its rated load at standstill for 1 minute is to confirm by the electrical lead with the maker before the test." |
| C3-05 | proof_test_WHB.md lines 23, 32, 88 | substantive | "How much ballast is needed is not known." The mass budget of the project gives the order: robot without payload 109.9 to 112.2 kg with 12.1 kg of arms (calculation of 18 Dec, lines 107, 115), so about 98 to 100 kg without arms (budget, not weighed). The owner is not told what the test means. | Add: "With the budget mass of about 98 to 100 kg without arms the ballast is at least about 140 kg if the castors carry nothing, and more if they carry. The robot then stands with 240 kg or more, twice its maximum mass, on a base floor and on castors that are not calculated for it (castor rating: to confirm on the delivered unit)." |
| C3-06 | proof_test_WHB.md line 52 | substantive | Stop limit 0.5 mm "just above the elastic lift ... 0.04 to 0.41 mm". The 0.41 mm contains the give of the base under the end screw (988 N/mm); a feeler gauge between flange and base does not see it. The gap itself opens elastically by 0.04 mm (389.4 N / 9909 N/mm). A lift of 0.5 mm is inside the 0.17 to 0.66 mm at which the two-hinge mechanism is formed (I7.4): the limit stops the test only when the collapse state is near. | "Stop if the gap between flange and base at an end of the bracket opens by more than 0.15 mm (limit set by the structural engineer; predicted elastic opening 0.04 mm; 0.15 mm is a value a feeler gauge reads) or keeps growing while the load is held." The value is the checker's proposal; the engineer sets it. |
| C3-07 | proof_test_WHB.md lines 29 to 36, 72 | substantive | Unsafe or missing for the person: (1) no wheel chock or brake on a robot that stands on two scales with 140 kg or more of ballast; (2) no rule for the ballast pieces (mass of one piece, fixing against sliding); (3) "lower their packers a little" under a loaded robot puts hands under the base; (4) the record asks for the gap "at the full load" with a feeler gauge, at the bend line, that is in the wheel opening beside the loaded wheel. | Add: "Chock both driven wheels on the scales or apply the brakes. Ballast in pieces that one person can lift (limit by the rules of the workshop), fixed against sliding, placed from the side. Set the height of the castor packers before any ballast is on; change it only with the ballast off. At full load look only; no hand under the base or in the wheel opening; measure the gaps before loading and after unloading." Delete the row "Gap at the full load" or replace the feeler gauge there by a dial gauge read from outside. |
| C3-08 | WHB-01.md lines 37, 52, 96 | minor | The nut mode is given as "does not govern, on a hand estimate" without the limits. | Add: "M-2 forms only if the pull-out force of the M5 rivet nut is at least 1405 N; the PASS of case (a) needs at least 646 N (hand estimate 2344 N, no maker value: to confirm on the delivered unit)." |
| C3-09 | WHB-01.md lines 47, 77 | minor | Case (c) is given for the braking force alone (0.062); braking does not occur without 1 g. | Add: "with 1 g vertical: end screw 234.3 N, 0.365 (M-2), 0.800 (M-1), PASS." |
| C3-10 | WHB-01.md line 92 | minor | The owner accepts local yielding; the record does not say whether it repeats at every bump. | Add: "The elastic stress range of case (a), 187.3 MPa, is below twice the minimum yield (280 MPa): after the first bumps the strip works elastically. Fatigue is not checked." |
| C3-11 | proof_test_WHB.md line 42 | minor | Straight edge "on the bottom flange" and a feeler gauge "at the bend line" at X -106, 0, 106: with the side panel fitted the flange cannot be reached from above, and at the bend line the lower face is the bend radius, not a flat face. | "Look at the web face and at the two ends of the bracket from the wheel opening; measure the gap between flange tip or flange end and the base where a feeler gauge can enter (to confirm on the delivered unit); straight edge on the web only." |
| C3-12 | proof_test_WHB.md lines 29, 31 | minor | Scale range 150 kg, reading step 0.5 kg and the steps 60, 90, 120 kg are the engineer's own choice and are not marked. | Mark them "set by the structural engineer". |
| C3-13 | register_sentences.md lines 7, 11 | minor (with C3-04, C3-05 substantive) | Decision record: names the two conditions and 1.33 / 1.11, not the reading without tip support (1.12 and 0.93), not that OAMR2-BASE-01 under the bracket is not calculated, not that the test does not prove the factor 1.5. Register: lacks the hub motor rating and the ballast (C3-04, C3-05). The papers are dated 19 Dec, the decision 20 Dec; only WHB-01.md line 5 explains it. | Add to the decision record: "... with one hinge line only it would be 1.33 and 1.11 (bend not held) or 1.12 and 0.93 (flange tip not supported); OAMR2-BASE-01 under the bracket is not calculated; the proof test loads the part with case (a) once and does not prove the factor 1.5." Add the two sentences of C3-04 and C3-05 to the register. |

Not checked: the list of brackets in section I7.8 against the sheet index (taken as written), the script of the author line by line, the assembly guide and the open points register themselves (only the sentences offered for them).

INDEPENDENT CHECKER (structural), 19 Dec 2026, 23:50 PC clock

## Second reading

VERDICT: CONFIRMED. The findings C3-01 to C3-13 are closed; every new number is right. XB-01_revB.md (project record): the plate check is CONFIRMED; it does not cover the cheeks, the foot and the 4 screws on ZB-01 as a release statement. The checker computed them: PASS at 3 g with 0.27 kg (S2-01). No number of the papers is wrong.

Read 20 Dec 2026, 00:05 to 00:09 PC clock. States, SHA-256 first 12 digits: 13_Calculations/WHB-01_calculation_issue7.md 76fd44efac6f (361 lines), 13_Calculations/Proof_test_of_the_wheel_mounts.md 415a7fbc0646, register_sentences.md (project record) d14f579c18fb, issue3_calc_out.txt c50368c00a14, XB-01_revB.md (project record) 6918040960ba, dc_distribution_issue3.md (project record) bc734301b3f9 (section 4 read), 13_Calculations/Q28_WHB-02_foot_calculation.md 54b8f6d89d07 (unchanged). First states kept in backup_before_C3 (project record)/ with the hashes of the first reading. Kept issues: WHB-01.md lines 130 to 361 equal line by line to WHB-01_issue6_of_19Dec.md; Q28.md lines 19 to 222 equal to Q28_issue1_of_19Dec.md. Own script: chk3b.py (project record), output `chk3b_out.txt`. The scripts of the author were not run.

### New numbers, recomputed

| Number | Checker | Record | Result |
|---|---|---|---|
| Hinge line H1-B in the base floor: plastic modulus, moment | 38.272 mm3, 5358.1 Nmm | 38.272, 5358 | agrees |
| Collapse load M-2B; prying force; screw force | 948.7 N; 428.6 N; 1377.3 N | 948.7; 429; 1377 | agrees |
| Governing utilisation (a), (b), (c) | 0.6157, 0.5148, 0.0626 | 0.616, 0.515, 0.063 | agrees |
| Case (c) with 1 g (234.3 N): M-2B, M-2, M-1 | 0.3705, 0.365, 0.800 | 0.371, 0.365, 0.800 | agrees |
| Without the factor, M-2B: (a), (b) | 0.4105, 0.3432 | 0.410, 0.343 | agrees |
| 30 kg per mount, M-2B | 0.4627, 0.4381, 0.0471 | 0.463, 0.438, 0.047 | agrees |
| Rivet nut limits | 1404.6 N; 645.9 N | 1405 N; 646 N | agrees |
| WHB-02 foot, hinge line in the base floor (hole dia 5.5) | 19.950 mm3 against 17.971 mm3: the foot governs | same | agrees |
| Proof test: ballast; rating ratio; gap; 0.15 mm against it | 139.9 to 142.2 kg; 2.4 or 2.0; 0.0393 mm; 3.82 times | same | agrees |
| XB-01 plate: 2301 strip; 2304 strip; whole height | 3.43 MPa; 4.74 MPa; 1.69 MPa | 3.43; 4.74 (4.75 in the text); 1.69 | agrees |
| XB-01 plate: pull per rivet nut, 3 g down; sideways stress | 5.81 N, 3.40 N; 1.70, 3.46 MPa | same | agrees |
| XB-01 cheek column, 3 g, each cheek alone: bending, shear, equivalent | 47.8, 21.3, 60.3 MPa | 47.8, 21.3, 60.4 | agrees |

### Findings of the first reading

| Id | State | Where it is closed |
|---|---|---|
| C3-01 | closed | WHB-01.md lines 3, 25, 36, 47 to 52, 62, 79 to 86, 113, 122: mechanism M-2B, 948.7 N, governing 0.616 / 0.515 / 0.063; the owner's 0.61 and 0.51 are kept beside it |
| C3-02 | closed | WHB-01.md line 70: 0.1 mm as modelled, 0.46 degrees, M-1b until then, to confirm on the delivered unit; register_sentences.md lines 8, 13 |
| C3-03 | closed | WHB-01.md line 71: axle nut torque open (item E6); proof_test_WHB.md line 114; register_sentences.md lines 8, 13 |
| C3-04 | closed | proof_test_WHB.md lines 22, 23, 27, 39, 108, 112: 240 kg on the pair against the rating of the pair; question Q32 to the owner; statement of the maker to confirm by the electrical lead; register line 13 |
| C3-05 | closed | proof_test_WHB.md lines 29, 53, 108, 113: 97.8 to 100.1 kg, ballast 139.9 to 142.2 kg, 240 kg or more on base and castors |
| C3-06 | closed | proof_test_WHB.md line 73: 0.15 mm, set by the structural engineer, with the reasoning (0.04 mm predicted, below 0.17 mm) |
| C3-07 | closed | proof_test_WHB.md section 3.1 (7 rules), steps 1, 3, 5, record lines 91 to 95: chocks, ballast pieces, packers set before loading, no hand under the loaded base, feeler gauge before and after only |
| C3-08 | closed | WHB-01.md lines 56, 105 |
| C3-09 | closed | WHB-01.md lines 54, 84 |
| C3-10 | closed | WHB-01.md line 101 |
| C3-11 | closed | proof_test_WHB.md lines 63, 68 |
| C3-12 | closed | proof_test_WHB.md lines 49, 52 |
| C3-13 | closed | register_sentences.md lines 3, 7 to 9, 13, 17: three sentences true and complete; decision record with both missing-condition readings, the base not calculated, the test not proving the factor 1.5 |

### XB-01_revB.md

**What the paper covers.** The plate only (sections 2 and 3): right. Section 4 gives one figure for the cheek column as information and says that it is not a release statement; section 5 says that the cheeks, the screws to ZB-01 and ZB-01 are not checked. The rev A check had its open point at this place (89.9 MPa at 2 g, factor 1.56 against yield, x1_bracket_calc.txt line 40). So the hand check does not cover the cheeks and the 4 screws on ZB-01.

**Computed by the checker.** Same hand model as the rev A check (x1_bracket_calc.txt lines 4, 9, 13 to 33; my routine reproduces its 89.9 MPa, 55.4 MPa and 44.5 N at 2 g with the rev A masses). Rev B masses at 3 g: 2301 with cover 0.19 kg at Y 148.375, 2304 with cover 0.08 kg at Y 208.07, both at the front of the reserved depth (X 46.2, upper bound); bracket 0.526 kg at X -11.9, Y 169.2. Per cheek 11.71 N. Bound (a) of the rev A check: each cheek alone, no help from the plate (upper bound).

| Place | Value at 3 g | Against 93.3 MPa (factor 1.5) | Against 70 MPa (factor 2) | Result |
|---|---|---|---|---|
| Cheek column 28 x 2.0 at Y 92, sideways: bending 47.8 MPa, twist shear 21.3 MPa | 60.3 MPa equivalent | 0.65 | 0.86 | PASS |
| Foot 46.7 x 2.0 at Y 82, sideways: bending 32.4 MPa, shear 11.0 MPa | 37.6 MPa equivalent | 0.40 | 0.54 | PASS |
| Cheek column, down and forward or back (in its plane) | 3.25 and 3.41 MPa | 0.04 | 0.05 | PASS |
| Each of the 4 screws M4 on ZB-01, sideways: tension (moment at the screw row Y 72, lever 8.0 to the lower foot edge) | 70.4 N (63.1 N with the moment taken at Y 82 as in the rev A check); 8.0 MPa on the stress area 8.78 mm2 (handbook value) | far below any screw class | | PASS |
| Each screw, across the screw: down; forward or back | 28.4 N; 38.0 N | carried by friction under the washer and by the shank | | PASS |
| Rivet nut M4 (part 1433711) in the 1.2 mm leg of ZB-01 (index.json (project record): ZB-01 (rev J in package rev 4.5), t 1.2), pull 70.4 N | hand estimate of the pull-out force 774 N (0.5 mm of plain hole left, if countersunk) to 1859 N (1.2 mm); no maker value | 0.14 to 0.06 with factor 1.5 | | PASS on a hand estimate: to confirm on the delivered unit |
| Leg of ZB-01, 1.2 x 58.5, half of the foot moment (model of the rev A check, line 33), information | 40.1 MPa | 0.43 | 0.57 | PASS; ZB-01 is not otherwise calculated |

- The open point of the rev A check is closed by the lighter parts: 60.3 MPa at 3 g is a factor of 2.32 against the minimum yield in the upper bound (a).
- Not in the load, as the paper says: conductors and ring terminals. In bound (a) the cheeks carry a further 0.33 kg at the bars with factor 1.5, or 0.10 kg with factor 2, at 3 g. The mass of the conductors that hang on the bars: to confirm by the electrical lead.
- The height of the bars is an upper bound (32.0 mm reserved depth): to confirm on the delivered unit.
- The check of rev A (x1_bracket_calc.py) was not rerun by its owner; the figures above are a second, independent hand computation, not that rerun.

### New findings of the second reading

| Id | Place | Class | What is wrong | What must be written instead |
|---|---|---|---|---|
| S2-01 | XB-01_revB.md lines 1, 49, 55, 57 | substantive | The PASS of the paper is for the plate; the governing place of the bracket (cheeks) and the 4 screws on ZB-01 carry no release statement. Whoever releases XB-01 (rev B in package rev 4.5) on this paper releases it on the plate alone. | Add to the result line: "Cheeks and screws, independent hand check of 20 Dec (13_Calculations/Independent_check_of_the_calculations_issue3.md, second reading): cheek column 60.3 MPa at 3 g in the upper bound (0.65 of 93.3 MPa, 0.86 of 70 MPa), foot 37.6 MPa, 70.4 N tension and at most 38.0 N across each of the 4 screws M4: PASS. The rerun of x1_bracket_calc.py by its owner is still open." |
| S2-02 | XB-01_revB.md lines 1, 19, 53 | minor | "Conductors ... are not in the load" without a limit. | Add: "In the upper bound the cheeks carry a further 0.33 kg of conductors at the bars with factor 1.5 (0.10 kg with factor 2) at 3 g." |
| S2-03 | XB-01_revB.md lines 1, 41, 42, 45 | minor | 4.75 MPa and 5.82 N in the text, 4.74 MPa and 5.81 N in the table (48.56 / 10.24 = 4.742). | One value: 4.74 MPa (or "4.75, rounded up"); 5.81 N. |
| S2-04 | WHB-01.md lines 17, 72 | minor | "the smallest of the three patterns"; line 41 names four patterns. | "the smallest of the four patterns named in section I7.3". |

Not checked in the second reading: the electrical content of dc_distribution_issue3.md, the hole positions of XB-01 (rev B in package rev 4.5) against the maker drawings, clearances, the scripts of the author line by line.

INDEPENDENT CHECKER (structural), 20 Dec 2026, 00:09 PC clock

## Second reading of the ballast texts

VERDICT: CONFIRMED. Every number in the corrected sentences is derived from the model values or from the mass budget, or is marked as to be measured; "at least about 140 kg" is true for the complete robot without arms by the budget and is stated as a lower limit for the build state of guide step 35; nothing is invented. Three minor remarks on wording (B-01 to B-03), no number affected, no must fix.

Order of the architect of 04:24 (finding GC3-01 of guide_check3.md (project record)). Read 20 Dec 2026, 04:25 to 04:31 PC clock. States, SHA-256 first 12 digits: 13_Calculations/Proof_test_of_the_wheel_mounts.md 4d3b2f210ce6 (133 lines, written 03:34:45), register_sentences.md (project record) 1f9802c9c4cb (21 lines, 03:36:40), issue3_calc.py (project record) 7cec01c74e2f (527 lines, 03:36:41). Unchanged since my second reading: 13_Calculations/WHB-01_calculation_issue7.md 76fd44efac6f, 13_Calculations/Q28_WHB-02_foot_calculation.md 54b8f6d89d07, issue3_calc_out.txt (project record) c50368c00a14. Backups used: backup_before_GC3 (project record) and backup_before_GC3b.

### What was changed (difference against the backups)

- proof_test_WHB.md: line 29 (section 2, "Mass and ballast"), line 113 (section 8, second point), new line 131 (note of the change) and one empty line. The other 129 lines are equal and in the same order.
- register_sentences.md: line 3 (one clause added: "line 13 corrected ...") and line 13 (one passage; 798 characters before it and 538 after it are equal). The other 19 lines are equal.
- issue3_calc.py: lines 19 to 24 (the stamps are fixed values in place of the clock), 393, 477, 495, 504, 514 (text). No input and no formula is changed; lines 177 to 179 (109.9, 112.2, 12.1 and the two subtractions) are as before.
- Rerun of a copy of the script (only line 11, BASE, changed) in gc3 (project record), one process, priority BelowNormal, 9.3 s: the five outputs (WHB-01.md, Q28.md, proof_test_WHB.md, register_sentences.md, issue3_calc_out.txt) are byte-identical to the files as they stand. The files of the author were not touched (time stamps and hashes equal before and after).

### The numbers of the corrected sentences

| Number | Place | Source | Checker |
|---|---|---|---|
| 120 kg (1177 N) per driven wheel, 2 x the static share of 60 kg | proof test lines 29, 131; register line 13 | model value, owner decision 1 | 2 x 60 = 120 kg; 120 x 9.81 = 1177.2 N: agrees with my confirmed value |
| 240 kg on the pair; "240 kg or more, twice its maximum mass of 120 kg" | proof test line 29; register line 13 | 2 x 120 kg | agrees; robot plus ballast = 240 kg plus what the castors carry |
| 109.9 to 112.2 kg without payload, 12.1 kg of arms | proof test line 29 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 115 and 107 | read again: agree |
| 97.8 to 100.1 kg without arms | proof test lines 29, 113, 131 | 109.9 - 12.1; 112.2 - 12.1 | agree |
| 139.9 to 142.2 kg of ballast for the complete robot without arms | proof test lines 29, 131 | 240 - 100.1; 240 - 97.8 (script lines 177 to 179; out file, line "C3-05") | agree |
| "at least about 140 kg" | proof test lines 29, 113; register line 13 | 139.9 kg rounded, with "about" | true, see below |
| guide steps 35, 36, 37 to 49, 50 | proof test lines 29, 113 | guide_check3.md line 27 (GC3-01); the text says that the guide was not read for the paper | agree with that finding word for word; I did not read the guide |
| mass of the robot at step 35, ballast at step 35, rating of the castors | proof test lines 29, 113; register line 13 | no number; "to confirm on the scales", "to confirm on the delivered unit" | right: no value is put in their place |
| rating of the pair, Q32, 0.1 mm, item E6, 140 MPa | register line 13, passages not changed | as in my second reading | unchanged |

Why "at least about 140 kg" holds: the scales under the two driven wheels read 240 kg together; robot plus ballast is 240 kg plus what the castors carry; so the ballast is at least 240 kg minus the mass of the robot. For the complete robot without arms this is 139.9 to 142.2 kg by the budget (the budget is not weighed and holds 33.8 kg of assumed values in the lighter configuration, issue 5 line 115; with the re-read values of issue 5 line 130 it is 139.2 to 141.5 kg, still "about 140 kg"). At step 35 the robot is lighter than this figure, so the ballast is more than this: "at least about 140 kg" is a lower limit there, and each of the three places says so (line 29: "stays true as a lower limit"; line 113: "as a lower limit, more at this build state"; register line 13: "as a lower limit ... the ballast is more").

The sentence "the mass budget ... is listed by kind of part and not by module" (line 29) is true: issue 5 lines 100 to 117.

For information only, not a value for the papers: the budget row "Lift column" is 10.0 kg (assumed value, issue 5 line 108), and the guide check places the lift test in step 37, inside the steps of the upper module. If the lift column is part of what is missing at step 35, the ballast is about 150 kg or more by the same budget. This is not checked against the guide. The papers are right to state no number: to confirm on the scales. The ballast at hand should allow for it.

### Remarks (minor, no number affected)

| Id | Place | Class | What is wrong | What must be written instead |
|---|---|---|---|---|
| B-01 | proof_test_WHB.md line 50 (section 3.2, step 2); same root in lines 29 and 113 ("to confirm on the scales") | minor | "(this is also the first weighing of the robot without arms)" was not corrected with GC3-01. At step 35 the robot is also without the cover and the upper module, and the two scales under the driven wheels read the wheel loads only: with the castors on their packers their sum is not the mass of the robot. A reader could file the sum as the mass of the robot without arms (budget 97.8 to 100.1 kg). The test itself is not touched: its load is the scale reading. | "(the two readings are the loads on the driven wheels at this build state: arms, cover and upper module not fitted; their sum is the mass of the robot only if the castors carry nothing)" |
| B-02 | register_sentences.md line 13 | minor | "lighter than the budget figure": the figure is no longer in the sentence (the state before named "about 98 to 100 kg without arms"), and the register sentence stands alone. | "lighter than the budget figure of the complete robot without arms (97.8 to 100.1 kg)" |
| B-03 | proof_test_WHB.md line 53 (section 3.2, step 5) and line 108 (section 7) | minor | Both keep "at least about 140 kg" without the words on the build state. True as a lower limit, and line 53 points to section 2; a fitter who reads step 5 alone plans too little ballast. | Line 53: add "and more at this build state (section 2)". |

Not checked in this reading: the guide (its step numbers and the words of its step 35), the register and decision texts outside register_sentences.md (project record), the mass budget itself.

INDEPENDENT CHECKER (structural), 20 Dec 2026, 04:31 PC clock

## Third reading

VERDICT: CONFIRMED. Both text corrections are true against the calculation and against my own check. No figure, no load case and no result of the calculation changed. No must fix. Five minor remarks (T-01 to T-05).

Order of the architect of 20 Dec 2026, read 06:41 to 06:47 PC clock. I changed nothing but this appendix. States, SHA-256 first 12 digits: whb01_statement_short.txt (project record) cf87e755ed24 (written 06:39:22; backup ceb381ef9c1b), 13_Calculations/WHB-01_calculation_issue7.md e925bd6cd9f7 (362 lines, written 06:40:09; backup 76fd44efac6f, which is the state of my second reading), RELEASE_VERDICT_rev4.5.md (project record) aedd2ad3998c, whb01_statement.txt (project record) 185f8bdb90f7, issue3_calc_out.txt (project record) c50368c00a14 (same content as before), XB-01_revB.md (project record) 6918040960ba (not changed).

### A. Short statement on the wheel bracket (finding R3A-04 of the reader)

Compared by script with the backup: 418 characters before and 615 after are equal; the only difference is one clause of 305 characters at the end of sentence 2. The statement still has 6 sentences.

| Half of the new clause | Calculation WHB-01 issue 7 and my check | Result |
|---|---|---|
| "0.62 and 0.52 are the figures of the lowest collapse mechanism found" | Mechanism M-2B, collapse load 948.7 N per end screw: 0.6157 in the 2 g case, 0.5148 in the case with side load (out file, lines "C3-01"); printed 0.616 and 0.515 in section I7.8. It is the lowest mechanism found while both support conditions hold. | true |
| "with one hinge line in the floor of the base under the flange" | M-2B has two hinge lines: one at the bend of the bracket, one on the screw line, taken in the 2.0 mm floor of the base under the flange (plastic modulus 38.272 mm3 against 39.495 mm3 of the flange). | true |
| "(found by the independent check)" | Finding C3-01 of my first reading, in this file. | true |
| "0.61 and 0.51, the figures that the owner of the design named" | Decision 1 of the owner, as quoted in the proof test paper: "your values 0.61 and 0.51". | true |
| "are those of the mechanism with both hinge lines in the bracket itself" | Mechanism M-2, collapse load 962.3 N: 0.6070 and 0.5075. | true |

Same statement as the other two places:
- Line 8 of RELEASE_VERDICT_rev4.5.md (project record) has the same five facts in the same sense: 0.62, 0.52 and 0.06 on the lowest collapse mechanism found, two hinge lines, one of them in the floor of the base under the flange, found by the independent check, and 0.61 and 0.51 with both hinge lines in the bracket itself.
- Open point OP-148 is fed by whb01_statement.txt (project record) (record doc_k_changes_issue3.md, line 519). That text has the same facts with three places: 0.616, 0.515 and 0.063 on the mechanism with the hinge line of the screw line in the floor of the base, 948.7 N, and 0.607 and 0.507 with both hinge lines in the bracket itself. I compared with this source text; I did not read the rendered register.

The whole statement, sentence by sentence: sentence 1 is the criterion of the owner in his words. Sentence 2 gives the figures of the calculation and names both mechanisms. Sentence 3 says that it is a hand calculation with two hinge lines and that it holds under two conditions that are not proven on a built robot. Sentence 4 is the decision of the owner, with geometry and revision unchanged. Sentence 5 is the proof test as the owner ordered it. Sentence 6 points to the calculation. No sentence says more than the calculation proves.

### B. Calculation paper WHB-01, section I7.8 (finding R3A-01 of the reader)

| Check | How | Result |
|---|---|---|
| The three places are the only differences to the backup | Line compare by script, old 361 lines against new 362. Line 9: one clause added (463 characters before and 598 after are equal). Old line 116, the table row of HSP-01 rev B, is gone. New line 119 is the sentence on HSP-01 rev B, with one empty line. Old line 120 is new line 121, the sentence on the other brackets. Every other line is equal and in the same order. | confirmed |
| No figure, load case or result changed | The changed lines hold no figure of the calculation. The out file of the script and the three other papers that the script writes (Q28.md, proof_test_WHB.md, register_sentences.md) are byte-identical to their backups. In the script only the lines of these three texts and one new stamp changed (lines 25, 221, 326, 328 of the new script). | confirmed |
| The list of wheel mounts is still complete | The wheel load goes from the axle into the outboard and the inboard wheel bracket, from there into the floor of the base and through the lugs into the arch. The table still holds these four parts and the castor plates with their screws. I read the names of the 21 sheet metal parts of the change list: no other part is a wheel mount. See remark T-05 for the tyre guard. | confirmed |
| The sentence on HSP-01 rev B is true | Change list, row HSP-01: revision B, flat plate of aluminium EN AW-5754 2.0 mm, carries the USB hub in the rear module of the lift-top enclosure on 4 standoffs. A plate at that place carries no wheel load. The sentence holds no state word. | true |
| The sentence on XB-01 (rev B in package rev 4.5) is true | Change list, row XB-01: revision B, bracket for the DC bus bars, carries the two bus bars Blue Sea Systems 2301 and 2304. The paper XB-01_revB.md (project record) is the hand check of the plate under the two bus bars, as the sentence says, and it is not a check under the criterion of the owner for wheel mounts. The sentence holds no state word. | true |
| The clause in the header (line 9) | Dated 06:40, file written 06:40:09; "no figure changed" is true. See remark T-03. | true |

### Remarks of the third reading (all minor, no must fix)

| Id | Place | What I see | What could be written |
|---|---|---|---|
| T-01 | Short statement, sentence 2 | "the lowest collapse mechanism found" is true while both support conditions hold; sentence 3 names the two conditions. With one condition missing a mechanism with one hinge line is lower (1.33 and 1.11, or 1.12 and 0.93). These figures stand in line 8 of the verdict paper and in OP-148, not in the short statement. | No change needed. If wanted: "the lowest collapse mechanism found under the two conditions named below". |
| T-02 | Short statement, sentence 2; the same in line 8 of the verdict paper | 0.52 is the calculated 0.5148, printed 0.515 with three places and then rounded up. Plain rounding of 0.5148 gives 0.51, the same as the figure of the owner. The printed figure is on the safe side. | No change needed. |
| T-03 | WHB-01.md, line 9 | The clause says "two part names in section I7.8 corrected". The change also takes one row out of the table and adds one sentence that points to the hand check of the bus bar bracket. | "the row of HSP-01 rev B taken out of the table of section I7.8, the name of XB-01 (rev B in package rev 4.5) corrected and its hand check named" |
| T-04 | WHB-01.md, line 121 | The sentence points to XB-01_revB.md for the plate. That paper is not changed since my second reading: the cheeks, the foot and the 4 screws of the bus bar bracket are not in it; they are computed in my second reading (finding S2-01). The sentence is true as worded, because it names the plate only. | If wanted, add: "cheeks, foot and the 4 screws M4: independent hand check, 13_Calculations/Independent_check_of_the_calculations_issue3.md, second reading". |
| T-05 | WHB-01.md, section I7.8 | OAMR2-WHB-03, the tyre guard, has a number of the same family as the two wheel brackets and is not named in the section. By its name it is a guard on the outboard wheel bracket and no wheel mount. This is not new with this correction. | One clause in the sentence on the other parts: "the tyre guard OAMR2-WHB-03 is a guard, carries no wheel load and is not of this kind" (to confirm by the structural engineer on the model). |

Not checked in this reading: the rendered papers of the package that take the short statement at run time, the rendered open points register, the model.

INDEPENDENT CHECKER (structural), 20 Dec 2026, 06:47 PC clock
