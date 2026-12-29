> State in package rev 4.6 issue 7 of 28 December 2026: paper of package rev 4.5 issue 3, carried with its text unchanged. Package rev 4.6: the calculation and its result stand. The first-build check of the wheel mounts is a check at rated load (decision A9 of the owner of the design of 21 December 2026; Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md of this folder): each driven wheel carries 60.00 kg in A1 and in B1 for 1 minute. That paper states on this calculation: "It reaches the static share that the calculation assumes (1.000 of 60 kg in A1 and 1.000 in B1, with the castors carrying nothing). It reaches 0.500 (A1) and 0.500 (B1) of case (a) (vertical 2 g) and does not load the bracket with case (a)." Where this paper names the proof test with 120 kg on each driven wheel, that is the state of package rev 4.5 issue 3. Calculation of the structural engineer of the design team for the load cases of the owner of the design, taken into the package as written. Hand calculation, no plate model, no test. A file name marked "project record" is a file of the design team outside this package; the calculation WHB-01 of 18 Dec 2026 (issue 5) is an earlier issue and is not part of the package; the calculation WHB-01 of this folder is issue 7, written under the acceptance criterion that the owner of the design set on 20 December 2026, and it keeps issue 6 of 19 Dec 2026 inside as the earlier issue.

> Package rev 4.6, material of the sheet steel parts: this paper is history and stays word for word. Statement of the structural engineer of the design team: the calculation was made with a yield of 140 MPa and is not recalculated; it stays valid with the sheet steel of package rev 4.6 (2.0 mm: S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required; minimum yield 235 MPa or more). Table of the yield value of each calculation: sheet_parts_yield_used.csv (project record).

Acceptance criterion of the owner of the design (owner decision 1 on question Q1, quoted in full): "Q1 WHB-01: option 5. This is an R&D laboratory robot. The acceptance criterion for WHB-01 and every bracket of the same kind is a safety factor of 1.5 against plastic collapse, with local yielding at the bump case accepted. WHB-01 (R12 in package rev 4.5) at 2.0 mm is released as it is (your values 0.61 and 0.51). Record it as owner decision with the calculation, and add a first-build proof test to the assembly manual and the open points: on the first robot, before the arms are fitted, load each driven wheel with 2 x its static share (model value) for 1 minute, then check that WHB-01 shows no visible bend and that its fasteners are still tight. No geometry change."

Result under this criterion: PASS. Governing value of this calculation, with safety factor 1.5 and the real load split of the model: utilisation 0.616 in case (a), 0.515 in case (b) and 0.063 in case (c) (0.62 and 0.52 rounded up), against the lowest plastic collapse load calculated, 948.7 N per end screw: mechanism with two hinge lines, one at the bend of the bracket and one on the screw line in the 2.0 mm floor of OAMR2-BASE-01 under the flange (found by the independent check; OAMR2-BASE-01 is not otherwise calculated). With both hinge lines in OAMR2-WHB-01 (R12 in package rev 4.5) itself the values are 0.607, 0.507 and 0.062: these are the owner's two values 0.61 and 0.51. By my judgement the mechanism with two hinge lines is the governing one (section I7.4); it holds under two support conditions that are stated there and are not proven by a test. If one of the two conditions is missing, the figures are 1.329 and 1.111 (bend not held) or 1.117 and 0.934 (flange tip not supported): case (a) is then above 1.00.

State: OAMR2-WHB-01 (R12 in package rev 4.5), 2.0 mm, released as it is by owner decision of 20 December 2026 (date as given in the order for issue 3). No geometry change. A first-build proof test is ordered by the same decision: 13_Calculations/Proof_test_of_the_wheel_mounts.md.

# OAMR2-WHB-01 outboard wheel bracket, (R12 in package rev 4.5), 2.0 mm: calculation WHB-01, issue 7

Issue 7, written 19 Dec 2026, 23:41 PC clock; corrected 20 Dec 2026, 00:02 PC clock after the independent check (13_Calculations/Independent_check_of_the_calculations_issue3.md, findings C3-01 to C3-03 and C3-08 to C3-10: one more mechanism, two facts on the two support conditions, three additions; no number of the first state is changed, the governing value moves from 0.607 and 0.507 to 0.616 and 0.515; the first state is kept as WHB-01_issue7_2341.md (project record)); two part names in section I7.8 corrected 20 Dec 2026, 06:40 PC clock (finding R3A-01 of reader3_A.md (project record); no figure changed). It adds the plastic collapse check under the owner's criterion (sections I7.1 to I7.8) in front of issue 6. Issue 6 of 19 Dec 2026 follows below without any change (SHA-256 of the kept copy the calculation WHB-01, issue 6 of 19 Dec 2026 (earlier issue, project record), first 12 digits: 6fe4ee009c6d); its first-yield results stay in the file as information, and its verdict "FAIL" is the verdict under the earlier criterion (safety factor 1.5 on first yield), which the owner's decision replaces. Script of issue 7: issue3_calc.py (project record), numbers: issue3_calc_out.txt (project record). Hand formulas, no plate model, no test.

## I7.1 What is checked, and with which inputs

Loads, load split and geometry are those of issue 6 without change: 120 kg, castors ignored, 60 kg per driven wheel (588.6 N); one OAMR2-WHB-01 and one OAMR2-WHB-02 per wheel, WHB-01 carries 66.5 percent; cases (a) vertical 2 g, (b) vertical 1 g plus side 0.5 g of the wheel load at the tyre contact, (c) braking 0.5 g along X at the axle; split between the three foot screws by stiffness, 49.7 percent on each end screw (range 45.7 to 49.7 percent; the upper end is used). Load on one end screw: 389.4 N (a), 325.6 N (b), 39.6 N (c).

New in issue 7 is the resistance: the plastic collapse load of the flange strip at an end rivet nut in place of first yield. Material: DC01, minimum yield 140 MPa (lower end of the range of the grade; source as in issue 6, section 6: the standard EN 10130 itself was not read). Plastic moment of the 2.0 mm sheet per length: 140 x 2.0^2 / 4 = 140 Nmm per mm.

The strip (issue 6, section 3; the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 181 to 183, 211): the end rivet nut M5 at X +/-106, Z 253.5; the bend 12.58 mm from the screw axis (lever arm m, taken to 0.8 x the bend radius in front of the web face); the flange tip 12.5 mm beyond the screw axis (n); working width of the end strip 46.972 mm (yield line length of EN 1993-1-8 table 6.4 for an end screw, the smallest of the three patterns: 2 m + 0.625 e + e1), from X 73.0 to the flange end at X 120.

## I7.2 The two hinge lines and their plastic moments

