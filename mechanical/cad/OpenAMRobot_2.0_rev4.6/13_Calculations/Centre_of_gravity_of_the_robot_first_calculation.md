# Package rev 4.6 issue 4: centre of gravity of the whole robot, A1 and B1, old and new: first calculation, not validated; no released check uses it; no tip-over proof, wheel load split or use limit is derived from it

> State in package rev 4.6 issue 8 of 30 December 2026: first calculation, not validated; no released check uses it; no tip-over proof, wheel load split or use limit is derived from it. Paper of the structural engineer of the design team, laid into the package as written but for its last section on the working files of the calculation and its signature line, which are project records. A file name marked "project record" is a file of the design team outside this package; a script, record or table that the paper names without a folder and that is not found in this package is a project record as well.

Written by the structural engineer of the design team, 23 Dec 2026.

Status: FIRST CALCULATION, NOT VALIDATED. Until this issue no centre of gravity of the whole robot was on record. This one is computed from the mass budget and from the model; nothing was built, weighed or measured by the design team. The independent calculation check of this issue read the first run of this calculation, which stood on the model before the staging of issue 4: it checked the arithmetic of the result rows, the shift, the bound of the mass left out and the places of nine rows of the budget; it did not check the centroids of the bodies or the sorting of the bodies into the other rows. This paper is the run on the staged model. Against the first run no robot mass differs, and no coordinate of a centre of gravity of the result differs by more than 0.01 mm (section 3, item 2). No released check uses it. No tip-over proof, no split of the wheel loads between driven wheels and castors and no use limit is derived from it in this issue.

## 1. Result

"Old" is package rev 4.6 issue 3 as printed: arm post as the solid body of the model, the plate MEC-019 and the cover OAMR2-COV-01 at the revisions before rev G and R9 (the figures that issue 3 printed were not yet counted with rev G and R9). "New" is package rev 4.6 issue 4: arm post at the mass of its maker, plate MEC-019 rev G, cover OAMR2-COV-01 R9. Positions are in model coordinates (section 2). The mass is the robot mass of the budget; the centre of gravity is that of the mass that could be placed (section 3). It is the centre of gravity without the tablet with dock (1.50 kg), which has no body in the model (section 3, item 5).

| Configuration | Case | State | Robot mass, kg | Mass with a body, percent | Centre of gravity without the tablet, X, mm | Y, mm | Z, mm | Shift against issue 3 as printed, X / Y / Z, mm | Largest effect of the mass left out, X / Y / Z, mm |
|---|---|---|---|---|---|---|---|---|---|
| A1 | full rated load | issue 3 as printed | 120.83 | 92.0 | 16.5 | 334.4 | 2.2 | reference | 5.5 / 11.4 / 3.6 |
| A1 | full rated load | issue 4 | 119.49 | 91.9 | 13.6 | 326.4 | 2.2 | -3.0 / -8.0 / 0.0 | 5.6 / 11.6 / 3.7 |
| A1 | without payload | issue 3 as printed | 112.63 | 98.7 | -2.7 | 330.9 | 2.4 | reference | 5.8 / 12.3 / 3.9 |
| A1 | without payload | issue 4 | 111.29 | 98.7 | -6.1 | 322.3 | 2.4 | -3.4 / -8.6 / 0.0 | 5.9 / 12.5 / 4.0 |
| B1 | full rated load | issue 3 as printed | 123.18 | 92.1 | 20.4 | 330.6 | -0.5 | reference | 5.5 / 11.2 / 3.6 |
| B1 | full rated load | issue 4 | 121.84 | 92.0 | 17.5 | 322.7 | -0.5 | -2.9 / -7.9 / 0.0 | 5.5 / 11.4 / 3.6 |
| B1 | without payload | issue 3 as printed | 114.98 | 98.7 | 1.8 | 326.9 | -0.5 | reference | 5.6 / 12.1 / 3.8 |
| B1 | without payload | issue 4 | 113.64 | 98.7 | -1.5 | 318.4 | -0.5 | -3.3 / -8.5 / 0.0 | 5.7 / 12.3 / 3.9 |

