> State in package rev 4.6 issue 8 of 30 December 2026: paper of package rev 4.5 issue 3, carried with its text unchanged. Calculation of the structural engineer of the design team for the load cases of the owner of the design, taken into the package as written. Hand calculation, no plate model, no test. A file name marked "project record" is a file of the design team outside this package; the calculation WHB-01 of 18 Dec 2026 (issue 5) is an earlier issue and is not part of the package; the calculation WHB-01 of this folder is issue 7, written under the acceptance criterion that the owner of the design set on 20 December 2026, and it keeps issue 6 of 19 Dec 2026 inside as the earlier issue.

> Package rev 4.6, material of the sheet steel parts: this paper is history and stays word for word. Statement of the structural engineer of the design team: the calculation was made with a yield of 140 MPa and is not recalculated; it stays valid with the sheet steel of package rev 4.6 (2.0 mm: S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required; minimum yield 235 MPa or more). Table of the yield value of each calculation: sheet_parts_yield_used.csv (project record).

Strength PASS: the 4 screws ISO 4762 M6 x 16 and the 4 rivet nuts M6 of a castor pass the owner's cases with safety factor 1.5 (largest utilisation 0.07; one quarter of 120 kg per castor); fit: to confirm on the delivered unit, because with a plate hole of 6.2 mm (radial play 0.10 mm) the stack of the stated tolerances does not close and the fourth screw can bind.

# Q27: fixing of the four castors on OAMR2-BASE-01 (16 screws ISO 4762 M6 x 16 into rivet nuts M6)

Calculation Q27, issue 1 of 19 Dec 2026. Question Q27 of the decisions record of rev 4.5; source: triage_B.md (project record) (row U1). Script: issue2_calc.py (project record), numbers: issue2_calc_out.txt (project record). Hand formulas, no plate model, no test.

## Owner decisions used (final, as given to the structural engineer on 19 Dec 2026)

- This is an R&D laboratory robot, not industrial equipment.
- Robot mass maximum 120 kg. Two driven wheels carry the load, the casters are ignored (conservative): 60 kg static per driven wheel. Each driven wheel is held by two WHB-01 mounts at 2.0 mm: 30 kg static per mount. If the model shows a different number of mounts, the model is used and this is said.
- Load cases per mount: (a) vertical 2 g total; (b) vertical 1 g plus side 0.5 g of the wheel load at the tyre contact; (c) braking 0.5 g along X at the axle.
- DC01 minimum yield per EN 10130; rivet nut pull-out and shear from the GESIPA data sheet. Safety factor 1.5 on yield and on the rivet nut ratings (laboratory robot).
- Reported for each case: force per mount, force per fastener, stress at the critical section, utilisation, PASS or FAIL.
- If every case passes the part is released as it is. If a case fails: fasteners are added only (more rivet nuts or screws in the existing flanges; outside dimensions, mating holes and assembly sequence kept); no doublers, no new parts, no thickness change. WHB-01 stays at 2.0 mm.

## 1. The joint

Four purchased castors (plate body "GH-LPA035_G15" of the castor LPA-VSTH 35K in the model). Per castor: plate 60 x 60 mm (X 245 to 305, Z 185 to 245 for the front right one), upper face at Y 52.0 on the lower face of OAMR2-BASE-01 (floor Y 52.0 to 54.0); 4 screws ISO 4762 M6 x 16, class 8.8, from below through the plate (hole 6.2, model value) into 4 rivet nuts M6 (GESIPA 1433713) of OAMR2-BASE-01, pattern 45.0 x 45.0 mm (X 252.5 and 297.5, Z 192.5 and 237.5; holes dia 9.1, countersunk dia 10.5 on the lower face). Castor wheel axle at X 260.0, Y 17.5: the wheel touches the floor 15.0 mm from the plate centre (swivel offset, model value) and 52.0 mm below the plate.

## 2. Load taken

The share of a castor cannot be derived from the mass geometry: the robot stands on two driven wheels in the middle (X 0) and four castors (X +/-275), six points, so the split depends on the stiffness and on the height setting of the wheels, and the owner ignores the castors for the wheel calculation. **Taken, as the conservative castor case: one quarter of 120 kg = 30 kg per castor (294.3 N at 1 g), with the owner's cases applied to it.** This counts the mass twice against the wheel calculation, on the safe side.

