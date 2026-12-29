# Arm motion clearance with the Thor option kit fitted, record of issue 7

RESULT FIRST: THERE IS CONTACT. With the Thor option kit fitted, the right arm touches the rear I/O panel
RIO-01 of the kit in the model when shoulder joint 1 swings the hanging arm to the rear, inside the joint
limits on record. The kit stays on HOLD; the contact is entered in the open points register as OP-497 (open).

The antenna bracket ABB-01, new in this issue, is NOT touched: least distance to an arm 50.323 mm at the bracket
with its two joints and 58.295 mm at the jacks and antennas, on the grid of section 5.

SECOND RESULT: at the two limits of joint 2 (-10 and 190 deg, the arm leaning to the centre plane) BOTH arms touch
the fixed profile of the lift column itself, at joint 1 from -45 to -10 and from 135 to 170 deg. This does not hang on
the kit; it is an entry of its own in the open points register.

Nothing was built or measured on a robot: every number here is a distance between bodies of the model.

Picture: Thor_option_kit_arm_motion_check.png, delivered beside this text: boxes of the bodies, lift in,
right arm hanging (blue) and in the contact pose nearest to it (red, joint 1 = -28 deg), kit orange, lift column grey.

## 1. On which model each number was measured

| Step | Model | When |
|---|---|---|
| Sweep of joint 1 and joint 2: 4412 poses, 684 solid pairs (sections 2 to 4) | configuration B1 of the full model of this issue (model data of 2026-12-28 23:11:34; the 531 bodies of the arms and of the lift column were read from the model data of 2026-12-28 15:24:45 and are byte for byte the same in both) plus the 36 kit bodies of this issue | 2026-12-28 and 2026-12-29 |
| Distance of the bracket ABB-01, its jacks and antennas: 4496 poses per arm and lift height (section 5) | the arm bodies of the model of issue 6 and the kit bodies of this issue | 2026-12-28 |
| Identity of the bodies: 524 arm bodies and 7 bodies of the lift column | file comparison: every body file of section 5 is the same, byte for byte, in the full model of this issue | 2026-12-28 |

## 2. How it was measured

- Joint limits on record (description of the arm maker, right arm): joint 1 -80 to 200 deg, joint 2 -10 to 190 deg.
- The model holds one arm pose (all joints 0, both arms hanging) and one lift position (lift in). Each arm body is turned
  as a solid about the axes of joint 1 (parallel to Z, X 270, Y 990) and joint 2 (parallel to X, Y 990, Z +/-152.5).
- Pairs of bodies whose boxes come nearer than 25 mm are measured solid to solid. For the others the distance of the boxes is
  given and marked "box": the true distance is larger or equal.
- Frame: X forward, Y up, Z to the right. The right arm is the one at Z above 0; the panel RIO-01 stands on that side.

Assumptions (not on record, stated as assumptions):

1. The left arm has the limits of the right arm, mirrored.
2. Joint 1 negative swings the hanging arm to the rear; joint 2 positive turns the arm away from the centre plane.
3. Joints 3 to 7 stay as modelled (straight arm).
4. Lift out: the fixed profile of the column, its cap and the kit stay, everything else rises.

## 3. Numbers of the sweep (least distance in mm, and the first angle of joint 1 in deg where it occurs)