| Hinge line | Where | Length | Section | Plastic modulus | Plastic moment |
|---|---|---|---|---|---|
| H1 | on the screw line (Z 253.5), parallel to the bend, through the countersunk rivet nut hole | 46.972 mm | net: 2.0 mm thick, less the hole dia 7.1 and its countersink dia 8.5 x 0.7 on the lower face | 39.495 mm3 (plastic neutral axis 1.006 mm above the lower face; net area 79.25 mm2) | 5529 Nmm |
| H2 | at the bend (12.58 mm from the screw line) | 46.972 mm | gross: 46.972 x 2.0^2 / 4 | 46.972 mm3 | 6576 Nmm |
| H1-B | in the floor of OAMR2-BASE-01 under the flange, on the same screw line, through its plain foot screw hole dia 8.7 (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 259) | 46.972 mm (the same length is taken) | net: (46.972 - 8.7) x 2.0^2 / 4; the washer ISO 7093-1 - 5 under the base is not counted; sheet 2.0 mm, grade DC01 or SPCC as read by the independent check from index.json (project record); minimum yield 140 MPa taken as for DC01 (for SPCC no minimum yield was read: to confirm with the mill certificate) | 38.272 mm3 | 5358 Nmm |

Check of the section routine: with the same hole geometry it gives the elastic net W of issue 5 (26.1542 against 26.1546 mm3 for the end strip, 38.8031 against 38.8031 mm3 for the centre strip). The net plastic modulus 39.49 mm3 agrees with the value of the independent check of 19 Dec (39.50 mm3).

## I7.3 The mechanisms looked at

The strip between H1 and H2 turns as a rigid piece when the web lifts the bend line by d: angle d / m. Work of the load on one end screw F x d = (sum of the plastic moments of the hinge lines that turn) x d / m.

| Mechanism | Hinge lines | Support condition it assumes | Collapse load per end screw |
|---|---|---|---|
| M-2: two hinge lines | H1 and H2 | (1) the flange tip bears on the base, so that the flange stays flat at the screw line (prying force 442 N at collapse, the screw then carries 1405 N); (2) the bend is held against turning with the plastic moment of the sheet, 6576 Nmm per end strip, by the 2.0 mm web and what holds the web | (5529 + 6576) / 12.58 = **962.3 N** |
| M-2B: two hinge lines, the one on the screw line in the base floor | H1-B and H2 | as M-2; the base floor carries the same couple as the flange (screw force up, prying force down, 12.5 mm apart) and yields on the screw line before the flange does (prying force 429 N at collapse, screw force 1377 N) | (5358 + 6576) / 12.58 = **948.7 N** |
| M-1: one hinge line on the screw line | H1 only | (1) as above; the bend is a free pin: the web turns with the flange without any resistance | 5529 / 12.58 = **439.5 N** |
| M-1b: one hinge line at the bend | H2 only | the bend is held as in M-2; the flange tip finds no support, the screw line is a pin (no prying) | 6576 / 12.58 = 522.7 N |
| M-N: hinge line at the bend and the rivet nut pulled out | H2, nut | the rivet nut gives way at the hand estimate of its pull-out force, 2344 N (no maker value) | (6576 + 12.5 x 2344) / (12.58 + 12.5) = 1430 N |

Other patterns: the circular pattern round the nut (length 2 pi m = 79.0 mm), the corner pattern (pi m + 2 e1 = 67.5 mm, named by the independent check) and the pattern of an inner screw (4 m + 1.25 e = 65.9 mm) are longer than 46.972 mm and give higher loads. A hinge line in the web at the bend in place of H2 has the same plastic moment per length (2.0 mm, no hole there). The whole flange with its three strips does not give less than the end strips, because the centre screw carries 0.6 percent only.

Utilisation = 1.5 x load on the end screw / collapse load:

| Load basis | Case | Load on one end screw | M-2B, two hinge lines, the one on the screw line in the base floor | M-2, two hinge lines in the bracket | M-1, one hinge line on the screw line | M-1b, one hinge line at the bend |
|---|---|---|---|---|---|---|
| Real load split of the model (WHB-01 66.5 percent) | (a) vertical 2 g | 389.4 N | 0.616 PASS | 0.607 PASS | 1.329 FAIL | 1.117 FAIL |
| Real load split of the model (WHB-01 66.5 percent) | (b) vertical 1 g plus side 0.5 g | 325.6 N | 0.515 PASS | 0.507 PASS | 1.111 FAIL | 0.934 PASS |
| Real load split of the model (WHB-01 66.5 percent) | (c) braking 0.5 g along X | 39.6 N | 0.063 PASS | 0.062 PASS | 0.135 PASS | 0.114 PASS |
| Owner's assumption of 19 Dec, 30 kg per mount (information) | (a) vertical 2 g | 292.6 N | 0.463 PASS | 0.456 PASS | 0.999 PASS | 0.840 PASS |
| Owner's assumption of 19 Dec, 30 kg per mount (information) | (b) vertical 1 g plus side 0.5 g | 277.1 N | 0.438 PASS | 0.432 PASS | 0.946 PASS | 0.795 PASS |
| Owner's assumption of 19 Dec, 30 kg per mount (information) | (c) braking 0.5 g along X | 29.8 N | 0.047 PASS | 0.046 PASS | 0.102 PASS | 0.085 PASS |

Case (c) does not occur without the weight of the robot. Braking 0.5 g together with 1 g vertical: load on an end screw 234.3 N, utilisation 0.371 (M-2B), 0.365 (M-2), 0.800 (M-1): PASS.

Without the factor 1.5 the load on an end screw is 0.410 (a) and 0.343 (b) of the collapse load of M-2B, 0.405 (a) and 0.338 (b) of the collapse load of M-2, and 0.886 (a) and 0.741 (b) of the load of M-1. Mechanism M-N: 0.408 (a), 0.341 (b); it does not govern, on a hand estimate of the pull-out force. The limits for this force: M-2 forms only if the pull-out force of the M5 rivet nut is at least 1405 N; the PASS of case (a) needs at least 646 N (hand estimate 2344 N, no maker value: to confirm on the delivered unit).

## I7.4 On which mechanism the owner's values rest, and which one the part can form

**The two values 0.61 and 0.51 named by the owner rest on mechanism M-2 (two hinge lines), with both support conditions (1) and (2), the real load split of the model and 49.7 percent of the uplift on each end screw.** They are 0.607 and 0.507 here. Mechanism M-1 (one hinge line) gives 1.329 and 1.111: 1.33 and 1.11 in the report of the independent check, FAIL.

**Governing value.** If the base floor yields on the screw line in place of the flange (M-2B: plain hole dia 8.7, same line length, washer under the base not counted) the collapse load is 948.7 N: 0.616 (a), 0.515 (b), 0.063 (c), PASS. The owner's two values then read 0.62 and 0.52 (rounded up). This is the lowest collapse load calculated, 1.4 percent below M-2, and I state it as the governing value of this calculation. The hinge line H1-B lies in OAMR2-BASE-01; OAMR2-BASE-01 is not calculated beyond this.

