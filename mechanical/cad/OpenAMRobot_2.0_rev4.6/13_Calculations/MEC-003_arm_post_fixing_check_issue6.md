# MEC-003 arm post: fixing of the post ends with the data of the maker of the profile and the load case of the owner of the design (open point OP-395)

Paper of the design team for package rev 4.6 issue 6. It replaces, for the lower joint of the arm post, the paper MEC-003_arm_post_check.md of issue 4, which stays in the package as the record of that issue. Written by the structural engineer of the design team by order of the owner of the design, 26 December 2026. Every number printed here comes from one set of values of the calculation. The fixing of issue 5 (ISO 10642 M8 x 25, 20 Nm in the guide) was on hold; this paper is the check of the new fixing. It was revised once after the independent check: sections 0, 1, 5, 7 and 8 changed, sections 11 to 14 added; section 15 gives the numbers of the independent check. Where this paper says "issue 5" for this joint, it means the check that the design team made for issue 5 (the thread check that put the 20 Nm of the guide on hold); that check is a record of the design team and not a paper of this package, so its numbers are repeated here where they are used.

Calculation only: nothing was built, tightened or measured by the design team. Status of the joint: Awaiting physical validation. VDI 2230 was not opened (it is not free); the formulas are those of the handbook ECSS-E-HB-32-23A (S1), as in issue 5, with the same readings of the author (bounds of the head contact, compliance terms).

## 0. Result

**Verdict: the fixing below passes every row.** The four strength rows (thread of the post, screw, head, plate under the head) hold the safety factor 1.5 against the largest preload plus the load increase, with the data of the maker of the profile; the smallest is 1.55 (plate under the head). The two clamp force rows (no opening, no slip) hold against a load that already contains the dynamic factor 1.5; the smallest is 1.29 (needed 1.0). The clamp force rows rest on two assumptions that no maker document covers; they are named in the table and in section 4.

The one fixing:

- Screw: ISO 10642 (hexagon socket countersunk head screw) M8 x 30, property class 10.9; finish by the requirement of section 12 (zinc flake coating, or zinc plated with the statement of the supplier on hydrogen embrittlement relief).
- Where: 4 at the lower end (from below through the adapter plate MEC-004 rev K). The 4 screws of the upper end (through the printed camera yoke ARM-011-1) stay exactly as in issue 5: ISO 10642 M8 x 25, run down to the seat by the rule of OP-79, no torque joint (decision of the system architect); the M8 x 30 is not used there. Per robot: 4 x M8 x 30 and 4 x M8 x 25.
- Thread in the post: end tap of the maker, option TPW: M8, depth 24 mm, four holes per end, both ends; order code of the profile HFSB6-6060-340-TPW.
- Engagement: 19.8 mm of the screw in the post (nominal), 17.7 mm counted as engaged thread; the screw ends 4.2 mm before the end of the tap (least case 2.15 mm with the tolerances of screw, head, plate and countersink, number of the independent check; 2.45 mm by the count of this paper without plate and countersink).
- Thread locker: medium strength thread locker with a friction coefficient stated by its maker: LOXEAL 55-03 (data sheet: about 0.10). Lower end only: in the tapped hole of the post and as a thin film on the cone of the head. Thread, cone and countersink clean and dry before the locker is applied; no oil, no grease, no other product. Upper end (ruling of the system architect): a small amount in the tapped hole of the post only; none on the screw shank, on the head cone or on the printed yoke.
- Torque: lower end: 17 Nm, with a torque wrench of +/- 5 percent or better, crosswise in two steps (about 9 Nm, then 17 Nm), and 17 Nm once more on each screw after 2 to 5 minutes (before the locker sets); upper end: no torque joint, as in issue 5 (seat rule of OP-79); the 17 Nm must not be applied there.
- No longer: 20 Nm is not applied to these screws; ISO 10642 M8 x 25 and property class 8.8 are not used at the lower end.

Rows of the lower joint at 17 Nm, per screw, on the rated bounds (largest preload: friction 0.08, head bearing at the edge of the hole, tool +5 percent; least preload: friction 0.12, head bearing on its rim, tool -5 percent, less the embedding of the handbook table):

| Row | Value | Needed | Result | What the result rests on |
|---|---|---|---|---|
| Bolt load on the tension side at 180 Nm | 1800 N (model of the owner), 3000 N (linear about the centre), 3171 N clamp force for no opening | input | input | section and pattern of the maker; the largest of the three is rated |
| Preload at 17 Nm | largest 17162 N, least 7402 N (central 11557 N) | input | input | friction band 0.08 to 0.12 (assumption A1), bounds of the head contact, tool +/- 5 percent (assumption A3) |
| Loss of preload by settling | 3310 N | input | input | handbook table, 8 micrometres (assumption A2) |
| Preload after settling against the service bolt load of the owner | 4092 N / 1800 N = 2.27 | 1.5 | pass | A1, A2, A3 |
| Opening of the joint | 4092 N / 3171 N = 1.29 | 1.0 on the load with the dynamic factor | pass | A1, A2, A3; fails above friction 0.139 |
| Slip | 0.21 x 4092 N / 664.3 N = 1.29 | 1.0 on the load with the dynamic factor | pass | A1, A2, A3 and the side load added by the author (A4); fails above friction 0.139 |
| Stripping of the thread of the post | 48255 N / 18405 N = 2.62 (full circumference) | 1.5 | pass | maker strength and tap depth; passes down to a share of 0.572 of the circumference (the maker gives no wall and no gap of the boss) |
| Tension in the screw (yield, class 10.9) | 34404 N / 18405 N = 1.87 | 1.5 | pass | friction not below 0.08 |
| Head of the countersunk screw (80 percent of the thread, class 10.9) | 30451 N / 18405 N = 1.65 | 1.5 | pass | the 80 percent (search excerpt X1); class 8.8 would give 1.27: not allowed |
| Bearing pressure under the head in the plate | 154.9 MPa; 240 / 154.9 = 1.55 (6061-T6), 255 / 154.9 = 1.65 (6082-T6) | 1.5 | pass | proof stress of the plate assumed (A5); least head on the hole 9 |

How far the result hangs on values that no maker publishes:

1. Boss around the core hole (open toward the centre chamber, no wall and no gap dimensioned by the maker). The thread row is 2.62 on the full circumference and stays at 1.5 down to a share of 0.572. A gap of up to 154 degrees alone would be covered. With the wall of 2 mm that the model of issue 5 used (nut width factor 0.6975) the row is 1.83; with that wall and a gap together the row holds while the gap is below 65 degrees.
2. Friction with the thread locker (assumption A1). One maker of a locker named in the assembly guide states "about 0,10" without a range; the other states nothing. Every row holds for a friction between 0.077 and 0.139. Below 0.077 the plate row drops under 1.5, and below 0.070 the head row (at 0.06: head 1.34, plate 1.25, thread 2.12). Above 0.139 the joint can open at the peak load (at 0.14: 0.98; at 0.16: 0.75).
3. Settling (assumption A2). With the severe reading of the handbook (aluminium thread doubled, cone seat: 12.2 micrometres, 5066 N) the row "no opening" is 0.74 at the top of the friction band; with the more compliant model of the engaged thread (2376 N) it is 1.59.
4. If a clamp force row were not met in the real joint, the consequence is a gap at the rear edge of the post foot at the peak of the load, not a loss of the post: the bolt load is then 1800 N (model of the owner) against a thread that strips at 48255 N. With a factor of 1.5 on top of the dynamic factor, as issue 5 asked, the row "no opening" would be 0.86: not met, and stated here so that nobody reads the 1.0 as a 1.5.

