# OpenAMRobot 2.0 rev24: replacement instructions

> Package rev 4.6: electrical Architecture E (PNOZ s3, K1 and K2 = 2 x ABB AF26-30-00-11 with CA4-01 and CA4-10, Siemens 5SY4 breakers). The breaker block of 10 positions in the front bay is PRELIMINARY (open points register OP-149). The DC distribution after -QS1 is the power distribution block Weidmueller WPD 100 2X25/6X10 GY (1561910000) on a 35 mm DIN rail on XB-01 in the arch, and the breakers are fed by the pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row (design change 1 of the owner of the design for package rev 4.6; status Prototype candidate; OP-150). The DC bus bars Blue Sea Systems 2301 and 2304 of package rev 4.5 issue 3 are not used. We do not solder in assembly or service. Branch protection is listed in Protection_schedule_rev4.6_DRAFT.md. Changed in package rev 4.6: see section 17c. Changed in package rev 4.5: see section 17b. Changed in package rev 4.4: see section 17a.

Package rev 4.6, model rev24, 28 December 2026. Replaces the replacement instructions of package rev 4.5.

State in package rev 4.6: this paper was written for package rev 4.4. Its rows and steps were not checked against the mechanical BOM and the model of package rev 4.6; for part numbers, revisions and quantities the mechanical BOM and the drawings of package rev 4.6 hold.

OPEN (owner: electrical lead): how the robot is made electrically safe before an exchange is not defined in this package. The main fuse F0 lies under the cover and can be reached only with the upper module and the cover off (section 0.1). This is an existing condition since package rev 4.2 (F0 on the same four studs of PT-01, cover sheet 11.2 to 11.4 mm above the fuse block). Package rev 4.4 did not change the access; the service documents up to rev 4.3 did not state it. This document writes no isolation method. Package rev 4.5: this warning stays; the de-energising order, the riser connection and the behaviour of breaker C32 at reset wait for the electrical lead (open points register OP-147, OP-156). Until the electrical lead has issued one, no section that touches a wire is released for work on a robot with a connected battery. The statements of this document on the electrical state have no source in this package and are to confirm by the electrical lead before the document is used on a wired robot (section 19, row 23; open points register OP-147). Every section that needs the method carries the line "Isolation: OPEN (owner: electrical lead)".

Status: every step is derived from CAD data, the assembly guide rev 4.4 and data sheets. No step has been tried on a robot. Times are not measured. Access values come from geometry checks on the model, not from a trial fit. Real cables will reduce every clearance given here. Harness: the routes, fixing points and connectors that the steps of this paper name are those of the preliminary harness of an earlier revision. The harness papers of package rev 4.6 in 12_Electrical_drafts replace them; where they differ, the papers of rev 4.6 hold. The harness of rev 4.6 is PRELIMINARY and not released for build; its state and the rows that the harness check left are in the open points register (OP-203 with its annex). Section 19 lists what this document does not cover in rev 4.4.

Frame: X forward, Y up (height above the floor, "h"), Z right, in mm. "Left" is Z negative.

Configurations: A1 Orin Base (standard build) and B1 Thor Base (reserved option, not bought). B1 is an option on paper until the electrical lead closes the blockers of the electrical review.

## 0. Rules for every exchange

### 0.1 Start of every exchange

Isolation: OPEN (owner: electrical lead). This document does not write the method. Facts of the model and of the assembly guide that the method has to respect:

1. The main fuse F0 sits in its holder (Blue Sea Systems 5007100) on PT-01, under the cover. Top of the fuse block at Y 282.6. The cover sheet lies 11.2 to 11.4 mm above it and the rear skirt of the cover 0.53 mm behind it. The cover has two cut-outs only, 358.0 x 148.0 around the lift foot and 38.5 x 100.0 for the riser cables. F0 cannot be reached through them.
2. The cover comes off only after the upper module (section 0.4). F0 can therefore be reached only after section 14 and section 0.4.2. Earlier issues of this document named "main fuse F0 out" as the first step of every exchange. That step cannot be done on the closed robot. It is withdrawn. The condition exists since package rev 4.2 (same studs, same cover sheet above the fuse block); it is not a change of rev 4.4.
3. The key switch QS1 in the rear panel is the only device of the power path that can be operated on the closed robot. WARNING: the charge inlet and breaker -Q17 can be live with key switch -QS1 off. Breaker -Q17 off is no dead state of the charge path. Treat these cables as live also with key switch -QS1 open and fuse F0 out: C00, C01, C02, C04a, C04b, C11, C13, C99 and the balance harness in U29 (its cell side stays live after any disconnect of the main path). The dead state is to be named by the electrical lead (OP-98). The package holds no statement on whether the upper module and the cover may be taken off with key switch -QS1 off.
4. With F0 out, the lead from the battery to the F0 holder and the leads on the negative stud bar stay connected to the battery (section 16a). They are not the only ones: the cables named in fact 3 are treated as live too.

Steps that this document can give:

1. Robot chocked. Put chocks at both drive wheels. Do not rely on the robot to hold itself.
2. Key switch QS1 OFF. Wait 1 minute (time to confirm by the electrical lead, OP-98). This is not an isolation of the battery.
3. Everything further (what must be dead, how that is proved, in which order leads are unlanded): method of the electrical lead. It is not in this package.

Where a section says "Section 0.1" as its first step, it means these three steps and the open point above them.

Further rules.

1. This document does not describe or change any stop, brake or contactor circuit. If a step seems to need work on such a circuit, stop and report it to the electrical lead.
2. After any exchange of a unit on the power path, the robot is released for powered work only by the tests of the electrical lead: QA-EL-01 and QA-ST-01 (templates in 11_QA). Proposed, scope to confirm by the electrical lead: the same release after any work that opened the front lid of the lift-top enclosure (it carries the second emergency stop), moved cable C19 or separated the riser connection. The riser connection is not defined (open points register OP-89): whether cable C19 has a plug at the riser or runs unbroken from the emergency stop in the front lid to J-STOP-R is open.
3. Label every plug before it is pulled.
4. One trained person with the tools of the assembly guide, unless a step says two persons. The package gives no mass for the robot, the platform, the upper module, the bridge with its content or a battery pack (open point; first build). Do not lift a unit alone whose mass is not known.

### 0.2 Torque values and thread locker

Only the first value comes from the fact sheet. Every other value is a proposed value: a PROPOSAL of this document, or the proposed value of the step table of the assembly guide rev 4.4 ("proposed values until the joint tests"). None is an approved value. Each must be confirmed by the mechanical design owner (role not assigned: open point OP-155; joints of electrical devices: electrical lead) against the insert, rivet nut and unit data before it is used on a robot.

Hold point for carried-over torque values on printed seats (decision C45; open points register OP-79). The assembly guide marks with X every step table row outside the lift-top enclosure set whose head or nut sits on printed PETG and whose torque is carried over from rev 4.3 (its table X: 17 joints, 47 fasteners). Until OP-79 is decided such a row is a hold point for the table value: the screw is run down to the seat, the table torque is not applied, no paint mark is set, and the joint is entered in the build record. No value is changed. In this document this holds for the clamp bar screws (guide step 12) and the holder NAV-H01 (guide step 19) in the table below and in sections 4 and 7, and for the joints of section 26 that the guide marks X.

Thread locker, medium (BOM: Loctite 243 or Loxeal 55-03): on every metal thread whose row in the step table of the assembly guide says "Lock yes". On the metal thread only; wipe off any excess. Never on a heat-set insert or a printed part. None on a joint with Nord-Lock washers. The column below repeats the guide.

| Joint | Value | Thread locker | Status |
|---|---|---|---|
| Carrier screws ISO 7380-1 M4 x 10 into M4 x 8.1 heat-set inserts (4 off, from below BASE-01) | 1.2 Nm maximum | no | fact sheet; guide step 11 |
| Cable saddle screws ISO 7380-1 M4 x 10 into heat-set inserts (2 off, from below BASE-01) | 1.2 Nm maximum | no | proposed value, guide step 11 (same insert type) |
| Clamp bar screws ISO 7380-1 M4 x 20 into heat-set inserts of the carrier (B1, 4 off) | 1.2 Nm maximum | no | proposed value, guide step 12, row marked X: head on printed PETG, value under review (decision C32; open points register OP-79). Hold point until OP-79 is decided (decision C45, see above): run down to the seat, table torque not applied, no paint mark, entry in the build record |
| reComputer screws ISO 4762 M3 x 8 into the press-in nuts of the unit (A1) | no value defined (guide step 10: n/d) | not defined | open points register OP-111, owner: mechanical design owner; tighten until the heads seat; measure the penetration first (QA-M-34); stop at once if a screw bottoms |
| RSD-300B-24 screws ISO 7380-1 M4 x 10 into deck rivet nuts (B1) | 2.0 Nm | yes | proposed value, guide step 17 |
| Bridge feet, ISO 4762 M5 x 12 into rivet nuts | 4.0 Nm | yes | proposed value, guide step 16 |
| LiDAR plate, ISO 7380-1 M4 x 8 into the aluminium standoffs M4 x 25 | 1.5 Nm | yes | assembly guide step 18, table and step text; to confirm (open points register OP-110, owner: mechanical design owner) |
| Holder NAV-H01, ISO 10642 M4 x 12 into deck rivet nuts | 2.0 Nm | yes | guide step 19, row marked X: head on printed PETG, value carried over from rev 4.3, under review (decision C32; open points register OP-79). Hold point until OP-79 is decided (decision C45, see above): run down to the seat, table torque not applied, no paint mark, entry in the build record |
| Lift base joint, 4 x ISO 4762 M8 x 25 with Nord-Lock NL8 | 18 Nm crosswise | no (Nord-Lock) | proposed value, guide step 50 |
| Castor, 4 x ISO 4762 M6 x 16 | 7.0 Nm | yes | proposed value, guide step 1 |
| Cover, 4 x DIN 967 M8 x 25 into the arch rivet nuts | 10 Nm | yes | proposed value, guide step 36 |
| Front and rear panel, per panel: 3 x DIN 967 M4 x 12 and 2 x DIN 967 M4 x 14 from below, 2 x DIN 967 M4 x 12 from above | 2.0 Nm | yes | proposed value, guide steps 31 and 33 |
| Lids of the lift-top enclosure, ISO 10642 M3 x 10 into heat-set inserts | 0.2 Nm | no | assumed, to confirm on the first build (decision W1-17) |
| Hub plate: 4 x ISO 7380-2 M3 x 8 from outside and 4 x ISO 10642 M3 x 6 plate to standoff, into polyamide standoffs | 0.15 Nm | no | assumed, to confirm with the data sheet of the standoff bought (decision W1-24; guide step 44). Outside screws: not the general M3 value: above 0.31 Nm the seat pressure limit of the print is passed (calculated) (decision W1-26) |
| Hub to the hub plate, 4 x ISO 10642 M3 x 6 | 0.4 Nm at most | not defined | HOLD: thread, depth and hole pattern to confirm on the delivered hub (decision W1-24) |
| Cartridge TW-02, 4 x ISO 4762 M5 x 12 with nuts | 5.5 Nm | yes | proposed value, guide step 25 |
| PT-01, 3 x ISO 10642 M4 x 12 with nuts | 2.8 Nm | yes | proposed value, guide step 26 |
| Nuts ISO 10511 M6 of the F0 holder and ISO 10511 M5 of the negative stud bar on the studs of PT-01 | open | not defined | hold point (open points register OP-34, owner: electrical lead): the maker drawings and product pages give no mounting torque. The plastic base stands on the thin nuts, not on the plate: the general nut value of the guide must not be used |
| Regeneration resistor HS100, 4 x ISO 7380-1 M4 x 12 into the rivet nuts of HSB-01 | open | not defined | hold point (owner: electrical lead; open points register OP-96): the mounting torque is open; the recorded data sheet pages give none. Guide step 27 marks the rows of these screws [hold point] and fits the bracket HSB-01 only; the resistor is not fitted before the release (open points register OP-76) |
| Terminals of K1 and K2, terminals of the PNOZ s3, fuse nuts of F0 | maker values, quoted in section 16a step 12 and section 25 | not defined | their use is to confirm by the electrical lead |
| Axle nuts M14 x 1.5 of the hub motors | value of the motor supplier | not defined | open point: not in the package |
| Power terminals P- and B- of the BMS (stud size M6 or M8: open with the electrical lead, OP-342) | value of the maker | not defined | OPEN (owner: electrical lead): not in the package |

### 0.3 Access overview

"Cover off" always means: upper module off first (section 14, two persons), then the cover (section 0.4.2).

"Front panel off" and "rear panel off" carry a condition. Each panel has 2 x DIN 967 M4 x 12 from above at Z +/-180. Their heads end at Y 218.05, 14.05 mm under the lowest point of the cover flange (Y 232.1). Whether they can be reached with the cover on is not checked (open points register OP-114, owner: mechanical design owner; to check on the first build). If these two screws cannot be reached with the cover on, the upper module and the cover come off first (sections 14 and 0.4.2). The table writes "condition OP-114" for this. The robot is not moved with a front or rear panel off (open points register OP-143; section 0.4.3).

| Unit | Configuration | Access | Bridge ELB-01 off | Main tools |
|---|---|---|---|---|
| Compute breaker C10 (front bay breaker block) | all | front panel off (section 0.4.3; condition OP-114) | no | cross-head PH2 for the panel screws (section 0.4.3) |
| Cartridge ELP-R | all | upper module off, cover off | no | none at the cartridge |
| LiDAR and plate LDR-04 | all | upper module off, cover off | no | 2.5 mm hex, cross-head PH1, spanner 7 mm |
| NAV-003 adapter on holder NAV-H01 | all | upper module off, cover off | no | side cutter, 2.5 mm hex |
| reComputer J4011 on carrier CAR-01 | A1 | robot on a stand, front panel off (condition OP-114), 4 screws from below through BASE-01 | no | 2.5 mm hex |
| Jetson AGX Thor | B1 | bridge off | yes | 2.5 mm hex, 4 mm hex |
| RSD-300B-24 on the deck | B1 | upper module off, cover off | no | 2.5 mm hex, terminal screwdriver |
| Carrier CAR-01 | all | bridge off, robot on beams, from below | yes | 2.5 mm hex |
| Cable saddles CS-01, deck cable ties | all | front panel off (condition OP-114); for the deck ties also upper module off and cover off | no | 2.5 mm hex, side cutter, ties 3.6 x 200 and 2.5 x 100 |
| BMS | all | upper module off, cover off | no | insulated spanner for the power terminals P- and B- (stud size M6 or M8 and with it the spanner size: open with the electrical lead, OP-342) |
| Motor driver ZLAC8015D, brake supply SD-50B | all | upper module off, cover off, under the arch | no | see section 12 |
| Breaker block (Siemens 5SY4, front bay) | all | front panel off (condition OP-114); place as in rev 4.3, fixing of the rail to be detailed | no | per the electrical lead |
| Battery pack | all | upper module off, cover off | no | not defined (section 13) |
| Upper module | all | lift foot cover off (section 14) | no | 6 mm hex |
| Cover | all | upper module off (section 0.4.2) | no | cross-head PH4 |
| Front panel | all | robot on beams, or a low angle driver, for the screws from below; 2 screws from above under the cover flange, reach with the cover on not checked (condition OP-114; section 0.4.3) | no | cross-head PH2 |
| Rear panel, regeneration resistor HS100 | all | sections 23 and 24 | no | cross-head PH2, 2.5 mm hex |
| Drive wheel, castor | all | robot on beams (sections 15, 16) | no | sections 15, 16 |
| Cartridge TW-02 with PNOZ s3, K1, K2 | all | section 16a | no | section 16a |
| Main fuse F0 | all | upper module off, cover off (section 25) | no | not defined |
| Lift-top enclosure: lids, emergency stop, screen supply, USB hub | all | from above, upper module on the robot; hub unit: both lids off and 4 screws from the right side (sections 20 to 22) | no | 2 mm hex |

