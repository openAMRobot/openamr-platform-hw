# OpenAMRobot 2.0 rev24: hand calculations and model values

> State in package rev 4.6 issue 7 of 28 December 2026: this paper is the calculation paper of package rev 4.4, carried as the earlier issue; its text is unchanged but for the name of a person, which package rev 4.6 replaces by his role in two sentences, and for the words "by the design team" at the end of the sentence that nothing was built, measured or powered (package rev 4.6 issue 7). It holds no calculation of OAMR2-WHB-01 (its section 9). The calculations of package rev 4.5 issue 3 are in this folder: WHB-01_calculation_issue7.md, Q27_castor_screws_calculation.md, Q28_WHB-02_foot_calculation.md. Package rev 4.6: for the lift base joint (section 8 of this paper) the strength check of MEC-019 rev G with the lift column at BP000 and at BP050 is MEC-019_lift_base_plate_BP050_strength.md; the example load of section 8 stays an example. Section 9 item 1 of this paper lists the arch top as not done: in package rev 4.6 the parts that carry the plate are checked in BP050_support_structure_strength.md and the arch top sheet behind and around the plate, build position BP000, in calculation note ARCH-01, issue 2 (ARCH-01_calculation_issue2.md). The first-build check at rated load of the wheel mounts is Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md.

Package rev 4.1, model rev24, 16 Dec 2026. Replaces the calculations of package rev 4.0.


## 1. Status and rules

1. Every result in this document is a calculation, not a test. Nothing was built, measured or powered by the design team.
2. Input values come from Fact_sheet_rev24.md, from the brief for package rev 4.1 with its section Delta 2, from the mounting data sheet, from the regenerated model of the two assemblies and from datasheets named there. A value that has no source is written as "to be taken from the BOM" or "to be confirmed from the datasheet". No mass and no rating was invented.
3. Frame: X forward, Y up (height above the floor), Z right, in mm. Left is Z negative.
4. g = 9.81 m/s2. Steel: E = 210 000 N/mm2.
5. The calculations are simple statics by hand. No FEA was run for this document.
6. Owner of the open inputs: to be assigned by the design owner. Electrical inputs: the electrical lead.
7. Configurations: A1 Orin Base (standard build) and B1 Thor Base (reserved option).

## 2. What is carried over and what is redone

| Section of package rev 4.0 | Status in package rev 4.1 |
|---|---|
| 3. Mass in the front bay | redone for A1 and B1 |
| 4. Insert pull-out | arithmetic unchanged; joint list redone for one flat carrier with 4 screws, two cable saddles and two clamp bars |
| 5. Clearance stack | redone from the regenerated model |
| 6. Load cases of the units | redone: reComputer on 4 x M3 from below, Thor under two clamp bars, RSD-300B-24 bolted to the deck |
| 7.1 LiDAR tongue | carried over unchanged |
| 7.2 Deck | wording updated, numbers unchanged |
| 8. Lift base joint | carried over unchanged |

## 3. Mass added or removed in the front bay, per configuration

Result class: calculation, not a test.

### 3.1 Inputs

| Item | Mass | Source |
|---|---|---|
| Mean Well RSD-300B-24 (B1) | 1.19 kg | datasheet value in the fact sheet |
| reComputer J4011 (A1) | to be taken from the BOM | |
| Jetson AGX Thor dev kit (B1) | to be taken from the BOM | |
| Carrier CAR-01 rev C (flat, 140 x 244), 2 clamp bars STR-02 rev C (B1), 2 cable saddles CS-01, holder NAV-H01 | to be taken from the BOM | |
| Drive bridge ZB-01 rev G | about 324 g (rev F: 381 g) | brief for package rev 4.1 |
| Rear wall TW-02 rev F | about 524 g (rev E: 553 g) | brief for package rev 4.1 |
| Wheel bracket WHB-02 R5 (two windows 64 x 64 closed), 2 off | heavier than R4; value not in the brief | |
| Bridge ELB-01 (rev P in package rev 4.4) | holes and tie slots changed against the previous revision; value not in the brief | |
| Base BASE-01 R10 | four access holes dia 8 added; value not in the brief | |

