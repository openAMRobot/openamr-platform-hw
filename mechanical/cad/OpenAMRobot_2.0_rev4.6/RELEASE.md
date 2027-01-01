# OpenAMRobot 2.0 hardware release rev 4.6 issue 8 (interim release, PRELIMINARY, not for build)

| | |
|---|---|
| Package | rev 4.6 issue 8, model revision rev24 |
| Date of the package | 30 December 2026 |
| Kind of release | Interim release, PRELIMINARY, not for build. It is issue 7 with the corrections of issue 7 and the decisions of the owner of the design of 29 and 30 December 2026 built in. |
| Replaces | The extract of rev 4.6 issue 7 (28 December 2026) in this folder. Issue 7 stays in the git history and as the pre-release `hw-rev4.6-issue7`. |
| Licence | Hardware design files CERN-OHL-P-2.0, documents CC-BY-4.0, scripts MIT, see `LICENSING.md` in the repository root. For the bodies of bought components inside the full assembly STEP files see `NOTICE.md` in the repository root. |

## Status

Nothing in this release was built, wired, measured or powered by the design team. Every check named here is a
digital check of the CAD model and the documents. Tightening torques, fuse ratings and settings are design
values until a built robot confirms them. No part of the safety chain is described as tested or certified; the
test of the hardwired stop chain is a signed human test that is still to be done.

Do not build, wire or power a robot from these files before the open items below are closed. Documents of the
package carry the status line "Released for build, digital review only, not physically validated". That line is
the state word of the package for its released parts. For this public release the status on this page rules:
interim release, PRELIMINARY, not for build.

Role names in these documents, for example quality engineer, functional safety engineer, structural engineer or
senior electronics engineer, are roles of the AI-assisted design team (Claude). Where such a role checked, judged or
signed something, no person did it. The owner of the design and the electrical lead are persons; their statements are
named as theirs. No person has reviewed this issue yet.

## Read this first if you work with a robot, also one built from issue 7

1. **The arms have no holding brakes.** An arm falls when it has no power, and an emergency stop also takes the
   supply of the arms off. Before the supply is taken off, support each arm in the position it is in. Put the support
   in place from a safe side, with nobody under an arm or in the path of its fall. While an arm rests on a support,
   the lift, the wheels and the robot are not moved. How the arms are held is confirmed by the electrical lead.
2. **The arms can touch the body.** Both arms stay supported and without power, and nobody moves them by hand in any
   direction, until the electrical lead has confirmed the limits of joint 1 and joint 2 in writing and they are set
   for both arms: joint 2 between 1 and 167 degrees, joint 1 between -80 and 188 degrees (0 degrees with the arm
   hanging). These limits are calculated in the model and not measured on a robot. They do not hold for a robot with
   the Thor option kit (see below).
3. **Lift plug, pins 1 and 8: HOLD.** The papers of issue 7 name the pins 1 and 8 of the lift plug as the motor
   contacts. That is not certain: the maker papers contradict each other, and by one of them one of the two pins is a
   sensor output that would get 24 V. No voltage is put on the lift plug before the electrical lead has found and
   labelled the two motor wires with a meter on the delivered lift, named the positions in writing, and the paper is
   printed again. Until then a robot with the lift connected is not powered, also one built from issue 7.
4. **DIN rails R1 and R2 in the rear tower** carry the contactors and the safety relays. The guide of issue 7 allowed
   them to be fixed through slots; such a rail can shift (calculation, not tested). If the rails sit on slots, or you
   do not know for sure, do not power the robot before the electrical lead allows it in writing. Do not take covers off
   to look: parts inside are live also with -QS1 open. Do not touch the rail with a hand or a tool, do not tighten the
   screws and do not drill the rail in the robot. If it stands askew or has moved, do not power the robot and tell the
   electrical lead (OP-533).
5. **Six screws M8 x 35 under the arm post:** no source gives their tightening torque. New arms are not fitted before
   DOLD, the maker of the lift column, has named the torque and the joint is recorded as finished in the assembly
   record. If arms are fitted already: first support both arms, then take the supply off; the arms stay supported and
   without power, and nobody moves them (OP-535).
6. **Live parts with key switch -QS1 open.** Both battery packs, their leads and cable C99 up to breaker -Q17 stay
   live; the charge inlet and -Q17 can be live too. Treat as live: the cables C00, C01, C02, C04a, C04b, C11, C13 and
   C99 and the balance harness in U29. The order of a full switch-off is not written yet; the electrical lead gives it
   (OP-98). The label at the charging socket carries the sentence "Switch QS1 off before charging" beside this warning;
   no paper prints that sentence alone.