| Lift | Joint 2 | Joint 1 | Arm | Lift column | Kit | Of the kit: bracket ABB-01, jacks, antennas |
|---|---|---|---|---|---|---|
| in | 0 | -80 to 200, step 1 | right | 67.66 box at -59 | 0 CONTACT at -47 | 142.96 box at -24 |
| in | 0 | -80 to 200, step 1 | left | 67.66 box at -59 | 25 box at -27 | 25 box at -27 |
| out 50 | 0 | -80 to 200, step 2 | right | 67.66 box at -46 | 0 CONTACT at -42 | 154.56 box at -22 |
| out 50 | 0 | -80 to 200, step 2 | left | 67.66 box at -46 | 60.38 box at -22 | 60.38 box at -22 |
| out 100 | 0 | -80 to 200, step 2 | right | 67.66 box at -30 | 0 CONTACT at -36 | 178.25 box at -22 |
| out 100 | 0 | -80 to 200, step 2 | left | 67.66 box at -30 | 107.38 box at -22 | 107.38 box at -22 |
| out 150 | 0 | -80 to 200, step 2 | right | 71.01 box at -64 | 6.307 at -32 | 209.94 box at -20 |
| out 150 | 0 | -80 to 200, step 2 | left | 71.01 box at -64 | 132.82 box at -26 | 154.37 box at -20 |
| out 200 | 0 | -80 to 200, step 2 | right | 71.01 box at -64 | 25 box at -30 | 247.35 box at -18 |
| out 200 | 0 | -80 to 200, step 2 | left | 71.01 box at -64 | 139.08 box at -24 | 202.33 box at -18 |
| out 250 | 0 | -80 to 200, step 2 | right | 71.01 box at -64 | 43.62 box at -22 | 287.73 box at -18 |
| out 250 | 0 | -80 to 200, step 2 | left | 71.01 box at -64 | 148.82 box at -22 | 250.09 box at -18 |
| out 300 | 0 | -80 to 200, step 2 | right | 71.01 box at -64 | 91.02 box at -20 | 330.75 box at -16 |
| out 300 | 0 | -80 to 200, step 2 | left | 71.01 box at -64 | 168.9 box at -20 | 298.58 box at -16 |
| out 350 | 0 | -80 to 200, step 1 | right | 71.01 box at -64 | 138.4 box at -19 | 374.8 box at -16 |
| out 350 | 0 | -80 to 200, step 1 | left | 71.01 box at -64 | 198.49 box at -19 | 346.74 box at -16 |
| in | -10 | -80 to 200, step 5 | right | 0 CONTACT at -45 | 0 CONTACT at -45 | 44.24 box at -25 |
| in | -10 | -80 to 200, step 5 | left | 0 CONTACT at -45 | 25 box at -25 | 25 box at -25 |
| in | -5 | -80 to 200, step 5 | right | 26.2 box at -50 | 0 CONTACT at -45 | 91.09 box at -25 |
| in | -5 | -80 to 200, step 5 | left | 26.2 box at -50 | 25 box at -25 | 25 box at -25 |
| in | 5 | -80 to 200, step 5 | right | 82.91 box at -35 | 19.995 at -40 | 185.83 box at -25 |
| in | 5 | -80 to 200, step 5 | left | 82.91 box at -35 | 25 box at -25 | 25 box at -25 |
| in | 10 | -80 to 200, step 5 | right | 89.14 box at -35 | 38.72 box at -35 | 224.81 box at -25 |
| in | 10 | -80 to 200, step 5 | left | 89.14 box at -35 | 25.07 box at -25 | 25.07 box at -25 |
| in | 15 | -80 to 200, step 5 | right | 95.62 box at -35 | 67.11 box at -35 | 265.15 box at -25 |
| in | 15 | -80 to 200, step 5 | left | 95.62 box at -35 | 68.3 box at -25 | 68.3 box at -25 |
| in | 20 | -80 to 200, step 5 | right | 97.7 box at 35 | 95.78 box at -35 | 306.14 box at -25 |
| in | 20 | -80 to 200, step 5 | left | 97.7 box at 35 | 114.55 box at -25 | 114.55 box at -25 |
| in | 30 | -80 to 200, step 5 | right | 92.07 box at 35 | 147.91 box at -35 | 388.7 box at -25 |
| in | 30 | -80 to 200, step 5 | left | 92.07 box at 35 | 193.61 box at -25 | 193.61 box at -25 |
| in | 45 | -80 to 200, step 5 | right | 89.63 box at 35 | 214.27 box at -35 | 467.02 box at -25 |
| in | 45 | -80 to 200, step 5 | left | 89.63 box at 35 | 305.95 box at -35 | 322.36 box at -25 |
| in | 60 | -80 to 200, step 5 | right | 94.43 box at 35 | 279.44 box at -35 | 516.76 box at -30 |
| in | 60 | -80 to 200, step 5 | left | 94.43 box at 35 | 348.84 box at 40 | 431.78 box at -25 |
| in | 90 | -80 to 200, step 5 | right | 117.12 box at 50 | 351 box at 45 | 558.83 box at 50 |
| in | 90 | -80 to 200, step 5 | left | 117.12 box at 50 | 371.59 box at 45 | 545.36 box at 50 |
| in | 120 | -80 to 200, step 5 | right | 96.46 box at 140 | 278.69 box at 140 | 515.81 box at 145 |
| in | 120 | -80 to 200, step 5 | left | 96.46 box at 140 | 348.53 box at 140 | 430.47 box at 150 |
| in | 150 | -80 to 200, step 5 | right | 93.57 box at 140 | 147.84 box at 145 | 382.8 box at 155 |
| in | 150 | -80 to 200, step 5 | left | 93.57 box at 140 | 189.71 box at 155 | 189.71 box at 155 |
| in | 180 | -80 to 200, step 5 | right | 67.66 box at 120 | 0 CONTACT at 135 | 143.01 box at 155 |
| in | 180 | -80 to 200, step 5 | left | 67.66 box at 120 | 25 box at 155 | 25 box at 155 |
| in | 190 | -80 to 200, step 5 | right | 0 CONTACT at 135 | 0 CONTACT at 135 | 43.92 box at 155 |
| in | 190 | -80 to 200, step 5 | left | 0 CONTACT at 135 | 25 box at 155 | 25 box at 155 |