## 1. The joint

| Fact | Value | Source |
|---|---|---|
| Lower end | 4 screws from below through the adapter plate MEC-004 rev K (aluminium EN AW-6082-T6 or EN AW-6061-T6, 10 mm, bare; box X -125 to 300, Y 824 to 834) into the lower end of the post; holes dia 9 through, countersink 90 degrees to dia 17.5, depth 4.25, on the lower face | mass model of the package (body "MEC-004 rev K adapter plate"); drawing record of MEC-004 rev K |
| Upper end | 4 screws through the printed camera yoke ARM-011-1 rev H (10 mm of print at the screw places; the top of the modelled screw head stands 10.21 mm above the top of the post) into the upper end of the post; the arms do not hang on these screws; they stay ISO 10642 M8 x 25 as in issue 5 | mass model of issue 4 (screw boxes Y 1159.21 to 1184.21, post top Y 1174); open points register, OP-79 |
| Screws now | ISO 10642 M8 x 25, "8.8 or 10.9, zinc plated", 14.79 mm in the post, 20 Nm in the guide (on hold) | fastener list (8 per configuration), purchase list and fastener table of the assembly guide as they stood in issue 5 |
| End tap of the maker | option TPW (both ends): M8, depth 24 mm, 4 tapped holes per end for HFSB6-6060; ordered as HFSB6-6060-<length>-TPW | M2: catalogue of the maker, page 2-681 "Tapping" (table of the end tapping, number of tapped holes per end, ordering example) |
| Core holes | 4 x dia 6.8 on a 30 x 30 pattern, each in a round boss at the meeting point of the inner webs; the boss is open toward the centre chamber; wall and gap not dimensioned | M1: catalogue of the maker, page 2727 (section drawing of the HFS6 series, 60 mm square) |
| Section and strength | area 971 mm2, section modulus 13780 mm3; A6N01SS-T5, tensile strength 245 MPa or more, proof stress 205 MPa or more (reference values of the standard), modulus 69972 MPa | product page of the maker for the profile, specification table (area); load capacity guideline of the maker (section modulus); catalogue page of the maker with the tolerance and material data (alloy, strength, modulus); the same values as in section 1 of the paper MEC-003_arm_post_check.md of issue 4 |
| Torque and load of the maker for the end tap | none printed for a cap screw in the M8 end tap. Printed: 24 Nm as the largest torque of the thread forming joint screw of the maker in the pilot hole dia 6.8 of a 6 series profile; the own screw joint of the maker into this end tap is M8 with 20 mm length | M3: catalogue of the maker, pages 2-661 and 2-662 "Blind Joint Components" (tapping joint: largest proper tightening torque 24 Nm for the pilot hole dia 6.8; screw joint: M8 x 1.25, length 20). No torque and no load for a cap screw in the end tap on the pages that were opened |
| Drawing of MEC-003 rev C | says "both ends tapped M8 x 20"; the standard of the maker is 24 deep | drawing record of MEC-003 rev C; M2 |
| Thread limits M8 x 1.25 | screw 6g: major diameter 7.76 or more, pitch diameter 7.042 or more; hole 6H: pitch diameter up to 7.348, minor diameter up to 6.912; the core hole 6.8 of the maker lies inside the minor diameter range | S5 |
| Screw ISO 10642 M8 x 30 | head diameter 15.24 (least) to 17.92 (theoretical), head angle 90 to 92 degrees, length 29.58 to 30.42; stress area 36.6 mm2; class 10.9: tensile 1040, proof stress 940 MPa; head: 80 percent of the thread | S6 (length table, row 30), S3, X1 |

## 2. Load case of the owner

Words of the task: both arms stretched forward, 5 kg in each gripper, arm reach up to 0.8 m from the post axis, post about 0.3 m from base plate to arm mount; the arm masses from the BOM at their centre of gravity; dynamic factor 1.5 on top for motion and stops; safety factor 1.5 against yield and thread stripping. Quick check of the owner: about 120 Nm static, about 180 Nm with the dynamic factor, about 1.8 kN per tension side bolt.

His numbers, reproduced:

- Two payloads: 2 x 5 kg x 9.81 x 0.8 m = 78.5 Nm. His 120 Nm therefore hold 41.5 Nm for the arms; how he took the arms is not on record (two arms of about 5.3 kg at half of the reach would give it).
- 120 Nm x 1.5 = 180 Nm.
- 1.8 kN: the post foot tilts as a rigid body about its front edge; the screws stand 15 mm and 45 mm behind that edge: 180 Nm x 45 / (2 x 45^2 + 2 x 15^2) = 180 Nm / 100 mm = 1800 N on each of the two rear screws.

With the arm masses at their centre of gravity:

- Arm mass. The BOM line of the arms (ARM-001, bimanual arm set) carries no mass, and the two pages of the maker of the arms that were opened (W1, W2) give none. Taken: the mass model of the package, 6.039 kg per arm (volume of the arm bodies x 2.70; not a maker value). Its centre of gravity lies 182.9 mm from the shoulder line, because the two heaviest drives sit at the shoulder.
- Geometry of the model: shoulder line 4.1 mm behind the post axis and 151.1 mm above the lower end of the post; reach of the modelled arm 599.4 mm from the post axis. The 0.8 m of the owner is longer than the modelled arm, and his 0.3 m is higher than the modelled shoulder; both are on the safe side.
- Arms stretched forward: lever of the centre of gravity 178.7 mm with the arm as modelled, 239.5 mm if the whole arm is stretched by the factor 1.3323 so that the gripper reaches 0.8 m (the less favourable reading, taken). Moment of the two arms 21.2 Nm, or 28.4 Nm stretched.
- Other parts on the post in front of its axis: 0.39 Nm (parts behind the axis are not counted as relief).
- Static moment: 78.5 + 28.4 + 0.39 = 107.2 Nm (arm as modelled: 100.0 Nm). With the dynamic factor: 160.9 Nm (150.1 Nm).

What changes: nothing to the worse. The quick check of the owner is 12 percent above the moment computed with the arm masses, because the centre of gravity of an arm lies near the shoulder and not at half of the reach. **Rated: 180 Nm, the larger of the two.** With the computed 160.9 Nm the row "no opening" would be 1.44 in place of 1.29.

