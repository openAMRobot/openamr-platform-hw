# Arm motion clearance with the Thor option kit fitted, record of issue 8

RESULT FIRST: THERE IS CONTACT, ALSO INSIDE THE JOINT LIMITS OF THIS ISSUE. With the Thor option kit fitted, the gripper of the right arm touches the rear I/O panel RIO-01 of the kit in the model at joint 2 = 1 and 2 deg, when joint 1 swings the arm to the rear.
With the lift in, the contact is at joint 1 = -46 to -32 deg (joint 2 = 1) and -46 to -34 deg (joint 2 = 2). At joint 2 = 3 deg the least distance is 2.336 mm. With the lift out by 50 and 100 mm the arm touches the panel too.

The joint limits of this issue (joint 2 from 1 to 167 deg, joint 1 from -80 to 188 deg) were found on the robot WITHOUT the kit. They do not keep the arm away from the kit. The kit stays on HOLD, a proposal; entry OP-497 of the open points register stays open. This record sets no limit and releases nothing. The limits release no arm of a robot with the kit fitted.

The left arm does not touch the kit at any pose looked at.

Nothing was built or measured on a robot: every number here is a distance between bodies of the model.

Picture: Thor_option_kit_arm_motion_check.png, delivered beside this text: boxes of the bodies, lift in, right arm hanging (blue) and in a contact pose inside the limits (red, joint 1 = -32 deg, joint 2 = 1 deg), kit orange, the four new feedthroughs dark, lift column grey.

## 1. What is new and what comes from the record of issue 7

| Bodies | State in issue 8 | Where the numbers come from |
|---|---|---|
| Four feedthroughs in the panel: Cliff CP30211M3 (two), CP30225SM3, CP30233M3 | new: bodies of the maker in place of the assumed envelopes | measured for this record, section 3 |
| Rear I/O panel RIO-01 | the same file as in issue 7 | measured again inside the limits, section 3: issue 7 had measured joint 2 at 0 and at 5 deg and nothing between |
| The other 31 kit bodies: bracket ABB-01, jacks, antennas, LFS-01-C, blanking plates, screws, washers, nuts | the same files as in issue 7 | record of issue 7, sections 4 and 5; blanking plates and M3 screws of the panel also in section 3 |
| Arms: 524 bodies | 522 are the same files; the two wrist cameras are new, each inside the box of the old one | identity check of 30 December 2026: the new cameras change no contact result of issue 7 on the kit and on the lift column, and no least distance at the bracket, the jacks and the antennas |
| Lift column: 7 bodies | the same files | record of issue 7, section 4 |

Model: configuration B1 of the full model of this issue (model data of 2026-12-30 21:41:54) with the kit bodies of 2026-12-30 06:44:36.

## 2. How it was measured

- Joint limits of this issue: joint 2 from 1 to 167 deg (0 = arm hanging, positive outwards), joint 1 from -80 to 188 deg (0 = arm hanging, positive to the front and up). Joint ranges on record from the arm maker: joint 1 from -80 to 200 deg, joint 2 from -10 to 190 deg.
- Each arm body is turned as a solid about the axes of joint 1 (parallel to Z, X 270, Y 990) and joint 2 (parallel to X, Y 990, Z +/-152.5).
- Step 1, boxes of the bodies: every whole degree of both joints inside the limits, lift out by 0, 50, 100, 150, 200, 250, 300 and 350 mm, both arms (359384 poses for each arm). The distance of two boxes is never larger than that of the bodies in them.
- Step 2, faces of the bodies: every pose of the right arm whose box comes nearer than 25 mm to the panel, joint 1 in steps of 2 deg, joint 2 in steps of 1 deg (302 poses). For the four feedthroughs: every such pose nearer than 6 mm by the boxes (25 poses).
- Control: two distances of the record of issue 7 were measured again with the new script and came out the same: 6.307 mm and 19.995 mm.
- Frame: X forward, Y up, Z to the right. The panel RIO-01 stands at X -56 to 0, Y 380 to 625, Z 30 to 130, on the side of the right arm.

Assumptions (not on record): the left arm has the ranges of the right arm, mirrored; joint 1 negative swings the hanging arm to the rear and joint 2 positive turns the arm away from the centre plane; joints 3 to 7 stay as modelled (straight arm); with the lift out, the fixed profile of the column, its cap and the kit stay and everything else rises.