### 0.4 Upper module, cover and panels

Order that the model forces: the upper module comes off before the cover.

#### 0.4.1 The cover stays on as long as the upper module is on

The cut-out of the cover around the lift foot is closed: 358.0 x 148.0. The lift base plate MEC-019 (350 x 140) stands in it, and the upper module above it is wider than the cut-out (screen pocket, camera yoke). The assembly guide fits the cover in guide step 36 and the upper module in guide step 50. Earlier issues of this document left this as an open point. The model answers it: the cover cannot be taken off before the upper module.

#### 0.4.2 Cover off and on

Isolation: OPEN (owner: electrical lead), see section 0.1. This work is done above the rear tower with the main fuse F0 still in.

1. Upper module off (section 14, two persons).
2. Undo the 4 x DIN 967 M8 x 25 at (X +/-95, Z +/-150). Tool: cross-head PH4. They go through the cover into the M8 rivet nuts of the arch top.
3. Lift the cover assembly off as one piece with both cover flanges. Lead the riser cables back down through the cable cut-out 38.5 x 100.0 behind the lift position.
4. Leave the 10 x ISO 7045 M3 x 8 with nuts ISO 4032 M3 at the two ends of the cover shut. They join the two cover flanges to the cover (bench joint, assembly guide step 36 item 1). If they are opened, their nuts and washers fall into the robot and the cover is still fixed.
5. Fit in reverse order: all connectors plugged and cables tied, riser cables standing up in the riser duct RD-01 and led through the cable cut-out first, cover onto the arch and the corner supports, 4 x DIN 967 M8 x 25 with thread locker to 10 Nm (assembly guide step 36, proposed value).

Mass by the BOM: cover 2.33 kg, each cover flange 0.40 kg. Number of persons and grip points: not defined (open point; first build).

#### 0.4.3 Front panel off and on

1. Robot on beams (section 0.5), or use a low angle driver: with the robot on its wheels the screw heads under the panel are 46 to 47 mm above the floor.
2. Undo from below, cross-head PH2: the 3 x DIN 967 M4 x 12 at Z -90, 0 and 90 (X 378), which pass the bottom shelf of the panel into the rivet nuts of the base edge, and the 2 x DIN 967 M4 x 14 with washer ISO 7093-1 - 4 at Z +/-180 (X 376), which pass the panel shelf and the base into the third rivet nut of each support foot.
3. Undo from above, cross-head PH2: the 2 x DIN 967 M4 x 12 at Z +/-180 (X 376). They pass the top shelf of the panel into the upper tabs of the corner supports. The cover flange stands above the panel top: its lowest point is at Y 232.1 and the heads end at Y 218.05, 14.05 mm under it. Whether these two heads can be reached with the cover on is not checked (open points register OP-114, owner: mechanical design owner; to check on the first build). If they cannot be reached with the cover on, the upper module and the cover come off first (sections 14 and 0.4.2).
4. Leave the screws at Z +/-205 (top and bottom, at the corners) shut. They belong to the side panels (the front panel ends at Z +/-192.4). Leave the 2 x DIN 967 M4 x 10 in the top shelf at Z +/-60 shut: they hold the printed insert in the panel.
5. Draw the panel off to the front under the cover flange (panel top Y 215.0, flange lowest Y 232.1). Unplug J-FP and J-FI before the panel is taken away.
6. Fit in reverse order: plug J-FI and J-FP, panel flush with both corner supports, the 2 screws from above, the 3 + 2 screws from below, all with thread locker to 2.0 Nm (assembly guide step 31, proposed value).

Screws per panel in the model: 3 + 2 from below, 2 from above (both configurations). The assembly guide names the same list in guide steps 31 and 33.

With a front or rear panel off, each corner support of that end is without its third foot screw (DIN 967 M4 x 14 at Z +/-180) and without its upper tab screw (DIN 967 M4 x 12 from above). The robot is not moved with a front or rear panel off until the mechanical design owner has decided it (open points register OP-143). Where a section needs the robot on beams or on a stand, the robot goes there before the panel comes off.

#### 0.4.4 Rear panel

Section 23. The rear panel carries the key switch QS1 and the charge inlet with fixed leads. It cannot be laid aside like the front panel.

### 0.5 Robot on beams or on a stand

Sections 0.4.3, 5, 6, 8, 10, 15, 16 and 23 need the underside of the base free: two beams about 120 mm high (assembly guide step 1) or a stand.

Open point OP-106 (values from the first build): the mass of the robot and of the platform, the lifting points, the number of persons, and whether the upper module comes off before the robot is lifted. The assembly guide gives no mass. It has the platform on the beams from guide step 1 to guide step 36 and fits the upper module after that (guide step 50). No document describes lifting the complete robot onto beams.

### 0.6 Screws on printed PETG and heat-set inserts

1. A heat-set insert that turns or lifts is scrap. Replace the printed part or set a new insert on the bench. For the lid inserts of the lift-top enclosure this means a new module UPR-J01-R or UPR-J01-F, which is a strip of the whole enclosure. A repair method for a single insert, and the number of times a lid screw may be refitted, are not defined (open points register OP-105; owner: mechanical design owner).
2. Lid screws ISO 10642 M3 x 10: start each screw by hand, tighten crosswise in small steps to 0.2 Nm, no thread locker. The heads end 0.3 mm under the lid surface. The value is assumed and to confirm on the first build (decision W1-17).
3. The front pair of the front lid screws at (X 211, Z +/-52): 141.5 mm are free above the screw axis up to the screen pocket, and the drive of arm joint 1 stands beside it. A torque screwdriver may not stand upright there. The assembly guide (guide step 49) proposes an L hex key 2 mm, long arm in the screw, turned at the short arm. No torque value can be read with it: the head is seated in the cone and turned on by 30 degrees at most (estimate). This is a proposal of the designer, to confirm on the first build; whether the short arm has room to swing was not measured (open points register OP-104; owner: mechanical design owner; decision C32).
4. Second tightening. Every screw of the lift-top set whose head sits on printed PETG is tightened once more to the value of its step after the first warm run (decision W1-17; assembly guide, checklist "second tightening of the lift-top set" near its end). When and how, as the checklist gives them, both proposals of the designer to confirm on the first build: the first warm run is the first time the finished robot has been switched on for 2 hours or more with the hub and the screen supply in use and has then cooled to room temperature; the work is done with the power off (isolation: section 0.1), both lids off, the front lid on its emergency stop cable; tools as in the table of the checklist; each screw is marked again with the paint pen. Who does it and where it is recorded is open (open points register OP-33; owner: mechanical design owner; decision C32). Screws concerned in the lift-top enclosure: 8 lid screws ISO 10642 M3 x 10; 3 joint screws and 2 collar screws ISO 4762 M3 x 10; 4 x ISO 4762 M4 x 16 and 2 x ISO 4762 M5 x 12 into MEC-004. Access as the model gives it: lid screws from above; joint screws and the M4 at (X 190, Z +/-42) with the front lid off; the M4 at (X 10, Z -42) and the M5 at (X -68, Z -20) with the rear lid off; the M4 at (X 10, Z 42) only with the hub unit out, because the hub plate stands over it (section 22); collar screws from the rear along the duct with the duct cover UPR-J03-2 off; the M5 at (X -110, Z -20) from above in the duct UPR-J02. The 4 outside screws ISO 7380-2 M3 x 8 of the hub plate (0.15 Nm) are tightened again as well, from the right side. Not the general M3 value: above 0.31 Nm the seat pressure limit of the print is passed (calculated). The 8 countersunk screws of the plate cannot be reached in the robot.
5. A rivet nut that turns in the sheet needs the sheet shop.

## 1. Compute breaker C10

Access: front panel off (section 0.4.3). If the two panel screws from above cannot be reached with the cover on (open points register OP-114, to check on the first build), the upper module and the cover come off first (sections 14 and 0.4.2). Bridge off: no. Tools: cross-head PH2 for the panel screws.

Isolation: OPEN (owner: electrical lead), see section 0.1.

1. Section 0.1.
2. Front panel off (section 0.4.3).
3. Find the C10 breaker (Siemens 5SY4110-7) in the breaker block in the right half of the front bay, by its label.
4. A tripped breaker is reset only after the cause is found. Breakers are not wear parts; a faulty one is replaced by the same order code from the electrical BOM 7.17-K v5.3.
5. Front panel on (section 0.4.3 step 6).

The breaker block stays in the front bay; the fixing of its rail is not yet detailed.

## 2. Cartridge ELP-R

Access: upper module off, cover off (section 0.4); then right side panel, front panel and front right corner support off. Bridge off: no. Tools: cross-head PH2 for the panel screws (section 0.4.3); none at the cartridge.

Order of package rev 4.5 (sequence check on the model, decision K-43): the tab of the front right corner support stands 15.5 x 19.5 mm over the cartridge, and this support comes off only with the right side panel and the front panel removed, because their shelves lie on its tab. The geometry of package rev 4.4 is the same. Not tried on a robot.

Isolation: OPEN (owner: electrical lead), see section 0.1.

1. Section 0.1.
2. Upper module off, cover off (section 0.4).
3. Right side panel off (its screws: section 15, item 1). Front panel off (section 0.4.3). With the front panel off the robot is not moved (section 0.4.3, open points register OP-143).
4. Front right corner support off: undo its 5 screws (the support is fitted in guide step 20).
5. Unplug the connectors of the cartridge.
6. Undo its 2 captive thumb screws M4. Lift the cartridge straight up off the bridge deck.
7. Fit in reverse order: cartridge with its thumb screws hand tight, connectors, corner support, front panel, side panel, cover, upper module, each with the screws and values of its section or guide step.


## 3. LiDAR RPLIDAR S3 and plate LDR-04 on standoffs

Access: upper module off, cover off (section 0.4). Bridge off: no. Tools: 2.5 mm hex driver; cross-head PH1 for the M2.5 screws; open spanner 7 mm for the standoff hexagon (across flats 7, BOM).

Isolation: OPEN (owner: electrical lead), see section 0.1.

Layout: the LiDAR sits on plate OAMR2-LDR-04 R4. The plate sits on 4 aluminium hex standoffs M4 x 25, male-female. The male thread, 8 mm long, goes into the M4 rivet nuts of the bridge tongue. 4 x ISO 7380-1 M4 x 8 hold the plate from above. The free tool length above the screws is 99.5 mm at the rear pair and 59.2 mm at the front pair with the cover off.

Order of work, LiDAR with plate:

1. Section 0.1.
2. Upper module off, cover off (section 0.4).
3. Unplug the S3 pigtail at the NAV-003 adapter on the left deck. There is no J-LDR junction in rev24.
4. Undo the 4 x M4 x 8 on top of the plate. Lift the LiDAR with the plate.
5. Bench: 4 x ISO 7045 M2.5 x 5 hold the plate on the LiDAR, from below (decisions C35 and C36; M2.5 x 6 in the earlier packages). 0.4 Nm, no thread locker (assembly guide step 18, proposed value). The usable thread depth of the real LiDAR is open with the electrical lead.
6. Fit in reverse order. Tighten the 4 x M4 x 8 crosswise, with thread locker, to 1.5 Nm (assembly guide step 18; to confirm, open points register OP-110).
7. Check that nothing on the deck stands above Y 215. Check the scan plane height (QA-M-04).

Order of work, one standoff:

1. Steps 1 to 4 above.
2. Turn the standoff out of the rivet nut with the spanner. If the rivet nut turns with it, stop. A turning rivet nut in the tongue needs the sheet shop.
3. Fit the new standoff by hand, then snug with the spanner. Do not bend the tongue.

Note: under the two front rivet nuts the clearance to the camera housing is under 2 mm in the model. Do not use a standoff with a male thread longer than 8 mm.

## 4. NAV-003 LiDAR USB-UART adapter on holder NAV-H01

Access: upper module off, cover off (section 0.4). Bridge off: no. Tools: side cutter, 2 cable ties 2.5 x 100, 2.5 mm hex driver for the holder.

Isolation: OPEN (owner: electrical lead), see section 0.1.

Adapter:

1. Section 0.1.
2. Upper module off, cover off (section 0.4).
3. Unplug the S3 pigtail and the USB cable from the adapter.
4. Cut the 2 cable ties. Lift the adapter off the holder.
5. Fit in reverse order with 2 new cable ties. Cut the tie ends flush. Nothing above Y 215.

Holder NAV-H01 rev D:

1. Take the adapter off first. The adapter board lies over both holder screws.
2. Undo the 2 countersunk screws. They go into M4 rivet nuts of the deck (GESIPA 1433711).
3. Fit the holder first, then the adapter. Screws: 2 x ISO 10642 M4 x 12 countersunk (decision C24), heads flush, thread locker on the metal thread, 2.0 Nm (assembly guide step 19; the heads sit on printed PETG and the value is marked "carried over from rev 4.3, under review", decision C32). Until OP-79 is decided this value is a hold point (decision C45; section 0.2): run the screws down to the seat, do not apply the table torque, set no paint mark, enter the joint in the build record. Not longer than 12. On the first set rivet nut count the turns (5 to 6 expected) and check that the screw does not bottom out (decision C24).

## 5. reComputer J4011 on carrier CAR-01 (A1)

Access: robot on a stand (section 0.5), front panel off (section 0.4.3), screws from below through BASE-01. If the two panel screws from above cannot be reached with the cover on (open points register OP-114, to check on the first build), the upper module and the cover come off first (sections 14 and 0.4.2). The carrier and the bridge ELB-01 stay in place.

Isolation: OPEN (owner: electrical lead), see section 0.1.

This sequence is derived from CAD. It has not been tried.

Tools: 2.5 mm hex driver, long enough to reach 8 mm up into the carrier, with a bit that holds the screw; a stand that leaves the underside of the base free at X 150 to 260, Z -180 to -90; a depth gauge or caliper for the first fit.