The dynamic factor is read as the task gives it: 1.5 on the static moment. A stop of the robot acts sideways or fore and aft; the task names no such load. Check of the reading: half of g fore and aft on every carried mass at the shoulder height adds 21.3 Nm (37.4 Nm with the 0.3 m of the owner), less than the 60 Nm that the factor 1.5 adds, so the factor covers it. For the slip row a force in the plane of the joint is needed; the author adds one (assumption A4, section 3.6). Two remarks: the check of the post section in issue 4 used a bound of 210.2 Nm, above this load case, and is not repeated; and the maker of the arms gives 4.1 kg nominal and 6.0 kg peak payload per arm, end effector included (W1, W2), so the 5 kg of this load case lie between the two: the paper takes them as the load on the fixing and says nothing on the arms.

## 3. Rows, with formula and inputs

### 3.1 Bolt load on the tension side

- Model of the owner (rigid tilt about the front edge): M x 45 / 4500 = 1800 N at 180 Nm.
- Linear about the centre of the pattern (joint closed): M / (2 x 30 mm) = 3000 N.
- Clamp force per screw at which the rear edge of the section starts to lift: M x A / (4 x Z) = 180 Nm x 971 mm2 / (4 x 13780 mm3) = 3171 N. This is the value rated as the axial load of a screw, because it is the largest and because it is the condition for "the joint does not open". The 1.8 kN of the owner is the bolt load of a joint that has already tilted; with a preload of 1.8 kN the rear edge starts to lift at 56.77 mm x 1.8 kN = 102 Nm.
- Weight on the joint: 26.39 kg x 9.81 = 259 N, 65 N per screw: not counted as relief. Area and section modulus are those of the whole section; the part of the bosses that lies over the holes dia 9 of the plate is not taken off (taking it off lowers the clamp force needed).

### 3.2 Preload at the chosen torque

S1 eq. [6.3.10] with the cone term of a countersunk head: torque = preload x [p / (2 pi) + friction x d2 / (2 cos 30) + friction x D / (2 sin 45)], with p / (2 pi) = 0.1989 mm, thread term 4.1501 mm x friction, head term 6.364 mm x friction with the head bearing at the edge of the hole (D = 9) and 12.374 mm x friction with the head bearing on its rim (D = 17.5). The head angle is 90 to 92 degrees and the tolerance of the countersink is not on record, so both contacts are possible; the largest preload is computed with the first and the least with the second (as in issue 5, after the independent check).

- Largest: 17 Nm x 1.05 / (friction 0.08) = **17162 N**. Least after tightening: 17 Nm x 0.95 / (friction 0.12) = **7402 N**. Spread 2.32. Central (friction 0.1, full cone on the least head, no tool error): 11557 N.
- Load increase of a screw under the load: force ratio 0.392 (screw 1.4693e-06 mm/N, plate 9.4740e-07 mm/N, load taken at the outer faces: the largest value) x 3171 N = 1243 N. Largest screw load 18405 N.

Over the torque (class 10.9, friction 0.08 to 0.12):

| Torque, Nm | Largest preload, N | Least preload after settling, N | Thread | Share at which the thread row fails | Head | Plate (6061-T6) | No opening | Slip | Against the 1.8 kN of the owner |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 10096 | 1044 | 4.26 | 0.352 | 2.69 | 2.51 | 0.33 | 0.33 | 0.58 |
| 12 | 12115 | 1914 | 3.61 | 0.415 | 2.28 | 2.13 | 0.60 | 0.61 | 1.06 |
| 14 | 14134 | 2785 | 3.14 | 0.478 | 1.98 | 1.85 | 0.88 | 0.88 | 1.55 |
| 16 | 16153 | 3656 | 2.77 | 0.541 | 1.75 | 1.64 | 1.15 | 1.16 | 2.03 |
| 17 | 17162 | 4092 | 2.62 | 0.572 | 1.65 | 1.55 | 1.29 | 1.29 | 2.27 |
| 18 | 18172 | 4527 | 2.49 | 0.604 | 1.57 | 1.47 | 1.43 | 1.43 | 2.51 |
| 20 | 20191 | 5398 | 2.25 | 0.666 | 1.42 | 1.33 | 1.70 | 1.71 | 3.00 |
| 24 | 24229 | 7139 | 1.89 | 0.792 | 1.20 | 1.12 | 2.25 | 2.26 | 3.97 |

Why 17 Nm and not the 10 to 12 Nm that the task names as an example: at 10 to 12 Nm the strength rows are far above 1.5, but the least preload after settling is 1044 to 1914 N, below the 3171 N that keep the joint closed. At 18 Nm the plate row is below 1.5 for 6061-T6. 17 Nm is the largest whole number of Nm at which every strength row holds 1.5, and it is below the 24 Nm that the maker prints for his own screw in this pilot hole.

### 3.3 Loss of preload by settling

S1 eq. [6.4.2]: loss = embedding / (compliance of screw + compliance of plate); the joint has 414 kN/mm (short screw in a 10 mm plate: stiff, so a small embedding costs much preload). Table 6-3 of S1, axial load, roughness Rz 10 to 40: thread 3, head 3, one interface 2 micrometres, sum 8: **3310 N** (assumption A2; lowest row of the table 2897 N). Not counted in favour: the second pass at 17 Nm after 2 to 5 minutes that the fixing asks for (S1 6.4.2.3 says that retightening reduces the loss, without a number).

### 3.4 Preload after settling against the service bolt load

7402 - 3310 = **4092 N**. Against the 1.8 kN of the owner: 2.27 (margin asked: 1.5). Against the clamp force for no opening: section 3.5. Central value: 8247 N, that is 4.58 times the 1.8 kN and 2.60 times the clamp force for no opening.

### 3.5 Opening of the joint

S1 eq. [7.8.1] with the force ratio set to 0: least preload in service / clamp force for no opening = 4092 / 3171 = **1.29**. Needed: 1.0, because the 180 Nm already hold the dynamic factor 1.5 (against the static 120 Nm the ratio is 1.94). Issue 5 asked 1.5 on top of its load; with that the row would be 0.86, not met.

### 3.6 Slip

The load case of the owner as written has no force in the plane of the joint, so it cannot make the joint slip. Assumption A4, added by the author so that the row is not empty: half of g sideways on every carried mass, at the same time as the full moment. Shear 0.5 x 9.81 x 26.39 kg = 129.5 N; torsion about the post axis 53.6 Nm (payloads at 0.8 m, arms at their stretched centre of gravity); per screw 129.5 / 4 + 53.6 Nm / (4 x 21.213 mm) = 664.3 N. Friction of the interface 0.21 (aluminium on aluminium, dry: S1 table C-2; the cut face of the profile is not anodised). Row: 0.21 x 4092 / 664.3 = **1.29** (needed 1.0). The bending moment is not taken off the clamp force here: while the joint is closed (row 3.5) a moment moves pressure from the rear to the front of the interface and leaves its sum and its friction torque unchanged. Issue 5 took the tension of the rear screws off the clamp force per screw, which leaves out what the front of the interface gains; rated that way, with the static moment, the row would be 0.63. Not counted in favour: the four cone seats hold the plate in place by form.