### 3.2 Known mass per configuration

| Configuration | Supply with a datasheet mass | Arithmetic | Known added mass |
|---|---|---|---|
| A1 | none | 0 | 0 kg |
| B1 | 1 x RSD-300B-24 | 1 x 1.19 | 1.19 kg |

Known change of the sheet parts against package rev 4.0, both configurations: ZB-01 381 - 324 = 57 g lighter, TW-02 553 - 524 = 29 g lighter, together 86 g lighter. The mass added by closing the windows of the two WHB-02 is not known. Both masses of the brief are stated as "about".

### 3.3 Position of the supply mass (B1)

Centre of the envelope in the regenerated model (X 144..240.5, Y 166.6..206.6, Z -236..-20):

- X (144 + 240.5) / 2 = 192.25
- Y (166.6 + 206.6) / 2 = 186.6
- Z (-236 - 20) / 2 = -128.0

The centre of mass is taken at the centre of the envelope. This is an assumption.

First moment about the centre line (Z = 0): 1.19 x (-128.0) = -152.3 kg mm, to the left.

Sideways shift of the centre of mass of the robot: shift = first moment / (M + m), with M the robot mass without the supply. M is to be taken from the BOM. Example only, with M = 90 kg (an earlier project estimate, not a BOM value) and the centre of mass of the robot on the centre line: 152.3 / (90 + 1.19) = 1.7 mm to the left.

Result: A1 adds no supply mass. B1 adds 1.19 kg on the left half of the deck. The castor load check QA-M-08 and the stability test QA-M-09 are done per configuration. Calculation, not a test.

## 4. Heat-set insert pull-out margin at 1.2 Nm

Result class: calculation, not a test.

### 4.1 Joints

| Joint | Screws | Insert set from | Pull of the screw on the insert |
|---|---|---|---|
| Carrier CAR-01 rev C to BASE-01 | 4 x ISO 7380-1 M4 x 10 from below | below (bottom face of the carrier) | pull-out direction |
| Cable saddle CS-01 (rev A in package rev 4.4) to BASE-01, 2 off | 1 x ISO 7380-1 M4 x 10 from below each | below | pull-out direction |
| Two clamp bars STR-02 rev C to the carrier (B1) | 2 x ISO 7380-1 M4 x 20 from above each, 4 in all | below (shoulder 4.6 mm) | into the plastic: the insert cannot pull out |

All inserts are M4 x 8.1 in PETG. In the first two joints the screw pulls the insert towards the face it was pressed in from, and the full screw preload acts as pull-out load on the insert. In the clamp bar joint the insert sits from below and the screw pulls it against its shoulder.

### 4.2 Preload from the torque

Formula: F = T / (K x d).

- T = tightening torque = 1.2 Nm.
- d = nominal thread diameter = 4 mm = 0.004 m.
- K = nut factor. It collects thread friction and friction under the head. Assumed K = 0.20 (dry, zinc plated steel screw in a brass insert, steel head on a coated steel sheet). This is an assumption.

Arithmetic: F = 1.2 / (0.20 x 0.004) = 1.2 / 0.0008 = 1500 N.

Sensitivity to the assumed friction:

| K | F = 1.2 / (K x 0.004) |
|---|---|
| 0.15 (oiled or smooth) | 2000 N |
| 0.20 (assumed) | 1500 N |
| 0.25 (rough, coated seat) | 1200 N |

### 4.3 Margin

Margin = R / F, with R the pull-out rating of the insert M4 x 8.1 in PETG.

R: to be confirmed from the insert datasheet. No source for R was available. No value is assumed here.

What R must be for a given margin at K = 0.20:

| Margin | Needed R = margin x 1500 N |
|---|---|
| 1.0 | 1500 N |
| 1.5 | 2250 N |
| 2.0 | 3000 N |

Reverse form, for use when R is known: T allowed = K x d x R / margin. With K = 0.20, d = 0.004 m and a margin of 1.5: T allowed = 0.000533 x R, with R in N and T in Nm.

