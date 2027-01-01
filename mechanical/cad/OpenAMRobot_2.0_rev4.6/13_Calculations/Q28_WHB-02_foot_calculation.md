> State in package rev 4.6 issue 8 of 30 December 2026: paper of package rev 4.5 issue 3, carried with its text unchanged. Calculation of the structural engineer of the design team for the load cases of the owner of the design, taken into the package as written. Hand calculation, no plate model, no test. A file name marked "project record" is a file of the design team outside this package; the calculation WHB-01 of 18 Dec 2026 (issue 5) is an earlier issue and is not part of the package; the calculation WHB-01 of this folder is issue 7, written under the acceptance criterion that the owner of the design set on 20 December 2026, and it keeps issue 6 of 19 Dec 2026 inside as the earlier issue.

> Package rev 4.6, material of the sheet steel parts: this paper is history and stays word for word. Statement of the structural engineer of the design team: the calculation was made with a yield of 140 MPa and is not recalculated; it stays valid with the sheet steel of package rev 4.6 (2.0 mm: S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required; minimum yield 235 MPa or more). Table of the yield value of each calculation: sheet_parts_yield_used.csv (project record).

Strength PASS by owner decision 2: the foot of OAMR2-WHB-02 is assessed with the load share of the model (33.5 percent of the wheel load), utilisation 0.74 (a), 0.86 (b), 0.11 (c) with safety factor 1.5 on first yield; the part is released as it is; fit: to confirm on the delivered unit, as in issue 1 below.

# Q28: foot of OAMR2-WHB-02 on OAMR2-BASE-01, issue 2 (issue note)

Issue note, written 19 Dec 2026, 23:41 PC clock. Owner decision 2 (quoted): "Q28 second part: the WHB-02 foot is assessed with the load share from the model (PASS). Release as it is."

- The foot of OAMR2-WHB-02 is assessed with the load share of the model by this decision: PASS, 0.74 (a), 0.86 (b), 0.11 (c) (section 3.1 and 3.3 below, unchanged).
- The reading with 30 kg per mount (1.11 and 1.05 with equal quarters, 0.89 and 0.84 with the split by width; section 3.2 below) stays in the file as information. It is no longer a question to the owner.
- Under the owner's criterion for brackets of this kind (decision 1: safety factor 1.5 against plastic collapse) the foot has more margin: 0.201, 0.235, 0.031 with two hinge lines, 0.486, 0.568, 0.075 with one hinge line (outer strip 25.45 mm, equal quarters; 13_Calculations/WHB-01_calculation_issue7.md section I7.8, issue3_calc_out.txt (project record)).
- The fit of the foot and lug screws (section 4 below) is not touched by the decision: to confirm on the delivered unit, as written there.
- No number of issue 1 is changed. Issue 1 follows below without any change (SHA-256 of the kept copy Q28_issue1_of_19Dec.md (project record), first 12 digits: 58a2e4315ce2).

Structural engineer, 19 Dec 2026

---

# Issue 1 of 19 Dec 2026, unchanged

Strength PASS: the foot and lug fixing of OAMR2-WHB-02 on OAMR2-BASE-01 and OAMR2-ARCH-01 passes the owner's cases (a), (b), (c) with safety factor 1.5 for the WHB-02 share of the wheel load from the model (33.5 percent; largest utilisation 0.86 in case (b)); fit: to confirm on the delivered unit, because the stack does not close in the worst case of the tolerances that the drawing states (0.60 mm against 0.40 mm play along Z, and 0.30 mm against 0.15 mm in height).

# Q28: foot of OAMR2-WHB-02 (inboard wheel bracket, (R7 in package rev 4.5), 2.0 mm) on OAMR2-BASE-01

Calculation Q28, issue 1 of 19 Dec 2026. Question Q28 of the decisions record of rev 4.5; source: triage_C.md (project record) (row G6). Script: issue2_calc.py (project record), numbers: issue2_calc_out.txt (project record). Hand formulas, no plate model, no test.

## Owner decisions used (final, as given to the structural engineer on 19 Dec 2026)