### 3.7 Stripping of the internal thread of the post

S1 7.10. Screw in the post: 30 - 10 - 0.21 (largest head stands proud) = 19.79 mm; engaged thread counted: less 0.42 (length tolerance), 0.4 (deburred entry, assumed) and 1.25 (one pitch at the screw end, assumed) = **17.72 mm** (asked: 16 mm or more); effective length, eq. [7.10.3]: 16.72 mm. Shear area of the internal thread, eq. [7.10.2], least material (screw 7.76, hole pitch diameter 7.348); shear strength 0.7 x 245 = 171.5 MPa (table 7-4); 2886.1 N per mm of effective length; strength ratio of the two threads 0.38, so the thread of the post fails first and the factor c2 is taken as 1.

- Full circumference: 48255 N. Safety against the largest screw load: 48255 / 18405 = **2.62**. Against the service load alone (1.5 x 3171 N, no preload): 10.1.
- Depth: the deepest screw (longest screw, least head, which sits 1.13 mm deeper) reaches 21.55 mm; the tap of the maker is 24 deep: 2.45 mm or 2 pitches of room in the least case, 4.21 mm nominal. The core hole itself runs through the profile. A screw of 35 mm would reach 24.79 mm: too long. If "depth 24" of the maker includes the run-out of the tap, the least case is tight: the guide step should have the screw run in by hand first (it must enter 22 mm).

Share of the circumference that carries (the boss is open toward the centre chamber; the maker gives no wall and no gap):

| Share of the full value | Stripping force, N | Safety at 17 Nm | Result |
|---|---|---|---|
| 1.00 | 48255 | 2.62 | pass |
| 0.90 | 43430 | 2.36 | pass |
| 0.80 | 38604 | 2.10 | pass |
| 0.75 | 36192 | 1.97 | pass |
| 0.6975 (wall of 2 mm as modelled in issue 5, closed ring) | 33658 | 1.83 | pass |
| 0.65 | 31366 | 1.70 | pass |
| 0.60 | 28953 | 1.57 | pass |
| 0.55 | 26541 | 1.44 | FAIL |
| 0.50 | 24128 | 1.31 | FAIL |

The row fails below a share of **0.572**. Read as a gap alone: up to 154 degrees of the circumference may be missing. Read with the thin wall of the model as well (factor 0.6975, an extrapolation of the nut formula of S1 below its range): the gap may take up to 65 degrees. Not covered by a share: an open ring is softer than a closed one, so a wide gap weakens the thread by more than its share of the circumference; the webs that tie the boss into the section work against that. The section drawing of the maker shows the gap as narrow; its width is to be measured on the delivered profile (one look at the cut end).

### 3.8 Tension in the screw

Class 10.9: proof stress 940 MPa x 36.6 mm2 = 34404 N; against the largest screw load 18405 N: **1.87**. The largest preload is 0.60 of the preload that S2 tabulates for 90 percent of yield with torsion (28700 N at friction 0.08).

### 3.9 Head of the countersunk screw

Loadability of the head 80 percent of that of the thread (X1): 0.8 x 1040 x 36.6 = 30451 N; against 18405 N: **1.65**. Class 8.8: 1.27, below 1.5, so class 10.9 is required and "8.8 or 10.9" of the BOM is no longer right for these screws.

### 3.10 Bearing pressure under the head in the aluminium plate

Projected area of the cone between the hole 9 and the least head 15.24: 118.8 mm2 (the pressure normal to a cone face equals the force over the projected area). Largest screw load 18405 N: 154.9 MPa. Proof stress of the plate: 240 MPa (EN AW-6061-T6) or 255 MPa (EN AW-6082-T6), assumed handbook values as in the paper on the lift base plate (assumption A5): **1.55** and 1.65. The largest preload belongs to a head that bears at the edge of the hole only; that line contact yields locally until the cone bears, which is part of the settling. With the cone bearing fully the same torque gives 134.0 MPa.

## 4. Friction with the thread locker, and the other assumptions

What the makers give. T1, LOCTITE 243 (data sheet of April 2025): no friction coefficient, no torque coefficient, no statement on preload. T2, LOXEAL 55-03 (data sheet ST5503e/10 08/23), table "Physical typical properties": the row "Friction coefficient" reads "about 0,10", with no range, no surfaces and no test standard. The friction classes of VDI 2230 as S2 prints them (table 3): class B 0.08 to 0.16 (zinc coatings and aluminium alloys with a lubricant or in the delivery state), class C 0.14 to 0.24 (zinc coatings, adhesive, no lubricant).

- **A1, friction band 0.08 to 0.12, the same in the thread and under the head.** It is the value of T2 with 20 percent to each side: an assumption of the author, because the maker gives no range. It needs the locker of T2 (or one whose data sheet states the same value) on the thread and on the cone of the head, and nothing else on either. With LOCTITE 243 no maker value exists and class C would apply: the clamp force rows are then not shown (at 0.24: 0.18).
- A2, settling by the table of the handbook (8 micrometres). A3, torque wrench within 5 percent (S1 6.3.2.2 gives 5 to 15 percent as typical; with 15 percent the row "no opening" is 1.04). A4, the side load of the slip row. A5, proof stress of the plate. Also assumed, as in issue 5: 0.4 mm and one pitch not counted in the engaged thread; countersink as drawn; shear strength 0.7 of the tensile strength.

Results at both ends of the band, and beyond it. Clamp force rows over the top of the band (17 Nm):

| Friction at the top | Least preload after tightening, N | After settling, N | No opening | Slip | Against the 1.8 kN of the owner | No opening, more compliant thread model | No opening, severe settling |
|---|---|---|---|---|---|---|---|
| 0.08 | 10619 | 7308 | 2.30 | 2.31 | 4.06 | 2.60 | 1.75 |
| 0.10 | 8723 | 5413 | 1.71 | 1.71 | 3.01 | 2.00 | 1.15 |
| 0.12 | 7402 | 4092 | 1.29 | 1.29 | 2.27 | 1.59 | 0.74 |
| 0.14 | 6428 | 3118 | 0.98 | 0.99 | 1.73 | 1.28 | 0.43 |
| 0.16 | 5681 | 2371 | 0.75 | 0.75 | 1.32 | 1.04 | 0.19 |
| 0.20 | 4609 | 1299 | 0.41 | 0.41 | 0.72 | 0.70 | 0.00 |
| 0.24 | 3878 | 567 | 0.18 | 0.18 | 0.32 | 0.47 | 0.00 |

Strength rows over the bottom of the band (17 Nm):

