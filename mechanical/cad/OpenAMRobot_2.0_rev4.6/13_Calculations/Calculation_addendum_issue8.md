# Calculation addendum of package rev 4.6 issue 8: masses and payload limits, brackets XB-01 and QB-01, sheet thickness of ARCH-01, and four entries of the open points register

Status: static calculation, not validated. Awaiting physical validation. Nothing was built, weighed or tested. The masses of section 1 are figures of the mass budget; parts that are PRELIMINARY or on HOLD carry preliminary masses.

Written by the role structural engineer of the AI-assisted design team, 30 Dec 2026.

A1 and B1 are the two configurations of the robot. The Thor option kit is an option for B1 and is on hold.

## 1. Masses, payload limits and tipping

The motor wheel pair is rated 120 kg per pair, confirmed in writing by the maker ZLTECH on 24 November 2026. The limits below use this value, and the castors are counted as carrying nothing.

| Configuration | Robot without payload | Payload limit, both arms together | Issue 7 | Pair load at the limit | Room to the next step | What sets the limit |
|---|---|---|---|---|---|---|
| A1 | 111.75 kg | **8.2 kg** | 8.2 kg | 119.95 kg | 0.040 kg | rated payload |
| B1 | 114.11 kg | **5.8 kg** | 6.2 kg | 119.91 kg | 0.089 kg | rating of the motor wheel pair |
| B1 with the Thor option kit | 115.62 kg | **4.3 kg** | 4.6 kg | 119.92 kg | 0.075 kg | rating of the motor wheel pair |

The robot is 0.35 kg heavier than in issue 7. B1 also has four longer screws under its 24 V supply (ISO 7380-1 M4 x 12 in place of M4 x 10, 0.001 kg). The largest shares are the USB hub EXSYS EX-1274HMV (+0.22 kg), the longer rear box of the upper module with its lid (+0.10 kg) and the two new parts at the lift column, LFS-04 and LFS-05 (+0.08 kg).

The smallest distance of the centre of gravity to the edge of the support is 193.8 mm for B1 and 196.8 mm for B1 with the kit (issue 7: 192.3 and 195.5 mm). The smallest tipping angle is 22.5 degrees (issue 7: 22.1 degrees).

The room is small. Weigh the delivered hub: its data sheet says 543 g, its manual 500 g; the higher value is used here. The limits are set again when the first complete robot of a configuration is weighed (register entry OP-334). The rule for this weighing stands in Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 3.

## 2. Bracket XB-01 rev D with five breakers and the distribution block WPD 230 (register entry OP-180)

Load: 0.91 kg of devices and 0.28 kg for the ends of the thick cables (0.15 m on each of seven ends). The free lengths of the routes in the model are 0.80 m together (0.21 kg), the longest is 0.21 m at -Q17. This case was calculated as well: sideways it gives 108 MPa and in the hand bound 131 MPa, so the table is on the safe side. Case: 3 g in each direction, factor 1.5 against the smallest yield strength of the drawing, 235 MPa.

| Direction | Largest stress | Allowed | Share |
|---|---|---|---|
| sideways | 112 MPa | 157 MPa | 0.72 |
| sideways, most careful hand bound | 136 MPa | 157 MPa | 0.87 |
| forward, back, up, down | 17 MPa | 157 MPa | 0.11 |

XB-01 rev D passes. The result needs the sheet steel of the drawing. A bracket of revision B or C made of the earlier steel (yield 140 MPa) is not used for this arrangement.

## 3. Bracket QB-01 rev C with the front stack -Q11 to -Q15 on the upright rail

Load: front stack 0.81 kg, short rail with its devices 0.14 kg. Same case; yield 260 MPa, allowed 173 MPa. Largest stress 87 MPa, in the foot, forward: share 0.50. QB-01 rev C passes. At 3 g the bracket moves by 2.4 mm forward, at braking with 0.5 g by 0.4 mm. The smallest gap of the stack, 0.60 mm between its upper end clamp and a rivet nut of ELB-01, is to be made larger by the mechanical engineer.

## 4. Sheet thickness of OAMR2-ARCH-01

The part does not change. The calculation ARCH-01 holds for a sheet of 1.85 mm or more. A hot rolled sheet of 2.0 mm to EN 10051 can be 1.83 mm thick, and thinner in a wide strip; at 1.83 mm one of 144 load sets is 1.7 % above the project criterion (1.017 against 1.00). Part already made: used as it is when the measured sheet is 1.85 mm or more; below that, report the value before the upper module is mounted. Whether the drawing gets a limit of 1.88 mm is a question to the owner of the design (question SQ8-01).

## 5. OAMR2-WHB-02 with the lug bend of 97.5 mm (register entry OP-175)

The shorter lug bend (97.5 in place of 101.9 mm) lowers the section by 4.3 % and the section modulus by 8.4 %. The stress in the lug bend rises from 2.5 to 2.8 MPa, a share of 0.04. The shares of the entry (one path alone up to 1.34, both paths 0.70 or less) do not change, because they come from the strips of the foot flange, and its bend of 211.0 mm is the same. They were counted with a yield of 140 MPa and factor 2. With the sheet steel of the drawing (yield 235 MPa) the same stresses give 0.80 for one path alone and 0.42 for both. The rule of the entry stays: all eight screws of each bracket carry load and are tightened to the stated torque.

## 6. OAMR2-BASE-01 and ELB-01 (register entries OP-200 and OP-201)

- ELB-01, side load of 0.5 g: the bend carries 6.30 MPa for each kg on the bridge. Upper bound for the mass: every electrical device, the whole harness, the computer and the 24 V supply of the budget for B1 (15.4 kg), with ELB-01, ZB-01 and XB-01 themselves (2.2 kg), 17.6 kg in all. This gives 111 MPa. Allowed with factor 2 against the yield of 260 MPa of the drawing: 130 MPa. The bridge passes, whatever part of these devices stands on it.
- OAMR2-BASE-01, floor at the two end screws of OAMR2-WHB-01: the indication of the entry, 110 to 165 MPa in one sheet, was set against 70 MPa. With the steel of the drawing (235 MPa) and the criterion of the project (factor 1.5 against plastic collapse; a flat strip carries 1.5 times the moment of first yield) the share is at most 0.70. This is a strip and not a plate model, so the entry stays open until the check at rated load on the first robot. The washer rule of the entry stays.
- MEC-009, heat-set inserts: pull-out value, torque and smallest wall are to confirm by the maker of the insert. No value is on record.

## 7. Rear panel RIO-01 of the Thor option kit (proposed part, on hold)

Note 9 of its drawing takes a push of 50 N on one plug. This is an assumption. The panel gives 50.9 MPa at the weakest place (USB-C socket J81), and it reaches factor 1.5 against 235 MPa only at 154 N on one plug. So the result does not hang on the exact value of the assumption.

## 8. Sources

Masses of devices: data sheets and product pages of the makers (Siemens, Weidmueller, Phoenix Contact, Mean Well, EXSYS, StarTech, LAPP), each with its address in the calculation record of the design team. Thickness tolerances: ArcelorMittal, https://flateurope.arcelormittal.com/repository/fce/PDF-technical-chapters/Prcat_Toleranceandconversiontables.pdf, pages 3, 6 and 8. Bracket OAMR2-WHB-02: independent structural check of rev 4.5 and calculation Q28. Everything else: model and mass budget of this package.