Layout: the unit sits on the flat carrier CAR-01 rev D at X 140..270, Z -195.5..-74.5, h 67.5..133.5. The I/O face is at Z -74.5 and looks to the bay centre. The back face has one dual USB-A and stands 67 mm from the bridge side wall. 4 x ISO 4762 M3 x 8 go from below through the two cross bars of the carrier into the four M3 press-in nuts in the bottom of the unit, at X 150 and 260, Z -179.75 and -90.25 (pattern 110 x 89.5 mm, measured in the supplier STEP). BASE-01 R13 has four access holes dia 8 under these screws. Penetration into the nut is about 3.2 mm. The limit is 4.0 mm: the nut bore is closed at the top. Nothing else holds the unit. The carrier has a stop rim of 3 mm.

Order of work, removal:

1. Section 0.1.
2. Robot on the stand (section 0.5). Chock it. The robot is not moved with the front panel off (section 0.4.3).
3. Front panel off (section 0.4.3). Unplug J-FP and J-FI.
4. Reach in through the front centre opening. Unplug all cables at the I/O face and the USB plug at the back face. Lay them to the side. Do not cut the deck ties.
5. From below, through the four access holes dia 8 in BASE-01: undo the 4 x M3 x 8. Keep the screws.
6. Lift the unit 3 mm over the stop rim. Slide it towards the bay centre, then out to the front between the two bridge front legs. The unit is 130 mm wide and the gap is 140 mm.

Order of work, fitting:

1. Bench: set the two CAN termination switches of the new unit. They sit under the bottom cover.
2. Bench, before the first fit of a new unit or a new carrier: measure the screw penetration (acceptance test QA-M-34). The screw end must stay clear of the closed end of the nut bore.
3. Slide the unit in between the front legs, to its place over the four holes, and set it down behind the stop rim.
4. From below, start the 4 x M3 x 8 through the access holes by hand. Tighten crosswise until the heads seat. No torque value is defined for this joint (assembly guide step 10: n/d; open points register OP-111, owner: mechanical design owner). If a screw stops before the head is down, it has bottomed: take it out and report it. Do not force it.
5. Plug the back face USB plug and the I/O face cables. Check that every cable lies as before and that no cable hangs free under the deck.
6. Front panel on: plug J-FP and J-FI first.

Open points: the penetration of 3.2 mm is a model value; with the unit seated directly on the bar and a thin print it can come close to 4.0 mm (calculations, section 6.1). Starting an M3 screw blind through an 8 mm hole is not tried. The compute cables have no tie point between the ports and the deck tie T1 (wiring and fixing draft, finding H-02), so their lie after an exchange is not defined. The service trial QA-M-25 records the real access.

## 6. Bridge ELB-01 off and on

This is a common procedure for sections 7 and 10. Two persons are recommended. The revision of the bridge ELB-01 is in the change list of the package (Change_list_rev3.0_to_rev4.6.md).

HOLD in package rev 4.5 (item A12 of the list of the fabricator, decision K-9; open points register OP-171): steps 8 and 9 are not released in this form. The check of the round found that ELB-01 cannot be moved straight up or down past the upper tabs of the two front corner supports MMP.05.00.00.001 and MMP.05.00.00.002 (contact from 85 to 143 mm above the seat). The assembly guide of rev 4.5 fits the bridge before the two front corner supports; in that order no contact was found. For an exchange this means: the two front corner supports come off before the bridge is lifted and go on again after the bridge is back. The steps that take the front corner supports off a built robot (their foot screws, the screws of the side panels and of the front panel into them, the seat of the cover) are not written and not checked; tilting the bridge past the supports was not tried. Owner: mechanical design owner, to be assigned by the design owner.

Tools: 4 mm hex driver, two beams 120 mm high, tools for the upper module, the cover and the front panel (sections 14 and 0.4).

Isolation: OPEN (owner: electrical lead), see section 0.1.

1. Section 0.1.
2. Upper module off and cover off (section 0.4). Then the robot on two beams 120 mm high (section 0.5), then the front panel off (section 0.4.3): the robot is not moved with a panel off.
3. Unplug the cartridge connectors. Unplug the S3 pigtail at the NAV-003 adapter, or leave it plugged if LiDAR and adapter stay on the bridge.
4. Free every cable that passes through the deck: the deck cable opening (54 x 26 at X 160..214, Z -18..8), the right deck side slot (C34), the left deck side slot (C42) and, in B1, the U-cut window (C44). Pull the cables back under the deck. Keep the edge protection strip in the opening.
4a. Cut the cable ties that hold the under-deck runs to the deck. They sit in the slot pairs T1, T3, T4, T5 and, in B1, T6 and T7 (wiring and fixing draft, section 4.1). The tie heads are below the deck. The bridge cannot be lifted while these ties hold the cables.
5. B1: take the RSD-300B-24 off first (section 9), or disconnect its leads at the terminals and lift it with the bridge. The supply adds 1.19 kg to the bridge. The tie at T4 lies under its base.
6. The robot stands on the two beams (step 2).
7. From below the base: undo the 6 x ISO 4762 M5 x 12 of the bridge feet (4 feet, 2 front legs).
8. Lift the bridge straight up with cartridge, holder and LiDAR. Set it down on its feet, not on the tongue. Mass: the bridge alone is 1.35 kg by the BOM; the mass with its content is not in the package (open point; first build).
9. Fit in reverse order. Bridge screws with thread locker to 4.0 Nm (assembly guide step 16, proposed value). Check that no cable is trapped under a foot. Pass the cables through the opening, the side slots and the U-cut window, then plug the cartridge. Tie the under-deck runs to the deck again with new cable ties 3.6 x 200 at every slot pair: up through one slot, down through the other, head below the deck.
10. Check the LiDAR scan plane height after the bridge is back (QA-M-04).

## 7. Jetson AGX Thor (B1)

Access: bridge off. Bridge off: yes. The Thor is 243 mm long in Z and sits at Z -258..-14.8. The gap between the bridge front legs is 140 mm. With the bridge fitted the Thor does not come out of its seat by a straight move: the left foot flange of the bridge stands against the Thor envelope (sequence check on the model of package rev 4.5, decision K-43; the geometry of package rev 4.4 is the same). These instructions take the bridge off.

Isolation: OPEN (owner: electrical lead), see section 0.1.

Tools: as section 6, plus 2.5 mm hex driver.

Layout: the developer kit has no mounting threads. It lies on the flat carrier CAR-01 rev D at X 155..267.4, Z -258..-14.8, against one stop rim of 3 mm at its front end. Its I/O face is at X 267.4 and looks to the front. Two identical clamp bars STR-02 rev C hold it (PETG, band 20 x 10, two legs 12.1 x 20 with one foot each): one at Z -246..-226 and one at Z -44..-24; the second is the first turned by 180 degrees. Each is fixed with 2 x ISO 7380-1 M4 x 20 through its feet into heat-set inserts pressed into the carrier from below. The legs of the clamp bars locate the Thor sideways. Along Z the Thor has the stop rim at the front; to the rear it can move at most 4.8 mm before it meets the bridge side wall, and the clamp pressure on the foam strips holds it (to be checked on a real unit). A foam strip lies under each band. The Thor outline is an envelope from the NVIDIA model. It is not confirmed on a real unit.

Order of work:

1. Section 0.1.
2. Bridge off (section 6).
3. Unplug the cables at the front face of the Thor: power (C44), network, USB, CAN.
4. Undo the 4 x M4 x 20 of the two clamp bars. Lift both clamp bars off. Keep the foam strips.
5. Lift the Thor out.
6. Fitting: lay the Thor on the carrier against the stop rim. Check that the foam strips are in place and flat.
7. Fit both clamp bars, each with its feet on its two inserts. Tighten the 4 x M4 x 20 to 1.2 Nm maximum, no thread locker (assembly guide step 12, proposed value; row marked X). Until OP-79 is decided this value is a hold point (decision C45; section 0.2): run the screws down to the seat, do not apply the table torque, set no paint mark, enter the joint in the build record. The inserts sit from below and cannot pull out; the limit protects the printed feet.
8. Push the unit by hand in X, Y and Z. It must not move. Check that the bands cover no vent and no port.
9. Plug the cables. Bridge on (section 6, steps 9 and 10).

Open points: the position of the vents against the two bands is not checked on a unit. Port positions are carried from an older model. The CAN connection of the Thor is not specified.

## 8. Cable saddles CS-01 and cable ties in the front bay

Access: front panel off (section 0.4.3); for the deck ties also upper module off and cover off (section 0.4). If the two panel screws from above cannot be reached with the cover on (open points register OP-114, to check on the first build), the upper module and the cover come off first (sections 14 and 0.4.2). Bridge off: no. Not tried.

Isolation: OPEN (owner: electrical lead), see section 0.1.

Layout: two printed cable saddles CS-01 rev C (22 x 12 x 11, one heat-set insert M4, a tunnel for one cable tie) stand on the BASE-01 holes at (X 272, Z 138) and (X 272, Z 175). Each is held by 1 x ISO 7380-1 M4 x 10 from below. They hold cable C34 on the floor of the right bay. Two tie eyes printed in the edge of the carrier at Z -2 (E1 at X 175, E2 at X 245) hold the same cable. The under-deck runs are tied through slot pairs in the deck: T1, T3, T4, T5 in both configurations, T6 and T7 in B1. On the deck, T10 and T11 hold C42. ELB-01 has 8 slot pairs (16 slots). Each slot pair has two obround slots 5 x 2 mm.

Cable ties: 3.6 x 200 mm at the deck slot pairs, 2.5 x 100 mm at the tie eyes and the cable saddles.

Cable tie at a saddle or a tie eye:

1. Section 0.1. Front panel off (section 0.4.3).
2. Cut the old tie. Thread a new tie 2.5 x 100 through the tunnel or the eye and around the cable. Pull it hand tight. Cut the end flush.

Cable tie at a deck slot pair:

1. Section 0.1. Upper module off, cover off and front panel off (section 0.4).
2. Cut the old tie below the deck and pull it out.
3. Thread the new tie 3.6 x 200 from below up through one slot and down through the other, around the cables. The head stays below the deck. Pull it hand tight. Cut the end flush.
4. B1: the tie at T4 (X 200, Z -30) lies under the base of the RSD-300B-24, in a gap of 1.4 mm. Check that the tie is free and not pinched. If it cannot be threaded, take the supply off (section 9).

Saddle CS-01:

1. Section 0.1. Robot on beams (section 0.5). Front panel off (section 0.4.3).
2. Cut the tie. From below the base: undo the M4 x 10. Take the saddle out through the right front opening.
3. Fit the new saddle with its insert checked on the bench. Screw 1.2 Nm maximum, no thread locker (assembly guide step 11, proposed value). New tie.

Rule for every renewed tie: no cable hangs free, and no free length between two fixing points is longer than 150 mm (acceptance test QA-H-02). Where a cable passes a sheet edge, the grommet strip must be in place.

## 9. RSD-300B-24 Thor supply on the deck (B1)

Access: upper module off, cover off (section 0.4). Bridge off: no.

Isolation: OPEN (owner: electrical lead), see section 0.1.

Tools: 2.5 mm hex driver, terminal screwdriver.

Layout: the supply is bolted directly to the steel deck of the bridge through its own four base slots, at X 144..240.5, Z -236..-20. 4 x ISO 7380-1 M4 x 10 go into M4 rivet nuts in the deck at (X 152 | 233, Z -232 | -24). One washer ISO 7089 - 4 lies under the base at each screw, on the head of the rivet nut. The base stands 1.4 mm above the deck. The top of the unit is at h 206.6. The slot pattern 208 x 81 mm is read from the data sheet drawing and is not confirmed on a unit. Nothing else holds the supply. The model shows both leads at the Z -20 end of the unit. The data sheet text puts the input at one end and the output at the other; the terminal layout must be confirmed by the electrical lead before B1 is released.

Order of work:

1. Section 0.1. Wait until the unit is cold.
2. Upper module off, cover off (section 0.4).
3. Label and undo the terminal wires: input (C43), output (C44) and the FG wire if one is fitted.
4. Undo the 4 x M4 x 10. Lift the supply straight up.
5. Collect the four washers. They lie loose on the rivet nut heads.
6. Fitting: put one washer on each of the four rivet nut heads. Set the supply down on the washers. Check that no cable is pinched under the base and that the tie at T4 lies free in the gap.
7. Start the four screws by hand. Tighten crosswise with thread locker to 2.0 Nm (assembly guide step 17, proposed value). If a rivet nut turns, stop. A turning rivet nut in the deck needs the sheet shop.
8. Connect the wires as labelled. Check the polarity at both terminal blocks before the robot is powered again.
9. Check that nothing stands above h 215. The top of the supply is at h 206.6.

Open points: the terminal layout of the unit (wiring and fixing draft, finding H-01). The behaviour of the supply is with the electrical lead. This document changes no wiring.

## 10. Carrier CAR-01

Access: bridge off (section 6), robot on beams (section 0.5), screws from below. Bridge off: yes, not re-checked for the flat carrier.

Isolation: OPEN (owner: electrical lead), see section 0.1.

Tools: as section 6, plus 2.5 mm hex driver.

There is one carrier, CAR-01 rev D (PETG orange, flat, 140 x 244 mm, X 140..280, Z -246..-2), for both computers. It has two cross bars for the reComputer, one stop rim of 3 mm, 8 heat-set inserts M4, all pressed in from below (4 for the base screws, 4 for the clamp bars, fitted in every carrier), and two tie eyes for C34 in its edge at Z -2.

1. Section 0.1.
2. A1: take the reComputer out first (section 5). B1: bridge off and Thor off (sections 6 and 7).
3. Bridge off (section 6), if not done.
4. Cut the two ties of C34 at the tie eyes.
5. From below the base: undo the 4 x ISO 7380-1 M4 x 10 of the carrier, at (X 150, Z -152), (150, -18), (272, -18) and (272, -160). The base must stand on the beams.
6. Lift the carrier out.
7. Bench: check that all 8 heat-set inserts of the new carrier are seated and square. Check the tie eyes for cracks.
8. Fit the carrier. Tighten the screws from below to 1.2 Nm maximum. The screw pulls the insert in its pull-out direction. Do not exceed the value.
9. Tie C34 into the tie eyes with two new ties 2.5 x 100. Refit the unit and the bridge.

## 11. BMS Daly DL-R10K-FTJ

Access: upper module off, cover off (section 0.4). Bridge off: no. Tools: none for the holder; an insulated spanner for the two power terminals P- and B- (stud size M6 or M8 and with it the spanner size: open with the electrical lead, OP-342).

Isolation: OPEN (owner: electrical lead), see section 0.1. In addition, OPEN (owner: electrical lead): the lead order at the BMS, the stud size of its power terminals (M6 or M8, OP-342) and their torque. The cell side of the BMS leads stays live after any disconnect of the main path. Steps 5 and 7 cannot be done before the lead order is issued.

