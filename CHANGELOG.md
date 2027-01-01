# Changelog

All notable changes to this repository are documented here. Dates are ISO-8601.

## [Unreleased]

### Added
- `mechanical/cad/OpenAMRobot_2.0_rev4.6/`: hardware release of OpenAMRobot 2.0, rev 4.6 issue 8
  (model revision rev24, package of 30 Dec 2026): interim release, PRELIMINARY, not for build. Full assembly
  STEP of configurations A1 and B1, STEP per made part, drawings and DXF, print files (STL, 3MF), plates set,
  BOM (no prices; xlsx, csv), fastener list, PRELIMINARY harness cable and route lists, assembly and
  printing guides, commissioning, battery specification, measurement sheets, fit check, rear cable passage
  check, change lists and electrical drafts. Start with `RELEASE.md` in that folder: its section "Read this
  first" holds six warnings for anyone who works with a robot, also one built from issue 7. The state of every
  file is in its `INDEX.csv`. CAD and documents only: nothing was built, measured or powered by the design team.
- Hardware rev 4.6 by issue, from the change lists of the package:
  - Issue 8 (30 Dec 2026, interim release, PRELIMINARY, not for build): corrections of issue 7 and owner
    rulings of 29 and 30 Dec 2026. Wheel load 120 kg per pair of motor wheels, confirmed in writing by the maker
    ZLTECH; payload limits A1 8.2 kg, B1 5.8 kg, B1 with the Thor option kit 4.3 kg, to be confirmed by weighing;
    no weight is added before the electrical lead confirms the rating (OP-217). HOLD: drive bridge ZB-01 (six
    holes of rev K do not fit; outline drawing V4.2 of the motor driver awaited), lift plug pins 1 and 8 (not
    certain to be the motor contacts; no voltage on the plug before the electrical lead has measured and named
    them), SB50 plug colours, PT-01, Thor option kit. Arms: no holding brakes; arms stay supported and without
    power until the joint limits are confirmed and set. Breaker -Q20 is 5SY4110-7 (10 A) with cable C16 of
    2 x 0.75 mm2; new cable C99 from fuse F0 to breaker -Q17 (live with -QS1 open); new cable C114; distribution
    block -X1 WPD 230 on a 152 mm rail; chassis fan and cable C33 removed; BASE-01 cut-outs are air vents. USB hub
    EXSYS EX-1274HMV on the rear box UPR-J01-R rev B (PRELIMINARY); hub plate HSP-01 leaves the assembly. Lift
    box B for the DFR0060 (MEC-024-B rev T, MEC-024-C rev B), QB-01 rev C, new LFS-04 and LFS-05, all
    PRELIMINARY. Compute Seeed reComputer Robotics J4011 with Orin NX 8 GB. 31 of 72 purchased parts drawn in
    detail from maker data. The safety path is unchanged; three approved changes are applied by the electrical
    lead. `12_Electrical_drafts/Electronics_and_wiring/` is kept as the record of issue 7. Sheet metal request
    issue 18 (ZB-01 and HSP-01 not in it).
  - Issue 7 (28 Dec 2026, interim release, PRELIMINARY, not for build): owner rulings of 27 and 28 Dec 2026.
    MEC-004 rev L (six screws M8 x 35 into the lift top; a made rev K plate is reworked by two holes). The
    plate is released. Its joint to the lift is not confirmed until the maker of the lift has answered six
    questions (OP-503 to OP-508). ELP-R rev 10 and MEC-024-A rev T carry the places of the CAN board carrier
    CBC-01 rev A (new, PRELIMINARY: not printed before the delivered CAN board is measured and the files are
    confirmed, OP-502); a part printed from the files of an earlier revision is not used, it is printed again.
    CAN boards KAmod CAN TJA1051. Host link Ethernet (cable C106 in A1); leads C25, C27 and C49 removed.
    Charging is manual only through the SB50 inlet; wireless charging was removed; base sheet BASE-01 rev R13
    unchanged. Cut lengths PRELIMINARY. Payload limits: A1 8.2 kg, B1 6.2 kg, B1 with the Thor option kit 4.6
    kg, to be confirmed by weighing; computed with 120 kg per pair of motor wheels, a statement of the owner
    (OP-217, open). The Thor option kit stays on HOLD: the right arm touches its rear panel (OP-497), the
    antenna lead has no route and no lead that fits, the kit cables do not fit the shared trunk, lane and
    riser, so the kit cannot be built as modelled, and the drawing of ABB-01 was not checked by a second
    person. Each arm touches the lift column in the model at two end positions of joint 2: the robotics
    engineer decides before an arm is moved (OP-509). Sheet metal request issue 17 carries the drawings, DXF
    and STEP files of issue 16 unchanged.
  - Issue 6 (26 Dec 2026, interim): electrical design frozen at the state of issue 5. MEC-003 rev D arm
    post: hold lifted by calculation, physical validation on the first build still open. ELP-R rev 9:
    four M3 holes 3.4 to 3.8 mm, two M4 holes 4.6 to 5.6 mm. Harness routes changed, service loop of
    cable C07 40 mm instead of 50 mm. Thor option kit renamed, stays on HOLD. Sheet metal request issue 16
    is an unchanged carry of issue 15.
  - Issue 5 (25 Dec 2026): rear cable passage and harness. Electrical inputs of the electrical lead of
    24 Dec 2026 (lift controller NUCLEO-G491RE, contactors K1 and K2, contact fuse of the safety relay,
    BMS settings). Safety review by an AI role that wrote none of the work. Thor option kit added as an option.
  - Issue 4 (24 Dec 2026): decisions of the design owner of 23 and 24 Dec 2026, values of the motor wheel
    pair, fit check of the whole assembly, mass and centre of gravity, new documents.
  - Issue 3 (22 Dec 2026): decisions of the design owner of 21 and 22 Dec 2026, first issue sent with the
    sheet metal request (issue 13), parts put on hold until delivered items are measured.