Shift from old to new: A1, full rated load: X -3.0, Y -8.0, Z 0.0 mm; A1, without payload: X -3.4, Y -8.6, Z 0.0 mm; B1, full rated load: X -2.9, Y -7.9, Z 0.0 mm; B1, without payload: X -3.3, Y -8.5, Z 0.0 mm. The arm post is 1.407 kg lighter and stands in front of and above the centre of gravity (X 270.0, Y 1004.0 with the lift in), so the centre of gravity moves to the rear and down; the plate (+90.7 g) and the cover (-23.7 g) move it by 0.06 mm at most.

Height above the lowest point of the tyres (Y -5.9 in the model), issue 4: A1 332.3 mm at full rated load and 328.2 mm without payload; B1 328.6 mm and 324.3 mm. Distance in front of the axle of the driven wheels (X 0.0): the X value of the table.

## 2. Axes, origin, pose

- Axes of the model: X to the front of the robot (the front panel is at +X), Y up, Z to the right of the robot (the right arm is at Z > 0). The origin is the origin of the model.
- Where the origin lies, read from the bodies: the axle of the driven wheels is at X 0.0, Y 98.0 (centroid of the bodies of the two motor wheels); the lowest point of the tyres is at Y -5.9, the lowest point of the castor bodies at Y -18.1; Z 0 is the middle plane of the robot. The bodies of the robot reach from X -429.8 to 429.5, Y -18.1 to 1252.0, Z -291.2 to 291.2 in both configurations. The front end, X 429.5, is the emergency stop in the front panel as the maker model of issue 8 shows it; with the simplified body of issue 4 it was X 423.5. All ends are read from the staged model of issue 8; the other five are the same as in issue 4. No mass and no centre of gravity changes with it; the last column of the table in section 1 uses these ends.
- Pose: as the model has it. The lift is in (the arm post stands at Y 1004.0, where the load model of the upper module has it with the lift in), and both arms hang down. No other lift position and no other arm pose is computed here.
- Cases: full rated load (payload 2 x 4.1 kg in the arms), the case of the mass budget; and without payload. The case full rated load of B1 (payload 8.2 kg) is above the limit of use of B1 (payload at most 5.8 kg in the two arms together, from the rating of the motor wheel pair of 120 kg per pair, which the maker ZLTECH has confirmed in writing; paper Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 3) and is kept as the upper case of the calculation. State of package rev 4.6 issue 8: the limit named here is the one of issue 8. The mass budget has two more rows, for the changes of issue 7 (+0.12 kg in A1 and +0.12 kg in B1) and of issue 8 (+0.35 kg in A1 and +0.35 kg in B1). The rows are not part of this calculation: every mass and every centre of gravity of this paper is that of issue 4. With their parts at their places the two rows would move the centre of gravity without payload by -1.03 mm (X), +1.77 mm (Y), -0.62 mm (Z) in A1 and by -1.03 mm (X), +1.75 mm (Y), -0.59 mm (Z) in B1 (lift in).

## 3. Method