## What changed against issue 7

| Item | State in issue 8 |
|---|---|
| Wheel load | The maker ZLTECH confirmed 120 kg per pair of the motor wheels ZLLG80ASM250-L-B2 V1.01 in writing on 24 November 2026; the other figure on its drawing V1.00 is an error of that drawing. All payload limits use 120 kg per pair. The hold point of guide step 35 stays: no weight is added before the electrical lead has confirmed the rating (OP-217). |
| Payload limits | A1 8.2 kg (unchanged), B1 5.8 kg (issue 7: 6.2 kg), B1 with the Thor option kit 4.3 kg (issue 7: 4.6 kg). The robot is 0.35 kg heavier by the mass budget, most of it the new USB hub, the longer rear box and the two new parts at the lift column. |
| Drive bridge ZB-01 | HOLD. Issue 7 printed rev K as released, but six of its holes do not fit the devices. Rev L is drawn for review only. ZB-01 is not cut and is in no request set until ZLTECH sends the outline drawing V4.2 of the motor driver. A part of rev K or rev L is not made. |
| Breaker -Q20 with cable C16 | -Q20 is the Siemens 5SY4110-7 (C10, 10 A) and C16 is two single wires of 0.75 mm2. The two change only together. A 16 A breaker is never fitted with the new C16. |
| Cable C99 | New route from fuse F0 (robot side, same stud as C02) to breaker -Q17, 25 mm2, lug M6. It stays live with -QS1 open. Not cut before the electrical lead confirms it. |
| Safety path | No logic or connection of an E-stop, brake, contactor, watchdog, motor-enable, lift-permit or charge-inhibit function was authored or changed. Three changes that the owner approved on 29 December 2026 (wiring of the wheel brakes, stop and reset buttons without plugs, removal of the charge relay) are applied by the electrical lead in his cable list, not in this package (OP-513). |
| Distribution block -X1 | Weidmueller WPD 230 2X50/2X50 BN on a rail of 152 mm. New cable C114 from -X1 to -Q16, 25 mm2, PRELIMINARY. |
| USB hub | EXSYS EX-1274HMV (7 to 48 V DC) in place of the StarTech ST7300USBME. It hangs on the right wall of the rear box UPR-J01-R rev B; the hub plate HSP-01 leaves the assembly. Cable C27 is now the lead from the hub to the head camera. |
| Rear box UPR-J01-R and lid | rev B, PRELIMINARY: the right wall stands 45 mm further out. Printed, even for a trial, only after the delivered hub is measured and agrees with the drawing. Under the heads of the hub screws 2.4 mm of plastic remain where the project rule asks 4.0 mm (OP-120). |
| Lift box B | New body MEC-024-B rev T and shield retainer MEC-024-C rev B for the screw shield DFRobot DFR0060 (in place of the DFR0131). PRELIMINARY until the delivered shield and lever connectors are measured. |
| New printed parts | LFS-04 rev A (seat for the lift plugs in the lift base cover) and LFS-05 rev A (lead bar in front of the lift column), PRELIMINARY. LFS-04 is printed only after the two plugs of the lift lead are measured. |
| Breaker brackets | QB-01 rev C (front stack rail upright, second rail of 50 mm), PRELIMINARY. XB-01 stays rev D with a rail of 152 mm, PRELIMINARY. |
| Energy chain of the lift | The chain igus 2500.10.100.0 does not fit (loop 235 mm, 200 mm free). Candidate 2500.10.075.0 (loop 185 mm), not checked in the model. Proposed by the electrical lead, approved by the owner; until then MEC-013, UPR-J02 and UPR-J03-2 stay as in issue 7. |
| SB50 plugs | HOLD. The package keeps the colour set of issue 7 (charge inlet and charger lead grey, left arm red, right arm blue); BOM v5.8 of the electrical lead uses another set (charging red, left arm blue, right arm grey). Housings of one colour mate, so with mixed sets the charger plug fits an arm connector. The owner decided that the next issue uses the colours of BOM v5.8 in every paper. Until the electrical lead has confirmed the set and the connectors of the arms, no SB50 plug is bought or fitted. |
| Fan | The chassis fan and cable C33 are removed. The two cut-outs 36.7 x 222 mm in the base sheet BASE-01 are air vents and stay free. |
| Compute | Seeed reComputer Robotics J4011 with Jetson Orin NX 8 GB in every paper and both BOMs. |
| Arm post MEC-003 | rev D unchanged. The screws are calculated with the friction value of the maker of the thread locker LOXEAL 55-03 (about 0.10): 17 Nm, no usage limit. |
| USB cable lengths | The length rule counts the link speed at which the device runs, not the highest speed of the port. |
| Printed part drawings | The hole table and the STEP file differed at 15 places; the STEP file is right at all 15 and the drawings are corrected. Parts already made stay in use. |
| Purchased parts | Of the 72 purchased parts that were envelopes in issue 7, 31 are drawn in detail from the models or drawings of their makers. 41 keep the body of issue 7; the reasons stand in OP-536. |
| Thor option kit | HOLD. In the model the right gripper touches the rear panel RIO-01 inside the joint limits (joint 2 at 1 and 2 degrees, joint 1 from -46 to -32 degrees, lift from 0 to 100 mm). The antenna leads have no route, the kit cables run into ten other cables, and with the kit the breakers -Q16 to -Q20 cannot be reached by hand. |
| Sheet metal request set | Issue 18. ZB-01 and HSP-01 are not in it; XB-01 and QB-01 are in it for the price only and are not made. |