Layout: the BMS is the Daly DL-R10K-FTJ (confirmed by the electrical lead): body 125 x 65 x 13 mm, 4 holes dia 3.3, two power terminals P- and B- (stud size M6 or M8: open with the electrical lead, OP-342). It stands in the holder of the right battery tray BT-R rev G (tray and holder are one printed piece) at X -229.5..-164.5, h 64..189, Z 254..267, terminals up. Loose parts: front cap BMS-C01 rev C and two clips BMS-C02 rev B with finger tabs. There are no screws and no inserts. The cell sense lead plugs into one short end (9 poles for 8S). The data and temperature plugs sit on the long sides.

Order of work:

1. Section 0.1.
2. Upper module off, cover off (section 0.4).
3. Pull the two clips BMS-C02 off by their finger tabs.
4. Take the front cap BMS-C01 off.
5. Undo the nuts of the power terminals P- and B- (stud size M6 or M8: open with the electrical lead, OP-342) in the order of the electrical lead and take the two leads off. Insulate each loose end at once. Unplug the cell sense lead, the temperature leads and the data plug.
6. Lift the BMS straight up out of the holder. The stroke is 125 mm.
7. Fit in reverse order: BMS in, plugs, leads in the stated order, front cap, both clips. Torque of the power terminals: value of the maker, not in the package.
8. Check that no lead is pinched in the lead slot (28 x 11 mm).
9. Release for powered work only by the electrical lead, with QA-EL-01 and QA-ST-01.

Open points: the leads C04a and C04b end at the terminals of this BMS at h 191 in the harness data (cut lengths preliminary). The terminal positions are to be confirmed on the supplier model (wiring and fixing draft, finding H-15). The tilt and the grip described for an earlier, longer BMS are not re-checked for the tray BT-R rev G. Leave enough slack in the cell sense lead to lift the BMS with the lead plugged, or unplug it first.

## 12. Motor driver ZLAC8015D and brake supply SD-50B: access under the arch

This section states the access as it is in rev24. The access is poor. Rev24 did not change it.

### 12.1 Facts from the assembly review (measured on the CAD model)

1. The driver ZLAC8015D sits on the ZB-01 web under the arch. The brake supply SD-50B covers its whole face and stands 11 mm in front of the driver (its two holes were moved 4 mm forward in an earlier revision of the drive bridge). ZB-01 (rev H in package rev 4.4, rev J in package rev 4.5) has two windows 52 x 60 in the web behind the driver; rev J adds four holes dia 3.4 on the hole pattern of the driver (open points register OP-181). The facts 2 to 10 below were measured on the model before these two changes and are not re-measured.
2. No hand reaches the driver from any direction. A sphere of 80 mm or 100 mm does not arrive. A sphere of 40 mm reaches the end terminals. A sphere of 60 mm reaches only the top connectors and the front and top of the SD-50B.
3. The standard access is "cover off", which needs the upper module off first (section 0.4). The route goes from above, then over the bridge deck through the open front of the arch. The reach is 270 to 290 mm. Only fingers and long tools get there.
4. Front panel off alone gives a reach of about 460 mm. This is not workable by hand.
5. A side panel off gives nothing. The wheel, the wheel brackets and the tyre guard close that side.
6. The narrowest point is at the work place itself, between the arch side wall, the wheel bracket WHB-02 and the return of ZB-01.
7. The SD-50B is fixed by 2 x ISO 4762 M3 x 5 from below its shelf. The tool space under the shelf is 25 mm. Only the short arm of a 2.5 mm L key fits. The work is blind.
8. The fixing screws of the driver are not modelled. Their position and tool are unknown.
9. Package rev 4.2 (Architecture E): there is no traction fuse behind the ZB-01 web any more. Traction is protected by the C32 breaker in the front bay breaker block.
10. In B1 the RSD-300B-24 on the left deck narrows the route over the deck. This was not quantified.

### 12.2 Order of work, driver or SD-50B, as designed in rev24

No time is given: none was measured. The work starts with section 14 (upper module off, two persons) and section 0.4.2 (cover off). There is a real risk of dropped screws under the shelf.

Tools: tools of sections 14 and 0.4.2, torch, inspection mirror, magnetic pick-up tool, 2.5 mm hex L key (short arm), 3 mm slotted screwdriver with a 150 mm blade, 3 mm slotted screwdriver with a 200 mm blade, labels.

Isolation: OPEN (owner: electrical lead), see section 0.1.

1. Section 0.1.
2. Upper module off, cover off (section 0.4).
3. Work from the front left, with the arm over the bridge deck and through the open front of the arch. Use the torch and the mirror.
4. Label the four top plugs of the driver. Pull them with the fingers.
5. SD-50B: undo its 2 x M3 x 5 from below the shelf with the short arm of the L key. Loosen its terminal wires with the 150 mm screwdriver. The gap at the terminal end is 24 mm. Lift the SD-50B out to the front.
6. Driver: pull the pluggable end connectors, or loosen the screw terminals with the 200 mm screwdriver.
7. Driver: undo its fixing screws. They are not modelled. Record their type, position and tool on the first unit.
8. Lift the driver up by 95 mm and take it out through the arch front.
9. Before the new driver goes in: set its switches and its bus termination as on the old unit. They cannot be seen afterwards.
10. Fit in reverse order. Count the screws.
11. Release for powered work only by the electrical lead, with QA-EL-01 and QA-ST-01.

For an exchange of the SD-50B alone, steps 1 to 3, 5, 10 and 11 apply.

### 12.3 Traction protection

Package rev 4.2 (Architecture E): the traction branch is protected by the C32 breaker 5SY4132-7 in the front bay. A tripped breaker is reset after the cause is found. Behaviour of the drive after the breaker is reset: OPEN, to state by the electrical lead (open points register OP-144).

### 12.4 What could not be checked

1. The real connector orientation of the driver and of the SD-50B terminal strip. The SD-50B is modelled as an envelope.
2. The fixing screws of the driver.
3. The access in B1 with the RSD-300B-24 on the deck.
4. The assembly review asks for a free arm corridor on the deck at X 127..165, Z -120..0. In B1 the RSD-300B-24 (X 144..240.5, Z -236..-20) overlaps this zone. This is open.
5. The access with the brake supply 4 mm further forward (ZB-01 since package rev 4.4).

### 12.5 Recommendation for the next revision

Move the SD-50B to the open front of the arch. Model the fixing screws of the driver and make them reachable from above or from the front. The assembly review estimates about 15 minutes for a driver exchange after such a change. This estimate is not tested. Not changed in rev24.

## 13. Battery pack

Access: upper module off, cover off (section 0.4). Bridge off: no.

Isolation: OPEN (owner: electrical lead), see section 0.1. In addition, OPEN (owner: electrical lead): the order in which the tray link C00 and the pack terminals are undone, the terminal torque, and the unit that is lifted out. The assembly guide speaks of packs in guide step 28 and of the cells of both trays in the note of guide step 25. Whether a tray is emptied as one pack or cell by cell, with which links undone, and the mass of that unit are not in the package.

1. Section 0.1.
2. Upper module off, cover off (section 0.4).
3. Unplug the tray link C00 first, then the pack terminals, in the order that the electrical lead and the pack supplier state (order OPEN, see the head of this section).
4. Open the hook-and-loop strap of the pack. Lift the pack out of its tray.
5. Fit in reverse order. Check the polarity with a multimeter before C00 is closed (order OPEN, see the head of this section).

For the right tray BT-R: take the BMS front cap and clips off first if the leads need it (section 11).

## 14. Upper module off the platform

Two persons. Needed before every "cover off" (section 0.4).

Isolation: OPEN (owner: electrical lead), see section 0.1. The riser connection is separated in step 3 with the main fuse F0 still in: F0 lies under the cover.

Tools: 6 mm hex key (one is stored in each shell LFS-01-A); torque wrench for the refit.

1. Section 0.1.
2. Pull the front plug LFS-03 out and the four seam caps LFS-02 up with the fingers. Take the four shells LFS-01 away. Take a 6 mm hex key from its seat in a shell LFS-01-A.
3. Separate the riser connection behind the lift, through the cable cut-out of the cover. The riser connection between the platform and the upper module is not defined, so the place of separation is open: OPEN (owner: electrical lead; open points register OP-89; assembly guide steps 36 and 50). The assembly guide says: the connector R-SIG has no type, C16, C24, C31 and C32 have no riser connector in the harness data, and C19 is one unbroken cable by the electrical BOM. The model shows two envelopes, R-PWR and R-SIG, both with the type open. The service documents up to rev 4.3 named three riser connectors (R-PWR-L red, R-PWR-R blue, type SB50, and R-SIG). Number and type: to confirm by the electrical lead. How the upper module is separated electrically is not defined until then. OP-89 leaves two cases. Plugged: every cable between the platform and the upper module has a plug at the riser; label each plug and unplug it. Continuous: a cable runs unbroken from the platform into the upper module, as the electrical BOM has cable C19 of the emergency stop in the front lid; then this step is open with the electrical lead and steps 4 and 5 are not done. No cable is cut or unlanded to get the module off.
4. Undo the 4 x ISO 4762 M8 x 25 at (X +/-60, Z +/-50). Keep each Nord-Lock NL8 pair together.
5. Two persons lift the module by the lift profile, never by the arms or the covers. The base plate MEC-019 comes up out of the cover cut-out. This step can be done only in the case "plugged" of step 3; with a continuous cable the module cannot be lifted off as written (open with the electrical lead, open points register OP-89).
6. Set the module down upright. A stand or frame for the upper module is not defined (open point OP-106). Its mass is not in the model: weigh it at the first build (assembly guide step 50).
7. Fit in reverse order: base plate through the cover cut-out onto the arch top, lift boxes to the rear; 4 x ISO 4762 M8 x 25, each with a Nord-Lock NL8 pair under the head, cam faces together, no thread locker; 18 Nm crosswise (assembly guide step 50, proposed value); mark each screw; riser connection made as the electrical lead defines it (OPEN, open points register OP-89); shells, caps and plug; hex keys back in their seats.
8. Checks after the refit: the plate lies flat on the arch top; lift 10 times over the full stroke with a pause after every run, so that the duty of 10 percent of the lift maker holds (by arithmetic: the pause is nine times as long as the run before it; decision K-20, open points register OP-169), chain and loom move freely, the riser cables are not pulled (assembly guide, checklist "First power-on", item 8). Cable C19 of the emergency stop in the front lid leads from the upper module to J-STOP-R in the platform (cable list of the assembly guide); whether it has a plug at the riser or is one unbroken cable is open (open points register OP-89). Release as in section 0.1, further rule 2.

## 15. Drive wheel (hub motor)

Not a complete procedure. This section names what the model and the assembly guide (guide steps 2, 3, 7, 34) show around the wheel. The order of strip in the built robot is not established (open points register OP-107; owner: mechanical design owner).

Isolation: OPEN (owner: electrical lead), see section 0.1.

Robot on beams, wheels free (section 0.5).

Parts around one drive wheel, from outside to inside:

1. Side panel. Its top shelf is screwed with DIN 967 M4 x 12 from above into the rivet nuts of the WHB-01 top flange, its bottom shelf from below into the rivet nuts along the base edge, and one screw top and one bottom per corner at Z +/-205 hold its ends on the corner supports (guide step 34).
2. Tyre guard WHB-03: 3 x DIN 967 M4 x 12 from outside through WHB-01 and 2 x DIN 967 M4 x 12 from inside the arch through the arch wall, into the M4 rivet nuts of the guard (guide step 7).
3. Outer bracket WHB-01: 3 x ISO 4762 M5 x 16 from below the base into the M5 rivet nuts of its foot (guide step 2; M5 x 12 until package rev 4.4, longer in rev 4.5 for the 2.0 mm sheet of WHB-01, so that the engaged thread does not get smaller). The outer shaft end sits in its D-hole.
4. Axle: an axle washer with D-hole and an axle nut M14 x 1.5 with flange (21 mm socket) on both shaft ends. They come with the hub motor.
5. Inner bracket WHB-02: 4 x ISO 4762 M5 x 12 from below the base (guide step 3).
6. Brake: 3 x ISO 4762 M4 x 25 per wheel, each with a round spacer 8 x 4.3 x 8, through WHB-02 into the brake housing. The guide fits them "from the inside of the arch area, before the arch". Whether they can be reached with the arch on was not checked in the model (open points register OP-107; owner: mechanical design owner).
7. Motor and brake leads: they are unplugged at the driver side, which is the poor access of section 12. There is no plug near the wheel (open point; owner: harness engineer).

For the refit the guide gives: WHB-01 and WHB-02 foot screws with thread locker to 4.0 Nm, brake screws with thread locker to 2.0 Nm, guard and panel screws with thread locker to 2.0 Nm (guide steps 2, 3, 7, 34, proposed values). Axle nut torque: value of the motor supplier, not in the package (open point). Measure the gap between WHB-02 and the brake plate on the real motor before the spacers go in (model 7.8 mm). Check: the wheel turns freely by hand, the tyre clears the guard all round, no cable touches the tyre.

## 16. Castor

1. Robot on beams (section 0.5).
2. Undo the 4 x ISO 4762 M6 x 16 of the castor from below (5 mm hex key), each with a spring lock washer DIN 7980 - 6 and a washer ISO 7089 - 6. Keep the shim washers that lie under the castor plate.
3. Fit the new castor with the same shims. Thread locker, 7.0 Nm (assembly guide step 1, proposed value).
4. Check: all four castors touch the floor; the castor swivels freely.

## 16a. Rear tower cartridge TW-02: safety relay PNOZ s3, contactors K1 and K2, rail devices

Isolation: OPEN (owner: electrical lead), see section 0.1. Step 4 is OPEN as well. Until the electrical lead closes it no lead may be unlanded, so steps 5 to 12 cannot be done on a robot. Not covered: the list of the cartridge leads, the bench exchange of a contactor with its wires and front blocks, a bench supply to read the relay (section 19).

Access: upper module off, cover assembly off with both cover flanges, robot on beams, rear panel away, battery packs of both trays out. With PT-01 in place the cartridge does not come out: K1 and K2 are 119.5 mm deep with their front blocks (3.3 mm under PT-01) and the straight path to the rear is blocked by the rear lip of BASE-01. Sequence of package rev 4.4: the PT-01 assembly (PT-01 with F0, the negative stud bar and their fasteners) comes off first, then the cartridge is pulled 22 mm to the rear, lifted 22 mm and pulled out. Digital check only.