| R from the datasheet (examples of the arithmetic only, not ratings) | T allowed at margin 1.5 |
|---|---|
| 1000 N | 0.53 Nm |
| 1500 N | 0.80 Nm |
| 2250 N | 1.20 Nm |

### 4.4 Service load on the same inserts

Carrier with a compute unit under a 2 g shock. The unit mass m is to be taken from the BOM. Results per kg of unit mass.

- Force: m x 2 x 9.81 = 19.62 N per kg.
- Direct share with 4 screws: 19.62 / 4 = 4.9 N per screw per kg.
- Tilting moment for a horizontal 2 g load. Lever = centre height of the unit above the carrier underside. reComputer: (67.5 + 133.5) / 2 - 54.2 = 46.3 mm. Thor: (67.5 + 124.4) / 2 - 54.2 = 41.75 mm.
- reComputer: moment = 19.62 x 46.3 = 908 N mm per kg. The two screw rows are 122 mm apart in X (272 - 150). Force on one row = 908 / 122 = 7.4 N per kg, on two screws: 3.7 N per screw per kg.
- Thor: moment = 19.62 x 41.75 = 819 N mm per kg. Force on one row = 819 / 122 = 6.7 N per kg, 3.4 N per screw per kg.
- Sum on the worst screw: below 9 N per kg of unit mass. For a unit of 2 kg this is below 18 N, about 1 percent of the 1500 N preload.

### 4.5 Result

1. The tightening torque governs the insert load. The service load does not.
2. At 1.2 Nm the insert sees about 1500 N (1200 to 2000 N for K 0.25 to 0.15). The 1.2 Nm limit is safe only if the insert datasheet gives a pull-out rating clearly above this load in PETG. This is open.
3. Rating values in datasheets are short-term values at room temperature. PETG creeps under a constant load, and more in a warm bay. The preload will fall with time. A retightening check belongs in the first build record.
4. The load case goes away if an insert is set from the face opposite to the screw, so that the screw pulls it into the plastic. Not changed in rev24.
5. The same arithmetic holds for the saddle screws. The clamp bar inserts are loaded into the plastic; there the preload loads the printed foot (12.1 x 14 x 8) in compression. The replacement instructions use 1.2 Nm maximum for both as a proposal, to be confirmed.
6. Calculation, not a test.

## 5. Clearance stack

Result class: values read from the brief and from the regenerated model, and simple subtraction. Calculation, not a test.

### 5.1 Under the deck (bay X 140..298)

| Level | Y | Arithmetic or source | Free height to the deck underside (Y 164) |
|---|---|---|---|
| Deck top | 165.2 | fact value | |
| Deck underside | 164.0 | 165.2 - 1.2 | 0 |
| Axis of the under-deck cable runs | 150.0 | harness data | 14.0 |
| reComputer top (A1) | 133.5 | model | 164 - 133.5 = 30.5 |
| Clamp bar STR-02 band top, both bars (B1) | 134.9 expected | the model read for this document still has the 8 mm band (top 132.9); the final band is 10 mm, so 132.9 + 2; to be read from the final model | 164 - 134.9 = 29.1 |
| Thor top (B1) | 124.4 | model, 67.5 + 56.9 | 164 - 124.4 = 39.6 |
| Carrier top (stop rim, 3 mm) | 70.0 | model, 67.0 + 3.0 | 94.0 |
| Underside of the compute unit | 67.5 | model | |
| Cross bar top of the carrier | 67.0 | model | 97.0 |
| Carrier underside | 54.2 | fact value | 109.8 |
| Bay floor | 54.0 | 164 - 110 clear height | 110.0 |

Checks on the stack:

1. reComputer: 133.5 - 67.5 = 66.0 mm, the enclosure height. Its underside is 0.5 mm above the cross bar top. The 0.5 mm is not explained (feet or a pad). It enters the screw penetration of section 6.1.
2. Thor: 124.4 - 67.5 = 56.9 mm, the envelope height 56.88 of the NVIDIA model. The fact sheet of package rev 4.0 gave the top at 123.9; the model value is used here.
3. Carrier underside 54.2 against the bay floor 54.0: 0.2 mm is not explained. To be checked on the model.
4. Exchange of the reComputer with carrier and bridge in place (brief, Delta 2). Lift over the stop rim: 3 mm; the unit top then stands at 133.5 + 3 = 136.5, 27.5 mm under the deck and 13.5 mm under the axis of the under-deck runs. Way out between the bridge front legs: unit 130 mm, gap 140 mm, 5 mm free on each side. Top of the front centre opening at Y 150 against the lifted unit top at 136.5: 13.5 mm free. The unit must first slide towards the bay centre, from Z -195.5..-74.5 to inside the gap at Z -70..70: at least 125.5 mm. CAD-derived arithmetic, not tried.
5. Access holes: BASE-01 R10 has four holes dia 8 under the M3 screws at X 150 and 260, Z -179.75 and -90.25. The head of an ISO 4762 M3 screw is 5.5 mm in diameter: 1.25 mm free all round.
6. Thor: the left end is at Z -258. The bridge side wall is at Z -262.7 (assembly review of package rev 4.0). 4.7 mm remain. The gap between the front legs is 140 mm and the Thor is 243 mm long. Whether it comes out with the bridge on is not shown by this arithmetic.
7. Cable bundles under the deck. The largest bundle (25.7 mm in the harness data) runs at X 182..200, Z -4 with its axis at Y 150: top at 162.9, 1.1 mm under the deck. The carrier ends at Z -2 and is flat, so nothing stands under this bundle. In B1 the front-left group (20.7 mm) passes over the Thor with 150 - 10.4 - 124.4 = 15.2 mm, and over the band of the clamp bar at Z -44..-24 with 150 - 10.4 - 134.9 = 4.7 mm (band top expected at 134.9).
8. Spine bundle under the rear flange of ELB-01: 24.2 mm bundle with its axis at Y 138, top at 150.1; the flange bottom is at Y 150 (harness data). The bundle touches the flange edge. Grommet strip is requested there (wiring and fixing draft, finding H-09).

### 5.2 Above the deck

| Level | Y | Arithmetic or source | Margin to the rule limit Y 215 | Margin to the scan plane Y 222.75 |
|---|---|---|---|---|
| LiDAR scan plane | 222.75 | fact value | | 0 |
| Rule limit for deck content | 215.0 | fact value | 0 | 7.75 |
| RSD-300B-24 top (B1) | 206.6 | 165.2 + 0.6 + 0.8 + 40 | 8.4 | 16.15 |
| Screw heads of the RSD-300B-24 (B1) | 170.3 | model | 44.7 | |
| RSD-300B-24 underside (B1) | 166.6 | 165.2 + 0.6 rivet nut head + 0.8 washer ISO 7089 M4 | | |
| Deck top | 165.2 | fact value | 49.8 | 57.55 |

Cables above the deck, from the harness data (axis height, cable diameter):

| Cable | Axis Y | Top of the cable | Against the rule limit Y 215 |
|---|---|---|---|
| C42 on the deck | 168.0 | 170.3 | 44.7 below |
| C43 on the deck (B1) | 170.0 | 174.0 | 41.0 below |
| C38 | 209.2 | 212.2 | 2.8 below |
| C37 | 215.2 | 219.2 | 4.2 above; 3.55 below the scan plane |
| C22, C25, C29f, C39 above the cartridge | 245.2 | 248.2 to 249.0 | 33 to 34 above; above the scan plane |

Findings:

1. The RSD-300B-24 stands 1.4 mm above the deck on four washers (0.6 + 0.8). The top is at 206.6, 8.4 mm under the rule limit. Nothing lies over the unit any more, so the open point of package rev 4.0 (a printed band 0.3 mm under the limit) is closed.
2. Because of the 1.4 mm gap the base of the supply does not touch the deck. The deck is not a heat sink for the unit as mounted. The free air rating of the data sheet applies; see section 6.3.
3. C37 and the four cables at Y 245.2 are above the rule limit as routed. Wiring and fixing draft, finding H-10. Checked by QA-M-27 on parts.

