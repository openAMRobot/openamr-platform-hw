# OpenAMRobot 2.0 hardware release rev 4.6 issue 7 (interim release, PRELIMINARY, not for build)

| | |
|---|---|
| Package | rev 4.6 issue 7, model revision rev24 |
| Date of the package | 28 December 2026 |
| Kind of release | Interim release, PRELIMINARY, not for build. The final rev 4.6 round follows after the input of the electrical lead (cables, feed block, breaker layout, terminal schedule). |
| Replaces | `mechanical/cad/OpenAMRobot_2.0_rev23/` (package rev 3.0 issue 2, 14 December 2026), removed from the tree in the same change. It stays in the git history. The extract of rev 4.6 issue 6 (26 December 2026) was never released and is replaced by this issue. |
| Licence | Hardware design files CERN-OHL-P-2.0, documents CC-BY-4.0, scripts MIT, see `LICENSING.md` in the repository root. For the bodies of bought components inside the full assembly STEP files see `NOTICE.md` in the repository root. |

## Status

Nothing in this release was built, wired, measured or powered by the design team. Every check named here is a
digital check of the CAD model and the documents. Tightening torques, fuse ratings and settings are design
values until a built robot confirms them. No part of the safety chain is described as tested or certified; the
test of the hardwired stop chain is a signed human test that is still to be done.

Do not build, wire or power a robot from these files before the open items below are closed in the final
rev 4.6 round. Documents of the package carry the status line "Released for build, digital review only, not
physically validated". That line is the state word of the package for its released parts. For this public
release the status on this page rules: interim release, PRELIMINARY, not for build.

Role names in these documents, for example quality engineer, independent safety reviewer, structural engineer, senior
electronics engineer or senior mechanical design engineer, are roles of the AI-assisted design team (Claude). Where
such a role checked, judged or signed something, no person did it. The owner of the design and the electrical lead are
persons; their statements are named as theirs. No person has reviewed this issue yet.

## What changed against issue 6

| Item | State in issue 7 |
|---|---|
| Adapter plate MEC-004 | rev L (rev K before). Two more countersunk holes; the plate is fixed to the lift top with six screws DIN 7500 form M M8 x 35. A plate made to rev K is reworked by drilling and countersinking the two holes and is never fitted again with four screws. The plate is released. Its joint to the lift is not confirmed until the maker of the lift has answered six questions (OP-503 to OP-508: torque, use of all six channels, free depth, pull-out strength, meaning of the thread depth, direction of the bending values). |
| Control cartridge ELP-R | rev 10 (rev 9 before). Six screw holes opened to 4.0 mm and 5.7 mm, twelve bosses for three CAN board carriers. A part printed from the files of rev 9 or of an earlier revision is not used: it is printed again at rev 10. |
| Lift box A MEC-024-A | rev T (rev S before). Four bosses for one CAN board carrier. A part printed from the files of rev S or of an earlier revision is not used: it is printed again at rev T. |
| CAN board carrier CBC-01 | New printed part, rev A, PRELIMINARY. One design for the four places. It is not printed before the delivered CAN board is measured (OP-502). The two board holes in the files are nominal; after the measurement the design team confirms the files or issues a new revision. |
| CAN boards | KAmod CAN TJA1051 on all four places, see [`CAN_board_change_2026-12-27.md`](12_Electrical_drafts/Electronics_and_wiring/CAN_board_change_2026-12-27.md). |
| Charging | Manual only: a person plugs the charger into the SB50 inlet (PWR-019). Wireless charging was removed and is not planned for a later version. WARNING: both battery packs are live at all times. Treat as live, also with key switch -QS1 open, breaker -Q17 off and fuse F0 out: the charge inlet, breaker -Q17, the cables C00, C01, C02, C04a, C04b, C11, C13 and C99, and the balance harness in U29 (`10_Service/Replacement_instructions_rev24.md`, section 0.1, fact 3). No dead state is defined yet: the electrical lead names it in writing (OP-98). (The wording of the warning is PRELIMINARY until the electrical lead confirms it.) The base sheet BASE-01 rev R13 is unchanged. |
| Host link | Ethernet. In A1: cable C106 from the Jetson to the NUCLEO-H723ZG. The serial lead C25 was removed. In B1 the landing port on the Thor is to confirm by the electrical lead. |
| USB | The hub stays in the lift-top enclosure and both cameras plug into it. The camera leads C27 and C49 were removed. C40 is one certified USB 3 cable for energy chains, at most 3 m long, without a coupler; its type is to confirm by the electrical lead. |
| Cut lengths | The wire list prints a cut length per cable. All of them are PRELIMINARY; no cable is released for cutting. |
| Harness routes | Cable to fastener pairs under 5.0 mm: 15 in A1 and 15 in B1 (issue 6: 21 per build). The rest stay open rows; nothing was waived. |
| Arm post MEC-003 | rev D unchanged. The calculation has an addendum, see below. |
| Payload limits | B1 6.2 kg (issue 6: 6.3 kg), B1 with the Thor option kit 4.6 kg (issue 6: 4.8 kg), A1 unchanged. |
| Thor option kit | The Wi-Fi antennas move to a new bracket ABB-01 rev A (proposal) on the left side of the lift column. The kit stays on HOLD for four reasons, see below. |
| Sheet metal request set | Issue 17: the drawings, DXF and STEP files are those of issue 16, unchanged. The set PDF, the parts list and the README were made again. |

