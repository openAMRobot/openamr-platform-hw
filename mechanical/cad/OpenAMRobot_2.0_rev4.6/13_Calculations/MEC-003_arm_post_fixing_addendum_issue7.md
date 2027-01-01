# Arm post fixing MEC-003, lift top joint MEC-004, payload limits and screw seats on ELP-R: calculation addendum of package rev 4.6 issue 7

Status: first static calculation, not validated. Awaiting physical validation. No test and no measurement was made. Interim release. The joint of the top plate MEC-004 to the lift is PRELIMINARY until the maker of the lift has answered the questions of section 3.

Signed: STRUCTURAL ENGINEER, 28 Dec 2026.

Independent check: the calculations of sections 0 to 6 were checked with a separate script and confirmed (file Independent_check_of_the_calculations_issue7.md in this folder). Its remarks are worked in here, and the checker has read the reworked wording. After that reading the masses of section 4 were calculated again for the changed CAN board places and the changed antenna bracket; no payload limit moved. The checker has checked these new mass figures and confirmed them. After that the limit with the Thor option kit was set to 4.6 kg (section 4); the checker has confirmed the limit of 4.6 kg and its tipping figures.

This addendum adds to the calculation of package rev 4.6 issue 6 (file MEC-003_arm_post_fixing_check_issue6.md in this folder). It changes no number of that calculation. It answers the open register entry OP-495 (friction under the screw head with the thread locker, load about a diagonal of the post), gives the joint of the top plate MEC-004 to the lift with six screws, gives the masses and payload limits of issue 7, and repeats the check of the screw seats on the printed control cartridge ELP-R with its larger holes.

Names used here: A1 and B1 are the two configurations of the robot. The Thor option kit is an option for B1. MEC-003 is the arm post, MEC-004 the top plate on the lift. ELP-R is the printed control cartridge, MEC-024-A the printed lift box A, CBC-01 the printed carrier of one CAN board. ABB-01 is the antenna bracket of the kit; it takes the place of an earlier bracket. C25 (computer to controller) and C27 and C49 (computer to the two cameras) are cables that leave in issue 7; C40 is the USB cable from the computer to the hub.

## 0. Verdict for the arm post fixing MEC-003

Joint: 4 x ISO 10642 M8 x 30, class 10.9, tightened to 17 Nm (tool spread +/-5 %) with LOXEAL 55-03, through the plate MEC-004 (10 mm aluminium) into the end taps M8 of the post MEC-003 (MISUMI HFSB6-6060, tap depth 24 mm). Load: 180 Nm at the foot of the post.

Friction of the verdict: 0.10. Source: maker data sheet of LOXEAL 55-03, ST5503e/10 of 08/23, page 1, "Friction coefficient: about 0,10" (read on 28 Dec 2026). The sheet gives no range, no surface pair and no test standard.

| Row at 17 Nm and friction 0.10 | Load forward | Load about a diagonal | Needed |
|---|---|---|---|
| Joint stays closed (clamp force left after settling, 5413 N, over the force needed) | 1.71 | 1.21 | 1.0 |
| Thread in the post (48255 N) | 3.11 | 3.01 | 1.5 |
| Screw (34404 N) | 2.22 | 2.15 | 1.5 |
| Countersunk head (30451 N, 80 % of the screw) | 1.96 | 1.90 | 1.5 |
| Plate under the head, 6061-T6 (240 MPa on 118.8 mm2) | 1.84 | 1.78 | 1.5 |
| Plate under the head, 6082-T6 (255 MPa) | 1.95 | 1.89 | 1.5 |

The row "joint stays closed" is taken with the tool at -5 % (least preload), the strength rows with the tool at +5 % (largest preload, 14276 N). Force needed for no opening: 3171 N forward, 4484 N about a diagonal (1.414 times). Torque window at friction 0.10 in which the row "joint stays closed" is at least 1.0 and every strength row is at least 1.5, in both load directions: 15.2 to 20.5 Nm.

