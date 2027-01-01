# OpenAMRobot 2.0 chassis: design package rev 4.6 issue 8

| | |
|---|---|
| Package | OpenAMRobot_2.0_package_rev4.6_issue8_2026-12-30 |
| Product | OpenAMRobot 2.0 mobile manipulator, chassis and upper module, model rev24 |
| Configurations | A1 Orin Base (standard build); B1 Thor Base (reserved option) |
| Revision and date | 4.6 issue 8, 2026-12-30 |
| Status | Released for build, digital review only, not physically validated. Exceptions (state column of the change list: 2 rows HOLD, 34 rows PRELIMINARY): PT-01 rev E HOLD, ZB-01 rev L HOLD, CBC-01 rev A PRELIMINARY, LFS-04 rev A PRELIMINARY, LFS-05 rev A PRELIMINARY, MEC-024-B body rev T and lid rev N PRELIMINARY, MEC-024-C rev B PRELIMINARY, MEC-024-D rev A PRELIMINARY, QB-01 rev C PRELIMINARY, UPR-J01-LID-R rev B PRELIMINARY, UPR-J01-R rev B PRELIMINARY, XB-01 rev D PRELIMINARY; the harness is PRELIMINARY and no cable is released for cutting; the harness documents and the other PRELIMINARY papers are listed in the change list |
| Sheet metal RFQ | OpenAMRobot_2.0_RFQ_sheet_metal_rev24_issue18_2026-12-30.zip (issue 18, a full set that replaces every earlier issue (issues 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 and 17)); separate archive |
| Sheet metal material | Material of the sheet steel parts (order of the owner of the design of 20 Dec 2026 on sheet steel and the arch calculation), line on the drawings by sheet thickness: 1.0 and 1.2 mm: HC260LA (EN 10268), SPFC390 or SPFC440 (JIS G3135), choice among these three grades not critical, EN 10204 3.1 certificate required; 2.0 mm: S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required. Steel parts of 2.0 mm thickness are S235JR (EN 10025-2) or SS400 (JIS G3101); if neither can be supplied, HC260LA (EN 10268) is approved for them, in the order of preference S235JR, SS400, HC260LA; steel parts of 1.0 mm and 1.2 mm thickness are cold-rolled HC260LA (EN 10268) with a guaranteed minimum yield of 260 MPa transverse and 240 MPa in the rolling direction, because S235JR is not produced below about 1.5 mm; accepted alternatives for the 1.0 mm and 1.2 mm parts are SPFC390 and SPFC440 (JIS G3135) with a specified minimum yield point of 235 MPa and 265 MPa on the transverse test piece, and the choice among these three grades is not critical for these parts; SPCC (JIS G3141) is not accepted, because its standard specifies no minimum yield and it cannot be used for a strength-checked part. An EN 10204 3.1 certificate is required for every sheet, and the choice of the steel grade changes neither the thickness nor the geometry of any part. Every sheet steel part carries the next revision letter because the material line of its drawing changed; no cut part changes with it. |
| Replaces | package rev 4.5 issue 3 of 20 December 2026 in full; it also replaces issue 7 (28 December 2026), issue 6 (26 December 2026), issue 5 (25 December 2026) and issue 4 (24 December 2026) of package rev 4.6, each delivered to the owner of the design, in full and issue 3 of package rev 4.6 (22 December 2026; prepared for the fabricator with the sheet metal request issue 13; whether it was received is not on record) in full; issues 1 and 2 of package rev 4.6 (21 December 2026; released to the owner of the design, not distributed to the fabricator) are superseded |
| Issued by | Botshare Ltd, Limassol, Cyprus |

## Approval
| Role | Name | Date | Signature |
|---|---|---|---|
| Prepared | Claude for Botshare Ltd | 2026-12-30 | |
| Checked | owner: to be assigned by the design owner | | |
| Approved | the design owner | | |

> Digital release: nothing in this package was built, printed, bent, coated, assembled or powered by Botshare Ltd for this revision. First-part inspection, trial prints and the first build are the physical validation (open points register OP-19, OP-20).

> How far the build can go today: assembly guide, page with this name. The platform can be built today only up to step 4, action 2, because the drive bridge ZB-01 is on HOLD.

> Every role name in the papers of this package (engineer, reader, checker, reviewer) is a role of the AI-assisted design team. No person has reviewed this issue.