The full list of changes is
[`Change_list_rev4.6_issue7_to_rev4.6_issue8.csv`](Change_list_rev4.6_issue7_to_rev4.6_issue8.csv). A reader who holds
issue 6 reads [`Change_list_rev4.6_issue6_to_rev4.6_issue7.csv`](Change_list_rev4.6_issue6_to_rev4.6_issue7.csv)
first (taken over from the public extract of issue 7).

## What is released, preliminary or on hold

The state of every file is in `INDEX.csv` (columns: file, revision, status, bytes, sha256, note). In `INDEX.csv` the
word "interim" marks a document or list of this interim release that has no state of its own. Every made part that is
new, changed or not released has a row in [`Revision_table_rev4.6.md`](Revision_table_rev4.6.md). Test T13 of the
package reads one state for each of 102 parts of the change list: 77 released, 16 PRELIMINARY, 2 on HOLD and 7 removed.
"Released" is the state of a single part after the digital checks. It does not change the status of the whole release
at the top of this page.

| State | Items | Why |
|---|---|---|
| Released to make | 17 of the 20 sheet metal parts (not ZB-01, XB-01 and QB-01), the plates MEC-004 rev L and MEC-019 rev G, the arm post MEC-003 rev D, and the printed parts that carry the word Released in the revision table | Digital checks passed. 21 drawings were drawn again with the same letter; no dimension, hole, bend or tolerance of them changed. |
| HOLD | ZB-01, drive bridge with the motor driver | Six holes of rev K do not fit; the outline drawing V4.2 of ZLTECH is awaited. |
| HOLD | PT-01 rev E, insulating plate in front of the contactors | The delivered negative bar and fuse block are measured first. |
| HOLD | Lift plug, all of it | The pin assignment is measured on the delivered lift (warning 3). |
| HOLD | SB50 plugs | Two colour sets in the papers; the colour set and the arm connectors are confirmed by the electrical lead first. |
| HOLD | Thor option kit (rear panel RIO-01, antenna bracket ABB-01, shell), a proposal | The four reasons in the table above. |
| PRELIMINARY | QB-01 rev C and XB-01 rev D, breaker brackets | Places of the breakers and of -X1 confirmed by the electrical lead. |
| PRELIMINARY | MEC-024-B body rev T and lid rev N, MEC-024-C rev B, MEC-024-D rev A | The delivered DFR0060 and lever connectors are measured first. |
| PRELIMINARY | CBC-01 rev A, CAN board carrier | The delivered CAN board is measured first (OP-502). |
| PRELIMINARY | LFS-04 rev A and LFS-05 rev A | New parts; LFS-04 after the plugs of the lift lead are measured, LFS-05 after a trial print. |
| PRELIMINARY | UPR-J01-R rev B and UPR-J01-LID-R rev B | Printed only after the delivered hub is measured; screw seat 2.4 mm against the rule of 4.0 mm. |
| PRELIMINARY | The whole harness: cable list, cable route list, wire list, harness drawings, every cut length | 876 of 1048 rows of the harness check are open, 102 are worse than in issue 7. Nine cables are on HOLD for their cut length: C03, C61, C62, C64, C69, C70, C77, C78 and C86. |
| PRELIMINARY | Everything in `12_Electrical_drafts`, including `Electronics_and_wiring` | Drafts for the electrical lead, not a basis for making, cutting or wiring. |
| Waits | MEC-013, UPR-J02 and UPR-J03-2 | They hold the energy chain of the lift, whose type is not approved. |
| Waits | Six screws DIN 7500 M8 x 35 under the arm post | Torque from DOLD; guide step 42 is not started (OP-535). |
| Waits | Hub motors | Not fitted before they arrive and are measured. |