Path values (independent sweep on the final part TW-02 rev K, both configurations, model at nominal sizes, uncoated): the smallest free distance of the cartridge to a fixed body on the lifted path is 0.700 mm, at the deck flanges beside the TW-01 side walls (travel 5 to 160 mm). After coating it is 0.50 to 0.58 mm per side at nominal sizes (decision W3-10). Next smallest: rail R1 and end clamp E1 beside TW-01, 1.000 mm; TW-02 over the rear lip of BASE-01, 3.127 mm. The straight pull to the rear stays blocked by the rear lip of BASE-01, so the lifted path is the service path. The lifted path is free only in the sequence of this section, PT-01 assembly off first: with PT-01 in place K1 and K2 run into it. The cartridge passes the riser cable C29r at 0.581 mm; the cables are moved aside in step 7. The assembly guide (guide step 25) names 0.7 mm per side at the deck flanges, 1.00 mm and 3.13 mm over the lip. Digital check only; the trial on the first build is QA-M-43.

The PNOZ s3 sits on rail R2 on the TW-02 rear wall with its terminals and diagnostic LEDs facing forward, 120 mm in front of the wall. They cannot be seen or reached with the robot closed, and nothing in the design gives access to the terminals or LEDs of the safety relay in the robot (section 19, row 9). The window of TW-02 rev K (32 x 88.5) is a cable passage behind the relay and gives no access to its terminals. K1 and K2 sit on rail R1 on the TW-02 deck.

Tools: tools of sections 14, 0.4.2 and 23; hex key 4 mm and spanner 8 mm (cartridge screws and nuts); hex key 2.5 mm and spanner 7 mm (PT-01 screws and nuts); spanner 10 mm (nuts M6 of the F0 holder) and spanner 8 mm (nuts M5 of the stud bar).

1. Section 0.1.
2. Upper module off (section 14). Cover assembly off with both cover flanges (section 0.4.2).
3. The main fuse F0 can now be reached. Taking the fuse out belongs to step 4.
4. OPEN (owner: electrical lead): how F0 comes out, and how the lead from the battery to the F0 holder and the leads on the negative stud bar are made safe. The lead to the F0 holder stays live after the fuse is out, and the leads on the stud bar stay connected to the battery. The other cables named in section 0.1, fact 3, are treated as live too. The method, the lead order and their order against step 6 are those of the electrical lead, as in sections 11 and 13; they are not defined in this package. No lead is unlanded before that is settled. Insulate each loose end at once.
5. Robot on beams (section 0.5). Rear panel away (section 23; its leads at the key switch belong to the open point of step 4).
6. Battery packs of both trays out (section 13). Reason: PT-01 is held by three M4 screws with loose nuts under the TW-01 flange. The nuts lie 5.55 and 7.22 mm from the cells and cannot be held with the packs in place.
7. Unplug J-STOP-F and J-STOP-R. Unplug or move aside the cables C02, C03, C18 / C20, C19 and C29r (label each plug first). C02 and C03 are fixed links with lugs. C19 ends at J-STOP-R (cable list of the assembly guide); whether it has a second plug at the riser is open (open points register OP-89). Where each of these cables is separated is not listed in the package (section 19).
8. PT-01 assembly off. Unland the leads on the F0 holder and on the negative stud bar. Undo the 4 nuts ISO 10511 M6 with washers ISO 7089 - 6 (spanner 10 mm) and lift the F0 holder off its studs. Undo the 2 nuts ISO 10511 M5 with washers ISO 7089 - 5 (spanner 8 mm) and lift the stud bar off its studs. With the cover off the rear M5 nut is free in the model; cable C00 crosses 42.8 mm above the front M5 nut and is moved aside if it is still in place. The stud bar and the F0 holder cover the heads of the three screws of PT-01, which lie 2.70 mm under the bar flange and 3.18 mm under the fuse block: the plate comes off only after both. Then undo the 3 x ISO 10642 M4 x 12 (hex key 2.5 mm) at (X -290, Z 90), (X -232, Z -90) and (X -232, Z 90), holding each nut ISO 4032 M4 with its washer ISO 7089 - 4 from outside the side walls (the one at (-290, 90) from the right rear pocket), and lift PT-01 off TW-01. The studs stay in PT-01: they are locked with thin nuts on the bench.
9. Unplug or unland the remaining external leads of the cartridge (labels per the wiring paper; there is no list in the package, section 19).
10. Undo the 4 x ISO 4762 M5 x 12 at the TW-01 rear flanges from the rear. Their nuts ISO 4032 M5 with washers ISO 7089 - 5 sit on the front face of the rear flanges at Z +/-88.5, outside the side walls, and are reached from the two battery pockets. The four fasteners of the rear wall on the right side stand beside the bracket HSB-01. Digital check with generic straight tools, cover assembly and rear panel off: the hex key reaches both screw heads from the rear, and each nut has as many free spanner directions as its partner on the left side (one at the lower nut, two at the upper nut). Whether a hand brings the spanner to the nuts was not judged. Pull the cartridge 22 mm to the rear, lift it 22 mm and pull it out. Keep it level while it is lifted.
11. Bench: a rail device clips off the rail after its neighbour end clamp is loosened. Exchange only by the same order code from the electrical BOM 7.17-K v5.3. K1 carries one CA4-01 and one CA4-10, K2 one CA4-01 and two CA4-10 (assembly guide step 23); label both. How the wires and the front blocks move to a new contactor is not written (OPEN, owner: electrical lead). With the cartridge out the relay has no supply and its LEDs are dark; reading the relay on the bench needs a supply method of the electrical lead, and none is in the package (OPEN, owner: electrical lead).
12. Reverse order: cartridge in (lifted 22 mm, lowered when its rear wall stands 22 mm behind the rear flanges, pushed home). Centre it by eye between the TW-01 side walls before tightening: only its four M5 screws locate it sideways (decision W3-10). 4 x ISO 4762 M5 x 12 with thread locker to 5.5 Nm (assembly guide step 25, proposed value). Then PT-01 with its 3 x ISO 10642 M4 x 12, washers and nuts, thread locker, 2.8 Nm (assembly guide step 26, proposed value). Then the F0 holder and the stud bar on their studs with washers and nuts ISO 10511. Torque of these nuts: hold point (open points register OP-34, owner: electrical lead). The maker drawings and product pages give no mounting torque. Until the value comes: run each nut down until the washer lies on the base and the device no longer moves by hand, do not tighten further, and do not mark the nut as final. The plastic base stands on the thin nuts, not on the plate: the general nut value of the guide must not be used. Then the leads, the plugs and cables of step 7, the battery packs, the rear panel, the cover assembly, the upper module. Maker values for the terminals, their use to confirm by the electrical lead: K1 and K2 main terminals M4 2.5 Nm (ABB 1SBC101410D0201 p. 5), coil terminals M3.5 1.2 Nm (assembly guide step 23); PNOZ s3 screw terminals 0.5 Nm, stripping length 7 mm (Pilz operating manual 21395-EN-21 p. 24). The edge strip Panduit GEE55N-C is on both passages of the TW-02 window before a cable goes back in.
13. Release for powered work only by the electrical lead, with QA-EL-01 and QA-ST-01.

The preconditions of steps 2 and 5 to 8 come from the independent digital check of this round; none of them was tried on a robot. The fixing of PT-01 with screws and loose nuts is unchanged since package rev 4.3.

## 17c. Changes against package rev 4.5

Design changes of the owner of the design of 20 December 2026 for package rev 4.6 and his solderless decision of the same day, as far as they touch this paper. Each line ends with its status word. The steps of the sections above were not written again for these changes and none of them was tried on a robot: a step that names a part or a place that changed is not released for a robot of rev 4.6 before it is checked on the model and, where a bench gate exists for the module, before that gate is signed by the electrical lead. The design team describes the stop, brake, contactor, watchdog, motor enable, charge inhibit and lift permit functions; it does not define or change them. The Pilz/ABB hardware stop chain never depends on the STM32 or the modules below; Y32 stays diagnostic only.

- Power distribution (design change 1): Power distribution block Weidmueller WPD 100 2X25/6X10 GY (1561910000) on a 35 mm DIN rail; pin busbar Siemens 5ST3730 with the feed terminal 5ST3768 as drawn (the terminal is proposed to be dropped: question L-44 to the electrical lead, open points register OP-331) on the breaker row (accepted by the owner as a known risk at 24 V DC, up to 63 A). Main fuse F0: Blue Sea 5112 (110 A, Class T) in the holder 5007100, before -QS1. The DC bus bars Blue Sea Systems 2301 and 2304 of package rev 4.5 issue 3 are not used. XB-01 (rev D in this issue; rev C when decision K46-5 was taken) carries a perforated DIN rail 35 x 7.5, 125 mm long, with the WPD 100; its four M4 rivet nuts move to whole millimetres; outline, bends, cheeks and the fixing to ZB-01 stay; XB-01 is not load-bearing (decision K46-5). The rows of the harness that follow this change are built only after written confirmation by the electrical lead (decision K46-2). The feed terminal 5ST3768 has no place in the model: it needs 16.8 mm and 15.0 mm are free above the breakers. Nothing is moved in this release: the cables C61 and C64 land on the feed terminal 5ST3768 as drawn, and no connection, contact assignment or logic of the safety circuit is changed. The proposal (feed of the pin busbar through the line terminal of the first breaker, 5ST3768 dropped) is a question to the electrical lead; if he accepts it, the landing point of C61 and C64 moves to the line terminal of the first breaker in a later release, and he says with his answer whether that is a change of a connection of the circuit (decision A15 of the owner of the design of 21 December 2026; decision A8 of the owner of the design of 22 December 2026; open points register). Status: Prototype candidate.
- Lift controller (design change 2): NUCLEO-G491RE in every document and list (same Nucleo-64 footprint as the board named before); the firmware port is an analysis of the firmware engineer, no firmware was changed. Status: Implemented change.
- Charge path (design change 4): SB50 inlet, breaker -Q17 (Siemens 5SY4132-7, C32), tap on the battery side of -QS1 between F0 and -QS1. Built only after written confirmation by the electrical lead (decision K46-2). Status: Prototype candidate.
- Check at rated load (design change 6): First-build check at rated load of the wheel mounts (decision A9 of the owner of the design of 21 December 2026; it replaces the proof test that design change 6 ordered): each driven wheel carries half of the rating of the motor wheel pair for 1 minute (60.00 kg in A1 and in B1, 120 kg on the pair; point G3 of addendum 1 of the owner of the design of 24 December 2026, in the place of 1.0 x the static share from the model at full rated load); then OAMR2-WHB-01 is checked for bend and loose fasteners (assembly guide step 35; open points register OP-217), and after the check at rated load the arch top sheet behind MEC-019 is looked at for visible deformation (order of the owner of the design of 20 Dec 2026 on sheet steel and the arch calculation). The overload margin is shown by the calculation, not by this check. The two support conditions of the strength calculation of OAMR2-WHB-01 are a note on its drawing and a check in the assembly guide. Status: Awaiting physical validation.
- Lift base plate (design change 7): MEC-019 rev G carries both lift column positions: BP000 (holes H3 to H6) and BP050 (holes H9 to H12, dia 9.0 through, countersink 90 deg to dia 17.5 on the lower face; the coordinates are in the hole table of the plate drawing). Design change 7 added the holes H9 to H12 with rev F (decisions K46-1, K46-8); from issue 3 on the plate is MEC-019 rev G, 374 x 140 x 10 mm: it replaces rev F and is 24 mm longer at the rear (decision A1 of the owner of the design of 21 December 2026), material, thickness and hole patterns unchanged, every hole restated from the datums. Revision F (350 x 140 x 10 with H9 to H12) was drawn in package rev 4.6 issues 1 and 2, was on hold in issue 2, was not sent to a maker and was never made. A plate made to rev E cannot be reworked to rev G: rev G is a new part. The assembly guide has a step for moving the column; the lift foot covers stay BP000 only. The strength check of the plate with the column at BP000 and at BP050 by the structural engineer passes with safety factor 1.5 (13_Calculations/MEC-019_lift_base_plate_BP050_strength.md; decision K46-8). The nine cables with a body that run onto the column carry 50 mm more cut length for BP050. Status: Implemented change.
- Lift box B (design change 10): All six 4.7 kOhm pull-downs of the bridge inputs are needed (PB4 pulls up at reset, PB3 is JTDO/SWO after reset, PB10 and PB6 float; input of the electrical lead of 20 Dec 2026). The two 10 kOhm Hall pull-ups to 3.3 V are fitted with the status "to confirm on the delivered unit" (the DOLD Hall outputs are most likely open collector). Status: Prototype candidate.
- Solderless rule (solderless decision of 20 Dec 2026): We do not solder in assembly or service. Where a part has no solderless option, it is bought pre-terminated or soldered by the supplier or a contract shop, never by our assemblers. The proto area of any shield is never used: wires go to screw terminals instead of solder pads. The solder audit lists every BOM line and drawing item that needs soldering, a custom PCB, a solder-cup connector, an unsecured board or a jumper. Status: Implemented change.
- Lift box B (solderless decision of 20 Dec 2026): NUCLEO-G491RE, DFRobot DFR0131 assembled proto screw shield (the DFR0224 is out of stock in Europe until about 4 Jan 2027) and Infineon BLDCSHIELDIFX007TTOBO1 on top. Six 4.7 kOhm pull-downs on IN U/V/W (D11/D10/D9 = PA7/PB6/PC7) and INH U/V/W (D6/D5/D3 = PB10/PB4/PB3) into the GND terminals of the shield, INH first and local. Analog GND for the trims of A0 to A3 (4 x 6.49 kOhm), the 1 kOhm of A4 and the BAT85 to GND: 2 x PTFIX 6X1,5 BK 3002781, each fed from its own GND terminal of the shield. 3.3 V for the BAT85 cathode and the two conditional Hall pull-ups: PTFIX 6X1,5 RD 3002765. Node A4 (1 kOhm, two BAT85, one feed from A4): PTFIX 6X1,5 GY 3002757, labelled A4. Each PTFIX is fed by one wire from the matching terminal of the shield; bare leads in insulating sleeve; component bodies held by a tie or a clip. The screw terminals of the shield sit under the IFX007T: all wiring is done before the IFX007T is stacked, and service means lifting it off. Fallbacks in this order: DFR0224 when back in stock, DFR0060, then a DIN strip with Phoenix P-CO 3036796 in PT 2,5-TG 3210185. The stack does not fit the lift box body of package rev 4.5 (depth short by 7.8 mm, shield wider than the compartment), so the printed box is enlarged and stays on the 256 mm bed; the sizes of the shield are assumed until bench gate 1 (decision K46-6). Printed parts of lift box B in this revision: body and lid MEC-024-B with new revision letters, new shield retainer MEC-024-C and new terminal frame MEC-024-D (letters in the revision table). By decision K46-29 the four printed parts of lift box B (MEC-024-B body and lid, MEC-024-C, MEC-024-D) have the state PRELIMINARY: their files are in the package for review and are not printed before the delivered shield DFR0131 is measured at bench gate 1; status of this change: Prototype candidate (prototype set; bench gates 1 to 7 before any further use). Reason: the +5 V supply (E5V on CN7-6 with GND on CN7-8) and the CAN pair (PA11 and PA12 on CN10-12 and CN10-14) of the NUCLEO-G491RE are on no Arduino pin, so the screw shield DFR0131 does not bring them to a terminal, and no solderless landing on record fits the room in the box; width and outline of the delivered shield are assumed, not measured. The measurement on the delivered boards at bench gate 1 needs no printed part. After it the design team decides the landing and, if needed, a change of the body; the written release of the four parts for the prototype set follows that decision. Status: Prototype candidate.
- Y32 status (solderless decision of 20 Dec 2026): Finder 38.91.7.024.9024 (A1 = Y32, A2 = PNOZ 0 V, output to PC8 and H723 GND) with a 2.2 kOhm pull-up to 3V3 in a Phoenix P-CO 3036796 on PT 2,5-TG 3210185; it replaces the SFH617A-3 board. Logic unchanged: PC8 low = Y32 high = run allowed; an open wire reads stop. The Pilz/ABB hardware stop chain never depends on the STM32 or the modules below; Y32 stays diagnostic only. Place: rear tower rail R2 beside the PNOZ (decision K46-4). On data sheet values the sentence "open wire reads stop" holds for four of the seven wires; the other three are questions for the electrical lead. Status: Prototype candidate.
- 3.3 V ultrasonic rail (solderless decision of 20 Dec 2026): Mean Well DDR-15G-3.3 on the DIN rail replaces the LM3940, its capacitors and the carrier PCB; 0 V bonded to logic GND at one point; place: front bay rail (decision K46-4). Its 24 V feed is not in schematic v2: to confirm by the electrical lead. Status: Prototype candidate.