| Friction at the bottom | Largest preload, N | Thread, full circumference | Share at which the thread row fails | Head | Screw (yield) | Plate (6061-T6) |
|---|---|---|---|---|---|---|
| 0.04 | 28813 | 1.61 | 0.934 | 1.01 | 1.14 | 0.95 |
| 0.06 | 21512 | 2.12 | 0.707 | 1.34 | 1.51 | 1.25 |
| 0.08 | 17162 | 2.62 | 0.572 | 1.65 | 1.87 | 1.55 |
| 0.10 | 14276 | 3.11 | 0.482 | 1.96 | 2.22 | 1.84 |
| 0.12 | 12221 | 3.58 | 0.419 | 2.26 | 2.56 | 2.12 |

Every row holds between friction **0.077 and 0.139** (strength rows from 0.077 up: plate 0.077, head 0.070; clamp force rows up to 0.139: no opening 0.139, slip 0.139). With the more compliant model of the engaged thread the upper limit is 0.164; with the severe settling it is 0.107; with the computed moment of 160.9 Nm in place of 180 Nm it is 0.147. With 1.5 on top for the row "no opening" the limit would be 0.109.

## 5. Upper end: stays as in issue 5 (decision of the system architect)

Decision of the system architect (26 December 2026): the upper end stays exactly as in issue 5: 4 x ISO 10642 M8 x 25, run down to the seat by the rule of OP-79, no torque joint. The M8 x 30 is not used there; the first draft of this paper proposed it for both ends, and that proposal is withdrawn. What clamps there is the printed camera yoke ARM-011-1 (10 mm of print at the screw places), not a metal part, and the arms do not load it. Above the post stand 0.467 kg; bound of issue 5 (2 g, which covers the 1.5 of the owner): screw tension 7 N, shear 1.6 N, clamp force needed 19 N. Seat rule of the register (OP-79): 5.17 Nm at most, which gives 5219 N at most by the friction of this paper. Thread of the post with the M8 x 25 (12.72 mm counted, as rated in issue 5 with the wall of the model): 23593 N / 5219 N = 4.5. The upper end does not govern.

Reasons of the decision, with the numbers of the independent check: with an M8 x 30 the screw would end 1.7 mm before the end of the tap in the worst case of the tolerances (1.2 mm with the head sunk 0.5 mm into the print), with the M8 x 25 6.7 mm; and both data sheets of the lockers warn of stress cracking in thermoplastics. The thread row that the first draft printed for an M8 x 30 at this end (9.2) is kept in the record of the calculation and is no longer used.

Thread locker at the upper end in issue 5, as read in the guide source (nothing changed by this paper): in the fastener table of the assembly guide of issue 5 the column "thread locker" says "yes" for the eight screws of the post, and nothing excepts the four screws through the printed yoke. Can it touch the print: yes if it is put on the screw, because the screw passes the printed hole dia 9 of the yoke; put into the tapped hole of the post it stays in the metal, apart from what is pressed out at the mouth under the yoke. The independent check proposes the tapped hole. Ruling of the system architect: the thread locker of the upper end goes into the tapped hole of the post only, a small amount; none on the screw shank, on the head cone or on the printed yoke. Reason: both data sheets of the thread lockers warn of stress cracking in thermoplastics, and the screw passes the printed hole of the yoke.

Remark of the independent check on the seat of issue 5, for the owner of OP-79 (not changed here): the 5.17 Nm keep the limit of 23.5 MPa of the register only if the friction of the head on the print is 0.18 or more; with the friction of this paper the same torque gives up to 5219 N, which is 38 MPa; the torque that keeps the limit at the largest bound is 3.2 Nm. The rule "run down to the seat" stands; a torque of 5.17 Nm is not shown to be safe for the print.

## 6. Why the result differs from issue 5

1. Load case and what is asked of the clamp force: issue 5 rated a bound over every arm position at 2 g with 2 x 4.1 kg (210.2 Nm, 3703 N per screw) and asked 1.5 on top (5650 N of clamp force); issue 6 rates the load case of the owner (180 Nm with his dynamic factor, 3171 N) and asks 1.0 on that load. With the bound of issue 5 the row "no opening" of the new fixing would be 1.10. The slip row no longer takes the screw tension off per screw (section 3.6).
2. Engagement, tap depth and the boss: M8 x 25 in a tap drawn 20 deep gave 12.72 mm of engaged thread, and the thread was rated with a wall of 2 mm read from the model (23593 N); M8 x 30 in the tap of the maker (24 deep) gives 17.72 mm, and the thread is rated on the core hole of the maker with the full circumference (48255 N) and the share printed at which the row fails.
3. Torque, friction, settling: 20 Nm became 17 Nm; the friction band 0.08 to 0.24 (no data of a locker) became 0.08 to 0.12 around the value of a locker maker (assumption A1); the settling is unchanged (3310 N). So the largest preload fell from 20191 to 17162 N (safety of the thread 1.09 to 2.62) and the least preload in service rose from 1252 to 4092 N.

## 7. What follows for the drawing, the guide step, the fastener list and the BOM (for their owners; the author changed none of them)

- Drawing MEC-003: "both ends tapped M8 x 20" becomes the end tap of the maker, M8, depth 24, four holes per end, both ends; order code HFSB6-6060-340-TPW. The part that is bought changes only in the depth of the tap.
- Guide step of the post foot (bench step "Adapter plate MEC-004 and arm post MEC-003"): 4 x ISO 10642 M8 x 30 class 10.9; before the plate is on, each screw is run by hand into its tapped hole and must enter 22 mm (section 11, point 1); then 17 Nm with the locker of T2 in the tapped hole and on the head cone, clean and dry, crosswise in two steps and once more after 2 to 5 minutes; then the first-build check of section 13. Upper end (step of the camera yoke): screws and seat rule as in issue 5; thread locker in the tapped hole of the post only. The mark of the hold on 20 Nm ends for the lower end with this fixing.
- Fastener list and BOM: 4 x ISO 10642 M8 x 30, class 10.9, finish by section 12, for the lower end, in place of 4 of the 8 x M8 x 25 "8.8 or 10.9"; the 4 x M8 x 25 of the upper end stay; the thread locker of the lower screws named as LOXEAL 55-03 or one with the same maker value for the friction; the profile with its order code.
- Open points register: the sentence for OP-395 is taken word for word from the record of this calculation.
- No change of MEC-004 rev K, ARM-011-1 or MEC-019 rev G.

## 8. Payload limits

With the decision of the system architect on the upper end only the four lower screws grow by 5 mm: 4 x 5 mm of M8 = 0.008 kg at most (independent check: 0.006 to 0.008 kg; the first draft of this paper counted 8 screws, 0.016 kg). B1: 120 - 113.644 - 6.3 = 0.056 kg of margin before the screws (independent check: 0.056 kg; the record of issue 5 said 0.05), 0.048 kg after them. A1: 120 - 111.289 - 8.2 = 0.511 kg before, 0.503 kg after. **Limits unchanged: yes, 8.2 kg (A1) and 6.3 kg (B1).** Remark of the independent check: any further part of more than about 0.04 kg on B1 drops its limit to 6.2 kg. By the order of the system architect nothing else was added in issue 6 (no sleeve, no window change; ELP-R rev 9 loses 0.09 cm3 of print). With the Thor option kit fitted the limit of B1 is the one of the kit paper (4.8 kg); the independent check gives 0.051 kg of margin there before the screws.

