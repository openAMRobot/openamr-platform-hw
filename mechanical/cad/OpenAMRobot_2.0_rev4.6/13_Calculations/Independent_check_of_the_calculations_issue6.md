> Paper of the design team for package rev 4.6 issue 6: independent check of the calculation MEC-003_arm_post_fixing_check_issue6.md in this folder.

RESULT: CONFIRMED WITH REMARKS. Every number of the calculation is reproduced. The sentence "passes every row" is right as arithmetic inside the stated assumptions of the calculation. The two clamp force rows (no opening, no slip) are a conditional yes: they hold only with a friction of 0.139 or less, and the only document that gives a value for this thread locker gives one number without a range and without surfaces. For a moment about a diagonal of the post section the row "no opening" is 0.91 by the calculation and 1.13 by the independent check, needed 1. Status of the joint: Awaiting physical validation. Nothing was built, tightened or measured.

# Independent check of the calculation of the arm post fixing, package rev 4.6 issue 6

## 1. What was checked

The calculation of the fixing of the arm post MEC-003 at its lower end (register OP-395): 4 countersunk screws ISO 10642 M8 x 30, class 10.9, tightened to 17 Nm with the thread locker LOXEAL 55-03, from below through the aluminium adapter plate MEC-004 (10 mm, countersink 90 degrees with diameter 17.5 mm, hole 9.0 mm) into the M8 end taps of the aluminium profile of the post (option of the maker of the profile, depth 24 mm). Load case of the owner: both arms forward, 120 Nm at the joint, 180 Nm with the dynamic factor 1.5.

Also checked on request of the system architect: the upper end of the post, where the printed camera yoke ARM-011-1 sits on the same kind of end taps, and the limit sentence of the calculation about a moment about a diagonal of the post section.

## 2. How it was checked

1. Inputs against the sources that the independent check could open itself (section 6 names those that it could not open).
2. The method of the calculation coded again from the text of the paper. The script of the structural engineer was not run. Result: 48 rows compared, largest difference 0.60 percent (slip row); none of the 198 cells of the four tables of the paper differs.
3. An own model, written before the results of the calculation were read. It differs from the calculation in three choices:
   - Stiffness of the screw. The calculation takes the engaged zone of the thread as 0.33 d on the root area (handbook ECSS-E-HB-32-23A, table 7-1, threaded hole) and no term for the tapped aluminium: 1.469e-6 mm/N. The check takes 0.5 d on the root area plus 0.33 d in aluminium on the nominal area: 2.509e-6 mm/N. A softer screw loses less preload for the same settling amount, so the check has its own settling value: 2322 N against 3310 N for the same 8 micrometres.
   - Largest screw load. The calculation adds its force ratio 0.392 times 3171 N; the check adds 0.272 times 1800 N.
   - Thread of the post. The calculation takes the shear ratio 0.7 of the handbook (table 7-4) on 16.72 mm of thread (shortest screw); the check takes tensile strength divided by root 3 on 18.14 mm (nominal screw).
   In the first two the calculation is on the safe side of the check. In the third the check is the lower one (2.45 against 2.62); both keep 1.5. They are choices of method; none is an error of arithmetic.
4. Geometry measured on the CAD model of the robot: thickness, hole and countersink of the plate MEC-004 and of the yoke ARM-011-1 at the four screw places, length of the post, core holes of the profile.
5. The limit sentence about the diagonal was read number by number against the record of the check, and the gap of a joint without clamp force was computed by the check itself.

The check was made on the first issue of the calculation. The structural engineer then revised the paper with the remarks of section 5. The numbers of the rows of section 3 were looked up again in the revised numbers and stand unchanged. Where section 5 says "revised calculation", the check read that passage in the revised paper.

## 3. The rows, calculation against check