## 3. Strength

Allowable fastener load = rating / 1.5; allowable stress 140 / 1.5 = 93.3 MPa.

| Case | Quantity | Value | Allowable | Utilisation | Result |
|---|---|---|---|---|---|
| (a) vertical 2 g | force on the castor | 588.6 N vertical, pressing the plate on the base; contact point up to 15.0 mm from the plate centre (swivel offset), inside the screw pattern of 45 x 45 | | | |
| (a) vertical 2 g | force per screw | 0 N tension, 0 N shear from the load (the plate is pressed on; the screws keep their preload) | | | |
| (b) vertical 1 g plus side 0.5 g | force on the castor | 294.3 N vertical and 147.2 N sideways at the floor, 52.0 mm below the plate; moment 147.2 x 52.0 + 294.3 x 15.0 = 12066 Nmm (the relief by the vertical load is not counted) | | | |
| (b) vertical 1 g plus side 0.5 g | force per screw | tension 134.1 N on two screws (moment / (2 x 45)); shear 36.8 N on each of four | | | |
| (b) vertical 1 g plus side 0.5 g | screw M6 class 8.8 in tension | 134 N | 8576 N | 0.02 | PASS |
| (b) vertical 1 g plus side 0.5 g | screw M6 class 8.8 in shear | 37 N | 4951 N | 0.01 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M6 thread (maker: thread breaking force 11500 N) | 134 N | 7667 N | 0.02 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M6 pull-out of the 2.0 mm base sheet (hand estimate 3004 N, no maker value) | 134 N | 2003 N | 0.07 | PASS |
| (b) vertical 1 g plus side 0.5 g | rivet nut M6 in shear (no maker value for M6; the M5 value 2200 N of the distributor page is taken as a stand-in) | 37 N | 1467 N | 0.03 | PASS |
| (b) vertical 1 g plus side 0.5 g | bearing of the rivet nut body (dia 9.0) in the 1.3 mm plain hole of the base | 3.1 MPa | 93.3 MPa | 0.03 | PASS |
| (c) braking 0.5 g along X | force on the castor | 147.2 N along X at the floor; the castor is not braked and swivels, so this is the horizontal force of case (b) in another direction; same screw forces as in case (b) or less | | | |
| (c) braking 0.5 g along X | largest utilisation, as case (b) |  | | 0.07 | PASS |

Strength verdict: **PASS**, largest utilisation 0.07. The vertical load goes through the plate into the base by contact; the screws see only the side and braking forces. Rivet nut M6: the maker page gives a thread breaking force of 11500 N, the same figure as for M5, without test conditions, and no pull-out or shear value in a sheet; pull-out is a hand estimate (shear of the sheet round the 9.1 hole over the 1.3 mm plain hole at yield): to confirm on the delivered unit. The margin is large (factor of 14 or more on every rating; 14.9 by calculation, rounded down), so the open ratings do not put the verdict in question.

## 4. Fit: will the fourth screw go in

Radial play of one screw in the plate: (6.2 - 6.0) / 2 = 0.10 mm. All four screws go in if, with the plate shifted and turned to its best place, every plate hole is within this play of its nut thread.