- This is an R&D laboratory robot, not industrial equipment.
- Robot mass maximum 120 kg. Two driven wheels carry the load, the casters are ignored (conservative): 60 kg static per driven wheel. Each driven wheel is held by two WHB-01 mounts at 2.0 mm: 30 kg static per mount. If the model shows a different number of mounts, the model is used and this is said.
- Load cases per mount: (a) vertical 2 g total; (b) vertical 1 g plus side 0.5 g of the wheel load at the tyre contact; (c) braking 0.5 g along X at the axle.
- DC01 minimum yield per EN 10130; rivet nut pull-out and shear from the GESIPA data sheet. Safety factor 1.5 on yield and on the rivet nut ratings (laboratory robot).
- Reported for each case: force per mount, force per fastener, stress at the critical section, utilisation, PASS or FAIL.
- If every case passes the part is released as it is. If a case fails: fasteners are added only (more rivet nuts or screws in the existing flanges; outside dimensions, mating holes and assembly sequence kept); no doublers, no new parts, no thickness change. WHB-01 stays at 2.0 mm.

The model shows one OAMR2-WHB-01 and one OAMR2-WHB-02 per driven wheel, not two WHB-01 (calculation WHB-01, issue 6, section 1). WHB-02 carries 37.4 / 111.8 = 33.5 percent of the vertical wheel load (20.1 kg static). This share is the governing basis here; the owner's 30 kg per mount is shown beside it.

## 1. The joint

OAMR2-WHB-02 (R7 in package rev 4.5) (2.0 mm DC01, OAMR2-WHB-02.json (project record)): web Z 125.2 to 127.2 with the axle hole; foot (bend B3, 211 mm long) towards the middle of the robot, lower face Y 54.1, outer edge Z 104.5; two lugs (bends B1, B2) towards the wheel, outer edge Z 156.0. It has two joints:

- Foot: 4 rivet nuts M5 (GESIPA 1433712) at X -95, -65, 65, 95, Z 115 (holes H8 to H11, dia 7.1, countersunk dia 8.5); 4 screws ISO 4762 M5 x 12 from below through holes dia 5.5 of OAMR2-BASE-01 (OAMR2-BASE-01.json (project record), H30, H32, H38, H40 and mirrored). Radial play 0.25 mm.
- Lugs: 4 rivet nuts M5 at X +/-112.5, Y 130 and 145, Z 145 (H4 to H7); 4 screws ISO 4762 M5 x 12 along X through holes dia 5.3 of the walls of OAMR2-ARCH-01 (OAMR2-ARCH-01.json (project record), H95 to H98 and mirrored). Radial play 0.15 mm.

Foot strips: screw axis 10.2 mm from the web face (Z 125.2 - 115.0), lever arm m = 10.2 - 0.8 x 2.4 = 8.28 mm; tip distance 10.5; end distance 10.45; pitch 30 and 130. Working widths by the same rule as for WHB-01 (yield line lengths of EN 1993-1-8 table 6.4, cut at half the pitch): outer strip 25.45 mm, inner strip 38.12 mm, sum 127.1 of 211 mm. Net W through the countersunk hole: outer 11.81 mm3, inner 20.25 mm3 (loss per hole 5.16 mm3 as measured on WHB-01, same hole).

How the mount shares its load between foot and lugs is not known without a model. Both bounds are calculated: the foot alone carries the mount, and the lugs alone carry it. The foot screws stand on the full floor of the base, 45 mm from the wheel opening (opening Z 160 to 240, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 84), so no soft strip is under them as under WHB-01; the outer strip with equal quarters on the four screws is taken as governing, the split by width is shown as well.

## 2. Loads on the WHB-02 mount

| Case | Real split of the model (WHB-02 33.5 percent) | Owner's assumption (30 kg per mount) |
|---|---|---|
| 1 g on the mount | 196.9 N | 294.3 N |
| (a) vertical 2 g | uplift 393.8 N | uplift 588.6 N |
| (b) vertical 1 g plus side 0.5 g (side force 294.3 N at the tyre contact, pair 263.2 N, direction that lifts WHB-02) | uplift 460.1 N | uplift 557.5 N |
| (c) braking 0.5 g along X at the axle | 98.5 N | 147.2 N |

## 3. Strength