| Row | Needed | Calculation | Independent check, own model |
|---|---|---|---|
| Largest preload at 17 Nm (friction 0.08, tool +5 percent) | | 17162 N | 17162 N |
| Least preload after tightening (friction 0.12, tool -5 percent) | | 7402 N | 7402 N |
| Loss of preload by settling (8 micrometres) | | 3310 N | 2322 N |
| Least preload in service | | 4092 N | 5080 N |
| Largest screw load | | 18405 N | 17651 N |
| Thread of the post, full circumference | 1.5 | 2.62 | 2.45 |
| Screw (yield) | 1.5 | 1.87 | 1.95 |
| Head of the screw | 1.5 | 1.65 | 1.73 |
| Plate under the head, 6061-T6 | 1.5 | 1.55 | 1.62 |
| Plate under the head, 6082-T6 | 1.5 | 1.65 | 1.72 |
| Preload after settling against the 1.8 kN per screw of the owner | 1.5 | 2.27 | 2.82 |
| No opening at 180 Nm, load case of the owner (need 3171 N per screw) | 1 | 1.29 | 1.60 |
| No slip, with the side load added by the structural engineer | 1 | 1.29 | 1.61 |
| No opening at 180 Nm about a diagonal of the section (need 4483 N per screw) | 1 | 0.91 | 1.13 |

With the method of the calculation coded again the check gets the values of the column "Calculation" in every row; the slip row comes to 1.30 (shear per screw 662.1 N against 664.3 N, 0.3 percent).

Further numbers of the check:
- Engagement of the thread, asked at least 16 mm: 19.79 mm of screw in the tap, 19.07 mm in the least case; thread counted as carrying 17.72 mm (17.42 mm with the plate 0.2 mm thicker and the countersink 0.2 mm smaller).
- Class of the screw: 10.9 is needed. With class 8.8 the head row would be 1.27 (1.33 by the check).
- No opening at the static 120 Nm, load case of the owner: 1.94 by the calculation.
- The row "no opening" carries no safety factor of its own; the 1.5 in it is the dynamic factor. With a further 1.5 on top it would be 0.86 (1.07 by the check).
- Arm mass: the parts list carries no arm masses, the calculation uses the model volume times 2.70 and says so. The rated 180 Nm cover an arm of up to 8.76 kg.

## 4. The moment about a diagonal

The rows of the calculation hold for a moment about a centre line of the post section (arms forward, the load case of the owner). If the same 180 Nm act about a diagonal, that is a pull toward one corner of the post, the corner fibre lies 42.43 mm from the centre in place of 30 mm, and each screw must clamp 4483 N (the calculation prints 4484 N; the two readings of the section values of the maker differ by 0.02 percent). The row "no opening" is then 0.91 by the calculation and 1.13 by the check with its own settling value.

The check agrees with the limit sentence of the calculation on what this means:
- A value below 1 means that the calculation does not show that the corner of the post foot away from the pull stays pressed onto the plate at the peak of the load. It is not shown that a gap opens.
- It does not mean that a safety factor of 1.5 is missed: the row has none of its own.
- The two values differ only in the loss of preload by settling. Both use the same least preload after tightening (7402 N) and the same 8 micrometres from the handbook table; they differ in the stiffness model that turns 8 micrometres into a force. Neither was measured.
- The 1.13 of the check has little room: it is 1.0 at a settling amount of 10 micrometres. It must not be read as "the independent check shows that the joint stays closed".
- The pull toward a corner in the first-build check cannot show the clamp force. By the check's own computation a joint without any clamp force, screws snug without play, gapes at 180 Nm by 0.003 to 0.016 mm (stiffness of the calculation and of the check, screw alone and screw with seat, two positions of the pivot, both directions of the moment). The calculation gives about 0.004 mm, which the check reproduces (0.0035 mm: screw alone, moment about a centre line). The feeler gauge of the first-build check is 0.05 mm. The pull finds a screw with play, slip and a crack; it does not find a low preload.

All 31 numbers of the limit sentence agree with the record of the check or with its arithmetic. Its sentence on the friction class was reworded by the structural engineer as the check had proposed; the check read the reworded sentence. For the diagonal this paper gives only the row "no opening"; that is the row the calculation and its limit sentence carry.

## 5. Remarks of the independent check