Result: 17 Nm with LOXEAL 55-03 holds for 180 Nm in both load directions. No usage limit is needed. The note on drawing MEC-003 stays as it is and the drawing keeps its revision letter.

Limit of the verdict: the row "joint stays closed" reaches 1.0 at a friction of 0.139 for the load forward and at 0.113 for the load about a diagonal. 0.113 is about 13 % above the value that the maker prints as "about 0,10". The verdict therefore rests on the maker value; a measured friction of the real pair of surfaces is not on record.

## 1. Sensitivity, not the verdict

Bounds of the friction where no maker value would be used: 0.08 and 0.16.

| Row at 17 Nm, forward / diagonal | Friction 0.08 (strength rows, tool +5 %) | Friction 0.16 (row "joint stays closed", tool -5 %) | Needed |
|---|---|---|---|
| Joint stays closed | | 0.75 / 0.53 (not met) | 1.0 |
| Thread in the post | 2.62 / 2.55 | | 1.5 |
| Screw | 1.87 / 1.82 | | 1.5 |
| Countersunk head | 1.65 / 1.61 | | 1.5 |
| Plate under the head, 6061-T6 | 1.55 / 1.51 | | 1.5 |
| Plate under the head, 6082-T6 | 1.65 / 1.60 | | 1.5 |

At friction 0.16 the joint would need 19.4 Nm (forward) and 23.3 Nm (diagonal) to stay closed, while the strength rows allow at most 17.6 Nm (forward) and 17.1 Nm (diagonal) at friction 0.08. No single torque covers both bounds at 180 Nm.

## 2. Fallback with the bounds (record of issue 7, not applied)

Usage limit at 17 Nm in place of 180 Nm: 134.6 Nm for a load fore-aft plus sideways (89.7 Nm static), 95.2 Nm for a load about a diagonal (63.4 Nm static); this is 0.75 of 180 Nm for the first case. In the gripper at 0.8 m reach this is 3.0 kg (fore-aft) and 1.3 kg (diagonal) per gripper (computed 3.072 kg and 1.397 kg, rounded down). Strength rows at the limit (needed 1.5): thread 2.67, screw 1.90, head 1.68, plate 1.58 (6061-T6) and 1.67 (6082-T6). A torque of 17.80 Nm would give the best limit of 149.7 Nm; 18 Nm gives 121.0 Nm. The fallback would change the note on drawing MEC-003. It is not applied.

Decision of the owner of the design, 29 December 2026: the maker gives the friction value of LOXEAL 55-03 (about 0.10), so the bounds of section 1 do not apply. The result of section 0 stands: 17 Nm and no usage limit. The first-assembly check X16 stays. The figures of this section are kept as a record only.

## 3. Joint of the top plate MEC-004 to the lift, six screws

Screws: 6 x DIN 7500 form M (countersunk, thread forming) M8 x 35, through the 10 mm plate MEC-004 rev L into the six screw channels at the top end of the moving profile of the lift (DOLD Hexalift). The design had four screws until issue 6; MEC-004 rev L has two more countersunk holes.

| Quantity | Value |
|---|---|
| Depth of the screw in the channel, M8 x 35 | 25.10 to 25.75 mm nominal, 24.30 mm least (needed 20 mm); the forming end is inside this length and its length is not on record |
| Depth with M8 x 30 (not chosen) | 20.10 to 20.75 mm nominal; 19.40 mm least, which is below the 20 mm (2.5 x d) of the lift data sheet |
| Head top against the upper face of the plate | 0.10 to 0.75 mm below |
| Tightening torque | open, to confirm by DOLD; no value is set here |

Load of the most loaded screw from the load alone (no preload counted), six screws against four:

| Case | Method | Six screws | Four screws | Ratio |
|---|---|---|---|---|
| Arms forward (pitch 264.5 Nm) | tilt about the edge | 448 N | 648 N | 0.69 |
| Arms forward (pitch 264.5 Nm) | linear screw pattern | 482 N | 668 N | 0.72 |
| Arms to one side (roll 180.1 Nm with pitch 84.5 Nm) | tilt about the edge | 1577 N | 2099 N | 0.75 |
| Arms to one side (roll 180.1 Nm with pitch 84.5 Nm) | linear screw pattern | 2405 N | 2465 N | 0.98 |

The gain of six screws is certain with the arms forward and uncertain with the arms to one side (0.75 or 0.98 by the method). With the arms to one side the post, which stands in front of the lift centre, adds the pitch moment of 84.5 Nm to the roll moment; both are in the screw loads of the table. Moments at the joint against the data sheet of the lift, each moment alone: arms forward, pitch 264.5 Nm (0.22 of 1200 Nm static, 0.53 of 500 Nm dynamic); arms to one side, roll 180.1 Nm (0.40 of 450 Nm static, 0.80 of 225 Nm dynamic). With the other reading of "lengthwise" the pitch row is 0.59 static and 1.18 dynamic. Pressure on the plate under the head of the most loaded screw, from the load alone: 23.7 MPa with 2405 N (linear screw pattern), 15.5 MPa with 1577 N (tilt about the edge); the plate has 240 MPa (6061-T6).

Questions to DOLD (all open; the joint is PRELIMINARY until they are answered):

1. Tightening torque of DIN 7500 form M M8 screws in the screw channels of the moving profile.
2. May all six channels be used, where the data sheet lists 4 x M8 on the inner profile?
3. Is each of the six channels free to a depth of at least 27 mm from the top end?
4. Pull-out strength of a DIN 7500 M8 thread formed in a channel, or the allowed tension per screw (calculated: 2405 N on the most loaded screw from the load alone).
5. Does "thread depth at least 2.5 x d" (20 mm) mean full thread, or the depth of the screw with its forming end?
6. Which bending direction is "lengthwise" (1200 Nm static, 500 Nm dynamic) and which "lateral" (450 Nm static, 225 Nm dynamic), and what does the dynamic value mean?

To measure on the delivered screws before the first assembly: head height, head diameter, overall length and length of the forming end.

## 4. Masses and payload limits of issue 7

Rule (unchanged from issue 6): limit = rating of the motor wheel pair, less the robot without payload, less the added mass, less 0.005 kg held back, rounded down to 0.1 kg, at most the rated payload of 8.2 kg; the castors are counted as carrying nothing. The limit is the payload of the two arms together.

| Mass row of issue 7 | kg |
|---|---|
| Arm post screws of issue 6 (4 x M8 x 30 for M8 x 25) | +0.0080 |
| MEC-004 rev L, two countersunk holes | -0.0053 |
| Six DIN 7500 M8 x 35 for four M8 x 30 | +0.0317 |
| ELP-R rev 10 against rev 9: twelve bosses and a closed front corner, less two old bosses and the opened holes | +0.0045 |
| MEC-024-A rev T, four bosses | +0.0008 |
| Four carriers CBC-01 rev A | +0.0135 |
| Small fasteners of the four CAN board places and sixteen inserts | +0.0625 |
| Four new CAN boards for four old boards | 0 (assumed equal; no mass of either on record; a heavier new board lowers the room) |
| Cable C40 in one piece for the present lead | not counted (no mass of either on record) |
| Dust cover and warning label of the charge inlet (in the model since issue 6) | not counted (no mass on record) |
| Cables C25, C27, C49 leave | 0 (no mass on record; no relief counted) |
| Sum, configurations A1 and B1 | +0.1157 |
| Thor option kit: bracket ABB-01 rev A (0.1197 kg) for the earlier bracket (0.109 kg) | +0.0107 |
| Thor option kit: longer antenna cables (route at least 470 mm, 200 mm in the allowance of issue 6) | not counted (no mass on record) |

