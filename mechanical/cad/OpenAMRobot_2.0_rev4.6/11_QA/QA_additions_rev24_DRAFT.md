# QA additions for rev24 (DRAFT)

Status: DRAFT for the electrical lead. Not released. Not for powered work.
Date: 17 Dec 2026, package rev 4.4, configurations A1 and B1. No test of this list has been run. rev24 exists as model and documents only.

These checks are added to the acceptance list (`Acceptance_tests_rev24.md` in this folder). The test IDs are proposed, do not collide with that list as of 17 Dec 2026, and are to be confirmed. The method is an outline. Every pass criterion is set by the electrical lead; the column "Reference" gives the value from a datasheet or from the electrical review that the lead may use.

Marks: [DS] datasheet with URL, [DOC] project document, [EST] estimate of the review.

Gate rule, unchanged: any powered work needs the stop circuit approved by the electrical lead and QA-ST-01 signed.

---

## 1. Added checks

| ID (proposed) | Check | Configuration | Method outline | Reference | Pass criterion (set by the lead) | Gate |
|---|---|---|---|---|---|---|
| QA-EL-03 | CAN termination, each bus | all (B1 after finding E-17 is closed) | Power off. Battery disconnected. Measure the resistance between CAN_H and CAN_L on each bus at a point that can be reached: arm L bus (can0), arm R bus (can1), and the base buses (CAN1 to the traction driver, CAN3 to the lift). Record each value. For the J4011: termination switches set before the unit is screwed to the carrier. | 60 ohm for two 120 ohm terminations in parallel [EST, review 3.4] | ____ ohm, tolerance ____ | before power |
| QA-EL-04 | Ten cold starts on the C10 breaker | A1: J4011 behind C10. B1: RSD-300B-24 behind C10. | Breaker 5SY4110-7 as fitted. Real lengths of C14 and C14a or C43. Bus at the highest voltage the lead allows. Ten starts from cold, each by plugging J-CMP with the bus live and each by switching the bus on with J-CMP mated. Current probe on the input. Record peak and duration. Inspect and measure the fuse afterwards. | RSD-300B-24 inrush 45 A typical [DS-RSD300]. J4011 inrush not stated. | fuse intact after ____ starts; peak below ____ A for ____ ms | G1, bench |
| QA-EL-05 | Arm bus current and returned energy, direct supply | A1, B1 | One arm on a bench supply at 24 V, then on a supply that does not absorb current, with the planned brake resistor circuit. Current probe and scope on the supply lead. Maximum payload. Fastest motion, fastest stop, fastest lowering, hold at full reach. Record continuous current, peak current, peak duration and the highest bus voltage. Bench only; the arm supported against falling. | Estimate 150 W continuous, 600 W peak per arm [EST]. Breaker C13 per arm (5SY4113-7). Supplier range 15 to 32 V (brief). Motor phase currents: 20 A rated and 50 A peak for the largest motor [DS]. | continuous below ____ A, peak below ____ A for ____ s, bus voltage below ____ V | G1, bench |
| QA-EL-06 | USB 3 link at full length | all | Final cables at full length through riser and chain, with the chosen option at R-SIG. Stream from both ZED Mini for 30 min with the lift cycling and the arms moving. Log dropped frames and the kernel log. Record the negotiated link speed of each camera. | Review suggestion: zero dropped frames, no USB re-enumeration [EST, review 3.5]. Path today 3.1 to 3.8 m against a 3 m rule [EST, DOC]; 2.9 to 3.5 m of route from the harness data (wiring draft, finding H-04). | dropped frames ____, re-enumerations ____, link speed ____ | G2; earlier on the bench with the cable set |
| QA-EL-07 | CAN FD data phase on the J401 | A1 | can0 and can1 with the final cable lengths and the arms connected. 1 Mbit/s nominal with 2 Mbit/s data, then 5 Mbit/s data. Arms moving, traction running. Read the error counters of both ends. | 5 Mbit/s on the J401 transceivers is not confirmed from a Seeed document (brief). | error frames ____ in ____ min at each bit rate | G1, bench; G2 on the robot |

---

## 1a. Mechanical and harness checks carried over from the earlier packages

The full rows are in `Acceptance_tests_rev24.md`. They are listed here because the harness checks need the electrical lead.