**Friction.** The answer "does not open, does not slip" turns at a friction of 0.139 (0.166 by the check); the margin 1.5 on the 1.8 kN of the owner turns at 0.151 (0.183). The band 0.08 to 0.12 of the calculation is one number of one data sheet, that of the maker of the thread locker ("about 0,10", no range, no surfaces named), with 20 percent to each side. Two documents put this pairing higher or wider. A table of a maker of fasteners (Wuerth, technical part, chapter 6, table 3, friction classes in accordance with VDI 2230) puts zinc coatings without lubricant, and adhesive, in the friction class 0.14 to 0.24. The handbook (table C-2, static friction of joint materials, not a thread value) gives steel on aluminium alloy 0.1 to 0.28 dry and 0.05 to 0.18 lubricated. At a friction of 0.18 the row "no opening" is 0.56 by the calculation and 0.87 by the check; in the whole class 0.14 to 0.24 it is below 1 by the calculation, and from 0.166 on by the check. At the low end, 0.05, the head row would be 1.18 and the plate row 1.10. Precision on the table: its cell lists zinc coatings and adhesive side by side, lubrication "none"; it does not name the pair "zinc coating with adhesive", and it is a class of a table, not a value for the screws that will be bought. No document that the check could open covers zinc plated steel on bare aluminium, in the thread and on the cone, with this thread locker. The two clamp force rows therefore rest on an assumed friction that no opened document covers for this pairing. The first-build check does not measure it; only a trial of torque against preload on these parts would.

**Embedding (settling).** The calculation takes 8 micrometres from the handbook table for flat seats. The handbook says in its section on embedding that conical mating surfaces relax far more along the screw axis. With the head term taken normal to the 90 degree cone the settling amount is 9.24 micrometres and the row "no opening" 1.13 (1.49 by the check). With a sawn end face of the post in the roughest row of the table as well: 10.24 micrometres and 1.00 by the method of the calculation. The row falls to 1 at 10.2 micrometres by the calculation (14.6 by the check). The roughness of the cut face of the profile is not published.

**Tool accuracy and torque.** The calculation takes the torque wrench at plus or minus 5 percent; that is an input and was not checked against a tool. The row "no opening" falls to 1 if the wrench gives 16.8 percent less than set (29.5 percent by the check). The maker of the profile prints no torque for a cap screw in the end tap; 17 Nm is below his 24 Nm for his own thread forming screw in the same pilot hole.

**Clearance to the bottom of the tap, lower end.** The first issue of the calculation printed 2.45 mm with the longest screw and the least head only. With the tolerance of the plate thickness (9.8 mm) and of the countersink (diameter 17.7 mm) the deepest screw stands 21.85 mm in the post and the clearance is 2.15 mm (1.85 mm with a plate of 9.5 mm; 4.21 mm nominal). The screw does not bottom out if the 24 mm of the maker are full thread. The maker prints no tolerance of the depth and does not say whether the 24 mm include the run-out of the tap; two pitches of run-out (2.5 mm) would use up the least clearance. The revised calculation takes over the 2.15 mm and keeps the hand check "the screw must enter 22 mm" for the lower end; that is 0.15 mm more than the deepest screw. The check had proposed 23 mm.

**Upper end with the printed yoke.** Under the heads the yoke ARM-011-1 is 10.00 mm thick at the four screw places, with the same countersink as the plate (measured on the model). The "10.21 mm" of the first issue is the distance from the top of the screw head to the top of the post, not the thickness of the print. With an M8 x 30 at this end the clearance to the bottom of the tap would be 4.21 mm nominal, 1.70 mm at the worst tolerance (general tolerance of the printed parts ISO 2768-c: thickness 9.5 mm, countersink 18.0 mm) and 1.20 mm with the head sunk 0.5 mm into the print. It would not bottom out in 24 mm of full thread, but the margin is smaller than at the lower end and the print can only make it smaller in service. With the M8 x 25 used until issue 5 the clearance is 6.70 mm at the worst tolerance, with at least 13.62 mm of screw in the tap.
Seat of the countersunk head in the print (register OP-79: limit 23.5 MPa on 137.4 mm2, which with a nut factor of 0.2 gives 5.17 Nm and 3231 N). With the friction of the calculation the same torque gives up to 5219 N, that is 38.0 MPa or 162 percent of the limit, if the thread locker reaches the cone. The limit is kept at 5.17 Nm only if the friction of the head on the print is 0.18 or more; the torque that keeps the limit at the largest bound of the preload is 3.2 Nm. So a countersunk head is sound on the print as a seat that is run down (the rule of OP-79), not as a joint tightened to a torque. The revised calculation keeps the upper end as in issue 5: 4 x M8 x 25, run down to the seat by the rule of OP-79, no torque joint; the M8 x 30 is not used there. That agrees with the numbers of the check.
Thread locker at the upper end: the data sheets of two makers of thread lockers warn against use on thermoplastics (stress cracking). The screw passes through the printed hole, so a locker put on the screw wets the print. If a locker is used there, it goes into the tapped hole of the post.