Allowable stress 140 / 1.5 = 93.3 MPa; allowable fastener load = rating / 1.5. Prying at the foot screws: factor 1 + 8.28 / 10.5 = 1.789.

### 3.1 WHB-02 share from the model (governing)

| Case | Quantity | Value | Allowable | Utilisation | Result |
|---|---|---|---|---|---|
| (a) vertical 2 g | force on the mount | uplift 393.8 N | | | |
| (a) vertical 2 g | force per foot fastener (foot alone carries the mount) | by width: outer screw 78.8 N, inner screw 118.1 N; equal quarters 98.5 N; with prying up to 211.2 N | | | |
| (a) vertical 2 g | foot, net section of the strip at the rivet nut hole, split by width | 55.3 MPa | 93.3 MPa | 0.59 | PASS |
| (a) vertical 2 g | GOVERNING: foot, outer strip, equal quarters on the four screws | 69.0 MPa | 93.3 MPa | 0.74 | PASS |
| (a) vertical 2 g | bound, not expected: two foot screws carry all (foot not seated flat) | 138.1 MPa | 93.3 MPa | 1.48 | FAIL (bound) |
| (a) vertical 2 g | rivet nut M5 pull-out of the 2.0 mm foot, with prying (hand estimate 2344 N, no maker value) | 211 N | 1563 N | 0.14 | PASS |
| (a) vertical 2 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 211 N | 7667 N | 0.03 | PASS |
| (a) vertical 2 g | foot screw M5 x 12 class 8.8 in tension, with prying | 211 N | 6059 N | 0.03 | PASS |
| (a) vertical 2 g | force per lug fastener (lugs alone carry the mount) | shear 265.7 N: 98.5 N vertical and 246.8 N along Z (offset 18.8 mm of the lug screws from the web, pair on the two screws 15 mm apart) | | | |
| (a) vertical 2 g | lug: rivet nut M5 in shear (distributor value 2200 N) | 266 N | 1467 N | 0.18 | PASS |
| (a) vertical 2 g | lug: bearing of the rivet nut body in the 1.3 mm plain hole | 29.2 MPa | 93.3 MPa | 0.31 | PASS |
| (a) vertical 2 g | lug: bearing of the screw M5 in the 2.0 mm wall of OAMR2-ARCH-01 | 26.6 MPa | 93.3 MPa | 0.28 | PASS |
| (a) vertical 2 g | lug screw M5 x 12 class 8.8 in shear | 266 N | 3498 N | 0.08 | PASS |
| (b) vertical 1 g plus side 0.5 g | force on the mount | uplift 460.1 N; force along the axle 294.3 N (taken wholly on this mount, upper bound) | | | |
| (b) vertical 1 g plus side 0.5 g | force per foot fastener (foot alone carries the mount) | by width: outer screw 92.1 N, inner screw 138.0 N; equal quarters 115.0 N; with prying up to 246.8 N; shear 73.6 N | | | |
| (b) vertical 1 g plus side 0.5 g | foot, net section of the strip at the rivet nut hole, split by width | 64.6 MPa | 93.3 MPa | 0.69 | PASS |
| (b) vertical 1 g plus side 0.5 g | GOVERNING: foot, outer strip, equal quarters on the four screws | 80.7 MPa | 93.3 MPa | 0.86 | PASS |
| (b) vertical 1 g plus side 0.5 g | bound, not expected: two foot screws carry all (foot not seated flat) | 161.4 MPa | 93.3 MPa | 1.73 | FAIL (bound) |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 pull-out of the 2.0 mm foot, with prying (hand estimate 2344 N, no maker value) | 247 N | 1563 N | 0.16 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 247 N | 7667 N | 0.03 | PASS |
| (b) vertical 1 g plus side 0.5 g | foot screw M5 x 12 class 8.8 in tension, with prying | 247 N | 6059 N | 0.04 | PASS |
| (b) vertical 1 g plus side 0.5 g | foot: bearing of the rivet nut body in the 1.3 mm plain hole (shear 73.6 N) | 8.1 MPa | 93.3 MPa | 0.09 | PASS |
| (b) vertical 1 g plus side 0.5 g | force per lug fastener (lugs alone carry the mount) | shear 379.8 N: 115.0 N vertical and 361.9 N along Z (offset 18.8 mm of the lug screws from the web, pair on the two screws 15 mm apart, plus the force along the axle) | | | |
| (b) vertical 1 g plus side 0.5 g | lug: rivet nut M5 in shear (distributor value 2200 N) | 380 N | 1467 N | 0.26 | PASS |
| (b) vertical 1 g plus side 0.5 g | lug: bearing of the rivet nut body in the 1.3 mm plain hole | 41.7 MPa | 93.3 MPa | 0.45 | PASS |
| (b) vertical 1 g plus side 0.5 g | lug: bearing of the screw M5 in the 2.0 mm wall of OAMR2-ARCH-01 | 38.0 MPa | 93.3 MPa | 0.41 | PASS |
| (b) vertical 1 g plus side 0.5 g | lug screw M5 x 12 class 8.8 in shear | 380 N | 3498 N | 0.11 | PASS |
| (c) braking 0.5 g along X | force on the mount | force along X 98.5 N at the axle, 42.9 mm above the foot | | | |
| (c) braking 0.5 g along X | force per foot fastener | outer screw: tension 15.1 N from the overturning moment, 27.1 N with prying; shear 24.6 N (four screws) | | | |
| (c) braking 0.5 g along X | foot, net section of the strip at the rivet nut hole, split by width | 10.6 MPa | 93.3 MPa | 0.11 | PASS |
| (c) braking 0.5 g along X | GOVERNING: foot, outer strip, equal quarters on the four screws | 10.6 MPa | 93.3 MPa | 0.11 | PASS |
| (c) braking 0.5 g along X | bound, not expected: two foot screws carry all (foot not seated flat) | 15.6 MPa | 93.3 MPa | 0.17 | PASS (bound) |
| (c) braking 0.5 g along X | rivet nut M5 pull-out of the 2.0 mm foot, with prying (hand estimate 2344 N, no maker value) | 27 N | 1563 N | 0.02 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 thread (maker: thread breaking force 11500 N) | 27 N | 7667 N | 0.00 | PASS |
| (c) braking 0.5 g along X | foot screw M5 x 12 class 8.8 in tension, with prying | 27 N | 6059 N | 0.00 | PASS |
| (c) braking 0.5 g along X | foot: bearing of the rivet nut body in the 1.3 mm plain hole (shear 24.6 N) | 2.7 MPa | 93.3 MPa | 0.03 | PASS |
| (c) braking 0.5 g along X | force per lug fastener (lugs alone carry the mount) | tension 49.2 N on each of the two screws of one lug (screw axis along X) | | | |
| (c) braking 0.5 g along X | lug: rivet nut M5 pull-out of the 2.0 mm lug (hand estimate) | 49 N | 1563 N | 0.03 | PASS |
| (c) braking 0.5 g along X | lug screw M5 x 12 class 8.8 in tension | 49 N | 6059 N | 0.01 | PASS |