No logic of an E-stop, brake, contactor, watchdog, motor-enable, lift-permit or charge-inhibit function was
authored or changed. The full list of changes is
[`Change_list_rev4.6_issue6_to_rev4.6_issue7.csv`](Change_list_rev4.6_issue6_to_rev4.6_issue7.csv).

## What is released, preliminary or on hold

The state of every file is in `INDEX.csv` (columns: file, revision, status, bytes, sha256, note).
In `INDEX.csv` the word "interim" marks a document or list of this interim release that has no state of its own.
Every made part that is new, changed or not released has a row in
[`Revision_table_rev4.6.md`](Revision_table_rev4.6.md). Test T13 of the package reads one state for each of
100 items, made parts and documents together: 86 released, 12 PRELIMINARY and 2 on HOLD.
Made parts that are not released: CBC-01, MEC-024-B, MEC-024-C, MEC-024-D, QB-01 and XB-01 PRELIMINARY; HSP-01 and PT-01 on HOLD.
"Released" is the state of a single part after the digital checks. It does not change the status of the whole
release at the top of this page.

| State | Items | Why |
|---|---|---|
| Released | All made parts that are not named below, including MEC-003 rev D (arm post), MEC-004 rev L, ELP-R rev 10 and MEC-024-A rev T | Digital checks passed. MEC-003 (see below), ELP-R and MEC-024-A await physical validation. |
| PRELIMINARY | CBC-01 rev A, CAN board carrier | Not printed before the delivered CAN board is measured and the design team has confirmed the files (OP-502). |
| PRELIMINARY | XB-01 rev D, bracket of the DIN rail of the power distribution block | Termination of the 25 mm2 feed open. No hole tolerance was found in the documents of the maker of the rivet nut; the tolerance on the drawing is ours. |
| PRELIMINARY | QB-01 rev B, angle of the breaker rail | Placement of the breaker block waits for the final input of the electrical lead. |
| PRELIMINARY | Lift box B printed parts: MEC-024-B body rev S and lid rev N, MEC-024-C rev A, MEC-024-D rev A | Wait for measurement of the delivered items. |
| PRELIMINARY | Harness as a whole: cable list, cable route list, wire list, harness drawings, every cut length | Many check rows of the harness are still open. |
| PRELIMINARY | Everything in `12_Electrical_drafts`, including `Electronics_and_wiring` | Drafts for the electrical lead, not a basis for making, cutting or wiring. |
| HOLD | HSP-01 rev B, hub plate | Hole pattern and thread of the delivered USB hub are confirmed on the delivered unit first. |
| HOLD | PT-01 rev E, insulating plate | Mounting hole diameters of the delivered fuse block and negative stud bar are confirmed on the delivered parts first. |
| HOLD | Thor option kit (rear I/O panel RIO-01, antenna bracket ABB-01 rev A, shell), a proposal | Four reasons: (1) the right arm touches the rear panel RIO-01 in the model (OP-497); (2) the antenna lead has no route and no lead that fits; (3) the kit cables do not fit the trunk, the lane and the riser that they share with the cables of the standard build, so the kit cannot be built as modelled; (4) the drawing of ABB-01 was not checked by a second person. |
| HOLD | Hub motors and assembly guide step 35 (hub motor wheels) | The motors are held until they arrive and are measured. The maker document for the rating of 120 kg per pair of motor wheels is missing (OP-217). |