## 3. Inside the joint limits of this issue

Right arm to the panel RIO-01 (measured together with its blanking plates and M3 screws; the body found is RIO-01 in every row. Where the arm touches the panel, the plates and the screws were not measured one by one). Angles of joint 1 in steps of 2 deg.

| Lift | Joint 2 (deg) | Contact at joint 1 (deg) | Below 5 mm at joint 1 (deg) | Least distance (mm) | Part of the arm |
|---|---|---|---|---|---|
| in | 1 | -46 to -32 | -46 to -32 | 0 CONTACT | parts of the gripper |
| in | 2 | -46 to -34 | -46 to -32 | 0 CONTACT | parts of the gripper |
| in | 3 | none | -46 to -36 | 2.336 at -36 | cover of the gripper |
| in | 4 | none | none | 11.131 at -36 | cover of the gripper |
| in | 5 | none | none | 19.929 at -36 | cover of the gripper |
| in | 6 to 167 | none | none | not nearer than 25 | |
| out 50 | 1 | -42 to -32 | -42 to -32 | 0 CONTACT | parts of the gripper |
| out 50 | 2 | -42 to -36 | -42 to -32 | 0 CONTACT | parts of the gripper |
| out 50 | 3 | none | none | 5.406 at -42 | cover of the gripper |
| out 50 | 4 | none | none | 13.610 at -42 | cover of the gripper |
| out 50 | 5 | none | none | 22.076 at -42 | cover of the gripper |
| out 50 | 6 to 167 | none | none | not nearer than 25 | |
| out 100 | 1 | -34 to -32 | -36 to -32 | 0 CONTACT | left finger of the gripper |
| out 100 | 2 | none | none | 8.388 at -32 | left finger of the gripper |
| out 100 | 3 | none | none | 15.791 at -32 | left finger of the gripper |
| out 100 | 4 | none | none | 24.071 at -32 | left finger of the gripper |
| out 100 | 5 to 167 | none | none | not nearer than 25 | |
| out 150 | 1 | none | none | 14.149 at -32 | left finger of the gripper |
| out 150 | 2 | none | none | 22.560 at -32 | left finger of the gripper |
| out 150 | 3 to 167 | none | none | not nearer than 25 | |
| out 200 to 350 | 1 to 167 | none | none | not nearer than 25 | |

The numbers of this table are distances in the model, for the kit. They are no joint limit, and nobody sets one from them.

Other pairs inside the limits:

| Arm | Kit bodies or lift column | Least distance (mm) | How |
|---|---|---|---|
| right | four feedthroughs | not nearer than 6 | faces, joint 1 in steps of 2 deg |
| right | quarter shell LFS-01-C | not nearer than 44 | boxes |
| right | bracket ABB-01, jacks, antennas | not nearer than 152 | boxes |
| right | nuts, washers and M6 screws of the kit | not nearer than 72 | boxes |
| left | panel RIO-01, blanking plates, M3 screws | not nearer than 141 | boxes |
| left | four feedthroughs | not nearer than 204 | boxes |
| left | quarter shell LFS-01-C | not nearer than 124 | boxes |
| left | nuts, washers and M6 screws of the kit | not nearer than 84 | boxes |
| left | bracket ABB-01, jacks, antennas | 50.323 or more at the angles of joint 2 of issue 7 (section 5); at joint 2 = 1 to 4 deg the boxes show 12 or more | faces (issue 7) and boxes |
| both | lift column | not nearer than 71 | boxes |

"Boxes": the distance of the boxes, all lift heights; the true distance is the same or larger. For LFS-01-C, bracket, nuts, washers, M6 screws and column the box step was 2 deg for joint 1, and for joint 2 every degree from 1 to 10 and then every 5 deg up to 165 and 167.

## 4. The record of issue 7, sorted by the limits of this issue

Issue 7 looked at 4412 poses over the whole range of the arm maker. It found contact with the kit in 46 poses and contact with the lift column in 32 poses. ALL of them lie outside the joint limits of this issue: joint 2 at -10, -5, 0, 180 and 190 deg (kit), at -10 and 190 deg (column).