For the service of these parts: no joint is soldered in service; a module is exchanged as a unit by its screw or push-in terminals. In lift box B the screw terminals of the shield sit under the IFX007T shield, so service of the wiring means lifting the IFX007T shield off. The lift foot covers fit the column position BP000 only; a robot with the column at BP050 runs without them. The section 17b below is the record of package rev 4.5: its item 4 describes the DC distribution of package rev 4.5 issue 3, which is replaced by the first line above.


## 17b. Changes against package rev 4.4

1. Head: the warning on the isolation of the robot stays (decision OD-12). The questions to the electrical lead are the de-energising order, the riser connection and the behaviour of breaker C32 at reset (open points register OP-147, OP-156).
2. Section 6: HOLD on steps 8 and 9. The bridge ELB-01 does not pass the two front corner supports; the assembly guide of rev 4.5 fits the bridge first (item A12 of the list of the fabricator, decision K-9; OP-171).
3. Section 14, step 8: the ten lift runs are spaced for the duty of 10 percent of the lift maker (decision K-20; OP-169). The lift has no hand control: the method of the lift check is in the bench test paper of the lift actuator (12_Electrical_drafts/Lift_actuator_bench_test_E5_rev4.6_DRAFT.md, PRELIMINARY) and in the assembly guide of rev 4.5 (test supply: a separate 24 V DC bench supply, not the battery and not the Mean Well SD-50B-24, by decision of the owner of the design of 20 December 2026; the supply is named at the end of this item; the part number of the mating plug is not on record, OP-326; supply on pin 1 and pin 8 of the lift connector, direction by polarity; polarity check before the first movement; the test is stopped when the current read on the meter stays above the maximum current of the lift maker, 7 A); the 8 A of the schematic and the order code of the lift are points for the electrical lead (OP-167). Package rev 4.6 issue 3 (addition 1 of the owner of the design of 22 December 2026): For bench tests the lift is run directly from a Mean Well LRS-200-24 power supply through a 10 A fuse, in short strokes with 1 minute on and 9 minutes off (statement of the electrical lead of 21 and 22 December 2026, passed on by the owner of the design). The point on the supply model is closed with it (OP-218). Who may carry out the test stays open (OP-169). By decision B3 of the owner of the design of 23 December 2026: Before the first lift stroke on the bench: the lift is supplied from the Mean Well LRS-200-24 (24 V, rated 8.8 A, built-in overload protection) through a 10 A fuse. The supply and its overload protection limit the current; the fuse protects the wiring. No adjustable current limit is set on the supply: the data sheet of the lift maker requires none. Beside the ruling stands note 3 of sheet 6 of the schematic v2 of the electrical lead, word for word: "First lift motion only on a current-limited lab supply (DOLD)." Whether the note stays, and whether this supply with the 10 A fuse meets it, is asked of the electrical lead; until his written answer the bench test is not started (OP-169). How the output of the supply is switched off and on and with which meter the current is read is to confirm by the electrical lead (OP-169). Mains side of the bench supply, before it is connected to the mains: (1) the mains side is wired by a qualified person and the mains terminals are covered; (2) the input voltage switch of the supply is set to the local mains; (3) the earth is checked: continuity between the earth pin of the mains plug and terminal FG of the supply. Who counts as a qualified person here is said by the electrical lead with the point "who may test". Details: OAMR2-DOC-030 (11_QA/First_power_on_and_commissioning_rev4.6.md), section 6, notes on the bench supply, and section 3, check 3.5.
4. Electrical layout of package rev 4.5 issue 3 (replaced in package rev 4.6, section 17c): the breaker block in the front bay has 10 positions on the new bracket QB-01 (rev A in package rev 4.5) PRELIMINARY; each breaker had its own supply wire from one of two covered DC bus bars in the arch, Blue Sea Systems 2301 and 2304 (decision of the owner of the design of 20 December 2026; OP-150), and the pin busbar Siemens 5ST3730 is not used; the room for the wiring in the front bay is not proven (OP-149). The feed block Siemens 5ST2503 of issue 2 of the package is no longer part of the design; the key switch -QS1 is the Blue Sea 6004 behind the rear panel, with its knob through the opening dia 59.0 of the rear panel. Sections 1, 16a, 23 and 25 were written for the layout of rev 4.4 and are not re-checked: no step of these sections is released for a robot of rev 4.5 before they are checked on the model.
5. Revision letters: every sheet metal part carries the next letter in rev 4.5, and some printed parts changed (revision table of package rev 4.5). The letters in the sections of this paper are checked against the drawing indexes when the package documents are written.
6. Axle nut of the hub motors (section 15): no torque is published by the motor maker; the step is a hold point "torque to confirm with the motor maker" (decision K-21; OP-168).
7. Section 15, item 3: the three foot screws of the outer bracket WHB-01 are ISO 4762 M5 x 16 (M5 x 12 in rev 4.4), because WHB-01 is 2.0 mm sheet in rev 4.5 (decision K-31).
8. Section 2: the cartridge ELP-R comes out only after the right side panel, the front panel and the front right corner support are off (sequence check on the model, decision K-43). The order of package rev 4.4 (cover off, lift the cartridge) does not work on the geometry of rev 4.4 either.
9. Section 7: with the bridge fitted the Thor does not come out of its seat (same check); the instructions take the bridge off, as before.
10. No part of this paper was tried on a robot.

## 17a. Changes against package rev 4.3

1. Head and section 0.1: "main fuse F0 out" is no longer the first step. F0 lies under the cover and is reached only with the upper module and the cover off. This is not a change of rev 4.4: the condition exists since package rev 4.2 and the text now states it. The isolation method is OPEN (owner: electrical lead) in the head and in every section that needs it.
2. Section 0.4: the cover is held by 4 x DIN 967 M8 x 25 into the arch top (PH4, 10 Nm); the ten M3 screws of the cover flanges stay shut. The cover comes off only after the upper module. Front and rear panel: 3 + 2 screws from below and 2 from above per panel.
3. Sections 0.2, 0.5 and 0.6: thread locker column and guide values; robot on beams; screws on printed PETG and inserts.
4. Section 4: holder screws ISO 10642 M4 x 12 (decision C24). Section 3: LiDAR screws ISO 7045 M2.5 x 5 (decision C35).
5. Section 14: the riser connection is an open point of the electrical lead (open points register OP-89), as in the assembly guide; the model shows two envelopes, R-PWR and R-SIG, with the type open; step 3 gives both cases, plugged and continuous; checks after the refit.
6. Sections 15 and 16 rewritten from the assembly guide. Section 15 names the parts around the wheel and what is not established.
7. Section 16a: the cartridge no longer slides straight out. The PT-01 assembly comes off first (K1 and K2 are 119.5 mm deep with a front auxiliary block; the negative stud bar sits on PT-01 rev E). Before that the upper module, the cover assembly, the rear panel and the battery packs of both trays come off, and the F0 holder and the stud bar leave their studs. Fasteners, tools and the guide torque values are named; the step on the relay LEDs is corrected.
8. New: section 19 (table "Not covered in rev 4.4") and the mechanical parts in sections 20 to 26: emergency stop in the front lid, screen supply, USB hub, rear panel, regeneration resistor HS100, main fuse F0, lift column, energy chain and cameras.
9. The breaker block stays in the front bay; wording only.
10. Revisions in the text were set to those of package rev 4.4 (revision table and BOM of that package). The steps of sections 5, 10, 11 and 12 were not re-checked against the later revisions of these parts.
11. No person is named. Roles only.
12. Hold point for the torque values of the guide rows marked X until OP-79 is decided (decision C45): sections 0.2, 4, 7 and 26.
13. Front and rear panel: condition for the two screws from above (open points register OP-114); the robot is not moved with a panel off (OP-143), so in sections 5, 6 and 8 the robot goes onto the beams or the stand before the panel comes off.
14. Section 12.3: the sentence on the restart after a reset of the traction breaker is withdrawn; the behaviour of the drive after the reset is OPEN (owner: electrical lead; OP-144).
15. Section 19: register numbers and owner roles of the open points register; rows 21, 22 and 23 new. Section 22: the assignment of the hub ports is open (OP-95).

## 17. Changes against package rev 4.0 (carried over)

1. Two configurations, A1 and B1.
2. Section 5: the reComputer is bolted to the carrier from below with 4 x M3 x 8. BASE-01 has four access holes dia 8 under these screws. The unit is exchanged with the carrier and the bridge in place.
3. Section 6: the under-deck runs are tied to the deck through slot pairs. The ties must be cut before the bridge is lifted.
4. Section 7: the Thor lies on the flat carrier under two clamp bars STR-02 rev C with 4 x M4 x 20.
5. Section 8: cable saddles and cable ties.
6. Section 9: the RSD-300B-24 is bolted directly to the deck with 4 x M4 x 10 and four washers.
7. Section 10: one flat carrier CAR-01 with 4 screws.
8. Section 11: BMS Daly DL-R10K-FTJ in the holder of the right tray, cap and clips rev B.
9. Section 12: brake supply 11 mm in front of the driver.

## 18. Not verified

1. No step was done on a robot. No time was measured.
2. The isolation of the robot before an exchange (section 0.1) is not defined, so no section was judged as a complete and safe procedure.
3. The exchange of the reComputer through the access holes and between the front legs.
4. Whether the Thor or the flat carrier can be taken out with the bridge on.
5. Tool fit at the clamp bar screws and at the RSD-300B-24 screws.
6. Port and vent positions of the reComputer and the Thor against the carrier and the clamp bars.
7. The lead order at the BMS and at the battery packs.
8. All clearances with the real harness. Slack, loops, plug types and labels of the real cables.
9. The torque values marked PROPOSAL or "proposed value".
10. Section 16a: the path of the cartridge and the preconditions of its steps (digital check only), tool access to the rear wall fasteners beside HSB-01, and the way to make the leads on the F0 holder and on the negative stud bar safe.
11. Sections 15 and 20 to 26: written from the assembly guide in reverse and from the model. Reach of a hand, swing of a spanner and access with cables in place were not checked. The access to the three brake screws per wheel with the arch on was not checked.
12. Masses, lifting points and the number of persons for the robot, the platform, the upper module and the cover assembly.
13. Section 22 (USB hub): written from the record of decision W1-24. The torques are assumed, the hole pattern of the hub is on HOLD, and the access to the 4 outside screws was checked in the modelled arm pose only.
14. Maker values (terminal torques of K1, K2 and the PNOZ s3, fuse nuts of F0, mass of the HS100) are quoted from the data sheet records of the power layout engineer. The maker pages were not opened again for this document.
15. The access to the two panel screws from above at Z +/-180 with the cover on (sections 0.4.3 and 23; open points register OP-114).

## 19. Not covered in rev 4.4

One row per item. "Gives" is what the model and the assembly guide of rev 4.4 give today. No row is a procedure. "Register" names the rows of the open points register that carry the item; the owners are named by role as in the register.