| ID | Check | Configuration | Short method | Pass criterion | Gate |
|---|---|---|---|---|---|
| QA-M-34 | reComputer M3 screw penetration, measured before the first fit | A1 | Depth of the four nut bores of the unit, thickness of the carrier under the screw heads, screw length; penetration = screw length minus seat thickness minus any gap | 2.5 to 3.5 mm (proposed), at least 0.5 mm short of the bore depth; limit 4.0 mm | bench |
| QA-M-35 | Rivet nut pull and spin check on a sample | all | 5 nuts per size in coupons of the real sheet, set with the production tool; spin torque and pull load recorded | no spin below 1.5 times the joint torque (proposed); pull limit to be set from manufacturer data | sheet shop, before the series |
| QA-M-36 | Tie slot deburr check | all | 16 slots 5 x 2 (8 pairs) in the ELB-01 deck, tie eyes of CAR-01, tunnels of CS-01; fingertip, cloth, and a tie pulled to and fro (3.6 x 200 at the deck, 2.5 x 100 at eyes and saddles) | no burr, no cut on the tie, coating intact | incoming inspection |
| QA-H-02 | Every cable fixed, no free span over 150 mm | all | Follow every cable; measure the free length between fixing points and at each device end | every cable fixed; no span and no pigtail over 150 mm | before power |
| QA-H-04 | Tie at T4 under the base of the RSD-300B-24 | B1 | With the supply bolted down (4 x ISO 7380-1 M4 x 12, washers in place): look into the 1.4 mm gap under the base at X 200, Z -30 with a torch; pull the tie lightly from below the deck; measure the gap with a feeler gauge beside the tie | the tie moves freely and is not pinched or cut; the supply sits on all four washers and does not rock; gap 1.4 mm nominal | dry build, first B1 unit |
| QA-H-03 | Edge protection (grommet strip) | all | Check the strip at both deck side slots, the deck cable opening, the U-cut window, the rear flange edge of ELB-01 where the spine passes, the bridge front legs, the top of the ZB-01 web and both passages of the cable window of TW-02 rev K (Panduit GEE55N-C) | strip present and seated at all eight places; no cable on bare sheet | before power |

## 1b. Rows added to the acceptance list in package rev 4.4

The full rows are in `Acceptance_tests_rev24.md`, section 6a. They are mechanical checks and service trials. None of them tests the stop circuit. The rows marked with the electrical lead need a value or a release from him.

| ID | Check | Value and source | Open value, owner |
|---|---|---|---|
| QA-M-37 | Heat-set inserts M3 x 5.7 of the lift-top enclosure | 2 in UPR-J01-F; flush or up to 0.2 mm below, none proud (guide step 41) | none; 11 in UPR-J01-R, 13 in the enclosure (decision W1-24) |
| QA-M-38 | Screws on printed PETG, first tightening | M3 0.2 Nm, M4 0.35 Nm, M5 0.75 Nm, assumed (decision W1-17); 17 of the 23 screws by torque driver, 4 by L hex key and spring balance, 2 seated without a torque reading (guide steps 42 and 49) | tool for the 6 screws the torque driver does not reach (OP-104); mechanical design owner |
| QA-M-39 | Second tightening after the first warm run | checklist of the guide; when and how are proposals (decision W1-17) | who, record (open points register OP-33), allowed loss; mechanical design owner |
| QA-M-40 | Joint line of the two modules, lid seam | no step (guide step 42); seam 0.10 to 0.80 mm (decision W1-20) | largest step; mechanical design owner |
| QA-M-41 | Emergency stop in the front lid, mechanical check | head moves and latches, 39.5 mm above the lid (guide step 49); function by QA-ST-01 | collar torque; electrical lead |
| QA-M-42 | Studs of PT-01 flush on the underside | no head proud, no stud turns (guide step 22); thin nuts M6 4.0 Nm, M5 2.4 Nm (decision W2-23) | both values to confirm; electrical lead |
| QA-M-43 | Trial of the cartridge path | 22 mm back, 22 mm up; width 154.6 +0.2 / -0.5; gap 0.70 mm bare, 0.50 to 0.58 mm coated (decision W3-10); model values of the independent sweep 0.700, 1.000 and 3.127 mm | none |
| QA-M-44 | Edge strip on the TW-02 window | Panduit GEE55N-C, 75 mm and 86 mm, ends 0.5 to 1.5 mm short of rail R2 (guide step 23) | none |
| QA-M-45 | Bare seat of HSB-01 | 69 x 51 mm, every edge +/-1 (decisions W2-20, W2-22) | none |
| QA-M-46 | Regeneration resistor HS100, hold point | bracket only in guide step 27; resistor after the release (decision W2-23) | compound, film thickness, mounting torque, release (open points register OP-27, OP-96, OP-76); electrical lead |
| QA-M-47 | USB hub on the hub plate HSP-01 (only for robots with the rear box UPR-J01-R rev A; robots with rev B have the hub EXSYS EX-1274HMV on the printed wall and no hub plate: row QA-M-53 of the acceptance tests) | air gap plate to enclosure at least 3 mm all round (nominal smallest 3.35 mm); hub free of the enclosure (nominal 5.0 mm); 0.15 Nm (outside screws: not the general M3 value) and 0.4 Nm at most, assumed (decisions W1-24, W1-26) | hole pattern, thread and depth of the hub (HOLD); torque of the standoff from its data sheet; mechanical design owner |
| QA-M-48 | Screen supply in the front module | two floor rails, 2 cable ties (guide step 44) | strain relief length to confirm on the unit |
| QA-M-49 to QA-M-52 | Service trials: upper module and cover, cartridge, lift-top enclosure, rear panel and HS100 | records of the real access, no pass limit | isolation method before any trial on a robot with a connected battery; riser connection before QA-M-49 on a wired upper module (open points register OP-89); electrical lead |
| QA-M-53 | Temperature at the hub seat on the first unit | reference, calculated, at 9.5 W hub loss and 40 C ambient: pillar face 64 C, foot ring 62 C, plate 78 C, hub case 79 C, joint insert boss 69 C; limit of the print 68 C (decision W1-25) | expected values (open point OP-113) |