Not confirmed: tightening torque and screw pattern of the joint between the lift-top plate and the lift column (OP-503 to OP-508); the plate itself is released. With the arms to one side the roll moment is 0.80 of the dynamic value of the data sheet; with the other reading of the directions the pitch moment with the arms forward is 1.18 of it.

## Electronics and wiring

The electrical documents of this issue are in
[`12_Electrical_drafts/Electronics_and_wiring`](12_Electrical_drafts/Electronics_and_wiring/): device table, connector
table, views, wiring diagrams, the note on the CAN boards and the generator scripts. The electronics layout book
and the harness design proposal (PDF) are assets of the pre-release, see "Large files". All of it is PRELIMINARY.

## MEC-003 arm post

MEC-003 rev D is released by calculation and awaits physical validation. The joint uses 4 screws
ISO 10642 M8 x 30, class 10.9, tightened to 17 Nm, in the M8 end threads (24 mm deep) of the profile.
Issue 7 adds an addendum for two load cases and for the friction of the thread locker. With the friction value
that the maker of the thread locker prints (about 0.10) the joint does not open in the load case to the front
(1.71) or about a diagonal (1.21), needed 1.0, and the least strength row is 1.78, needed 1.5. The torque stays
17 Nm and no usage limit is written. The verdict rests on that one printed value: above a friction of 0.113
(diagonal) or 0.139 (front) the joint can open at the load of the calculation. The check on the first build,
recorded before an arm is fitted, stays; it cannot show the clamp force. Note 12 of drawing MEC-003 was written
for issue 6: since issue 7 the plate is MEC-004 rev L with six screws M8 x 35, and for the plate its own drawing
holds.

Papers in `13_Calculations`:
[`MEC-003_arm_post_fixing_check_issue6.md`](13_Calculations/MEC-003_arm_post_fixing_check_issue6.md),
[`MEC-003_arm_post_fixing_addendum_issue7.md`](13_Calculations/MEC-003_arm_post_fixing_addendum_issue7.md) and
[`Independent_check_of_the_calculations_issue7.md`](13_Calculations/Independent_check_of_the_calculations_issue7.md).

## Payload limits

| Configuration | Limit for both arms together |
|---|---|
| A1 | 8.2 kg |
| B1 | 6.2 kg |
| B1 with the Thor option kit (kit on HOLD) | 4.6 kg |

The limits are figures of the mass budget, not of a weighed robot. They are to be confirmed by weighing the
first built robot of each configuration. They are computed with 120 kg per pair of motor wheels, a statement of
the owner of the design; the maker drawing on record prints a maximum load of 100 kg per 2 sets. The question is
open (OP-217). With 100 kg in the least favourable case every payload limit would be 0 kg.

## Configurations

- A1, the standard build: Jetson Orin on the J401 carrier (Seeed reComputer Robotics J4011 in the model; D-01
  named the Orin NX 8 GB) under the electronics bridge; module and carrier SKU to be confirmed.
- B1, a reserved option: Jetson AGX Thor Developer Kit on the same carrier plate, with its own DC-DC converter.
- Thor option kit, an option on B1 and a proposal on HOLD: rear I/O panel on the lift column with USB-C,
  Ethernet and DisplayPort feed-throughs and a bracket for two external Wi-Fi antennas. It is not part of
  the A1 and B1 models; its model and papers are in `17_Release_documents`.

