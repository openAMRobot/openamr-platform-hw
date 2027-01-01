# Service notes for package rev 4.6: exchange without soldering

> State in package rev 4.6 issue 8 of 30 December 2026: paper of the design team for this revision, taken into the package as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it.

Issue 26, 2026-12-31 00:34. Signed: SERVICE ENGINEER. It replaces issue 25 of 2026-12-29 03:44 (copy: service_notes_rev46.md.issue25 (project record)). New in this issue, for package rev 4.6 issue 8 (round of the electrical lead of 29 December 2026, approved by the owner of the design; rulings S12, S15, S16, S21, S26 and S27 of the system architect): the long warning on the live parts of the charge path at its first place (section 1.1), the start of the tap C99, distribution block WPD 230, screw shield DFR0060 in lift box B, breaker -Q20 with cable C16, the HOLD on the colour of the SB50 plugs, the source of the rating of the motor wheel pair, the new body (rev T) and the new shield retainer (rev B, three screws) of lift box B. No exchange was carried out. What each issue changed stands in the sections at the end of the paper. This issue was first signed on 2026-12-30 at 02:16.

Paper of the design team (service engineer). The lines that open with "Signed" name a role of the AI-assisted design team; no person has signed this paper. Readers: technical writer (service manual, folder 10_Service), the electrical lead, assembly engineer, independent QA engineer.

What this paper is: what the decision of the owner "we do not solder in assembly or service" means for the service of the parts that package rev 4.6 adds or changes. For each replaceable module: how it is exchanged without soldering, which tool, what must be checked after the exchange, and the spare part with the maker number that is already in the records of this run.

What this paper is not: a tried procedure. No part was in hand, no exchange was carried out, no time was measured. This is a digital review. Status of everything in this file: Prototype candidate. The braking resistor PWR-010 is decided and carries this status word since issue 8 of these notes (section 10, open point SV-12). A procedure becomes part of the service manual only after the bench gate of its module is signed by the electrical lead (11_QA/bench_gates.md).

Safety logic: these notes write no E-stop, brake, contactor, watchdog, motor-enable, charge-inhibit or lift-permit logic and change none. They change no device, rating, contact or wire of the safety circuit. Where a module sits beside a safety device, the notes say where the work of service ends.

## 0. Sources

| Short name | File | Used for |
|---|---|---|
| [WP2] | 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md (last signed 2026-12-26 20:28; its Correction 13 of 2026-12-26 17:40, for package rev 4.6 issue 6, changes words only, in seven places: the two Hall lines of the lift read "PA8 and PA9 as in firmware #30; confirmation is with the electrical lead" (data of the owner of the design for that issue), and by its own words no wire, terminal, part value, solder bridge, pin of another signal, status word or check line; its Correction 12 of 2026-12-25 11:00, for package rev 4.6 issue 5, changes words only, in three places, and by its own words no wire, terminal, part value, solder bridge, status word or check line, and it names no pin; its Correction 11 of 2026-12-25 03:32, for package rev 4.6 issue 5, takes out the section of issue 4 on the alternative lift controller board and puts the section "Issue 5: the lift controller is the NUCLEO-G491RE only" in its place, sets the open points B-21 and B-22 to "withdrawn" and worded the Hall lines "pin to be set by electrical lead", the words of its issue 12, which stay there as the record of that issue beside the sentence of its Correction 13; by its own words no wire, terminal, part value, solder bridge, status word or check line changed and no pin is named; its Correction 8 of 2026-12-23 17:59, for package rev 4.6 issue 4, had added that section of issue 4, the open points B-21 and B-22 and one line in its head; by its own words nothing else changed; its Correction 9 of 2026-12-23 22:43 changes words only, in five places, and by its own words no value, pin, verdict or open point; its Correction 10 of 2026-12-24 00:22 words the current limit of gate 3 of its section 6 as a question to the electrical lead, in two places, and by its own words changes no value, pin, status word or open point; its Corrections 3, 4 and 5 of 21 Dec 2026 and its Corrections 6 and 7 of 22 Dec 2026 change no value, no pin and no terminal) | wiring table and assembly order of lift box B |
| [DIM-L] | 12_Electrical_drafts/Lift_box_B_part_dimensions_rev4.6.md (last signed 2026-12-25 11:08; its correction of that time, for package rev 4.6 issue 5, changes two lines of words and by its own words no value and no result; its correction of 2026-12-21 04:05 changes no value) | sizes and connection data of the stack parts and the PTFIX blocks |
| [DIM-H] | dims_h723.md (project record) | Finder module, PT 2,5-TG, P-CO, DDR-15G-3.3 |
| [DIM-P] | dims_power.md (project record) | distribution block of the issues up to 7, pin busbar, feed terminal, breakers, fuse holder, SB50 |
| [WP3] | 12_Electrical_drafts/Y32_relay_interface_analysis_rev4.6.md | Y32 interface, PA3 divider, 3.3 V rail |
| [WP4] | 12_Electrical_drafts/Harness_replacements_rev4.6.md | connector pairs, CAN boards, charge path, distribution |
| [WP4-L] | 12_Electrical_drafts/Loose_parts_replacements_rev4.6.md | loose parts of the solderless decision of the owner of the design |
| [WP4-P] | harness_change_plan.md (project record) | new and changed harness rows |
| [R-SAF] | review_wp4_by_safety.md (project record) | findings 1 to 10 on the harness rows |
| [WP5] | 12_Electrical_drafts/DIN_rail_placement_proposal_rev4.6.md | places of the DIN modules, tool access |
| [BP] | 13_Calculations/BP050_study_rev4.6.md | second lift column position |
| [STR] | 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md | strength of the lift base plate at both column positions |
| [PT] | check_at_rated_load_facts.json (project record), block "motor_wheel_pair_rating_addendum_1" (signed 28 Dec 2026 13:32): the facts file of the structural engineer for the calculation note of the wheel mounts, 13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md | rating of the motor wheel pair and use limit for the payload (section 9.2); every figure and every sentence on them is read from this block |
| [PL] | procurement_list.md (project record) and procurement_list.csv (project record) | maker numbers of the spare parts |
| [GATES] | 11_QA/bench_gates.md | checks after an exchange |
| [LB-M] | p46_liftbox_build.txt (project record) | parts of the enlarged lift box B in the model |
| [MECH] | 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md (3D printing engineer), issue 5, signed 2026-12-21 04:00:00, open points 1 to 16. Its head prints the state PRELIMINARY of the four printed parts of lift box B with the sentence of decision K46-29; the status word stays Prototype candidate. Section 3 of these notes was read against sections 7.1, 7.2 and 7.4 of its issue 2 (section 13); its issue 3 (signed 2026-12-21 01:46:45) says that no step of section 7.2 and no size is changed. Its sections 16 and 17 (signed 2026-12-21 02:02:01 and 02:14:02) were written after the signature of issue 3 and correct what the four drawings print (status cell, line under the title block, note 9 of sheet 1); they touch no geometry, body or revision letter, and no step of these notes comes from them. Its issues 4 and 5 (sections 18 and 19, signed 2026-12-21 03:53:19 and 04:00:00) are wording and a record of the print documents; they say that no value, no finding and no state of the paper is changed. Its sections 20 and 21 (signed 2026-12-24 10:52:42 and 2026-12-25 12:45:11) were written after that and hold its issues 6 and 7; since the correction of its head (its section 22, signed 2026-12-25 23:23:31) the head of the paper names issue 7 (signed 2026-12-25 12:45:11), and this row keeps the citation of issue 5. Its section 20 marks the revisions in the lists of its section 18 as history and changes no other word. Its section 21 no longer names the earlier controller board in two places and names the body rev S for package rev 4.6 issue 5: the depth of the blind insert bores of the body in the model is the only size that it changes, and it says that the tests of its section 9 were not repeated on that revision. No step of these notes comes from the two sections | screws, keys, places and service steps of the enlarged lift box B (sections 5 and 7), assumed sizes (section 8) |
| [SRV] | 10_Service/Replacement_instructions_rev24.md | rules of the existing service manual (sections 0.1 and 0.2) |
| [DEC] | the decisions record of rev 4.6 (project record) | decisions K46-2, K46-4, K46-6, K46-11, K46-25, K46-29, K46-38 to K46-40 (the decisions A1 to A15 of the owner of the design for issue 2 of the package are final) |

How a file is named: a paper of the work packages that goes into the package (decision K46-33 item 1) is named by its package path, folder and file name in the package; what was read is the working paper that the package copy is made from. Every other source is a record of the run and keeps its working path.

No maker document was opened for this paper and no web request was made. Every number below is taken from the paper named next to it; no new number was introduced.

## 1. Rules for every exchange

### 1.1 The dead state for work

WARNING: LIVE PARTS WITH KEY SWITCH -QS1 OFF. Both battery packs are live at all times and cannot be switched off. WARNING: the charge inlet and breaker -Q17 can be live with key switch -QS1 off. Breaker -Q17 off is no dead state of the charge path. Treat these cables as live also with key switch -QS1 open and fuse F0 out: C00, C01, C02, C04a, C04b, C11, C13, C99 and the balance harness in U29 (its cell side stays live after any disconnect of the main path). The dead state is to be named by the electrical lead (OP-98).

The existing service manual says for every electrical exchange: "Isolation: OPEN (owner: electrical lead)" ([SRV] section 0.1). Package rev 4.6 does not close this point; it adds a case:

- The charge tap (row C99, 25 mm2) starts on the robot side stud of the main fuse -F0, the stud that holds C02 (lug M6), and goes to breaker -Q17. It does not go over -QS1: this path stays live with -QS1 off. It is at pack voltage in every position of -QS1 and is protected by -F0 only ([R-SAF] finding 1).
- With -QS1 off, the line terminal of -Q17 is still at pack voltage, and with -Q17 closed the charge inlet is too ([R-SAF] finding 2). Package rev 4.6 issue 5, statement of the electrical lead (input of 24 December 2026; register entry OP-449): the charge inlet and breaker -Q17 can be live with -QS1 off. A cover of the charge inlet (Anderson Power 134G1, red) and the label PWR-019-LBL are added. The label carries the sentence "Switch QS1 off before charging"; the label alone says nothing about the parts that stay live with -QS1 off, so the warning at the head of this section is read with it. The note for every person at the robot stands in OAMR2-DOC-030, section 9.5; the rule of this section below stays as it is.
- On the breaker row three nodes sit side by side: the battery side tap at -Q17 and the two bar pieces ([R-SAF] finding 3).

So "-QS1 off" is not a dead state for work on the breaker row, on -Q17, on the charge inlet or on the tap. The dead state for work is to be named by the electrical lead. Until it is named in writing, service does no work on these parts; the electrical lead does it himself.

The same warning in the words that the assembly guide prints (text of the electronics engineer, PRELIMINARY until the electrical lead confirms it, register entries OP-449 and OP-481): "WARNING: the charge inlet and breaker -Q17 can be live with key switch -QS1 off. Turning the key does not make the charge path dead. The line side of -Q17 and cable C99 stay at pack voltage with -Q17 off. Once the battery pack is connected: no work on the charge inlet, on -Q17 or on cable C99 before the electrical lead has named the dead state in writing (OP-98). Charging is manual only: the Daly charger is plugged into the SB50 inlet by a person."

For every other module of these notes the same line holds: the dead state for work is to be named by the electrical lead, per module or as one rule for the robot.

### 1.2 What service never does

1. Service never solders: no joint, no rework of a joint, no solder bridge, no tinning of a wire end. A part that needs soldering goes to the supplier or to a contract shop ([WP4] section 6; solderless decision of the owner of the design).
2. The proto area of a shield is not used in service, and service never adds a part to a board.
3. Service never changes a solder bridge or a jumper of a Nucleo board. A board whose bridges differ from the record of bench gate 6 is set aside.
4. Service never works on a harness row that carries the mark "build only after written confirmation by the electrical lead" before that confirmation is on file (decision K46-2). The rule is the mark, not a list in these notes: the rows are those with an entry in the column "Safety circuit mark" of the wire list of the package (12_Electrical_drafts/Wire_list_rev4.6_A1.csv and 12_Electrical_drafts/Wire_list_rev4.6_B1.csv), and the wire list in hand at the time of the work governs. As read from the two wire lists by the script that wrote this issue: 46 rows with 43 row IDs in each list, the same IDs in both (C05, C06, C07, C09, C11, C16, C18, C19, C20, C61, C62, C63, C64, C68, C65, C66, C67, U21, U22, U23, U24, U25, C87, C88, C89, C90, C91, C92, C93, C94, C95, C96, C13, C36a, C36b, U26, C100, C101, C69, C70, C78, C86, C99). The rows C102 and C103 (3.3 V rail) and C104 (PA3 divider) carry no such mark; they have a size or a source "to confirm by the electrical lead" and are treated the same way until they are confirmed ([WP4-P], [R-SAF]).
5. Service never opens a wire at a terminal of the safety relay, of a contactor or of an E-stop device, and never moves a wire to another contact. The exchange of the Finder module opens its four wires at the Finder only (section 4.1).
6. Service never fits a replacement of another type. No replacement is a drop-in until its data sheet says so (solderless decision of the owner of the design). A part with another number than the spare parts list goes to the electrical lead first.
7. Service never puts two conductors into one terminal, one clamp or one PTFIX pole. Each PTFIX is fed by one wire ([WP2] section 1.4).
8. Service never leaves a bare lead: every component lead is in insulating sleeve up to the stripped end, and every component body is held by a tie or a clip.
9. Service never plugs or unplugs a connector pair under load ([WP4] section 1.2).
10. Service never powers the robot after an exchange on its own decision. The release for powered work is given by the electrical lead with the records QA-EL-01 and QA-ST-01 ([SRV] section 0.2).
11. Service never pulls the P-CO plug of the Y32 pull-up, opens its 3V3 feed or opens the PC8 wire while the robot is in use: with the PNOZ off, PC8 is then not defined ([WP3] section 1.5). The plug is pulled only in the dead state for work.

### 1.3 After every exchange

- The check named in the module table below. Where it names steps of a bench gate, the steps are a proposal: which of them are repeated after an exchange is decided by the electrical lead.
- A pull test by hand on every wire and lead that was opened.
- The label of the module and of every opened wire is in place.
- The exchange is written into the service record of the robot with the part number and, where the part has one, the serial number.

### 1.4 At each service: the marks on the four lower screws of the arm post MEC-003

Package rev 4.6 issue 6 (decision K46-55 of the system architect; open points register OP-395 and OP-495). The four screws at the lower end of the arm post are marked in the first-build check of the lower joint (bench gates paper, 11_QA/bench_gates.md, section 12.2, record X16). The hold on the arm post was lifted by calculation, the status of the fixing is "Awaiting physical validation", and the check is still to be done at the first build; nothing was built, tightened or measured by the design team. Points 9 and 8 of the check, in the words of the structural engineer (his facts file on the fixing, as the script that wrote this issue read it):