If a part is made or bought already: made again, but only after the written release of the new revision, are QB-01
(rev B is no longer used), the body MEC-024-B and the retainer MEC-024-C. A drive bridge ZB-01 of rev K is not fitted.
A rear box UPR-J01-R rev A with the plate HSP-01 stays while the robot has the old hub. Not bought any more: the hub
StarTech ST7300USBME, the block WPD 100, the shield DFR0131, the breaker 5SY4116-7, the terminal 5ST3768 and the cover
Blue Sea 2719. The sheet "Parts already bought" of the mechanical BOM says what to do with a piece that is bought
already.

## Electronics and wiring

The electrical papers of this issue are in [`12_Electrical_drafts`](12_Electrical_drafts/): battery pack, BMS and
charger specification, protection schedule, wire list, harness drawings and steps, terminal schedule and label lists.
The BOM and the cable list follow BOM v5.8 and cable list draft 4 of the electrical lead. The folder
[`12_Electrical_drafts/Electronics_and_wiring`](12_Electrical_drafts/Electronics_and_wiring/) is kept as the record of
issue 7 and was not updated for issue 8; where it differs from the issue 8 papers, those papers hold (its README names
the known differences). All of it is PRELIMINARY.

Firmware values that are not merged: CAN pins PB8 and PB9 of the lift controller (draft PR #30 of the firmware
repository) and the low battery stop of the base controller at 24.0 V (firmware PR #97). No connection row of this
package changes before they are merged.

## Payload limits

| Configuration | Limit for both arms together |
|---|---|
| A1 | 8.2 kg |
| B1 | 5.8 kg |
| B1 with the Thor option kit (kit on HOLD) | 4.3 kg |

The limits are figures of the mass budget, not of a weighed robot, calculated with 120 kg per pair of the motor wheels
(written confirmation of the maker). They are confirmed by weighing the first built robot of each configuration; the
limit with the kit only by weighing a robot with the kit fitted.

## Configurations

- A1, the standard build: Seeed reComputer Robotics J4011 with Jetson Orin NX 8 GB under the electronics bridge.
- B1, a reserved option: Jetson AGX Thor Developer Kit on the same carrier plate, with its own DC-DC converter.
- Thor option kit, an option on B1 and a proposal on HOLD: rear I/O panel on the lift column with USB-C, Ethernet and
  DisplayPort feed-throughs and a bracket for two external Wi-Fi antennas. Its model and papers are in
  `17_Release_documents`.
- Tablet set, Wi-Fi kit, head light and Thor are options per robot; which robot gets which option stands in the BOM of
  the electrical lead.

## Result of issue 8

| Gate | Result |
|---|---|
| Release tests of the package | 11 of 11 passed (T01 and T04 to T13) |
| One source for every value | Sheet metal documents: 2139 values, 0 fail |
| Interference A1 and B1, full model | FAIL 0. 378 rows are pairs of the PRELIMINARY harness, open and listed |
| Overlaps inside the drawn harness | 130 open in A1 and 118 in B1; 110 and 98 of them are different cables that cross, among them the stop cables C18 and C19 and the reset cable C20. The electrical lead decides how C18, C19 and C20 are laid; the harness is not made before his answer (OP-530) |
| Independent audit against issue 7 | 469 FAIL rows (issue 7: 467): 42 rows are new and 40 left. All 42 were read one by one: 25 are old remarks at a new place, 8 got another name, 8 were there before but are seen for the first time, 1 is a reading error of the audit. None is a new real error |
| Old terms | 309 new places with words of earlier issues, all read: 308 are numbers, records of earlier issues or negations; 1 minor error in OP-321, fixed in the next issue |
| Geometry | Only the named parts changed against issue 7 |
| Unfold and DXF | 20 of 20 sheet metal parts within the limit |
| Print | Drawings of the printed parts: 471 checks, 0 fail |
| Fasteners | The fasteners of the BOM equal the bodies of the model: 1015 in A1, 1023 in B1 |
| Fit check of the whole assembly | 677 rows, 88 flagged (issue 7: 659 and 80), see OAMR2-DOC-033 in `11_QA` |
| Harness | 876 of 1048 rows open, each with its owner and its reason; 102 worse than in issue 7. Cables nearer than 5 mm to a fastener: 13 in A1 and 13 in B1 (issue 7: 16), 12 with the Thor option kit |

## Open items that block the build

| No | Question | Who decides | Until the answer |
|---|---|---|---|
| 1 | Limits of joint 1 and joint 2 of both arms (warning 2, OP-516) | Electrical lead, in writing | Arms supported and without power, nobody moves them |
| 2 | Which wires of the lift plug go to the motor (warning 3, OP-510) | Electrical lead, measured on the delivered lift | The lift plug is not connected |
| 3 | SB50 plugs: the colour set of BOM v5.8 (decided by the owner for the next issue) and the connectors of the arms (OP-511) | Electrical lead, in writing | No SB50 is bought or fitted |
| 4 | Type of the energy chain of the lift (OP-517) | Proposed by the electrical lead, approved by the owner | Chain, separators, its cables and MEC-013, UPR-J02, UPR-J03-2 wait |
| 5 | Outline drawing V4.2 of the motor driver for ZB-01 (OP-512) | ZLTECH | ZB-01 is not made |
| 6 | DIN rails R1 and R2 on slots (warning 4, OP-533) | Electrical lead, in writing | Such a robot is not powered |
| 7 | Torque of the six screws M8 x 35 under the arm post (OP-535) | DOLD | Arms are not fitted, guide step 42 is not started |
| 8 | Distance of the other cables to the stop cables C18, C19 and the reset cable C20 | Electrical lead | The harness is not made |
| 9 | How and in which switched-off state the breakers -Q16 to -Q20 are switched; in the model they cannot be reached by hand with the cables in place (OP-527) | Electrical lead | The wiring is not released |
| 10 | Cut lengths of the nine cables on HOLD | Electrical lead, measured on the devices | These cables are not cut |
| 11 | Driving with the charger connected: the hardware does not prevent it, there is a label only | Owner and electrical lead | With the charger connected the robot is not switched on or moved |
| 12 | Cover of the charge inlet: the inlet can be live with -QS1 open and the maker calls the cover a dust cover only | Electrical lead | The inlet is treated as live; its contacts are not touched |
| 13 | Heating of the USB hub in the rear box (OP-30), with the switch-off temperature of the test (OP-113) | Electrical lead and owner | The lid of the rear box is not screwed on |

Also open: the rating of the motor wheels on record for the electrical lead (OP-217, warning for guide step 35); the
screws of the arm bases J1_A into the MISUMI nuts (OP-524: the thread reserve at 6.0 Nm is not proven; on built robots
these screws are not loosened, tightened or changed); the screw of the chain bracket UPR-J02 (OP-529: its temperature is
measured at the first warm run).

## Contents

| Folder or file | Content |
|---|---|
| `00_Start_here` | Cover and document index, how to use the package, release notes |
| `01_Full_assembly` | STEP of the full robot in configurations A1 and B1 (zipped), body manifest, STEP contents |
| `02_Printed_parts` | STL, 3MF and STEP of the printed parts, one drawing per part, 3D printing guide |
| `03_Sheet_metal_parts`, `04_Aluminium_plates`, `05_Other_made_parts` | STEP per made part, machining notes of the plates |
| `06_BOM` | Mechanical BOM rev 4.6 and electrical BOM as public exports (xlsx and csv per sheet), with the fastener list, the cable list and the sheet "Parts already bought" |
| `07_Drawings_and_DXF` | Drawing (PDF) and flat pattern (DXF) of every sheet metal part and plate, the sheet metal set as one PDF, the drawing and DXF index |
| `08_Assembly_guide` | Assembly guide rev 4.6 and the 3D printing guide |
| `09_Renders` | Pictures of the CAD model |
| `10_Service` | Service notes, replacement instructions, spare parts list, packing list |
| `11_QA` | First power-on and commissioning (DOC-030), measurement sheets of the held parts (DOC-032), fit check (DOC-033), bench gates, validation checklist, test results |
| `12_Electrical_drafts` | Drafts: battery pack, BMS and charger specification (DOC-031), protection schedule, wire list, harness drawings and steps, terminal schedule. PRELIMINARY. |
| `12_Electrical_drafts/Electronics_and_wiring` | Record of issue 7: device and connector tables, views, wiring diagrams, note on the CAN boards, generator scripts. PRELIMINARY. |
| `13_Calculations` | Calculation notes, including the check at rated load and the support conditions of the wheel mounts, the MEC-003 arm post check with its addenda, mass and centre of gravity |
| `14_Software_handoff`, `15_Role_reviews` | Frames for the software, reviews by role |
| `17_Release_documents` | Cable route list (PRELIMINARY), rear cable passage check, change lists of this and the earlier issues, Thor option kit papers and model (HOLD) |
| `18_Plates_set` | The set for the CNC shop: drawings, DXF and STEP of the aluminium plates. The files are the same as in `04_Aluminium_plates` and `07_Drawings_and_DXF`. |
| `Change_list_*`, `Change_note_*` | Change lists and change notes from rev 3.0 to rev 4.6 issue 8 |
| `Release_review_rev4.6.md`, `Fact_sheet_rev24.md`, `Traceability_matrix_rev4.6.csv` | Release review, fact sheet, traceability matrix |
| `README.md` | The README of the package itself |

## Public extract

This folder is a public extract of the internal package. The differences are:

- BOM: no prices. The exports have no columns on supplier, order, shop or state of purchase, and no sheet of open
  order points. They keep part number, maker, description, quantity and a link to the maker or distributor page.
- Names of persons and companies of the project are replaced by roles (for example "the design owner",
  "the electrical lead"). Files changed this way are marked in the note column of `INDEX.csv`.
- Commercial supplier papers and order data are named neutrally; no technical value changes by it. A PDF whose md
  source was edited this way is rendered again from the edited md and marked in `INDEX.csv`.
- Left out: the open points register (DOC-003: md, pdf, xlsx), the PDF of the release notes (DOC-002; the md is here),
  the DIN rail placement proposal, the work packs and the file checksums of the internal package. In
  `17_Release_documents`: the PDF copies of DOC-030, DOC-031 and DOC-032 and of the change lists that are the same
  files as papers of `11_QA`, `12_Electrical_drafts` and of this folder, and the PDF of the change list of issue 6 to
  issue 7 (its csv is here). The PDF of the change list of issue 7 to issue 8 is not published; its csv is here.
  Numbers of the form OP-123 and Q8-12 in the documents refer to the open points register and the question sheet,
  which are internal.
- The two copies of the 3D printing guide: the filter found two number sequences of a dimension table (a value +0.30
  and the next value) that match the pattern of a phone number. They were read and are dimensions.
- Work packs, order papers, question sheets and correspondence are not part of the extract.

### Bodies of purchased components

Purchased parts are shown by the detailed models of their makers where a model is on hand. Some maker files carry
terms that restrict copying (battery switch, fuse and negative stud bar of Blue Sea Systems, breakers and pin busbars
of Siemens, contactors of ABB, wrist cameras of Arducam). Their bodies are in the full assembly STEP files and the
pictures as in issue 7. If a maker objects, the body of that file is replaced by a link to the maker's download, see
`NOTICE.md` in the repository root. The replacement in the models and pictures is planned for the next issue.

## Large files

The repository does not use Git LFS and no file here is above 50 MB. The complete sets are assets of the
pre-release [`hw-rev4.6-issue8`](https://github.com/openAMRobot/openamr-platform-hw/releases/tag/hw-rev4.6-issue8).
These links work after the owner publishes the pre-release, which happens after this change is merged.

| Asset | Content |
|---|---|
| [OpenAMRobot_2.0_package_rev4.6_issue8_2026-12-30_public.zip](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue8/OpenAMRobot_2.0_package_rev4.6_issue8_2026-12-30_public.zip) | This folder as one archive |
| [OpenAMRobot_2.0_plates_set_rev4.6_issue8_2026-12-30_public.zip](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue8/OpenAMRobot_2.0_plates_set_rev4.6_issue8_2026-12-30_public.zip) | Aluminium plates set |
| [OpenAMRobot_2.0_RFQ_sheet_metal_rev24_issue18_2026-12-30_public.zip](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue8/OpenAMRobot_2.0_RFQ_sheet_metal_rev24_issue18_2026-12-30_public.zip) | Sheet metal request set issue 18, without the cover letter |

The zip files are built from the filtered files of this extract; their sha256 values are in the release notes. The
electronics layout book and the harness design proposal of issue 7 stay assets of the pre-release `hw-rev4.6-issue7`.

## Update for the next issue

1. Replace the changed files of this folder with those of the public extract of the next package and regenerate
   `INDEX.csv`.
2. Update the status at the top and the tables "What is released, preliminary or on hold", "Payload limits",
   "Result" and "Open items" above.
3. Add one entry to `CHANGELOG.md` in the repository root.