My judgement: **the mechanism with two hinge lines (M-2, or M-2B with its hinge line of the screw line in the base floor) is the mechanism the joint can physically form, and it is the governing one for a collapse.** Reason:
- A collapse needs a mechanism. With one hinge line on the screw line the strip can turn only if the bend turns freely with it, that is if the web tilts about the bend line without resistance. The web cannot do that: it is clamped square on the axle by the flange nut M14 and the D-washer at X 0, it is one piece with the top flange, and the top flange is screwed to the side panel (4 x M4). So before the strip can turn far, the bend takes moment, up to the plastic moment of the sheet. M-1 is therefore not a collapse load of the part; it is the load at which the section on the screw line would be fully plastic if the web gave no help at all. It is a safe lower bound, not the mechanism.
- The moment at the bend, 6576 Nmm per end strip, can be carried in two ways, either of which is enough by a hand estimate (low accuracy, no plate model): as a pair of horizontal forces of 42 N on the two flanges (web span 157.2 mm; the top flange hands it to the side panel screws), or as twist of the bracket between the end screw and the axle clamp (open C section, J = 625 mm4, shear stress 21 MPa, twist 0.8 degrees over 106 mm).
- The hold at the bend is elastic, not rigid. With the elastic split of the independent check of 18 Dec (factor 0.87 on the screw line) the section on the screw line is fully plastic at 505 N per end screw; from there to 962 N the bend moment grows while the strip turns by about 0.8 to 3.0 degrees (twist of the bracket; web strip alone with the top held), that is a lift of the bend line of about 0.2 to 0.7 mm. DC01 has an elongation A80 of at least 28 percent (issue 6, section 6), so this rotation is available. The collapse load of M-2 is thus reached with a local permanent set of some tenths of a millimetre at the two end rivet nuts. This is the local yielding that the owner accepts.

What the result needs, and what is not proven:
1. Condition (1), support of the flange tip: the base floor beside the end screw has to carry the prying force (442 N at collapse, 269 N at 1.5 x case (a)). At the end screws the floor of OAMR2-BASE-01 goes on beyond the wheel opening (X beyond +/-105); OAMR2-BASE-01 itself is not calculated as a plate: that its floor at the corner of the wheel opening carries the uplift of the end screw and the prying couple is assumed, apart from the hinge line H1-B above. As modelled the flange lower face is 0.1 mm above the base (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 451). If this gap is real, the tip bears after a lift of the bend line of 0.1 mm (0.46 degrees); until then M-1b applies (522.7 N). To confirm on the delivered unit: the flange lies on the base at the two end screws after tightening. If the tip found no support at all, M-1b would apply: 1.117 (a), 0.934 (b), case (a) above 1.00.
2. Condition (2), hold of the bend: needs the bracket assembled as in the model (axle nut tight, top flange screwed to the side panel). The twist path needs the axle nut tightened to a stated torque; this torque is open (item E6, to confirm by the electrical lead; the calculation of 18 Dec counted no help from this clamp for that reason, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 324). Without it the hold is the pair of 42 N through the top flange and the side panel alone; the 1.0 mm side panel is not calculated. If the web gave no hold at all, M-1 would apply: 1.329 and 1.111.
3. The yield line length 46.972 mm and the split 49.7 percent are those of issue 6 (hand estimates checked on 18 and 19 Dec). The yield line method gives an upper bound of the collapse load for the pattern chosen; the pattern is the smallest of the three of EN 1993-1-8 table 6.4.
4. No test and no plate model. The first-build proof test of the owner's decision loads the part with case (a) once; it shows whether the part bends visibly at that load, it does not prove the factor 1.5.

So the governing mechanism gives 0.616 and 0.515 (0.607 and 0.507 with both hinge lines in the bracket), below 1.00: PASS under the owner's criterion. The owner should know that the same part is at 1.329 and 1.117 in case (a) if one of the two support conditions is missing; without the factor 1.5 it stays below the collapse load in every one of these readings (0.886 for M-1, 0.745 for M-1b).

## I7.5 Result under the owner's criterion

| Case | Load on one end screw | Governing collapse load (M-2B) | Utilisation with factor 1.5 | Result | For comparison: both hinge lines in the bracket (M-2, 962.3 N) |
|---|---|---|---|---|---|
| (a) vertical 2 g | 389.4 N | 948.7 N | 0.616 | PASS | 0.607 |
| (b) vertical 1 g plus side 0.5 g | 325.6 N | 948.7 N | 0.515 | PASS | 0.507 |
| (c) braking 0.5 g along X | 39.6 N | 948.7 N | 0.063 | PASS | 0.062 |
| (c) together with 1 g vertical | 234.3 N | 948.7 N | 0.371 | PASS | 0.365 |

With the owner's first assumption of 30 kg per mount (information): 0.463, 0.438, 0.047 (M-2B); 0.456, 0.432, 0.046 (M-2).

## I7.6 Local yielding

Elastic stress at the net section of the end strips (issue 6, section 4, unchanged) against the minimum yield of 140 MPa:

| Case | Real load split of the model | 30 kg per mount (information) |
|---|---|---|
| (a) vertical 2 g | 187.3 MPa, above the minimum yield (1.34 x) | 140.7 MPa, just above (1.005 x) |
| (b) vertical 1 g plus side 0.5 g | 156.6 MPa, above the minimum yield (1.12 x) | 133.3 MPa, below |
| (c) braking 0.5 g along X | 19.1 MPa, below | 14.3 MPa, below |
| at rest, 1 g | 93.7 MPa, below | 70.4 MPa, below |

In cases (a) and (b) the elastic stress at the two end rivet nuts is above the minimum yield: local yielding of the flange surface on the screw line is calculated there, in the vertical case from 1.49 g on. The owner accepts it ("with local yielding at the bump case accepted"). It is local: at the load of case (a) the section on the screw line is not yet fully plastic (0.886 of M-1). If the delivered sheet has a yield of 188 MPa or more (187.3 MPa by calculation, rounded up; the range of the grade is 140 to 280 MPa), no yielding is calculated at all.

Does it repeat at every bump? The elastic stress range of case (a), 187.3 MPa, is below twice the minimum yield (280 MPa): after the first bumps the strip works elastically. Fatigue is not checked.

## I7.7 Fixings (restated from issue 6, unchanged)

Screws ISO 4762 M5 x 16 class 8.8, rivet nuts M5 GESIPA 1433712, bearing in the sheet, with safety factor 1.5 on the ratings and full prying (issue 6, sections 4.1 and 4.3): largest utilisation 0.50 in case (a), 0.42 in case (b), 0.12 in case (c): PASS. Rows of case (a): rivet nut pull-out of the 2.0 mm sheet 781 N against 1563 N (0.50; hand estimate 2344 N, no maker value: to confirm on the delivered unit); rivet nut thread 781 N against 7667 N (0.10); screw in tension 781 N against 6059 N (0.13); bearing of the axle in the web 0.42. Nothing in these rows changes with the owner's criterion. Limits for the pull-out force of the rivet nut under the collapse check: section I7.3 (1405 N for M-2 to form, 646 N for the PASS of case (a)).

## I7.8 Every bracket of the same kind

Brackets of the model that are wheel mounts or carry the wheel load (sheet index index.json (project record), titles):