## 9. Sources

- Maker of the profile (MISUMI), read by the system architect on 26 December 2026 on the catalogue pages of the maker. M1: US catalogue 2019, page 2727 "Aluminum Extrusions (HFS6 Series), 2 Slots (30, 60 mm Square)": section drawing, core holes 4 x dia 6.8 on 30 x 30, boss open toward the centre chamber. M2: US catalogue 2012, page 2-681 "Tapping": end tapping LTP (left end), RTP (right end), TPW (both ends), tap shape M8 depth 24 for the 6 series, 4 tapped holes per end for HFSB6 6060, ordering example with the code at the end of the part number, hence the order code HFSB6-6060-340-TPW; the product page of the profile ("60x60 Aluminum Extrusion - 6 Series, Base 30") names this page in its table "Alterations", row "End Tapping on Center Hole". M3: US catalogue 2012, pages 2-661 and 2-662 "Blind Joint Components": tapping joint, proper tightening torque (largest value) 24 Nm for the pilot hole dia 6.8; screw joint into the end tap, M8 x 1.25, length 20; no tightening torque and no allowable load printed for a cap screw in the end tap. Section values, each a value that the maker publishes: area 971 mm2 (specification table of the product page), section modulus 13780 mm3 (load capacity guideline of the maker), alloy A6N01SS-T5 with proof stress 205 MPa or more, tensile strength 245 MPa or more and modulus 69972 MPa (catalogue page with the tolerance and material data, reference values of the standard); they are listed with their documents in section 1 of the paper MEC-003_arm_post_check.md of issue 4 in this folder.
- T1: Henkel, technical data sheet LOCTITE 243, April 2025, https://datasheets.tdx.henkel.com/LOCTITE-243-en_GL.pdf (opened 26 December 2026; whole text searched: no friction or torque coefficient).
- T2: Loxeal, technical data sheet LOXEAL 55-03, ST5503e/10 08/23, https://www.loxeal.com/wp-content/uploads/2023/10/5503e.pdf (opened 26 December 2026), table "Physical typical properties", row "Friction coefficient": "about 0,10"; medium strength; handling cure 10 to 20 minutes on M10 zinc plated bolts at 25 degrees C.
- W1, W2: maker of the arms, https://docs.openarm.dev/ and https://docs.openarm.dev/hardware/openarm-2.0/general (opened 26 December 2026): nominal payload 4.1 kg, peak payload 6.0 kg, the payload contains the end effector; no arm mass and no reach as a number in the text of the two pages.
- S1 to S6 and X1 were opened for the calculation of issue 5; for this paper the text extracts of that look were read again, not the web pages. S1: handbook ECSS-E-HB-32-23A (threaded fasteners). S2, S3: Wuerth, technical part, chapters 6 and 1. S4: Unbrako engineering guide. S5: JW Winco, thread limits. S6: Boellhoff, data sheet ISO 10642. X1: abstract of ISO 10642 (search excerpt).
- Project records (read only): mass model of the package; record of the calculation of issue 5 for this joint; record of the check at rated load; paper on the lift base plate; drawing records of MEC-003 and MEC-004; fastener list and purchase list; assembly guide; open points register (OP-79, OP-395).

## 10. Not sourced, not verified

- The friction range with the locker (A1): the maker gives one value without range, surfaces or standard. Nobody measured torque against preload on these parts.
- The wall and the gap of the boss: not published; the share table of section 3.7 stands in their place.
- The settling (A2), the accuracy of the torque wrench (A3), the proof stress of the plate (A5), the 80 percent of the head (X1), the tolerances of the countersink of MEC-004.
- Whether "depth 24" of the maker is the depth of full thread.
- The mass of an arm (model volume x 2.70; no maker value found) and how the owner took the arms in his 120 Nm.
- Fatigue, loosening over time, the effect of the locker on the printed yoke, temperature.
- VDI 2230 was not opened.

## 11. Remarks of the independent check, and what this paper does with them

The independent check ran its own method first and then coded the method of this paper again (paper Independent_check_of_the_calculations_issue6.md in this folder): 48 rows and 198 table cells, largest difference 0.60 percent. Verdict: confirmed with remarks. Its numbers stand beside the numbers of this paper; section 15 lists them.

1. Clearance to the end of the tap, lower end. This paper: 2.45 mm (longest screw, least head). Independent check: 2.15 mm with the tolerance of the plate thickness (9.8) and of the countersink (dia 17.7) as well; 1.85 mm with the plate at 9.5; 2.90 mm if the head height limits of the maker sheet are used. Taken over: the least clearance is 2.15 mm, the deepest screw stands 21.85 mm in the post. The hand check "the screw must enter 22 mm" stays for the lower end (0.15 mm more than the deepest screw). What it proves: that the usable thread of that hole is at least 22 mm deep, so that every screw of the tolerance field seats on its cone and not on the run-out of the tap. It does not prove the 24 mm of the maker. How (ours): one M8 x 30 by hand into the bare post end; not more than 7.5 mm from the end face to the top of the head (shortest screw 29.58 mm less 22 mm).
2. Friction (assumption A1). The clamp force rows pass from 0.077 to 0.139 by this paper; by the own model of the independent check up to 0.166. The band rests on one number of one data sheet (LOXEAL 55-03: about 0.10, no range, no surfaces, no standard). Two ranges read by the independent check in maker documents: zinc coatings without lubricant, and adhesive, in one friction class of 0.14 to 0.24; steel on aluminium alloy, lubricated, 0.05 to 0.18 (a table of joint materials, not a thread value). At the ends: row "no opening" 0.56 at 0.18 (independent check: 0.56); head row 1.18 and plate row 1.10 at 0.05 (independent check: 1.18 and 1.10). **No document that was read covers zinc plated steel on bare aluminium with this thread locker, in the thread or on the cone.** The hold is lifted on a calculation whose two clamp force rows rest on that assumption; section 13 names the check on the first build.
3. Settling with a conical seat (assumption A2). The handbook says that conical seats relax more along the screw axis. With the head term taken normal to the cone: 9.24 micrometres, row "no opening" 1.13 (independent check: 1.13); with a rough sawn end face as well: 10.24 micrometres, 1.00 (independent check: 1.00). The table row "axial, Rz 40 to 160" (10 micrometres), which the embedding table of this paper left out: 4138 N, 1.03 (independent check: 4138 N, 1.03). The rated value stays 8 micrometres; the row turns below 1.0 at about 10.2 micrometres. By the more compliant screw model of the independent check the loss at 8 micrometres is 2322 N and the row 1.60.
4. Direction of the moment: a limit of this proof. The rows hold for a moment about a centre line of the section: both arms forward, the load case of the owner. For the same 180 Nm about a diagonal of the section the corner needs 4484 N per screw (independent check: 4483 N): row "no opening" 0.91 by the numbers of this paper (independent check: 0.91; 1.13 with his settling). So no opening is not shown for the full moment about a diagonal. The first-build check pulls once in that direction.
5. Shear ratio of the thread row. The 0.7 of the handbook (aluminium alloys) stays the rated value; the independent check read it in the handbook. With 0.6 and 0.577: thread row 2.25 and 2.16 on the full circumference (independent check: 2.25 and 2.16), failing below a share of 0.667 and 0.694 (independent check: 0.667 and 0.694) in place of 0.572; with the thin wall of the model 1.57 and 1.51 (independent check: 1.57 and 1.51) in place of 1.83.
6. Wording of the yoke: corrected in section 1. The print is 10 mm thick at the four screw places (measured by the independent check on the body of the yoke); 10.21 mm is the distance from the top of the modelled screw head to the top of the post.
7. Slip row: this paper 664.3 N per screw and 1.29; the independent check, with the inputs of this paper, 662.1 N and 1.30 (0.3 percent, from the lever of the stretched arm in the torsion of the side load). Not changed: the number of this paper is the less favourable one and the result is the same.
8. Kit paper: its "largest payload 4.86 kg" is 4.855 kg by the independent check (4.851 kg with the record mass of the robot); the limit 4.8 kg does not change. The kit paper was not rewritten for this remark; it is recorded here.
9. Arm mass: the BOM carries none; the model value is used, as section 2 says. By the independent check the rated 180 Nm covers an arm of up to 8.76 kg (model 6.039 kg).
10. Countersunk head: a maker of such screws does not suggest countersunk heads for critical high strength joints (read by the independent check). The head form is fixed by the countersinks of MEC-004 rev K, which is not changed; the head row carries the 80 percent for that.