| No | Item | What the model and the guide give | What is missing | Owner | Register |
|---|---|---|---|---|---|
| 1 | Isolation of the robot before work (all sections) | F0 under the cover, reached only with the upper module and the cover off; key switch QS1 is the only device of the power path that can be operated on the closed robot | the isolation method, what stays live, the proof of the dead state, the lead order. Need for the next revision: F0 cannot be reached with the cover on; a way to isolate the battery from outside or an opening above F0 is needed | electrical lead (method); owner of the design (access, next revision) | OP-98 |
| 2 | Emergency stop in the front lid (section 20) | order of access; 4 x ISO 10642 M3 x 10, 2 mm hex key, from above; stop in the hole dia 22.5 at (X 108, Z 0); body 38 mm under the lid, head 39.5 mm above it | terminal list; whether the head alone may be changed; tool and torque of the collar ZB4BZ009; loop of C19 at the lid (the harness model ends at the stop); the test after the work | electrical lead (terminals, collar, test); harness engineer (loop) | OP-97 |
| 3 | Screen supply Getac GAD6X4 (section 21) | order of access; front lid off; supply at X 105 to 175, Z 24 to 50 on two floor rails under 2 cable ties; arm connectors J-ARM-L and J-ARM-R tied 1.9 mm above it | connector at the input (C31 ends in lift box A in the cable list); whether the USB-C output cable is fixed to the unit; tie size; type of J-ARM-L and J-ARM-R; function check after the exchange | harness engineer; electrical lead | OP-102 |
| 4 | USB hub (section 22) | hub unit on 4 outside screws ISO 7380-2 M3 x 8, hex key 2 mm from the right side, both lids off; torques assumed (decision W1-24) | hub cable labels, service loop and tie point, assignment of the hub ports (the port numbers as printed on the hub housing are used for the record only; section 22), position of the supply plug, tool and polarity marking of the 2-wire supply terminal, bonding of the plate, which devices must answer after the exchange (C40 and C32 do not reach the hub in the cable list); exchange under the rear lid alone (not possible in rev 4.4); maker and part number of the standoff; hole pattern of the hub (HOLD) | electrical lead; harness engineer (loop, tie point); owner of the design and mechanical design owner (next revision); procurement | OP-95, OP-103, OP-17, OP-118 |
| 5 | Second tightening of the screws on printed PETG (section 0.6) | list of the screws and their access; when and how as the checklist of the assembly guide proposes them | who does it and where it is recorded (open points register OP-33); the proposals of the checklist and the tool for the front pair of the front lid screws, to confirm on the first build | mechanical design owner; first build | OP-33, OP-104 |
| 6 | Rear panel off and on (section 23) | 3 x DIN 967 M4 x 12 and 2 x DIN 967 M4 x 14 from below, 2 x DIN 967 M4 x 12 from above, PH2; key switch QS1 with C02 (route 74 mm) and C03 (route 91 mm), charge inlet with C11 (route 15 mm), plug J-RI; C02, C03 and C11 are fixed links with lugs, no service loop | order of unlanding; terminal size and torque at QS1; insulation of the loose ends; a plug or a loop so that the panel can be laid down | electrical lead (lugs, order); harness engineer (loop); mechanical design owner (access check in the model) | OP-82 |
| 7 | Leads of the cartridge TW-02 (section 16a) | which cables are in the way; fasteners and tools of the cartridge and of PT-01 | step 4 of section 16a; a table of the cartridge leads: cable, plug or terminal, place, label | electrical lead | OP-100 |
| 8 | Contactor K1 or K2 on the bench (section 16a step 11) | block sets of K1 and K2; AF26 terminal torques | how the wires and the front blocks move to a new contactor | electrical lead | OP-100 |
| 9 | Safety relay PNOZ s3: terminals and LEDs | not reachable in the robot: relay at X -306.8 to -186.8, Y 91 to 189, Z 45.5 to 63.0, face forward, 37.8 mm from the back wall of the riser duct RD-01; window of TW-02 at Z 42 to 74, Y 98.5 to 187, crossed by rail R2 and stood over by the feed-throughs J-STOP-F and J-STOP-R; 11 mm of the window width are free beside the relay | whether fault finding at the relay is needed in the robot; a bench supply or a diagnostic output led to a place that can be seen; PNOZ terminal torque | electrical lead; owner of the design | OP-101 |
| 10 | Regeneration resistor HS100 (section 24) | hold point in the assembly guide: guide step 27 fits the bracket HSB-01 only. Order of access; 4 x ISO 7380-1 M4 x 12 with washers, 2.5 mm hex key from the rear, free tool lengths; bare seat 69 x 51 | compound type (on HOLD), cleaner, film thickness; mounting torque; termination, route and length of the two leads (not in the cable list); the check of leads and driver setting afterwards; a rule for waiting until the resistor is cold; the release (check V-06c and test T-1, see section 24) | electrical lead; mechanical design owner | OP-76, OP-96, OP-27 |
| 11 | Main fuse F0 (section 25) | access; fuse block on 4 M6 studs of PT-01; fuse number; maker data of the fuse nuts (7/16 in socket, 8.13 Nm maximum) | how the battery side stud is made safe while the fuse is changed; the tightening value to use (the maker gives a maximum); the voltage check afterwards; tool room above the fuse nuts (not measured) | electrical lead; owner of the design | OP-99 |
| 12 | Riser connection (section 14) | two envelopes in the model, type open. Their names list cables: R-PWR (C07, C09, C16, C31, C32) and R-SIG (C19, C24, C27, C40). The lists are part of the envelope names and are no wiring statement: the assembly guide says that C16, C24, C31 and C32 have no riser connector in the harness data, that C19 is one unbroken cable by the electrical BOM, and that row C27 of the cable list is the cable of rev 4.3 and is not for build (guide step 47) | the riser connection itself (open points register OP-89): plugged or continuous for each cable, C19 first; number and type of the plugs, which cable passes which plug; spare housings. With a continuous C19, section 14 steps 3 to 5 cannot be done as written. The service documents up to rev 4.3 named three (R-PWR-L red, R-PWR-R blue, type SB50, and R-SIG) | electrical lead; then harness engineer | OP-89 |
| 13 | Lift column (section 26) | order of strip; fasteners of the guide steps | a procedure; whether MEC-004 gets access to its M8 screws with the enclosure on; cable handling; mass | owner of the design; mechanical design owner; harness engineer | OP-109 |
| 14 | Energy chain (section 26) | bracket and end link fasteners; C07, C09 and C19 in the chain | whether the cables can be laid out of the chain without unlanding them; how the cables are separated in the chain; part and place of the strain relief at both chain ends | electrical lead; harness engineer; mechanical design owner | OP-86, OP-109 |
| 15 | Cameras (section 26) | parts and fasteners of guide step 45 | cable route through the post duct; plugs; chest camera cable entry into the front module | owner of the design; mechanical design owner; harness engineer; electrical lead | OP-109, OP-43 |
| 16 | Drive wheel (section 15) | parts and fasteners around the wheel | order of strip with the arch on; access to the 3 brake screws; axle nut torque; a plug near the wheel | mechanical design owner; harness engineer | OP-107 |
| 17 | BMS and battery pack (sections 11, 13) | holder parts, access, stroke | lead order; stud size and torque of the power terminals; the unit that is lifted and its mass | electrical lead | OP-108 |
| 18 | Robot on beams, lifting (section 0.5) | beams 120 mm; the guide lifts the platform only | masses, lifting points, number of persons, upper module on or off | owner of the design; first build | OP-106 |
| 19 | First power-on after work (section 25) | checklist "First power-on" of the guide, item 2: "Insert F0: OPEN for the electrical lead (open points register OP-90)", then battery voltage at the distribution block XD 24 to 29 V; F0 under the cover; XD on rail R2 of the cartridge, not reachable in the robot | the step at which F0 goes in; the measuring point for the first voltage check | electrical lead | OP-90 |
| 20 | Front and rear panel with the cover on (sections 0.4.3, 23) | 2 x DIN 967 M4 x 12 from above per panel at Z +/-180; heads end at Y 218.05, cover flange lowest at Y 232.1 | whether these two heads can be reached with the cover on (to check on the first build); if not, every "front panel off" and "rear panel off" needs the upper module and the cover off first | mechanical design owner; first build | OP-114 |
| 21 | Robot with a front or rear panel off (sections 0.4.3, 23) | per panel the 2 x DIN 967 M4 x 14 at Z +/-180 go into the third rivet nut of each support foot and the 2 x DIN 967 M4 x 12 from above into the upper tabs of the corner supports; with a panel off both are out | whether the robot may be moved with a front or rear panel off; until it is decided it is not moved | mechanical design owner | OP-143 |
| 22 | Traction breaker C32 (section 12.3) | breaker 5SY4132-7 in the front bay breaker block | behaviour of the drive after the breaker is reset | electrical lead | OP-144 |
| 23 | Statements on the electrical state in this document | what stays connected to the battery with F0 out (section 0.1, fact 4; section 16a step 4); what is live at the BMS leads (section 11); which breaker protects which circuit (sections 1, 12.1 item 9 and 12.3; spare parts list, note under the table of section 3); where C19 and C02 are landed (section 20 item 3; section 23); the state of the safety relay with the cartridge out (section 16a step 11); the charge limit and the breaker settings in the packing list (record sheet items 2 and 3) and the acceptance list (QA-D-01). These statements are taken over from the rev 4.3 text, from Architecture E, which is not part of this package, or from the names in the model | none has a source in this package. To confirm by the electrical lead before the document is used on a wired robot | electrical lead | OP-147 |

## 20. Emergency stop in the front lid of the lift-top enclosure (mechanical part)

Isolation: OPEN (owner: electrical lead), see section 0.1. Not covered: terminal list, collar torque, test (section 19, row 2). Rule 1 of section 0.1 applies: the device, its contact blocks and its wiring are not changed; exchange only by the same order code (Schneider XB4BS8444 with collar ZB4BZ009). The assembly guide fits the emergency stop into the lid on the bench (guide step 49), not on the robot.

Access: from above, upper module on the robot. Tools: 2 mm hex key.

What the model and the guide give:

1. The front lid UPR-J01-LID-F rev A is held by 4 x ISO 10642 M3 x 10: the rear pair goes into pillars of the rear module, the front pair at (X 211, Z +/-52) into inserts of the front module. For the front pair see section 0.6 item 3.
2. The emergency stop sits in the hole dia 22.5 of the lid at (X 108, Z 0), anti-rotation notch to the front, clamped by its collar from below. Its head stands 39.5 mm above the lid. Its body hangs 38 mm into the front module.
3. The lid has to rise by these 38 mm before it can be moved aside. Cable C19 is landed on the contact blocks. The harness model ends at the stop and shows no loop, so how far the lid can be lifted and where it can be laid is not known (open point; owner: harness engineer).
4. Under the lid lie the screen supply and the arm connectors J-ARM-L and J-ARM-R (section 21).

Refit: lid on, emergency stop body down into the front module, no cable pinched between the lid and a wall top, 4 screws as in section 0.6 item 2. Check (assembly guide step 49): the lid lies flat, the heads are flush, the emergency stop head moves freely and latches. Release: section 0.1, further rule 2.

To confirm on the delivered unit: the position of the body about the hole axis and the notch of the lid hole (revision table).

## 21. Screen supply Getac GAD6X4 (mechanical part)

Isolation: OPEN (owner: electrical lead), see section 0.1. Not covered: input connector, output cable, tie size, function check (section 19, row 3).

Access: from above, front lid off (section 20), upper module on the robot. Tools: 2 mm hex key, side cutter.

Order as the assembly guide gives it in reverse (guide steps 49, 47, 44):

1. Front lid off with the emergency stop on it (section 20).
2. The arm connectors J-ARM-L and J-ARM-R are tied to their wall tie bars above the supply, 1.9 mm over it in the model. Cut their ties and move both connectors aside.
3. Cut the 2 cable ties of the supply. They pass under the unit to the two wall tie bars.
4. Separate the input and the output of the supply. Where and how is not defined: in the cable list the input lead C31 still ends in lift box A, and whether the USB-C cable to the screen is fixed to the unit is not stated. If it is fixed, it has to be drawn out of the post duct, which is clamped between the screen pocket and the post by 4 x ISO 10642 M6 x 30 (guide step 46).
5. Lift the supply off the two floor rails at the right wall of the front module.
6. Fit in reverse order: supply on the rails; 2 new ties passing under the unit, snug, without crushing the case; arm connectors tied back to their wall tie bars; no tie tail above the wall top; lid on (section 20).

Check (assembly guide step 44): the supply does not move. To confirm on the delivered unit: the strain relief length at each end (20 mm assumed).

## 22. USB hub StarTech ST7300USBME on the hub plate HSP-01 (mechanical part)

Isolation: OPEN (owner: electrical lead), see section 0.1. Not covered, OPEN (owner: electrical lead; harness engineer for the cables): the labels of the hub cables, their service loop and tie point, the assignment of the hub ports, the position of the supply plug, tool and polarity marking of the 2-wire supply terminal, the bonding of the plate, the devices that must answer after the exchange (section 19, row 4).

Seat (decision W1-24, owner decision O-7): the hub unit is the hub, the plate HSP-01 rev B and 4 polyamide hex standoffs M3 x 12 (PA 6.6, female-female, 6 across flats). The plate (aluminium 2.0 mm, 158.5 x 64.0, 52 g, powder coated) stands upright between the mounting back of the hub and the right wall of the rear module UPR-J01-R. No printed part touches the hub or the plate. The only solid path to the enclosure is the 4 standoffs.

Calculated, not measured: with the hub on HSP-01 the PETG under the standoff feet is 62 C at 9.5 W hub loss (data sheet upper case) and 53 C at 5 W (assumed case) at 40 C ambient, against 86 C and 67 C on the old printed seat and a limit of 68 C. The hub plate and the hub case can be about 80 C when all ports are loaded at 40 C ambient (calculated value): let the unit cool before touching it, keep the 32 slots in the right wall and the 12 mm space behind the plate free, and fit no part that bridges the plate or the hub to the printed housing.

Fasteners of the unit:

| Joint | Screws | Tool | Torque | Status |
|---|---|---|---|---|
| Unit to the enclosure: from outside through 4 holes dia 3.4 in the right wall into the standoffs | 4 x ISO 7380-2 M3 x 8, black, with collar | hex key 2 mm, from the right side of the robot | 0.15 Nm | assumed, to confirm with the data sheet of the standoff bought. Not the general M3 value: above 0.31 Nm the seat pressure limit of the print is passed (calculated). |
| Plate to the standoffs, heads in side A (hub side), under the hub back | 4 x ISO 10642 M3 x 6 | hex key 2 mm, bench | 0.15 Nm | assumed, to confirm with the data sheet of the standoff bought |
| Plate to the hub, heads in side B (wall side), into the threaded holes of the hub back | 4 x ISO 10642 M3 x 6 | hex key 2 mm, bench | 0.4 Nm at most | HOLD: thread, depth and hole pattern 100 x 18 are assumed, to confirm on the delivered unit. A screw that is too long can touch parts inside the hub |

Access as the model gives it:

1. The unit comes out upward. Both lids come off for it: the opening under the rear lid ends at X 57.05 and the plate reaches X 65.0. An exchange under the rear lid alone is not possible in rev 4.4 (open point OP-103, for the next revision). The front lid stays on its emergency stop cable (section 20).
2. The 4 outside screws sit in the right wall of the rear module at (X -68.5, Y 851), (X 30.0, Y 851), (X -52.5, Y 895) and (X 23.5, Y 895). Their heads stand 1.65 mm over the wall. They are reached from the right side of the robot, not from above: a cylinder dia 30 x 150 mm is free in front of each head in the modelled pose of the arms. Other arm poses were not checked.
3. The plate stands with a notch over the module screw M4 at (X 10, Z 42). This screw cannot be reached while the hub unit is in.
4. Air around the unit in the model: plate to the enclosure 3.35 mm at the smallest place (joint insert boss), floor 4.0, rear wall 3.5, lid pillars 4.5, lids 4.0, right wall 12.0; hub to the enclosure 5.0 mm at the smallest place, hub to the rear lid 7.0 mm.
5. The four plate screws (plate to standoffs) lie under the hub back. They cannot be tightened again in the robot: the unit comes out and the hub comes off the plate for it (decision W1-26).

Order of work:

1. Section 0.1.
2. Both lids off: 8 x ISO 10642 M3 x 10, hex key 2 mm (section 0.6; front lid: section 20). Lay the front lid aside on its cable without pulling the cable.
3. Label each hub cable with the port it sits in, then pull the plugs. The port numbers as printed on the hub housing are used for this record only; the assignment of the hub ports is open (open points register OP-95). Undo the 2-wire supply (not covered, see above).
4. Undo the 4 outside screws in the right wall from the right side. Hold the unit: after the last screw it is free. A standoff is held against turning by friction only. If one turns with its screw, check its plate screw on the bench.
5. Lift the unit out upward.
6. Bench: undo the 4 hub screws on side B and take the hub off the plate. Recommendation of the designer: fit 4 new standoffs at every hub exchange (the polyamide thread was warm under load), with 4 x ISO 10642 M3 x 6 from side A, 0.15 Nm. The standoffs go on the plate before the hub: their four heads lie under the hub back and must lie under the surface of side A.
7. Bench, before the hub goes onto the plate: check on the coated plate that the four countersunk heads of the standoff screws lie under the surface of side A (0.45 mm in the model). Check the new hub against the plate: hole pattern, thread and thread depth of the 4 holes in its back, port positions. Then the hub with its mounting back on side A, ports away from the plate, 4 x ISO 10642 M3 x 6 from side B, 0.4 Nm at most (HOLD).
8. Lower the unit into the rear module from above, standoffs to the right wall, notch over the M4 screw.
9. 4 x ISO 7380-2 M3 x 8 from outside through the right wall into the standoffs, 0.15 Nm and not more (see the table above).
10. Plug the hub cables into the ports recorded in step 3. The assembly guide (guide step 47) plans port 1 for the head camera and ports 2 and 3 for the wrist cameras. The chest camera plugs into the hub as well (wire list row U02) and its port is to confirm by the electrical lead; the assignment is open (open points register OP-95).
11. Lids on (section 0.6 item 2; front lid: section 20).

Checks after the refit: no printed part touches the hub or the plate; the air gap between the plate and the enclosure is at least 3 mm all round; the hub is free of the enclosure all round (acceptance test QA-M-47); the hub does not move; no cable is pinched under a lid. The 4 outside screws belong to the screws that are tightened once more after the first warm run (section 0.6 item 4). Release: section 0.1, further rule 2, because the front lid was opened.

Open on the parts (decision W1-24): maker, part number, temperature rating and tightening torque of the standoff; ISO 7380-2 M3 x 8 in black, to confirm at purchase; coating thickness in the countersinks of the plate against the real screw heads; a fallback hub with another hole pattern needs its own plate.

## 23. Rear panel off and on (mechanical part)

Isolation: OPEN (owner: electrical lead), see section 0.1. This section cannot be done on a robot before the electrical lead has issued the lead order at the key switch: treat the leads C02, C11, C13 and C99 as live, also with F0 out and -QS1 open (section 0.1, fact 3). WARNING: the charge inlet and breaker -Q17 can be live with key switch -QS1 off. Not covered: section 19, row 6.

What the model and the guide give:

1. The steel rear panel is held like the front panel (section 0.4.3), cross-head PH2: from below 3 x DIN 967 M4 x 12 at Z -90, 0 and 90 (X -378) and 2 x DIN 967 M4 x 14 with washer ISO 7093-1 - 4 at Z +/-180; from above 2 x DIN 967 M4 x 12 at Z +/-180 into the upper tabs of the rear corner supports. The screws at Z +/-205 belong to the side panels and stay shut. The 2 x DIN 967 M4 x 10 in the top shelf hold the printed insert in the panel and stay shut.
2. The key switch QS1 has no nut of its own: it is fixed to the steel panel with four screws (assembly guide, step 33; register entry OP-199). The insert of the rear panel carries the charge inlet Anderson SB50 (2 x ISO 4762 M3 x 16 into the inserts of its seat), the rear sensors and the plug J-RI.
3. Leads behind the panel: C02 (from F0, route 74 mm) and C03 (route 91 mm) on the terminals of QS1, C11 (route 15 mm) at the charge inlet, and the plug J-RI. C02, C03 and C11 are fixed links with lugs and have no service loop (decision W5-4). The panel cannot be moved away before these leads are unlanded behind it. J-RI is a plug.
4. Order that the model forces before these leads can be reached with F0 out: upper module off, cover off, F0 (section 16a steps 2 to 4), robot on beams, the 3 + 2 screws from below and the 2 from above, then the leads at QS1 and at the charge inlet. C02 and C11 are treated as live also with F0 out (section 0.1, fact 3).
5. Refit: leads as the electrical lead states, J-RI plugged, panel flush with both rear corner supports, the 2 screws from above and the 3 + 2 from below with thread locker to 2.0 Nm (assembly guide step 33, proposed value), label "Switch off before charging" readable.
6. With the rear panel off, each rear corner support is without its third foot screw and without its upper tab screw (section 0.4.3). The robot is not moved with the rear panel off until the mechanical design owner has decided it (open points register OP-143).

## 24. Regeneration resistor HS100 on bracket HSB-01 (mechanical part)

Isolation: OPEN (owner: electrical lead), see section 0.1.

Hold point, as in the assembly guide: guide step 27 fits the bracket HSB-01 only. The resistor HS100 is not fitted there. It is fitted when the electrical lead has named the heat sink compound and has released the resistor. The references of the release are check V-06c (validation plan of the electrical BOM 7.17-K v5.3) and test T-1, named in the validation plan of the electrical BOM 7.17-K v5.3 and defined in a file of the electrical lead that is not part of this package; the electrical lead confirms it (open points register OP-76). Until then the HS100 stays bagged and labelled with its 4 screws and 4 washers, and the bare seat stays covered and dry. Whether the resistor is mounted before the rear panel goes on with its leads unconnected and insulated, or after the release with the rear panel group off again, is the choice of the electrical lead (open point). The same hold point applies to an exchange: until the compound is named a resistor cannot be seated.

Not covered (section 19, row 10): compound type (on HOLD: do not use an unnamed compound), cleaner and film thickness, mounting torque, termination, route and length of the two leads (not in the cable list), the check of leads and driver setting afterwards, a rule for waiting until the resistor is cold.

Access: the four screws are reached from the rear only with the rear panel and its insert away (section 23). With the panel in place the insert stands 37.2 to 45.2 mm behind three of the heads and the steel panel 55.2 mm behind all four. With the panel away the path from the rear is free over 150 mm for a 2.5 mm hex key and a bit dia 8. The finned body of the resistor stands 17.4 mm behind the head face and 4.85 mm beside the screw axes, so a bit holder dia 11 touches it: use a bit with 18 mm or more of free length.

What the model and the guide give:

1. The HS100 (ARCOL HS100 5R0 F, 115 g by its data sheet) sits on the rear face of the bracket HSB-01 rev C in the right rear pocket, axis vertical, with 4 x ISO 7380-1 M4 x 12 (hex key 2.5 mm) and washers ISO 7089 - 4 from the rear into the M4 rivet nuts of the bracket at Y 138.5 and 173.5, Z 118 and 155.
2. The bracket stays in the robot. Its 3 x ISO 7380-1 M3 x 10 with washers ISO 7089 - 3 and lock nuts ISO 10511 M3 on the right rear support are not touched. Their heads are reached from the front with the right battery tray out, their nuts from the rear with the rear panel off.
3. Seat: bare rectangle 69 x 51, every edge +/-1, on the face with the four countersinks, centred on the four rivet nuts (decision W2-20). The four rivet nut heads lie inside it and stay bare.
4. Around the resistor in the model: rear panel insert 19.90 mm from the body, plug J-RI 14.0 mm below it, cable C29r 32.31 mm away.
5. Refit at the hold point: old compound off, compound of the named type on the seat, resistor flat on the bracket, 4 x ISO 7380-1 M4 x 12 with washers. Torque: open with the electrical lead (open points register OP-96; section 0.2). The thread engaged in the set rivet nut (7.5 mm in the nut body in the model) is to confirm on the first set nut by counting turns (open points register OP-46).

Check: the resistor lies flat on the bracket.

## 25. Main fuse F0 (access only)

Isolation: OPEN (owner: electrical lead), see section 0.1. This document gives no instruction to change the fuse. Not covered: how the battery side stud is made safe while the fuse is changed (the lead from the battery stays connected), the tightening value to use, the voltage check afterwards (section 19, row 11).

What the model, the guide, the BOM and the maker data give:

1. Access: upper module off (section 14), cover off (section 0.4.2). Existing condition since package rev 4.2 (section 0.1).
2. Fuse block: Blue Sea Systems 5007100 with insulating cover, on four M6 studs of PT-01 rev E, at X -314.0 to -136.2, Y 224.2 to 282.6, Z -92.4 to -41.6. The cover sheet of the robot lies 11.2 to 11.4 mm above its top.
3. Fuse: Blue Sea Systems 5112, Class T 110 A, 125 V DC (on HOLD in the electrical BOM: coordination with the BMS data).
4. Maker data of the fuse connection (drawing of the fuse block): the fuse sits on the terminal studs 1/4 in-20 under serrated flange nuts, 7/16 in socket, maximum torque 72 in-lb (8.13 Nm). The maker gives a maximum; the value to use is to confirm by the electrical lead. The tool room above the fuse nuts with the cover off was not measured.
5. After a fuse is in, the checklists "Before power" and "First power-on" of the assembly guide ask for: cover of the fuse holder on; battery voltage at the distribution block XD 24 to 29 V; powered work only after the tests of the electrical lead.
6. Consequence of the access as built (trade review electrical assembly, finding 12): F0 lies under the cover, and XD sits on rail R2 of the cartridge, whose terminals cannot be reached in the robot. Inserting F0 and reading the battery voltage at XD can therefore not be done on the closed robot. The assembly guide says the same in item 2 of its checklist "First power-on" and in a note of guide step 36 (open points register OP-90). The rule "F0 out during all work" and the wiring steps after the cover (guide steps 37 to 51, riser connection in guide step 50) cannot both hold. At which step F0 goes in, and where the first voltage is measured: OPEN (owner: electrical lead). This document writes no method.

## 26. Lift column, energy chain, cameras (order of strip only)

Isolation: OPEN (owner: electrical lead), see section 0.1. These are bench jobs on the upper module after section 14. No procedure is written. The list gives the order of strip that follows from the assembly guide in reverse, with the fasteners of the step tables. Not covered: section 19, rows 13 to 15.

Before an arm is moved for this work: A post that was fitted by issue 6 of the assembly guide with ISO 10642 M8 x 30 at 17 Nm is used as it is. A post that was fitted by issue 5 or an earlier issue of the assembly guide is reported to the design team first. It stays in place, and no arm is moved. A loose post made from the files of issue 5 is used only after the hand test of its thread length of 22 mm. OP-509 is decided before an arm is moved: in the model, at joint 2 = -10 degrees, each arm touches the fixed profile of the lift column at joint 1 from -45 to -10 degrees, and at joint 2 = 190 degrees at joint 1 from 135 to 170 degrees.

Lift column (DOLD Hexalift BS-HM240G350530-OFF24), assembly guide steps 49 to 37 in reverse:

1. Lift-top enclosure: lids, hub, screen supply and all cables out (sections 20 to 22). Chest cover UPR-F01 (4 x ISO 10642 M6 x 20), arms (4 x ISO 4762 M6 x 12 per arm base), screen pocket (4 x ISO 10642 M6 x 30), post ducts and cameras (guide step 45).
2. Energy chain and bracket MEC-013 (below).
3. Modules and duct off the adapter plate: 3 joint screws and 2 collar screws ISO 4762 M3 x 10, 4 x ISO 4762 M4 x 16 and 2 x ISO 4762 M5 x 12 into MEC-004 (guide step 42).
4. Arm post MEC-003, lower joint: 4 x ISO 10642 M8 x 30, property class 10.9, from below through the adapter plate into the lower end of the arm post. At each refit of the post: new screws. Hand check of the tapped holes: Before the plate is fitted: run one screw M8 x 30 by hand into each of the four tapped holes of the lower post end. It must enter 22 mm: not more than 7.5 mm from the end face of the post to the top of the screw head. A hole that stops the screw earlier is not used; report it. Thread locker LOXEAL 55-03 (medium strength thread locker), lower end: in each of the four tapped holes of the post and as a thin film on the cone of each screw head; thread, cone and countersink clean and dry. Tightening: 17 Nm with a torque wrench of +/- 5 percent or better, crosswise in two steps (about 9 Nm, then 17 Nm), and 17 Nm once more on each screw after 2 to 5 minutes. No arm is fitted again and no weight is put on the arms before the record of the first-build check of the arm post is signed as passed: record X16 (lines X16-1 to X16-11), bench gates section 12.2. Adapter plate MEC-004 rev L: 6 x DIN 7500 form M M8 x 35 from above into the moving profile (guide step 40), tightening torque to confirm by DOLD; a plate at rev K that comes off was held by 4 x DIN 7500 M8 x 30: it is reworked to rev L before it goes back (two holes drilled and countersunk on a machine, set up from datums A, B and C of the drawing, never over the open profile of the lift) and is never fitted again with four screws. These screws lie under the floor of the lift-top enclosure: the arms come off first (item 1), then the enclosure (item 3) and then the plate.
5. Lift boxes: lids with 4 x ISO 10642 M3 x 8 each, boxes with 2 x ISO 4762 M6 x 12 each (guide step 39).
6. Base plate MEC-019: 4 x DIN 7500 M8 x 35 into the fixed profile (guide step 37).

Energy chain (igus 1500.068.075.0, 24 links), guide step 43: bracket MEC-013 on the fixed profile with 3 x ISO 4762 M6 x 20 into T-slot nuts; each chain end link with 2 x ISO 10642 M6 x 20 and nuts ISO 4032 M6 in the bracket pocket (fixed end on MEC-013, moving end on UPR-J02). C07, C09 and C19 lie loose in the chain (guide step 47). How they are separated in the chain, and the strain relief at both chain ends (part and place), are open with the electrical lead (open points register OP-86): no strain relief part is in the mechanical BOM. Whether the cables can be laid out of the chain without unlanding them is not stated. Check after the work (guide steps 43, 47): the chain rolls over the full 350 mm stroke without touching the lift boxes or the enclosure; bend radius in the chain 10 x OD or more.

Cameras, guide step 45: yoke ARM-011-1 on the post top with 4 x ISO 10642 M8 x 25; cradle ARM-011-2 in the yoke with 2 x ISO 10642 M5 x 16 and the star knob M5 x 20; rear frame ARM-011-3 clipped in; camera housing ARM-012-1 on the post front with 4 x ISO 10642 M6 x 16 into T-slot nuts; gate ARM-012-2. The cables run down the post duct, which is clamped by the screen pocket screws, into the front module (guide steps 46, 47). The route of the chest camera and light cables into the front module is open (open points register OP-43).

The torque values of these steps for heads and nuts on printed parts are marked "carried over from rev 4.3, under review" in the guide (decision C32). This document repeats none of them. Until OP-79 is decided each of these rows is a hold point for the table value (decision C45; section 0.2): the screw or nut is run down to the seat, the table torque is not applied, no paint mark is set, and the joint is entered in the build record.

## History (superseded, for reference only)
- Withdrawn in package rev 4.1: the configurations A2 and B2 with two DDR-480B-24 arm supplies, together with the carriers CAR-02 and CAR-03, the rail stubs, the keepers DDR-K01, the straps STR-01 and STR-03 and the tray RSD-T01, because the supply may only stand upright on a rail and the bay is too low for that.