| Part | What it does | Result under the owner's criterion |
|---|---|---|
| OAMR2-WHB-01 (R12 in package rev 4.5), outboard wheel bracket, 2.0 mm, 2 per robot | carries 66.5 percent of the load of a driven wheel | calculated here: 0.616, 0.515, 0.063, PASS (M-2B, governing); 0.607, 0.507, 0.062 with both hinge lines in the bracket (M-2). First yield: 2.01, 1.68, 0.20 (issue 6, information) |
| OAMR2-WHB-02 (R7 in package rev 4.5), inboard wheel bracket, 2.0 mm, 2 per robot | carries 33.5 percent; foot on the base, lugs on the arch | foot calculated (13_Calculations/Q28_WHB-02_foot_calculation.md): it passes first yield already, 0.74, 0.86, 0.11 (owner decision 2: load share of the model). Against plastic collapse with factor 1.5, outer strip, equal quarters: 0.201, 0.235, 0.031 with two hinge lines and 0.486, 0.568, 0.075 with one: PASS in both. A hinge line in the base floor through its plain hole dia 5.5 does not give less here (19.95 against 17.97 mm3 of the foot). Web and lugs as sheet: not calculated (lug fixings: Q28.md) |
| OAMR2-ARCH-01 (R8 in package rev 4.5), centre bracket (arch), 2.0 mm, 1 per robot | takes the four lug screws of each OAMR2-WHB-02 | not calculated as a part. Only the bearing of the lug screws in its 2.0 mm wall is in Q28.md (PASS) |
| Castor plates (purchased) and their 16 screws | carry the castor loads into OAMR2-BASE-01, no bracket | fixings calculated in 13_Calculations/Q27_castor_screws_calculation.md (PASS, first yield and ratings); the castor is a purchased part, not calculated |
| OAMR2-BASE-01 (R12 in package rev 4.5), base | not a bracket; the floor under the wheel mounts and castors | not calculated |

HSP-01 rev B is the plate of the USB hub (flat plate of aluminium EN AW-5754, 2.0 mm; change list, row HSP-01): it is not a wheel mount and not a bracket of this kind, it carries no wheel load, and it is not calculated here.

The other brackets of the sheet index (tower frame TW-01, electronics bridge ELB-01, drive bridge ZB-01, supports, resistor bracket, bracket XB-01 (rev B in package rev 4.5) of the two DC bus bars Blue Sea Systems 2301 and 2304, breaker rail bracket) do not carry wheel load; they are not of this kind and are not calculated under the owner's criterion. The plate of XB-01 (rev B in package rev 4.5) under the two bus bars is checked by hand in XB-01_revB.md (project record) (issue 3 work, for rev B); that paper is not a check under the owner's criterion for wheel mounts.

Result for the release: OAMR2-WHB-01 (R12 in package rev 4.5) (2.0 mm) is released as it is by owner decision of 20 December 2026; under the owner's criterion (safety factor 1.5 against plastic collapse, local yielding accepted) it is at 0.616 (a), 0.515 (b), 0.063 (c), PASS, on the mechanism with two hinge lines with the hinge line of the screw line taken in the base floor (0.607, 0.507, 0.062 with both hinge lines in the bracket: the owner's 0.61 and 0.51); local yielding at the two end rivet nuts is calculated in cases (a) and (b) and is accepted by the owner; the first-build proof test of 13_Calculations/Proof_test_of_the_wheel_mounts.md is open.

Structural engineer, 20 Dec 2026

---

# Issue 6 of 19 Dec 2026, unchanged: first-yield check with safety factor 1.5 (information; replaced as the acceptance criterion by the owner decision above)

FAIL: OAMR2-WHB-01 at 2.0 mm does not pass the owner's cases (a) and (b) with safety factor 1.5 (net section of the end flange strips at the rivet nut holes, load split by stiffness: utilisation 2.01 and 1.68 with the real load split of the model, 1.51 and 1.43 with the owner's 30 kg per mount; case (c) passes with 0.20), the fixings pass in every case, and no addition of fasteners in the existing flanges can be shown by calculation to make cases (a) and (b) pass: stop item for the owner of the design.

# OAMR2-WHB-01 outboard wheel bracket, (R12 in package rev 4.5), 2.0 mm: owner's load cases, safety factor 1.5

Calculation WHB-01, issue 6 of 19 Dec 2026. It replaces issue 5 of 18 Dec 2026, which is kept unchanged as the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) (121 kg, safety factor 2). The geometry is the measured geometry of issue 5; nothing was measured again. Script: issue2_calc.py (project record), numbers: issue2_calc_out.txt (project record). Hand formulas, no plate model, no test.

## Owner decisions used (final, as given to the structural engineer on 19 Dec 2026)

- This is an R&D laboratory robot, not industrial equipment.
- Robot mass maximum 120 kg. Two driven wheels carry the load, the casters are ignored (conservative): 60 kg static per driven wheel. Each driven wheel is held by two WHB-01 mounts at 2.0 mm: 30 kg static per mount. If the model shows a different number of mounts, the model is used and this is said.
- Load cases per mount: (a) vertical 2 g total; (b) vertical 1 g plus side 0.5 g of the wheel load at the tyre contact; (c) braking 0.5 g along X at the axle.
- DC01 minimum yield per EN 10130; rivet nut pull-out and shear from the GESIPA data sheet. Safety factor 1.5 on yield and on the rivet nut ratings (laboratory robot).
- Reported for each case: force per mount, force per fastener, stress at the critical section, utilisation, PASS or FAIL.
- If every case passes the part is released as it is. If a case fails: fasteners are added only (more rivet nuts or screws in the existing flanges; outside dimensions, mating holes and assembly sequence kept); no doublers, no new parts, no thickness change. WHB-01 stays at 2.0 mm.

## 1. The owner's assumption on the mounts against the model

**The model does not show two WHB-01 mounts per driven wheel.** Each driven wheel is held by one OAMR2-WHB-01 (outboard, web centre plane Z 238.0) and one OAMR2-WHB-02 (inboard, web centre plane Z 126.2); the wheel plane is at Z 200.6 (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 84, 86, 195; sheet index index.json (project record): OAMR2-WHB-01 quantity 2 and OAMR2-WHB-02 quantity 2 per robot). The axle lies in the two brackets like a beam on two supports with unequal lever arms: the wheel plane is 74.4 mm from WHB-02 and 37.4 mm from WHB-01, span 111.8 mm.

- Real split from the model: WHB-01 carries 74.4 / 111.8 = 66.5 percent of the vertical wheel load (39.9 kg static), WHB-02 33.5 percent (20.1 kg).
- Owner's assumption: 30 kg static per mount (50 percent).

Both results are on this page. The result with the real split is the governing one, because the owner ruled that the model is used where it differs.

## 2. Loads on the WHB-01 mount

Wheel load at 1 g: 60 x 9.81 = 588.6 N. Side force of case (b): 0.5 x 588.6 = 294.3 N at the tyre contact, 100 mm below the axle (wheel radius 100.0, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 160); its moment is taken as a pair of vertical forces on the two webs, 294.3 x 100 / 111.8 = 263.2 N, in the direction that lifts WHB-01. Braking force of case (c): 0.5 g of the load on the mount, along X at the axle, 42.9 mm above the mid-plane of the bottom flange (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 189).

| Case | Real split of the model (WHB-01 66.5 percent) | Owner's assumption (30 kg per mount) |
|---|---|---|
| 1 g on the mount | 391.7 N | 294.3 N |
| (a) vertical 2 g | uplift 783.4 N | uplift 588.6 N |
| (b) vertical 1 g plus side 0.5 g | uplift 391.7 + 263.2 = 654.9 N; 294.3 N along the axle | uplift 294.3 + 263.2 = 557.5 N; 294.3 N along the axle |
| (c) braking 0.5 g along X | 195.8 N along X at the axle | 147.2 N along X at the axle |