### 3.2 Owner's assumption, 30 kg per mount (information)

| Case | Quantity | Value | Allowable | Utilisation | Result |
|---|---|---|---|---|---|
| (a) vertical 2 g | force on the mount | uplift 588.6 N | | | |
| (a) vertical 2 g | force per foot fastener (foot alone carries the mount) | by width: outer screw 117.8 N, inner screw 176.5 N; equal quarters 147.2 N; with prying up to 315.7 N | | | |
| (a) vertical 2 g | foot, net section of the strip at the rivet nut hole, split by width | 82.6 MPa | 93.3 MPa | 0.89 | PASS |
| (a) vertical 2 g | GOVERNING: foot, outer strip, equal quarters on the four screws | 103.2 MPa | 93.3 MPa | 1.11 | FAIL |
| (a) vertical 2 g | bound, not expected: two foot screws carry all (foot not seated flat) | 206.4 MPa | 93.3 MPa | 2.21 | FAIL (bound) |
| (a) vertical 2 g | rivet nut M5 pull-out of the 2.0 mm foot, with prying (hand estimate 2344 N, no maker value) | 316 N | 1563 N | 0.20 | PASS |
| (a) vertical 2 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 316 N | 7667 N | 0.04 | PASS |
| (a) vertical 2 g | foot screw M5 x 12 class 8.8 in tension, with prying | 316 N | 6059 N | 0.05 | PASS |
| (a) vertical 2 g | force per lug fastener (lugs alone carry the mount) | shear 397.1 N: 147.2 N vertical and 368.9 N along Z (offset 18.8 mm of the lug screws from the web, pair on the two screws 15 mm apart) | | | |
| (a) vertical 2 g | lug: rivet nut M5 in shear (distributor value 2200 N) | 397 N | 1467 N | 0.27 | PASS |
| (a) vertical 2 g | lug: bearing of the rivet nut body in the 1.3 mm plain hole | 43.6 MPa | 93.3 MPa | 0.47 | PASS |
| (a) vertical 2 g | lug: bearing of the screw M5 in the 2.0 mm wall of OAMR2-ARCH-01 | 39.7 MPa | 93.3 MPa | 0.43 | PASS |
| (a) vertical 2 g | lug screw M5 x 12 class 8.8 in shear | 397 N | 3498 N | 0.11 | PASS |
| (b) vertical 1 g plus side 0.5 g | force on the mount | uplift 557.5 N; force along the axle 294.3 N (taken wholly on this mount, upper bound) | | | |
| (b) vertical 1 g plus side 0.5 g | force per foot fastener (foot alone carries the mount) | by width: outer screw 111.6 N, inner screw 167.2 N; equal quarters 139.4 N; with prying up to 299.0 N; shear 73.6 N | | | |
| (b) vertical 1 g plus side 0.5 g | foot, net section of the strip at the rivet nut hole, split by width | 78.3 MPa | 93.3 MPa | 0.84 | PASS |
| (b) vertical 1 g plus side 0.5 g | GOVERNING: foot, outer strip, equal quarters on the four screws | 97.8 MPa | 93.3 MPa | 1.05 | FAIL |
| (b) vertical 1 g plus side 0.5 g | bound, not expected: two foot screws carry all (foot not seated flat) | 195.5 MPa | 93.3 MPa | 2.09 | FAIL (bound) |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 pull-out of the 2.0 mm foot, with prying (hand estimate 2344 N, no maker value) | 299 N | 1563 N | 0.19 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M5 thread (maker: thread breaking force 11500 N) | 299 N | 7667 N | 0.04 | PASS |
| (b) vertical 1 g plus side 0.5 g | foot screw M5 x 12 class 8.8 in tension, with prying | 299 N | 6059 N | 0.05 | PASS |
| (b) vertical 1 g plus side 0.5 g | foot: bearing of the rivet nut body in the 1.3 mm plain hole (shear 73.6 N) | 8.1 MPa | 93.3 MPa | 0.09 | PASS |
| (b) vertical 1 g plus side 0.5 g | force per lug fastener (lugs alone carry the mount) | shear 445.3 N: 139.4 N vertical and 423.0 N along Z (offset 18.8 mm of the lug screws from the web, pair on the two screws 15 mm apart, plus the force along the axle) | | | |
| (b) vertical 1 g plus side 0.5 g | lug: rivet nut M5 in shear (distributor value 2200 N) | 445 N | 1467 N | 0.30 | PASS |
| (b) vertical 1 g plus side 0.5 g | lug: bearing of the rivet nut body in the 1.3 mm plain hole | 48.9 MPa | 93.3 MPa | 0.52 | PASS |
| (b) vertical 1 g plus side 0.5 g | lug: bearing of the screw M5 in the 2.0 mm wall of OAMR2-ARCH-01 | 44.5 MPa | 93.3 MPa | 0.48 | PASS |
| (b) vertical 1 g plus side 0.5 g | lug screw M5 x 12 class 8.8 in shear | 445 N | 3498 N | 0.13 | PASS |
| (c) braking 0.5 g along X | force on the mount | force along X 147.2 N at the axle, 42.9 mm above the foot | | | |
| (c) braking 0.5 g along X | force per foot fastener | outer screw: tension 22.6 N from the overturning moment, 40.5 N with prying; shear 36.8 N (four screws) | | | |
| (c) braking 0.5 g along X | foot, net section of the strip at the rivet nut hole, split by width | 15.9 MPa | 93.3 MPa | 0.17 | PASS |
| (c) braking 0.5 g along X | GOVERNING: foot, outer strip, equal quarters on the four screws | 15.9 MPa | 93.3 MPa | 0.17 | PASS |
| (c) braking 0.5 g along X | bound, not expected: two foot screws carry all (foot not seated flat) | 23.3 MPa | 93.3 MPa | 0.25 | PASS (bound) |
| (c) braking 0.5 g along X | rivet nut M5 pull-out of the 2.0 mm foot, with prying (hand estimate 2344 N, no maker value) | 40 N | 1563 N | 0.03 | PASS |
| (c) braking 0.5 g along X | rivet nut M5 thread (maker: thread breaking force 11500 N) | 40 N | 7667 N | 0.01 | PASS |
| (c) braking 0.5 g along X | foot screw M5 x 12 class 8.8 in tension, with prying | 40 N | 6059 N | 0.01 | PASS |
| (c) braking 0.5 g along X | foot: bearing of the rivet nut body in the 1.3 mm plain hole (shear 36.8 N) | 4.0 MPa | 93.3 MPa | 0.04 | PASS |
| (c) braking 0.5 g along X | force per lug fastener (lugs alone carry the mount) | tension 73.6 N on each of the two screws of one lug (screw axis along X) | | | |
| (c) braking 0.5 g along X | lug: rivet nut M5 pull-out of the 2.0 mm lug (hand estimate) | 74 N | 1563 N | 0.05 | PASS |
| (c) braking 0.5 g along X | lug screw M5 x 12 class 8.8 in tension | 74 N | 6059 N | 0.01 | PASS |