## Result of issue 7

Package rev 4.6 issue 7 is released as an interim digital review package. It is issue 6 with the decisions of the owner of the design of 27 and 28 December 2026 built in.

| Gate | Result |
|---|---|
| Release tests of the package | 11 of 11 passed (T01 and T04 to T13) |
| One source for every value | Sheet metal documents: 2159 values, 0 fail. Zipped request set: 2199 values, 0 fail |
| Audit against issue 6 | 0 new FAIL rows against issue 6, both audited with the same rules. The 467 FAIL rows of issue 6 are still there, see `Release_review_rev4.6.md` |
| Interference A1 and B1, full model | FAIL 0 (3601 bodies in A1, 3604 in B1). 431 pairs of the PRELIMINARY harness are open and listed |
| Interference of the Thor option kit | HOLD. The right arm touches the rear panel RIO-01 (OP-497), and the kit cables touch or cut parts of the standard build; every contact is listed in the kit papers |
| Unfold and DXF | Flat area test: 21 of 21 sheet metal parts within the limit |
| Print | Drawings of the printed parts: PASS 397, FAIL 0, OPEN 0. Wall table: 36 of 36 rows accepted by rule |
| Fasteners | The fasteners of the BOM equal the bodies of the model: 1013 in A1, 1021 in B1 |
| Old terms | The quality engineer judged every place that the search lists in the package: 0 places to correct |
| Harness tool | 3 FAIL rows in A1 and 7 in B1, all known from issue 6, each with its owner and its reason. The harness is PRELIMINARY |

The interface audit has two new rules in this issue. The quality engineer checked both, and the audit of issue 6 was run again with them. Rule 7: an inside corner of a frame, a concave arc of less than half a circle that does not hold the axis of the screw, is no hole of that screw. By the rule before, 4 rows on the lift frame next to the screws M8 x 35 of MEC-004 read FAIL; in the model the least distance from screw to frame in these rows is 2.500 mm at every stroke. Rule 8: a screw DIN 7500 form M forms its own thread, so the screw channel of the lift profile is no clearance hole when at least three ribs of the channel reach into the nominal diameter of the screw. By the rules before, 18 rows at these screws read FAIL.

### Open items of issue 7

1. Final input of the electrical lead: cables, feed block, breaker layout, terminal schedule, XB-01, QB-01.
2. CAN boards: board thickness, component height and hole positions of the delivered board (before CBC-01 is
   printed, OP-502), supply, level of the SLNT input, fitting of the loose header, article of the mating bus plug.
3. Physical validation of the MEC-003 arm post joint on the first build; answers of the maker of the lift on the
   joint of the plate MEC-004 to the lift top (OP-503 to OP-508).
4. Held parts: measurement after delivery.
5. Rating of the pair of motor wheels: 120 kg (owner of the design) against 100 kg per 2 sets (maker drawing), OP-217.
6. Cable C40: no maker was found that lists such a cable in one piece of 2.6 m to 3.0 m.
7. Thor option kit: the four reasons of its HOLD in the table above.
8. Arm sweep in the model: each arm touches the fixed profile of the lift column at two end positions of joint 2,
   at -10 degrees with joint 1 from -45 to -10 degrees and at 190 degrees with joint 1 from 135 to 170 degrees
   (OP-509). The robotics engineer decides before an arm is moved. No hardware change and no software limit is
   made for it here.
9. Harness: open rows of the harness tool, cable to fastener pairs under 5.0 mm, first article of every cut length.

## Contents