1. Masses: the rows of the mass budget of the check at rated load (paper Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 2; generator proof_test_WHB.py (project record)). No mass is new. Of the 111.29 kg (A1) and 113.64 kg (B1) without payload, 38.96 and 39.12 kg come from the model, 24.35 and 25.54 kg from maker documents, and 47.98 and 48.98 kg are allowances or provisional values of the budget.
2. Places: every body of the body dumps of the staged model (index of the body dump of A1, written 24 Dec 2026 12:02:22, 3061 bodies with a volume; index of the body dump of B1, written 24 Dec 2026 12:07:52, 3068 bodies with a volume) is sorted into one row of the budget by its name and its place in the assembly, with the same rules as the budget where the budget counts bodies (fasteners, brake units). The centroid of the volume of each body was computed from the body itself (record model_inputs_i4_centroids.json (project record), taken 24 Dec 2026 13:12). The dumps are the staged model of package rev 4.6 issue 4: the plate MEC-019 rev G, the cover R9 and the arm post with the section of its maker (the body "MEC-003 rev C arm post HFSB6-6060 L340, ends tapped M8 x 20", 331.4 cm3) are in them. The solid arm post of issue 3 stood in the same box and had the same centroid, the centre of that box, so the same place serves both states. The first run of this calculation read the dumps written 22 Dec 2026 04:49:35 and 22 Dec 2026 05:06:02. Between those dumps and the staged model, body by body by the number in the dump, in A1 and in B1 alike: 6 bodies of the row "Harness and cables" (120.2 to 121.5 cm3) and 1 body of the row "Arm post MEC-003" (852.3 to 331.4 cm3) and 1 body of the row "Printed parts" (13.7 to 13.6 cm3) have another volume; 3 of the other bodies have another name and the same volume; 4 bodies of the same volume stand at another place. The results of the two runs differ as the status paragraph at the head of this paper says. When this paper was printed, the dumps on disk had been written again after the centroids were taken; the paper uses the record of the centroids as it was taken.
3. The mass of a row is put on its bodies as the last column of the tables of section 4 says, and the centre of gravity is the sum of mass x centroid over all bodies, divided by the sum of the masses. Old and new differ only in the masses of three rows (arm post, aluminium plates, sheet metal parts); the places are the same, those of the dumps named in item 2.
4. Payload: it has no body. It is put where the released load model of the upper module puts it (paper MEC-019_lift_base_plate_BP050_strength.md, section 3): 4.1 kg at the far end of each end effector, arms hanging. It is in the moment sum of the case full rated load.
5. A row without a body is listed with its mass and left out of the moment sum: A1: Tablet with dock (1.50 kg); B1: Tablet with dock (1.50 kg). The column "largest effect of the mass left out" gives how far the centre of gravity can move at most on each axis if that mass sits anywhere inside the envelope of the robot (mass left out / robot mass x the largest distance from the centre of gravity to the envelope on that axis). For information: with the tablet at the screen pockets UI-003, where the load model of the upper module has it, the centre of gravity of issue 4 would be: A1, full rated load: X 16.0, Y 336.1, Z 2.2; A1, without payload: X -3.2, Y 332.8, Z 2.4; B1, full rated load: X 19.8, Y 332.3, Z -0.5; B1, without payload: X 1.3, Y 328.7, Z -0.5 mm.

## 4. The rows of the budget and their places

Configuration A1:

| Row of the mass budget | Mass, issue 3 as printed, kg | Mass, issue 4, kg | Bodies | X, mm | Y, mm | Z, mm | How the mass is placed |
|---|---|---|---|---|---|---|---|
| Sheet metal parts | 26.840 | 26.816 | 28 | 0.9 | 146.6 | 2.0 | each of the 21 parts with its mass of the purchase list, at the centroid of its body |
| Aluminium plates MEC-004, MEC-019 rev G, MEC-022 | 3.334 | 3.424 | 3 | 57.9 | 469.9 | 0.0 | each plate: volume x 2.70, at the centroid of its body |
| Arm post MEC-003, extrusion MISUMI HFSB6-6060, 340 mm | 2.301 | 0.894 | 1 | 270.0 | 1004.0 | 0.0 | at the centroid of its body (the body with the section of the maker; the solid body of issue 3 stood in the same box and had the same centroid) |
| Insulating plate PT-01 rev E, FR4 | 0.241 | 0.241 | 1 | -232.2 | 219.0 | -1.5 | at the centroid of its body |
| Printed parts (solid volume x 1.27, upper bound) | 6.260 | 6.260 | 53 | 55.6 | 547.0 | 3.4 | spread over the printed bodies by volume |
| Fasteners and small steel parts | 2.218 | 2.218 | 917 | 50.9 | 383.6 | 7.2 | spread over the bodies of the row by volume |
| Hub motors, 2 x 3.6 kg + 5 percent | 7.560 | 7.560 | 32 | 0.0 | 98.0 | 0.0 | spread over the bodies of the two motor wheels by volume |
| Brakes of the two hub motors | 1.198 | 1.198 | 24 | 0.0 | 98.2 | 0.0 | spread over the bodies of the two brake units by volume |
| Battery system, two trays | 23.000 | 23.000 | 8 | -214.0 | 164.9 | 0.0 | spread over the cell bodies of the two trays by volume |
| Arms, both | 12.077 | 12.077 | 524 | 269.8 | 802.2 | 0.1 | spread over the bodies of the two arms by volume (arms hanging as modelled) |
| Lift column | 11.700 | 11.700 | 7 | 60.0 | 565.8 | 0.0 | spread over the bodies of the lift column by volume (lift in) |
| Computer | 1.000 | 1.000 | 1 | 205.5 | 96.8 | -134.2 | at the centroid of the body of the computer (envelope) |
| Supply RSD-300B-24 (B1 only) | 0.00 | 0.00 | 0 | | | | not in this configuration |
| Electrical devices with a data sheet mass | 4.200 | 4.200 | 20 | -23.2 | 238.6 | 24.9 | spread over the envelopes of these devices by volume |
| Other electrical devices | 4.000 | 4.000 | 1181 | -91.9 | 172.8 | 44.7 | spread by volume over every body of the dump that belongs to no other row (envelopes of drivers, converters, switch, stud bar, BMS, boards, sensors, rails, terminals) |
| Harness and cables | 4.000 | 4.000 | 175 | -52.2 | 375.3 | 8.1 | spread over the cable bodies of the harness by volume |
| Castors 4 x and energy chain | 1.200 | 1.200 | 86 | -89.3 | 307.6 | -7.6 | energy chain: its bodies x 1.4 g/cm3 (assumed density of the load model of the upper module); the rest of the row on the castor bodies by volume |
| Tablet with dock | 1.500 | 1.500 | 0 | no body | no body | no body | no body in the model: left out of the moment sum |
| Payload, 2 x 4.1 kg (case full rated load only) | 8.200 | 8.200 | 0 | 276.8 | 381.6 | 155.0 and -155.0 | no body: at the far end of each end effector, the place that the released load model of the upper module uses (arms hanging) |