### 3.3 Short form

| Basis | Check | (a) | (b) | (c) |
|---|---|---|---|---|
| Model share 33.5 percent | foot sheet, equal quarters (governing) | 0.74 | 0.86 | 0.11 |
| Model share | foot sheet, split by width | 0.59 | 0.69 | 0.11 |
| Model share | screws, rivet nuts, bearing (foot and lugs) | 0.31 | 0.45 | 0.03 |
| 30 kg per mount (information) | foot sheet, equal quarters | 1.11 | 1.05 | 0.17 |
| 30 kg per mount (information) | foot sheet, split by width | 0.89 | 0.84 | 0.17 |

Strength verdict: **PASS** for the WHB-02 share of the model. With 30 kg on this mount, which the model does not show, the outer foot strip would be at 1.11 and 1.05 with equal quarters (FAIL) and at 0.89 and 0.84 with the split by width. No fastener is added. The rivet nut pull-out value is a hand estimate, the maker gives none: to confirm on the delivered unit. The bound "two foot screws carry all" (1.48 and 1.73) shows why the fit of section 4 matters: the result holds for a foot that sits flat on the base with all four screws in.

## 4. Fit: foot screws against lug screws

What the drawing states (OAMR2-WHB-02_rev_R7.pdf (project record), text read from the PDF: sheet 1 note 4, sheet 2 bend table, sheet 4 first-part inspection; inspection dimensions from index.json (project record), controls of OAMR2-WHB-02): general tolerances ISO 2768-mK; position tolerance +/-0.1 for every hole of a pattern that mates with another part; +/-0.2 between patterns on one face; flange lengths (flange height) +/-0.3; across bends ISO 2768-m; bend angle +/-1 degree; inspection dimensions C1 28.8 +/-0.3 (inner side of the web to the far end of the lugs), C3 101.9 +/-0.3 (over the foot and the top edge), C4 52.0 +/-0.1 (hole to hole in one pattern), C5 28.88 +/-0.3 (web hole H2 to the outside face of the foot). No inspection dimension ties the foot holes to the lug holes.