Contacts of issue 7 outside the limits (right arm, panel RIO-01), taken over:

| Lift | Joint 2 (deg) | Contact at joint 1 (deg) | Step of joint 1 (deg) |
|---|---|---|---|
| in | 0 | -47 to -31 | 1 |
| in | -10 and -5 | -45 to -30 | 5 |
| in | 180 | 135 to 150 | 5 |
| in | 190 | 135 to 155 | 5 |
| out 50 | 0 | -42 to -32 | 2 |
| out 100 | 0 | -36 to -32 | 2 |

One change against issue 7: at joint 1 = -30, -29 and -28 deg with joint 2 = 0 and the lift in, issue 7 found contact only with the assumed envelope of the feedthrough CP30233M3. The panel RIO-01 is 6.323 mm or more away there (measured again). Whether the maker body of the feedthrough is touched at these three poses is not measured; they lie outside the limits. The words "28 to 47 deg to the rear" of issue 7 are therefore "31 to 47 deg" for the panel.

A hanging arm stands at joint 2 = 0, outside the limits and one degree away from them. When it swings to the rear there, the first row of this table holds.

Both arms and the fixed profile of the lift column, lift in: contact at joint 2 = -10 deg with joint 1 from -45 to -10 deg and at joint 2 = 190 deg with joint 1 from 135 to 170 deg, as in issue 7.

## 5. The antenna bracket ABB-01, its jacks and antennas, taken over from issue 7

Bracket, jacks and antennas are the files of issue 7. The identity check of 30 December 2026 shows on the whole grid that the new wrist cameras stay farther away than the least distances below. Grid: joint 1 in steps of 1 deg from -80 to 200, 16 angles of joint 2 from -10 to 190 deg (4496 poses for each arm and lift height), so the range is wider than the limits of this issue.

| Lift out | Bracket and its two joints, left arm | right arm | Jacks and antennas, left arm | right arm |
|---|---|---|---|---|
| 0 | 50.323 | 77.701 | 58.295 | 168.512 |
| 50 | 94.824 | 112.405 | 102.507 | 193.323 |
| 100 | 139.958 | 153.15 | 147.566 | 223.629 |
| 150 | 185.794 | 196.58 | 193.297 | 258.44 |
| 200 | 232.256 | 241.459 | 239.542 | 296.585 |
| 250 | 279.172 | 287.277 | 286.229 | 337.066 |
| 300 | 326.313 | 333.766 | 333.261 | 379.264 |
| 350 | 373.215 | 380.734 | 380.581 | 422.734 |

The least of all, 50.323 mm, is at joint 1 = 151 and joint 2 = 190 deg, outside the limits of this issue. An antenna that is tilted up was not measured and is not allowed.

## 6. Not measured, not verified

- Nothing here was measured on a robot. Tolerances, play and deflection of the arm, zero errors of the joints, cables and gloves are not in the numbers.
- Joints 3 to 7 were not moved. A bent arm can reach places that the straight arm does not.
- Joint 1 between the steps of 2 deg, joint 2 between whole degrees and lift heights between the listed ones were not measured. The ends of the contact ranges can lie up to 2 deg farther out.
- The four feedthroughs outside the limits were not measured on the maker bodies. Time needed: about 5 to 10 minutes on this computer.
- The lift heights here are for the kit alone. The joint limits of this issue hold for the lift in its low position; a raised lift is not released by this record.
- No part was changed. How the contact at RIO-01 is removed is an open point of the design team (OP-497).

## 7. The sentence for other papers

With the Thor option kit fitted the arms do NOT keep clear of the kit, also inside the joint limits of issue 8: in the model the gripper of the right arm touches the rear I/O panel RIO-01 at joint 2 = 1 and 2 deg when joint 1 swings the arm 32 to 46 deg to the rear with the lift in, and also with the lift out by 50 and 100 mm; at joint 2 = 3 deg the least distance is 2.336 mm. The limits were found on the robot without the kit and do not hold for a robot with it. No kit body away from this panel and none of its four feedthroughs comes nearer than 5 mm to an arm inside the limits. Joints 3 to 7 were not moved. Status: open point OP-497, the kit stays on HOLD, no part was changed for it.

Signed: MECHANICAL ENGINEER, 2026-12-31 01:57