"9. Again: the four marks on the screw heads are looked at after the first 10 hours of use (ours) and at each service. A moved mark is a fail as in point 8."

"8. Fail: any point not met. Then the hold comes back: the post is not used, the screws are not tightened again, and the result (which pull, where the gauge entered, which mark moved) goes to the design team."

What service does at each service: it looks at the four marks and writes the look into record X16 of the robot (line X16-10: date, the four marks unmoved yes / no, name). A moved mark is a fail as point 8 says; the result goes to the design team.

What holds when a mark has moved, in the words of the ruling of the system architect of 26 December 2026, word for word: "A moved mark found at a look of point 9 on a complete robot is a fail as point 8, and the interim sentences of issue 5 then hold for that robot word for word (report to the design team; until the design team has answered: no weight on the arms, the arms, the lift and the drive are not moved, people are kept away from the arms, the arms are supported as those sentences say). The screws are not tightened again. The post and the arms are taken off only as the written answer of the design team says. The look after the first 10 hours of use is made by the person who keeps the commissioning record of that robot, in the role name that OAMR2-DOC-030 prints, and is entered in line X16-10 with date and name; the look at each service is made by service. A moved mark on one robot is reported to the design team with the numbers of all robots built with this fixing; until the design team has answered, the marks of those robots are looked at before their arms carry weight again. (This sentence is the words of the structural engineer.)" The interim sentences of issue 5 that the ruling names are quoted word for word in HOLD POINT 3-C of the commissioning paper OAMR2-DOC-030. The look after the first 10 hours of use is not a service look: that paper names the builder for it, the role that fills its records and keeps them (its section 7.3, limit 6).

### 1.5 Before an arm is moved

OP-509 is decided before an arm is moved: in the model, at joint 2 = -10 degrees, each arm touches the fixed profile of the lift column at joint 1 from -45 to -10 degrees, and at joint 2 = 190 degrees at joint 1 from 135 to 170 degrees (joints 3 to 7 as modelled; a check in the model, not on a robot). This holds for every step of service in which an arm is moved, and in which the robot is driven, lifted or tilted or the lift column is moved with the arms on, the test drives and the checks with payload of section 9 included. The decision is with the robotics engineer (open points register OP-509); no software limit is written here.

Limits of joint 1 and joint 2: they stand in full in the replacement instructions ("Joint limits of both arms (joint 1 and joint 2), full text") and in the assembly guide (step of the lift-top enclosure, front and rear module). They are read there before any work on an arm or beside an arm; their figures are not repeated here. Until the electrical lead has confirmed them in writing and they are set for both arms, both arms stay without power and nobody moves them by hand in any direction. The arms fall when they have no power: each arm is supported in the position it is in before its supply is taken off, and it stays supported.

### 1.6 At each service: the paint marks on ten screws without thread locker

Package rev 4.6 issue 8 (ruling S86 of the system architect, on the calculation of the structural engineer, with the condition of the independent quality engineer; calculated, not tested). These ten screws have a short thread and are fitted dry: no oil, no grease, no thread locker, because a wet thread takes the margin away. A paint mark over head and part takes the place of the thread locker.

| Screws | Pieces | Torque | Access |
|---|---|---|---|
| ISO 4762 M6 x 12, no washer: lift boxes MEC-024-A and MEC-024-B to the lift column | 2 + 2 | 1.0 Nm, once more to 1.0 Nm after the first warm run, then the mark | lids of both boxes off; the upper screw of box B lies under the shield retainer (key hole dia 6) |
| ISO 4762 M6 x 12, no washer: plug seat LFS-04 and lead bar LFS-05 to the lift column | 1 + 1 | 1.0 Nm, once more to 1.0 Nm after the first warm run, then the mark | lift foot covers off |
| ISO 7380-1 M4 x 12: supply RSD-300B-24 to the deck (B1 only) | 4 | 1.2 Nm, not the 2.0 Nm of the other rivet nuts M4, then the mark | cover off |

Arm bases J1_A, eight screws ISO 4762 M6 x 12, on robots already built: nothing is loosened, tightened again or changed. A screw that is found loose, or that kept turning when it was tightened, is reported before the arm carries load.

At each service: look at every mark of the ten screws and write the look into the service record (date, marks unmoved yes / no, name). A moved mark: do not tighten the screw again; report it to the design team. A screw that was taken out goes in again with a clean, dry thread and the length check or the count of turns of its guide step.

### 1.7 At each service: the screws of the lift-top enclosure into MEC-004 and of the USB hub

Package rev 4.6 issue 8 (rulings S93 and S94 of the system architect, on the calculation of the structural engineer; the text for the one M5 x 12 of the chain bracket is that of the functional safety engineer and the structural engineer, ruling S96; calculated, not tested, to confirm on the first build). In the words of the rulings:

Screws of the enclosure and of the chain bracket into MEC-004: no thread locker, dry threads. M4 0.35 Nm, M5 0.75 Nm. Set a paint mark at once. After the first warm run tighten once more to the same value and renew the mark; the M4 x 10 under the USB hub is exempt. Look at the marks in every service. If a mark has moved: do not tighten, do not run the lift, report. Robots already built with thread locker at these screws: nothing is loosened; look at the printed parts around these heads for cracks and report.

Screw ISO 4762 M5 x 12 of the chain bracket at X -110, Z -20. Check it before the hold point "lift run" is cleared, after the first 10 hours switched on (hours written in the robot record) and in every service. Supply off, robot cooled to room temperature, lift all the way down, both arms supported if they are fitted. Use a straight 4 mm hexagon bit with a round shaft of 10 mm or less, at least 75 mm long from the tip to the first thicker part, so that the handle stays above the lid. First look at the paint mark and at the printed part around the head, and move the bracket by hand. If the mark has moved, or the printed part has a crack, or the screw or the bracket is loose: do not tighten, no lift run, report. If all is good: first torque tool at 0.2 Nm, in the tightening direction only. If the screw turns there: stop, no lift run, report. If it stands still: torque tool at 0.75 Nm, in the same direction. If the screw does not turn at 0.75 Nm: write "no turn" into the robot record. If the screw turns in this check by not more than 30 degrees (one hour on a clock face) and 0.75 Nm is reached: set a new mark, write the angle into the robot record and repeat the check after the next 10 hours switched on. If it turns by more than 30 degrees, if it turns again in the repeated check, or if 0.75 Nm is not reached: stop, no lift run, report. A turn before or at the second tightening (after the first warm run) does not count as the first one; the limit of 30 degrees holds for every check. Robots with thread locker at this screw: look only, no torque tool.

| Screws | Pieces | Torque | Access |
|---|---|---|---|
| ISO 4762 M4 x 16: modules UPR-J01-R and UPR-J01-F to MEC-004 | 3 (4 with the rear module rev A) | 0.35 Nm | hex key 3 mm; (X 190, Z +/-42) with the front lid off, (X 10, Z -42) with the rear lid off |
| ISO 7380-1 M4 x 10: rear module UPR-J01-R rev B to MEC-004 at (X 10, Z 42) | 1 | 0.35 Nm, no second tightening; again to 0.35 Nm each time the hub is out | hex key 2.5 mm; only with the USB hub out |
| ISO 4762 M5 x 12: rear module to MEC-004 at (X -68, Z -20) | 1 | 0.75 Nm | hex key 4 mm; rear lid off |
| ISO 4762 M5 x 12: chain bracket UPR-J02 to MEC-004 at (X -110, Z -20) | 1 | 0.75 Nm, checked with the torque tool as above | straight 4 mm hexagon bit in the torque tool, as above; from above, nothing has to come off (looked at in the model only) |
| ISO 10642 M3 x 12 with lock nut ISO 10511 M3: USB hub EXSYS EX-1274HMV to the right wall of the rear module rev B | 2 | 0.2 Nm above the running torque of the lock nut; above 0.5 Nm in total: stop and report | hex key 2 mm from the right side, nut held with a spanner 5.5 mm |

The mark of the M4 x 10 is seen only with the hub out: it is looked at each time the hub is out. The two screws of the USB hub, in the words of the guide step: "Hold the nut and turn the screw. Before the head touches the wall, read the running torque of the lock nut on the torque screwdriver, then tighten to 0.2 Nm above this reading and write both readings into the build record. No thread locker. At least one full thread of the screw must stand out of the nut. If the reading goes above 0.5 Nm: stop and report. After the one hour run of the hub, when it has cooled to room temperature and before the lid is screwed on: loosen each of the two screws by half a turn, read the running torque again and tighten to 0.2 Nm above it. Look at both heads for cracks and for a ring imprint; report what you see. Then set the paint mark." The torque screwdriver for this has to start below 0.2 Nm (OP-142; type to confirm by the assembly team); the one for the M5 at the chain bracket can be set to 0.2 Nm and to 0.75 Nm. A moved mark at the hub: do not tighten, report.

At each service: write the look and the check into the service record (date, marks unmoved yes / no, M5 at the chain bracket: stood still at 0.2 Nm yes / no, 0.75 Nm reached yes / no, angle turned in the check or "no turn", name). The hours switched on, and the checks of the M5 after the first 10 of them and after the next 10, stand in the robot record.

Lines for the robot record, one per check of the M5 at the chain bracket (no paper of this package holds a printed form for it):

| Check | Date | Hours switched on | Mark unmoved, no crack, nothing loose: yes / no | Stood still at 0.2 Nm: yes / no | At 0.75 Nm: angle in degrees or "no turn" | 0.75 Nm reached: yes / no | Name |
|---|---|---|---|---|---|---|---|
| Before the hold point "lift run" is cleared | | | | | | | |
| After the first 10 hours switched on | | | | | | | |
| Repeated check, 10 hours switched on after a check in which the screw turned | | | | | | | |
| At each service | | | | | | | |

## 2. Tools

Only tools that the records of this run name. Sizes that no record gives are marked.

| Tool | For | Source of the size |
|---|---|---|
| Torque tool for 8 Nm; drive of the clamp screws to confirm on the delivered block | WPD 230: clamps with 25 mm2 and ferrule 8 Nm | cable list draft 4 of the electrical lead of 29 December 2026, rows C03 and C77 |
| Torque screwdriver 1 to 2 Nm | feed terminal 5ST3768; the electrical lead drops this part in his own papers (section 8) | [DIM-P] row P-26 |
| Torque screwdriver 2.5 to 3.5 Nm | terminals of the breakers 5SY4 | [DIM-P] row P-39 |
| Socket 7/16 in with torque wrench, 8.1 Nm maximum | flange nuts of the fuse holder 5007100 (studs 1/4 in-20) | [DIM-P] rows P-61, P-63 |
| Torque screwdriver 0.50 Nm | four screw terminals of the DDR-15G-3.3 | [DIM-H] section 4 |
| Slotted torque screwdriver 0.22 to 0.25 Nm | screw connection of the inverted plug IMC 1,5/ 7-ST-3,81 | [WP4] section 1.2 |
| Flat blade 3.5 mm | release of a wire in the PT 2,5-TG | [WP5] section on the terminal group; not a maker value: to confirm on the delivered unit |
| Flat blade 2.5 mm | release of a wire in the Finder module | [WP5] section on the Finder; not a maker value: to confirm on the delivered unit |
| Hand crimp tool Anderson 1309G4 | SB50 contact 5915 (crimp only); HOLD on the SB50 plugs: section 7 | [WP4] section 3.1 |
| Crimp tool for wire-end ferrules | every flexible conductor in a screw or push-in terminal | [WP4] section 1.2: "ferrules on every conductor" |
| Hex key 2 | the countersunk screws ISO 10642 M3 x 8: lid (4 screws), shield retainer (3 screws since package rev 4.6 issue 8) and terminal frame (2 screws) of lift box B | [MECH] section 7.1 |
| Hex key 2 | the screws ISO 7380-1 M3 x 8 of the CAN board carriers CBC-01 (four on each carrier: three carriers in the control cartridge, one in lift box A); a short key, see section 5 | tool table of the assembly guide |
| Screwdriver PH0 | the screws ISO 7045 M2 x 10 of a CAN board on its carrier CBC-01 | tool table of the assembly guide |
| Holding tools for the nut ISO 4032 M2 and the hex standoffs M3 | nut under the deck of the carrier CBC-01; the standoffs under each carrier (they stay in place when a board is exchanged) | standoffs: across flats 5.5 mm in the model (i7_positions.md (project record), section 5), to confirm on the delivered unit; nut: size not on record here |
| Hex key 2.5 | the screw ISO 4762 M3 x 6 of the seat of the controller board in lift box B | [MECH] section 7.1 |
| Hex key 5 | the two screws ISO 4762 M6 x 12 of lift box B to the lift column; the upper one is reached through the key hole dia 6 of the retainer for a check of that screw only | [MECH] section 7.1, section 7.2 step 9 and section 7.4; the torque value is that of the assembly guide and is not set in that paper |
| Feeler gauge 0.3 mm | air between the retainer stops and the face of the IFX007T board | [MECH] section 7.2 step 11 |
| Tool for the PTFIX release | wire out of a PTFIX pole | not on record: to confirm on the delivered unit |
| Small screwdriver for the terminals of the DFR0060 and of the IFX007T shield | component leads and feeds on the screw shield; C16 and the motor wires on the shield | drive and torque: to confirm on the delivered unit |
| Multimeter (resistance, continuity, DC voltage) | checks after an exchange | [GATES] section 3 |

## 3. Lift box B

