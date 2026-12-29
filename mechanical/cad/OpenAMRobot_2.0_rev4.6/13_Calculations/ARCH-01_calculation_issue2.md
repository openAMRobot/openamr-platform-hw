# Calculation note ARCH-01, issue 2: arch top sheet of OAMR2-ARCH-01 behind and around the lift base plate MEC-019, build position BP000

Package rev 4.6, model rev24, 22 December 2026. Written by the structural engineer of the design team on 20 Dec 2026 by order of the owner of the design of the same day; corrected on 20 Dec 2026 after the independent check of this note and on 21 Dec 2026 after its second reading; issue 2 of 21 Dec 2026 added the state of the note and the numbers of three options (section 10). State of 22 Dec 2026: the owner of the design approved option O1. The lift base plate is MEC-019 rev G (374 x 140 x 10 mm, rear edge X -114, 24 mm longer at the rear than rev F), and the sheet metal cover is OAMR2-COV-01 R9 with its cut-out opened to the rear. Every load set was calculated again with the changed plate body, and the result is pass. The note keeps the number issue 2. History: the text with the result hold was delivered only in package rev 4.6 issue 2, which is superseded. Sections 1 to 9 give the calculation with the plate rev G; sections 10 and 11 keep the history of the note with the plate rev F. Hand calculation on the bodies of the model; no plate model, no test; nothing was built or measured by the design team. Only the build position BP000 is described. No part is changed by this note. Status of the arch top sheet behind and around the plate: Verified design, by this hand calculation. The look at the first build: Awaiting physical validation.

State of this note in package rev 4.6 issue 3: PASS. Decision A1 of the owner of the design of 21 December 2026 (to fix the strip on the plate: MEC-019 24 mm longer at the rear, rev G) is executed: on 22 Dec 2026 the owner of the design approved the change of the cut-out of the cover OAMR2-COV-01 that the longer plate needs (R9). The plate rev G lies on the arch top up to X -114 and presses the sheet down to the end of the flat top, X -113.5, so the lever of check N1 is 2.5 mm in place of 26.0 mm. All 144 load sets were run again with the changed plate body. Check N1 is 0.00 to 0.12 in the 60 load sets that loaded the strip behind the plate rev F, and it passes in all 64 load sets that load the sheet now. The hold on tests with payload and the lift fully out, which the text of this note in package rev 4.6 issue 2 carried, is lifted. The arch OAMR2-ARCH-01 is unchanged as a part; its drawing R9 is drawn again in package rev 4.6 issue 3 and prints the sentence "Strength verified in calculation note ARCH-01, issue 2." (section 7, item 5). No part is changed by this note.

The order (quoted): "Arch top sheet: calculate the strip behind the lift base plate MEC-019 for the build position BP000 only, every load case, with the project criterion for this R&D laboratory robot (the same as WHB-01: safety factor 1.5 against plastic collapse; local yielding in the extreme case accepted), with the specified material. Also report the result with a first-yield criterion, for reference." And: "If any case still does not pass with the specified material, change nothing and report the numbers to me, with the option of extending the aluminium backing plate MEC-022 rearward under that strip (size, mass, cost of change), for my decision."

Result with the specified material (S235JR, minimum yield 235 MPa), the project criterion (safety factor 1.5 against plastic collapse) and the plate MEC-019 rev G:
- Sheet between the plate and the rear wall (check N1): PASS in all 64 load sets that load it; largest 0.12 (c-/R+, both arms to the rear, 26 degrees above the horizontal: rear wall 1015 N). Without payload the largest value is 0.07. With the plate rev F the largest value was 1.20, and 5 of the 60 load sets that loaded the strip did not pass (section 11).
- Bends at the front wall (check N2): PASS, largest 0.85 (b/E2). Bend at the rear wall when it is pulled up (check N3): PASS, largest 0.16 (c+/F+).
- With first yield and factor 1.5, for reference: N1 up to 0.17, N2 up to 2.10, N3 up to 2.86; 0, 37 and 37 load sets are above 1.00. The count for N3 was 39 with the plate rev F and is 37 now only because the load sets b/HR0 and b/SR0 left check N3: under the heavier plate their rear wall load changed sign, from -0.69 N to +0.13 N, so the wall is no longer pulled up in them; their roll moment changed by less than 0.01 Nm, and no value of another load set fell below 1.00.
- The plate rev G where it presses on the arch top next to the rear wall: bending of the plate behind the rear clamp pair 0.21; bearing of the plate on the arch top 0.02; shear of the sheet between the plate and the wall 0.04 (section 6).
- Item 4 of the order (if a case does not pass, change nothing and report the numbers) applied to the state with the plate rev F. The owner of the design decided the fix on 21 Dec 2026 and approved on 22 Dec 2026 the change of the cover that it needs; it is executed with the plate rev G (section 11).

## 1. Loads

What loads the arch top: the upper module (lift column with everything on it), which stands on the lift base plate MEC-019. Its mass is built from the model, because the upper module was never weighed: 43.42 kg with a payload of 4.1 kg in each hand, 35.22 kg without payload (13_Calculations/MEC-019_lift_base_plate_BP050_strength.md, section 3: 1396 bodies, masses of the records where they exist, the rest by volume; assumed parts are named there). The lift is fully out (350 mm) in every load set, which gives the highest centre of gravity.

The plate MEC-019 rev G (aluminium 10 mm, X -114 to 260, Z -70 to 70), the panel of the arch top (2.0 mm sheet) and the backing plate MEC-022 (aluminium 10 mm, under the sheet) are clamped into one stack by four screws M8. The side edges of the panel are free, so the stack is carried by the front wall (X 116) and the rear wall (X -116) of the arch only. Statics give the load on each wall:

front wall = (N x (60 + 116) + Mp) / 232; rear wall = N - front wall

with N the force down, Mp the pitch moment about the centre of the foot of the column (X 60 at BP000; plus = the column tips to the front) taken at mid sheet (the horizontal force acts 11 mm above it), all in N and mm. Plus = the wall is pressed down, minus = the wall is pulled up. The roll moment Mr is taken at mid sheet in the same way.

Loads that the mass model of the upper module does not hold. They were added after the independent check of this note (finding C46-16), are taken from the model as staged on 20 Dec 2026 23:13 (staging tag r46h; model_inputs_arch_loads.json (project record)) and are in every load set, table and result of this note. Since 22 Dec 2026 the plate body among them is the one of rev G (model_inputs_i3_bodies.json (project record)):
- The weight of the clamped stack itself (MEC-019, MEC-022, the four clamp screws M8 with their washer pairs and wire thread inserts, the four screws M3): 2.37 kg, centre X 42.6; 7.4 N on the rear wall at rest. The plate in it is MEC-019 rev G, 1.386 kg (volume of the body, 513.3 cm3, x 2.7 g/cm3; rev F: 1.295 kg, and the stack 2.28 kg at X 48.2). Source of the plate body: p46_plate_build.json (project record) (records of the model engineer of 22 Dec 2026 for the body of the plate MEC-019 rev G and for the body of the cover OAMR2-COV-01 R9).
- The lift base cover (quarter shells LFS-01-A and LFS-01-B, four seam caps LFS-02, front plug LFS-03, two stored hex keys): 0.60 kg, centre X 67.7; 1.2 N on the rear wall at rest. It is assumed to be carried by the stack; where it is held is not on record with the structural engineer.
- The change of the upper module between the bodies of the mass model and the staged model (lift box MEC-024-B rev R with lid rev N, its boards, terminal blocks, frame and retainer, in place of rev Q with lid rev M): +0.12 kg at X -98, Y 604; 1.1 N on the rear wall at rest. It does not ride with the lift. 1388 of the 1396 bodies of the mass model stand in the staged model with the same box and volume.

Each of them is put on the two walls at its own centre with the statics above. Together they are 3.09 kg and add 9.7 N to the rear wall at rest, 11.0 N in case (c) with the inertia force to the rear and 19.3 N in case (a); the front wall gets 41 N in case (a). With the plate rev F they were 3.00 kg and 8.8, 10.2 and 17.7 N on the rear wall. They are not in the MEC-019 paper and not in the addendum, which the independent check confirmed as they stand: the change of the upper module is 0.3 percent of its mass with payload, and the added loads raise the largest front wall load (1687 N, a/F) by 2.4 percent.

## 2. Load cases

Load cases of the owner of the design, as in the released calculations of this folder: (a) vertical 2 g; (b) vertical 1 g plus side 0.5 g; (c) 0.5 g along X together with 1 g vertical, with the inertia force to the front and to the rear. They are static accelerations at the centre of gravity of the upper module. The safety factor 1.5 is in the limit.

Arm poses: every pose family that the records cannot exclude. The robotics review of 20 Dec 2026 (bp050_robotics_review.md (project record), section 1) finds no record that excludes any pose inside the joint limits, the poses to the rear with payload included. The load sets are therefore its sixteen named poses, each with and without payload, and its four envelope poses (E1 to E4, largest roll moment), each in the four cases: 144 load sets. The cases that the independent check added are among them: payload in the hanging hands (pose H) and one arm to the side (poses S and T). Source of each value: the centre of gravity of every pose is computed twice, with the mass model of this team (arms turned as rigid bodies about the shoulder point) and by the robotics engineer (arms turned about their joint axes); for every load set the larger pitch moment and the larger roll moment of the two are taken (13_Calculations/MEC-019_lift_base_plate_BP050_strength.md, sections 3 and 4, where each value carries its source). The poses E2 and E4 have bent elbows and are taken from the review as they are.

Loads on the two walls at BP000, poses with payload (upper module 426 N at 1 g; the added loads of section 1 are included), in N; roll moment at the arch top in Nm:

| Pose | What | Front wall (a) | (b) | (c) to the front | (c) to the rear | Rear wall (a) | (b) | (c) to the front | (c) to the rear | Roll (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H | Both arms hanging as modelled | +1119 | +560 | +1179 | -60 | -207 | -103 | -723 | +516 | 0 | 144 | 0 |
| F | Both arms horizontal to the front | +1728 | +864 | +1638 | +82 | -815 | -408 | -1182 | +374 | 0 | 180 | 0 |
| F+ | Both arms to the front, 26 degrees above the horizontal | +1663 | +832 | +1673 | -17 | -751 | -375 | -1217 | +473 | 0 | 195 | 0 |
| U | Both arms straight up | +1109 | +555 | +1481 | -375 | -197 | -98 | -1025 | +831 | 0 | 215 | 0 |
| U+ | Both arms up and 20 degrees to the rear (the review finds contact with the screen pocket at this angle) | +900 | +450 | +1367 | -468 | +13 | +7 | -910 | +924 | 0 | 213 | 0 |
| R68 | Both arms to the rear, 22 degrees below the horizontal | +547 | +273 | +988 | -441 | +366 | +183 | -532 | +897 | 0 | 166 | 0 |
| R80 | Both arms to the rear, 10 degrees below the horizontal | +511 | +255 | +1001 | -490 | +402 | +201 | -544 | +946 | 0 | 173 | 0 |
| R | Both arms horizontal to the rear | +502 | +251 | +1025 | -523 | +411 | +205 | -569 | +980 | 0 | 180 | 0 |
| R+ | Both arms to the rear, 26 degrees above the horizontal | +566 | +283 | +1124 | -558 | +347 | +173 | -668 | +1015 | 0 | 195 | 0 |
| Y | Both arms horizontal to the sides | +1119 | +560 | +1341 | -222 | -207 | -103 | -885 | +678 | 0 | 181 | 0 |
| S | Right arm horizontal to the right, left arm hanging | +1119 | +560 | +1260 | -141 | -207 | -103 | -804 | +597 | 71 | 197 | 36 |
| T | Right arm horizontal to the right, left arm horizontal to the front | +1424 | +712 | +1486 | -70 | -511 | -255 | -1029 | +526 | 71 | 215 | 36 |
| SU | Right arm horizontal to the right, left arm straight up | +1114 | +557 | +1407 | -298 | -201 | -101 | -951 | +754 | 71 | 233 | 36 |
| SR | Right arm horizontal to the right, left arm horizontal to the rear | +811 | +405 | +1183 | -372 | +102 | +51 | -727 | +829 | 75 | 218 | 38 |
| FR | Right arm horizontal to the front, left arm horizontal to the rear | +1115 | +558 | +1332 | -220 | -202 | -101 | -876 | +677 | 10 | 184 | 5 |
| HR | Right arm hanging, left arm horizontal to the rear | +811 | +405 | +1102 | -292 | +102 | +51 | -646 | +748 | 10 | 166 | 5 |
| E1 | Largest roll moment in case (b) with straight arms: right arm to the right and 27 degrees above the horizontal, left arm up and 10 degrees inward | +1111 | +556 | +1439 | -328 | -199 | -99 | -983 | +784 | 76 | 243 | 38 |
| E2 | Largest roll moment in case (b) with bent elbows: right arm straight, to the right and 26 degrees above the horizontal; left upper arm up and 10 degrees inward, elbow bent 53 degrees with the forearm bent over to the right (not checked for contact in the review: upper bound) | +1113 | +557 | +1416 | -303 | -201 | -100 | -960 | +759 | 105 | 252 | 53 |
| E3 | Largest roll moment at rest with straight arms: right arm horizontal to the right, left arm to the rear, 10 degrees below the horizontal and 10 degrees inward | +833 | +416 | +1172 | -350 | +80 | +40 | -716 | +806 | 83 | 218 | 42 |
| E4 | Largest roll moment at rest with bent elbows: right arm straight and horizontal to the right; left upper arm to the rear, 10 degrees below the horizontal and 10 degrees inward, elbow bent 79 degrees with the forearm turned toward the right side (not checked for contact in the review: upper bound) | +981 | +491 | +1258 | -277 | -68 | -34 | -801 | +733 | 117 | 236 | 58 |

The same poses without payload (upper module 346 N at 1 g, added loads included; the pose letter carries a 0):

| Pose | Front wall (a) | (b) | (c) to the front | (c) to the rear | Rear wall (a) | (b) | (c) to the front | (c) to the rear | Roll (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H0 | +847 | +423 | +967 | -120 | -95 | -48 | -591 | +496 | 0 | 126 | 0 |
| F0 | +1038 | +519 | +1111 | -77 | -287 | -143 | -735 | +453 | 0 | 137 | 0 |
| F+0 | +1019 | +509 | +1122 | -108 | -267 | -133 | -746 | +483 | 0 | 142 | 0 |
| U0 | +846 | +423 | +1063 | -218 | -94 | -47 | -687 | +594 | 0 | 148 | 0 |
| U+0 | +781 | +390 | +1027 | -247 | -29 | -14 | -651 | +622 | 0 | 148 | 0 |
| R680 | +671 | +335 | +908 | -239 | +81 | +40 | -532 | +615 | 0 | 133 | 0 |
| R800 | +659 | +330 | +912 | -254 | +92 | +46 | -536 | +630 | 0 | 135 | 0 |
| R0 | +656 | +328 | +920 | -264 | +96 | +48 | -544 | +639 | 0 | 137 | 0 |
| R+0 | +677 | +338 | +950 | -275 | +75 | +38 | -575 | +650 | 0 | 142 | 0 |
| Y0 | +847 | +423 | +1018 | -171 | -95 | -48 | -642 | +547 | 0 | 138 | 0 |
| S0 | +847 | +423 | +992 | -145 | -95 | -48 | -616 | +521 | 22 | 143 | 11 |
| T0 | +942 | +471 | +1063 | -124 | -191 | -95 | -687 | +500 | 22 | 148 | 11 |
| SU0 | +846 | +423 | +1039 | -194 | -95 | -47 | -663 | +570 | 22 | 154 | 11 |
| SR0 | +751 | +376 | +968 | -217 | +0 | +0 | -593 | +593 | 24 | 149 | 12 |
| FR0 | +847 | +424 | +1015 | -170 | -96 | -48 | -639 | +546 | 4 | 139 | 2 |
| HR0 | +751 | +376 | +943 | -192 | +0 | +0 | -568 | +568 | 4 | 133 | 2 |

## 3. Material and its source

OAMR2-ARCH-01 is 2.0 mm sheet steel (measured on the body: 2.00 mm). The geometry was measured on revision R8. With the material line on its drawing the part becomes revision R9 in package rev 4.6 (drawing only; the geometry of R8 is unchanged) (revision letter from the inventory of the sheet parts, project record). Specified material by the order of the owner of the design of 20 Dec 2026: "S235JR to EN 10025-2 (minimum yield 235 MPa), with JIS SS400 named as the accepted equivalent", with an EN 10204 3.1 certificate.

- S235JR (EN 10025-2): guaranteed minimum yield 235 MPa for thicknesses up to 16 mm.
- SS400 (JIS G3101): guaranteed minimum yield 245 N/mm2 at 16 mm or under.
- This note is computed with 235 MPa, the lower of the two. With SS400 every utilisation is 0.959 of the value given.

Source line (filled from the note of the materials engineer of the design team, sheet_steel_grade.md (project record), sections 1, 3 and 10, MATERIALS ENGINEER (SHEET STEEL), 2026-12-22 20:39; the standards themselves were not read, the values are those that the makers print for the grades):
- S1: ArcelorMittal Europe Flat Products, Industry catalogue, sheet A30 "Structural steels" (hot-rolled, EN 10025-2:2004), last update 2026-02-03; https://industry.arcelormittal.com/catalogue/A30/EN (tables "Mechanical properties", "Dimensions" (mill finish, pickled), "Brand correspondence" (read twice), "Chemical composition", list of options).
- S3: Tata Steel, product page "Hot-rolled structural steel coil and sheet products"; https://products.tatasteelnederland.com/products/engineering/hot-rolled/structural-steel (section S235JR/J0/J2: table of mechanical properties (EN 10025-2:2004), dimension tables non-pickled and pickled, surface table, text on cold forming).
- S4: Salzgitter Flachstahl, page "Non-alloy structural steels" (hot-rolled); https://www.salzgitter-flachstahl.de/en/products/hot-rolled-products/steel-grades/non-alloy-structural-steels.html (property tables of S235JR, sentences on cold forming and on certificates).
- S6: JFE Steel, catalogue "Hot Rolled Steel Sheet", Cat.No.B1E-001-08, 36 pages; https://www.jfe-steel.co.jp/en/products/sheets/catalog/b1e-001.pdf (printed page 1 (PDF 3) size range; printed 16 and 18 (PDF 18 and 20) size charts; printed 24 (PDF 26) JIS G 3131-2018; printed 25 (PDF 27) JIS G 3101-2020).

Only the yield value is used. Strain hardening above the yield (tensile strength of S235JR 360 to 510 MPa in the same sources) is not counted. Plastic moment of the sheet: 235 x 2.0^2 / 4 = 235 Nmm per mm of width; with factor 1.5: 156.7 Nmm per mm. First yield with factor 1.5: 156.7 MPa.

## 4. Criterion and why it applies

The project criterion, as the released calculation of OAMR2-WHB-01 records it (13_Calculations/WHB-01_calculation_issue7.md, paragraph "Acceptance criterion of the owner of the design" (line 5 of the file), owner decision 1 on question Q1, quoted): "This is an R&D laboratory robot. The acceptance criterion for WHB-01 and every bracket of the same kind is a safety factor of 1.5 against plastic collapse, with local yielding at the bump case accepted."

The order of 20 Dec 2026 names this criterion for the arch top sheet in its own words: "safety factor 1.5 against plastic collapse; local yielding in the extreme case accepted". A load set passes when 1.5 times its load does not exceed the plastic collapse load of the sheet.

Why it applies to the arch top sheet:
- The owner of the design orders it for this part and for this robot, an R&D laboratory robot.
- The part is of the same kind as OAMR2-WHB-01: bent sheet steel of 2.0 mm on the same robot, loaded in bending of the sheet, of a ductile grade with a certified minimum yield.
- The load cases are the extreme cases of the owner (2 g, 0.5 g to the side, 0.5 g along X with full payload and the lift fully out), not loads of normal use.

What the criterion accepts: below the collapse load the sheet may yield locally in an extreme case and keep a small lasting bend. The first-build look at the rear part of the arch top sheet, under the rear end of the lift base plate MEC-019 rev G and behind it, is ordered for this (13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 6). What it does not cover: fatigue, impact and loads above the load cases.

The first-yield result is reported beside it for reference, as ordered: the largest elastic bending stress against the yield divided by 1.5.

## 5. Method

Three places of the 2.0 mm sheet carry the stack on the walls. Each load set is run through all three.

N1, sheet between the plate and the rear wall (the subject of the order). The plate rev G reaches to X -114 and lies on the flat arch top up to its end at the rear bend, X -113.5; the rear wall stands at X -116. When the rear wall is pressed down, the plate presses the sheet down along this line, and the sheet carries the wall load in bending from there to the middle of the rear wall: a lever of 2.5 mm, 140 mm wide (plate width, no spread to the sides); the wall takes no moment at its top. The front wall is loaded in the same way, where the plate reaches over the bend (N2). MEC-022 lies under the sheet and does not help in this direction. Moment per mm of width: m = rear wall load x 2.5 / 140. Plastic collapse: m against 156.7 Nmm per mm; the sheet carries 8773 N of rear wall load with factor 1.5 (13160 N without a factor). First yield: 6 m / t^2 against 156.7 MPa; the sheet carries 5849 N. The model is a state of equilibrium that nowhere exceeds the plastic moment, so the real collapse load is not smaller (lower bound). The roll moment of a load set is put on the front wall line (N2), as before; this too is a state of equilibrium. Check N1 therefore carries no share of the roll moment, and its first-yield reference value is a value without such a share. With the short lever two more values are given for the same line (section 6): the bearing pressure of the plate on the arch top and the shear of the sheet between the line and the wall, each on a strip 140 x 2.0 mm. With the plate rev F the plate ended at X -90, and the same check had a lever of 26.0 mm, the free strip behind the plate, which carried 844 N with factor 1.5; that state is history (section 11).

N2, bends at the front wall. Where the stack presses the front wall down, the plate bears on the flat top up to X 113.5 and the bend carries the load over 2.5 mm to the middle of the wall. Where the stack pulls the wall up, MEC-022 (flat face to X 113, Z +/-73.8) presses the sheet up over 3.0 mm. Plastic collapse: the largest factor on the load set for which a line load along the bend balances the wall load and the whole roll moment and nowhere exceeds the plastic moment with factor 1.5 divided by the lever: 62.7 N/mm pressing on the plate width, 52.2 N/mm pulling on the flat width of MEC-022. The utilisation is 1 divided by this factor. First yield: the line load is taken linear along the plate width, wall load evenly plus 6 Mr / W^2 at the corner (as the independent check takes it, finding C46-10); the value is the stress at the corner of the plate.

N3, bend at the rear wall when it is pulled up. MEC-022 presses the sheet up at the bend, lever 3.0 mm. Plastic collapse: the pull is spread evenly over the flat width of MEC-022 (147.6 mm). First yield (reading of the independent check, finding C46-10): the pull enters at the two side edges of MEC-022 over 13.8 mm each (Z 60 to 73.8), with the whole roll moment on this wall.

The walls of the arch, MEC-022 and the clamp screws are not in this note (13_Calculations/BP050_support_structure_strength.md); the plate MEC-019 is in 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md.

## 6. Result per case with utilisation

Utilisation = load / capacity; the safety factor 1.5 is in the capacity; a load set passes at 1.00 or less. Each cell gives the plastic collapse value first (the criterion) and the first-yield value second (reference). NOT PASS is written where the plastic collapse value is above 1.00.

Every table of this section is calculated with the plate MEC-019 rev G.

N1, sheet between the plate and the rear wall. Cell: rear wall load; plastic collapse; first yield. "Pulled up" means that the rear wall is pulled up in this load set and the check does not apply.

| Pose | (a) vertical 2 g | (b) 1 g plus side 0.5 g | (c) 0.5 g along X, inertia force to the front | (c) 0.5 g along X, inertia force to the rear |
|---|---|---|---|---|
| H | pulled up | pulled up | pulled up | 516 N; 0.06; 0.09 |
| F | pulled up | pulled up | pulled up | 374 N; 0.04; 0.06 |
| F+ | pulled up | pulled up | pulled up | 473 N; 0.05; 0.08 |
| U | pulled up | pulled up | pulled up | 831 N; 0.09; 0.14 |
| U+ | 13 N; 0.00; 0.00 | 7 N; 0.00; 0.00 | pulled up | 924 N; 0.11; 0.16 |
| R68 | 366 N; 0.04; 0.06 | 183 N; 0.02; 0.03 | pulled up | 897 N; 0.10; 0.15 |
| R80 | 402 N; 0.05; 0.07 | 201 N; 0.02; 0.03 | pulled up | 946 N; 0.11; 0.16 |
| R | 411 N; 0.05; 0.07 | 205 N; 0.02; 0.04 | pulled up | 980 N; 0.11; 0.17 |
| R+ | 347 N; 0.04; 0.06 | 173 N; 0.02; 0.03 | pulled up | 1015 N; 0.12; 0.17 |
| Y | pulled up | pulled up | pulled up | 678 N; 0.08; 0.12 |
| S | pulled up | pulled up | pulled up | 597 N; 0.07; 0.10 |
| T | pulled up | pulled up | pulled up | 526 N; 0.06; 0.09 |
| SU | pulled up | pulled up | pulled up | 754 N; 0.09; 0.13 |
| SR | 102 N; 0.01; 0.02 | 51 N; 0.01; 0.01 | pulled up | 829 N; 0.09; 0.14 |
| FR | pulled up | pulled up | pulled up | 677 N; 0.08; 0.12 |
| HR | 102 N; 0.01; 0.02 | 51 N; 0.01; 0.01 | pulled up | 748 N; 0.09; 0.13 |
| E1 | pulled up | pulled up | pulled up | 784 N; 0.09; 0.13 |
| E2 | pulled up | pulled up | pulled up | 759 N; 0.09; 0.13 |
| E3 | 80 N; 0.01; 0.01 | 40 N; 0.00; 0.01 | pulled up | 806 N; 0.09; 0.14 |
| E4 | pulled up | pulled up | pulled up | 733 N; 0.08; 0.13 |

Without payload:

| Pose | (a) vertical 2 g | (b) 1 g plus side 0.5 g | (c) 0.5 g along X, inertia force to the front | (c) 0.5 g along X, inertia force to the rear |
|---|---|---|---|---|
| H0 | pulled up | pulled up | pulled up | 496 N; 0.06; 0.08 |
| F0 | pulled up | pulled up | pulled up | 453 N; 0.05; 0.08 |
| F+0 | pulled up | pulled up | pulled up | 483 N; 0.06; 0.08 |
| U0 | pulled up | pulled up | pulled up | 594 N; 0.07; 0.10 |
| U+0 | pulled up | pulled up | pulled up | 622 N; 0.07; 0.11 |
| R680 | 81 N; 0.01; 0.01 | 40 N; 0.00; 0.01 | pulled up | 615 N; 0.07; 0.11 |
| R800 | 92 N; 0.01; 0.02 | 46 N; 0.01; 0.01 | pulled up | 630 N; 0.07; 0.11 |
| R0 | 96 N; 0.01; 0.02 | 48 N; 0.01; 0.01 | pulled up | 639 N; 0.07; 0.11 |
| R+0 | 75 N; 0.01; 0.01 | 38 N; 0.00; 0.01 | pulled up | 650 N; 0.07; 0.11 |
| Y0 | pulled up | pulled up | pulled up | 547 N; 0.06; 0.09 |
| S0 | pulled up | pulled up | pulled up | 521 N; 0.06; 0.09 |
| T0 | pulled up | pulled up | pulled up | 500 N; 0.06; 0.09 |
| SU0 | pulled up | pulled up | pulled up | 570 N; 0.06; 0.10 |
| SR0 | 0 N; 0.00; 0.00 | 0 N; 0.00; 0.00 | pulled up | 593 N; 0.07; 0.10 |
| FR0 | pulled up | pulled up | pulled up | 546 N; 0.06; 0.09 |
| HR0 | 0 N; 0.00; 0.00 | 0 N; 0.00; 0.00 | pulled up | 568 N; 0.06; 0.10 |

N2, bends at the front wall. Cell: plastic collapse; first yield at the corner.

| Pose | (a) vertical 2 g | (b) 1 g plus side 0.5 g | (c) 0.5 g along X, inertia force to the front | (c) 0.5 g along X, inertia force to the rear |
|---|---|---|---|---|
| H | 0.13; 0.19 | 0.49; 1.15 | 0.13; 0.20 | 0.01; 0.01 |
| F | 0.20; 0.30 | 0.61; 1.46 | 0.19; 0.28 | 0.01; 0.01 |
| F+ | 0.19; 0.29 | 0.67; 1.57 | 0.19; 0.29 | 0.00; 0.00 |
| U | 0.13; 0.19 | 0.73; 1.78 | 0.17; 0.25 | 0.05; 0.08 |
| U+ | 0.10; 0.16 | 0.72; 1.78 | 0.16; 0.23 | 0.06; 0.10 |
| R68 | 0.06; 0.09 | 0.56; 1.40 | 0.11; 0.17 | 0.06; 0.09 |
| R80 | 0.06; 0.09 | 0.58; 1.47 | 0.11; 0.17 | 0.06; 0.10 |
| R | 0.06; 0.09 | 0.61; 1.53 | 0.12; 0.18 | 0.07; 0.11 |
| R+ | 0.06; 0.10 | 0.66; 1.66 | 0.13; 0.19 | 0.07; 0.12 |
| Y | 0.13; 0.19 | 0.61; 1.48 | 0.15; 0.23 | 0.03; 0.05 |
| S | 0.29; 0.71 | 0.67; 1.62 | 0.21; 0.48 | 0.13; 0.34 |
| T | 0.31; 0.76 | 0.73; 1.75 | 0.24; 0.51 | 0.12; 0.33 |
| SU | 0.29; 0.71 | 0.79; 1.93 | 0.23; 0.50 | 0.14; 0.37 |
| SR | 0.28; 0.69 | 0.74; 1.83 | 0.21; 0.48 | 0.15; 0.41 |
| FR | 0.14; 0.26 | 0.62; 1.51 | 0.16; 0.26 | 0.04; 0.09 |
| HR | 0.11; 0.21 | 0.56; 1.38 | 0.13; 0.22 | 0.05; 0.10 |
| E1 | 0.30; 0.75 | 0.82; 2.02 | 0.24; 0.52 | 0.14; 0.40 |
| E2 | 0.39; 0.96 | 0.85; 2.10 | 0.27; 0.63 | 0.19; 0.52 |
| E3 | 0.30; 0.75 | 0.74; 1.83 | 0.22; 0.51 | 0.16; 0.44 |
| E4 | 0.42; 1.02 | 0.80; 1.98 | 0.27; 0.64 | 0.21; 0.57 |

Without payload:

| Pose | (a) vertical 2 g | (b) 1 g plus side 0.5 g | (c) 0.5 g along X, inertia force to the front | (c) 0.5 g along X, inertia force to the rear |
|---|---|---|---|---|
| H0 | 0.10; 0.15 | 0.43; 1.02 | 0.11; 0.17 | 0.02; 0.03 |
| F0 | 0.12; 0.18 | 0.47; 1.10 | 0.13; 0.19 | 0.01; 0.02 |
| F+0 | 0.12; 0.18 | 0.48; 1.15 | 0.13; 0.19 | 0.01; 0.02 |
| U0 | 0.10; 0.15 | 0.50; 1.22 | 0.12; 0.18 | 0.03; 0.05 |
| U+0 | 0.09; 0.13 | 0.50; 1.22 | 0.12; 0.18 | 0.03; 0.05 |
| R680 | 0.08; 0.12 | 0.45; 1.10 | 0.10; 0.16 | 0.03; 0.05 |
| R800 | 0.08; 0.11 | 0.46; 1.12 | 0.10; 0.16 | 0.03; 0.05 |
| R0 | 0.07; 0.11 | 0.46; 1.14 | 0.10; 0.16 | 0.03; 0.05 |
| R+0 | 0.08; 0.12 | 0.48; 1.18 | 0.11; 0.16 | 0.04; 0.06 |
| Y0 | 0.10; 0.15 | 0.47; 1.13 | 0.12; 0.17 | 0.02; 0.04 |
| S0 | 0.14; 0.31 | 0.48; 1.17 | 0.13; 0.25 | 0.05; 0.13 |
| T0 | 0.15; 0.33 | 0.50; 1.21 | 0.14; 0.26 | 0.04; 0.12 |
| SU0 | 0.14; 0.31 | 0.52; 1.27 | 0.14; 0.26 | 0.05; 0.14 |
| SR0 | 0.13; 0.30 | 0.51; 1.24 | 0.13; 0.25 | 0.06; 0.15 |
| FR0 | 0.10; 0.17 | 0.47; 1.14 | 0.12; 0.19 | 0.03; 0.05 |
| HR0 | 0.09; 0.16 | 0.45; 1.10 | 0.11; 0.17 | 0.03; 0.06 |

N3, bend at the rear wall when it is pulled up. Cell: pull on the rear wall; plastic collapse; first yield at a side edge of MEC-022. "Pressed down" means that N1 applies.

| Pose | (a) vertical 2 g | (b) 1 g plus side 0.5 g | (c) 0.5 g along X, inertia force to the front | (c) 0.5 g along X, inertia force to the rear |
|---|---|---|---|---|
| H | 207 N; 0.03; 0.22 | 103 N; 0.01; 1.68 | 723 N; 0.09; 0.75 | pressed down |
| F | 815 N; 0.11; 0.85 | 408 N; 0.05; 2.39 | 1182 N; 0.15; 1.23 | pressed down |
| F+ | 751 N; 0.10; 0.78 | 375 N; 0.05; 2.53 | 1217 N; 0.16; 1.27 | pressed down |
| U | 197 N; 0.03; 0.21 | 98 N; 0.01; 2.46 | 1025 N; 0.13; 1.07 | pressed down |
| U+ | pressed down | pressed down | 910 N; 0.12; 0.95 | pressed down |
| R68 | pressed down | pressed down | 532 N; 0.07; 0.55 | pressed down |
| R80 | pressed down | pressed down | 544 N; 0.07; 0.57 | pressed down |
| R | pressed down | pressed down | 569 N; 0.07; 0.59 | pressed down |
| R+ | pressed down | pressed down | 668 N; 0.09; 0.70 | pressed down |
| Y | 207 N; 0.03; 0.22 | 103 N; 0.01; 2.09 | 885 N; 0.11; 0.92 | pressed down |
| S | 207 N; 0.03; 0.99 | 103 N; 0.01; 2.27 | 804 N; 0.10; 1.23 | pressed down |
| T | 511 N; 0.07; 1.31 | 255 N; 0.03; 2.62 | 1029 N; 0.13; 1.46 | pressed down |
| SU | 201 N; 0.03; 0.99 | 101 N; 0.01; 2.65 | 951 N; 0.12; 1.38 | pressed down |
| SR | pressed down | pressed down | 727 N; 0.09; 1.17 | pressed down |
| FR | 202 N; 0.03; 0.32 | 101 N; 0.01; 2.13 | 876 N; 0.11; 0.96 | pressed down |
| HR | pressed down | pressed down | 646 N; 0.08; 0.73 | pressed down |
| E1 | 199 N; 0.03; 1.04 | 99 N; 0.01; 2.76 | 983 N; 0.13; 1.44 | pressed down |
| E2 | 201 N; 0.03; 1.36 | 100 N; 0.01; 2.86 | 960 N; 0.12; 1.57 | pressed down |
| E3 | pressed down | pressed down | 716 N; 0.09; 1.20 | pressed down |
| E4 | 68 N; 0.01; 1.35 | 34 N; 0.00; 2.62 | 801 N; 0.10; 1.47 | pressed down |

Without payload:

| Pose | (a) vertical 2 g | (b) 1 g plus side 0.5 g | (c) 0.5 g along X, inertia force to the front | (c) 0.5 g along X, inertia force to the rear |
|---|---|---|---|---|
| H0 | 95 N; 0.01; 0.10 | 48 N; 0.01; 1.43 | 591 N; 0.08; 0.62 | pressed down |
| F0 | 287 N; 0.04; 0.30 | 143 N; 0.02; 1.65 | 735 N; 0.10; 0.77 | pressed down |
| F+0 | 267 N; 0.03; 0.28 | 133 N; 0.02; 1.70 | 746 N; 0.10; 0.78 | pressed down |
| U0 | 94 N; 0.01; 0.10 | 47 N; 0.01; 1.67 | 687 N; 0.09; 0.72 | pressed down |
| U+0 | 29 N; 0.00; 0.03 | 14 N; 0.00; 1.63 | 651 N; 0.08; 0.68 | pressed down |
| R680 | pressed down | pressed down | 532 N; 0.07; 0.55 | pressed down |
| R800 | pressed down | pressed down | 536 N; 0.07; 0.56 | pressed down |
| R0 | pressed down | pressed down | 544 N; 0.07; 0.57 | pressed down |
| R+0 | pressed down | pressed down | 575 N; 0.07; 0.60 | pressed down |
| Y0 | 95 N; 0.01; 0.10 | 48 N; 0.01; 1.56 | 642 N; 0.08; 0.67 | pressed down |
| S0 | 95 N; 0.01; 0.34 | 48 N; 0.01; 1.61 | 616 N; 0.08; 0.76 | pressed down |
| T0 | 191 N; 0.02; 0.44 | 95 N; 0.01; 1.73 | 687 N; 0.09; 0.84 | pressed down |
| SU0 | 95 N; 0.01; 0.34 | 47 N; 0.01; 1.74 | 663 N; 0.09; 0.81 | pressed down |
| SR0 | pressed down | pressed down | 593 N; 0.08; 0.75 | pressed down |
| FR0 | 96 N; 0.01; 0.14 | 48 N; 0.01; 1.57 | 639 N; 0.08; 0.69 | pressed down |
| HR0 | pressed down | pressed down | 568 N; 0.07; 0.61 | pressed down |

Largest values:

| Check | Plastic collapse with factor 1.5 (criterion) | Result | Load sets above 1.00 | First yield with factor 1.5 (reference) | Load sets above 1.00 | With SS400: plastic collapse | first yield |
|---|---|---|---|---|---|---|---|
| N1, sheet between the plate and the rear wall | 0.12 (c-/R+) | PASS | 0 of 64 | 0.17 (c-/R+) | 0 of 64 | 0.11 | 0.17 |
| N2, bends at the front wall | 0.85 (b/E2) | PASS | 0 of 144 | 2.10 (b/E2) | 37 of 144 | 0.82 | 2.02 |
| N3, bend at the rear wall, pulled up | 0.16 (c+/F+) | PASS | 0 of 80 | 2.86 (b/E2) | 37 of 80 | 0.15 | 2.75 |

With SS400 (245 N/mm2) every value is 0.959 of the value given; no load set is above 1.00 on plastic collapse with either grade.

The 60 load sets that loaded the strip behind the plate rev F: N1 is 0.00 to 0.12 with the plate rev G (first yield, for reference, 0.17 or less); with rev F it was up to 1.20, and 5 of them did not pass (c-/R+ 1.20; c-/R 1.16; c-/R80 1.12; c-/U+ 1.09; c-/R68 1.06). With the heavier plate the rear wall of 4 load sets without payload (a/HR0, a/SR0, b/HR0, b/SR0) turns from pulled up by at most 1.4 N to pressed down by at most 0.3 N, so 64 load sets load the sheet in place of 60, and check N3 applies to 80 in place of 84; N1 of these load sets is 0.00.

Sheet thickness. No load set of N1 is near the limit. The plastic collapse values grow with 1 / t^2; the largest value of the note (N2, 0.85) reaches 1.00 at a sheet thickness of 1.85 mm, against the nominal 2.00 mm. The thickness tolerance of the specified sheet is not on record (section 8).

The cases of the independent check with the specified material: payload in the hanging hands (c-/H) 0.06; one arm to the side and one hanging (c-/S) 0.07; one arm to the side and one to the front (c-/T) 0.06: all pass. The bends at the corner of the plate in the side load case (b/E2): 219 Nmm per mm at the corner with the linear line load, 0.93 of the plastic moment of the sheet, so the corner yields locally in this extreme case; with the line load that the sheet can develop the bend carries the load set with 0.85 of the collapse load with factor 1.5.

The plate where it presses on the arch top next to the rear wall (new with rev G; the paper of the plate is 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md). The largest rear wall load that presses down is 1015 N (c-/R+). Bending of the plate behind the rear clamp pair (X -60) under this load, with the line of contact at X -113.5, the plate alone, the relief by the foot of the column not counted: largest value 0.211 at X -49.5, inside the countersinks of the holes H3 and H5 of the rear column screws and 2.5 mm in front of their axes (c-/R+; limit 160 MPa; every plane from the line of contact to the front end of these countersinks, X -43.25, in steps of 0.1 mm, each with its net section); at the plane of the hole axes, X -52, the value is 0.206. Both values print as 0.21. Bearing of the plate on the arch top on a strip 140 x 2.0 mm, as in check S1 of the addendum: 0.02. Shear of the sheet between the line and the wall on the same strip: 0.04 (limit 90.5 MPa: yield divided by the square root of 3 and by 1.5). Where the rear wall is pulled up (80 load sets; governing c+/F+), the rear end of the plate lifts off the sheet and carries nothing; MEC-022 presses the arch top up at the bend as before (check N3).

Seat of the rear part of the plate. The plate and the arch top are flat faces in contact, so the calculation takes the contact up to X -113.5 without a gap. If the two faces are not flat and a gap stays at the rear end of the plate, the sheet closes it by bending up between the old plate edge line (X -90, where the stack clamps it) and the wall, as the strip behind the plate rev F did. The collapse load does not change with such a gap. Up to a gap of 0.32 mm the sheet closes it before its plastic moment is reached at X -90 (the model of the gap of option O2 in section 11, with the contact line at X -113.5); with a larger gap a small lasting bend of the sheet stays after the first extreme load. The flatness of the plate and of the arch top is not on record with a value: to confirm on the delivered unit (section 8).

The analyses that the note made for the free strip of 26 mm behind the plate rev F are not needed for the plate rev G, because no load set of N1 is near the limit: the lift stroke and the acceleration at which the strip reached the limit, the collapse mechanism that counts the sheet beside the plate, and the raised lower bound of the independent check. They are kept below as history, with the numbers of the plate rev F.

History (plate rev F). Information without a verdict, for the poses that pressed the rear wall down most (case (c), inertia force to the rear, with payload):

| Pose | Rear wall at rest, N | Rear wall in the load case, N | N1 plastic collapse | Acceleration along X at which N1 reaches 1.00, in g (the load case is 0.5 g) | Rear wall with the lift in, N | N1 with the lift in | Lift stroke up to which N1 passes at 0.5 g, mm of 350 |
|---|---|---|---|---|---|---|---|
| H | -104 | 516 | 0.61 | 0.76 | 260 | 0.31 | passes at full stroke |
| F | -401 | 373 | 0.44 | 0.80 | 117 | 0.14 | passes at full stroke |
| F+ | -368 | 472 | 0.56 | 0.72 | 217 | 0.26 | passes at full stroke |
| U | -92 | 830 | 0.98 | 0.51 | 574 | 0.68 | passes at full stroke |
| U+ | 11 | 923 | 1.09 | 0.46 | 667 | 0.79 | 241 |
| R68 | 182 | 896 | 1.06 | 0.46 | 641 | 0.76 | 277 |
| R80 | 200 | 945 | 1.12 | 0.43 | 690 | 0.82 | 210 |
| R | 204 | 979 | 1.16 | 0.41 | 723 | 0.86 | 165 |
| R+ | 172 | 1014 | 1.20 | 0.40 | 758 | 0.90 | 117 |
| Y | -104 | 677 | 0.80 | 0.61 | 421 | 0.50 | passes at full stroke |
| S | -104 | 596 | 0.71 | 0.68 | 341 | 0.40 | passes at full stroke |
| T | -252 | 525 | 0.62 | 0.70 | 269 | 0.32 | passes at full stroke |
| SU | -98 | 754 | 0.89 | 0.55 | 498 | 0.59 | passes at full stroke |
| SR | 50 | 828 | 0.98 | 0.51 | 572 | 0.68 | passes at full stroke |
| FR | -98 | 676 | 0.80 | 0.61 | 420 | 0.50 | passes at full stroke |
| HR | 50 | 747 | 0.89 | 0.57 | 491 | 0.58 | passes at full stroke |
| E1 | -100 | 783 | 0.93 | 0.53 | 527 | 0.63 | passes at full stroke |
| E3 | 47 | 805 | 0.95 | 0.53 | 550 | 0.65 | passes at full stroke |

History (plate rev F). The values with the lift in and the stroke. The load of a load set is the larger of two models with the lift out; the robotics review gives no pose with the lift in. The change of the rear wall load between lift out and lift in is therefore computed with the mass model of this team (256 N in pose R+) and subtracted from the load of the load set; the stroke is rounded down. The first state of this issue took the whole load with the lift in from the team model and gave 134 mm for pose R+, which was too much (finding C46-19 of the independent check). On the loads of that state the corrected reading gives 131 mm and the independent check found 129 mm; that difference came from the load level (its rear wall load in pose R+ was 1005 N against 1004 N here), not from the change over the stroke, which is 255.8 N in both of its pose models and 256 N here. With the added loads the independent check finds 117 mm with its own loads (117.3 mm before rounding), the same as this note (its second reading, finding C46-21).

History (plate rev F). How far the safe model of N1 was from the real collapse load of the strip of 26 mm. The model of N1 counts no help from the sheet beside the plate width and is a lower bound of the collapse load. A collapse mechanism that counts this help gives an upper bound. The mechanism used here is the fold pattern of the independent check of this note (finding C46-14), computed again and minimised by the script of this note. It has a fold at the rear edge of the plate over the plate width (140 mm) and three folds at each side. With A the rear corner of the plate, C a point on the edge of the opening (X -75) 10.2 mm outside the side edge of the plate, and D a point on the wall line 38.1 mm outside the side edge of the plate, the folds are A C, a fold through D parallel to A C that ends on the edge of the opening at Z 136, and A D. The sheet in front of A C stays with the stack, the triangle between A D and the wall line turns with the strip, and the sheet beyond the far fold moves with the wall. Work of the folds at one side: 10.2 + 27.9 + 38.2 = 76.3, against 140 for the fold at the plate edge, so the mechanism needs (140 + 2 x 76.3) / 140 = 2.09 times the wall load of the model: 2645 N without a factor, against 1265 N. Both bounds are for the idealised sheet of N1, which takes no moment at the wall line; the real sheet, held by the bend and the wall, is not weaker than that. For the worst load set (c-/R+) the plastic collapse value of N1 therefore lies between 0.57 and 1.20. The first state of this issue gave a mechanism of 2.91 times and a range of 0.41 to 1.19; that mechanism was not the lowest one.

History (plate rev F). The lower bound could be raised (information, finding C46-15 of the independent check). The independent check built its own equilibrium model that counts the sheet beside the plate: strips along X and along Z in equilibrium, yield condition of Tresca, shear force limited. It carries 1.193 times the load of N1, about 19 percent more. Divided by this factor the load sets above 1.00 become c-/R+ 1.01, c-/R 0.97, c-/R80 0.94, c-/U+ 0.92, c-/R68 0.89: 4 of the 5 load sets would pass and the worst (c-/R+, 1.01) would sit on the limit; the largest passing load set (c-/U) becomes 0.82. That model is the numerical work of the checker, made in this run, and no second person has checked it; it keeps the idealisation of this note and is neither a plate model with contact nor a test. It is not part of this note and changes no verdict of it: the verdict uses the safe value of N1, 1.20. A later issue of this note with a raised lower bound, a plate model with plastic material (finite element calculation) or a load test of the strip would narrow the range; none of them is made in this run and none is on record. With the plate rev G none of them is needed.

## 7. Conclusion

1. With the specified material, the project criterion and the plate MEC-019 rev G every load set passes at BP000: N1 0.12 (c-/R+), N2 0.85 (b/E2), N3 0.16 (c+/F+). The sheet between the plate and the rear wall (N1) is loaded in 64 load sets and passes in each of them with 0.12 or less; without payload the largest value is 0.07.
2. What changed against the state with the plate rev F. The plate is 24 mm longer at the rear and presses the sheet down next to the rear bend, so the lever of N1 is 2.5 mm in place of 26.0 mm. The heavier plate (1.386 kg in place of 1.295 kg) adds 0.8 N to the rear wall at rest and 0.8 N in the governing load case, and it turns 4 load sets without payload from pulled up to pressed down (N1 0.00). With the plate rev F N1 was 1.20, and 5 of 60 load sets did not pass (c-/R+ 1.20; c-/R 1.16; c-/R80 1.12; c-/U+ 1.09; c-/R68 1.06). The checks N2 and N3 keep their values: 0.85 and 0.16, against 0.85 and 0.16 with rev F.
3. The plate rev G carries the rear wall load at its rear end: bending behind the rear clamp pair 0.21, bearing on the arch top 0.02, shear of the sheet at the line 0.04 (section 6). The other checks of the plate are in 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md.
4. Item 4 of the order applied on 20 Dec 2026 to the state with the plate rev F: nothing was changed, and the numbers were reported. The owner of the design decided the fix on 21 Dec 2026 (decision A1) and approved on 22 Dec 2026 the change of the cover that it needs. The option named in the order, MEC-022 extended rearward under the strip, is worked out in 13_Calculations/MEC-022_extension_option.md; it does not carry, and that paper is history.
5. The drawing sentence "Strength verified in calculation note ARCH-01, issue 2.": with this result the note covers every load set of the order at BP000. The drawing of OAMR2-ARCH-01 R9 prints this sentence, the second sentence of the note that the owner of the design ordered for the arch drawing on 20 Dec 2026, because the result of this note is pass and the independent check of 22 Dec 2026 confirms it. The drawing is drawn again in package rev 4.6 issue 3 under R9; the part, its flat pattern and its model body are unchanged. The word "verified" on the drawing has the scope of this note: the arch top sheet of OAMR2-ARCH-01 at the lift base plate and not the whole part (checks N1, N2 and N3), with the plate MEC-019 rev G and MEC-022 fitted, build position BP000, the load cases of the owner of the design, plastic collapse with safety factor 1.5 with local yielding accepted, a hand calculation, no test.
6. First yield, for reference: N1 up to 0.17, no load set above 1.00; N2 up to 2.10 (37 load sets above 1.00) and N3 up to 2.86 (37): local yielding at the bends in the extreme cases is expected by the criterion. The count for N3 was 39 with the plate rev F and is 37 now only because the load sets b/HR0 and b/SR0 left check N3: under the heavier plate their rear wall load changed sign, from -0.69 N to +0.13 N, so the wall is no longer pulled up in them; their roll moment changed by less than 0.01 Nm, and no value of another load set fell below 1.00. The first-build look at the rear part of the arch top sheet, under the rear end of the lift base plate MEC-019 rev G and behind it, is in the paper on the check at rated load of the wheel mounts (13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 6).
7. State: PASS. The hold on tests with payload and the lift fully out, which the text of this note in package rev 4.6 issue 2 carried, is lifted. The use limit of the lift under payload (roll moment against the rating of the lift maker) is not a subject of this note; it is in 13_Calculations/BP050_support_structure_strength.md.

## 8. Assumptions, what is not covered, open points

Assumptions:
- Loads: mass model, poses and load sets of the MEC-019 paper with all its assumptions (masses partly assumed, the upper module never weighed; static accelerations; lift fully out; full payload).
- The clamped stack acts as one body and is carried by the two walls only; the wall forces act in the middle of the walls; the walls take no moment at their top.
- N1: the plate rev G lies on the flat arch top up to the rear bend (seat of the rear part of the plate, section 6); no spread of the load beyond the plate width; the whole roll moment on the front wall line.
- Ideal plastic material with the guaranteed minimum yield, small deflections, no strain hardening.
- Sheet thickness 2.00 mm as modelled; thickness tolerance of the delivered sheet not counted (values not read by the materials engineer). The largest value of the note (N2, 0.85) needs at least 1.85 mm (section 6).
- Added loads of section 1: masses from the volumes of the staged bodies, aluminium 2.7 g/cm3 and steel 7.85 g/cm3 for the stack, printed parts of the cover as solid volume x 1.27 g/cm3 (upper bound, as the other printed parts), the changed bodies of the upper module with the densities of the mass model; each mass at the centre of the box of its body. The lift base cover is carried by the stack (assumed).

Not covered: the walls and posts of the arch, MEC-022 and the clamp screws (addendum, 13_Calculations/BP050_support_structure_strength.md); the plate MEC-019 (13_Calculations/MEC-019_lift_base_plate_BP050_strength.md), except its bending behind the rear clamp pair, which section 6 gives; the added loads of section 1 in these two papers (not recomputed there); the position BP050 (by the order); the sheet metal cover OAMR2-COV-01 (next paragraph); fatigue; impact; a plate model or a test.

The sheet metal cover OAMR2-COV-01 R9. What the calculation shows: the cover is not in the load path. With its cut-out opened to the rear the plate lies on the arch top itself over its whole length, no load of a load set passes through the cover sheet, and the weight of the cover is not on the stack in this calculation. What changed on the cover: its top sheet (1.0 mm) lost the cross tie that ran between the cut-out for the plate and the cable opening (X -112.5 to -94 in the middle of the cover R8, record of the model engineer of 21 Dec 2026); the two openings are now one, and the edges of the top sheet beside and behind the plate are free edges of 1.0 mm sheet. Cut-out of the cover R9 as the model engineer built it on 22 Dec 2026: the rear edge of the lift cut-out moved from X -94 to X -118 (24 mm), which leaves 4 mm to the rear face of the plate at X -114, the same clearance as at the two sides (Z 74 against 70). Between Z -50 and 50 the cut-out joins the cable opening, whose rear edge stays at X -151, so that the strip of the top sheet from X -112.5 to X -94 is gone; from Z 54 to 74 on each side the new edge is at X -118, with a corner rounding of R 4 to the side edge of the cable opening. The bends and the flanges of the cover are unchanged. The body of the cover R9 and the body of the plate rev G have no common volume (the cover R8 and this plate: 2655.5 mm3), and the cover is 23.7 g lighter (2.9135 to 2.8898 kg at 7.85 g/cm3). This calculation uses these values of the model engineer. What the calculation does not show: the stiffness, the vibration and the noise of these free edges, and their strength under a load that is not a load case of the owner of the design (a hand, a foot or a tool on the cover). No such load is on record, and no value is given for it here. What stays for the first build: to see and to feel that the free edges lie flat, that they touch neither the plate nor the cables in the opening, and that they do not rattle when the robot drives; the clearance between the edge of the cut-out and the plate: to confirm on the delivered unit.

Open points:
- Seat of the rear part of the plate on the arch top (section 6): flatness of the plate and of the arch top, and the gap at the rear end of the plate after the clamp screws are tightened: to confirm on the delivered unit.
- Free edges of the cover OAMR2-COV-01 R9 (paragraph above): to confirm on the delivered unit at the first build.
- Material certificate EN 10204 3.1 of the delivered sheet with a yield of at least 235 MPa: to confirm on the delivered unit.
- Thickness tolerance of the specified sheet: not on record, to be read by the materials engineer. Thickness of the delivered sheet of OAMR2-ARCH-01: to confirm on the delivered unit.
- Where the lift base cover is carried: to confirm on the delivered unit.
- Mass and centre of gravity of the upper module (acceptance test at the first build): to confirm on the delivered unit.
- Limits of the arm poses and of the acceleration in the control software, if any: to confirm by the electrical lead.
- First-build look at the rear part of the arch top sheet, under the rear end of the lift base plate MEC-019 rev G and behind it: paper on the check at rated load of the wheel mounts, section 6.

## 9. Sources

- Order and material: order of the owner of the design of 20 Dec 2026.
- Criterion: 13_Calculations/WHB-01_calculation_issue7.md, paragraph "Acceptance criterion of the owner of the design" (line 5 of the file).
- Yield values and maker documents: sheet_steel_grade.md (project record) (section 3 above).
- Poses and joint limits: bp050_robotics_review.md (project record), section 1; bp050_loadcases_out.txt (project record).
- Masses, poses and load sets: 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md, sections 3 and 4.
- Geometry: model_inputs_arch.json (project record), measured on the bodies "OAMR2-ARCH-01 R9 center bracket (arch)" and "MEC-022 rev E arch backing plate" of the model rev24 on 20 Dec 2026 21:28, before the model was staged again. In the model as staged on 20 Dec 2026 23:13 (staging tag r46h) the same bodies are named "OAMR2-ARCH-01 R9 center bracket (arch)" and "MEC-022 rev E arch backing plate" and have the same box and volume; the independent check found the same file hashes. Body numbers are not cited, because they change with a staging. Statics of the walls: 13_Calculations/BP050_support_structure_strength.md, section 2.
- Added loads: model_inputs_arch_loads.json (project record), taken 20 Dec 2026 23:43 PC clock from copies of the two index files of the staged model (tag r46h); section 1.
- Independent check of the earlier strip check: independent_check_calculations_rev46.md (project record), findings C46-09 and C46-10.
- Independent check of this note: independent_check_arch_note_rev46.md (project record), findings C46-13 to C46-20 and, in its second reading of 21 Dec 2026, C46-21 and C46-22 (section 10).
- Cover top sheet of OAMR2-COV-01 R8 and the space of the longer plate (section 11): i2_space_A1.txt (project record), written 21 Dec 2026 09:32 by the model engineer; its record of the configuration B1 holds the same lines.
- Plate MEC-019 rev G and cover OAMR2-COV-01 R9: decision of the owner of the design of 21 Dec 2026 (decision A1) and his approval of 22 Dec 2026. Plate body of rev G and cut-out of the cover R9: model_inputs_i3_bodies.json (project record), taken 22 Dec 2026 03:22 from p46_plate_build.json (project record) and p46_cover_build.json (project record) (records of the model engineer of 22 Dec 2026 for the body of the plate MEC-019 rev G and for the body of the cover OAMR2-COV-01 R9).
- Script of this note: arch_top_sheet_note.py (project record).

## 10. History of the note: corrections of 20 and 21 Dec 2026 with the plate rev F, and the change of 22 Dec 2026

The entries of this section up to 21 Dec 2026 were written for the note with the plate rev F. They are kept as they were written: where they say "this note", "section 6", "section 7" or "section 11", they mean the text of that day, and their numbers are those of the plate rev F. The conclusion of that text is kept in section 11. The entry of 22 Dec 2026 at the end of the list gives the change to the plate rev G.

The independent check of this note (independent_check_arch_note_rev46.md (project record); verdict CONFIRMED WITH FINDINGS) raised the findings C46-13 to C46-20. All eight are accepted. None changes a verdict: the same 5 load sets do not pass N1, and every other load set and check passes as before. The note stayed issue 1. The state before this check is kept by the design team (project record).

- C46-13, line references. The history papers of the package that this note cites were written again after the note, and every line of them moved by 2. The project criterion is now cited by its paragraph ("Acceptance criterion of the owner of the design"); the script finds the line at each run and stops if the quoted paragraph is not in the cited file (sections 4 and 9).
- C46-14, collapse mechanism. The mechanism of the first state (2.91 times the load of N1) was not the lowest one. It is replaced by the fold pattern of the independent check, computed again by the script of this note: 2.09 times. The range of the worst load set is 0.57 to 1.20 in place of 0.41 to 1.19. The sentence "A hand calculation cannot narrow this range" is taken out, because it did not hold.
- C46-15, the lower bound can be raised. This is said as information in the result lines, in section 6 and in section 7 item 1, together with the limits of the model of the independent check. No verdict changes and no new issue was made for it.
- C46-16, loads that were not in. The weight of the stack (2.28 kg), the lift base cover (0.60 kg) and the change of the upper module in the staged model (+0.12 kg) are now in every load set (section 1). The plastic collapse values move by at most 0.021 (N1, case (a)), 0.005 (N2) and 0.002 (N3); in case (c) with the inertia force to the rear N1 moves by 0.012. The independent check gives 0.008 for the weight of the stack alone. Every wall load in the tables of sections 2 and 6 moved with them, the front wall by 19 to 41 N and the rear wall by 7 to 18 N, and so did the values of the cells. In 2 load sets the rear wall was pulled up by a few newtons and is now pressed down (a/U+, b/U+): the strip is loaded in 60 load sets in place of 58, and the check N3 applies to 84 in place of 86.
- C46-17, scope of the word "passes". The result line and section 7 item 2 say "with the nominal sheet thickness of 2.00 mm", name the load sets near the limit and give the thickness at which the largest of them reaches 1.00: 1.98 mm with the loads of this state (1.972 mm with the loads of the first state, as the independent check finds). The thickness tolerance is an open point (section 8).
- C46-18, bodies. The bodies are cited by name and by the staging of the model (tag r46h, 20 Dec 2026 23:13) in place of body numbers (section 9). The geometry is unchanged.
- C46-19, lift stroke. The load with the lift in came from one model while the load with the lift out is the larger of two. Corrected in section 6: 134 mm becomes 131 mm on the loads of the first state (independent check: 129 mm) and 117 mm with the added loads, rounded down (the independent check finds 117 mm with its own loads).
- C46-20, space for a longer MEC-019. It is said in the option paper (13_Calculations/MEC-022_extension_option.md), section 3, way 1.

Second reading of the independent check (21 Dec 2026; the same record, section "Second reading"; verdict CONFIRMED WITH FINDINGS). It closed the findings C46-13 to C46-20 and raised two more, C46-21 and C46-22. Both are accepted, and no result changes. The state before the second reading is kept by the design team (project record).

- C46-21, values given as those of the independent check. The state of this note of 20 Dec 2026 23:53 said that the mass model of the independent check changes the wall load by 254 N over the full stroke and gives a stroke of 115 mm in pose R+. Neither was a value of the independent check: the structural engineer had derived both from two rounded numbers of its record. Its values are 255.8 N and 117.3 mm, the same as those of this note (256 N and 117 mm). Section 6, section 7 item 4 and the line on C46-19 above now say that the independent check finds 117 mm with its own loads. The sentence that a limit of use is to be taken from the lower value is taken out of section 6, because there are no longer two values.
- C46-22, the MEC-019 paper. It did not say itself that the added loads of section 1 are not in it; the sentence is added there (its section 4). Nothing in this note changes for it.

Change of 21 Dec 2026 after the acceptance review of the package (findings PO46-13 and PO46-03; not findings of the independent check). In section 8 the half sentence that gave, for information, one figure for the build position BP050 is deleted, because by the order of the owner of the design this note describes BP000 only. The paper on the option of extending MEC-022 is cited by its package name (13_Calculations/MEC-022_extension_option.md), because it is now a paper of the package. No number of the calculation changes, and the note stayed issue 1. The state before this change is kept by the design team (project record).

Issue 2 of 21 Dec 2026 (not a finding of the independent check; no check, load or result of sections 1 to 10 changed against the last state of issue 1). Changed: the title (issue 2); the head, with the paragraph on the state HOLD; section 7, item 7; section 8, first open point; section 9, the record of the model engineer; section 11, which is new; in sections 6, 7 and 10 the words "an issue 2" and "stays issue 1" of issue 1 now read "a later issue" and "stayed issue 1"; the paper on the first-build check of the wheel mounts is named by its present name, check at rated load (sections 7 and 8). Issue 1 is kept by the design team (project record).

Independent check of issue 2 (21 Dec 2026; independent_calc_check_i2.md (project record); verdict CONFIRMED WITH FINDINGS). It raised one finding and three notes on section 11, and one note on the papers as files. All are accepted. No check, load or result of sections 1 to 10 changes, the state stays HOLD, and the reading of section 11 stays: O2 passes only inside a one-sided fit of about 0.3 mm. The state before these corrections is kept by the design team (project record).

- Finding B1, the gap of option O2. The first state of issue 2 took the strip as clamped at the rear wall for the gap sensitivity, while check N1 (section 5) holds it at the plate edge with no moment at the wall; its sentence that this was the stiffest assumption was not true. The gap sensitivity is now made with the support of check N1, so that the note has one support model. Limit of the gap: 0.35 mm became 0.30 mm. Largest N1 at a gap of 0.10, 0.20 and 0.30 mm: 0.40, 0.63 and 0.87 became 0.33, 0.66 and 0.99. Gap from which the rebate does not touch in the worst load set: 0.44 mm became 0.36 mm. Rise of the largest N1 for each 0.1 mm of gap: 0.23 became 0.33. The independent check reads the moment under the full factored load and gets a limit of 0.306 mm (0.335 mm with the contact line at the rear edge of the plate), N1 of 0.27, 0.63 and 0.98 at the three gaps, no contact from 0.36 mm and a rise of 0.35 for each 0.1 mm; this note prints both readings and states the less favourable one, the largest moment during the loading (0.302 mm against 0.306 mm).
- Note C2, the load of use. Added in section 11: without the factor 1.5 the rebate does not touch above a gap of 0.24 mm (independent check: 0.24 mm), so with such a gap the strip works in use as today.
- Note C3, load sets of O2. This note counts 64 load sets for O2 and the independent check 60: with its loads the 4 load sets that turn for O1 stay pulled up by 0.1 N in O2. N1 of these load sets is 0.00 either way; no result depends on it.
- Note C4, option O3. The third load set of O3, c-/R80 at 0.991 (0.992 with the loads of the independent check), is now named in section 7 item 7 and in section 11.
- Note C1, files. Each paper of this note is written by its script at every run, so that no paper is older than the script that writes it.

Wording of the state (21 Dec 2026, after the message of the owner of the design of that day; not a finding of the independent check). Decision A1 is final, and it is not executed in this issue for one reason: the longer plate cuts the cover OAMR2-COV-01, which is a sheet metal part. No sentence of this note leaves the rear length of the plate or a pick among the options open any more. Changed: the head and its paragraph on the state; the result lines, section 6 and section 7 item 1 (the word "information" now stands alone); section 7, items 3 and 7; section 8, first open point; the entry on the independent check of issue 2 in this section (it now says "the reading of section 11"); section 11: its title, the end of its first paragraph, the rows O1, O2 and O3 of the table (columns "What it is" and "What it needs"), the paragraph on the plate, and the last paragraph, which is now headed "Where the options stand". O1 is named: the smallest change that executes A1; it needs the release of the change of the cut-out of the cover. O2 and O3 stay as information. No number changes, and the state stays HOLD. The state before this change is kept by the design team (project record).

Confirmation reading of the independent check of issue 2 (21 Dec 2026; the same record, section "Confirmation reading"). It raised one more finding and one note on this note; both are accepted. Finding B3: section 7 item 7 gave the N1 of O2 with no gap (0.16) as if it held up to the limit of the gap. The sentence now reads: O2 passes only while the gap is at most 0.30 mm (N1 0.16 with no gap, 0.99 at 0.30 mm). The table of section 11 and its last paragraph are unchanged. Note C9: section 11 names the MEC-019 paper as the paper of the plate "as released in issue 1", because the plate has the state HOLD in issue 2. No number changes. The state before this change is kept by the design team (project record).

Reading of the package by the independent reader (21 Dec 2026; finding R46-52; not a finding of the independent check). The role that wrote the record of the space behind the plate is named "model engineer" in sections 9 and 11 and in the entry on issue 2 of this section. Words only: no number, load set, option or state changes. The state before this change is kept by the design team (project record).

File name of a cited paper (21 Dec 2026; not a finding of the independent check). The paper on the check at rated load of the wheel mounts is cited by its new file name wherever this note cites it (13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md); it was named Proof_test_and_support_conditions_of_the_wheel_mounts.md in issue 1. No number changes.

Citation of the project criterion (21 Dec 2026; not a finding of the independent check). Sections 4 and 9 cite the paper, the paragraph and the line, without the time at which the cited file was written, because that history paper is written again with each build of the package. The script compares the quoted paragraph with the file at each run and stops if it differs. The entry on finding C46-13 in this section says so now. No number changes.

State of 22 Dec 2026: plate MEC-019 rev G, result pass (decision of the owner of the design; not a finding of the independent check). The owner of the design approved option O1 of section 11: the cover OAMR2-COV-01 R9 with its cut-out opened to the rear, and the plate MEC-019 rev G on the arch top up to X -114. All 144 load sets were run again with the changed plate body. Changed in the text: the head and the result lines; section 1 (plate body, weight of the stack, sum of the added loads); the tables of sections 2 and 6, which are those of the plate rev G; section 5, check N1; sections 6, 7 and 8, which are written for the plate rev G (section 6 keeps three paragraphs of the plate rev F, each headed "History"); section 9; this section (its title, its first paragraph and this entry); section 11, which is now history and holds the conclusion of the text of 21 Dec 2026. Not changed: material, criterion, load cases, poses, the statics of the walls and the checks N2 and N3. Numbers that moved, plate rev F to plate rev G: lever of N1 26.0 mm to 2.5 mm; rear wall load that the line carries with factor 1.5, 844 N to 8773 N; weight of the stack 2.28 kg to 2.37 kg; rear wall load of the governing load set (c-/R+) 1014 N to 1015 N; largest N1 1.20 to 0.12; load sets of N1 above 1.00, 5 to 0; load sets that load the line, 60 to 64; first yield of N1, for reference, 1.80 to 0.17; largest N2 0.852 to 0.852; largest N3 0.158 to 0.158; load sets of N3, 84 to 80; first yield of N3 above 1.00, 39 load sets to 37. The note keeps the number issue 2; the text with the result hold was delivered only in package rev 4.6 issue 2, which is superseded. The text that was delivered in package rev 4.6 issue 2 is kept by the design team (project record).

Changed on 22 Dec 2026 after the independent check of this state (independent_calc_check_i3.md (project record)); no result changed. The state pass of this note was written on 22 Dec 2026 at 03:40, and its copy for the tools of the package at 03:42, before the independent check; the independent check of this state was signed on 22 Dec 2026 at 04:13 with the verdict CONFIRMED WITH FINDINGS (no finding of class A, none of class B) and confirms the result pass and the lifting of the hold. The lines changed here were written after that check and are not covered by it. The check has no finding of class A or B; its findings of class C on this note are cured as follows. Finding C2: the bending of the plate alone behind the rear clamp pair is the largest value of a scan of every plane, 0.211 at X -49.5, in place of the value at the plane of the hole axes, 0.206 at X -52; both print as 0.21 (section 6 and the record of the state of this note); the text of 21 Dec 2026 in section 11 keeps the value at the plane of the hole axes as it was calculated then. Finding C6: the result lines at the head and item 6 of section 7 say why the count of load sets above 1.00 on first yield in N3 fell from 39 to 37. Finding C7: section 5 says that check N1 carries no share of the roll moment. Wording: in three places of section 11 the plate of the text of 21 Dec 2026 is named by its revision letter alone (the plate rev F, revision F); no number and no statement of that text changed. The text before these changes is kept by the design team (project record).

Changed on 22 Dec 2026 by order of the system architect, because the sheet run prints the sentence of the owner of the design on the drawing of the arch when the result of this note is pass; no result changed. The head and item 5 of section 7 now say that the drawing of OAMR2-ARCH-01 R9 prints the sentence "Strength verified in calculation note ARCH-01, issue 2." and is drawn again in package rev 4.6 issue 3 without a change of the part; before, item 5 said that this note does not change the drawing of OAMR2-ARCH-01. The record of the state of this note says the same. These lines were written after the independent check of this state and are not covered by it. The text before this change is kept by the design team (project record).

Changed on 22 Dec 2026 after the second reading of the independent check of this state (independent_calc_check_i3.md (project record), section 7; two findings on wording); no result changed. Item 5 of section 7 and the record of the state of this note give the scope of the word "verified" in full: it now also names the arch top sheet at the lift base plate with the checks N1, N2 and N3, the plate MEC-019 rev G and MEC-022, and that local yielding is accepted. The place of the look at the first build is named as it is with the plate rev G (the rear part of the arch top sheet, under the rear end of the lift base plate MEC-019 rev G and behind it) in section 4, in item 6 of section 7 and in the open points of section 8; before, these three places named the arch top behind or around MEC-019. The text before these changes is kept by the design team (project record).

Printed numbers that moved, first state of issue 1 (20 Dec 2026 22:00) against its last state with the plate rev F, which the text of 21 Dec 2026 kept:

| Number | First state | Last state with the plate rev F |
|---|---|---|
| N1, load sets above 1.00 | c-/R+ 1.19 (1004 N); c-/R 1.15 (968 N); c-/R80 1.11 (935 N); c-/U+ 1.08 (913 N); c-/R68 1.05 (886 N) | c-/R+ 1.20 (1014 N); c-/R 1.16 (979 N); c-/R80 1.12 (945 N); c-/U+ 1.09 (923 N); c-/R68 1.06 (896 N) |
| N1, number of load sets above 1.00 of those that load the strip | 5 of 58 | 5 of 60 |
| N1, largest passing load set | 0.972 (c-/U) | 0.984 (c-/U) |
| N1, largest value without payload | 0.76 (c-/R+0) | 0.77 (c-/R+0) |
| N1, largest value with the lift in | 0.88 (pose R+) | 0.90 (pose R+) |
| N1, first yield (reference), largest and load sets above 1.00 | 1.78; 23 of 58 | 1.80; 25 of 60 |
| N3, plastic collapse and first yield, load sets above 1.00 on first yield | 0.16 and 2.87; 42 of 86 | 0.16 and 2.87; 39 of 84 |
| N1 with SS400, worst and smallest of the load sets above 1.00 | 1.14 to 1.01 | 1.15 to 1.02 |
| Yield at which the strip passes every load set, MPa | 280 | 282 |
| Acceleration along X at which N1 reaches 1.00 in the poses that do not pass, g | 0.40 to 0.47 | 0.40 to 0.46 |
| Lift stroke up to which N1 passes at 0.5 g in the worst pose, mm | 134 (pose R+) | 117 (pose R+); 131 by the corrected reading alone, without the added loads |
| Collapse mechanism, multiple of the load of N1; range of the worst load set | 2.91; 0.41 to 1.19 | 2.09; 0.57 to 1.20 |
| Option paper, N1 with a part above the sheet up to the rear bend, worst load set | 0.11 | 0.12 |
| Lift stroke of pose R+ that the note gives as the finding of the independent check (finding C46-21) | not given; the state of 20 Dec 2026 23:53 gave 115 mm, with 254 N over the full stroke, and neither was its value | 117 mm with its own loads, with 255.8 N over the full stroke |

Not moved between these two states: the capacity of the strip behind the plate rev F (844 N with factor 1.5), the material values and the criterion; N2, plastic collapse and first yield, load sets above 1.00 on first yield (0.85 and 2.10; 37 of 144).

## 11. History: the state HOLD of 21 Dec 2026 with the plate rev F, the three options, and the conclusion of that text (option O1 is executed since 22 Dec 2026)

This section is history. It is the text of 21 Dec 2026, kept as it was written, with the plate rev F as "today" and with the state HOLD of that day; "sections 6 and 7" in it are the result tables and the conclusion with the plate rev F. Since 22 Dec 2026 option O1 is the design: the owner of the design approved the change of the cut-out of the cover, the plate is MEC-019 rev G, and the hold named below is lifted (sections 1 to 8). The row O1 of the table below was calculated on 21 Dec 2026 with the weight of the added plate material put at its own place (largest N1 0.116); sections 1 to 7 give the same design calculated with the plate body of rev G (largest N1 0.116). O2 and O3 were given as information and are not continued.

Text of 21 Dec 2026. What was decided and what stands in the way. On 21 Dec 2026 the owner of the design decided: MEC-019 longer by 24 mm on the side of the failing strip (rear edge X -114, plate 374 x 140 x 10 mm), material, thickness and hole patterns unchanged, no change to the arch or to any sheet metal part. The record of the model engineer (i2_space_A1.txt (project record), written 21 Dec 2026 09:32) shows: the top sheet of the cover OAMR2-COV-01 (steel 1.0 mm) lies on the arch top, Y 294 to 295, between its cut-out for the plate (rear edge X -94) and its cable opening (front edge X -112.5 in the middle; from Z 51 outward on both sides the sheet runs through to the rear). The plate as decided cuts this sheet with a common volume of 2655.5 mm3 at X -114 to -94, Y 294 to 295, Z -70 to 70. A longer plate can lie on the arch top itself only between X -94 and X -90. The decision is final. It is not executed in this issue, because the longer plate cuts the sheet metal cover OAMR2-COV-01 and a change to a sheet metal part is outside that decision. Rev G follows when the change of the cut-out of the cover is released. Until then the plate stays at revision F, and the results of sections 6 and 7 stand. The same record lists a cable that cuts the added volume and a harness bundle close to it; they are for the harness engineer when the longer plate is made.

How the options are calculated. The wall loads are those of sections 1 and 2 (every load set, the larger of the two mass models, the added loads of section 1) plus the weight of the added plate material; material (235 MPa) and criterion are unchanged. Check N1 is made as in section 5, with the lever that each option gives between the line where the plate presses the arch top down and the middle of the rear wall. No option touches the checks N2 and N3. With the added plate mass of O1 and O2 the rear wall load of 4 load sets (a/HR0, a/SR0, b/HR0, b/SR0) turns from pulled up by at most 1.4 N to pressed down, so 64 load sets load the strip in place of 60.

| Option | What it is | What it needs | Lever, mm | N1, smallest to largest | Load sets above 1.00 | First yield, largest (reference) | Result |
|---|---|---|---|---|---|---|---|
| Today | the plate rev F, rear edge X -90 | nothing | 26.0 | 0.01 to 1.20 (60 load sets) | 5 (c-/R+ 1.20, c-/R 1.16, c-/R80 1.12, c-/U+ 1.09, c-/R68 1.06) | 1.80 | NOT PASS |
| O1 | The smallest change that executes A1; it needs the release of the change of the cut-out of the cover. Plate 374 x 140 x 10 mm, full thickness, on the arch top up to X -114; it presses the sheet down to the end of the flat top, X -113.5 | The release of the change of the cut-out of the cover: the cut-out of the top sheet of OAMR2-COV-01 opened to the rear. The cover is a sheet metal part, and a change to a sheet metal part is outside decision A1 | 2.5 | 0.00 to 0.12 (64 load sets) | 0 | 0.17 | PASS |
| O2 | Information. The same plate with a rebate 1.0 mm deep in its lower face over the added 24 mm; the rebate lies on the cover top sheet | No change of a sheet metal part; the cover sheet is in the load path and is held under the plate; the result depends on the fit (below) | 3.5 with no gap | 0.00 to 0.16 (64 load sets) with no gap | 0 with no gap | 0.24 | PASS with a gap of 0 to 0.30 mm; NOT PASS with a larger gap; with an interference the plate does not seat |
| O3 | Information. Plate 3 mm longer, rear edge X -93, inside the present cut-out of the cover with 1 mm to its edge | Nothing else | 23.0 | 0.01 to 1.06 (60 load sets) | 2 (c-/R+ 1.06, c-/R 1.03); the next load set, c-/R80, is at 0.991 | 1.59 | NOT PASS |

O2, sensitivity to the fit between the rebate and the cover sheet. Gap (the rebate is deeper than the cover sheet with its coat is thick):

| Gap, mm | N1, smallest to largest (largest moment in the strip during the loading) | N1 of the governing load set under the full factored load | Governing load set | Load sets above 1.00 |
|---|---|---|---|---|
| 0.00 | 0.00 to 0.16 | 0.16 | c-/R+ | 0 |
| 0.05 | 0.00 to 0.17 | 0.16 | c-/R+ | 0 |
| 0.10 | 0.00 to 0.33 | 0.27 | c-/R+ | 0 |
| 0.20 | 0.00 to 0.66 | 0.63 | c-/R+ | 0 |
| 0.30 | 0.00 to 0.99 | 0.98 | c-/R+ | 0 |
| 0.35 | 0.00 to 1.16 | 1.15 | c-/R+ | 5 (c-/R+ 1.16, c-/R 1.16, c-/R80 1.12, c-/U+ 1.10, c-/R68 1.06) |
| 0.40 | 0.00 to 1.20 | 1.20 | c-/R+ | 5 (c-/R+ 1.20, c-/R 1.16, c-/R80 1.12, c-/U+ 1.10, c-/R68 1.06) |

Every load set stays at or below 1.00 up to a gap of 0.30 mm. From 0.36 mm the rebate does not touch in the worst load set, and N1 is as today. Up to the limit the largest N1 rises by 0.33 for each 0.1 mm of gap. Model: the support of the strip is the one of check N1 (section 5): the strip is held by the plate at the plate edge and carries the rear wall load at its end, with no moment at the wall; it is taken as an elastic strip of 26 mm (E 210000 MPa, handbook value; 3345 N/mm at its wall end). Until the rebate touches, the strip alone carries with the lever of 26 mm, as today. The rebate touches at the rear end of the cover sheet under the plate (X -112.5, 22.5 mm from the plate edge, taken on the whole plate width) when the strip has moved there by the gap, which is 0.80 of the travel of its wall end: at 4186 N of rear wall load for each mm of gap. From then on the contact line props the strip, and the moment at the plate edge falls with more load. The moment at the plate edge is therefore largest at the moment of contact; the first column of N1 gives it, it is the value stated, and it reaches 1.00 at a gap of 0.302 mm. The second column of N1 gives the moment that remains under the full factored load; read that way the limit would be 0.306 mm and the rise 0.35 for each 0.1 mm. From Z 51 outward the cover sheet runs through under the plate, and the rebate can touch at the rear edge of the plate (X -114); with that contact line the limit would be 0.335 mm. The lowest of these values is the one stated, rounded down: 0.30 mm. Not counted: the cover sheet that lies on the strip (as a loose layer it adds at most 12.5 percent to the stiffness of the strip, which would lower the limit to 0.27 mm), and the turning of the strip in its plastic hinge, which closes a larger gap at the price of a permanent bend of the strip.

In use, without the factor 1.5: at the largest rear wall load of the load sets (1015 N) the rebate does not touch if the gap is above 0.24 mm (0.27 mm with the contact line at the rear edge of the plate). With such a gap the strip works in use as it does today, at 0.80 of its plastic moment and 1.20 of first yield; the rebate carries only above the loads of use.

Interference (the cover sheet with its coat is thicker than the rebate is deep). The plate then does not seat on the arch top in front of the rebate: the clamp screws press the rear end of the plate onto the cover sheet and through it onto the arch top at the rear wall before any load acts. Upper bound of that force, with the plate as a cantilever of 52.5 mm from the rear clamp pair and rigid supports (16931 N/mm): 1693 N at 0.1 mm, 3386 N at 0.2 mm and 5079 N at 0.3 mm. That is 1.7, 3.3 and 5.0 times the largest rear wall load of the load sets (1014 N) and 8, 15 and 23 percent of the preload of the two rear clamp screws (22500 N at the proposed 18 Nm); the bend of the arch top at the rear wall is then at 0.18, 0.36 and 0.54 of its plastic moment before any load. The real force is lower, because the arch top and the rear wall give way. What remains: the rear end of the arch top is pressed down, the seat of the plate on the arch top does not close fully, and part of the clamp preload is spent on it. A criterion of plastic collapse does not count such a preload, so N1 stays as with no gap; what an interference puts in question is the seat of the plate and the clamp joint.

What the fit is made of: the depth of the rebate, the thickness of the cover sheet and the coat on the faces in contact. The thickness tolerance of the 1.0 mm sheet is not on record with a value (the note of the materials engineer names the standard EN 10131; values not read, project record), and no coat thickness from a maker or a standard is on record: thickness of the delivered cover sheet with its coat, to confirm on the delivered unit. Reading: the result of O2 hangs on the fit. A rebate of nominal 1.0 mm over a coated sheet of nominal 1.0 mm is an interference; a rebate made deeper to clear the thickest sheet is a gap for every thinner sheet, and each 0.1 mm of gap costs 0.33 in N1. The records do not show that a gap of 0 to 0.30 mm can be held.

Load direction. N1 exists only where the rear wall is pressed down (60 load sets today; governing c-/R+, c-/R, c-/R80, c-/U+, c-/R68). There the rear end of the plate presses the sheet down: contact in compression, which a part that only lies on the sheet can carry. The values 0.10 to 0.12 that the option paper gave for these load sets hold for this direction only. Where the rear wall is pulled up (84 load sets; governing c+/F+), the rear end of the plate lifts off the sheet and carries nothing in any option. That direction is carried today by MEC-022, which lies under the sheet and presses the arch top up at the bend (check N3: 0.16 on plastic collapse, 2.87 on first yield for reference), and no option changes it. So an option that passes N1 passes in both directions: in the pressed direction by the plate, in the pulled direction by MEC-022 as today.

The plate in O1 and O2 (information; the paper of the plate as released in issue 1 stays 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md). Bending of the plate behind the rear clamp pair under the rear wall load, plate alone, the relief by the foot of the column not counted: 0.21 in O1 and 0.20 in O2 at the plane X -52 (c-/R+; limit 160 MPa); the rebated part of O2 (9 mm thick) at the step: 0.08; bearing of the plate on the arch top in O1 on a strip 140 x 2.0 mm, as in check S1 of the addendum: 0.02. Mass of the plate: 1.295 kg today (volume of the staged body x 2.7 g/cm3), 1.386 kg in O1, 1.377 kg in O2, 1.306 kg in O3. The other checks of the plate are not made again here; they are made with the model of rev G when it is made.

Where the options stand. O1 is the smallest change that executes A1; it needs the release of the change of the cut-out of the cover. With it every load set passes with a wide margin. O2 and O3 are given as information. O2 changes no sheet metal part and passes only inside a one-sided fit that the records cannot confirm, a gap of 0 to 0.30 mm and no interference, with the cover sheet in the load path; with a gap above 0.24 mm the rebate does not carry at the loads of use, and the strip works there as today. O3 changes nothing else and does not pass: 2 load sets are above 1.00, and a third, c-/R80, is at 0.991, which counts as a load set at the limit while the thickness of the delivered sheet is open (section 7, item 2). The ways without a change of parts stay as in section 6 and in the option paper (13_Calculations/MEC-022_extension_option.md): a limit of use, or a closer calculation. Until rev G is built in and this note says pass: state HOLD, the plate rev F, and the hold on tests with payload and the lift fully out stays.

Conclusion of the text of 21 Dec 2026 (plate rev F; it was section 7 of that text, and it is replaced by section 7 above):

1. With the specified material and the project criterion the strip of the arch top behind MEC-019 does NOT PASS in 5 load sets at BP000. All of them have payload in both hands, the lift fully out, the arms to the rear or up and to the rear, and the inertia force to the rear (the robot accelerates forward or brakes in reverse with 0.5 g): R+, R, R80, U+, R68, with 1.06 to 1.20. The robotics review shows that these poses can be reached. The specified steel does not close the gap: S235JR 1.20, SS400 1.15; a yield of 282 MPa would be needed. What this verdict is: the safe hand model does not show that these load sets pass. It does not show that the strip collapses in them: the real value of the worst load set lies between 0.57 and 1.20 for the idealised sheet (section 6). Information, which changes no verdict: the lower bound can be raised. The equilibrium model of the independent check (the checker's own work, not checked by a second person) carries about 19 percent more than N1; with it 4 of the 5 load sets would pass and the worst (c-/R+, 1.01) would sit on the limit (c-/R+ 1.01, c-/R 0.97, c-/R80 0.94, c-/U+ 0.92, c-/R68 0.89). It is not part of this note, and an issue of the note with such a model is not made in this run.
2. Every other load set passes with the nominal sheet thickness of 2.00 mm: 55 of the 60 load sets that load the strip, with 0.98 or less; every load set without payload (0.77 or less); every load set with the lift in (0.90 or less); the bends at the front wall (N2, 0.85) and the bend at the rear wall when it is pulled up (N3, 0.16). The margin of 4 passing load sets of N1 is small (c-/U 0.98, c-/SR 0.98, c-/E3 0.95, c-/E1 0.93); the largest of them reaches 1.00 at a sheet thickness of 1.98 mm, and the thickness tolerance of the specified sheet is not on record (section 8).
3. By item 4 of the order nothing is changed: no part, no model, no drawing. The numbers per case are in section 6. The option named in the order, MEC-022 extended rearward under the strip, is worked out in 13_Calculations/MEC-022_extension_option.md. Its result in short: MEC-022 already reaches under the whole strip (its rear edge is 1 mm from the rear wall), and because it lies below the sheet it does not carry when the rear wall is pressed down, so a longer MEC-022 does not change N1. A part above the sheet up to the rear bend would carry (N1 about 0.12); that is a different change and was not part of the order of 20 Dec 2026. On 21 Dec 2026 the owner of the design decided it: the longer plate of decision A1 (item 7 and section 11).
4. What the poses that do not pass mean in use: the strip reaches the limit at 0.40 to 0.46 g along X in these poses (the load case is 0.5 g), and it passes at 0.5 g while the lift stroke is at most 117 mm in the worst pose (R+; rounded down; the independent check finds 117 mm with its own loads, section 6). A limit of use is not set by this note.
5. The drawing sentence "Strength verified in calculation note ARCH-01" is not covered by this result for every load case. Whether the drawing of OAMR2-ARCH-01 carries it is the decision of the owner of the design.
6. First yield, for reference: 25 of the 60 load sets of N1 are above 1.00 with factor 1.5 (largest 1.80): local yielding in the extreme cases is expected by the criterion. The look at the arch top behind MEC-019 at the first build is in the paper on the check at rated load of the wheel mounts (13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 6).
7. State of issue 2: HOLD. Decision A1 of the owner of the design of 21 December 2026 (MEC-019 24 mm longer at the rear, rev G) is final. It is not executed in this issue, because the longer plate cuts the sheet metal cover OAMR2-COV-01 and a change to a sheet metal part is outside that decision. This is the stop item of section 11. Rev G follows when the change of the cut-out of the cover is released. Of the three options of section 11, O1 is the smallest change that executes A1; it needs the release of the change of the cut-out of the cover. It brings N1 to 0.12 or less. O2 and O3 are given as information: O2 passes only while the gap between the plate and the cover sheet is at most 0.30 mm (N1 0.16 with no gap, 0.99 at 0.30 mm), with the cover sheet in the load path; O3 leaves 2 load sets above 1.00 and a third, c-/R80, at 0.991. The hold on tests with payload and the lift fully out stays until rev G is built in and this note says pass.

Structural engineer, 20 Dec 2026; issue 2: 21 Dec 2026; state of 22 Dec 2026: plate MEC-019 rev G, result pass