Configuration B1:

| Row of the mass budget | Mass, issue 3 as printed, kg | Mass, issue 4, kg | Bodies | X, mm | Y, mm | Z, mm | How the mass is placed |
|---|---|---|---|---|---|---|---|
| Sheet metal parts | 26.840 | 26.816 | 28 | 0.9 | 146.6 | 2.0 | each of the 21 parts with its mass of the purchase list, at the centroid of its body |
| Aluminium plates MEC-004, MEC-019 rev G, MEC-022 | 3.334 | 3.424 | 3 | 57.9 | 469.9 | 0.0 | each plate: volume x 2.70, at the centroid of its body |
| Arm post MEC-003, extrusion MISUMI HFSB6-6060, 340 mm | 2.301 | 0.894 | 1 | 270.0 | 1004.0 | 0.0 | at the centroid of its body (the body with the section of the maker; the solid body of issue 3 stood in the same box and had the same centroid) |
| Insulating plate PT-01 rev E, FR4 | 0.241 | 0.241 | 1 | -232.2 | 219.0 | -1.5 | at the centroid of its body |
| Printed parts (solid volume x 1.27, upper bound) | 6.410 | 6.410 | 55 | 59.1 | 537.2 | 0.2 | spread over the printed bodies by volume |
| Fasteners and small steel parts | 2.233 | 2.233 | 925 | 51.9 | 381.8 | 6.2 | spread over the bodies of the row by volume |
| Hub motors, 2 x 3.6 kg + 5 percent | 7.560 | 7.560 | 32 | 0.0 | 98.0 | 0.0 | spread over the bodies of the two motor wheels by volume |
| Brakes of the two hub motors | 1.198 | 1.198 | 24 | 0.0 | 98.2 | 0.0 | spread over the bodies of the two brake units by volume |
| Battery system, two trays | 23.000 | 23.000 | 8 | -214.0 | 164.9 | 0.0 | spread over the cell bodies of the two trays by volume |
| Arms, both | 12.077 | 12.077 | 524 | 269.8 | 802.2 | 0.1 | spread over the bodies of the two arms by volume (arms hanging as modelled) |
| Lift column | 11.700 | 11.700 | 7 | 60.0 | 565.8 | 0.0 | spread over the bodies of the lift column by volume (lift in) |
| Computer | 2.000 | 2.000 | 1 | 210.9 | 95.9 | -136.4 | at the centroid of the body of the computer (envelope) |
| Supply RSD-300B-24 (B1 only) | 1.190 | 1.190 | 1 | 192.2 | 186.6 | -128.0 | at the centroid of its body (envelope) |
| Electrical devices with a data sheet mass | 4.200 | 4.200 | 20 | -23.2 | 238.6 | 24.9 | spread over the envelopes of these devices by volume |
| Other electrical devices | 4.000 | 4.000 | 1181 | -91.9 | 172.8 | 44.7 | spread by volume over every body of the dump that belongs to no other row (envelopes of drivers, converters, switch, stud bar, BMS, boards, sensors, rails, terminals) |
| Harness and cables | 4.000 | 4.000 | 171 | -46.0 | 371.4 | 6.2 | spread over the cable bodies of the harness by volume |
| Castors 4 x and energy chain | 1.200 | 1.200 | 86 | -89.3 | 307.6 | -7.6 | energy chain: its bodies x 1.4 g/cm3 (assumed density of the load model of the upper module); the rest of the row on the castor bodies by volume |
| Tablet with dock | 1.500 | 1.500 | 0 | no body | no body | no body | no body in the model: left out of the moment sum |
| Payload, 2 x 4.1 kg (case full rated load only) | 8.200 | 8.200 | 0 | 276.8 | 381.6 | 155.0 and -155.0 | no body: at the far end of each end effector, the place that the released load model of the upper module uses (arms hanging) |