Case (c) is taken as the owner states it: the force along X alone. For information, case (c) together with 1 g vertical gives 234.3 N on an end screw and 112.7 MPa (utilisation 1.21, which would be a FAIL); this is below case (a), which fails already, so it does not change the result. The brake torque on the flats of the axle is not part of the owner's case; if 0.5 x 588.6 x 100 = 29430 Nmm went wholly into WHB-01 it would add a pair of 138.8 N on the two end screws (information only).

## 3. Load path and the split between the three foot screws

The axle pushes the web of WHB-01 upwards. The web hands the load to the bottom flange, which is held on OAMR2-BASE-01 by three screws ISO 4762 M5 x 16 from below into rivet nuts M5 at X -106, 0, 106 (Z 253.5). Each flange strip between its rivet nut and the bend is a short cantilever: lever arm m = 12.58 mm, tip distance 12.5 mm (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 181 to 183, 210). Critical section: the net section of the strip through the countersunk rivet nut hole on the screw line (end strip 46.97 mm wide, net W 26.1546 mm3; centre strip 65.95 mm wide, net W 38.8031 mm3; the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 211, 232). Stress = share x uplift x m / W.

**The split by stiffness is the governing one.** The centre screw sits on the strip of the base beside the wheel opening, which is 70 to 120 times softer than the flange strip (ruling K-45 and K-53, the decisions record of rev 4.5; base strip 117 to 171 N/mm against 13912 N/mm, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 271, 272, 277). Recalculated here from these stiffness values:

| Base strip under the centre screw | Base under the end screws | Centre screw, percent | Each end screw, percent |
|---|---|---|---|
| soft 117 N/mm | rigid | 0.6 | 49.7 |
| soft 117 N/mm | round plate 988 | 6.1 | 47.0 |
| stiff 171 N/mm | rigid | 0.8 | 49.6 |
| stiff 171 N/mm | round plate 988 | 8.6 | 45.7 |

Used: **49.7 percent on each end screw** (upper end of the range 45.7 to 49.7 percent). The split by width (centre 41.2 percent, each end 29.4 percent) would need a base that is rigid under all three screws; it is shown for comparison only.

Other models of the strip, for comparison: with the bend held elastically by the web the independent check of 18 Dec found a factor 0.87 on the end strips (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 247); if the strip moment were shared equally between the screw line and the bend (the most favourable case) the factor would be 0.50. With 0.87 the governing utilisations of section 4 become 1.75 and 1.46 (model) and 1.31 and 1.24 (30 kg); with 0.50 they become 1.00 and 0.84 (model) and 0.75 and 0.71 (30 kg); the 1.00 is 93.7 MPa against 93.3 MPa, not a pass. So with the real load split case (a) does not pass with any of these strip models.

## 4. Results

Allowable stress 140 / 1.5 = 93.3 MPa; allowable fastener load = rating / 1.5. Prying at the foot screws: factor 1 + m / n = 1 + 12.58 / 12.5 = 2.006 (full prying, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 344). Rows marked "comparison" do not count for the verdict.

### 4.1 Real load split of the model (governing)

| Case | Quantity | Value | Allowable | Utilisation | Result |
|---|---|---|---|---|---|
| (a) vertical 2 g | force on the mount | uplift on the mount 783.4 N | | | |
| (a) vertical 2 g | force per foot fastener | end screw: tension 389.4 N by stiffness (49.7 %), 781.3 N with prying; by width 230.1 N (end) and 323.1 N (centre) | | | |
| (a) vertical 2 g | GOVERNING: stress at the net section of the end flange strip at the rivet nut hole, split by stiffness | 187.3 MPa | 93.3 MPa | 2.01 | FAIL |
| (a) vertical 2 g | comparison: same section, split by width (end strip) | 110.7 MPa | 93.3 MPa | 1.19 | FAIL (comparison) |
| (a) vertical 2 g | comparison: centre strip, net section, split by width | 104.8 MPa | 93.3 MPa | 1.12 | FAIL (comparison) |
| (a) vertical 2 g | bend line (gross section of the end strip), shear only in this model | 4.1 MPa | 53.9 MPa | 0.08 | PASS |
| (a) vertical 2 g | rivet nut M5 pull-out of the 2.0 mm sheet, with prying (hand estimate 2344 N, no maker value) | 781 N | 1563 N | 0.50 | PASS |
| (a) vertical 2 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 781 N | 7667 N | 0.10 | PASS |
| (a) vertical 2 g | screw M5 class 8.8 in tension, with prying | 781 N | 6059 N | 0.13 | PASS |
| (a) vertical 2 g | bearing of the axle in the double-D hole (10.0 x 2.0) | 39.2 MPa | 93.3 MPa | 0.42 | PASS |
| (b) vertical 1 g plus side 0.5 g | force on the mount | uplift on the mount 654.9 N; force along the axle 294.3 N (taken wholly on this mount, upper bound) | | | |
| (b) vertical 1 g plus side 0.5 g | force per foot fastener | end screw: tension 325.6 N by stiffness (49.7 %), 653.2 N with prying; by width 192.4 N (end) and 270.1 N (centre); shear 147.2 N per end screw | | | |
| (b) vertical 1 g plus side 0.5 g | GOVERNING: stress at the net section of the end flange strip at the rivet nut hole, split by stiffness | 156.6 MPa | 93.3 MPa | 1.68 | FAIL |
| (b) vertical 1 g plus side 0.5 g | comparison: same section, split by width (end strip) | 92.5 MPa | 93.3 MPa | 0.99 | PASS (comparison) |
| (b) vertical 1 g plus side 0.5 g | comparison: centre strip, net section, split by width | 87.6 MPa | 93.3 MPa | 0.94 | PASS (comparison) |
| (b) vertical 1 g plus side 0.5 g | bend line (gross section of the end strip), shear only in this model | 3.5 MPa | 53.9 MPa | 0.06 | PASS |
| (b) vertical 1 g plus side 0.5 g | bearing of the rivet nut body (dia 7.0) in the flange, 1.3 mm plain hole | 16.2 MPa | 93.3 MPa | 0.17 | PASS |
| (b) vertical 1 g plus side 0.5 g | bearing of the screw M5 in the 2.0 mm base sheet after slip | 14.7 MPa | 93.3 MPa | 0.16 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 in shear (distributor value 2200 N) | 147 N | 1467 N | 0.10 | PASS |
| (b) vertical 1 g plus side 0.5 g | screw M5 class 8.8 in shear | 147 N | 3498 N | 0.04 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 pull-out of the 2.0 mm sheet, with prying (hand estimate 2344 N, no maker value) | 653 N | 1563 N | 0.42 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 653 N | 7667 N | 0.09 | PASS |
| (b) vertical 1 g plus side 0.5 g | screw M5 class 8.8 in tension, with prying | 653 N | 6059 N | 0.11 | PASS |
| (b) vertical 1 g plus side 0.5 g | bearing of the axle in the double-D hole (10.0 x 2.0) | 32.7 MPa | 93.3 MPa | 0.35 | PASS |
| (c) braking 0.5 g along X | force on the mount | force along X on the mount 195.8 N at the axle, 42.9 mm above the flange | | | |
| (c) braking 0.5 g along X | force per foot fastener | end screw: tension 39.6 N from the overturning pair (195.8 x 42.9 / 212), 79.5 N with prying; shear 97.9 N (two end screws) | | | |
| (c) braking 0.5 g along X | GOVERNING: stress at the net section of the end flange strip at the rivet nut hole, split by stiffness | 19.1 MPa | 93.3 MPa | 0.20 | PASS |
| (c) braking 0.5 g along X | comparison: same section, split by width (end strip) | 19.1 MPa | 93.3 MPa | 0.20 | PASS (comparison) |
| (c) braking 0.5 g along X | comparison: centre strip, net section, split by width | 0.0 MPa | 93.3 MPa | 0.00 | PASS (comparison) |
| (c) braking 0.5 g along X | bend line (gross section of the end strip), shear only in this model | 0.4 MPa | 53.9 MPa | 0.01 | PASS |
| (c) braking 0.5 g along X | bearing of the rivet nut body (dia 7.0) in the flange, 1.3 mm plain hole | 10.8 MPa | 93.3 MPa | 0.12 | PASS |
| (c) braking 0.5 g along X | bearing of the screw M5 in the 2.0 mm base sheet after slip | 9.8 MPa | 93.3 MPa | 0.10 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 in shear (distributor value 2200 N) | 98 N | 1467 N | 0.07 | PASS |
| (c) braking 0.5 g along X | screw M5 class 8.8 in shear | 98 N | 3498 N | 0.03 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 pull-out of the 2.0 mm sheet, with prying (hand estimate 2344 N, no maker value) | 80 N | 1563 N | 0.05 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 thread (maker: thread breaking force 11500 N) | 80 N | 7667 N | 0.01 | PASS |
| (c) braking 0.5 g along X | screw M5 class 8.8 in tension, with prying | 80 N | 6059 N | 0.01 | PASS |
| (c) braking 0.5 g along X | bearing of the axle flat in the double-D hole (10.247 x 2.0) | 9.6 MPa | 93.3 MPa | 0.10 | PASS |