Parts of the box in package rev 4.6 (decision K46-6; sizes of the shield stack assumed until bench gate 1; the state of the four printed parts is PRELIMINARY and they are not printed before the written release, which follows the measurement of the delivered DFR0060 at that gate, decision K46-29; the CAN pair on the screws SCL (PB8) and SDA (PB9) is pending, per draft PR #30, and the body may change): printed parts MEC-024-B body rev T and lid rev N, shield retainer MEC-024-C rev B (three screws ISO 10642 M3 x 8 on three posts; 2 screws on a retainer made up to package rev 4.6 issue 7), terminal frame MEC-024-D rev A over the five PTFIX blocks (two screws ISO 10642 M3 x 8, labels AGND 1, A4, AGND 2, 3V3, GND IN). Stack from below: NUCLEO-G491RE, the two halves of the screw shield DFR0060 with all wiring, IFX007T shield on top. Four lever connectors stand on the floor of the box (2 x WAGO 221-412 for the motor wires, 2 x WAGO 221-413 for the Hall wires of the lift).

The box sits on the rear face of the fixed profile of the lift column; its lid faces the rear of the robot, so "off" in the steps below means to the rear ([MECH]). The five PTFIX blocks stand in one row in a printed pocket, from the left wall: BK "AGND 1", GY "A4", BK "AGND 2", RD "3V3", BK "GND IN"; the labels are on the rail of the terminal frame in the same order ([MECH] section 5).

The design brief says that all wiring is done before the IFX007T shield is stacked (solderless decision of the owner of the design). Places and distances of the two halves: mechanical paper of lift box B ([MECH]); they are taken from the file of the maker and not measured. Until bench gate 1 has shown the real boards and the electrical lead has decided otherwise, every piece of work on the wiring starts with lifting the IFX007T off and ends with stacking it again.

Three square edges at two places under cables, MEC-024-B body rev T (rulings S103 and S103a of the system architect of 30 Dec 2026):

- Place 1, tie block: the low block on the floor of the cable channel, 98 to 102 mm above the lower end of the box, on which the cables are tied. Its two upper edges (Y 622 and Y 626) are square; the bundle C07, C09, C31, C32 lies on them.
- Place 2, joint to box A: the lower end of the channel wall between the box and the cable channel. There the wall of box B stands 1.0 mm further into the channel than the wall of box A, with a square edge (Y 524, Z 26.0); C75 passes there.
- New body: Before the cables are laid, break these edges by hand by about 0.5 mm and remove the dust. Do it on the bench, before any board is in the box. The 0.5 mm is a value of the mechanical engineer, not tested, to confirm on the first build.
- A lift box B rev S or older that is already made is made again as rev T. Until a lift box B rev S or older is replaced, look at the leads at these places; its edges are not reworked for this alone. Report a jacket or an insulation that is marked, cut or worn there, and leave the robot switched off until the electrical lead has released or replaced the lead.

### 3.1 Way in and way out (same for every module of the box)

1. Dead state for work as named by the electrical lead (section 1.1). The box has a motor supply and a logic supply; both are off.
2. Open the lid: 4 screws ISO 10642 M3 x 8. Pull the lid 8 mm straight to the rear, then take it out; the stack stands 7.8 mm inside the raised cover of the lid ([MECH] section 7).
3. Mark the five power wires of the IFX007T shield (supply plus, supply minus, U, V, W) and take them out of its terminals. The terminals are METZ CONNECT 310591xx (maker data sheet, page 2), one wire of 1.0 mm2 at most. C16 = two single wires of 0.75 mm2, red plus and black minus: bare ends of 5 mm, no ferrule at this end; a ferrule for 0.75 mm2 at the breaker end. C16 of 0.75 mm2 is used only behind breaker -Q20 = Siemens 5SY4110-7, 10 A.
4. Take off the shield retainer MEC-024-C: 3 screws ISO 10642 M3 x 8 (2 on a retainer made up to package rev 4.6 issue 7), retainer off to the rear. Nothing else is opened for this.
5. Pull the IFX007T shield straight off its headers, evenly on both header rows. Do not lever it against the screw terminals of the DFR0060. The two halves have no screw holes: whether a printed holder keeps them down with the retainer off is in [MECH]; hold both halves down by hand on their terminal rows while the IFX007T is pulled. If a half has come up, press it fully home and repeat the checks that are made before the IFX007T is stacked ([MECH] section 7.4).
6. Do the work of section 3.2.
7. Stack the IFX007T again: all pins in, fully seated, nothing touches the screw terminals of the DFR0060. Retainer on. The retainer is a stop and not a clamp: check 0.3 mm of air between each stop and the board face with a feeler gauge; the retainer must not bend and must not press on the boards ([MECH] section 4 item 7, section 7.2 step 11). Power wires back by their marks, pull test. The harness bundles beside the right terminal row stay tied to the outer wall of the cable channel ([MECH] section 4 item 3; the tie places are a point of the cable harness engineer). Lid on, 4 screws.

### 3.2 Modules

| Module | Exchange without soldering | Check after the exchange (proposal, see 1.3) |
|---|---|---|
| IFX007T shield (BLDCSHIELDIFX007TTOBO1) | Plug-in part. Way in steps 1 to 5; new shield on; step 7. The new shield is used as delivered: no jumper and no solder option of it is changed. | [GATES] gate 2 part B (resistance of A0 to A3 and of A4 to GND with the shield on); gate 3 cases C1 to C7 before the motor is connected; gate 4 on the decision of the electrical lead. |
| One resistor or diode (4.7 kOhm, 6.49 kOhm, 1 kOhm, 10 kOhm, BAT85) | Open the screw terminal of the shield, release the other lead from its PTFIX pole, take the part out with its sleeve. New part of the same value: sleeve on both leads, lead ends stripped 8 to 10 mm for the PTFIX ([DIM-L]), same terminal and same pole as in the wiring table of [WP2], diode with the cathode ring as in the table (DC1 ring on the red block, DC2 ring on the grey block). Tie the body. | Pull test of both leads. [GATES] gate 2: the resistance or diode step of that pin (steps 1 to 3 and 6). |
| PTFIX block (BK 3002781, RD 3002765, GY 3002757) | Mark every lead of the block with its pole number. Release all leads. Take off the terminal frame MEC-024-D (2 screws ISO 10642 M3 x 8) and lift the block out of the pocket. Swap the block for one of the same colour. Frame on. Leads back pole by pole by the wiring table; one lead per pole. | The block colours agree with the labels of the frame (the grey block is "A4"). Pull test of every lead of the block. [GATES] gate 2 steps 4 and 5 for this block. |
| Wired screw shield DFR0060 | The new shield passes [GATES] gate 1 part A first (stacking sockets, terminal count, labels, fit). Then every lead and feed moves terminal by terminal from the old shield to the new one by the wiring table; the PTFIX ends stay where they are. The button "General" of the new shield is treated as the electrical lead decided in gate 1. | [GATES] gate 1 part B (pull test of all ends), gate 2 parts A and B complete, gate 3 cases C1 to C7. |
| Controller board NUCLEO-G491RE | Way in steps 1 to 5. Lift the wired DFR0060 off the board together with its leads; whether the feeds W1 to W5 are long enough for this without opening them is not known before bench gate 1. The DFR0060 comes off first because the board screw lies under the edge of the shield. Take the board out of its seat (boss with insert, two pegs, two hooks, 1 screw ISO 4762 M3 x 6, hex key 2.5; [MECH] sections 5 and 7.4) and unplug its leads; the +5 V supply lands on a screw 5V of the DFR0060 (statement of the electrical lead of 29 December 2026), the CAN pair on its screws SCL and SDA is pending, per draft PR #30. The new board passes [GATES] gate 6 before it is used: solder bridges as shipped, jumper JP8 on [1-2]; jumper JP5 stands on the pins 5-6, as the electrical lead states it, before the first power-on of the board in the box; no bridge and no other jumper is changed by service. Firmware is loaded by the electrical lead or the developer, on the bench or with the box off the lift: whether a Micro-B plug with its cable goes in with the box on the robot is to confirm on the delivered unit ([MECH] section 7.4, open point 14). | [GATES] gate 6 record for the new board; gate 2 step 13 (ADC reading against the meter); gate 3 cases C1 to C7; a power cycle after the last debug session before the motor supply is applied. |
| CAN board at the lift end of CAN3 (it stands on its carrier CBC-01 in lift box A, not in lift box B; see section 5) | Section 5. | Section 5. |
| Printed parts (lid, retainer, terminal frame) | Screwed parts; no wiring is opened for the lid and the retainer. A new retainer or frame is printed from the files of the revision that fits the measured stack. | Lid closes without pressing on a wire. Retainer: 0.3 mm of air at both stops (feeler gauge), not bent. Frame: lies over the block tops, the wire entries stay open. |
| Printed body (box off the lift column) | All modules out as above. The retainer comes off first: it covers the upper screw of the box to the column. Then the 2 screws ISO 4762 M6 x 12 in the rear slot of the lift column (hex key 5). The 10 heat-set inserts M3 x 5.7 of a new body are set at the bench before the body goes on the robot ([MECH] section 7). On the bench too: break the three square edges under the cables (start of section 3). | Box seated on the column; screws tightened to the value of the assembly guide (not in [MECH]); harness laid in the channel and tied; then the checks of every module that was taken out. |

Open for lift box B, to settle at bench gate 1 and then to write into the service manual: release tool of the PTFIX; drive, torque and screw face of the DFR0060 terminals; type of the IFX007T power terminals; free length of the feeds W1 to W5; length and place of the retainer stops on the real stack; on the first print: stiffness of the three retainer posts, the hex key 5 through the key hole dia 6 of the retainer, the pocket play of the five PTFIX blocks under the terminal frame, and the feather edge where the lid meets the right wall ("the edge is whole and not sharp to the touch", decision K46-29 item 7) ([MECH] open points 3, 8, 12 and 15); whether the right terminal row keeps its wire room in the cable channel zone or the seat moves 13 mm to the left ([MECH] open point 1), which changes the body and the lid and not the steps above.

Earlier screw shield: robots of package rev 4.6 issue 8 have the DFR0060. The DFR0131 of the earlier issues is no longer used and is no spare part of this package; one type is never replaced by the other in service, because the screws have other names and the printed parts of the box follow the shield.

## 4. Parts of the H723 signals

Places by decision K46-4: the Finder module sits on rear tower rail R2 beside the PNOZ; the three PT 2,5-TG with their P-CO plugs and the DDR-15G-3.3 sit on the front bay rail beside the breakers.

### 4.1 Finder interface module 38.91.7.024.9024 (Y32 status)

What it is: relay 34.81.7.024.9024 in socket 93.51.7.024 with one separator 093.01 on each side; screwless terminals, one wire per terminal, at most 2.5 mm2, stripped 10 mm ([DIM-H] section 1, [WP3] section 5). A1 = Y32, A2 = PNOZ 0 V, 13 (+) = node of the pull-up and PC8, 14 = H723 GND. It is a status signal only; the hardware stop function does not pass through it.

| Case | Exchange | Check after the exchange (proposal) |
|---|---|---|
| Relay insert only | Eject the relay to the front with the plastic retaining clip; push the new relay in; clip closed. No wire is opened. Keep the front of the module free for this ([DIM-H] section 1). | [GATES] gate 5 steps 3 to 8 and 16. |
| Complete module | Mark the four wires. Release each at the Finder terminal and take it out; the wires stay untouched at their other ends. Unclip the socket from the rail; the two separators stay. New module on the rail between the separators; wires back by their marks, one per terminal. | Pull test of the four wires. [GATES] gate 5 steps 1 to 12 and 16. |

Limits of the work: the wires of A1 and A2 come from the safety relay. Service opens them at the Finder only. Work at a terminal of the PNOZ is work of the electrical lead. The landing terminal of the A2 wire at the PNOZ 0 V is not named yet ([R-SAF] finding 6).

Spare: the records name the complete module 38.91.7.024.9024 as the purchase item ([PL] lines Y32-IF-P, Y32-IF-F). The relay insert is no purchase item of its own in the records; its number is the one printed above.

### 4.2 Component plugs P-CO 3036796 in PT 2,5-TG 3210185

Three plugs per robot: 2.2 kOhm (Y32 pull-up to 3V3), 47 kOhm and 3.9 kOhm (PA3 divider). The resistor is held in the plug by spring contacts, no solder; lead diameter 0.5 to 0.8 mm, body diameter up to 4.5 mm ([DIM-H] section 3). The plug closes the gap of its terminal block, so the resistor sits in series between the two wires of that block.

| Case | Exchange | Check after the exchange (proposal) |
|---|---|---|
| Resistor | Pull the plug to the front by hand. Fit a plug that already carries the resistor of the same value and its label. Loading a plug with a resistor is bench work, not work at the robot. | Y32 pull-up: [GATES] gate 5 steps 4, 7 and 16. PA3 divider: reading of PA3 against a meter at the bus voltage of the day ([WP3] question Q9). |
| Terminal block PT 2,5-TG | Pull the plug. Release both wires (push-in terminals; stripping length 8 to 10 mm). Take the block off the rail; the end cover D-PT 2,5-MT 3211003 stays on the open side of the last block and the end clamps CLIPFIX 35-5 3022276 at both ends of the group. New block, wires back, plug back. | Pull test of both wires; the check of the row above. |

The three plugs look alike. Each plug and each block carries its label (value and signal); a 47 kOhm plug in the place of the 3.9 kOhm plug gives a wrong PA3 reading, and a wrong plug in the Y32 block gives a wrong PC8 level. Service checks the value with the meter before a spare plug is fitted.

Never during use: rule 11 of section 1.2.

### 4.3 Mean Well DDR-15G-3.3 (3.3 V rail of the ultrasonic sensors)

DIN rail part with four screw terminals: top 1 = +Vo, 2 = -Vo; bottom 3 = -Vin, 4 = +Vin; torque 0.50 Nm; wire range not printed by the maker in the specification ([DIM-H] section 4).

Exchange: mark the wires, open the four terminals, unclip the converter, new converter on the rail, wires back by the marks, 0.50 Nm. The output is adjustable from 3.0 to 3.6 V; the trimmer of a new unit is not touched by service.

Check after the exchange (proposal): output voltage at the terminals with the meter before the sensors are connected; the 0 V of the rail is bonded to logic GND at one point only, and that point is unchanged. The ripple check with all four sensors ranging ([WP3] question Q11) is repeated on the decision of the electrical lead.

Not settled: the source of the feed row of this converter and the place of the one bond ([R-SAF] finding 7). Until the electrical lead has named them, the exchange of this part is his work.

## 5. The four CAN boards

Board, from package rev 4.6 issue 7: KamamiLabs KAmod CAN TJA1051 (CAN board change note of the electrical lead of 27 December 2026); it replaced the Waveshare SN65HVD230 CAN Board, SKU 3945, of the earlier issues. Each board sits on a printed CAN board carrier, CBC-01 rev A. CBC-01 rev A is PRELIMINARY and is not printed before the delivered board KAmod CAN TJA1051 is measured (OP-502). The two board holes dia 2.6 in the files are nominal; their final place follows from the positions measured on the delivered unit (OAMR2-DOC-032, sheet 7): the design team then confirms the files or issues a new revision. Places: three in the control cartridge at the H723 (CAN1, CAN3 base end, CAN2 to the BMS) and one at the lift end of CAN3. The lift end board stands in lift box A and the NUCLEO-G491RE in lift box B ([WP4-P] section 9 item 7; [WP4] section 6). In the model each board is held on its carrier by two screws ISO 7045 M2 x 10 with washers, round spacers and nuts M2 under the deck, and the carrier by four screws ISO 7380-1 M3 x 8 on hex standoffs (i7_positions.md (project record), sections 2 and 5). In the cartridge the three carriers stand side by side, none above another: CAN1 at the rear place and CAN3 base end at the front place on standoffs M3 x 8, CAN2 at the raised place beside the 5 V converter on standoffs M3 x 20 (assembly guide, step of the control cartridge). The board has a termination switch (SW1, marked "TERM ON/OFF") in the place of a fixed resistor. A new board gets the switch position of the board that it replaces, as the commissioning record of that robot holds it (OAMR2-DOC-030, section 9.6); which position of the slider is ON is not stated by the maker and is to confirm on the delivered unit, and which boards have their termination on is to confirm by the electrical lead.

| Side | Connection without soldering | State |
|---|---|---|
| Controller side (header 1 x 7 of the board; which pins are used, the supply and the input SLNT: to confirm by the electrical lead, open points register OP-499) | header 1 x 7, delivered loose and fitted by the supplier or a contract shop, with a crimp housing and pre-crimped leads; the housing is tied to the board | pin pitch 2.54 mm by the maker (i7_kamod_maker_data.md (project record)); "header fitted" to confirm on the delivered unit |
| Bus side (CAN H, GND, CAN L, as printed on the board) | 3-pin plug, pitch 3.81 mm, with wire end ferrules | plug and ferrules to confirm by the electrical lead and on the delivered unit |

Exchange, in the dead state of section 1.1, cover of the front bay or lid of lift box A off: write down the position of the termination switch and which lead sits where; unplug the housing of the controller side and pull the plug of the bus side. Take the board out together with its carrier: undo the four screws M3 x 8 of that carrier and lift it off its standoffs, which stay in place. No other carrier and no other board is touched. The bus plug leaves to the rear at CAN1, towards the robot left at CAN3 base end and in lift box A, and towards the robot right at CAN2, above the 5 V converter. At the front place (CAN3 base end) the cable C38 to the LiDAR adapter runs in the model less than 2 mm beside the line of the hex key to the two rear screws of the carrier: hold it aside and do not pull on it. With the lift column fitted its base plate stands in the model about 100 mm above some of the screws in the cartridge: use a short hex key. (Digital, not tried on parts: i7_positions.md (project record), section 2, and the cable paths of the harness record.) The nuts M2 are under the deck, so the board is changed on the carrier on the bench and not in the robot. New board: set the termination switch as written down (which position is ON is found with the meter, board alone and without supply), put it on the carrier with its spacers, screws, washers and nuts, carrier back on its standoffs with its four screws, connections back, tie the housing. No tightening torque is decided for these screws M2 and M3 and for the standoffs: run them down until seated and do not bend the board. The two board holes dia 2.6 of the files stand at nominal positions. A new board that does not lie on the holes of its carrier without force is not forced, and the holes are not opened by hand: the board is measured (OAMR2-DOC-032, sheet 7), and after the measurement the design team confirms the files or issues a new revision. A board that arrives with loose headers is not fitted and not soldered by service; it goes back to the supplier or to a contract shop.

Check after the exchange: about 60 Ohm between CANH and CANL of that bus with the bus unpowered ([WP4] section 6). A reading of about 120 Ohm means that one end is missing; about 40 Ohm means a third resistor on the bus.

Open: the carrier CBC-01 and its fixing at the four places are PRELIMINARY until a delivered board is measured (SV-8); CAN2 is not isolated and the reference of the BMS port is a question for the electrical lead.

## 6. Connector pairs CTL-016-01 to 08 (front bay)

The fixed half of each connector is no longer a header on a board. It is an inverted plug with screw connection on a short lead of the cartridge side; the harness half stays ([WP4] section 1). No carrier board exists.

| Connector | Harness half | Fixed half | State in the records |
|---|---|---|---|
| J-LIFT, J-CAN1 (7 poles, 3.81 mm) | plug with screw flange, 1827758 | inverted plug with threaded flange, 1858086 | order numbers of the BOM of this package; mating, coding and current are not proved on parts by this team: to confirm by the electrical lead before the first pair is assembled |
| J-IO (7 poles, 3.81 mm), choice B | MC 1,5/ 7-ST-3,81, 1803620 | IMC 1,5/ 7-ST-3,81, 1857935 | HOLD (question Q8-01); verified on the maker sheet for the electrical data; no lock and no flange: the pair needs a tie or clip across it and the cable housing KGG-MC 1,5/ 7, 1834398 |
| J-IO, choice A | MC 1,5/ 7-STF-3,81, 1827758 | IMC 1,5/ 7-STGF-3,81 | HOLD (question Q8-01); order number to confirm on the maker page |
| J-LID, J-5V (4 poles, 3.81 mm) | MC 1,5/ 4-STF-3,81, 1827729 | IMC 1,5/ 4-STGF-3,81, 1858057 | order numbers of the BOM of this package; mating, coding and current are not proved on parts by this team: to confirm by the electrical lead before the first pair is assembled |
| J-RS, J-FS (16 poles, 3.81 mm) | plug with screw flange, 1827842 | inverted plug with threaded flange, 1858170 | order numbers of the BOM of this package; mating, coding and current are not proved on parts by this team: to confirm by the electrical lead before the first pair is assembled |
| J-PWR-L (7 poles, 5.08 mm) | MSTB 2,5/ 7-STF-5,08, 1778030 | fixed half, 1825556 | order numbers of the BOM of this package; mating, coding and current are not proved on parts by this team: to confirm by the electrical lead before the first pair is assembled |

Exchange of a half: unplug the pair with the circuit dead. Mark every conductor with its pole number. Open the screws, take the conductors out, check each ferrule and renew a damaged one (stripping length 7 mm for the 3.81 mm inverted plug). Conductors into the new half pole by pole, torque 0.22 to 0.25 Nm for the 1857935; for the other halves: the maker sheet of the half. Move the coding profile CP-MSTB 1734634 to the same pole position on the new half. Fit the strain relief and the tie or clip of the pair again.

Check after the exchange: pull test of every conductor; continuity pole by pole against the cable list; the coding still refuses the look-alike plug (J-RS against J-FS; J-LIFT, J-CAN1 and J-IO against each other; J-LID against J-5V).

Limits: 1.5 mm2 and 0.75 mm2 conductors enter the 3.81 mm terminals only with ferrules without plastic sleeve ([WP4] section 1.2). J-IO carries the Y32 status row C86: rule 4 of section 1.2 holds for it.

## 7. Charge path

> HOLD: no SB50 plug is bought or fitted from this paper before one colour set is confirmed. The list of the electrical lead of 29 Dec 2026 uses another set (charging red, left arm blue, right arm grey). Housings of one colour mate: with mixed sets the charger plug fits an arm connector.

Parts: charge inlet SB50 (Anderson, housing of the 992 series; grey, see the HOLD above) with wire contacts 5915 and cover Anderson Power 134G1, red; breaker -Q17 Siemens 5SY4132-7 (C32); tap C99 from the robot side stud of -F0 to -Q17, 25 mm2 (this path stays live with -QS1 off); the charger lead 12 AWG with the mating SB50 and two contacts 5915; main fuse -F0 Blue Sea 5112 in holder 5007100 ahead of the tap. A replacement charger of the component list of the electrical lead (procurement list line PWR-005) comes with a bare DC end, 12 AWG: in service that end is terminated without soldering, as in assembly; the type of the termination is to confirm by the electrical lead (question 97 of the handover list).

Section 1.1 holds for all of them: the dead state for work is to be named by the electrical lead, and until then the work is his.

| Part | Exchange without soldering | Tool | Check after the exchange (proposal) |
|---|---|---|---|
| SB50 contact 5915 on a wire | The contact is crimped, never soldered. Cut the old contact off, strip, crimp a new 5915 with the tool the maker names, push it into the housing until it latches. | hand tool 1309G4 | Pull test of the crimp. Polarity of the housing against its mark. A 6 mm2 core is crimped into a 5915 only after the test crimp V-12b is accepted by the electrical lead. |
| SB50 housing | Release both contacts from the housing, new housing of the same colour and key, contacts in until they latch. | as the maker shows; tool not on record | Mates only with the charger plug; polarity. |
| Breaker -Q17 (5SY4132-7) | Open both terminals, unclip from the rail, new breaker of the same number, conductors back, 2.5 to 3.5 Nm. The line side of -Q17 is the tap from the battery and not a pin of the bar ([R-SAF] finding 3). | torque screwdriver | Pull test. Clear distance to the bar pieces beside it and end caps in place. |
| Tap C99 | Live with -QS1 off. Lug M6 on the stud of -F0, on top of the lug of C02, 25 mm2. Ring lugs are crimped. A damaged tap is replaced as a whole lead with the same length, cross section and routing; it is not spliced. | crimp tool for the lug | Routing and fixing as before; no chafing point; the length is the one the electrical lead accepted. |
| Fuse -F0 (5112) and holder (5007100) | Flange nuts on studs 1/4 in-20, ring terminals 1/4 in or M6. New fuse of the same number only. | socket 7/16 in, 8.1 Nm maximum | Cover on. Torque. |
| Charger lead | Bought or made as a lead with crimped contacts; a damaged lead is replaced, not repaired with solder. | - | Pull test of both crimps; polarity. |

## 8. Distribution: WPD 230 and the pin busbar

Parts: distribution block -X1 Weidmueller WPD 230 2X50/2X50 BN (2502610000) on a 35 mm rail of 152 mm on the bracket XB-01, with the breakers -Q19, -Q20, -Q17, -Q16 and -Q18 beside it (order of issue 8); pin busbar Siemens 5ST3730 with feed terminal 5ST3768 on the breaker row. The Blue Sea bus bars 2301 and 2304 are not used and are not a spare part any more. The feed terminal 5ST3768 is proposed to be dropped (decision A15 of the owner of the design for issue 2 of the package): the pin busbar would be fed through the line terminal of the first breaker. The electrical lead drops the terminal in his papers of 29 December 2026; the row MCB-BUS stays as in issue 7 until he applies the change himself. The new cable from -X1 to -Q16 is PRELIMINARY, not for build: fit only together with the change of C61 and of the busbar, which the electrical lead applies.

Section 1.1 holds: the breaker row carries the battery side tap beside the bar.

| Part | Exchange without soldering | Tool | Check after the exchange (proposal) |
|---|---|---|---|
| WPD 230 | Mark every conductor with its clamp. Open the clamps, take the conductors out, unclip the block from the rail, new block, conductors back: one conductor per clamp. 25 mm2: ferrule without collar CIMCO 187455, stripping length 16 mm, 8 Nm (BOM v5.8 and cable list draft 4 of the electrical lead). At the breaker end of such a cable: ferrule CIMCO 187134. The cover is closed again. | torque tool for 8 Nm | Pull test of every conductor. Torque. |
| Feed terminal 5ST3768 (only if it is kept) | Open the conductor, take the terminal off the bar, new terminal, 1 to 2 Nm. | torque screwdriver | Seat on the bar; pull test. |
| Pin busbar piece 5ST3730 | The bar is cut to length before it is fitted; a spare piece is cut and gets its end caps at the bench, not at the robot. Open the terminals of all breakers of that piece, lift the bar out, new piece in, every pin fully in its terminal, 2.5 to 3.5 Nm at the breakers. | torque screwdriver | Every pin seated; end caps on both ends; clear distance to the next node; torque of each breaker terminal. |
| A breaker on the bar | Open its terminals and the terminals of its neighbours on the bar as far as needed to free the pin; unclip; new breaker of the same number; 2.5 to 3.5 Nm. | torque screwdriver | As the row above for the breakers that were opened. |

Levers of the breakers -Q19, -Q20, -Q17, -Q16 and -Q18 on the bracket XB-01, by the check on the model with the cables of harness build 3, covers and panels off.

Configuration A1, before work on the bracket: before the leads are laid, a hand of 60 mm on edge reaches the row from the front. With the leads in place no hand comes straight from the front: the levers of -Q17, -Q16 and -Q18 have no free way, and a finger reaches -Q19 and -Q20 almost only from steeply above.

Configuration B1, before work on the bracket XB-01: with the Thor and the cables in place no lever has a free way. The model shows no free straight way, neither for a hand from the front to the bracket nor for one finger from any side to the levers of its breakers -Q19, -Q20, -Q17, -Q16 and -Q18. Without the cables a finger has a free way to every lever, mostly from below and from the side; a hand of 60 mm has 3 of 90 places from the front (best at height 115, Z 4) and a hand of 80 mm has none. The model holds the leads stiff; how far they give way shows only on the robot. In B1 the Thor comes out only with the bridge off (replacement instructions, section 7).

A1 and B1: how these breakers are switched with the leads in place, and in which switched-off state of the robot, is a question to the electrical lead (open point OP-527). Until it is answered: if a device or a lever is not reached, do not push cables aside: stop and report.

Not settled and therefore not service work yet: the form of the bar pieces (one piece or cut pins), the conductor that shares a terminal with a bar pin at -Q19, and which breakers share a bar ([R-SAF] findings 3 to 5); the conductor class of the feed in the 25 mm2 clamp ([WP4] section 5.3).

## 9. The second lift column position (BP000 and BP050) seen from service

The plate MEC-019 rev G carries two hole patterns for the lift column: BP000 (holes H3 to H6) and BP050 (holes H9 to H12), 50 mm apart in the driving direction ([BP]; decision K46-1). In package rev 4.6 issue 3 the plate is released as rev G: 374 x 140 x 10, 24 mm longer at the rear than rev F, material, thickness and hole patterns unchanged; the cover OAMR2-COV-01 R9 has the longer lift cut-out for it (decision K46-48 item 3 in the decisions record of rev 4.6 (project record)). Moving the column is an assembly operation with its own guide step; from the side of service:

1. The column cannot be moved in place. Its four screws enter from below through the plate, so MEC-019 comes off the arch first (four screws at H1, H2, H7, H8) and goes back on with the torque and the order of the guide step.
2. The holes of the position that is not used stay empty. They are not plugged with screws.
3. The lift foot covers (LFS-01-A, LFS-01-B, LFS-02, LFS-03) and the two stored hex keys belong to BP000 only. At BP050 the cover LFS-03 and two rear quarter shells do not fit; they are taken off and stored with the robot, not forced on.
4. Cables that run from the chassis to the column and the head need up to 50 mm more free length at BP050. The study lists C07, C09, C16, C19, C24, C31, C32, C40, C45 and C46, and asked to look at C27 and C49, which were removed in package rev 4.6 issue 7; the number C27 is used again in issue 8 for the lead from the hub to the head camera. Before the first power-up after a move: each of these cables has slack over the whole lift stroke and no tie is under tension.
5. At BP050 the head camera housing stands further out over the edge of the base than at BP000 ([BP]). Service marks the robot as "column at BP050" on its record, so that covers, transport fixtures and the service position of the head are chosen for that position.
6. The strength check of the plate for both positions is on file: 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md. Its result is PASS at BP000 and at BP050 with safety factor 1.5; its status is Prototype candidate, because the proof stress of the plate and a part of the masses are assumed. It says that the column at BP050 stands softer than at BP000, and it leaves open for the built robot: the tightening torque of the four column screws, the joint test at 18 Nm and the tilt of the column at BP050. Until the electrical lead has closed these, service moves a column to BP050 only on his word.
7. OP-509 is decided before an arm is moved: in the model, at joint 2 = -10 degrees, each arm touches the fixed profile of the lift column at joint 1 from -45 to -10 degrees, and at joint 2 = 190 degrees at joint 1 from 135 to 170 degrees. After a move the lift is treated as newly assembled: the checks of the guide step, and the lift test on the decision of the electrical lead ([GATES] gate 7 is his test; these notes do not write it).

### 9.1 Use limit of the lift (decision A7 of the owner of the design for issue 3 of the package)

"Use limit of the lift until DOLD confirms the lateral rating: under payload with the lift fully out the robot does not travel with one or both arms to the side; this covers also one arm to the side with the other arm up, and bent elbows." The assembly guide and the open points register carry the same sentence; the register carries the question to the maker of the lift.

Basis of the use limit: with the lift fully out and the payload in the hands, the calculation gives in the side load case (1 g with 0.5 g to the side) a largest roll moment at the foot of the lift column of 249.3 Nm in pose E2 (right arm straight, to the right and 26 degrees above the horizontal; left upper arm up and 10 degrees inward, elbow bent 53 degrees with the forearm bent over to the right), against the dynamic lateral rating of the maker of the lift of 225 Nm (ratio 1.11; static lateral rating 450 Nm, ratio 0.55), and the calculation is above the dynamic rating in four poses: SU (right arm horizontal to the right, left arm straight up; 230.0 Nm, ratio 1.02), E1 (right arm to the right and 27 degrees above the horizontal, left arm up and 10 degrees inward, both arms straight; 240.1 Nm, ratio 1.07), E2 (as named; 249.3 Nm, ratio 1.11) and E4 (right arm straight and horizontal to the right; left upper arm to the rear, 10 degrees below the horizontal and 10 degrees inward, elbow bent 79 degrees with the forearm turned toward the right side; 233.6 Nm, ratio 1.04), where E2 and E4 are the two poses with bent elbows, which the robotics review did not check for contact, so that their values are upper bounds. (the sentence of the structural engineer, use_limit_A14_basis.txt (project record), signed 22 Dec 2026 02:25; the calculation: 13_Calculations/BP050_support_structure_strength.md, sections 7 and 8; nothing was measured). No part is changed for it.

The hold on tests with payload and the lift fully out is lifted in package rev 4.6 issue 3 (decision K46-48 item 4 in the decisions record of rev 4.6 (project record); open points register OP-223): calculation note ARCH-01, issue 2, has the result pass (13_Calculations/ARCH-01_calculation_issue2.md), with the lift base plate MEC-019 rev G and the cover OAMR2-COV-01 R9, which are released. It is a calculation of the structural engineer; nothing was measured.

OP-509 is decided before an arm is moved: in the model, at joint 2 = -10 degrees, each arm touches the fixed profile of the lift column at joint 1 from -45 to -10 degrees, and at joint 2 = 190 degrees at joint 1 from 135 to 170 degrees. For service: the use limit holds for every test drive after an exchange and after a move of the lift column, at BP000 and at BP050. Service does not drive a robot in a pose of the use limit for any check; a check that would need it waits for the answer of the maker (open point SV-13). For which robot the lifted hold holds, word for word (decision K46-48, fifth addendum, item 2, in the decisions record of rev 4.6 (project record)): "The lifted hold and the result of the calculation note hold for a robot with the plate MEC-019 rev G and the cover OAMR2-COV-01 R9 built in; on a robot with a lift base plate of an earlier revision the hold on tests with payload and the lift fully out stays. Which plate is built in is read from the record of the robot; where the record does not name the revision of the plate, it is to confirm by the electrical lead before such a test." Which plate is built in is not judged by eye. The lift test of the electrical lead ([GATES] gate 7) is a bench test: the column stands on the bench and not on a robot.

### 9.2 Use limit for the payload (rating of the motor wheel pair)

Decision of the owner of the design: addendum 1 to package rev 4.6 issue 4, point G3. The rating of the motor wheel pair with its source, the limit that follows from it and the rule, with its conditions, by which a limit is set again, follow here. In the words of the structural engineer ([PT]): "The motor wheel pair is rated 120 kg per pair; source: written confirmation of the maker ZLTECH of 24 November 2026 (e-mail of a sales engineer to the owner of the design); the maker drawing V1.00 of 9 October 2026 prints another value, which the maker names an error. Limit of use from this rating: the payload is at most 8.2 kg in configuration A1 and 5.8 kg in configuration B1; this is the payload of the two arms together, not of each arm (rated payload of the robot: 8.2 kg, 2 x 4.1 kg). With that payload the driven wheel pair carries 120.0 kg (A1) and 119.9 kg (B1), the castors counted as carrying nothing. The limit holds for every test and every use with payload. The limits of 8.2 kg (A1) and 5.8 kg (B1) are figures of the mass budget and not of a weighed robot. The payload limit of a configuration is set again only when its first complete robot is weighed (register entry OP-334): 120 kg less the weighed mass of the complete robot without payload, rounded down to 0.1 kg and not above the rated payload of 8.2 kg. For this rule the weighed mass is the sum of the readings of the scales plus one reading step for each scale that is read, so that a coarse reading step of the scales cannot put the pair above its rating. Any mass that is added to the robot beyond the budget takes the same amount from the payload that the pair can carry. The limit that is set at the weighing is a use limit of the same kind and no new open point. The rule holds only with these conditions. Complete means that every part of the configuration is fitted, the upper module with the arm post and both arms, the covers and the battery included. A weighing of a robot that is not complete sets no payload limit; the weighing before the check of guide step 35 is such a weighing. The only exception: the parts that are fitted after the weighing are counted in a way that the electrical lead has confirmed in writing. Until a limit is set in this way the figures of the mass budget hold. A limit that is set at a weighing holds for the robot that was weighed, and for no other robot. Every further robot of a configuration is weighed complete and its limit is set under the same rule; until then the lower of the figure of the mass budget and the limit of the first robot of that configuration holds for it. If the rule gives zero or less, no payload is put into the arms, and the result is reported to the design team before any use of the robot. The builder works the limit out on record R-13 of the commissioning paper (OAMR2-DOC-030) and sends that record with the readings of the scales to the design team. A limit that is higher than the figure of the mass budget is not used before the structural engineer of the design team has confirmed it in writing; a lower limit holds at once. The allowance of one reading step for each scale covers the reading step only; the accuracy of the scales is not covered by it and stays with the method of weighing that the electrical lead confirms." The three limits together: 8.2 kg (A1), 5.8 kg (B1) and 4.3 kg (B1 with the Thor option kit; kit on HOLD, limit PRELIMINARY).

How the limit is read, in the words of the same block: "payload of the two arms together, not of each arm; it is a use limit and changes no part and no rated payload of the robot". The configurations A1 and B1 are the two configurations of the mass budget of the calculation note of the wheel mounts (its section 2). On the document for the rating the same block says: "Until that document is on record the hold point stays and no weight is added (register entry OP-217)." The current rule stands in OAMR2-DOC-030, section 7, item 7. It gives three limits, for the two arms together: 8.2 kg in configuration A1, 5.8 kg in B1 and 4.3 kg in B1 with the Thor option kit (kit on HOLD). No maker document was opened for these notes (section 0).

The same limit stands in the assembly guide (step 35, point 7 of the box "To confirm before the check"), in the commissioning paper (11_QA/First_power_on_and_commissioning_rev4.6.md, section 7, item 7 of the limits) and in the calculation note of the wheel mounts (13_Calculations/Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md, section 3).

For service: the limit holds for every test drive and every check with payload after an exchange and after a move of the lift column, the tests with payload and the lift fully out of section 9.1 included: the lifted hold of that section releases no payload above this limit. It stands beside the use limit of the lift (section 9.1); both hold together. OP-509 is decided before an arm is moved: in the model, at joint 2 = -10 degrees, each arm touches the fixed profile of the lift column at joint 1 from -45 to -10 degrees, and at joint 2 = 190 degrees at joint 1 from 135 to 170 degrees. The configuration of a robot is read from its record. A limit is set again only under the rule and its conditions in the sentence above: the builder works it out on record R-13 of the commissioning paper (item 7 of its limits) and sends that record to the design team, and a weighing of a robot that is not complete sets none, the only exception being the one of the conditions. Service reads record R-13 of the robot that it works on: R-13 is one record for each robot and names the robot that was weighed. Where it holds a limit that was set under the rule for that robot, that limit holds; if it is above the figure of the mass budget, only with the written confirmation of the structural engineer in the record. Where it holds a result of zero or less, no payload is put into the arms. In every other case the payload is not above the figure of the mass budget in the sentence above, nor above what the conditions say for a further robot of a configuration; where service cannot read this from the records, it asks the design team before a test with payload. The rated payload of the robot in the sentence above is not the payload limit: in configuration B1 the figure of the mass budget is lower. Service works out no limit of its own and changes none. For an exchange the sentence "Any mass that is added to the robot beyond the budget takes the same amount from the payload that the pair can carry." means: a part that is added to the robot, or a part that is heavier than the one it replaces, takes that amount from the payload that the pair can carry. It is a use limit: section 11 has no row for it. The rating is 120 kg per pair, confirmed by the maker in writing on 24 November 2026. The hold point of the check at rated load stays (open points register OP-217): no weight is added before the answer of the electrical lead on the rating of the hub motor pair is on record. The written confirmation of the maker (120 kg per pair, 24 November 2026) exists; the electrical lead has to put it on record before weight is added. These notes ask nothing of their own.

## 10. Spare parts of package rev 4.6

Maker numbers as they stand in [PL] and in the papers named; no number is new. Quantities per robot and the spare stock are set by the procurement manager; this list only says what a spare must be.

> HOLD: no voltage is put on the lift plug before the electrical lead has found and labelled the two motor wires (yellow, grey) with a meter on the delivered lift. The maker papers contradict each other, so this package names no pair of positions as the right one. The steps are not carried out before this paper is printed again with the positions that the electrical lead has named in writing in the place of 1 and 8.

| Module | Maker and number | Line in [PL] | Note for the store |
|---|---|---|---|
| Lift controller board | STMicroelectronics NUCLEO-G491RE | CTL-017 | passes bench gate 6 before use; bridges as shipped |
| Base controller board | STMicroelectronics NUCLEO-H723ZG | CTL-001 | - |
| Lift power stage shield | Infineon BLDCSHIELDIFX007TTOBO1 | CTL-017-BRIDGE | used as delivered |
| Screw shield of the lift controller | DFRobot DFR0060, one panel, broken into two halves | LB-SHIELD-P, LB-SHIELD-F | from issue 8 on in place of the DFR0131; fleet line on hold until the bench gates |
| Lever connectors of the lift lead | WAGO 221-412 (2 pieces, motor wires), WAGO 221-413 (2 pieces, Hall wires) | LEV-412, LEV-413 of the BOM proposal of issue 8 | on the floor of lift box B |
| Lead to the lift plug | Molex 215328-2083, 0.6 m, 8 positions, eight black wires | to add by the procurement engineer | fit on the plug of the delivered lift to check first; HOLD on the lift plug: guide step for the lift base plate |
| Distribution block black | Phoenix Contact PTFIX 6X1,5 BK 3002781 | LB-PTFIX-BK-P, -F | - |
| Distribution block red | Phoenix Contact PTFIX 6X1,5 RD 3002765 | LB-PTFIX-RD-P, -F | - |
| Distribution block grey | Phoenix Contact PTFIX 6X1,5 GY 3002757 | LB-PTFIX-GY-P, -F | - |
| Resistors 4.7 kOhm, 6.49 kOhm, 1 kOhm, 10 kOhm, 2.2 kOhm, 47 kOhm, 3.9 kOhm | metal film 0207, 0.6 W, 1 %; maker number not shown on the supplier page | R-4K7, R-6K49, R-1K, R-10K, R-2K2, R-47K, R-3K9 (-P and -F) | kept sorted and labelled by value |
| Diode | BAT85, DO-35; maker of the parts bought to confirm | D-BAT85-P, -F | - |
| Insulating sleeve | type to confirm by the electrical lead | SLEEVE-P, -F | - |
| Y32 interface module | Finder 38.91.7.024.9024 | Y32-IF-P, -F | relay insert 34.81.7.024.9024 as its own spare: to decide |
| Component plug | Phoenix Contact P-CO 3036796 | PCO-P, -F | spare plugs are loaded with their resistor and labelled at the bench |
| Disconnect terminal block | Phoenix Contact PT 2,5-TG 3210185 | PT-TG-P, -F | end cover D-PT 2,5-MT 3211003 and end clamp CLIPFIX 35-5 3022276 are named in [DIM-H]; they have no line in [PL] yet |
| 3.3 V converter | Mean Well DDR-15G-3.3 | PWR-032-P, -F | - |
| CAN transceiver board | KamamiLabs KAmod CAN TJA1051 (from package rev 4.6 issue 7; it replaced the Waveshare SN65HVD230 CAN Board, SKU 3945) | CTL-CAN-K | only with the header fitted by the supplier or a contract shop; the mating 3-pin bus plug is not listed with the board by the maker: a separate part, to confirm. No spare carrier CBC-01 is printed before the delivered board is measured (OP-502) |
| Connector pair 7 poles 3.81 mm, J-LIFT and J-CAN1 | Phoenix Contact 1827758 with 1858086; coding profile CP-MSTB 1734634 | CTL-016-7P (on hold) | the coding profile is named in [WP4] section 1.2 and has no line in [PL]; the cable housing KGG-MC 1,5/ 7 1834398 belongs only to the pair 1803620 with 1857935 (J-IO, choice B) |
| Other connector pairs (J-PWR-L, J-RS, J-FS, J-LID, J-5V) | order numbers: section 6 | CTL-016-X (on hold) | [WP4] section 1.2 |
| Arm power lead with the plug fitted by the supplier | lead with Amass XT30(2+2)-F.G.B, 2 x 16 AWG, 300 mm; no catalogue item found | J-ARM-LEAD (on hold) | never a plug soldered by us |
| Lever splicing connector of the arm lead | WAGO 221-612 | J-ARM-SPL (on hold) | its place on the lift top is open |
| Distribution block -X1 | Weidmueller WPD 230 2X50/2X50 BN (2502610000) | DIST-FEED | - |
| Pin busbar | Siemens 5ST3730 | MCB-BUS-1 | a spare piece is cut and capped at the bench |
| Feed terminal | Siemens 5ST3768 | MCB-BUS-2 | stays with the line MCB-BUS as in issue 7; the electrical lead drops it in his papers of 29 December 2026: no spare is bought |
| Charge breaker -Q17 | Siemens 5SY4132-7 | MCB-C32 | - |
| Lift breaker -Q20 | Siemens 5SY4110-7, 10 A | MCB-C16 (the line name stays) | always together with cable C16 at 2 x 0.75 mm2 |
| Breaker of a ZBLD drive (Option B bench robot) | Siemens 5SY4110-7 | MCB-C10-B | - |
| Main fuse -F0 | Blue Sea Systems 5112 | PWR-003 | - |
| Fuse holder | Blue Sea Systems 5007100 | PWR-003-H | - |
| Charge inlet housing | Anderson Power Products SB50, 992 series, grey | PWR-019 | HOLD on the colour set: section 7 |
| Cover of the charge inlet | Anderson Power 134G1, red | PWR-019-CV | - |
| SB50 wire contact | Anderson Power Products 5915 | PWR-019-C | crimp only, tool 1309G4 |
| Braking resistor PWR-010 | ARCOL HS100 5R0 F, the resistor of the model and the guide (decision A2 of the owner of the design for issue 2 of the package; decision K46-38 in the decisions record of rev 4.6 (project record)); the spare is bought with its two leads fitted by the supplier or by a contract shop. The pre-wired HS100F 5R F is not the spare: it does not fit the resistor bracket HSB-01 and is not a drop-in (decisions K46-11 and K46-25 item 3) | PWR-010; the lines PWR-010 and PWR-010-ALT of [PL] were written before decision A2 and are brought in line with it by the procurement manager | The two lead joints on the solder lugs are never made by our assemblers or by service (11_QA/Solder_audit_rev4.6.md, row SA-049). A resistor without fitted leads is not put into the store. The joint of the fitted leads to the RES leads of the wheel drive (or straight into the drive terminal) and the current of the leads: approval of the electrical lead (question 72 of the handover list). The exchange step is written after that approval: open point SV-12 |
| Ultrasonic sensor | MaxBotix MB1240; code with wire attach to confirm with the maker | SNS-002 | never a sensor with leads soldered by us |
| Screen supply switch | Pololu 2812; candidate replacement DFRobot DFR0457 | UI-SW, UI-SW-ALT | on hold; the replacement is not a drop-in ([WP4-L]) |
| Printed parts of lift box B | MEC-024-B body rev T and lid rev N, MEC-024-C rev B, MEC-024-D rev A | made parts | state PRELIMINARY (decision K46-29): not printed before the written release. The reason, in the sentence of the state: "PRELIMINARY: do not print before the delivered shield DFR0060 is measured (bench gate 1). The CAN pair on the pins PB8 and PB9 of the NUCLEO-G491RE is pending, per draft PR #30; the body may change." (Open points register OP-324.) After the release a spare is printed from the package files, not bought |

No longer spare parts: the optocoupler board SFH617A-3, the regulator LM3940 with its capacitors and carrier board, the board headers of CTL-016, the Blue Sea bus bars 2301 and 2304. The lift controller is the NUCLEO-G491RE only (package rev 4.6 issue 5; the electrical paper of lift box B [WP2] says: "Approval of issue 4 superseded in issue 5, G491RE only (input of the electrical lead of 24 Dec 2026)"): the spare part is the NUCLEO-G491RE (row "Lift controller board" of the table above), and the alternative board of issue 4 is not a spare part.

## 11. Open points of these notes

| No. | Open point | What blocks it | Who closes it |
|---|---|---|---|
| SV-1 | Dead state for work, per module or as one rule; isolation of the charge tap, -Q17 and the inlet | findings 2 and 3 of the safety review | the electrical lead |
| SV-2 | Which steps of a bench gate are repeated after an exchange | the gates are not run yet | the electrical lead |
| SV-3 | Release tool of the PTFIX; drive, torque and screw face of the DFR0060 terminals; torque of the IFX007T power terminals; free length of the feeds W1 to W5; torque of the frame and retainer screws; on the first print: retainer stops and posts, key hole dia 6, pocket play of the PTFIX blocks, feather edge of the lid at the right wall; a printed hold for the two halves of the DFR0060 while the IFX007T is pulled; room for a USB plug with the box on the robot | parts not in hand; bench gate 1; the printed parts are PRELIMINARY (decision K46-29; open points register OP-324); open points 1, 3, 8, 12 and 14 to 16 of 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md | the electrical lead at the gate, then the service engineer writes the step |
| SV-4 | Blade sizes for the PT 2,5-TG and the Finder release are values of the placement proposal, not maker values | maker documents not opened for this point | to confirm on the delivered unit |
| SV-5 | Relay insert of the Finder module as its own spare | owner decision | the owner |
| SV-6 | Order numbers of the connector pairs other than the verified 7-pole pair | the maker pages could not be opened when these notes were written | procurement manager |
| SV-7 | End cover 3211003, end clamp 3022276, Finder separators 093.01 and the coding profile 1734634 have no line in the procurement list (61 lines read on 20 Dec 2026) | list of the procurement manager | procurement manager |
| SV-8 | CAN boards: carrier CBC-01 rev A at the four places (three in the control cartridge, one in lift box A), PRELIMINARY: hole places, thickness and height of the board are not on record; on the raised board of the cartridge (CAN2) the parts, the header and its leads may be at most 14.2 mm high (nothing on the deck stands above 215 mm, rule of the LiDAR), to confirm on the delivered unit; not tried on parts | measurement of a delivered board (OAMR2-DOC-032, sheet 7), then the design team confirms the files of the carrier or issues a new revision; form of the header lead by the electrical lead | senior mechanical design engineer with the electrical lead |
| SV-9 | Column at BP050: torque of the four column screws, joint test at 18 Nm, tilt of the column; cable free lengths on the first build | open points of 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md section 9; first build | the electrical lead |
| SV-10 | These notes are not in the service manual of the package yet | the manual is written by the technical writer | technical writer, after the review by the independent QA engineer |
| SV-11 | Closed on 21 Dec 2026. Section 3 took the screws, the places and the service steps of lift box B from a paper whose sign line carried no time yet. The paper is signed now, and these values of section 3 were found again in it: the screws ISO 10642 M3 x 8, ISO 4762 M3 x 6 and ISO 4762 M6 x 12, the lid pulled 8 mm to the rear, the stack 7.8 mm inside the raised cover, 0.3 mm of air at the retainer stops checked with a feeler, the key hole, the order and the labels of the five blocks | nothing | closed by the service engineer |
| SV-12 | Braking resistor PWR-010. Decided by the owner of the design (decision A2): the resistor stays the ARCOL HS100 5R0 F, and its two lead joints are made by the supplier or a contract shop, never by our assemblers or by service. Open for these notes: the exchange step | approval of the electrical lead for the joint of the fitted leads to the wheel drive (question 72 of the handover list) | the electrical lead; then the service engineer writes the step |
| SV-13 | Use limit of the lift (section 9.1): the maker of the lift has not confirmed the lateral rating for the poses of the use limit | answer of the maker of the lift to the question in the open points register | the role that the register names for that question |
| SV-14 | Closed in issue 11 of these notes: the hold on tests with payload and the lift fully out is lifted in package rev 4.6 issue 3 (holds for a robot with plate MEC-019 rev G and cover OAMR2-COV-01 R9 built in; with a plate of an earlier revision the hold stays) (section 9.1) | nothing; closed by decision K46-48 item 4 (open points register OP-223) | closed |

What was not done: no exchange was tried; no time per exchange was estimated; the existing 10_Service documents were read but not changed; no torque or size was taken from memory.

## 12. What issue 2 changes against the issue of 2026-12-20 19:28

These notes were not part of the review review_wp8_test_by_safety.md (project record). The changes follow an order of the system architect of 21 Dec 2026 and two papers that changed after the first issue.

| Change | Reason | Where |
|---|---|---|
| The braking resistor row is open and carries no status word; the HS100F is no longer named as the spare part | order of the system architect after the solder audit issue 2 (11_QA/Solder_audit_rev4.6.md section 6 item 10); decision K46-11 | section 10 row "Braking resistor PWR-010"; open point SV-12 |
| The mechanical paper of lift box B is signed; section 3 compared with it | 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md signed by its author | section 0 row [MECH]; open point SV-11 closed |
| The CAN board of the lift end stands in lift box A | [WP4-P] section 9 item 7 | section 3 table row of the CAN board; section 5; open point SV-8 |

These notes print no number of solder joints per robot. The one number for other papers is in the solder audit (11_QA/Solder_audit_rev4.6.md), section 2.2 (162 in 23 rows).

## 13. What issue 3 changes against issue 2

These changes follow the order of the system architect of 21 Dec 2026 01:21 (decision K46-29) and issue 2 of the mechanical paper of lift box B (signed 2026-12-21 01:17:04). No exchange step changed its order.

| Change | Reason | Where |
|---|---|---|
| The four printed parts of lift box B are PRELIMINARY and are not printed before the delivered DFR0131, record of issue 7 (since issue 8 the DFR0060 is the shield of the design), is measured at bench gate 1; the status word stays Prototype candidate | decision K46-29 | section 0 row [MECH]; section 3 first paragraph; section 10 row "Printed parts of lift box B"; open point SV-3 |
| First-print checks: feather edge of the lid at the right wall, pocket play of the PTFIX blocks, key hole dia 6 | decision K46-29 items 7 and 8; [MECH] open points 8, 12 and 15 | section 3, paragraph "Open for lift box B"; open point SV-3 |
| Key sizes 2, 2.5 and 5; step numbers of the order of assembly | [MECH] issue 2, sections 7.1 and 7.2 | section 2, four tool rows; section 3.1 step 7 |
| The DFR0131, record of issue 7 (since issue 8 the DFR0060 is the shield of the design), is held down by hand while the IFX007T is pulled; the board screw lies under the edge of the shield; the firmware is loaded on the bench or with the box off the lift until the room for a USB plug is confirmed | [MECH] issue 2, section 7.4 and open point 14 | section 3.1 step 5; section 3.2 row of the controller board |

## 14. What issue 4 changes against issue 3

These changes follow the second addition of the system architect of 21 Dec 2026 01:44 (decision K46-29). No exchange step is changed.

| Change | Reason | Where |
|---|---|---|
| The spare parts row reads "state PRELIMINARY (decision K46-29): not printed before the written release" and quotes the sentence of the state word for word | decision K46-29 item 2; constant LIFTB_HOLD of pkgfacts45.py (project record) | section 10 row "Printed parts of lift box B"; section 3 first paragraph |
| The mechanical paper of lift box B is cited in its issue 3 (signed 2026-12-21 01:46:45), which says that no step of its section 7.2 and no size is changed | 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md, head, section 7.2 first line and section 15 | section 0 row [MECH] |
| The open points register is cited for the landing of the +5 V supply and of the CAN pair | open points register OP-324 | section 10 row "Printed parts of lift box B"; open point SV-3 |

## 15. What issue 5 changes against issue 4

By order of the system architect of 21 Dec 2026 02:30. No exchange step, tool or spare part is changed.

| Change | Reason | Where |
|---|---|---|
| The mechanical paper of lift box B is cited with its sections 16 and 17 (signed 2026-12-21 02:02:01 and 02:14:02), which correct what the four drawings print and touch no geometry, body or revision letter | 12_Electrical_drafts/Lift_box_B_mechanics_rev4.6.md, sections 16 and 17 | section 0 row [MECH] |

## 16. What issue 6 changes against issue 5

By order of the system architect of 21 Dec 2026. No exchange step, tool, spare part or revision letter is changed; only the way one sentence names two parts.

| Change | Reason | Where |
|---|---|---|
| Body and lid of lift box B are written "printed parts MEC-024-B body rev R and lid rev N", in the form of the spare parts row of section 10 | body and lid share the part number MEC-024-B and carry two letters in the drawing indexes of this package (body rev R, lid rev N); the check of revision letters of the package documents read the letter of the body, written directly after the part number, against the letter of the lid | section 3 first paragraph |

## 17. What issue 7 changes against issue 6

By order of the system architect of 21 Dec 2026 04:16. No exchange step, tool, spare part or revision letter is changed.

| Change | Reason | Where |
|---|---|---|
| The mechanical paper of lift box B is cited in its issue 5 (signed 2026-12-21 04:00:00); its issues 4 and 5 (sections 18 and 19) are wording and a record of the print documents | the paper goes into the package in this issue; its sections 18 and 19 were read for this issue | section 0 row [MECH] |
| The electrical paper and the part dimensions paper of lift box B are cited as last signed on 21 Dec 2026 04:05 | their corrections of that day were read for this issue (the wording of the wiring choices, the sentences that no wiring drawing of the three fallbacks exists, the names of the box of package rev 4.5 without a revision letter); they change no value | section 0 rows [WP2] and [DIM-L] |
| The papers of the work packages that go into the package are named by their package path (14 places) | decision K46-33 item 1; the same naming as in the validation checklist | section 0 and every later place that names one of these papers |

## 18. What issue 8 changes against issue 7

By an order of the system architect of 21 Dec 2026 09:29, for package rev 4.6 issue 2. No exchange step, tool or revision letter is changed.

| Change | Reason | Where |
|---|---|---|
| Use limit of the lift | decision A14 of the owner of the design for issue 2 of the package; the assembly guide and the open points register carry the same sentence | new section 9.1; open point SV-13 |
| The braking resistor PWR-010 is decided: ARCOL HS100 5R0 F with leads fitted by the supplier or a contract shop; the row carries the status word of these notes again | decision A2 | head ("What this paper is not"); section 10 row "Braking resistor PWR-010"; open point SV-12 |
| The feed terminal 5ST3768 is proposed to be dropped; its rows hold only if the electrical lead keeps the part | decision A15; question 95 of the handover list | sections 2, 8 and 10 |
| Record of issue 7; since issue 8 the DFR0060 is the shield of the design. Fallbacks of lift box B: DFR0224 and DFR0060 are not on the component list of the electrical lead of 20 Dec 2026; the wiring drawing of a fallback comes after the delivered boards are measured | section B and decision A7 of the brief of the owner of the design; open points register OP-329 | section 3.2 |
| The solder audit is cited without an issue number where its content is cited | finding R46-40 of the independent reader of the package | sentence after the table of section 12 |
| History of issue 2 of the package: the plate MEC-019 kept rev F and had the state HOLD; that revision is since replaced by rev G (section 21) | decisions K46-39 and K46-40: decision A1 of the owner of the design was not carried out in that issue, stop item: the longer plate would have cut a sheet metal cover | section 9, first paragraph |
| The electrical paper of lift box B is cited as last signed on 21 Dec 2026 09:52 | its Correction 5 of that time (decision A7) was read for this issue | section 0 row [WP2] |
| The number of solder joints per robot is cited as the solder audit states it now; a replacement charger comes with a bare DC end that is terminated without soldering | notice of the system architect of 21 Dec 2026 10:16, after the solder audit; question 97 of the handover list | sentence after the table of section 12; section 7, line "Parts" |
| Nothing changed: these notes do not name the first-build test of the wheel mounts | decision A9 | - |

## 19. What issue 9 changes against issue 8

By an order of the system architect of 21 Dec 2026, after decision K46-43. No exchange step, tool or revision letter is changed.

| Change | Reason | Where |
|---|---|---|
| The sentence of the state of the lift base plate is the short sentence of decision K46-43 item 3, word for word | decision K46-43: decision A1 of the owner of the design is final and is not executed in this issue of the package | section 9, first paragraph |
| Nothing changed: these notes carry no load, no ratio and no sentence of the check at rated load | decision K46-44 item 2 | - |

## 20. What issue 10 changes against issue 9

By an order of the system architect of 21 Dec 2026, after findings R46-47 and R46-53 of the independent reader (reader_i2.md (project record)), the review of the safety engineer (safety_review_i2.md (project record)) and decision K46-46. No exchange step, tool or revision letter is changed.

| Change | Reason | Where |
|---|---|---|
| At that issue the hold on tests with payload and the lift fully out stood beside the use limit, with its end as the state file of the calculation note gave it (package rev 4.6 issue 2; the hold was lifted in package rev 4.6 issue 3); the use limit is no permission for the other arm poses; new open point SV-14 | finding R46-47; finding B1 of the safety engineer; decision K46-46 item 2 | section 9.1; section 11 |
| Directly after the use limit, the sentence of the owner of the design, stands the added line of the decision, word for word; the roll moment is named with its pose of the calculation | decision K46-46 item 1; findings B3 and C7 of the safety engineer | section 9.1 |
| The rows with the safety circuit mark are read from the wire list of the package, with their count; no typed list | decision K46-46 item 6; finding B4 of the safety engineer | section 1.2 item 4 |
| Open point SV-6 names no place of work | finding R46-53 | section 11 |

## 21. What issue 11 changes against issue 10

By an order of the system architect of 22 Dec 2026 and decision K46-48, for package rev 4.6 issue 3. The sentences fixed in AGENT_BRIEF_issue3.md (project record), section 3, are copied word for word by the script that wrote this issue. No exchange step, tool or spare part number is changed.

| Change | Reason | Where |
|---|---|---|
| The lift base plate is MEC-019 rev G, released; the cover OAMR2-COV-01 R9 has the longer lift cut-out | decision K46-48 items 3 and 4 | section 9 |
| The use limit of the lift stands in its one wording; the sentence of issue 2 and the added line of decision K46-46 are not printed any more; the figure of the roll moment stands only inside the basis sentence of the structural engineer, which names its pose | decision A7 of the owner of the design for issue 3 of the package; decision K46-48 item 5 | section 9.1 |
| The hold on tests with payload and the lift fully out is lifted (holds for a robot with plate MEC-019 rev G and cover OAMR2-COV-01 R9 built in; with a plate of an earlier revision the hold stays); open point SV-14 is closed; open point SV-13 names the answer of the maker of the lift only | decision K46-48 item 4 | section 9.1; section 11 |
| The relay insert of the Y32 interface module: the sentence gives the state of the records and puts no question | decision A6 of the owner of the design for issue 3 of the package | section 4 |

## 22. What issue 12 changes against issue 11

By an order of the system architect of 22 Dec 2026, for package rev 4.6 issue 3. No exchange step, tool, spare part number or sentence of the use limit is changed.

| Change | Reason | Where |
|---|---|---|
| The row on the lift base plate in the table of section 18 says that the revision of that time is history and names the revision that replaced it | the old terms check of the package reads a revision of that time as a present statement when the line has no word of history | section 18, sixth row |
| The row of the source [WP2] names the last sign time of the electrical paper of lift box B | its Corrections 6 and 7 of 22 Dec 2026 enter two statements of the electrical lead (direction of the lift motor pins, bench supply of the lift) and change no value, no pin and no terminal; read for these notes | section 0, row [WP2] |
| Nothing changed: the statements of the electrical lead of 21 and 22 December 2026 on his bench (bench supply of the lift, bench evidence, per-drive DC cut-off, host link) name no exchange step of these notes; they stand in the bench gates paper and in the handover list | additions of the owner of the design of 22 Dec 2026 | - |

## 23. What issue 13 changes against issue 12

By an order of the system architect of 22 Dec 2026, for package rev 4.6 issue 3. No exchange step, tool, spare part number or sentence of the use limit is changed; the meaning of both sentences stays.

| Change | Reason | Where |
|---|---|---|
| Rule 2 says that the proto area of a shield is not used in service | the old terms check of the package reads the words for the proto area as a present statement unless the line says that it is not used | section 1, rule 2 |
| The sentence on the parts that left the spare parts list begins with the words "No longer spare parts" | the same check reads the names of the parts of the earlier design as present statements unless the line has a word of history | section 10, sentence below the table |

## 24. What issue 14 changes against issue 13

By an order of the system architect of 22 Dec 2026 (decision K46-48, fifth addendum, item 2, in the decisions record of rev 4.6 (project record); finding R46-69 of the independent reader of the package), for package rev 4.6 issue 3. No exchange step, tool, spare part number or sentence of the use limit is changed.

| Change | Reason | Where |
|---|---|---|
| The wording fixed by that addendum on the robot for which the lifted hold and the result of the calculation note hold stands word for word, in place of the sentence of these notes on the same matter; the sentences of service around it stay | these notes did not say that the hold stays on a robot with a lift base plate of an earlier revision | section 9.1 |
| The short form of that wording stands beside the words on the hold | the same | section 11, open point SV-14; section 21, the row on the hold |

## 25. What issue 15 changes against issue 14

By an order of the system architect of 23 Dec 2026 with its addition (decision K46-49 in the decisions record of rev 4.6 (project record); ruling B5 of the owner of the design: the findings of class C that issue 3 of the package left are cured; list i4_classC_list.md (project record)), for package rev 4.6 issue 4. No exchange step, tool, spare part number or sentence of the use limit of the lift is changed. By an order of the system architect of 24 Dec 2026 (addendum 1 of the owner of the design to package rev 4.6 issue 4, point G3) section 9.2 is new; the sentence of the use limit of the lift in section 9.1 stays word for word. By an order of the system architect of 24 Dec 2026 section 9.2 prints the rule of the weighing with its conditions, as the structural engineer signed them on that day, and says which limit service reads from record R-13 of the commissioning paper. By an order of the system architect of 24 Dec 2026 section 9.2 follows the conditions of the rule as the structural engineer signed them on 24 Dec 2026 14:24 (a limit holds for the robot that was weighed; record R-13 is one record for each robot) and says that the lifted hold of section 9.1 releases no payload above the limit and that the rated payload is not the limit in configuration B1. By an order of the system architect of 24 Dec 2026 (finding R46-100 of the independent reader of the package) the sentence of section 10 on the parts that are no longer spare parts does not list the alternative lift controller board of issue 4 any more: by decision A7 of the owner of the design that board was an approved alternative for the lift controller at that issue, and the sentence said then that, of the two boards, the board that the robot is not built with is not a spare part for that robot. No row of the table of spare parts and no exchange step is changed.

| Change | Reason | Where |
|---|---|---|
| The head names the present issue only; the head lines of the earlier issues stand below this table | finding R46-67 of the independent reader of the package (No 4 of the list) | head; this section |
| The row on the hold says that it speaks of package rev 4.6 issue 2 and that the hold was lifted in issue 3 | finding C5 of the safety review of issue 3 (No 14 of the list) | section 20 |
| Nothing changed: the ruling of the owner of the design on the bench supply of the lift (no adjustable current limit of 7.0 A; Mean Well LRS-200-24 through a 10 A fuse) names no exchange step of these notes; it stands in the bench gates paper, section 1.5 | ruling B3 of the owner of the design for package rev 4.6 issue 4 | - |
| The sources row [WP2] cites the electrical paper of lift box B as last signed 2026-12-24 00:22, with its Correction 8 of 2026-12-23 17:59 (the alternative lift controller board of issue 4; its open points B-21 and B-22). Its Correction 9 of 2026-12-23 22:43 changes words only, in five places; by its own words no value, pin, verdict or open point changed. Its Correction 10 of 2026-12-24 00:22 words the current limit of gate 3 of its section 6 as a question to the electrical lead, in two places; by its own words no value, pin, status word or open point changed. No exchange step is changed. For an exchange of the lift controller board that paper says (I4.8): a binary is loaded only on the board type it was built for | the electrical paper was signed again on 23 Dec 2026 and on 24 Dec 2026 | section 0 |
| Section 9.2 is new: the use limit for the payload from the rating of the motor wheel pair. It carries the rating with its source, the limit of configuration A1 and of configuration B1 in the two arms together, how the limit is read, the rule, with its conditions, by which a limit is set again, which limit service reads from record R-13 of the robot that it works on, and the places where the same limit stands. Every figure and every sentence on the rating and the limit is read from the block of the structural engineer; none is typed. It is a use limit and no open point: section 11 has no new row | addendum 1 of the owner of the design to package rev 4.6 issue 4, point G3; orders of the system architect of 24 Dec 2026 | section 9.2; section 0, row [PT]; head; this section |

## 26. What issue 16 changes against issue 15

By an order of the system architect of 25 Dec 2026, for package rev 4.6 issue 5 (inputs of the electrical lead of 24 December 2026, as the owner of the design passed them on). Worked in by the test and validation engineer. No exchange step, tool or spare part number is changed, and no exchange was carried out.

| Change | Reason | Where |
|---|---|---|
| The lift controller is the NUCLEO-G491RE only; the sentence on two boards of the lift controller is replaced, and the alternative board of issue 4 is named by what it was; the rows of section 25 tell of the two boards, and of subsection I4.8 of the electrical paper, as they stood at issue 15 | the approval of issue 4 is superseded in issue 5 ([WP2], Correction 11; register entries OP-365 and OP-366) | section 10, sentence "No longer spare parts"; section 25 |
| The charge inlet can be live with -QS1 off; a cover of the charge inlet and a warning label are added, both to confirm by him; the rule of section 1.1 on the dead state for work is not changed | statement of the electrical lead of 24 December 2026 (register entry OP-449) | section 1.1 |
| The sources rows [WP2] and [DIM-L] cite the electrical paper of lift box B as last signed 2026-12-25 11:00, with its Corrections 11 and 12, and the part dimensions paper of lift box B as last signed 2026-12-25 11:08 | both papers were signed again on 25 Dec 2026 | section 0 |
| Nothing changed by the other inputs of 24 December 2026 (fuse PNOZ-CF, PNOZ-OV not fitted, braking resistor switch-on voltage, RESET voltage, contactor coils, BMS and charger voltages, pole map of K1 and K2, battery pack): they name no exchange step of these notes; their open points are register entries OP-445 to OP-479 | the same inputs | none |

## 27. What issue 17 changes against issue 16

By an order of the system architect of 25 Dec 2026, for package rev 4.6 issue 5. Worked in by the test and validation engineer. No exchange step, tool or spare part number is changed, and no exchange was carried out.

| Change | Reason | Where |
|---|---|---|
| The body of lift box B is named MEC-024-B body rev S; the lid, the shield retainer and the terminal frame keep their revisions, and the state PRELIMINARY of the four printed parts is unchanged | the body has its next revision in package rev 4.6 issue 5: the depth of its blind bores for heat-set inserts moved to the middle of their tolerance band (list of new revisions of the 3D model engineer; register entry OP-430) | section 3, parts of the box; section 10, row "Printed parts of lift box B" |
| The bracket of the distribution block -X1 is named XB-01 rev D | the bracket has its next revision in package rev 4.6 issue 5: the four holes of its rivet nuts moved to the middle of their tolerance band (register entry OP-438); the sheet metal drawing index carries the new letter | section 8, parts |
| Sections 12 to 26 and the head lines of the earlier issues keep the revisions of their time | they tell what was changed then | none |

## 28. What issue 18 changes against issue 17

By an order of the system architect of 25 Dec 2026, for package rev 4.6 issue 5. Worked in by the test and validation engineer. No exchange step, tool or spare part number is changed, and no exchange was carried out.

| Change | Reason | Where |
|---|---|---|
| The sources row [MECH] cites sections 20 and 21 of the mechanical paper of lift box B with their sign times and says what each of them changes | the two sections were signed after the issue of that paper that these notes cite (2026-12-24 10:52:42 and 2026-12-25 12:45:11); its head still names issue 5, and the row keeps that citation; section 3 of these notes names the body by the revision of section 21 since issue 17 | section 0, row [MECH] |
| Sections 12 to 27 and the head lines of the earlier issues keep the revisions of their time | they tell what was changed then | none |

## 29. What issue 19 changes against issue 18

By an order of the system architect of 25 Dec 2026, for package rev 4.6 issue 5. Worked in by the test and validation engineer. No exchange step, tool or spare part number is changed, and no exchange was carried out.

| Change | Reason | Where |
|---|---|---|
| The sources row [MECH] says that the head of the mechanical paper of lift box B names issue 7 and no longer says that it names issue 5 | the 3D printing engineer corrected the head of that paper in its section 22 (signed 2026-12-25 23:23:31), after issue 18 of these notes was signed; the row keeps the citation of issue 5, and no step of these notes comes from that section | section 0, row [MECH] |
| Sections 12 to 28 and the head lines of the earlier issues keep the wording of their time | they tell what was changed then | none |

## 30. What issue 20 changes against issue 19

By an order of the system architect of 26 Dec 2026, for package rev 4.6 issue 6 (decision K46-55). Worked in by the test and validation engineer. No exchange step, tool or spare part number is changed, and no exchange was carried out. OAMR2-DOC-030 of that issue (signed 2026-12-26 14:20) names record X16 in item 28 of its section 2.

| Change | Reason | Where |
|---|---|---|
| Section 1.4 is new: at each service the marks on the four lower screws of the arm post MEC-003 are looked at, and the look is written into record X16 of the robot; a moved mark is a fail | points 8 and 9 of the first-build check of the lower joint, which the structural engineer wrote for the fixing of the arm post (decision K46-55; open points register OP-395 and OP-495); the check itself is still to be done at the first build | section 1.4 |
| Sections 12 to 29 and the head lines of the earlier issues keep the wording of their time | they tell what was changed then | none |

## 31. What issue 21 changes against issue 20

By an order of the system architect of 26 Dec 2026 (text fixes after the independent safety review of package rev 4.6 issue 6), with its additions. Worked in by the test and validation engineer. No exchange step, tool or spare part number is changed, and no exchange was carried out. OAMR2-DOC-030 of that issue (signed 2026-12-26 18:33) names, in limit 6 of its section 7.3, the look after the first 10 hours of use, who makes it and where it is recorded.

| Change | Reason | Where |
|---|---|---|
| Section 1.4 prints, behind what service does at each service, the ruling of the system architect of 26 December 2026 on a moved mark, word for word: what holds for the robot, that the screws are not tightened again, who makes which look, and what is reported | the ruling answers a point of the independent safety review of package rev 4.6 issue 6 (a moved mark found on a complete robot); the text was read from the rulings of the system architect by the script that wrote this issue | section 1.4 |
| Sources row [WP2]: the wiring paper of lift box B is named as last signed 2026-12-26 17:40, with its Correction 13 | that correction changed words only, on the two Hall lines of the lift | sources table |
| Sections 12 to 30 and the head lines of the earlier issues keep the wording of their time | they tell what was changed then | none |

Head line of issue 24, told in the past:

Issue 24 of 2026-12-28 16:08 replaced issue 23 of 2026-12-28 12:24 (copy: service_notes_rev46.md.issue23 (project record)). New in that issue, for package rev 4.6 issue 7: the three CAN boards of the control cartridge stood side by side on single carriers and no longer one above the other. Section 5 (exchange of one board without lifting another carrier), two rows of tools in section 2 and open point SV-8 followed. No exchange was carried out.

Head line of issue 23, told in the past:

Issue 23 of 2026-12-28 12:24 replaced issue 22 of 2026-12-28 05:40 (copy: service_notes_rev46.md.issue22 (project record)). New in that issue: the service engineer read the lines that the test and validation engineer had worked in with issue 22 for package rev 4.6 issue 7. Confirmed as they stood: the note on the cables at BP050, and the sentence of the structural engineer in section 9.2. Corrected: section 5 (the way to a board that sits on a carrier, the fit of a new board on its carrier, the pin pitch of the header, the place of the lift end board, the open points), its row in section 3, three rows of tools in section 2, the spare part row of the board in section 10, the last sentence of section 9.2 and open point SV-8. No exchange was carried out.

Head line of issue 20, told in the past:

Issue 20 of 2026-12-26 14:58 replaced issue 19 of 2026-12-25 23:58 (copy: service_notes_rev46.md.issue19 (project record)). New in that issue, for package rev 4.6 issue 6 (worked in by the test and validation engineer): section 1.4 is new, the look at the marks on the four lower screws of the arm post MEC-003 at each service, in the words of the structural engineer. No exchange step, tool or spare part number is changed (section 30).

Head line of issue 19, told in the past:

Issue 19 of 2026-12-25 23:58 replaced issue 18 of 2026-12-25 23:02 (copy: service_notes_rev46.md.issue18 (project record)). New in that issue, for package rev 4.6 issue 5 (worked in by the test and validation engineer): the sources row [MECH] says which issue the corrected head of the mechanical paper of lift box B names. No exchange step, tool or spare part number is changed (section 29).

Head line of issue 18, told in the past:

Issue 18 of 2026-12-25 23:02 replaced issue 17 of 2026-12-25 19:45 (copy: service_notes_rev46.md.issue17 (project record)). New in that issue, for package rev 4.6 issue 5 (worked in by the test and validation engineer): the sources row [MECH] cites sections 20 and 21 of the mechanical paper of lift box B with their sign times and says what each of them changes. No exchange step, tool or spare part number is changed (section 28).

Head line of issue 17, told in the past:

Issue 17 of 2026-12-25 19:45 replaced issue 16 of 2026-12-25 11:23 (copy: service_notes_rev46.md.issue16 (project record)). New in that issue, for package rev 4.6 issue 5 (worked in by the test and validation engineer): sections 3 and 10 name the body of lift box B by its revision of this issue (MEC-024-B body rev S and lid rev N), and section 8 names the bracket of the distribution block by its revision of this issue (XB-01 rev D). No exchange step, tool or spare part number is changed (section 27).

Head line of issue 16, told in the past:

Issue 16 of 2026-12-25 11:23 replaced issue 15 of 2026-12-24 22:07 (copy: service_notes_rev46.md.issue15 (project record)). New in that issue, for package rev 4.6 issue 5 (inputs of the electrical lead of 24 December 2026, as the owner of the design passed them on): the lift controller is the NUCLEO-G491RE only, and section 10 names no second board; section 1.1 carries the statement of the electrical lead that the charge inlet can be live with -QS1 off, with the cover and the warning label. No exchange step, tool or spare part number is changed (section 26).

Head line of issue 15, told in the past:

Issue 15 of 2026-12-24 22:07 replaced issue 14 of 2026-12-22 22:03 (copy: service_notes_rev46.md.issue14 (project record)). New in that issue, for package rev 4.6 issue 4: this head names the present issue only, and the row of section 20 on the hold names the issue of the package it speaks of; the sources row of the electrical paper of lift box B cites its last sign time; section 9.2 is new, the use limit for the payload from the rating of the motor wheel pair (addendum 1 of the owner of the design to package rev 4.6 issue 4, point G3). No exchange step, tool, spare part number or sentence of the use limit of the lift is changed (section 25).

Head lines of the earlier issues, as the head of issue 14 carried them:

Issue 14 of 2026-12-22 22:03 replaced issue 13 of 2026-12-22 16:43 (copy: service_notes_rev46.md.issue13 (project record)) after an order of the system architect of 22 Dec 2026 (decision K46-48, fifth addendum, item 2; finding R46-69 of the independent reader of the package): section 9.1 carries, word for word, the wording fixed by that addendum on the robot for which the lifted hold and the result of the calculation note hold, in place of the sentence of these notes on the same matter; open point SV-14 and the row of section 21 on the hold carry its short form; no exchange step, tool, spare part number or sentence of the use limit is changed (section 24). Issue 13 replaced issue 12 of 2026-12-22 16:08 (copy: service_notes_rev46.md.issue12 (project record)) after an order of the system architect of 22 Dec 2026: two sentences are reworded so that the old terms check of the package does not read them as present statements of older terms (section 1, rule 2; section 10, the parts that are no longer spare parts); their meaning stays, and no exchange step, tool, spare part number or sentence of the use limit is changed (section 23). Issue 12 replaced issue 11 of 2026-12-22 03:18 (copy: service_notes_rev46.md.issue11 (project record)) after an order of the system architect of 22 Dec 2026: one row of section 18, which tells the history of issue 2 of the package, says in its own words that the revision of the lift base plate of that time is history, and the row of the source [WP2] names the last sign time of the electrical paper of lift box B (section 22); no exchange step, tool, spare part number or sentence of the use limit is changed. Issue 11 replaced issue 10 of 2026-12-21 15:36 (copy: service_notes_rev46.md.issue10 (project record)) after an order of the system architect of 22 Dec 2026 and decision K46-48 for package rev 4.6 issue 3: section 9 names the lift base plate MEC-019 rev G as released, section 9.1 carries the use limit of the lift in its one wording with its basis sentence and says that the hold on tests with payload and the lift fully out is lifted, open point SV-14 is closed, and no sentence puts a question to the owner of the design. Issue 10 replaced issue 9 of 2026-12-21 13:38 (copy: service_notes_rev46.md.issue9 (project record)) after an order of the system architect of 21 Dec 2026, findings R46-47 and R46-53 of the independent reader and decision K46-46: section 9.1 carries the hold on tests with payload and the lift fully out and the added line on the use limit of the lift, section 1.2 item 4 reads its rows from the wire list, and open point SV-6 names no place of work (section 20). Issue 9 replaced issue 8 of 2026-12-21 10:35 (copy: service_notes_rev46.md.issue8 (project record)) after an order of the system architect of 21 Dec 2026 and decision K46-43: section 9 carried the sentence of the state of the lift base plate as that decision words it (section 19). Issue 8 replaced issue 7 of 2026-12-21 04:19 (copy: service_notes_rev46.md.issue7 (project record)) for package rev 4.6 issue 2, after an order of the system architect of 21 Dec 2026 09:29: the use limit of the lift is new (section 9.1), the braking resistor is decided, the feed terminal of the pin busbar is proposed to be dropped, and the solder audit is cited without an issue number (section 18). Issue 7 replaced issue 6 of 2026-12-21 02:58 (copy: service_notes_rev46.md.issue6 (project record)) after the order of the system architect of 21 Dec 2026 04:16: the lift box B papers are cited as they go into the package, and the papers of the work packages that go into the package are named by their package path (section 17). Issue 6 replaced issue 5 of 2026-12-21 02:34 (copy: service_notes_rev46.md.issue5 (project record)) after the order of the system architect of 21 Dec 2026 on the check of revision letters of the package documents: section 3 names body and lid of lift box B in the form of section 10, "MEC-024-B body rev R and lid rev N" (section 16). Issue 5 replaced issue 4 of 2026-12-21 02:06 (copy: service_notes_rev46.md.issue4 (project record)) after the order of the system architect of 21 Dec 2026 02:30: the citation of the mechanical paper of lift box B names its sections 16 and 17 (section 15). Issue 4 replaced issue 3 of 2026-12-21 01:40 (copy: service_notes_rev46.md.issue3 (project record)) after the second addition of the system architect of 21 Dec 2026 01:44 on decision K46-29. Issue 3 replaced issue 2 of 2026-12-21 00:55 (copy: service_notes_rev46.md.issue2 (project record)) after decision K46-29 on lift box B and after issue 2 of the mechanical paper of lift box B. Issue 2 replaced the issue of 2026-12-20 19:28 (copy: service_notes_rev46.md.before_V46_review (project record)). Sections 12 to 24 say what changed and why.

## 32. What issue 22 changes against issue 21

By an order of the system architect of 28 Dec 2026, for package rev 4.6 issue 7 (decisions K46-56 and K46-57). Worked in by the test and validation engineer: section 5 (CAN board of issue 7 in the place of the board of issue 6, which was replaced; termination switch; header and bus plug), the spare part row of the board, section 9.2 (sentence of the structural engineer as his facts file holds it for issue 7) and the note on the cables at BP050 (C27 and C49 were removed). No exchange was carried out. OAMR2-DOC-030 of that issue (signed 2026-12-29 03:44) holds the note on the termination switch in its section 9.6. Cross reference renewed by the test engineer, orders.

## 33. What issue 23 changes against issue 22

By an order item 3 of the system architect of 28 Dec 2026. The service engineer read the lines of section 32. Confirmed: section 9.2 holds the sentence of the facts file of the structural engineer (key sentence_for_the_commissioning_paper) word for word; the note on C27 and C49 at BP050; the kind of the board, its bus side, its termination switch and the check of about 60 Ohm. Corrected: the exchange steps of section 5, which knew no carrier; the fit of a new board on a drilled carrier; the pin pitch 2.54 mm, which the maker gives; the sentence that [WP4] section 6 names lift box B, which that paper no longer does; SV-8, which called the fixing of two boards a missing point of the model; the BOM line of the spare board; the sentence of section 9.2 that nothing is asked on the rating, against OP-217; three tool rows. Nothing was tried on parts.

## 34. What issue 24 changes against issue 23

By an order of the system architect of 28 Dec 2026 (ruling R34: the stack of three carriers in the control cartridge is withdrawn). Changed: section 5 (places of the three boards, standoffs M3 x 8 and M3 x 20, the exchange of a board without lifting another carrier, the direction of each bus plug, the cable C38 beside two screws of the front carrier, the short hex key), the tool rows of the hex key 2 and of the holding tools in section 2, and SV-8 (height of the parts on the raised board). The sources row [PT] in section 0 gives the present sign time of the facts file of the structural engineer, and section 32 the present sign time of OAMR2-DOC-030. The termination switch, the check of about 60 Ohm, the spare parts and every other section are not changed. Nothing was tried on parts.

## 35. What issue 25 changes against issue 24

By an order of the system architect of 29 Dec 2026 (rulings after the independent looks at the papers of package rev 4.6 issue 7). Worked in by the test and validation engineer. Section 1.1: the statement on the charge inlet names breaker -Q17 too, and the warning stands in the words of the assembly guide. Section 1.5 is new: before an arm is moved, register entry OP-509 is decided; the same sentence stands in section 9 item 7, in section 9.1 and in section 9.2. Section 5, the spare part row of the CAN board and SV-8: one answer on the carrier CBC-01, which is not printed before the delivered board is measured; nobody is told to drill it. By an order of the same day the exchange of a CAN board in section 5 says the same, and the sentence on OP-509 gives the second contact range (joint 2 = 190 degrees) in sections 1.5, 9, 9.1 and 9.2. Section 9.2: where the current rule stands, and the limit of B1 with the Thor option kit. Section 32: the present sign time of OAMR2-DOC-030. No exchange step, tool or spare part number is changed. Nothing was tried on parts.

Written by the service engineer of the design team, 2026-12-29 03:44

## 36. What issue 26 changes against issue 25

By an order of the system architect of 30 Dec 2026, for package rev 4.6 issue 8. Worked in by the assembly and service engineer. Section 1.1: the long warning of correction notice 1 to issue 7 stands at the first place; C99 starts on the robot side stud of -F0; cover 134G1 and the sentence of the label. Section 2: tool rows of the distribution block and of the screw shield. Section 3: DFR0060 in the place of the DFR0131, the terminals of the IFX007T shield, C16 with breaker -Q20. Sections 7 and 10: the HOLD on the colour of the SB50 plugs. Section 8: WPD 230, its tightening value and its ferrules. Section 9.2: the rating of the motor wheel pair is confirmed by the maker; the sentences on a second value are out. Section 10: spare part rows. Added on the same day by orders: section 8, the ways to the levers on the bracket XB-01 in configurations A1 and B1 with the cables of harness build 3 (ruling S113r), and the question to the electrical lead how these breakers are switched (OP-527); section 1.6, the paint marks on ten screws without thread locker; section 1.7, the screws of the lift-top enclosure into MEC-004 (no thread locker, paint mark, check of the one M5 at the chain bracket before a lift run) and the two screws of the USB hub, by rulings S93 and S94; the tool for the check of this M5 and the record "no turn", by ruling S104, with the lines for the robot record; section 3, the three square edges under the cables of lift box B, by rulings S103 and S103a; sections 13 and 18, three record lines say that the DFR0060 is the shield of the design since issue 8. No dead state is named by this issue; that stays with the electrical lead (SV-1). Nothing was tried on parts.

Head line of issue 25, told in the past:

Issue 25, 2026-12-29 03:44. Signed: SERVICE ENGINEER. It replaced issue 24 of 2026-12-28 16:08 (copy: service_notes_rev46.md.issue24 (project record)). New in that issue, for package rev 4.6 issue 7 (worked in by the test and validation engineer, by an order of the system architect of 29 Dec 2026): section 1.5, what is decided before an arm is moved, with its sentence in sections 9 and 9.1 and 9.2; the charge inlet and breaker -Q17 in section 1.1; no carrier CBC-01 is printed before the delivered board is measured (sections 5 and 10, SV-8); the payload limit of B1 with the Thor option kit in section 9.2. No exchange step, tool or spare part number is changed, and no exchange was carried out. What each issue changed stands in the sections at the end of the paper.

Written by the service engineer of the design team, 2026-12-31 00:34