## 4. Where the contact is

Right arm and kit, joint 2 = 0:

| Lift | Contact at joint 1 (deg) | Below 5 mm at joint 1 (deg) | Least distance | Bodies at the first contact or at the least distance |
|---|---|---|---|---|
| in | -47 to -28 | -47 to -28 | 0 CONTACT at -47 | end-efector_cover_4310 and RIO-01 rev A rear I/O panel |
| out 50 | -42 to -32 | -42 to -32 | 0 CONTACT at -42 | DM4310_simplified and RIO-01 rev A rear I/O panel |
| out 100 | -36 to -32 | -36 to -32 | 0 CONTACT at -36 | end-efector_finger_L_v5_4310 and RIO-01 rev A rear I/O panel |
| out 150 | none | none | 6.307 at -32 | end-efector_finger_L_v5_4310 and RIO-01 rev A rear I/O panel |
| out 200 | none | none | 25 box at -30 | box distance only |
| out 250 | none | none | 43.62 box at -22 | box distance only |
| out 300 | none | none | 91.02 box at -20 | box distance only |
| out 350 | none | none | 138.4 box at -19 | box distance only |

Kit with joint 2 not at 0 (lift in, joint 1 in steps of 5 deg): right arm, joint 2 = -10: contact at joint 1 -45 to -30; right arm, joint 2 = -5: contact at joint 1 -45 to -30; right arm, joint 2 = 180: contact at joint 1 135 to 150; right arm, joint 2 = 190: contact at joint 1 135 to 155.

Fixed profile of the lift column (lift in): right arm, joint 2 = -10: contact at joint 1 -45 to -10; left arm, joint 2 = -10: contact at joint 1 -45 to -10; right arm, joint 2 = 190: contact at joint 1 135 to 170; left arm, joint 2 = 190: contact at joint 1 135 to 170.

The two angles of joint 2 are one direction of the arm: joint 1 = 135 with joint 2 = 190 points the arm the same way as joint 1 = -45 with joint 2 = -10,
turned by half a turn about its own axis. At the next angles measured both arms stay clear of the column: 26.2 mm or more at joint 2 = -5, 67.66 mm or more at joint 2 = 180 deg.

Kit bodies that are touched in the sweep: RIO-01 rev A rear I/O panel (43 poses); Cliff CP30233M3 feedthrough D format (3 poses).

## 5. The antenna bracket ABB-01, its jacks and antennas

Measured solid to solid for both arms. Grid: joint 1 in steps of 1 deg from -80 to 200, 16 angles of joint 2 from -10 to 190 deg (4496 poses per arm and
lift height), lift out by 0, 50, 100, 150, 200, 250, 300, 350 mm, joints 3 to 7 as modelled.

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

Least of all: 50.323 mm, left arm to the bracket, lift in, joint 1 = 151, joint 2 = 190 deg. The task asks for 50 mm at the bulkheads; on this grid it is met,
at the bracket with 0.3 mm in hand. The antennas lie to the rear; an antenna that is tilted up was not measured and is not allowed.

## 6. Not measured, not verified

- Nothing here was measured on a robot. Tolerances, play and deflection of the arm, cables and gloves are not in the numbers.
- Joints 3 to 7 were not moved; a bent arm can reach places that the straight arm does not.
- Poses between the grid points, joint 2 between the listed angles, and lift heights between the listed ones were not measured.
- With the lift out only joint 2 = 0 was swept for the panel RIO-01; section 5 covers joint 2 for the bracket only.
- Other bodies of the robot were not targets: whether a shell or a cable stops the arm before it reaches the kit was not measured.
- No limit of a joint is set here and no part was changed. The way out for the panel RIO-01 is an open point of the design team.

## 7. The sentence for the release notes

With the Thor option kit fitted the arms do NOT keep clear of the kit over the motion range checked: in the model of issue 7 the right arm touches the rear I/O panel RIO-01 of the kit when shoulder joint 1 swings the hanging arm 28 to 47 deg to the rear with the lift in, and also with the lift out by 50 and 100 mm; at the measured lift heights of 150 mm and more this swing stays free of the kit, by 6.307 mm or more. The antenna bracket ABB-01, its jacks and its antennas are not touched: the least distance is 50.323 mm at the bracket and 58.295 mm at the jacks and antennas, both to the left arm with the lift in, on a grid of 1 deg of joint 1 and 16 angles of joint 2. In the swing with joint 2 at 0 both arms keep at least 67 mm to the lift column; at the two limits of joint 2 (-10 and 190 deg, the arm leaning to the centre plane) both arms touch the fixed profile of the column itself. Joints 3 to 7 were not moved. Status: open point, the kit stays on HOLD, no part was changed for it.

Signed: MODEL ENGINEER, 2026-12-29 01:00