| Contribution | Value | Source |
|---|---|---|
| Plate hole dia 6.2, screw 6.0 | play 0.10 radial | triage_B.md line 17 (model value of the purchased plate; the maker document was not opened) |
| Audit stack: position of the plate hole 0.283, position of the thread 0.383 (0.283 for the hole in the base plus 0.10 for the rivet nut in its hole) | 0.10 - 0.283 - 0.383 = -0.566 | triage_B.md line 17 (the three figures are the audit's; that they stand for a general position tolerance of +/-0.2 in two directions and for the nut in its hole is my reading, triage_B.md line 9) |
| What the drawing of the base states: "Position tolerance +/-0.1 for every hole of a pattern that mates with another part" | +/-0.1 in two directions: 0.141 radial (0.10 if the figure is read as a radial zone) | OAMR2-BASE-01_rev_R12.pdf (project record), sheet 1 note 4, and sheet 4 "mating hole patterns +/-0.1 within the pattern" (text read from the PDF). The inspection dimensions C4, C5 (+/-0.2) are between patterns, none is inside the castor pattern (index.json (project record), controls of OAMR2-BASE-01) |
| Rivet nut M6 in its hole: hole dia 9.1 +0.1 / 0, body dia 9 | 0.05 to 0.10 radial | BOM sheet Rivet nuts and inserts, rows 4 and 17 (the hole tolerance is the team's value, not the maker's) |
| Thread axis in the base, worst case with the drawing tolerance | 0.141 + 0.10 = 0.241 radial | sum |
| Plate hole pattern of the purchased castor | not known | maker value: to confirm on the delivered unit |
| Margin with a perfect plate | 0.10 - 0.241 = -0.141 | does not close |

So the stack does not close by calculation even with the tolerance that the drawing states and a perfect castor plate (-0.141; -0.10 with the radial reading); with the general tolerance of the audit it is -0.566. The joint is the same as in rev 4.4 (triage_B.md line 17). In the worst case the fourth screw binds; whether it does on a real part depends on the measured values below.

**Under which measured values it fits.** Measure on the delivered castor: the diameter D of the four plate holes and the six centre distances of the pattern (four sides, nominal 45.0; two diagonals, nominal 63.64). Measure on the delivered OAMR2-BASE-01, with screws M6 turned into the four set nuts: the same six distances. The four screws go in when, for each of the six distances, the plate value and the base value differ by no more than D - 6.0 (0.20 mm for D = 6.2; the two screws of a pair share the difference). This is a necessary condition for each pair of screws; the trial fit of step 1 below decides. By calculation from the tolerances alone the fit needs D at least 6.0 + 2 x (0.241 + e), where e is the radial position error of the plate holes: 6.49 mm for a perfect plate (6.482 by calculation, rounded up); 6.6 mm covers e up to 0.05 mm (0.059 by calculation, rounded down), 7.0 mm covers e up to 0.25 mm (0.259 by calculation, rounded down).

**Fix without changing OAMR2-BASE-01.**
1. Note for the first build: check the castor plate as above before assembly; enter all four screws by hand before tightening any.
2. If a screw binds: open the four holes of the castor plate (purchased part) from 6.2 to 6.6 mm (medium clearance hole for M6, ISO 273, handbook value) or, if that is not enough, to 7.0 mm (coarse series), and put a washer ISO 7089 - 6 under each screw head. Play 0.30 or 0.50 radial: it covers the base (0.241) with a plate error up to 0.05 or 0.25 mm (0.059 and 0.259 by calculation, rounded down). To cover the audit worst case (0.666 radial) the plate hole would have to be 7.4 mm; that is not proposed. Opening the holes of a purchased part is the owner's word (question Q27).
3. A different screw does not help: no standard M6 screw is thinner than its thread. The real thread is a little under 6.0 (tolerance class 6g, 5.79 to 5.97 mm, handbook value), which adds 0.01 to 0.10 mm of play and is not counted.

Fit verdict: **to confirm on the delivered unit.** Exact measure: hole diameter of the four plate holes (model: 6.2) and the six centre distances of the plate pattern against the same six distances of the set nuts in the base; criterion: difference of each distance not more than D - 6.0 mm.

## 5. Material and ratings

DC01 yield used: 140 MPa, the lower end of the range for DC01. I could not read the standard EN 10130 itself (it is a paid document), so no clause is cited. The source used is the catalogue page of a steel maker, https://industry.arcelormittal.com/catalogue/B10/EN, read again on 19 Dec 2026 (also cited in issue 5, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 140): DC01 per EN 10130, thickness 0.7 to 3 mm, Re 140 to 280 MPa, Rm 270 to 410 MPa, A80 at least 28 percent. The page states the range only; it has no note on a design value. 140 MPa is the only value that can be counted on without a certificate, and it is the minimum that the owner's decision names. The drawing allows DC01 or SPCC (index.json (project record), field material); no value for SPCC was read. The yield of the delivered sheet is to confirm on the delivered unit (mill certificate).

Rivet nut M6 GESIPA 1433713: maker page https://www.gesipa.com/products/splined-blind-rivet-nuts/1433713-blind-rivet-nuts-steel-splined-small-head-m-6-x-9-x-155/ (read 19 Dec 2026): hole 9.10, body dia 9, thread length 8.00 mm, tightening torque 12.00 Nm, thread breaking force 11500 N; no pull-out, spin-out or shear value in a sheet, no test conditions. The distributor page for the M6 nut (https://www.sfs.ch/CH/en/dl/p/1433713) could not be read (login page).

## 6. Inputs and their sources

| Input | Source |
|---|---|
| Robot mass 120 kg, cases, safety factor 1.5 | owner decisions of 19 Dec 2026 (top of this file) |
| 16 screws ISO 4762 M6 x 16 through the purchased plate, hole 6.2, into M6 rivet nuts of OAMR2-BASE-01; stack -0.566 | triage_B.md (project record) |
| Rivet nut pattern 45.0 x 45.0, holes dia 9.1 countersunk dia 10.5 on the lower face | OAMR2-BASE-01.json (project record), holes H114 to H129 and the 16 rivet nuts M6 |
| Castor plate 60 x 60, upper face Y 52.0; wheel axle X 260.0, Y 17.5 (offset 15.0, height 52.0) | model dump v24A1/index.json, bodies 184, 185, 186 (bounding boxes) |
| Base floor Y 52.0 to 54.0, thickness 2.0 | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 84; index.json (project record) |
| Screw class 8.8 | mechanical BOM rev 4.5, sheet Fasteners, row 58 |
| Rivet nut GESIPA 1433713, hole dia 9.1 +0.1 / 0, body 9 x 15.5 | mechanical BOM rev 4.5, sheet Rivet nuts and inserts, rows 4 and 17 |
| Position tolerance +/-0.1 for every hole of a pattern that mates with another part; +/-0.2 between patterns | OAMR2-BASE-01_rev_R12.pdf (project record), sheet 1 note 4 and sheet 4 (text read from the PDF) |
| ISO 273 clearance hole 6.6 for M6, thread tolerance 6g, washer ISO 7089 | handbook values, not read from the standards |
| DC01 yield 140 MPa, allowable 140 / 1.5 = 93.3 MPa | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 140: catalogue page of a steel maker, DC01 per EN 10130: Re 140 to 280 MPa, https://industry.arcelormittal.com/catalogue/B10/EN (read again on 19 Dec 2026; see the note on the yield). The standard EN 10130 itself was not read. |
| Rivet nut M5 GESIPA 1433712: thread breaking force 11500 N, tightening torque 8.00 Nm, thread length 6.50 mm, hole 7.10, body dia 7 | maker page https://www.gesipa.com/products/splined-blind-rivet-nuts/1433712-blind-rivet-nuts-steel-splined-small-head-m-5-x-7-x-125/ (read 19 Dec 2026). The page gives no test conditions and no pull-out, spin-out or shear value in a sheet. |
| Rivet nut M5: shear strength 2200 N | distributor page https://www.sfs.ch/CH/en/dl/p/1433712 (read 19 Dec 2026); not on the maker page |
| Rivet nut M5 pull-out of the countersunk 2.0 mm sheet: 2344 N | hand estimate, not a maker value: shear of the sheet round the 7.1 hole over the 1.3 mm plain hole at yield, pi x 7.1 x 1.3 x 140 / 1.732 (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 348). To confirm on the delivered unit. |
| Screws class 8.8, zinc plated | mechanical BOM rev 4.5, sheet Fasteners, rows 53, 54, 58 |
| Stress area M5 14.2 mm2, M6 20.1 mm2; yield 640 MPa of class 8.8; E 210000 MPa | handbook values |

## 7. What was not calculated

- No plate model and no test. The floor of OAMR2-BASE-01 under the castor plate (local bending under 2 g) is not checked.
- The castor itself (its load rating, its plate thickness, its swivel bearing) is a purchased part and is not checked; the maker document was not opened, the plate values are model values.
- The real share of a castor in the robot mass is not calculated (one quarter of 120 kg is taken).
- The fit is a tolerance stack by hand; nothing was measured on a part.

Result for the release: Q27, the castor screws and rivet nuts pass the owner's cases with safety factor 1.5 (largest utilisation 0.07, 30 kg per castor); the fit of the fourth screw in the 6.2 mm plate hole is to confirm on the delivered unit (plate hole diameter and the six centre distances of the 45 x 45 pattern on plate and base), and if a screw binds the castor plate holes are opened to 6.6 mm (7.0 mm if needed) with a washer under the screw head, on the owner's word, OAMR2-BASE-01 unchanged.


Structural engineer, 19 Dec 2026