**Stack along Z (the 0.6 mm of the question).** On WHB-02 the foot holes lie 10.2 mm on one side of the web and the lug holes 17.8 mm on the other side (Z 115 and Z 145, 30.0 mm apart); the mating holes are at Z 115 in OAMR2-BASE-01 and at Z 145 in OAMR2-ARCH-01.

| Contribution | Value | Source |
|---|---|---|
| Foot holes to the web: flange length of the foot | +/-0.3 | drawing, sheet 1 note 4 and sheet 2 (flange height +/-0.3) |
| Lug holes to the web: flange length of the lugs | +/-0.3 | drawing, sheet 1 note 4 and sheet 2; inspection dimension C1 |
| Sum, worst case, on the 30.0 mm between foot holes and lug holes | +/-0.60 | arithmetic sum; root sum of squares 0.42 |
| Play of the foot screws, M5 in dia 5.5 | 0.25 radial | OAMR2-BASE-01.json (project record) |
| Play of the lug screws, M5 in dia 5.3 | 0.15 radial | OAMR2-ARCH-01.json (project record) |
| Summed play | 0.40 | |
| Margin, worst case | 0.40 - 0.60 = -0.20 | does not close |
| Margin, root sum of squares | 0.40 - 0.42 = -0.02 | does not close |
| Not counted: position of the holes in BASE-01, ARCH-01 and WHB-02 (+/-0.1 each by the drawings), rivet nut in its hole (up to 0.10 radial for a hole dia 7.1 +0.1 and a body dia 7.0) | makes it worse | drawings, sheet 1 note 4; BOM sheet Rivet nuts and inserts, rows 3 and 17 |
| Not counted: play of OAMR2-ARCH-01 on the base, if its own screws are tightened after the lug screws | makes it better | to confirm in the assembly sequence |