## 5. Agreement of the dumps with the budget

Where a row of the budget is a volume of the model x a density, the bodies that this calculation sorted into the row must give the mass of the row. The script stops if they differ by more than 3 percent.

| Row | Configuration | Bodies in the dump | Volume, cm3 | Mass of these bodies by the density of the row, kg | Mass of the row in the budget, kg |
|---|---|---|---|---|---|
| Sheet metal parts | A1 | 28 | 3427.9 | 26.808 | 26.816 |
| Arm post MEC-003, extrusion MISUMI HFSB6-6060, 340 mm (the body of the dump with the section of the maker against the row of issue 4) | A1 | 1 | 331.4 | 0.895 | 0.894 |
| Insulating plate PT-01 rev E, FR4 | A1 | 1 | 127.0 | 0.241 | 0.241 |
| Printed parts (solid volume x 1.27, upper bound) | A1 | 53 | 4930.2 | 6.261 | 6.260 |
| Fasteners and small steel parts | A1 | 917 | 282.5 | 2.218 | 2.218 |
| Brakes of the two hub motors | A1 | 24 | 152.6 | 1.198 | 1.198 |
| Arms, both | A1 | 524 | 4473.1 | 12.077 | 12.077 |
| Sheet metal parts | B1 | 28 | 3427.9 | 26.808 | 26.816 |
| Arm post MEC-003, extrusion MISUMI HFSB6-6060, 340 mm (the body of the dump with the section of the maker against the row of issue 4) | B1 | 1 | 331.4 | 0.895 | 0.894 |
| Insulating plate PT-01 rev E, FR4 | B1 | 1 | 127.0 | 0.241 | 0.241 |
| Printed parts (solid volume x 1.27, upper bound) | B1 | 55 | 5044.2 | 6.406 | 6.410 |
| Fasteners and small steel parts | B1 | 925 | 284.4 | 2.233 | 2.233 |
| Brakes of the two hub motors | B1 | 24 | 152.6 | 1.198 | 1.198 |
| Arms, both | B1 | 524 | 4473.1 | 12.077 | 12.077 |

The three aluminium plates are compared one by one in the script. Volume of the bodies as computed from the bodies themselves against the volume of the index: 45048.0 against 45048.0 cm3 in A1 and 47318.3 against 47318.3 cm3 in B1; the largest difference of one body is 0.05 mm3 (the index gives volumes to 0.1 mm3). The volumes of the index are used for the weights, as in the budget. No centroid lies outside the box of its body.

## 6. What this calculation is not

- It is not a measured value. To confirm on the delivered unit: weighing on the wheels gives the mass and the X and Z position; the height needs a tilt test.
- It is only as good as the budget: the battery system, the arms, the computer, the brakes, the harness, the castors, the tablet and the other electrical devices are allowances, provisional values or model volumes with an assumed density (47.98 kg in A1). Rows that are one figure for many devices are placed at the volume centroid of the envelopes of these devices, not at the centroid of their masses.
- It holds for one pose: lift in, arms hanging. With the lift out the centre of gravity is higher; with the arms extended to the front it is higher and further to the front. The released papers on the lift base plate give the mass and the centre of gravity of the upper module for those poses, not of the robot.
- No released check uses it. The calculation WHB-01 issue 7 puts the whole mass on the two driven wheels and stays as it is; no tip-over proof, no wheel load split and no use limit is derived from this paper in this issue.