> WARNING: LIVE PARTS WITH KEY SWITCH -QS1 OFF. Both battery packs are live at all times and cannot be switched off. The charge inlet and breaker -Q17 can be live with key switch -QS1 off; breaker -Q17 off is no dead state of the charge path. Treat these cables as live also with -QS1 open and fuse F0 out: C00, C01, C02, C04a, C04b, C11, C13, C99 and the balance harness in U29. The dead state is to be named by the electrical lead (open point OP-98).

## Status words and states
Two sets of words are used in this package; they answer two different questions.
- State of a made part: released, HOLD or PRELIMINARY. It says whether the part may be made from this package. It stands in the title block of the drawing, in the change list, in the mechanical BOM and in the sheet metal request, the same word in every document.
- Status word of a change of rev 4.6: Verified design, Implemented change, Prototype candidate, Awaiting physical validation or Production-approved. It says how far a change of this revision has come. As used in this package: Verified design = checked on the model, on maker documents or by calculation, never on hardware; Implemented change = worked into the model, the drawings or the documents of this package; Prototype candidate = a proposal that is built once and confirmed by the electrical lead before the fleet is bought; Awaiting physical validation = can only be closed on the bench or on the first robot; Production-approved = not used, nothing is Production-approved in this revision. Every change of rev 4.6 carries exactly one of these words in the release notes and in the change note.
- The two sets do not replace each other. A part can be released while a change around it is a Prototype candidate (the part may be made, the change is not yet confirmed on hardware). A part on HOLD or PRELIMINARY is not made before its written release, whatever the status word of the change is: in this revision the four printed parts of lift box B (MEC-024-B body and lid, MEC-024-C, MEC-024-D) have the state PRELIMINARY: their files are in the package for review and are not printed before the delivered shield DFR0060 is measured at bench gate 1; status of this change: Prototype candidate (prototype set; bench gates 1 to 7 before any further use). CBC-01 rev A (CAN board carrier, printed) is PRELIMINARY and not printed before the delivered board KAmod CAN TJA1051 is measured (OP-502). The two board holes dia 2.6 in the files are nominal; their final place follows from the positions measured on the delivered unit (measurement sheet OAMR2-DOC-032): the design team then confirms the files or issues a new revision.