### Removed
- `mechanical/cad/OpenAMRobot_2.0_rev23/` (package rev 3.0 issue 2, 14 Dec 2026): superseded by rev 4.6.
  The files stay in the git history.

### Changed
- Charging pages follow the owner ruling of 27 Dec 2026: OpenAMRobot 2.0 is charged manually only and wireless
  charging was removed (`product-architecture.md`, `datasheets/README.md`, `datasheets/TZBot/charger/readme.md`,
  picture text in `README.md`).
- BOM Issue 7.14 replaces Issue 7.7 as the cited BOM in the near-field, IMU, product-architecture
  and mechanical BOM pages. The 2.0 IMU board is the TDK EV_ICM-42688-P (was MIKROE-4237).
  `manufacturing/bom/README.md` states the component availability rule (P-03 rev20.2 item 26).
- CAD Rev B for the OpenAMRobot 2.0 sensor set (P-03 rev19.0 item 19); the previous CAD is kept
  in release v0.0.1.
  - Front and back panels (`MMP.00.00.00.001`, `MMP.00.00.00.002`): MB7060 holes at the panel
    edges (y ±130 mm, 91.4 mm above the floor), TF-Luna openings on the centreline (front and a
    new rear opening). Front panel: Gemini 336L opening 126 x 36 mm with four ⌀5.6 holes for M4
    inserts. The ⌀22.5 E-stop and push-button holes are kept.
  - New STEP and DXF for both panels; the native SLDPRT and SLDDRW files are removed for now.
    The PDF drawings are still Rev A.
- Full assembly: 4 x MB7060, 2 x TF-Luna, Gemini 336L 10° up on the camera mount, RPLIDAR S3 on
  the 17.5 mm spacer, electronics bracket with the Jetson, STM32 and IMU, ZLAC8015D motor driver
  and the battery cells. Stored as `MMP.00.00.00.000_full_assembly.STEP.zip` (139 MB STEP, 25 MB
  zip), because GitHub rejects files over 100 MB.
- LiDAR stack: MMP.07 bracket + 17.5 mm printed spacer MMP.07.00.00.002, no standoffs. The S3
  beam is 174.0 + 17.5 + 30.55 = 222.05 mm above the floor (was a 7.1 mm plate on the 10 mm
  standoffs, BOM Issue 7.7 MEC-008).

### Added
- 3D-printed parts (PETG, STEP and STL): MMP.01.00.00.003 Camera mount (10°),
  MMP.00.00.00.005 TF-Luna mount (x2), MMP.00.00.00.006 Ultrasonic mount (x4),
  MMP.07.00.00.002 LiDAR mount spacer (17.5 mm), MMP.02.00.00.002 Motor driver mount.
  Listed in `manufacturing/bom/mechanical-bom.md`.
- MMP.04.00.00.002 Electronics bracket (2 mm sheet, under and in front of the center bracket;
  carries the Jetson and the IMU) and MMP.04.00.00.003 STM32 Click mount plate (6 mm), STEP.
  IMU ICM-42688-P on the centreline, 54.4 mm in front of the drive axle, 177 mm above the base
  plate.
- Real-robot audit findings integrated into the hardware docs: Pi 5 thermal throttling
  (no cooler, 83 °C) + 5 V/5 A bring-up brown-out; ZBLD motor-driver LED fault-code reference;
  encoder velocity-error profile; measured velocity floors; DC power wire colours; battery
  voltage thresholds.
- `LICENSE` (MIT for docs, (c) 2026 OpenAMRobot), `NOTICE.md`, `AUTHORS.md`, `SECURITY.md`,
  `CONTRIBUTING.md` (were empty).

### Fixed
- Drivetrain dimensions in the BOM: corrected the wheel size to the firmware-measured
  ⌀ 0.2 m / track 0.46 m and removed an incorrect "measured 0.046533 m radius" that was a
  CAD-export artifact (axle height), with a note flagging the matching sim (`robot.sdf`) bug.

### To do before release
- CAD Rev B open items:
  - Base plate: to be discussed (motor driver holes and further changes).
  - Electronics bracket MMP.04.00.00.002 needs approval.
  - Motors will change when the new motor CAD arrives.
  - Many mounting fasteners are missing (heat-set inserts, spacers, screws); they will be added
    after the SW (robot model) update, with exact lengths in the drawings and
    `manufacturing/bom/mechanical-bom.md`.
  - MB7060 holes are ⌀29.46; P-03 rev19.0 item 19 asks for ⌀27.5 (3/4 in NPS lock nut).
  - TF-Luna openings are 30 x 23 mm; P-03 rev19.0 item 19 asks for ⌀22 holes. The TF-Luna mount
    face is 10°; the screening value is 20° down.
  - Camera opening centre is 144.3 mm above the floor and 0.37 mm off the centreline; the
    decision is 142.5 mm on the centreline. The camera mount part still has ⌀4.7 holes.
  - Electronics bracket bend radius is R2.0; the repository rule for 2 mm sheet is R2.4 (K 0.47).
    Flat-pattern DXFs are missing (the panel DXFs are face outlines, none yet for the
    electronics bracket); they will follow after the SW push.
  - Battery pack (8 cells) is placed only and not fixed; the fixing waits for the BMS CAD.
    Base plate holes for the motor driver are not all added yet.
  - Panel PDF drawings are still Rev A.
- Populate or clearly scope the empty `mechanical/`, CAD, and PCB directories.
- Physically verify the track (tape measure) to reconcile firmware 0.46 m vs CAD 0.4075 m.
