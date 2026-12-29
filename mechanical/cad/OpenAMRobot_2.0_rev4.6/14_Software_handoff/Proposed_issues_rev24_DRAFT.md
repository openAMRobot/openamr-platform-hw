# OpenAMRobot 2.0 hardware rev24: proposed software issues (DRAFT, not opened)

Source: platform software impact review of 15 Dec 2026 (Software_impact_review_rev24.md in this folder). None of these issues has been opened. Opening them and assigning owners is for the design owner. Changes to frames, topics, parameters or launch arguments go through a contract change request first. Frame values come from Frames_rev24.yaml in this folder: design data from CAD, not measured.

> State in package rev 4.6 issue 7 (28 December 2026): wireless charging was removed and charging is manual only; the host link from the computer to the base controller is Ethernet, cable C106 in A1 (in B1 the landing port on the Thor is to confirm by the electrical lead). OP-509 is decided before an arm is moved: in the model, at joint 2 = -10 degrees, each arm touches the fixed profile of the lift column at joint 1 from -45 to -10 degrees, and at joint 2 = 190 degrees at joint 1 from 135 to 170 degrees. Compute wording: Jetson Orin on the J401 carrier (Seeed reComputer Robotics J4011 in the model; D-01 named the Orin NX 8 GB); module and carrier SKU to be confirmed. Rows 20 and 21 and their proposed issues were reworded for this state. The software items that issue 7 causes are listed in the release notes of the package (00_Start_here, section of issue 7, "software items"); one of them is a repository item to remove: the data sheet folder of the removed wireless charger in openamr-platform-hw. No repository was edited by the design team.



1. **description: imu_link height and position for hardware rev24**
   Deck content is 25 mm lower; `sensors.xacro:90`, `robot.sdf:691` and `sensor_frames.yaml:26` still carry the rev23 z 0.1252, and x, y disagree with the CAD board position since rev23. Take the chip centre from the released rev24 frames file, update the three files and the frame test. owner: to be assigned by the design owner

2. **Contract change request: FRAMES-REP105 imu_link pose (rev23 and rev24)**
   The register states imu_link (0.0544, 0, 0.1210); the description moved to 0.1252 for rev23 and moves again for rev24. One request that brings the entry, its history and the consumers to the rev24 value. owner: to be assigned by the design owner

3. **description: compute box of the A1 configuration under the bridge (rev24)**
   `compute.xacro:74` to `79` places `compute_j401_link` on the deck with its top above the scan plane; rev24 puts the reComputer on a carrier under the bridge. Replace the box from the released rev24 frames file and update `test_rev23_frames.py`. owner: to be assigned by the design owner

4. **description: Thor reserved option links for rev24 (B1)**
   `compute.xacro:81` to `91` models the Thor, the converter and lower panel of rev23; rev24 replaces the panel by one carrier CAR-01 and bolts the Thor supply RSD-300B-24 to the deck. Decide which Thor (B1) bodies the description keeps and update links, README and test. owner: to be assigned by the design owner

5. **description and launch: map the two rev24 configurations A1 and B1**
   The only selector is the xacro arg `compute_variant` A or B and no launch file passes it. rev24 has two configurations, so A is A1 and B is B1; no arm supply body exists. Decide whether a launch argument is exposed and whether the values are renamed; open a contract change request if a launch argument or configuration ID is added or renamed. owner: to be assigned by the design owner

6. **nav2: re-measure the simulated LiDAR body mask on the rev24 model**
   `scan_body_filter_sim.yaml:65` was widened to -40 deg for the rev23 compute box, and `test_scan_body_filter_sim_config.py:129` pins that band. After the rev24 description lands, record raw /scan, set the sectors from the measurement and replace the pinned band. owner: to be assigned by the design owner

7. **perception: real LiDAR body mask for rev24, measure on the first unit**
   `scan_body_filter_real.yaml:37` carries a CAD-derived sector for a compute box that rev24 moves away, and the file was never measured with the S3. The rev24 model shows connector plugs and harness near the scan plane on the other side; measure on the first unit before navigation and record the scan. owner: to be assigned by the design owner