Limit of the calculation for a moment about a diagonal of the post section, in the wording for the reader (it takes up point 4 above and is printed in the same words in the other papers of the package):

Limit of the calculation of the fixing of the arm post MEC-003 at its lower end. The calculation covers the load case of the owner: both arms forward, 120 Nm at the joint, 180 Nm with the dynamic factor 1.5. In that direction the row "no opening" is 1.29 (least clamp force of the calculation 4092 N per screw, needed 3171 N); it must not be below 1. If the same 180 Nm act about a diagonal of the post section, that is a pull toward one corner of the post, each screw must clamp 4484 N and the row is 0.91 by the calculation and 1.13 by the independent check with its own settling value. What a value below 1 means: at 180 Nm, the load case with its dynamic factor, the calculation does not show that the corner of the post foot away from the pull stays pressed onto the plate; a gap may open there at the peak of the load. What it does not mean: it does not mean that a safety factor of 1.5 is not fully reached, because this row carries no safety factor of its own and the 1.5 in it is the dynamic factor inside the 180 Nm; and it does not mean that the joint was shown to open, because the two calculations lie on either side of 1 and differ only in the loss of preload by settling, which comes from a handbook table and a stiffness model and was not measured. Neither calculation shows that the joint stays closed about the diagonal at 180 Nm. Strength: for the load case of the owner the four strength rows keep the safety factor 1.5 (thread of the post 2.62 on the full circumference, screw 1.87, head 1.65, plate under the head 1.55). They were not calculated for the diagonal, so no number is given for that direction. Of the 18405 N per screw that these rows are rated for, 17162 N are the largest preload from tightening, which does not depend on the direction of the load; the other 1243 N are the share of the load. Pull 2 of the first-build check is made along that diagonal with the same 600 N at 300 mm above the plate (180 Nm), and the 0.05 mm feeler gauge is tried at the corner away from the pull. That pull finds a joint that is loose, that slips or that opens by a gap a gauge can find. It cannot show the clamp force: by the stiffness used in the calculation even a joint without clamp force gapes by only about 0.004 mm at its edge at 180 Nm. Friction: every clamp force number above rests on the assumed friction 0.08 to 0.12 with the thread locker (its maker states about 0.10 without a range); for the load case of the owner the row "no opening" holds up to 0.139. A table of a maker of fasteners, read by the independent check, puts zinc coatings without lubricant, and adhesive, in the friction class 0.14 to 0.24; in that whole range the row is below 1 by the calculation also for the load case of the owner (0.56 at 0.18). No document that was read covers zinc plated steel on bare aluminium with this thread locker. Calculation only: nothing was built, tightened or measured by the design team. Status of the joint: Awaiting physical validation.

What the independent check could not verify either; each is an assumption of this paper, with the row that turns and where:

| Assumption | Row that turns | Turns at (this paper) | Independent check |
|---|---|---|---|
| Head of the countersunk screw carries 80 percent of the breaking load of the thread (no open source found) | head row (1.65) | below a share of 0.725 | below 0.725 |
| Proof stress of the plate 240 MPa (6061-T6) or 255 MPa (6082-T6); the alloys are on record, the values are not | plate under the head (1.55) | below 232 MPa | below 232 MPa |
| The 24 mm of the tap of the maker are full thread (no depth tolerance and no run-out published) | the screw seats on its cone; engagement | if the full thread ends more than 2.15 mm short of 24 mm; the hand check of 22 mm finds it | two pitches of run-out (2.5 mm) would use up the least clearance |

## 12. Finish of the screw (purchase requirement)

Screw ISO 10642 M8 x 30, property class 10.9. Finish: a zinc flake coating is accepted; if the screw is electroplated (zinc plated), only with the statement of the supplier that hydrogen embrittlement relief was carried out for the lot. No supplier is chosen by this requirement. Neither finish removes the friction assumption: in the table read by the independent check zinc flake coatings stand in the same friction class as the other zinc coatings and adhesive (0.14 to 0.24, no lubricant).

Basis: the independent check read in a maker document (Wuerth, technical part, chapter 5, section 5.8) that electroplated steel parts of 1000 MPa tensile strength or more, or 320 HV or more, under tensile stress carry a risk of hydrogen induced brittle fracture, and that coatings which bring in no hydrogen (zinc flake) are preferred there; class 10.9 lies in that range. The author did not open that document. The first draft of this paper said "zinc plated" without this condition.

## 13. First-build check (the physical validation that the status waits for)