**Finish of the screw.** A zinc plated screw of class 10.9 (1040 MPa, 320 to 380 HV) lies in the range for which the document of the maker of fasteners warns of hydrogen induced brittle fracture of galvanically coated parts (from 1000 MPa or 320 HV). The finish should be named as a zinc flake coating (ISO 10683), or electroplated zinc only with a written statement of the supplier on hydrogen embrittlement relief. Neither finish removes the friction assumption. A maker of such screws (Unbrako, engineering guide) does not suggest countersunk head screws for critical high strength use.

**Thread of the post.** The shear ratio 0.7 is the handbook value. With 0.6 or 0.577 the row is 2.25 or 2.16. The boss of the profile is open toward the centre chamber, and the maker dimensions neither its wall nor its gap: the row keeps 1.5 as long as at least 0.572 of the circumference carries (0.667 or 0.694 with the lower shear ratios). With the thin wall of the boss as modelled, which is not a maker value and lies outside the range of its formula, the row is 1.83, and 1.57 or 1.51 with the lower shear ratios.

**Wording.** Two small points of the first issue: the 10.21 mm named above, and the slip row (1.30 by the check against 1.29).

## 6. What the independent check did not check

- The pages of the maker of the profile were not opened by the check; the section values, the tap depth of 24 mm and the option were taken from the facts sheet of the design team.
- The 80 percent that the calculation takes for the capacity of the countersunk head: no open source was found (ISO 10642 not open). The head row falls below 1.5 if the share is below 0.725.
- ISO 4042, ISO 10683, EN 485-2, ISO 965 and VDI 2230 were not open and were not read. The thread limits and the proof stress of the plate (240 MPa for 6061-T6; the plate row falls below 1.5 under 232 MPa) agree with the memory of the checker only. The terms of the check's own stiffness model follow VDI 2230 as the checker knows it.
- Reach of the arm, position of the shoulder and the moment of the smaller parts were taken from the inputs of the calculation; only the distance of the centre of gravity was cross-checked.
- Friction and settling were not measured by anyone. Roughness of the cut face, wall and gap of the boss, depth tolerance and run-out of the tap are not published by the maker.
- The first-build check (arrangement on the bench, size of the gauge, hold time) was read, not checked.
- The row "no slip" for a load along a diagonal was not computed.
- The script of the structural engineer was not run and not read line by line; the numbers were rebuilt from the text of the paper. The revised paper was not read again line by line; the check read the revised numbers of the rows, the limit sentence and the passages named in section 5.
- Nothing was built, tightened or measured by the design team or by the independent check.

## 7. Result

CONFIRMED WITH REMARKS. The numbers of the calculation are right. The four strength rows (thread of the post, screw, head, plate under the head) keep the required 1.5 in the load case of the owner by the calculation and by the own model of the check. The rows "no opening" and "no slip" hold on the assumed friction of 0.08 to 0.12 and turn at 0.139; no document that the check could open covers that friction for these surfaces. About a diagonal of the post section the row "no opening" is 0.91 by the calculation and 1.13 by the check, and neither value rests on a measurement. Calculation only: nothing was built, tightened or measured. Status of the joint: Awaiting physical validation.