**Stack in height (not named in the question, same joint).** The foot is pulled flat on the base, so there is no play in height at the foot. The lug holes must then meet the holes of OAMR2-ARCH-01 within the play of the lug screws alone, 0.15 mm radial. The drawing holds the height of the web and lug holes above the outside face of the foot to +/-0.3 (C5). Worst case 0.30 against 0.15: does not close. This is my reading of inspection dimension C5; the audit did not name this direction.

**Result of the fit question: it does not close with the tolerances that the drawing states; the audit figure of about 0.6 mm against 0.40 mm is confirmed along Z, and the height adds a second direction. Fit: to confirm on the delivered unit.** Measure to take on each delivered OAMR2-WHB-02 before coating, with screws or pins M5 in the set rivet nuts:
1. distance along Z from the line of the four foot nuts to the lug nuts: 30.0 mm, allowed +/-0.40 (better +/-0.25, so that the mating holes keep some of the play);
2. height of the lug nuts above the lower face of the foot: 75.9 mm and 90.9 mm (Y 130 and 145 less 54.1), allowed +/-0.15;
3. trial fit on the base with OAMR2-ARCH-01: all eight screws enter by hand before any is tightened.

Without changing OAMR2-BASE-01: if the assembly guide already tightens the foot and lug screws of WHB-02 before the screws that fix OAMR2-ARCH-01 to the base, the play of the arch helps (to confirm in the assembly guide; a change of the sequence is not proposed); or put the two dimensions above on the drawing of WHB-02 as inspection dimensions in a later revision. Larger holes under the foot (dia 8.7 with washer, as under the other feet) would be a change of OAMR2-BASE-01 and are the owner's choice for a later revision. None of this is a strength measure and nothing is changed now.

## 5. Material and ratings

DC01 yield used: 140 MPa, the lower end of the range for DC01. I could not read the standard EN 10130 itself (it is a paid document), so no clause is cited. The source used is the catalogue page of a steel maker, https://industry.arcelormittal.com/catalogue/B10/EN, read again on 19 Dec 2026 (also cited in issue 5, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 140): DC01 per EN 10130, thickness 0.7 to 3 mm, Re 140 to 280 MPa, Rm 270 to 410 MPa, A80 at least 28 percent. The page states the range only; it has no note on a design value. 140 MPa is the only value that can be counted on without a certificate, and it is the minimum that the owner's decision names. The drawing allows DC01 or SPCC (index.json (project record), field material); no value for SPCC was read. The yield of the delivered sheet is to confirm on the delivered unit (mill certificate).

## 6. Inputs and their sources