| Folder or file | Content |
|---|---|
| `00_Start_here` | Cover and document index, how to use the package, release notes |
| `01_Full_assembly` | STEP of the full robot in configurations A1 and B1 (zipped), body manifest, STEP contents |
| `02_Printed_parts` | STL, 3MF and STEP of the printed parts, one drawing per part, 3D printing guide |
| `03_Sheet_metal_parts`, `04_Aluminium_plates`, `05_Other_made_parts` | STEP per made part, machining notes of the plates |
| `06_BOM` | Mechanical BOM rev 4.6 and electrical BOM v5.6 as public exports (xlsx and csv per sheet), with the fastener list and the cable list |
| `07_Drawings_and_DXF` | Drawing (PDF) and flat pattern (DXF) of every sheet metal part and plate, the sheet metal set as one PDF, the drawing and DXF index |
| `08_Assembly_guide` | Assembly guide rev 4.6 and the 3D printing guide |
| `09_Renders` | Pictures of the CAD model |
| `10_Service` | Service notes, replacement instructions, spare parts list, packing list |
| `11_QA` | First power-on and commissioning (DOC-030), measurement sheets of the held parts (DOC-032), fit check (DOC-033), bench gates, validation checklist, test results |
| `12_Electrical_drafts` | Drafts: battery pack, BMS and charger specification (DOC-031), protection schedule, wire list, harness drawings and steps. PRELIMINARY. |
| `12_Electrical_drafts/Electronics_and_wiring` | New in issue 7: device and connector tables, views, wiring diagrams, note on the CAN boards, generator scripts. PRELIMINARY. |
| `13_Calculations` | Calculation notes, including the MEC-003 arm post check with its addendum and the independent check, mass and centre of gravity |
| `14_Software_handoff`, `15_Role_reviews` | Frames for the software, reviews by role |
| `17_Release_documents` | Cable route list (PRELIMINARY), rear cable passage check, change lists of the earlier issues, Thor option kit papers and model (HOLD) |
| `18_Plates_set` | The set for the CNC shop: drawings, DXF and STEP of the three aluminium plates. The files are the same as in `04_Aluminium_plates` and `07_Drawings_and_DXF`. |
| `Change_list_*`, `Change_note_*` | Change lists and change notes from rev 3.0 to rev 4.6 issue 7 |
| `Release_review_rev4.6.md`, `Fact_sheet_rev24.md`, `Traceability_matrix_rev4.6.csv` | Release review, fact sheet, traceability matrix |
| `README.md` | The README of the package itself |

### Mapping to the planned folder structure

The repository keeps its existing tree. When the planned structure is introduced, the files map as follows.

| Planned place | Files of this release |
|---|---|
| `1-overview/release.md` | This file |
| `2-base/design/mechanical` | `01_Full_assembly`, `03_Sheet_metal_parts`, `04_Aluminium_plates`, `05_Other_made_parts`, `13_Calculations` |
| `2-base/design/electrical` | `12_Electrical_drafts` |
| `2-base/design/wiring` | `12_Electrical_drafts/Electronics_and_wiring`, harness files of `12_Electrical_drafts`, cable route list in `17_Release_documents` |
| `2-base/parts` | `06_BOM` |
| `2-base/make` | `02_Printed_parts`, `07_Drawings_and_DXF`, `18_Plates_set` |
| `2-base/build` | `08_Assembly_guide`, `10_Service` |
| `2-base/test` | `11_QA` |
| `3-upper` | Arm post and lift box parts are in the folders above; there is no separate tree yet |
| `4-changes` | Change lists and change notes of this folder, `CHANGELOG.md` in the repository root |

## Public extract

This folder is a public extract of the internal package. The differences are:

- BOM: no prices. The exports have no columns on supplier, order or state of purchase. They keep part number, maker,
  description, quantity and a link to the maker or distributor page. The two columns "Length for purchasing"
  of the cable sheet give a length in mm. Lines of the electrical BOM that a decision of issue 7 touches keep the
  cells of BOM 7.17-K v5.5.2 and carry a flag for the electrical lead in the column "Note of v5.6".
- Names of persons and companies of the project are replaced by roles (for example "the design owner",
  "the electrical lead"). Files changed this way are marked in the note column of `INDEX.csv`.