### 5.3 LiDAR stack

| Level | Y | Arithmetic |
|---|---|---|
| Tongue top (deck plane) | 165.2 | fact value |
| Standoff top | 190.2 | 165.2 + 25 |
| Plate LDR-04 R4 top, LiDAR base | 192.2 | 190.2 + 2.0 |
| Scan plane | 222.75 | fact value |
| Scan plane above the LiDAR base | 30.55 | 222.75 - 192.2 |

1. The standoff top is at Y 190.2. This is the height of the rev23 tongue top. The 25 mm standoffs give back the 25 mm that the deck lost. The scan plane stays at 222.75.
2. Rev23 gave the LiDAR base at 192.1. The rev24 stack gives 192.2. The 0.1 mm difference is not explained.
3. The value 30.55 mm (scan plane above the mounting face of the RPLIDAR S3) must be compared with the Slamtec drawing. This was open in rev23 and stays open.
4. Panel and cover edges are taken as unchanged from rev23: front panel upper edge 215.0, side panel upper edge 214.2, cover lower edge 232.1. Slot from 215.0 to 232.1, centre 223.55. The scan plane at 222.75 is 0.8 mm below the slot centre, 7.75 mm above the lower edge and 9.35 mm below the upper edge.

## 6. Load cases of the units, 2 g shock

Result class: calculation, not a test. Simple statics.

General assumptions:

1. Shock of 2 g as a static load, one direction at a time. Force = m x 2 x 9.81.
2. Gravity is not counted as a help. Friction is not counted.
3. Printed material strength is not rated here. For comparison only: the printing review uses a PETG layer bond of about 20 MPa cold and about 12 MPa at 60 C (handbook values, not tests).
4. Unit masses of the reComputer and the Thor: to be taken from the BOM. Their results are given per kg of unit mass.

### 6.1 reComputer J4011 on four M3 screws from below (A1)

Joint: 4 x ISO 4762 M3 x 8 from below through the two cross bars of CAR-01 rev C into the four M3 press-in nuts in the bottom of the unit, at X 150 and 260, Z -179.75 and -90.25. Pattern 110 x 89.5 mm. BASE-01 R10 has an access hole dia 8 under each screw.

Screw penetration into the nut, from the model:

- Screw head seat at Y 62.7 (head 3.0 mm high, from 59.7 to 62.7). Cross bar top at Y 67.0. Seat thickness T = 67.0 - 62.7 = 4.3 mm.
- Unit underside at Y 67.5. Gap G = 67.5 - 67.0 = 0.5 mm.
- Penetration P = L - T - G = 8 - 4.3 - 0.5 = 3.2 mm. This is the value of the brief.
- Limit: 4.0 mm. The mounting data sheet gives a usable depth of 3.5 mm; the bore is closed at the top.

Sensitivity of P:

| Case | T | G | P = 8 - T - G | Against 3.5 usable and 4.0 limit |
|---|---|---|---|---|
| Model | 4.3 | 0.5 | 3.2 | inside |
| Unit sits directly on the bar (no feet, no pad) | 4.3 | 0 | 3.7 | above 3.5, 0.3 under the limit |
| As above, seat printed 0.3 mm thin | 4.0 | 0 | 4.0 | at the limit: the screw bottoms |
| Seat printed 0.3 mm thick, gap as modelled | 4.6 | 0.5 | 2.9 | inside |

Result: the margin to the closed end of the bore is 0.8 mm in the model and can fall to zero with a real unit and a real print. The penetration must be measured before the first fit (QA-M-34). The unexplained 0.5 mm of section 5.1 decides the case.

Shock load per kg of unit mass:

- Upward (Y): 19.62 N per kg on four screws in tension: 4.9 N per screw per kg.
- Sideways (Z): shear 4.9 N per screw per kg. Tilting: lever = half the enclosure height = 33 mm; moment = 19.62 x 33 = 647 N mm per kg; across the 89.5 mm side of the pattern: 647 / 89.5 = 7.2 N per kg on two screws, 3.6 N per screw per kg.
- Along X: shear 4.9 N per screw per kg. Tilting across the 110 mm side: 647 / 110 = 5.9 N per kg on two screws, 2.9 N per screw per kg.
- Worst screw: below 9 N per kg of unit mass.