| Input | Source |
|---|---|
| Robot mass 120 kg, 60 kg per driven wheel, cases, safety factor 1.5 | owner decisions of 19 Dec 2026 (top of this file) |
| Web centre planes Z 126.2 (WHB-02) and 238.0 (WHB-01), wheel plane Z 200.6, wheel radius 100.0, axle Y 98.0 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 84, 86, 160, 195 |
| WHB-02 (R7 in package rev 4.5): thickness 2.0, box X +/-114.5, Y 54.1 to 156.0, Z 104.5 to 156.0; bends r 2.4; foot bend axis Y 58.5, Z 122.8; nut holes H4 to H11 | OAMR2-WHB-02.json (project record) (body, bends, holes, rivets) |
| Foot length 211 (bend B3), end distance 10.45 (flat pattern, holes at 46.7 and 236.7 on the line 36.25 to 247.25) | OAMR2-WHB-02.json (project record) (bends); index.json (project record) (near_bend_holes of OAMR2-WHB-02) |
| Holes dia 5.5 in BASE-01 at X +/-65, +/-95, Z +/-115; holes dia 5.3 in ARCH-01 at X +/-115, Y 130, 145, Z +/-145 | OAMR2-BASE-01.json (project record) (H30 to H41), OAMR2-ARCH-01.json (project record) (H95 to H102) |
| Screws ISO 4762 M5 x 12, class 8.8 | mechanical BOM rev 4.5, sheet Fasteners, row 53 |
| Loss of W per countersunk M5 hole 5.16 mm3 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 190 (160.0 - 144.519, three holes) |
| Tolerances: flange lengths +/-0.3, hole position +/-0.1 in a mating pattern, inspection dimensions C1 to C5 | OAMR2-WHB-02_rev_R7.pdf (project record), sheet 1 note 4, sheet 2, sheet 4 (text read from the PDF); index.json (project record), controls of OAMR2-WHB-02 |
| The audit finding | triage_C.md (project record) |
| DC01 yield 140 MPa, allowable 140 / 1.5 = 93.3 MPa | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 140: catalogue page of a steel maker, DC01 per EN 10130: Re 140 to 280 MPa, https://industry.arcelormittal.com/catalogue/B10/EN (read again on 19 Dec 2026; see the note on the yield). The standard EN 10130 itself was not read. |
| Rivet nut M5 GESIPA 1433712: thread breaking force 11500 N, tightening torque 8.00 Nm, thread length 6.50 mm, hole 7.10, body dia 7 | maker page https://www.gesipa.com/products/splined-blind-rivet-nuts/1433712-blind-rivet-nuts-steel-splined-small-head-m-5-x-7-x-125/ (read 19 Dec 2026). The page gives no test conditions and no pull-out, spin-out or shear value in a sheet. |
| Rivet nut M5: shear strength 2200 N | distributor page https://www.sfs.ch/CH/en/dl/p/1433712 (read 19 Dec 2026); not on the maker page |
| Rivet nut M5 pull-out of the countersunk 2.0 mm sheet: 2344 N | hand estimate, not a maker value: shear of the sheet round the 7.1 hole over the 1.3 mm plain hole at yield, pi x 7.1 x 1.3 x 140 / 1.732 (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 348). To confirm on the delivered unit. |
| Screws class 8.8, zinc plated | mechanical BOM rev 4.5, sheet Fasteners, rows 53, 54, 58 |
| Stress area M5 14.2 mm2, M6 20.1 mm2; yield 640 MPa of class 8.8; E 210000 MPa | handbook values |

## 7. What was not calculated

- No plate model and no test. The share of foot and lugs is bounded, not calculated.
- OAMR2-BASE-01 and OAMR2-ARCH-01 themselves (floor under the foot, walls at the lugs, the fixing of ARCH-01 on the base) are not checked.
- The web of WHB-02 (axle bearing, brake housing screws) is not part of the question and is not checked here.
- The fit is a tolerance stack by hand on the feature records and the stated tolerances; nothing was measured on a part; the drawing PDF was read as text only (no picture), the drawing of OAMR2-ARCH-01 and the assembly guide were not opened.

Result for the release: Q28, the fixing of OAMR2-WHB-02 passes the owner's cases with safety factor 1.5 for its real share of the wheel load (largest utilisation 0.86); the fit of its foot and lug screws does not close in the worst case of the stated tolerances and is to confirm on the delivered unit (30.0 +/-0.40 mm along Z between foot nuts and lug nuts, lug nuts 75.9 and 90.9 +/-0.15 mm above the foot face, trial fit of all eight screws); nothing is changed.


Structural engineer, 19 Dec 2026