### 4.2 Owner's assumption, 30 kg static per mount

| Case | Quantity | Value | Allowable | Utilisation | Result |
|---|---|---|---|---|---|
| (a) vertical 2 g | force on the mount | uplift on the mount 588.6 N | | | |
| (a) vertical 2 g | force per foot fastener | end screw: tension 292.6 N by stiffness (49.7 %), 587.0 N with prying; by width 172.9 N (end) and 242.8 N (centre) | | | |
| (a) vertical 2 g | GOVERNING: stress at the net section of the end flange strip at the rivet nut hole, split by stiffness | 140.7 MPa | 93.3 MPa | 1.51 | FAIL |
| (a) vertical 2 g | comparison: same section, split by width (end strip) | 83.2 MPa | 93.3 MPa | 0.89 | PASS (comparison) |
| (a) vertical 2 g | comparison: centre strip, net section, split by width | 78.7 MPa | 93.3 MPa | 0.84 | PASS (comparison) |
| (a) vertical 2 g | bend line (gross section of the end strip), shear only in this model | 3.1 MPa | 53.9 MPa | 0.06 | PASS |
| (a) vertical 2 g | rivet nut M5 pull-out of the 2.0 mm sheet, with prying (hand estimate 2344 N, no maker value) | 587 N | 1563 N | 0.38 | PASS |
| (a) vertical 2 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 587 N | 7667 N | 0.08 | PASS |
| (a) vertical 2 g | screw M5 class 8.8 in tension, with prying | 587 N | 6059 N | 0.10 | PASS |
| (a) vertical 2 g | bearing of the axle in the double-D hole (10.0 x 2.0) | 29.4 MPa | 93.3 MPa | 0.32 | PASS |
| (b) vertical 1 g plus side 0.5 g | force on the mount | uplift on the mount 557.5 N; force along the axle 294.3 N (taken wholly on this mount, upper bound) | | | |
| (b) vertical 1 g plus side 0.5 g | force per foot fastener | end screw: tension 277.1 N by stiffness (49.7 %), 556.1 N with prying; by width 163.8 N (end) and 230.0 N (centre); shear 147.2 N per end screw | | | |
| (b) vertical 1 g plus side 0.5 g | GOVERNING: stress at the net section of the end flange strip at the rivet nut hole, split by stiffness | 133.3 MPa | 93.3 MPa | 1.43 | FAIL |
| (b) vertical 1 g plus side 0.5 g | comparison: same section, split by width (end strip) | 78.8 MPa | 93.3 MPa | 0.84 | PASS (comparison) |
| (b) vertical 1 g plus side 0.5 g | comparison: centre strip, net section, split by width | 74.6 MPa | 93.3 MPa | 0.80 | PASS (comparison) |
| (b) vertical 1 g plus side 0.5 g | bend line (gross section of the end strip), shear only in this model | 3.0 MPa | 53.9 MPa | 0.05 | PASS |
| (b) vertical 1 g plus side 0.5 g | bearing of the rivet nut body (dia 7.0) in the flange, 1.3 mm plain hole | 16.2 MPa | 93.3 MPa | 0.17 | PASS |
| (b) vertical 1 g plus side 0.5 g | bearing of the screw M5 in the 2.0 mm base sheet after slip | 14.7 MPa | 93.3 MPa | 0.16 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 in shear (distributor value 2200 N) | 147 N | 1467 N | 0.10 | PASS |
| (b) vertical 1 g plus side 0.5 g | screw M5 class 8.8 in shear | 147 N | 3498 N | 0.04 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 pull-out of the 2.0 mm sheet, with prying (hand estimate 2344 N, no maker value) | 556 N | 1563 N | 0.36 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 556 N | 7667 N | 0.07 | PASS |
| (b) vertical 1 g plus side 0.5 g | screw M5 class 8.8 in tension, with prying | 556 N | 6059 N | 0.09 | PASS |
| (b) vertical 1 g plus side 0.5 g | bearing of the axle in the double-D hole (10.0 x 2.0) | 27.9 MPa | 93.3 MPa | 0.30 | PASS |
| (c) braking 0.5 g along X | force on the mount | force along X on the mount 147.2 N at the axle, 42.9 mm above the flange | | | |
| (c) braking 0.5 g along X | force per foot fastener | end screw: tension 29.8 N from the overturning pair (147.2 x 42.9 / 212), 59.7 N with prying; shear 73.6 N (two end screws) | | | |
| (c) braking 0.5 g along X | GOVERNING: stress at the net section of the end flange strip at the rivet nut hole, split by stiffness | 14.3 MPa | 93.3 MPa | 0.15 | PASS |
| (c) braking 0.5 g along X | comparison: same section, split by width (end strip) | 14.3 MPa | 93.3 MPa | 0.15 | PASS (comparison) |
| (c) braking 0.5 g along X | comparison: centre strip, net section, split by width | 0.0 MPa | 93.3 MPa | 0.00 | PASS (comparison) |
| (c) braking 0.5 g along X | bend line (gross section of the end strip), shear only in this model | 0.3 MPa | 53.9 MPa | 0.01 | PASS |
| (c) braking 0.5 g along X | bearing of the rivet nut body (dia 7.0) in the flange, 1.3 mm plain hole | 8.1 MPa | 93.3 MPa | 0.09 | PASS |
| (c) braking 0.5 g along X | bearing of the screw M5 in the 2.0 mm base sheet after slip | 7.4 MPa | 93.3 MPa | 0.08 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 in shear (distributor value 2200 N) | 74 N | 1467 N | 0.05 | PASS |
| (c) braking 0.5 g along X | screw M5 class 8.8 in shear | 74 N | 3498 N | 0.02 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 pull-out of the 2.0 mm sheet, with prying (hand estimate 2344 N, no maker value) | 60 N | 1563 N | 0.04 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 thread (maker: thread breaking force 11500 N) | 60 N | 7667 N | 0.01 | PASS |
| (c) braking 0.5 g along X | screw M5 class 8.8 in tension, with prying | 60 N | 6059 N | 0.01 | PASS |
| (c) braking 0.5 g along X | bearing of the axle flat in the double-D hole (10.247 x 2.0) | 7.2 MPa | 93.3 MPa | 0.08 | PASS |