Not calculated: the hold of the press-in nuts in the 3 mm bottom plate of the unit (no supplier value), the bending of the cross bars (their section is not in the documents), the thread with 3.2 mm of engagement (6.4 turns of pitch 0.5).

### 6.2 Thor under two clamp bars (B1)

The unit has no mounting threads. It lies on the flat carrier against one stop rim of 3 mm at its front end. Two identical clamp bars STR-02 rev C hold it: band 20 x 10, two legs 12.1 x 20 with one foot 12.1 x 14 x 8 each, 2 x M4 x 20 per bar into inserts pressed in from below. The bars sit at Z -246..-226 and Z -44..-24.

Shock upward (Y), per kg of unit mass:

- Total force 19.62 N per kg.
- The two bars share it: 9.81 N per kg per bar, 4.9 N per screw per kg. The bars are not placed evenly about the middle of the unit (Z -136.4): their centres are 99.6 mm and 102.4 mm from it, so the shares differ by under 2 percent.
- Band in bending, span 113 mm (unit 112.4 plus play), simply supported. Section modulus W = b x t^2 / 6 = 20 x 10^2 / 6 = 333.3 mm3.
  - Load spread over the span: M = 9.81 x 113 / 8 = 138.6 N mm. Stress = 138.6 / 333.3 = 0.42 MPa per kg.
  - Load at mid span: M = 9.81 x 113 / 4 = 277.1 N mm. Stress = 277.1 / 333.3 = 0.83 MPa per kg.
- Leg in tension: 4.9 N per kg on a section of 12.1 x 20 = 242 mm2: 0.02 MPa per kg.
- Screw and insert: 4.9 N per kg, or 9.8 N per kg with an assumed prying factor of 2. Small against the 1500 N of section 4.

Other directions:

- Along X, sideways for the unit: the legs of the clamp bars locate it. Load per leg at 2 g: 19.62 / 2 = 9.8 N per kg on the two legs of one side, acting at half the unit height (28 mm) as a cantilever from the foot. Section modulus of a leg about its weak axis: 20 x 12.1^2 / 6 = 488 mm3. Stress = 9.8 x 28 / 488 = 0.56 MPa per kg. The band holds the leg top, so this is conservative.
- Towards the front (X positive): the stop rim of 3 mm as well.
- Along Z, the long axis of the unit: the stop rim at the front end. To the rear the unit can move at most 4.8 mm before it meets the bridge side wall; the clamp pressure on the foam strips holds it. The friction is not calculated. To be checked on a real unit.

Example only, with m = 2 kg (not a datasheet mass): band 0.8 to 1.7 MPa, legs 1.1 MPa, 10 N per screw.

### 6.3 Supply RSD-300B-24 bolted to the deck (B1)

Joint: 4 x ISO 7380-1 M4 x 10 through the base slots into M4 rivet nuts of the 1.2 mm deck at X 152 and 233, Z -232 and -24, pattern 208 x 81 mm (not confirmed on a unit), one washer under the base at each screw.

- Force at 2 g: 1.19 x 2 x 9.81 = 23.3 N. Per screw: 5.8 N, in tension for an upward shock, in shear for a horizontal one.
- Tilting for a horizontal shock: lever = half the unit height plus the gap = 20 + 1.4 = 21.4 mm. Moment = 23.3 x 21.4 = 499 N mm. Across the 81 mm side: 499 / 81 = 6.2 N on two screws, 3.1 N per screw. Across the 208 mm side: 499 / 208 = 2.4 N on two screws, 1.2 N per screw.
- Worst screw: below 10 N. The pull-out and spin-out values of the M4 rivet nut in 1.2 mm steel are not confirmed by the manufacturer; the sample check QA-M-35 covers them.
- Screw length: the screw end is at Y 158.1 in the model, 7.7 mm below the top of the rivet nut head (165.8). The thread of an open rivet nut starts below its folded zone, so the engaged length is shorter than 7.7 mm. To be checked on the sample.
- Stack under the base: rivet nut head 0.6 mm proud, washer 0.8 mm: 1.4 mm. The base rests on four washers of about 9 mm diameter and nowhere else.