8. **bringup: real path loads the URDF instead of Gate A static transforms**
   `real_bringup.launch.py:92` to `96` publishes Gate A values for lidar_link and imu_link and starts no robot_state_publisher, so no 2.0 frame value reaches a real robot. Start robot_state_publisher with the description on the 2.0 profile and keep the Gate A transforms selectable. owner: to be assigned by the design owner

9. **drivers: micro-ROS agent over Ethernet for the NUCLEO-H723ZG**
   `drivers.launch.py:87` to `90` starts the agent in serial mode for the Teensy only; 2.0 uses Ethernet between the Jetson and the STM32. Add the UDP agent path for the 2.0 profile through a contract change request for the new launch argument. owner: to be assigned by the design owner

10. **drivers: RPLIDAR S3 port, stable device name and default model on the rev24 unit**
    `drivers.launch.py:27` to `28` defaults to the old unit's CP2102 by-id path and `lidar_model` defaults to a1. Record the by-id name of the S3 USB-UART adapter on the Jetson, add a udev rule or document the path, and flip the default when the S3 is mounted. owner: to be assigned by the design owner

11. **description: regenerate the mass export for rev24**
    `roadmap_mass_export.yaml` still counts two USB-CAN adapters and the USB hub on base_link and holds the old compute and IMU positions. Regenerate the pinned export from the docs repository for rev24; do not edit it by hand. owner: to be assigned by the design owner

12. **description: base meshes and mesh map from the rev24 STEP**
    `base_equipment.stl` and `tools/cad/base_mesh_map.yaml` still describe the CAD v0.2 layout (Jetson and NUCLEO positions, LiDAR support and spacer, scan plane 222.0). Regenerate from the rev24 full assembly and update PROVENANCE.yaml. owner: to be assigned by the design owner

13. **docs: rev24 layout in the TF, bring-up and SIL pages**
    Several pages state rev23 heights, the deck-mounted Orin or arm buses through USB adapters (list in the impact review, rows 15, 18, 19). Update them in the PR that changes the frames, with STATE.md and CHANGELOG. owner: to be assigned by the design owner

14. **Contract change request: COMPUTE entry for the reComputer Robotics J4011**
    The register names the Orin NX 8 GB on another carrier and flags the J401 carrier and the memory size; the description files say J401. Wording of the package: Jetson Orin on the J401 carrier (Seeed reComputer Robotics J4011 in the model; D-01 named the Orin NX 8 GB); module and carrier SKU to be confirmed. Settle the name and the memory size in the register, then align the files. owner: to be assigned by the design owner

15. **Contract change request: CHARGING entry for the 27.6 V charge limit**
    The register states 28.4 V, and the readme in the data sheet folder of the removed wireless charger (openamr-platform-hw, line 3) stated 28.4 V before openamr-platform-hw#56; rev24 sets the charge limit to 27.6 V, and charging is manual only since package rev 4.6 issue 7. The folder is a repository item to remove; the register entry is to be rewritten. Decision by the electrical lead; no software value in platform-sw or platform-hw depends on it. owner: to be assigned by the design owner

16. **Contract change request: NAV-LIDAR entry for the rev24 mount and body filter**
    The register states the MMP.07 bracket, 222.05 mm, lidar_link z 0.124 and an unchanged real body filter; the description is at 222.75 mm and 0.1247 since rev23 and rev24 adds the standoff mount. Update the entry together with issue 7. owner: to be assigned by the design owner

17. **platform-hw: publish the rev24 release folder with a frames file**
    The hardware repository ends at rev23; the description needs a citable rev24 source for the IMU chip centre, the compute box per configuration and the bodies near the scan plane. Add the rev24 folder and update `electrical/sensors/lidar.md`, `imu.md` and `mechanical-bom.md`. owner: to be assigned by the design owner

## History (superseded, for reference only)
- Update of 16 Dec 2026 for package rev 4.1: two hardware configurations, A1 and B1. Withdrawn in package rev 4.1: the configurations A2 and B2 with two DDR-480B-24 arm supplies, because that supply may only stand upright on a rail and the bay under the bridge is too low. Issues 4 and 5 are changed. Frames_rev24.yaml is regenerated separately for the two configurations.
