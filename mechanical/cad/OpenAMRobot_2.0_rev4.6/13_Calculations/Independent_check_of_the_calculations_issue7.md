# Independent check of the calculations, package rev 4.6 issue 7

Paper of the design team, 28 December 2026. The checker wrote none of the calculations. Calculation only: nothing was built, weighed or measured.

**Result: all calculations of the addendum are confirmed. The remarks of the first reading are worked in, and the checker has read the reworked text. The masses were checked again on the assembled model of issue 7, and the limit of 4.6 kg with the Thor option kit was checked with its tipping figures.**

All of them stand in one file of this folder: MEC-003_arm_post_fixing_addendum_issue7.md.

State of package rev 4.6 issue 8 (30 December 2026, note of the structural engineer): this check belongs to issue 7. The masses of issue 8 and the payload limits that follow from them, 8.2 kg (A1), 5.8 kg (B1) and 4.3 kg (B1 with the Thor option kit), are not part of it.

## 1. Verdicts

| Calculation | Section of the addendum | Main result checked | Verdict |
|---|---|---|---|
| Fixing of the arm post MEC-003 | 0 to 2 | 17 Nm holds for 180 Nm at friction 0.10; least ratio "joint stays closed" 1.21 (needed 1.0), least strength ratio 1.78 (needed 1.5) | confirmed |
| Joint of the top plate MEC-004 to the lift | 3 | six screws DIN 7500 M8 x 35; at least 24.30 mm of screw in the channel, needed 20 mm | confirmed; no strength verdict is possible yet (point 7 below) |
| Masses, payload limits and tipping | 4 | payload of both arms together: 8.2 kg (A1), 6.2 kg (B1), 4.6 kg (B1 with the Thor option kit), all at 120 kg per wheel pair | confirmed as figures of the mass budget; the limits are still to be confirmed by weighing (points 1 to 4 below) |
| Rating of the motor wheel pair | 5 | 120 kg per pair | confirmed in writing by the maker ZLTECH on 24 November 2026; the confirmation was not on record at this check; the row on a lower rating is left out |
| Seats of the screw heads on the printed control cartridge ELP-R rev 10 | 6 | holes of 4.0 and 5.7 mm are acceptable; largest pressure 2.42 MPa (M3) and 15.8 MPa (M4) of the 23.5 MPa allowed | confirmed |

A1 and B1 are the two configurations of the robot.

## 2. How it was checked

The checker repeated the calculations with a separate script and compared 187 values. 173 agree to the last printed digit. The other 14 differ by one unit of the last digit or less, or because the paper rounds to the safe side. All differences come from rounding: at most 1.0 percent in the joints and seats, and at most 5 g in the masses. After the kit limit was set to 4.6 kg, 31 values of masses, room and tipping were computed again. 30 agree and one differs by rounding.

- Masses: the robot mass was summed again from the mass budget. All bodies of the assembled models of issue 6 and issue 7 were compared by volume and position. Outside the cables, no changed part is missing in the mass table. The changed parts add 0.1079 kg in the model and 0.1077 kg in the table. The kit is on hold and not in that model, so the volume of its bracket was taken over from the model engineer.
- Tipping: the smallest distances and angles of configuration B1 were computed again, with the place of the payload taken from the arm geometry. With the kit at 4.6 kg the smallest distance is 195.5 mm and the smallest angle 23.4 degrees. Without the kit they are 192.3 mm and 22.1 degrees.
- Joints: preload, ratios, screw depth and screw loads were computed again. Part strengths and settling were taken from the calculation of issue 6.
- Screw seats: areas and pressures were computed again.
- Each added part is counted once. The three cables that leave are not counted as relief, which is on the safe side.

## 3. What the reader must know

1. **The mass figures rest on model volumes and assumed materials, not on weighing.** About 48 kg of the robot and 0.74 kg of the kit are assumed values. The limits are set again when the first robot is weighed.
2. **The room in B1 is small:** 0.039 kg, and 0.124 kg with the kit. With less favourable assumptions for the small parts and screws it falls to 0.023 kg and 0.109 kg. The limits still hold in that case.
3. **The kit limit is set one step lower than the mass budget alone would allow (4.6 kg, not 4.7 kg).** The reason is the dust cover of the charge inlet: it has no row in the mass budget and no mass on record. At 4.7 kg it could use up all the room. At 4.6 kg, with an assumed 0.0086 kg for the cover and the less favourable assumptions as well, 0.100 kg of room is left. For B1 without the kit 0.015 kg is left. The robot must be weighed with the kit fitted before the kit limit is used.
4. **Three more items have no mass on record:** the new CAN boards (assumed to weigh the same as the old ones), the new USB cable C40 and the longer antenna cables of the kit. They could lower the limits of 6.2 and 4.6 kg. Weighing the built robot settles it.
5. **The payload limits depend on 120 kg per wheel pair.** The maker ZLTECH has confirmed this value in writing on 24 November 2026; the confirmation was not on record at this check.
6. **The arm post joint depends on the friction value of the thread locker maker, "about 0,10".** For a load about a diagonal the joint stays closed only up to a friction of 0.113.
7. **The lift top joint has no strength verdict yet.** The lift maker has not stated the tightening torque or the strength of the thread. The 24.30 mm include the forming end of the screw, whose length is not known.
8. **ELP-R, M3 screws:** with the smallest head (5.4 mm) and the largest hole (4.2 mm) a narrow gap at one side of the hole is possible. The verdict does not depend on it. The trial print check covers it.

## 4. Limits of the check

- No part was measured. The model was read as a list of bodies with volume and position, not as geometry.
- The assumed masses, the arm masses and the centres of gravity of issue 6 were taken over.
- The friction, the part strengths, the settling and the allowed pressure on the print were taken over as assumptions.
- The rating of 120 kg per wheel pair cannot be confirmed from the documents on record.
- A confirmed calculation is not a test. The status of the joints and of the screw seats stays: Awaiting physical validation.

Signed: INDEPENDENT CALCULATION CHECKER, 28 December 2026