| Configuration | Robot without payload, issue 6 / issue 7 | Payload limit, issue 6 | Payload limit, issue 7 | Pair load at the limit | Room before the limit drops one step |
|---|---|---|---|---|---|
| A1 | 111.29 / 111.41 kg | 8.2 kg | 8.2 kg | 119.61 kg | 0.389 kg |
| B1 | 113.64 / 113.76 kg | 6.3 kg | 6.2 kg | 119.96 kg | 0.039 kg |
| B1 with the Thor option kit (kit 1.504 / 1.515 kg) | 115.14 / 115.27 kg | 4.8 kg | 4.6 kg | 119.87 kg | 0.125 kg |

The paper Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md adds the unrounded rows of the budget and prints 111.40 kg and 119.60 kg for A1 in place of 111.41 kg and 119.61 kg; the difference is rounding only. For B1 with the Thor option kit the independent check also names a pair load of 119.88 kg from the facts file of the kit in place of 119.87 kg; this difference is rounding only as well.

The limits of issue 7 are 8.2 kg (A1), 6.2 kg (B1) and 4.6 kg (B1 with the Thor option kit). The rule of the mass budget alone would give 4.7 kg with the kit; the limit is set one step lower, because the dust cover of the charge inlet is not in the budget and would leave no room in the less favourable case. The limits are figures of the mass budget, of which 47.98 kg (A1) and 48.98 kg (B1) are assumed rows, and they are set again when the first complete robot of a configuration is weighed (register entry OP-334). The limit with the kit is confirmed only by weighing with the kit fitted, before it is used. The mass rows of configurations A1 and B1 were compared with the assembled model of issue 7: the changed parts agree within 0.0002 kg, no changed part is missing in the table, and the limits stand. The kit bracket ABB-01 is not in that model because the kit is on hold; its mass is the volume of the single part. The room in B1 is small: 0.039 kg more mass lowers the limit of B1 to 6.1 kg, 0.125 kg more lowers the limit with the kit to 4.5 kg. These rooms are those of the rows in the table; with the masses read from the assembled model they are 0.039 kg and 0.124 kg.

State of package rev 4.6 issue 8 (30 December 2026): the masses and limits of this section are those of issue 7. With the mass changes of issue 8 the limits are 8.2 kg (A1), 5.8 kg (B1) and 4.3 kg (B1 with the Thor option kit); the limit of B1 stands in Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 3. The limits of issue 8 are the ones to use.

Four items have no mass on record: the CAN boards, the cable C40, the longer antenna cables of the kit, and the dust cover of the charge inlet with its warning label. They can use up the room of 0.039 kg (B1) and of 0.125 kg (B1 with the kit). No mass is counted for them in the table. Whether the cover and the label belong to the electrical allowance of 4.0 kg is to be confirmed by the electrical lead. With an assumed 0.0086 kg for the cover the room is 0.030 kg (B1) and 0.116 kg (B1 with the kit). **6.2 kg and 4.6 kg are therefore to be confirmed by weighing the built robot.** With less favourable assumptions for the small parts and screws that are counted, the room falls to 0.023 kg and 0.109 kg, and with the assumed cover as well to 0.015 kg and 0.100 kg; the two limits still hold in that case.

Static tipping margins of B1 at the limits (method, poses and support rectangle of issue 6):

| Pose | Without kit, issue 6 | Without kit, issue 7 | With kit, issue 6 | With kit, issue 7 |
|---|---|---|---|---|
| Lift in, arms hanging | 214.5 mm | 214.5 mm | 214.4 mm | 214.8 mm |
| Arms forward, lift in and lift out | 195.1 mm | 195.7 mm | 206.4 mm | 207.7 mm |
| Lift out, right arm stretched to the right | 192.1 mm | 192.3 mm | 194.6 mm | 195.5 mm |