- Commercial supplier papers and order data are named neutrally; no technical value changes by it.
- Left out, 9 files: the open points register (DOC-003: md, pdf, xlsx), the PDF of the release notes (DOC-002; the md is
  here), three electrical drafts (DIN rail placement, loose parts, Y32 relay interface), and the second PDF copies of
  DOC-030 and DOC-031 in `17_Release_documents` (the papers are in `11_QA` and `12_Electrical_drafts`). Numbers of the
  form OP-123 in the documents refer to the open points register.
- The result file of test T10 carries the result and the number of the search strings (143).
- Corrections of wording. No value changes by them, except the PRELIMINARY cut length of C00, which follows the wire
  list. The files are marked in `INDEX.csv`. These corrections are made in the public copies; the next issue of the
  package takes them over.
  - One line of the release notes (DOC-002) and of the change note from rev 4.5 to rev 4.6 is worded as in the
    register of decisions: the RS-485 lead of the BMS is marked "not used in 2.0".
  - The same two papers, the release review and the traceability matrix call the rear panel RIO-01 of the Thor option
    kit released in the internal package. That is wrong: it is a proposed part of a kit on HOLD, and no drawing of it
    is released for build. The copies here say "the panel RIO-01 (proposed, not released)".
  - The replacement instructions name every cable that is treated as live with key switch -QS1 open and fuse F0 out;
    the paper on wiring step by step points to that list. Step 28 of the assembly guide says that the battery packs are
    always live.
  - The README names the battery packs and the cables that are treated as live.
  - The cut length of cable C00 in the battery specification and in the wiring and fixing draft follows the wire
    list: PRELIMINARY 420 mm. That draft now says at its head that the wire list of issue 7 holds for every cut length.
  - Two papers of `14_Software_handoff` now say that the readme of the removed wireless charger stated 28.4 V before
    openamr-platform-hw#56, which removes this value.
- Work packs, order papers and correspondence are not part of the extract.
- The line ids, the allocation field and the overlay code of the Thor option kit start with TK from this issue on.
  The change list of this issue carries the table of the old and the new codes; history entries keep the old codes.

## Large files

The repository does not use Git LFS and no file here is above 50 MB. The complete sets are assets of the
pre-release [`hw-rev4.6-issue7`](https://github.com/openAMRobot/openamr-platform-hw/releases/tag/hw-rev4.6-issue7).
These links work after the owner publishes the pre-release, which happens after this change is merged.

| Asset | Content |
|---|---|
| [OpenAMRobot_2.0_package_rev4.6_issue7_2026-12-28_public.zip](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue7/OpenAMRobot_2.0_package_rev4.6_issue7_2026-12-28_public.zip) | This folder as one archive |
| [OpenAMRobot_2.0_plates_set_rev4.6_issue7_2026-12-28_public.zip](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue7/OpenAMRobot_2.0_plates_set_rev4.6_issue7_2026-12-28_public.zip) | Aluminium plates set |
| [OpenAMRobot_2.0_RFQ_sheet_metal_rev24_issue17_2026-12-28_public.zip](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue7/OpenAMRobot_2.0_RFQ_sheet_metal_rev24_issue17_2026-12-28_public.zip) | Sheet metal request set issue 17, without the cover letter |
| [Electronics_layout_book_rev4.6_issue7_A1.pdf](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue7/Electronics_layout_book_rev4.6_issue7_A1.pdf) | Electronics layout book, configuration A1, PRELIMINARY |
| [Harness_design_proposal_rev4.6_issue7_A1.pdf](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue7/Harness_design_proposal_rev4.6_issue7_A1.pdf) | Harness design proposal, configuration A1, PRELIMINARY |

The zip files are built from the filtered files of this extract; their sha256 values are in the release notes.

## Update for the final rev 4.6 round

1. Replace the changed files of this folder with those of the public extract of the final package and regenerate
   `INDEX.csv`.
2. Update the status at the top and the tables "What is released, preliminary or on hold", "Payload limits" and
   "Result" above.
3. Add one entry to `CHANGELOG.md` in the repository root.
4. Attach the new zip files to a new pre-release and update the links.