Proposed, scope to confirm by the electrical lead: QA-ST-01 is repeated after any work that opened the front lid of the lift-top enclosure, moved cable C19 or separated the riser connection (replacement instructions, section 0.1). The riser connection is not defined; whether C19 has a plug at the riser or is one unbroken cable is open (open points register OP-89).

QA-M-33: the riser connection is not defined (OPEN, owner: electrical lead; open points register OP-89). The service documents up to rev 4.3 named three riser connectors (R-PWR-L red, R-PWR-R blue, type SB50, and R-SIG); the model shows two envelopes, R-PWR and R-SIG, with the type open; number and type to confirm by the electrical lead. HOLD: no SB50 plug is bought or fitted from this paper before one colour set is confirmed. The list of the electrical lead of 29 Dec 2026 uses another set (charging red, left arm blue, right arm grey). Housings of one colour mate: with mixed sets the charger plug fits an arm connector. This paper keeps the set of issue 7: charge inlet and charger lead grey, left arm red, right arm blue.

QA-H-02 cannot pass with the harness as drawn: on paper 29 of 39 cables (A1) and 31 of 40 (B1) have a span over 150 mm (`Wiring_and_fixing_rev24_DRAFT.md`, section 4.2).

Material for these checks: the BOM gets one row for grommet strip (edge protection profile for 1.2 mm and 2 mm sheet). Cable ties: 3.6 x 200 mm at the 8 deck slot pairs, 2.5 x 100 mm at the tie eyes and the cable saddles.

The pass values marked "proposed" here and in the acceptance tests, and the torque values of the replacement instructions, are proposals to be confirmed. They are not approved values.

---

## 2. Existing tests touched by rev24

| ID | Update needed | Reason |
|---|---|---|
| QA-EL-02 | Method for the RSD-300B-24 to be issued by the lead (output voltage with C44 unplugged, then boot). Add: which end of the unit is the input. The model shows both leads at one end; the data sheet text puts them at opposite ends (wiring draft, finding H-01). | Thor supply changed [DOC FACTS]; finding E-07. |
| QA-T-01 | Runs at full compute load. B1: add the case of the RSD-300B-24 and the deck beside it. | Mean Well gives full load to 55 C when the unit is bolted to a metal plate [DOC brief]. |
| QA-D-01 | Record the configuration as A1 or B1. Label every breaker of the breaker block with its circuit (breaker map of the electrical lead). | Two configurations [DOC brief]. |
| QA-H-01 | The cable list of rev24 is PRELIMINARY, in package rev 4.4 as in rev 4.3: five cables are not routed above R-SIG. The harness rework of the rev 4.4 round is deferred (open points register OP-42); the list is not a basis for cutting cables. | Wiring draft, section 7. |
| QA-EL-01 | If a chassis bond is decided: add the bond resistance rows and the removal of the bond link before the insulation test. | Findings E-01, E-10. Limit set by the lead; review reference 0.1 ohm [EST]. |

---

## 3. Stop and reset

No stop-chain test is designed here. The stop and reset test is template `QA-ST-01_stop_and_reset_test_TEMPLATE.md`. Its expected cells are filled from the approved circuit by the electrical lead.

The template is not edited in package rev 4.4; the package build copies it unchanged from the template set of the earlier packages into the 11_QA folder of the released package. Open points on it for the electrical lead (trade review electrical assembly, finding 16): its header listed the withdrawn configurations A2 and B2 in package rev 4.3 (the package build of rev 4.4 writes A1 / B1 into the header); it has one signature line where the acceptance list asks for two signatures; it has no rows for the bench checks of Architecture E section 8, and that section is in a document of the electrical lead that is not part of this package. The template QA-EL-01 has three empty rows and names no circuit. This draft does not rewrite either template.

---

## 4. Sources

| Key | Source |
|---|---|
| DS-RSD300 | https://manuals.plus/mean-well/rsd-300-series-railway-single-output-dc-dc-converter-manual |
| Review | electrical review of model rev24 (project record), sections 2.4, 3.4, 3.5, finding E-17 |

## History (superseded, for reference only)
- Withdrawn in package rev 4.1: the configurations A2 and B2 with two DDR-480B-24 arm supplies, because the supply may only stand upright on a rail and the bay is too low for that; the bay temperature test with arm load (former QA-T-02) and the purchase test for the converters go with them.