### 4.3 Short form

| Basis | Check | (a) vertical 2 g | (b) 1 g plus side 0.5 g | (c) braking 0.5 g |
|---|---|---|---|---|
| Model split (WHB-01 66.5 percent) | sheet, net section, split by stiffness (governing) | 2.01 FAIL | 1.68 FAIL | 0.20 PASS |
| Model split | sheet, split by width (comparison) | 1.19 | 0.99 | 0.20 |
| Model split | fixings (largest of rivet nut, screw, bearing) | 0.50 PASS | 0.42 PASS | 0.12 PASS |
| Owner's 30 kg per mount | sheet, net section, split by stiffness (governing) | 1.51 FAIL | 1.43 FAIL | 0.15 PASS |
| Owner's 30 kg per mount | sheet, split by width (comparison) | 0.89 | 0.84 | 0.15 |
| Owner's 30 kg per mount | fixings | 0.38 PASS | 0.36 PASS | 0.09 PASS |

- Cases (a) and (b) FAIL on the 2.0 mm sheet with the governing split, with both load bases. With the model split the end strips are above the yield of 140 MPa itself in case (a) (187.3 MPa) and case (b) (156.6 MPa); at rest (1 g) they are at 93.7 MPa, utilisation 1.00 (93.7 against 93.3 MPa: just above the allowable, not a pass).
- With the split by width, which is not expected, case (a) still fails with the model split (1.19) and passes with 30 kg per mount (0.89).
- Case (c) PASSES. The screws M5 class 8.8, the rivet nut thread, the rivet nut in shear and the bearing in the sheet PASS in every case.
- Rivet nut pull-out of the 2.0 mm DC01 sheet: **the maker's pages give no value for this case.** No data sheet file could be found; the maker's product page (https://www.gesipa.com/products/splined-blind-rivet-nuts/1433712-blind-rivet-nuts-steel-splined-small-head-m-5-x-7-x-125/) was read. The nearest stated value is the "thread breaking force" 11500 N of that page, without test conditions (no sheet thickness, no sheet material); the distributor page (https://www.sfs.ch/CH/en/dl/p/1433712) gives a "shear strength" of 2200 N, also without conditions. The pull-out row above uses a hand estimate (2344 N) and is to confirm on the delivered unit (pull-out and spin-out test of a set M5 nut in the countersunk 2.0 mm sheet).

## 5. Fasteners only: what was examined, and the result

The owner's rule for a failed case is: more rivet nuts or screws in the existing flanges, nothing else. Two things were calculated.

**5.1 What the flange could carry if added screws took their share (upper bound).** With five screws that all lift equally and the whole 240 mm of the flange working (net W = 160.0 - 5 x 5.16 = 134.2 mm3; loss per countersunk hole from the measured section, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 190) the stress would be 73.4 MPa in case (a) and 61.4 MPa in case (b), utilisation 0.79 and 0.66: PASS. So the flange is not too weak as such. The cause of the failure is that the load does not reach more than the two end screws.

**5.2 What added screws take in fact.** The flange reaches from X -120 to 120. The base is stiff only beyond the ends of the wheel opening (X beyond +/-105), where the end screws already sit at X +/-106, 14 mm from the flange ends; there is no room for a second rivet nut on that stiff ground (wheel opening X -105 to 105, free edge Z 240.0, flange Z 239.0 to 266.0: the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 69, 244, 256 to 259). Every other position of the bottom flange lies over the wheel opening, on the soft strip of the base. Calculated: two added rivet nuts M5 (GESIPA 1433712) at X +/-53, Z 253.5, the one zone where a new hole cuts none of the working strips of the three existing nuts (end strips X 73 to 120, centre strip X -33 to 33), with matching holes dia 8.7 in OAMR2-BASE-01; base stiffness at X +/-53 from the twist model of issue 5 scaled to the position.

| Base strip | Base under the end screws | Base stiffness at X +/-53 | Each added screw, percent | Each end screw, percent | End strip, case (a), utilisation | End strip, case (b), utilisation |
|---|---|---|---|---|---|---|
| soft 117 | rigid | 157 N/mm | 0.8 | 48.9 | 184.4 MPa, 1.98 | 154.2 MPa, 1.65 |
| soft 117 | round plate 988 | 157 N/mm | 7.0 | 40.4 | 152.3 MPa, 1.63 | 127.3 MPa, 1.36 |
| stiff 171 | rigid | 248 N/mm | 1.2 | 48.4 | 182.4 MPa, 1.95 | 152.5 MPa, 1.63 |
| stiff 171 | round plate 988 | 248 N/mm | 9.9 | 36.6 | 138.0 MPa, 1.48 | 115.3 MPa, 1.24 |

With the added screws case (a) stays at a utilisation of 1.48 to 1.98: FAIL. A hole nearer to an end screw (X 73 to 120) would lie in the working width of the end strip and would weaken it (net W 26.15 to about 21.0 mm3). The top flange (4 x M4 into the 1.0 mm return flange of the side panel) is a 41 mm cantilever of the 2.0 mm sheet (web face Z 239.0, screws at Z 280.0: the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 68, 75, 80) and is soft against the foot: even with all 240 mm working it has about 1690 N/mm (3 x 210000 x 160 / 39.1^3) against 19818 N/mm of the two end strips, and it hands its load to the 1.0 mm side panel; it is not a load path that screws can make stiff. The tyre guard OAMR2-WHB-03 (1.2 mm, 3 x M4 on the web; OAMR2-WHB-03.json (project record)) bridges 60.9 mm to the arch as a flat sheet 120 mm wide: about 190 N/mm (12 x 210000 x 17.28 / 60.9^3), 1 percent of the foot. The web has no mating face on the base.

**Result: fasteners alone cannot be shown by calculation to make cases (a) and (b) pass. No fastener addition is proposed, and no hole or rivet nut is asked for on OAMR2-BASE-01 or on any other mating part. This is a stop item for the owner of the design.**

**5.3 What would change the result (information for the owner's decision; none of it is a fastener, none is proposed by the team).**
- Mass on the driven wheel pair at which the governing check passes with factor 1.5: 59 kg (case (a); 59.8 kg by calculation, rounded down) and 71 kg (case (b); 71.5 kg by calculation, rounded down), instead of 120 kg.
- Yield needed with 120 kg: 281 MPa (case (a)), 235 MPa (case (b)). DC01 does not have this as a minimum; it would need another grade with a certificate.
- End screw share at which case (a) passes: 24.7 percent or less (24.77 percent by calculation, rounded down) per end screw (it is 49.7 percent). That needs the base strip under the centre of the bracket to carry, i.e. a stiffer base strip (see question Q1 (addition 3) of the decisions record of rev 4.5) together with more screws (5.1).
- A plate model or a load test of the foot (2 g on the wheel, look for a permanent set at the two end rivet nuts) would replace the hand estimate.

## 6. Material and ratings

DC01 yield used: 140 MPa, the lower end of the range for DC01. I could not read the standard EN 10130 itself (it is a paid document), so no clause is cited. The source used is the catalogue page of a steel maker, https://industry.arcelormittal.com/catalogue/B10/EN, read again on 19 Dec 2026 (also cited in issue 5, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 140): DC01 per EN 10130, thickness 0.7 to 3 mm, Re 140 to 280 MPa, Rm 270 to 410 MPa, A80 at least 28 percent. The page states the range only; it has no note on a design value. 140 MPa is the only value that can be counted on without a certificate, and it is the minimum that the owner's decision names. The drawing allows DC01 or SPCC (index.json (project record), field material); no value for SPCC was read. The yield of the delivered sheet is to confirm on the delivered unit (mill certificate).

Web pages opened for the three calculations of 19 Dec 2026 (maker and distributor pages only; no project, company or person name was sent; no paid tool was used, cost 0):
- https://www.gesipa.com/products/splined-blind-rivet-nuts/1433712-blind-rivet-nuts-steel-splined-small-head-m-5-x-7-x-125/ (maker page M5: read)
- https://www.gesipa.com/products/splined-blind-rivet-nuts/1433713-blind-rivet-nuts-steel-splined-small-head-m-6-x-9-x-155/ (maker page M6: read)
- https://www.gesipa.com/en/products/blind-rivet-nuts/ (not found, error 404; no data sheet file was found on the maker pages, their download sections are empty)
- https://www.sfs.ch/CH/en/dl/p/1433712 (distributor page M5: read) and https://www.sfs.ch/CH/en/dl/p/1433713 (distributor page M6: login page only, not read)
- https://industry.arcelormittal.com/catalogue/B10/EN (steel maker catalogue page, DC01: read)

## 7. Inputs and their sources

| Input | Source |
|---|---|
| Robot mass 120 kg, 60 kg per driven wheel, cases (a), (b), (c), safety factor 1.5 | owner decisions of 19 Dec 2026 (top of this file) |
| One WHB-01 and one WHB-02 per wheel; web centre planes Z 126.2 and 238.0, wheel plane Z 200.6 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 84, 86, 195 (frozen model) |
| Wheel radius 100.0 (arm of the side force); axle 42.9 above the mid-plane of the bottom flange | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 160, 189 |
| Thickness 2.0; holes dia 7.1 at X -106, 0, 106, Z 253.5, countersunk dia 8.5 x 0.7, plain hole left 1.3 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 74, 168, 174 to 176 |
| Lever arm m 12.58, tip distance 12.5, end distance 14.0, screw spacing 106 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 181 to 183 |
| Working widths 65.9 and 47.0; net W of the strips 38.8031 and 26.1546 mm3; gross W of the end strip 31.315 mm3 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 211, 232 |
| Net section of the whole flange through three holes, W 144.519 mm3 (gross 160.0) | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 190 |
| Stiffness of the flange strips 13912 and 9909 N/mm; base strip 117 to 171 N/mm; base under an end screw rigid or 988 N/mm | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 271, 272, 275, 277 |
| Prying factor 1 + m / n; axle bearing width 10.0 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 324, 344 |
| Foot screws ISO 4762 M5 x 16, class 8.8, with washer ISO 7093-1 - 5; rivet nut GESIPA 1433712 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 79; mechanical BOM rev 4.5, sheets Fasteners (row 54) and Rivet nuts and inserts (row 3) |
| Holes dia 8.7 in OAMR2-BASE-01 under the foot at X -106, 0, 106, Z +/-253.5 | OAMR2-BASE-01.json (project record), holes H98 to H101, H106, H107 |
| Rulings on the load split | the decisions record of rev 4.5 (K-45, K-46, K-53) |
| DC01 yield 140 MPa, allowable 140 / 1.5 = 93.3 MPa | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 140: catalogue page of a steel maker, DC01 per EN 10130: Re 140 to 280 MPa, https://industry.arcelormittal.com/catalogue/B10/EN (read again on 19 Dec 2026; see the note on the yield). The standard EN 10130 itself was not read. |
| Rivet nut M5 GESIPA 1433712: thread breaking force 11500 N, tightening torque 8.00 Nm, thread length 6.50 mm, hole 7.10, body dia 7 | maker page https://www.gesipa.com/products/splined-blind-rivet-nuts/1433712-blind-rivet-nuts-steel-splined-small-head-m-5-x-7-x-125/ (read 19 Dec 2026). The page gives no test conditions and no pull-out, spin-out or shear value in a sheet. |
| Rivet nut M5: shear strength 2200 N | distributor page https://www.sfs.ch/CH/en/dl/p/1433712 (read 19 Dec 2026); not on the maker page |
| Rivet nut M5 pull-out of the countersunk 2.0 mm sheet: 2344 N | hand estimate, not a maker value: shear of the sheet round the 7.1 hole over the 1.3 mm plain hole at yield, pi x 7.1 x 1.3 x 140 / 1.732 (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 348). To confirm on the delivered unit. |
| Screws class 8.8, zinc plated | mechanical BOM rev 4.5, sheet Fasteners, rows 53, 54, 58 |
| Stress area M5 14.2 mm2, M6 20.1 mm2; yield 640 MPa of class 8.8; E 210000 MPa | handbook values |

## 8. What was not calculated

- No plate model and no test. The split between the foot screws rests on the beam and twist estimates of issue 5 (two estimates, checked on 18 Dec).
- OAMR2-BASE-01 itself (the strip beside the wheel opening and the floor under the end screws) is not checked.
- The top flange, the side panel and the guard OAMR2-WHB-03 are not counted as load paths (safe side).
- Fatigue, the nut torque of the axle and the motor torque on the flats are not checked.
- The mass split between the driven wheels and the castors is not calculated: the owner ignores the castors.
- To confirm on the delivered unit: load on each driven wheel by weighing; mill certificate of the sheet; pull-out and spin-out of the M5 rivet nut in the countersunk 2.0 mm sheet; the flange at the two end rivet nuts after the first loaded runs.

Result for the release: OAMR2-WHB-01 (R12 in package rev 4.5) (2.0 mm) FAILS the owner's cases (a) and (b) with safety factor 1.5 (utilisation 2.01 and 1.68 with the real load split of one WHB-01 and one WHB-02 per wheel, 1.51 and 1.43 with 30 kg per mount), passes case (c), its screws and rivet nuts pass; added fasteners cannot be shown to cure it, so the part is not released by calculation and the owner of the design has to decide (stop item).


Structural engineer, 19 Dec 2026