1. When: on the bench, in the guide step that fits the arm post to the adapter plate, with the four lower screws tightened to 17 Nm as specified, not sooner than 1 hour after tightening (ours; the data sheet of the locker gives 10 to 20 minutes to handling strength at 25 degrees C).
2. Marks: with a marker, one line across each of the four screw heads onto the plate (lower face), and one line across the joint between post foot and plate on two neighbouring faces of the post.
3. Hold: the plate clamped on the bench so that it cannot lift or turn, post upright, clamps close to the post foot, the four screw heads left visible from below (plate over the bench edge or on two blocks) (ours). Not on the standing robot.
4. Load: pull horizontally on the post 300 mm above the top face of the plate with 600 N (61 kg on a force gauge; or the plate clamped upright and 61 kg of known mass hung on the post at 300 mm from the plate). That is 180 Nm at the joint, the moment of the load case of the owner with its dynamic factor 1.5. Hold 60 seconds (ours). Pull 1: toward the front of the robot, the direction in which the arms reach. Pull 2: along a diagonal of the post section, toward one corner, same force and height.
5. While the load is held: a feeler gauge of 0.05 mm (ours) is tried between the end face of the post and the plate along the side away from the pull (in pull 2: at the corner away from the pull). It must not enter anywhere.
6. After each pull: the four marks on the screw heads are unmoved; the lines across the joint still meet (no slip, no turn); no crack or chip at the post end; the post does not rock by hand.
7. Pass: points 5 and 6 are met in both pulls. Record: date, torque wrench, force or mass used, result of each point.
8. Fail: any point not met. Then the hold comes back: the post is not used, the screws are not tightened again, and the result (which pull, where the gauge entered, which mark moved) goes to the design team.
9. Again: the four marks on the screw heads are looked at after the first 10 hours of use (ours) and at each service. A moved mark is a fail as in point 8.

What the check shows: the joint carries the load case without an opening that a gauge finds, without slip and without loosening. What it does not show: the preload or the friction. By the stiffness used in this paper a joint without clamp force gapes by about 0.004 mm at its edge at 180 Nm, which no feeler gauge finds. The friction assumption itself would be closed only by a trial of torque against preload on these parts; that needs an instrument beyond those named.

Numbers: 180 Nm is the rated moment of section 2; 600 N = 180 Nm / 300 mm; the height 300 mm, the feeler gauge 0.05 mm, the hold time, the waiting time and the 10 hours are ours.

## 14. Texts that other papers take from this calculation, and open points

The assembly guide, the purchase list, the drawing MEC-003 rev D, the open points register and the commissioning document take their texts on this fixing word for word from the record of this calculation: screws, torque, thread locker, end tap and order code, engagement, hand check, finish requirement, the first-build check with its limit, the status and the assumption.

The drawing prints these wordings without a register or decision number. Drawing MEC-003 rev D carries the note that the four screws at the lower end are ISO 10642 M8 x 30, property class 10.9, in place of the screw length M8 x 25 printed in the note of drawing MEC-004 rev K; the plate MEC-004 itself does not change.

Open points: (1) the friction assumption is not closed by the first-build check (see its limit); a trial of torque against preload would close it; for the system architect. (2) Thread locker at the upper end: closed by the ruling of the system architect, into the tapped hole of the post only (section 5). (3) Seat torque 5.17 Nm of OP-79 on the print: remark of the independent check, for the owner of OP-79. (4) Wall and gap of the boss and the full thread depth of the tap: a question to the maker of the profile.

Structural engineer of the design team, 26 December 2026.

## 15. Independent check

The calculation of this paper was checked by a second calculation of the design team, made with its own method first and then with the method of this paper coded again: the independent check is the paper Independent_check_of_the_calculations_issue6.md in this folder. Its verdict on this paper: confirmed with remarks. Section 11 says what this paper did with each remark. The numbers of the independent check that this paper quotes:

| Value of the independent check | Number |
|---|---|
| Rows compared when the method of this paper was coded again | 48 |
| Table cells compared | 198 |
| Largest difference, percent | 0.60 |
| Lower end: least clearance of the screw to the end of the tap, with the tolerances of screw, head, plate and countersink, mm | 2.15 |
| The same with the plate at 9.5 mm, mm | 1.85 |
| The same with the head height limits of the maker sheet, mm | 2.90 |
| Deepest screw in the post, mm | 21.85 |
| Upper end with an M8 x 30 (not used): least clearance to the end of the tap, mm | 1.7 |
| The same with the head sunk 0.5 mm into the print, mm | 1.2 |
| Upper end with the M8 x 25: least clearance, mm | 6.7 |
| Friction up to which the clamp force rows hold, own model of the independent check | 0.166 |
| Friction class of a table of a maker of fasteners for zinc coatings without lubricant, and adhesive | 0.14 to 0.24 |
| Friction range of a handbook table for steel on aluminium alloy, lubricated (joint materials, not a thread value) | 0.05 to 0.18 |
| Row "no opening" at friction 0.18, method of this paper | 0.56 |
| Head row at friction 0.05 | 1.18 |
| Plate row at friction 0.05 | 1.10 |
| Settling with the head term taken normal to the cone, micrometres | 9.24 |
| Row "no opening" with that settling | 1.13 |
| Settling with a rough sawn end face as well, micrometres | 10.24 |
| Row "no opening" with that settling | 1.00 |
| Table row "axial, Rz 40 to 160", micrometres | 10 |
| Loss of preload with that row, N | 4138 |
| Row "no opening" with that row | 1.03 |
| Clamp force per screw for no opening, moment about a diagonal of the section, N | 4483 |
| Row "no opening" about a diagonal, settling of this paper | 0.91 |
| Row "no opening" about a diagonal, own settling value of the independent check | 1.13 |
| Row "no opening" for the load case of the owner, own model of the independent check | 1.60 |
| Slip row, own model | 1.61 |
| Loss of preload at 8 micrometres, own model, N | 2322 |
| Thread row, full circumference, shear ratio 0.6 | 2.25 |
| Thread row, full circumference, shear ratio 0.577 | 2.16 |
| Share of the circumference at which the thread row fails, shear ratio 0.6 | 0.667 |
| Share of the circumference at which the thread row fails, shear ratio 0.577 | 0.694 |
| Thread row with the thin wall of the model, shear ratio 0.6 | 1.57 |
| Thread row with the thin wall of the model, shear ratio 0.577 | 1.51 |
| Slip row with the inputs of this paper: force per screw, N | 662.1 |
| Slip row with the inputs of this paper | 1.30 |
| Share of the head at which the head row turns | 0.725 |
| Proof stress of the plate at which the plate row turns, MPa | 232 |
| Arm mass that the rated 180 Nm cover, kg | 8.76 |
| Payload margin of B1 before the screws, kg | 0.056 |
| Payload margin of B1 with the Thor option kit before the screws, kg | 0.051 |
| Kit paper: largest payload, kg | 4.855 |
| The same with the record mass of the robot, kg | 4.851 |
| Upper end: seat limit of the register for the print (OP-79), MPa | 23.5 |
| Head friction on the print that is needed for 5.17 Nm to keep that limit | 0.18 |
| Seat pressure at 5.17 Nm with the friction of this paper, MPa | 38 |
| Torque that keeps the limit at the largest bound, Nm | 3.2 |

Neither calculation is a measurement: nothing was built, tightened or measured by the design team.