The smallest tipping angle is 22.0 degrees in issue 6 and 22.1 degrees in issue 7. No margin falls.

## 5. Rating of the motor wheel pair

The motor wheel pair is rated 120 kg per pair, confirmed in writing by the maker ZLTECH on 24 November 2026 (e-mail of a sales engineer to the owner of the design). The maker drawing V1.00 of 9 October 2026 prints another value, which the maker names an error. The payload limits are computed with 120 kg per pair and with the castors counted as carrying nothing.

State of 30 December 2026: the text of issue 7 on a lower rating is left out, because the maker has answered the question. The hold point of guide step 35 stays, word for word: no weight is added before the answer of the electrical lead on the rating of the hub motor pair is on record.

## 6. Screw seats on the printed control cartridge ELP-R rev 10

ELP-R rev 10 has larger screw holes than rev 9: four of dia 4.0 mm (rev 9: 3.8) for the M3 screws of the converter RSD-60G-5 and two of dia 5.7 mm (rev 9: 5.6) for the thumb screws M4, each +/-0.2 mm. The seat check of issue 6 was repeated with these holes. The twelve bosses for the CAN board carriers and the closed front corner of rev 10 do not touch the seats. The allowed pressure on the print, 23.5 MPa, is an assumption (half of the yield value on record).

| Quantity | M3 screws of the converter | Thumb screws M4 |
|---|---|---|
| Seat area under the head, nominal hole (rev 9) | 12.95 mm2 (14.18) | 53.02 mm2 (53.91) |
| Load taken | 18.5 N, the clamp force the joint needs | hand torque 0.5 Nm, assumed |
| Largest pressure in the worst case counted (allowed 23.5 MPa) | 2.42 MPa | 15.8 MPa |

Worst case counted: largest hole, no support by the arc above the hole, and for M3 the smallest head assumed (dia 5.4 mm).

Result: acceptable as it is, also with the larger holes. This is a calculation; the status is Awaiting physical validation.

- M3: no torque value is given to this joint. If one is ever stated, it is at most 0.1 Nm above the prevailing torque of the nut.
- M3, cover of the hole: with the head of dia 5.7 mm the head covers the largest hole (dia 4.2 mm) on all sides. With a head of dia 5.4 mm and a thin thread (outer diameter 2.874 mm, from memory, no standard opened) up to 0.06 mm of the hole can stay open on one side when the screw sits fully to the other side. The strength result does not change.
- M4: the screw that is bought needs a head or collar of dia 8.3 mm or more, or dia 8.8 mm if the arc above the hole does not carry. The head in the model is dia 10 mm.

To check on the trial print and at the first fitting: the seat faces are closed all round and the arcs above the holes are sound; the holes are within dia 3.8 to 4.2 mm and dia 5.5 to 5.9 mm; the converter cannot be moved on the cartridge by hand; the delivered M3 heads are dia 5.4 mm or more and cover their holes; the thumb screws have the head diameter named above. After the first warm run: the two thumb screw seats and one M3 seat show no ring imprint and no crack along a layer line, and the converter is not loose. The print facts used are those of rev 9.

## 7. Not verified

- Friction under the head and in the thread with LOXEAL 55-03 on the real surfaces: maker value only.
- Tightening torque, usable channels, free depth and thread strength of the lift top joint: questions to DOLD, open.
- Every mass of section 4; nothing was weighed. The added parts are model volumes and computed fastener masses, compared for A1 and B1 with the assembled model of issue 7 (volumes and counts, not materials); the kit bracket ABB-01 is not in that model. Of the robot, 47.98 kg (A1) and 48.98 kg (B1) are assumed values, and of the kit 0.74 kg. The CAN boards, C40, the longer antenna cables and the dust cover and warning label of the charge inlet have no mass on record.
- Pair rating of the motor wheels: section 5.
- ELP-R: allowed pressure on the print, head diameter of the delivered screws, and the seats of a printed part: nothing was printed.