Thermal note: the data sheet text gives full load from -40 to +55 C in free air, 60 percent load at +70 C in free air, and full load at +70 C only with the base bolted flat to a metal plate. With the 1.4 mm gap the base is not on the plate. The free air values apply. The Thor load is at most 192 W of 271 W (71 percent). Bay temperature test: QA-T-01.

## 7. LiDAR tongue and deck

Result class: calculation, not a test.

### 7.1 LiDAR tongue with standoffs

Carried over unchanged from rev23 (vertical load): tongue 1.2 mm thick, 84 mm wide at the tip, I = 84 x 1.2^3 / 12 = 12.1 mm4 at the narrow end; F = 2 N at 55 mm; bending F L^3 / (3 E I) = 2 x 55^3 / (3 x 210 000 x 12.1) = 0.044 mm; first natural frequency about 75 Hz or higher with the same conservative values. The 4 standoffs add a few grams (mass to be taken from the BOM). The new U-cut tab 97 x 10 adds stiffness that is not counted. The relief notches at the tongue root reduce the root width by an amount that is not in the fact sheet.

New in rev24 (horizontal load): the standoffs lift the LiDAR and its plate 25 mm above the tongue. A horizontal shock now gives a larger moment on the tongue.

- Masses as in rev23: LiDAR 0.115 kg, plate about 0.09 kg.
- Heights above the tongue plane: plate centre 25 + 1 = 26 mm. LiDAR centre 25 + 2 + 41.3 / 2 = 47.7 mm (LiDAR height 233.5 - 192.2 = 41.3).
- Moment at 2 g: 2 x 9.81 x (0.115 x 47.7 + 0.09 x 26) = 19.62 x (5.49 + 2.34) = 19.62 x 7.83 = 153.6 N mm.
- Tilt of the tip, narrow section over 55 mm: angle = M L / (E I) = 153.6 x 55 / (210 000 x 12.1) = 8448 / 2 541 000 = 0.0033 rad = 0.19 degrees.
- Same case for rev23 without standoffs: heights 1 mm and 22.7 mm. Moment = 19.62 x (0.115 x 22.7 + 0.09 x 1) = 19.62 x 2.70 = 53.0 N mm. Tilt = 0.066 degrees.

Result: under a 2 g horizontal shock the scan plane tilts about 0.19 degrees for a moment, about 2.9 times the rev23 value. The values are conservative (narrow section, no tab, no help from the plate). At 2 m range, 0.19 degrees moves the beam by 2000 x 0.0033 = 6.6 mm in height. A rocking natural frequency was not calculated. Check by QA-M-30 on the first robot.

### 7.2 Deck with the two front legs

Method of rev23: front edge of the deck with its 15 mm flange and 20 mm of deck, I about 820 mm4, half of the deck content on the front edge as an even line load over 526 mm. It is assumed that the front flange of ELB-01 (rev P in package rev 4.4) is unchanged. The 16 tie slots 5 x 2 in the deck are not counted.

- A1: the content is lighter than in rev23 (no left cartridge). The rev23 values are an upper bound: 0.11 mm without legs, 0.01 mm with legs.
- B1: content at least 1 kg (cartridge ELP-R, rev23 assumption) + 1.19 kg (RSD-300B-24) = 2.19 kg, plus the holder (to be taken from the BOM). Half of 2.19 kg: 1.095 x 9.81 = 10.7 N. Line load w = 10.7 / 526 = 0.0203 N/mm.
  - Without legs, span 526 mm: 5 w L^4 / (384 E I) = 5 x 0.0203 x 526^4 / (384 x 210 000 x 820) = 5 x 0.0203 x 7.655e10 / 6.612e10 = 0.118 mm.
  - With legs at Z = +/-144, span 288 mm: 5 x 0.0203 x 288^4 / 6.612e10 = 5 x 0.0203 x 6.880e9 / 6.612e10 = 0.011 mm.