<pagebreak>
## Document index
| Document no. | Title | Location in the package |
|---|---|---|
| OAMR2-DOC-000 | Cover sheet and document index | 00_Start_here/OAMR2-DOC-000_Cover_and_document_index_rev4.6.pdf |
| OAMR2-DOC-001 | How to use this package | 00_Start_here/OAMR2-DOC-001_How_to_use_this_package_rev4.6.pdf |
| OAMR2-DOC-002 | Release notes 4.5 to 4.6 and 3.0 to 4.6 | 00_Start_here/OAMR2-DOC-002_Release_notes_rev4.6.pdf |
| OAMR2-DOC-003 | Open points register | 00_Start_here/: OAMR2-DOC-003_Open_points_register_rev4.6.pdf, OAMR2-DOC-003_Open_points_register_rev4.6.xlsx |
| OAMR2-MMP-A1 / -B1 | Full assembly STEP, configurations A1 and B1 | 01_Full_assembly/ |
| - | Listing of the bodies of the released STEP with name and colour, configuration A1 | 01_Full_assembly/STEP_contents_A1.csv |
| - | Listing of the bodies of the released STEP with name and colour, configuration B1 | 01_Full_assembly/STEP_contents_B1.csv |
| per part | Printed parts: drawing, STEP, STL and 3MF of each printed body; 47 part numbers, 51 printed bodies (a part number with more than one body counts once), of them 18 new or changed in rev 4.6 and 33 carried from package rev 4.5 | 02_Printed_parts/ (51 parts, 204 files) |
| OAMR2-DOC-011 | 3D printing guide | 02_Printed_parts/OpenAMRobot_2.0_3D_printing_guide_rev4.6.pdf |
| per part | Sheet metal parts STEP | 03_Sheet_metal_parts/ (20 parts) |
| per part | Aluminium plates STEP | 04_Aluminium_plates/ |
| - | Machining notes for the aluminium plates (rev 4.6) | 04_Aluminium_plates/Machining_notes_aluminium_plates_rev4.6.md |
| per part | Other made parts STEP | 05_Other_made_parts/ |
| OAMR2-DOC-012 | Mechanical BOM (its sheets "Fasteners" and "Rivet nuts and inserts" are the fastener list of this package) | 06_BOM/OpenAMRobot_2.0_mechanical_BOM_rev4.6.xlsx |
| - | Electrical BOM v5.6, proposal of the design team (workbook, the same table as csv, rows that differ from the electrical BOM v5.4) | 06_BOM/: ebom_v5.6_proposal.xlsx, ebom_v5.6_proposal.csv, ebom_v5.6_changes.csv |
| - | Purchase list of rev 4.6: parts that are new or changed (text and table; preparation only) | 06_BOM/: procurement_list.md, procurement_list.csv |
| per part | Drawings and DXF of sheet parts and plates (a drawing that is carried without a change keeps the title block of the package it was drawn in, with the request issue of that package; its revision letter is the valid one: rule 2 of "How to use this package") | 07_Drawings_and_DXF/ |
| - | Index of the drawings and DXF: one row per made part with part number, title, revision, state, drawing, DXF, STEP and folder | 07_Drawings_and_DXF/Drawing_and_DXF_index_rev4.6.csv |
| OAMR2-SM-SET | Sheet metal parts list and coating plan | 07_Drawings_and_DXF/OpenAMRobot_2.0_sheet_metal_set_rev24.pdf |
| OAMR2-DOC-010 | Assembly guide | 08_Assembly_guide/OpenAMRobot_2.0_assembly_guide_rev4.6.pdf |
| - | Renders | 09_Renders/ |
| - | Service: spare parts list and packing list (carried from rev 4.5; checked line by line against the mechanical BOM, the change list and the parts of rev 4.6 in issue 2, decision A12 of the owner of the design of 21 December 2026; the two rows that the check left open are closed in issue 3, the charger from the component list of the electrical lead and the screws of the DIN rails from the model (decision A8 of the owner of the design of 22 December 2026; section 6c of the spare parts list and section 5b of the packing list)); replacement instructions (carried from rev 4.5; not part of that check, open points register OP-172) | 10_Service/ |
| - | Service notes for package rev 4.6: exchange without soldering (Prototype candidate, not a tried procedure) | 10_Service/Service_notes_rev4.6.md |
| - | QA: acceptance tests, templates, test results | 11_QA/ |
| - | Bench gates 1 to 7 of the solderless decision: preparation, steps and acceptance criteria (rev 4.6; no gate was run) | 11_QA/bench_gates.md |
| - | Validation checklist of package rev 4.6 (text and table) | 11_QA/: validation_checklist.md, validation_checklist.csv |
| - | Solder audit of package rev 4.5 issue 3 (working paper of work package 1) | 11_QA/Solder_audit_rev4.6.md |
| OAMR2-DOC-030 | First power-on and commissioning (new in issue 4; decision A3 of the owner of the design of 23 December 2026) | 11_QA/: First_power_on_and_commissioning_rev4.6.md, First_power_on_and_commissioning_rev4.6.pdf |
| OAMR2-DOC-032 | Measurement sheets for the held parts (new in issue 4; decision A6 of the owner of the design of 23 December 2026) | 11_QA/: Measurement_sheets_held_parts_rev4.6.md, Measurement_sheets_held_parts_rev4.6.pdf |
| OAMR2-DOC-033 | Fit check report of the whole assembly, A1 and B1 (new in issue 4; point G2 of addendum 1 of the owner of the design of 24 December 2026) | 11_QA/: Fit_check_rev4.6.pdf, Fit_check_rev4.6.xlsx |
| OAMR2-DOC-020 | Wiring step by step (DRAFT) | 12_Electrical_drafts/: Wiring_step_by_step_rev4.6.md, Wiring_step_by_step_rev4.6.pdf |
| OAMR2-DOC-021 | Protection schedule (DRAFT) | 12_Electrical_drafts/: Protection_schedule_rev4.6_DRAFT.md, Protection_schedule_rev4.6_DRAFT.pdf |
| OAMR2-DOC-022 | Cable list per configuration (DRAFT) | 12_Electrical_drafts/Cable_list_rev24_per_configuration_DRAFT.xlsx |
| OAMR2-DOC-023 | Harness routing findings of the rev 4.4 round (DRAFT, study, history; not released for build) | 12_Electrical_drafts/: Harness_routing_findings_rev4.6_DRAFT.pdf, Harness_routing_findings_rev4.6_DRAFT.md |
| - | Harness specification of rev 4.6: the wire list, the label lists, the labelling standard, the formboards and the cable list per configuration are together the harness specification of this package (PRELIMINARY: not released for cutting or building) | 12_Electrical_drafts/: Wire_list_rev4.6.md, Wire_list_rev4.6.xlsx, Wire_list_rev4.6_A1.csv, Wire_list_rev4.6_B1.csv, Label_list_A1.csv, Label_list_B1.csv, Labelling_standard_rev4.6.md, Formboard_H1_A1.pdf, Formboard_H1_B1.pdf, Formboard_H2_A1.pdf, Formboard_H2_B1.pdf, Formboard_H3_A1.pdf, Formboard_H3_B1.pdf, Formboard_H5_A1.pdf, Formboard_H5_B1.pdf, Formboard_H6_A1.pdf, Formboard_H6_B1.pdf, Formboard_H7_A1.pdf, Formboard_H7_B1.pdf, Cable_list_rev24_per_configuration_DRAFT.xlsx |
| - | Harness documents of rev 4.6: cable_list (OAMR2-DOC-022) (6 files) | 12_Electrical_drafts/: Label_list_A1.csv, Label_list_B1.csv, Wire_list_rev4.6.md, Wire_list_rev4.6.xlsx, Wire_list_rev4.6_A1.csv, Wire_list_rev4.6_B1.csv |
| - | Harness documents of rev 4.6: wiring (OAMR2-DOC-020) (55 files) | 12_Electrical_drafts/: Formboard_H1_A1.pdf, Formboard_H1_A1.svg, Formboard_H1_B1.pdf, Formboard_H1_B1.svg, Formboard_H2_A1.pdf, Formboard_H2_A1.svg, Formboard_H2_B1.pdf, Formboard_H2_B1.svg, Formboard_H3_A1.pdf, Formboard_H3_A1.svg, Formboard_H3_B1.pdf, Formboard_H3_B1.svg, Formboard_H5_A1.pdf, Formboard_H5_A1.svg, Formboard_H5_B1.pdf, Formboard_H5_B1.svg, Formboard_H6_A1.pdf, Formboard_H6_A1.svg, Formboard_H6_B1.pdf, Formboard_H6_B1.svg, Formboard_H7_A1.pdf, Formboard_H7_A1.svg, Formboard_H7_B1.pdf, Formboard_H7_B1.svg, Harness_steps_A1.json, Harness_steps_B1.json, Labelling_standard_rev4.6.md, Routing_arch_A1.png, Routing_arch_B1.png, Routing_chain_A1.png, Routing_chain_B1.png, Routing_floor_lanes_A1.png, Routing_floor_lanes_B1.png, Routing_front_bay_A1.png, Routing_front_bay_B1.png, Routing_lift_boxes_A1.png, Routing_lift_boxes_B1.png, Routing_lift_top_A1.png, Routing_lift_top_B1.png, Routing_rear_tower_A1.png, Routing_rear_tower_B1.png, Terminal_schedule_rev4.6_A1.csv, Terminal_schedule_rev4.6_B1.csv, step_H1_A1.png, step_H1_B1.png, step_H2_A1.png, step_H2_B1.png, step_H3_A1.png, step_H3_B1.png, step_H5_A1.png, step_H5_B1.png, step_H6_A1.png, step_H6_B1.png, step_H7_A1.png, step_H7_B1.png |
| - | Bench test of the lift actuator before wiring, fabricator item E5 (DRAFT) | 12_Electrical_drafts/Lift_actuator_bench_test_E5_rev4.6_DRAFT.md |
| - | Lift box B, solderless build: wiring table pin by pin, analysis, electrical sequence, fallbacks, bench checks (working paper of work package 2) | 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md |
| - | Lift box B for the solderless build: mechanical design of the printed box (working paper of work package 2) | 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md |
| - | Lift box B: dimensions of the parts (working paper of work package 2) | 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md |
| - | Y32 package and H723 loose parts: Finder relay interface, PA3 divider, 3.3 V rail, analysis on data sheet values (working paper of work package 3) | 12_Electrical_drafts/Y32_relay_interface_analysis_rev4.6.md |
| - | Harness and loose parts: replacements that need no soldering, harness part (working paper of work package 4) | 12_Electrical_drafts/Harness_replacements_rev4.6.md |
| - | Loose parts: replacements that need no soldering (working paper of work package 4) | 12_Electrical_drafts/Loose_parts_replacements_rev4.6.md |
| - | Placement proposal for the new DIN modules, input of the model (working paper of work package 5) | 12_Electrical_drafts/DIN_rail_placement_proposal_rev4.6.md |
| - | Lift controller: notes on the port of the firmware to the NUCLEO-G491RE; analysis, no firmware was changed (working paper of work package 6) | 12_Electrical_drafts/G491RE_port_notes_rev4.6.md |
| - | DIN rail layout of rev 4.6 (DRAFT) | 12_Electrical_drafts/layout_rev4.6.pdf |
| OAMR2-DOC-031 | Battery pack, BMS and charger specification (new in issue 4; decision A4 of the owner of the design of 23 December 2026) | 12_Electrical_drafts/: Battery_pack_BMS_and_charger_specification_rev4.6.md, Battery_pack_BMS_and_charger_specification_rev4.6.pdf |
| - | First-build check at rated load of the wheel mounts and the two support conditions of OAMR2-WHB-01 (package rev 4.6; design change 6 and decision A9 of the owner of the design of 21 December 2026; the paper keeps its file name) | 13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md |
| - | Lift base plate MEC-019 rev G with the lift column at BP000 and at BP050: strength check (package rev 4.6; design change 7 of the owner of the design) | 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md |
| - | Parts that carry the lift base plate MEC-019 at BP000 and at BP050: arch top of OAMR2-ARCH-01, MEC-022, clamp screws (package rev 4.6; addendum to the strength check of MEC-019 rev G) | 13_Calculations/BP050_support_structure_strength.md |
| - | Arch top sheet of OAMR2-ARCH-01 behind the lift base plate MEC-019, build position BP000: calculation note ARCH-01, issue 2 (package rev 4.6; order of the owner of the design of 20 Dec 2026) | 13_Calculations/ARCH-01_calculation_issue2.md |
| - | Calculation addendum of package rev 4.6 issue 8: masses and payload limits, brackets XB-01 and QB-01, sheet thickness of OAMR2-ARCH-01, four entries of the open points register | 13_Calculations/Calculation_addendum_issue8.md |
| - | Calculation addendum of package rev 4.6 issue 7: arm post fixing MEC-003, lift top joint MEC-004, masses and payload limits, rating of the motor wheel pair, screw seats on ELP-R | 13_Calculations/MEC-003_arm_post_fixing_addendum_issue7.md |
| - | Independent check of the calculations of package rev 4.6 issue 7 | 13_Calculations/Independent_check_of_the_calculations_issue7.md |
| - | Arm post MEC-003: calculation of the fixing of the post at its lower end (package rev 4.6 issue 6; open points register OP-395); for that joint it replaces MEC-003_arm_post_check.md | 13_Calculations/MEC-003_arm_post_fixing_check_issue6.md |
| - | Independent check of the calculation of the arm post fixing (package rev 4.6 issue 6) | 13_Calculations/Independent_check_of_the_calculations_issue6.md |
| - | Arm post MEC-003 (extrusion MISUMI HFSB6-6060): first check of strength and stiffness with the section data of the maker (package rev 4.6 issue 4; decision A1 of the owner of the design of 23 December 2026); record of issue 4, replaced for the lower joint of the post by MEC-003_arm_post_fixing_check_issue6.md | 13_Calculations/MEC-003_arm_post_check.md |
| - | Centre of gravity of the whole robot, A1 and B1, old and new (package rev 4.6 issue 4): first calculation, not validated; no released check uses it; no tip-over proof, wheel load split or use limit is derived from it | 13_Calculations/Centre_of_gravity_of_the_robot_first_calculation.md |
| - | Calculation WHB-01, issue 7: OAMR2-WHB-01 at 2.0 mm with the load cases of the owner of the design | 13_Calculations/WHB-01_calculation_issue7.md |
| - | Calculation Q27: fixing of the four castors, 16 screws M6 x 16 | 13_Calculations/Q27_castor_screws_calculation.md |
| - | Calculation Q28: foot of OAMR2-WHB-02 | 13_Calculations/Q28_WHB-02_foot_calculation.md |
| - | Independent check of the calculations of package rev 4.5 issue 2 (WHB-01 issue 6, Q27, Q28), kept as the record of that check | 13_Calculations/Independent_check_of_the_calculations_issue2.md |
| - | Independent check of the structural record of package rev 4.5 issue 3 (calculation WHB-01, issue 7, calculation Q28, proof test paper) | 13_Calculations/Independent_check_of_the_calculations_issue3.md |
| - | Proof test of the wheel mounts on the first robot (procedure; decision number 1 of the owner of the design) (earlier issue of package rev 4.5 issue 3; replaced by Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md) | 13_Calculations/Proof_test_of_the_wheel_mounts.md |
| - | Hand calculations and model values of package rev 4.4 (earlier issue, carried) | 13_Calculations/Calculations_rev24.md |
| - | Sheet steel grade for the sheet metal parts (working paper of the materials engineer) | 13_Calculations/Sheet_steel_grade_rev4.6.md |
| - | Option of the order of the owner of the design: MEC-022 extended rearward under the strip of the arch top behind MEC-019 (working paper of the structural engineer; its closing section states decision A1 of the owner of the design of 21 December 2026 and where it stands) | 13_Calculations/MEC-022_extension_option.md |
| - | BP050 study: clearances of the lift column on the holes H9 to H12 of MEC-019 rev G (working paper of work package 1) | 13_Calculations/BP050_study_rev4.6.md |
| - | Lift box B: overvoltage at the ADC inputs, printed result of the calculation | 13_Calculations/adc_overvoltage_calc.txt |
| - | Y32 status relay and PA3 divider: printed result of the calculation | 13_Calculations/y32_calc.txt |
| - | Software hand-off (frames, issue drafts) | 14_Software_handoff/ |
| - | Role reviews of the rev 4.3 read-through, kept as they were (history) | 15_Role_reviews/ |
| OAMR2-WP-01 | Work pack WP-01: laser cutting | 16_Work_packs/WP-01_Laser_cutting/ |
| OAMR2-WP-02 | Work pack WP-02: bending | 16_Work_packs/WP-02_Bending/ |
| OAMR2-WP-03 | Work pack WP-03: rivet nuts and blind rivets | 16_Work_packs/WP-03_Rivet_nuts/ |
| OAMR2-WP-04 | Work pack WP-04: powder coating | 16_Work_packs/WP-04_Powder_coating/ |
| OAMR2-WP-05 | Work pack WP-05: 3D printing | 16_Work_packs/WP-05_3D_printing/ |
| OAMR2-WP-06 | Work pack WP-06: mechanical assembly | 16_Work_packs/WP-06_Mechanical_assembly/ |
| OAMR2-WP-07 | Work pack WP-07: electrical assembly | 16_Work_packs/WP-07_Electrical_assembly/ |
| - | Traceability matrix of rev 4.6: requirement, design change, parts and documents, check that proves it, status word, open points | Traceability_matrix_rev4.6.csv |
| - | README.md, Release_review_rev4.6.md, Revision_table_rev4.6.md, Fact_sheet_rev24.md, the change notes (Change_note_rev4.5_to_rev4.6.md and the earlier ones), the change list against the issue of 13 Dec 2026 (Change_list_rev3.0_to_rev4.6.md, .csv and .pdf), the change list against package rev 4.5 (Change_list_rev4.5_to_rev4.6.csv and .pdf), the change list against issue 7 of package rev 4.6, which was delivered to the owner of the design (Change_list_rev4.6_issue7_to_rev4.6_issue8.csv and .pdf), the change list of issue 4 against issue 3 of package rev 4.6, as issue 4 released it (history; it is not changed): Change_list_rev4.6_issue3_to_rev4.6_issue4 (delivered as PDF beside the package zip), the change list of issue 5 against issue 4 of package rev 4.6, as issue 5 released it (history; it is not changed): Change_list_rev4.6_issue4_to_rev4.6_issue5 (delivered as PDF beside the package zip), the change list of issue 6 against issue 5 of package rev 4.6, as issue 6 released it (history; it is not changed): Change_list_rev4.6_issue5_to_rev4.6_issue6 (delivered as PDF beside the package zip), the change list of issue 7 against issue 6 of package rev 4.6, as issue 7 released it (history; it is not changed): Change_list_rev4.6_issue6_to_rev4.6_issue7 (delivered as PDF beside the package zip), manifest_sha256.csv (SHA-256 sum of every file of the package) | package root |