Result: the static deflection stays small. The RSD-300B-24 sits on the left half only and on four points, so the real load is not even. Calculation, not a test.

## 8. Lift base joint (carried over unchanged from rev23)

Result class: calculation, not a test.

4 x ISO 4762 M8 x 25, class 8.8, into wire thread inserts in the aluminium plate MEC-022, Nord-Lock NL8 under the heads. Hole pattern 120 x 100 mm.

- Preload at 18 Nm with K = 0.2: F = T / (K d) = 18 / (0.2 x 0.008) = 11 kN per screw.
- Moment that opens the joint about the short axis: 2 x 11 kN x 0.12 m = 2.7 kNm.
- Example load: an upper module of 30 kg with its centre of mass 0.6 m above the joint under 1 g sideways gives 0.18 kNm. Mass and height are assumptions, not model values.
- Not calculated: thread strength of the 1 d insert in aluminium. The torque stays a proposed value until the joint test.

## 9. Not done

1. Carried over from rev23: wheel bracket WHB-01, arm post joint, arch top, tip-over with arms extended and payload, FEA.
2. Thermal analysis of the bay: compute unit on a printed carrier under the deck, RSD-300B-24 on four washers 1.4 mm above the deck.
3. Insert pull-out margin as a number: waits for the insert datasheet.
4. Any result that needs a mass from the BOM: load on the reComputer screws and on the clamp bars as a number, net mass change per configuration, centre of mass shift.
5. Cross bars of the carrier under the reComputer and the stop rim: sections not in the documents.
6. Friction hold of the Thor to the rear (4.8 mm of travel to the bridge side wall).
7. Hold of the press-in nuts of the reComputer and of the rivet nuts in the deck.
8. Stiffness of ZB-01 rev G and TW-02 rev F with their new windows, and of the deck with 16 tie slots.
9. Battery restraint. It waits for the restraint design (QA-M-12).
10. Rocking frequency of the LiDAR on its standoffs.
11. No electrical calculation is part of this document. Fuse values, thresholds and the behaviour of the supplies are with the electrical lead. The power calculation draft is in 12_Electrical_drafts.

## 10. Summary of results (all: calculation, not a test)

| Item | Result |
|---|---|
| Known supply mass added: A1, B1 | 0, 1.19 kg, plus the BOM terms |
| Sheet parts against package rev 4.0 | ZB-01 and TW-02 together about 86 g lighter; WHB-02 heavier by an unknown amount |
| Insert load at 1.2 Nm, K = 0.20 | 1500 N (1200 to 2000 N); margin open until the insert datasheet is read |
| reComputer screw penetration | 3.2 mm in the model; 3.7 to 4.0 mm if the unit sits directly on the bar; limit 4.0 mm |
| reComputer screws, 2 g, per kg of unit mass | below 9 N per screw |
| Thor clamp bars, 2 g, per kg of unit mass | band 0.42 to 0.83 MPa, legs 0.56 MPa, 4.9 N per screw |
| RSD-300B-24 screws, 2 g | below 10 N per screw |
| Free height under the deck | reComputer 30.5 mm, clamp bars 29.1 mm expected, Thor 39.6 mm |
| reComputer exchange in place | 5 mm free on each side between the front legs, 27.5 mm under the deck when lifted 3 mm; not tried |
| RSD-300B-24 top against the rule limit Y 215 | 8.4 mm margin |
| LiDAR tilt at 2 g horizontal | about 0.19 degrees, conservative |
| Deck front edge, B1 | 0.011 mm with legs |

## History (superseded, for reference only)
- Withdrawn in package rev 4.1: the configurations A2 and B2 with two DDR-480B-24 arm supplies, and with them every load case of the supplies, their rail stubs, their keepers and the straps, because Mean Well allows the supply only upright on a rail (about 185 mm needed, 110 mm clear under the bridge).
