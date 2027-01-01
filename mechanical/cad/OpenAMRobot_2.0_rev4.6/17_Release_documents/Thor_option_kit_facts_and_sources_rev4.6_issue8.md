# Thor option kit (rear I/O and Wi-Fi) for the Jetson AGX Thor build: facts and sources

OpenAMRobot 2.0, package rev 4.6 issue 8. Paper of the design team, written by its senior electronics engineer. State of the paper: release date 2026-12-30.

Status: PROPOSAL ON HOLD. The kit is an option on top of the Jetson AGX Thor build (configuration B1). It is not part of the two configurations of the package, and no part of it is released for purchase or for making. Digital review only: nothing was built, measured or powered by the design team, and no link was tested.

Why the kit stays on HOLD (section 8.1): in the model the right arm touches the rear panel RIO-01 (open points register OP-497); the antenna coax has no route and no lead that fits; the sections that the kit cables share with the signal cables are over-full with the assumed cable diameters; the drawing of the antenna bracket ABB-01 was not checked by a second person.

Payload limit of the two arms together with the kit fitted: 4.3 kg (4.6 kg in issue 7), to be confirmed by weighing the built robot with the kit fitted (section 8.3).

Read by one engineer only: every fact that this paper cites from a maker document, a standards page or a supplier page (sections 1, 3.3, 4 and 7) was opened and read by one engineer of the design team, the senior electronics engineer, on 25 and 26 Dec 2026; the three data sheets of row A1 of section 4.3 that are dated 2021 and 2022 were read by the procurement manager of the design team on 28 Dec 2026; the papers of the hub and of its lead C40 (section 7) were read by the senior electronics engineer for issue 8. No second reader of the design team compared these facts with the documents. The route lengths are figures of the cable route list of the harness (PRELIMINARY), written by the cable harness engineer; the distances to the arms and the contact with the panel stand in the arm motion record of the mechanical engineer (file Thor_option_kit_arm_motion_check.md of this folder) and are not printed here; the masses and the payload limit are figures of the structural engineer.

The standard build with the J4011 is not changed by this kit: no part of the standard build gets a hole, a cut-out or a cable for it.

From package rev 4.6 issue 7 on the line ids, the field id and the decision code of the kit are Thor kit codes (TK-...); the change list of issue 7 holds the table of old and new codes.

In this paper: the maker documents of the computer by title, number, version and address as they were opened; its ports and slots; what the documents do not state; the contradiction between two of the documents; the ports the robot system uses; the free ports; the links of the kit with their limits; the purchased parts with their documents and supplier links; the open points; the route lengths; the USB length limits from papers of the USB Implementers Forum and, as a proposal for the electrical lead only, one example of an active extension (section 7; no active USB extension is a part of issue 8); the state of the kit with the reasons of the HOLD, the antenna bracket, the masses, the payload limit and the cables (section 8). Not in this paper: the drawing of the rear panel and the parts list of the kit (files Thor_option_kit_rear_panel_drawing.pdf and Thor_option_kit_rear_panel_parts_list.csv of this folder), and prices.

## 1. Facts of the developer kit

### 1.1 Documents opened (NVIDIA only)

| Id | Document | URL | Opened as |
|---|---|---|---|
| D1 | Jetson AGX Thor Developer Kit User Guide, page "Hardware Layout" | https://docs.nvidia.com/jetson/agx-thor-devkit/user-guide/latest/hardware_layout.html | web page |
| D2 | Same guide, page "Quick Start Guide" | https://docs.nvidia.com/jetson/agx-thor-devkit/user-guide/latest/quick_start.html | web page |
| D3 | NVIDIA product page of the Jetson Thor series, table "Specifications: NVIDIA Jetson Thor Series", column "Jetson AGX Thor Developer Kit" | https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/ | web page |
| D4 | NVIDIA Jetson Thor Module Carrier Board Product Specification, SP-12533-001_v1.2, November 2025, 38 pages (the carrier board of the developer kit; D1 takes its board pictures from it) | https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/thor/docs/jetson-thor-developer-kit-carrier-board-specification.pdf | PDF, text read page by page |
| D5 | NVIDIA Jetson Thor Series Supported Components List, DA-12429-001_V1.5, July 2026 | https://developer.nvidia.com/downloads/jetson/thor/docs/jetson-thor-series-scl-da.pdf | PDF, text read |
| D6 | Same guide, page "Supported Hardware" (one sentence, points to D5) | https://docs.nvidia.com/jetson/agx-thor-devkit/user-guide/latest/supported_hardware.html | web page |

The list of NVIDIA documents with their versions was read from the Jetson Download Center feed https://developer.nvidia.com/embedded/downloads.json. Page numbers of D4 below are the printed page numbers of the document.

### 1.2 External ports and slots

| Port | Reference | Count | Type, speed and function as stated | Place |
|---|---|---|---|---|
| USB Type-A | J69, stacked dual connector | 2 | Host mode, USB 3.2 Gen 2x1 (10 Gbit/s) and USB 2.0. Both ports come from one hub: the bandwidth is shared between the two ports, and VBUS is 2 A shared between the two ports | D4 section 1.2 (page 2), section 2.1 (page 7), table 2-3 (page 10); D1 "IO Side Layout" item 1 |
| USB Type-C | J81 | 1 | USB 3.2 Gen 1x1 (5 Gbit/s), USB 2.0 "and DP". Host mode, device mode and recovery mode. Power input of the kit (USB PD sink, 140 W in D1). VBUS up to 5 A | D4 section 2.1 (page 7), table 2-1 (page 8), section 1.2 (page 3); D1 item 5a |
| USB Type-C | J82 | 1 | As J81 without recovery mode. Only one of the two USB-C connectors can be in device mode at a time. Power input of the kit as J81 | D4 section 2.1 (page 7), table 2-2 (page 9); D1 item 5b |
| USB Type-C, debug | J90 | 1 | Debug only. USB 2.0 from a debug microcontroller (UART3 debug and UART2). The SuperSpeed pins are not connected. Behind the lid cover | D4 section 2.1.3 and table 2-4 (page 11), figure 1-2 (page 5); D1 item 8 |
| RJ45 | J85 | 1 | 5 Gigabit Ethernet with built-in magnetics; data rates 1 Gbit/s, 2.5 Gbit/s and 5 Gbit/s | D4 section 2.2 (page 12); D1 item 2 |
| QSFP28 | J105 | 1 | 4 x 25 Gbit/s | D4 section 1.2 (page 2), section 2.4 (page 15); D1 item 6; D3 row "Networking" |
| DisplayPort output | J104, stacked with HDMI | 1 | Standard DisplayPort connector. Version: "1x DisplayPort 1.4a" in D3; D4 states no version. D3 gives "VESA DisplayPort 1.4a, HBR3, MST" for the module | D4 section 2.3.1 (page 13); D1 item 3; D3 row "Display" |
| HDMI output | J104 | 1 | Standard HDMI connector. Version: see contradiction C1 | D4 section 2.3.2 (page 14), section 1.2 (page 2); D1 item 4; D3 row "Display" |
| M.2 Key M | J103 | 1 | PCIe x4 for NVMe. A 1 TB NVMe SSD is fitted from the factory | D4 figure 1-3 (page 6), section 2.6 (page 19); D1 "Carrier Board Layout" |
| M.2 Key E | J505 | 1 | For WLAN and Bluetooth: PCIe x1, USB 2.0, UART, I2S (I2C and PCIe wake are disconnected by unfitted resistors). The legend of figure 1-3 reads "WiFi/BT module is preinstalled" | D4 figure 1-3 (page 6), section 2.5 and table 2-9 (pages 16 to 18); D3 row "Other I/O" |
| Power input, Micro-Fit 3.0, 2 x 2 | J83 | 1 | 9 V to 28 V DC, alternative to the USB-C supply (up to 8 A in D1). If two supplies are connected, the first one connected feeds the kit | D4 section 1.2 (page 3), section 3.4 (page 26); D1 item 7 |
| CAN header, 2 x 13 pins, 1.27 mm | J47 | 1 | CAN 0 and CAN 1 through a transceiver | D4 section 3.2, table 3-1 (page 24) |
| Automation header, 2 x 6 pins, 2.54 mm | J42 | 1 | Force recovery, reset, power button, auto power-on, sleep, overcurrent, wake on LAN | D4 section 3.3, table 3-2 (page 25) |

Wi-Fi card: D4 states that a Wi-Fi and Bluetooth module is preinstalled in J505 and names no maker or part number. D5, table 1, category "Network", lists one such module as a qualified component: AW-XB560NF-NV, "802.11a/b/g/n/ac/ax Wireless LAN 2T2R and Bluetooth 5.3 Combo Module (M.2 2230)". D5 does not say in words that this is the module fitted in the kit. 2T2R means two antenna chains.

Box contents (D2, section "Unboxing"): the kit, AC power cable or cables, 1 x USB-C to USB-A cable, 1 x DC power supply with USB-C plug.

### 1.3 Not stated in the official documents opened (D1 to D6)

- The antennas of the kit: number, type, place and the connector between antenna and card. The word "antenna" does not occur in D1 to D5.
- The part number of the Wi-Fi card that is fitted (see 1.2), its antenna connector type and whether it works in the 6 GHz band.
- "DisplayPort alternate mode" in these words. D4 section 2.1 says that both USB-C connectors support "DP"; tables 2-1 and 2-2 list the SBU pins as unused and note 3 of figure 1-1 refers to the software release documentation for the supported capabilities. Whether a display works on a USB-C port is therefore not shown.
- The DisplayPort version in D4 (only D3 gives 1.4a).
- A UART port for the user other than the debug port J90 and the M.2 Key E slot.
- Not opened: the Jetson Thor design guide, the data sheet of the module, the regulatory documents of the kit (a zip file) and the 3D model of the kit.

### 1.4 Contradiction between two NVIDIA documents

- C1. HDMI version: D4 section 1.2 says "HDMI 2.1 output connector"; D3 says "1x HDMI 2.0b" for the developer kit. Not resolved here. The kit does not use the HDMI output.

## 2. Ports used by the robot system

### 2.1 Which configuration is the Thor build

In the project data the Thor build is configuration B1, "B1 Thor Base (reserved option, not bought)": the bill of materials of the design team carries the developer kit as NVIDIA 945-14070-0085-000 with its supply Mean Well RSD-300B-24, and the harness source has a branch for B1. The kit of this paper is an option on top of configuration B1 and is not part of the configurations A1 and B1 of the package (decision of the system architect of 25 Dec 2026; question Q1 in section 5).

### 2.2 Connections of the computer in configuration B1

Sources (project records of the design team): S1 = cable list of the project (whole list, file line in brackets); S2 = built cable table of configuration B1 of 24 Dec 2026 (47 rows); S3 = harness source of configuration B1 (line numbers of 25 Dec 2026); S4 = wire list of configuration B1 of issue 8 (30 Dec 2026).

| Cable | Duty | End at the computer in the project data | Source |
|---|---|---|---|
| C44 (with C43) | Supply from the converter RSD-300B-24 | Power input Micro-Fit (J83). The USB-C ports do not feed the kit in the robot | S1 row C44, configuration B1; S2 rows C43, C44; S3 line 89; S4 rows C43, C44 |
| C26 | Base camera, USB 3 | "USB front" in S1 and S4 (port name of the J4011); "Jetson AGX Thor USB-A J69" in S3 since ruling R7 of the harness source of 25 Dec 2026 | S1 (line 25); S2 row C26; S3; S4 row C26 |
| C40 | USB hub uplink, USB 3, through the cable chain: one cable without a coupler (owner decision of 27 Dec 2026): Newnex U4SRC01C01-030, USB-C to USB-C, 3 m, to the USB-C input of the hub EXSYS EX-1274HMV (electrical lead, 29 Dec 2026) | "USB rear" in S1 and S4; "Jetson AGX Thor USB-C J82" in S3 since the same ruling, with a USB-C plug at the computer | S1 (line 36); S2 row C40; S3; S4 row C40 |
| C42 | LiDAR adapter, USB 2 | "USB front" in S1 and S4; "Jetson AGX Thor USB-A J69" in S3 since the same ruling | S1 (line 38); S2 row C42; S3; S4 row C42 |
| C27 | Head camera, USB 3 | None: removed in issue 7, the camera plugs into the USB hub (owner decision of 27 Dec 2026). Issue 6: dashed in schematic v2, no body, on hold | S1 (line 26); no row in S2 and S4 |
| C49 | Chest camera, USB 3 | None: removed in issue 7, the camera plugs into the USB hub (owner decision of 27 Dec 2026). Issue 6: not in schematic v2, "not for build" | S1 (line 43); no row in S2 and S4 |
| host link | Robot link to the controller NUCLEO-H723ZG | Ethernet from issue 7 on (owner decision of 27 Dec 2026); the serial lead of issue 6 is removed from both configurations. Configuration B1 has no row for the host link in the cable list: host link Ethernet; landing port on the Thor: to confirm by the electrical lead (open points register OP-501). The harness source keeps the RJ45 J85 for link E1 of this kit since 25 Dec 2026 | owner decision of 27 Dec 2026; S3; S4 |
| C45, C46 | CAN to the arms | "Jetson AGX Thor CAN header", pins open (J47 carries CAN 0 and CAN 1) | S2 rows C45, C46; S3 lines 101 to 103 |
| none | Video to the chest screen | The chest screen is the tablet Getac ZX80 (line UI-001) with its own supply PWR-008 (cables C72 and C56). No video cable from the computer exists in S1 or S2 | BOM v5.4 of the electrical lead (line UI-001); schematic v2; S1 (lines 45 and 57) |
| none | Network | The port register of schematic v2 (drawn for the J4011) reads "RJ45 unused"; since issue 7 the host link is Ethernet (row "host link" above) | Schematic v2, port register of the computer |
| none | Wi-Fi | Line CMP-007 "Wi-Fi module (M.2 E-key) + antennas, or external AP". Issue 8: decided for the J4011, Wi-Fi kit Seeed Studio RTL8822CE (E24121001), its antennas sit in the case of the J4011 (electrical lead, 29 Dec 2026; open points register OP-162). The links W1 and W2 of this kit belong to the card of the Thor | BOM v5.4 of the electrical lead (line CMP-007); open points register OP-162 |

### 2.3 Findings

- F1. The kit has two USB-A ports (D4 section 2.1), and the harness source of B1 as read on 25 Dec 2026 put three built cables (C26, C40, C42) on "Jetson AGX Thor USB-A" at three port positions. Since ruling R7 of the harness source of the same day the base camera C26 and the LiDAR adapter C42 are on the two USB-A ports J69 and the hub uplink C40 is on USB-C J82, with a lead that ends in a USB-C plug at the computer; to confirm by the electrical lead. The port positions on the Thor body are assumed.
- F2. The kit has four USB ports that can work as host: 2 x USB-A (one shared 10 Gbit/s uplink) and 2 x USB-C (5 Gbit/s each). The robot system needs three of them since issue 7 (C26, C40, C42): the two camera leads to the computer of issue 6 are removed and the cameras plug into the hub (owner decision of 27 Dec 2026).
- F3. The host link (Ethernet from issue 7 on) has no landing port on the Thor in the project data: configuration B1 has no row for it in the cable list (to confirm by the electrical lead, open points register OP-501). The harness source keeps the RJ45 J85 for link E1 of this kit. If the host link goes to the RJ45 all the same, the RJ45 is not free for the rear panel; if it goes through a USB adapter it takes one more USB port.
- F4. Both video outputs of the kit are free in the project data, because the chest screen is a tablet that takes no video from the computer.

## 3. Free ports and links

### 3.1 Free ports (section 1 minus section 2)

| Port | Free | Remark |
|---|---|---|
| USB-A, 2 x (J69) | No | Both are needed by the robot system (F1, F2) |
| USB-C J81 and J82 | One of the two at most | One is needed for the third robot cable (F1): the hub uplink C40 is on J82 in the harness source. None is free when the host link takes a USB adapter (F3) |
| USB-C debug J90 | Yes | Debug only, USB 2.0, behind the lid cover |
| RJ45 J85 | Open: free only if the host link (Ethernet from issue 7 on) does not land here; landing port on the Thor: to confirm by the electrical lead | Electrical lead (open points register OP-501) |
| DisplayPort J104 | Yes | Taken for the kit (the task prefers DisplayPort) |
| HDMI J104 | Yes | Not in the kit: the task asks for one video output |
| QSFP28 J105 | Yes | Not in the task |
| M.2 Key E J505 | Occupied by the preinstalled Wi-Fi and Bluetooth module | The kit uses this module; no MediaTek MT7925 card and no USB Wi-Fi is added |

### 3.2 Port allocation (followed by the harness source, to confirm by the electrical lead)

Field TK-ALLOC, one value to be set by the architect with the electrical lead:
- C26 base camera on USB-A port 1, C42 LiDAR adapter on USB-A port 2 (both on the shared hub uplink);
- C40 hub uplink on USB-C J82 (own 5 Gbit/s port, not shared with the base camera). In issue 8 the hub is the EXSYS EX-1274HMV with a USB-C input, so C40 is the same lead as in configuration A1: Newnex U4SRC01C01-030, USB-C to USB-C, 3 m (electrical lead, 29 Dec 2026). Route in the cable route list of issue 8: 2515.6 mm. The rule of the owner of 27 Dec 2026 allows 3 m passive with a certified cable at 5 Gbit/s; L4 gives about 2 m (section 7), and the drawing of the lead names no certification: to confirm by the electrical lead (open points register OP-500);
- USB-C J81 to the rear panel. J81 is the port with recovery mode and device mode, so the computer can be flashed and reached from the rear panel;
- USB-C debug J90 to the rear panel, if the task is read as "every USB connector" (question Q3).
The harness source of configuration B1 follows this allocation since 25 Dec 2026 (ruling R7 of the harness source; to confirm by the electrical lead). The head camera and the chest camera have no port of their own on the computer: both plug into the hub (owner decision of 27 Dec 2026).

### 3.3 Links of the kit

Length of a link: the figure of the cable route list of the harness of issue 8 (build B1 plus kit, PRELIMINARY); the links W1 and W2 have no route. The limit of a USB or DisplayPort link counts for the whole passive path from the port of the computer to the device of the user: internal extension, panel part and the cable the user plugs in. USB length rule of the owner of the design (27 Dec 2026): USB 2.0 up to 5 m passive; 5 Gbit/s up to 3 m passive with a certified cable; faster ports: active extension. Route lengths of issue 8 against these limits: section 6.

| Link | Port of the computer | Connector at the computer end | Connector at the panel | Cable | Speed | Length limit and rule | Inside the limit |
|---|---|---|---|---|---|---|---|
| U1 | USB-C J81 (or the free one of J81, J82) | USB-C plug | USB-C socket | USB-C extension, plug to socket, 10 Gbit/s rated, into the rear plug of the panel part | 5 Gbit/s | 3 m passive with a certified cable by the rule of the owner; 2 m typical for a passive 5 Gbit/s cable (L1); about 2 m in the USB-IF paper L4 (section 7) | With the route of issue 8 (1286.8 mm) 1713.2 mm are left for the cable of the user by the rule of the owner and 713.2 mm by the stricter figure of L1 and L4: section 6. Which figure holds: to confirm by the electrical lead |
| U2 | USB-C debug J90 | USB-C plug | USB-C socket | Same part as U1 | USB 2.0 | 5 m passive by the rule of the owner; 5 m typical for USB 2.0 (L1) | Yes: with the route of issue 8 (1350.3 mm) 3649.7 mm are left for the cable of the user |
| U3, U4 | USB-A J69 (only if the architect frees a port) | USB-A plug | USB-A socket | USB 3 lead A plug to A plug into a socket to socket panel part | 10 Gbit/s at the port | 1 m typical for a passive 10 Gbit/s cable, 2 m for 5 Gbit/s (L1); by the rule of the owner a port above 5 Gbit/s asks for an active extension | 10 Gbit/s at the panel is not shown: the panel part is rated "USB 3.0" only and an extension plus a user cable exceed 1 m. 5 Gbit/s is inside the limit up to 2 m in total |
| E1 | RJ45 J85 | RJ45 plug | RJ45 socket, shielded | Patch cable Cat 6A S/FTP into a shielded Cat 6A socket to socket panel part | 1, 2.5 and 5 Gbit/s | At least 100 m on Class E (Cat 6) cabling (L2) | Yes, by a wide margin (route of issue 8: 1350.7 mm) |
| V1 | DisplayPort J104 | DisplayPort plug with latch | DisplayPort socket | DisplayPort 1.4 cable, VESA certified, into a socket to socket panel part | DisplayPort 1.4a, HBR3, 32.4 Gbit/s | No length is given in the VESA pages opened; the rule is a certified cable, DP8K for HBR3 (L3) | Not shown (route of issue 8: 1395.3 mm): the panel part and the sum of two cables are outside the cable certificate. To confirm on the delivered unit at the resolution used |
| W1, W2 | M.2 Key E card, 2 antenna connectors | Miniature coaxial plug (assumed MHF IV, not confirmed) | RP-SMA bulkhead jack in the antenna bracket ABB-01 (PROPOSAL, kit part, HOLD) on the left side T-slot of the lift column, two holes dia 6.5 (PRELIMINARY), on the fixed base; distances to the arms: arm motion record of the mechanical engineer (section 8.2). The antenna bracket of issues 5 and 6 is withdrawn | Issue 7: coax from the card to the bulkhead jack in the bracket; no route and no body in the model; from a jack to the envelope of the computer 335 mm in a straight line and 468 mm along the axes, so at least 470 mm plus the way inside the computer (place of the M.2 card not on record). This is above the about 300 mm of the owner decision and above the catalogue lengths read (200 mm and 350 mm, row A1): OPEN kit row, no catalogue lead is named as fitting | 2.4 GHz and 5 GHz (6 GHz not confirmed for the card) | No length rule; every decibel of cable loss is lost twice (sending and receiving). Owner decision of 27 Dec 2026: coax from the M.2 card at most about 300 mm; not met by the way that the model needs (open kit row) | Not shown: no lead is chosen. For scale only: the 0.81 mm cable of the 200 mm part on record has 4.9 dB per metre at 2.4 GHz (row A1), so 470 mm of that cable would lose about 2.3 dB at 2.4 GHz (arithmetic); a value for 5 GHz is not on record |

Sources of the limits:
- L1. Maker page of Newnex on USB cable length limits: typical passive cable 5 m at USB 2.0, 2 m at 5 Gbit/s, 1 m at 10 Gbit/s. https://www.newnex.com/usb-cable-maximum-length-limits.php . The USB-IF Type-C specification itself could not be opened (file larger than the limit of the fetch tool; in issue 6 usb.org offers it as a zip file only), so the USB-IF table is not cited here; three USB-IF papers were opened in issue 6 (L4 to L6, section 7). The rule of the owner of 27 Dec 2026 uses 3 m for 5 Gbit/s passive with a certified cable. It is a design rule of the project, not a figure of USB-IF; this paper prints both figures, and the electrical lead confirms which one holds for the kit.
- L2. IEEE P802.3bz objectives, approved 12 March 2015: a 5 Gbit/s PHY for "up to at least 100m on four-pair Class E (Cat6) balanced copper cabling". https://www.ieee802.org/3/bz/ngeabt_objectives_802.3WG_approved_0315.pdf
- L3. VESA page on choosing a DisplayPort cable: certified cables marked DP8K are built for HBR3 and DSC. https://www.displayport.org/cables/how-to-choose-a-displayport-cable-and-not-get-a-bad-one/ . The VESA FAQ https://www.displayport.org/faq/ gives no length for passive cables.

## 4. Parts

### 4.1 Panel parts: one family, one cut-out

All panel sockets are feedthrough connectors of the Cliff FeedThrough range in the XLR "D" format. They need no soldering and no punch-down termination: a bought cable plugs into the rear.

| Row | Link | Maker and part number | Ratings from the maker data sheet | Rear side | Data sheet (drawing with cut-out) |
|---|---|---|---|---|---|
| P1 | U1, U2 | Cliff CP30211M3 (nickel metal frame, M3 threaded holes). Other frames of the same sheet: CP30211M3B black metal with M3 threads, CP30211M and CP30211MB with countersunk holes | USB-C, USB 3.2 Gen 2x2, 20 Gbit/s, 5 A, 20 V, 100 W; 10 000 insertions. Issue 4, 09/2025 | USB-C plug, 7.5 mm long; overall length of the part 39 mm including the plug | https://www.cliffuk.co.uk/products/feedthrough/CP30211.pdf |
| P2 | E1 | Cliff CP30225SM3 (nickel metal frame, M3 threaded holes) | RJ45 Cat.6A shielded, socket to socket; ISO/IEC 11801, EN 50173, ANSI/TIA/EIA 568B.2; -10 to +70 degC. Issue 2, 07/2020. No data rate is printed | RJ45 socket; body 28 mm behind the flange | https://www.cliffuk.co.uk/products/feedthrough/CP30225S.pdf |
| P3 | V1 | Cliff CP30233M3 (nickel metal frame, M3 threaded holes) | "DisplayPort V2.0", socket to socket. Issue 2, 03/2024. No data rate and no VESA certificate is printed | DisplayPort socket; depth 40.5 mm | https://www.cliffuk.co.uk/products/feedthrough/CP30233.pdf |
| P4 | U3, U4, only if a USB-A port is freed | Cliff CP30205NM3 (nickel metal frame, M3 threaded holes) | "USB3.0 A-A", socket to socket; 1.8 A, 30 V; -20 to +50 degC; more than 5000 insertions. Issue 2, 10/2026. No 10 Gbit/s statement | USB-A socket; depth 35.5 mm | https://www.cliffuk.co.uk/products/feedthrough/CP30205N.pdf |
| P5 | reserve positions | Cliff CP30241M blanking plate, metal, nickel | Closes an unused D position | none | Maker page https://www.cliffuk.co.uk/products/feedthrough/metal/index.htm (data sheet not opened) |

Cut-out for the mechanical engineer, the same in the four data sheets P1 to P4:
- round hole diameter 24.0 mm, tolerance +0.2 / 0;
- two fixing holes on one diagonal: 19.0 mm apart across and 24.0 mm apart in height, that is at -9.5 / +12.0 mm and +9.5 / -12.0 mm from the hole centre (upper left and lower right in the front view of the data sheets); hole size "to suit screw used";
- frame of the part 26 x 31 mm; flange thickness 2.3 mm and 2.8 mm (two values in the drawings);
- maximum panel thickness 3 mm for P1, P2 and P4 and 2 mm for P3: sheet 1.0, 1.2 or 2.0 mm fits all;
- mounting from the front or from the rear. With the M3 threaded frames the part sits behind the panel and two screws M3 go through the panel into the frame, so no thread and no rivet nut is needed in the sheet. The countersunk frames (holes 3.5 mm, countersink 82 degrees to 5.85 mm) need a nut behind the frame or a thread in the panel;
- free depth behind the panel: the depth of the part plus the mated plug or socket and the bend of the cable. The plug and bend lengths are not in the documents opened: to measure on the parts.

### 4.2 Cables inside the robot

| Row | Link | Maker and part number | Ratings | Lengths in the series | Document |
|---|---|---|---|---|---|
| K1 | U1, U2 | open: no part on record covers the links. On record: Good Connections (Alcasa) 2831-CV005S (0.5 m) and 2831-CV010S (1.0 m) | USB-C plug to USB-C socket, USB 3.2 Gen 2, 10 Gbit/s, power delivery 100 W, braid and foil shield, power cores AWG 22, data cores AWG 32 (ratings of the two parts on record) | On record: 0.5 m and 1.0 m. Links: C108 1286.8 mm, C109 1350.3 mm (cable route list of the harness of issue 8, build B1 plus kit): neither length covers a link | Supplier page (4.4). Maker page not opened; the maker data sheet named on the supplier page was not opened: https://cdn-reichelt.de/documents/datenblatt/E910/GC_2831-CV_DB-EN.pdf |
| K2 | E1 | open: no part on record covers the link. On record: TTL Network 1812HF-0,5M (0.5 m), an example of the type | Patch cable Cat.6a, S/FTP, black, copper conductors (ratings of the part on record) | On record: 0.5 m. Link: C110 1350.7 mm (cable route list of the harness of issue 8, build B1 plus kit): the length on record does not cover the link | Supplier page (4.4). No maker document opened: the part is an example of the type, see N2 |
| K3 | V1 | StarTech.com DP14VMM2M (2 m) | DisplayPort 1.4, VESA certified, HBR3, 32.4 Gbit/s, 8K at 60 Hz, plugs with latch, 34 AWG, foil and braid shield (as read on the supplier page of the 1 m part DP14VMM1M of the same series; not read for the 2 m part) | On record: 1 m (DP14VMM1M), 2 m (DP14VMM2M), 3 m (DP14VMM3M), 4 m, 5 m. Link: C111 1395.3 mm (cable route list of the harness of issue 8, build B1 plus kit): the 1 m part does not cover the link, the 2 m part does | Supplier page of the 1 m part (4.4); the page of the 2 m part was not opened. The maker page refused the request twice (HTTP 429) |
| K4 | U3, U4 | open | USB 3 lead with a USB-A plug at both ends | open | Not chosen: see N1 |

### 4.3 Wi-Fi

| Row | Link | Maker and part number | Ratings | Mounting data | Document |
|---|---|---|---|---|---|
| A1 | W1, W2 | open: no part chosen; no lead on record reaches. On record: Delock 88815 (200 mm) | Ratings of the part on record: antenna cable, RP-SMA jack bulkhead to MHF IV (I-PEX) plug (MHF 4 in the sheet of 2022), compatible with HSC MXHP32 (Murata); 50 Ohm; coaxial cable 0.81 mm; about 200 mm with the connectors; attenuation 4.9 dB per metre at 2.4 GHz; smallest bending radius 3.24 mm (the last two in the sheet of 2022) | Thread length of the bulkhead jack 10 mm. The hole size is not stated in the data sheet; 6.5 mm is the value of the sister part Delock 12460 and is PRELIMINARY (to confirm on the delivered unit). Issue 7: 200 mm does not reach from the card to the bracket ABB-01 (at least 470 mm). The next catalogue length read, Delock 90478 (350 mm, plug MHF 4L), does not reach either: the row is open | Maker data sheet of 09.05.2016, read from the server of the supplier: https://cdn-reichelt.de/documents/datenblatt/E910/88815_EN.pdf . Read on 28 Dec 2026 from the server of a second supplier, maker data sheets: 88815 of 10.01.2022 https://www.tme.com/Document/3e3335c35b7df4a78c4020a3ed68cf56/DELOCK-88815_EN.pdf ; 90478 of 27.10.2021 https://www.tme.com/Document/3586ce34127a2a85566c5312be551e4a/DELOCK-90478_EN.pdf ; 12460 of 29.10.2021 https://www.tme.com/Document/c5c6875f434f41a61b47a567318877c5/DELOCK-12460_EN.pdf |
| A2 | W1, W2 | open | Low-loss extension, RP-SMA plug to RP-SMA bulkhead jack, length from the model. Issue 7: open with row A1 (one lead from the card to the jack in ABB-01, or pigtail and extension: to confirm by the electrical lead) | open | Not chosen: see N3 |
| A3 | W1, W2 | Delock 89078 | Omnidirectional antenna "WiFi 6E", 2.40 to 2.50 GHz, 5.10 to 5.80 GHz and 5.90 to 7.25 GHz, 3 dBi, VSWR 2.0, 50 Ohm, RP-SMA plug, tilt joint, -40 to +80 degC | Length about 139.9 mm, width about 18.9 mm, diameter about 13.0 mm at the connector. In the model the two antennas lie and point to the rear; they are not tilted upwards (section 8.2) | Supplier page (4.4). The maker page refused the request (HTTP 401); the maker data sheet named on the supplier page was not opened: https://cdn-reichelt.de/documents/datenblatt/E910/DELOCK_89078_DB-EN.pdf |

No Wi-Fi card is in the parts list: the kit has a preinstalled module (section 1.2). The MediaTek MT7925 card of the task is therefore not added.

### 4.4 Supplier links and quantities

Quantities for the kit with links U1, U2, E1, V1, W1 and W2 and two reserve positions in the panel. This paper prints no price.

| Row | Part | Quantity | Supplier link (read 25 Dec 2026) |
|---|---|---|---|
| P1 | Cliff CP30211M3 | 2 | Maker distributor list https://www.cliffuk.co.uk/distributors/index.htm . The frame CP30211MB of the same sheet is in stock at https://www.reichelt.de/de/de/shop/produkt/usb-adapter_ft_1_x_usb_c_buchse_1_x_usb_c_stecker-227663 |
| P2 | Cliff CP30225SM3 | 1 | Maker distributor list as P1. No supplier page could be opened |
| P3 | Cliff CP30233M3 | 1 | Maker distributor list as P1. No supplier page could be opened |
| P5 | Cliff CP30241M | 2 | https://www.reichelt.de/de/de/shop/produkt/blinddeckel_metall_vernickelt-227571 |
| K1 | open: no part on record covers the links C108 (1286.8 mm) and C109 (1350.3 mm) | 2 | No link of a part that covers the links. Pages of the two shorter parts on record: 0.5 m, Good Connections 2831-CV005S: https://www.reichelt.de/de/de/shop/produkt/usb_10_gb_s_kabel_c-stecker_c-buchse_0_5_m-355722 ; 1.0 m, 2831-CV010S (not in stock on that day, expected 1 Feb 2027): https://www.reichelt.de/de/de/shop/produkt/usb_10_gb_s_kabel_c-stecker_c-buchse_1_0_m-355723 |
| K2 | open: no part on record covers the link C110 (1350.7 mm) | 1 | No link of a part that covers the link. Page of the 0.5 m part on record, TTL Network 1812HF-0,5M: https://www.reichelt.de/de/de/shop/produkt/patchkabel_cat_6a_s_ftp_0_5_m_schwarz-398899 |
| K3 | StarTech.com DP14VMM2M (2 m; link C111 1395.3 mm) | 1 | The page of the 2 m part is not on record. Page of the 1 m part DP14VMM1M of the same series: https://www.reichelt.de/de/de/shop/produkt/displayport_kabel_dp_1_4_zertifiziert_8k_60_hz_1_m-315168 |
| A1 | open: no part chosen (the way is at least 470 mm) | 2 | No link of a part that reaches. Page of the 200 mm part on record, Delock 88815: https://www.reichelt.de/de/de/shop/produkt/wlan_kabel_rp-sma_einbaubuchse_mhf_iv_hsc_mxhp32-179781 |
| A2 | RP-SMA extension, open | 2 | open |
| A3 | Delock 89078 | 2 | https://www.reichelt.de/de/de/shop/produkt/wlan_antenne_rp-sma_stecker_3_dbi_omnidirektional-368349 |
| S1 | Screw M3 for the frames P1, P2, P3, P5, length by the panel thickness | 12 | by standard; type and length by the mechanical engineer |

Part count: 11 rows; 9 purchased pieces with a part number (6 panel parts, 1 cable K3, 2 antennas); still open are 3 leads of the rows K1 and K2, 2 antenna leads of row A1 and 2 extension leads of row A2; and 12 screws.

### 4.5 Where no part with a maker document was found

- N1. USB-A to USB-A at 10 Gbit/s: no panel part with a maker document that states 10 Gbit/s was found; Cliff CP30205N is "USB 3.0". A lead with a USB-A plug at both ends is not a cable defined by the USB standard. No part is chosen; the row is needed only if the architect frees a USB-A port.
- N2. Cat 6A patch cable: the 0.5 m part named in row K2 was read on a supplier page only and does not cover the link (section 4.2). A patch cable Cat 6A S/FTP of any maker with a data sheet and a length at or above the route can take the row; the length comes from the model.
- N3. RP-SMA extension between the pigtail and the antenna mount: no part with a bulkhead jack, a named low-loss cable and a length of 0.5 to 3 m was found on the pages that could be opened. Seen at the supplier: Delock 88431 (CFD200, 4.8 mm, 5 m, jack type not stated) and Nedis CSGL02210BK10 (2.8 mm, 1 m, cable type not stated, jack not for a panel). The part is chosen when the length is known. Issue 7: from a jack to the envelope of the computer 335 mm in a straight line and 468 mm along the axes, so at least 470 mm plus the way inside the computer (place of the M.2 card not on record); the pigtails of 200 mm and 350 mm of row A1 do not reach; no catalogue lead is named as fitting, the row stays open.
- N4. The panel RIO-01, the antenna bracket ABB-01, the variant shell LFS-01-C and the labels are made parts of the mechanical engineer and are not in this list; the parts list of the kit names the first three.

## 5. Open points

Each point is one field or one proposed register row, so that the decision of the electrical lead can be dropped in. The register numbers are given by the architect.

| Id | Open point | What blocks it | Proposed owner |
|---|---|---|---|
| Q1 | The Thor option kit sits on configuration B1 (Thor Base). Ruled on 25 Dec 2026 by decision TK-OVERLAY of the system architect of the design team: the kit is an option overlay on B1 and is not part of the staged configurations | nothing (earlier: a ruling) | System architect |
| Q2 | Field TK-ALLOC, port allocation of section 3.2. The harness source of B1 follows it since 25 Dec 2026: C26 and C42 on the two USB-A ports J69, C40 on USB-C J82 (F1); J81 is then the one free USB port for the panel (F2) | The confirmation of the electrical lead. The lead C40 needs a USB-C plug at the computer, or proposal P-C40-B1 of section 7 is taken | System architect, electrical lead; cable harness engineer for the source |
| Q3 | Does "every USB port" of the task include the debug port J90 (USB 2.0, behind the lid cover)? The kit above includes it (link U2, one part P1 and one cable K1) | A ruling; access for a plug behind the lid cover is to confirm on the delivered unit | System architect |
| Q4 | Landing port of the host link (Ethernet from issue 7 on) on the Thor (F3). It decides whether the RJ45 is free for link E1 and whether a further USB port is taken | The answer of the electrical lead (open points register OP-501) | Electrical lead |
| Q5 | Wi-Fi card: the fitted part number, its antenna connector (MHF IV is assumed for the pigtail A1) and its bands | The card document of the maker could not be opened (the site of the maker gives no page to the fetch tool, web search was refused); to confirm on the delivered unit | Electrical lead |
| Q6 | Antennas of the kit as delivered and the way out of the housing for two pigtails; whether opening the housing is allowed | Not stated in D1 to D5; to confirm on the delivered unit | Electrical lead |
| Q7 | Radio approval: the approval of the card covers the antennas it was tested with. External antennas of another type or gain (A3: 3 dBi) must be checked against it | The regulatory documents of the kit are a zip file on the NVIDIA download page and were not opened | System architect, electrical lead |
| Q8 | A rear panel socket on J81 or J82 is also a power input of the kit (USB PD sink) besides the feed C44 from the converter: a power delivery source plugged into the panel can feed the computer, and the first supply connected wins (D4 section 1.2) | A statement of the electrical lead whether this is accepted; no data-only part is chosen | Electrical lead |
| Q9 | Shield bonding: the metal frames P1 to P4 join the connector shells to the panel. Bonding of the panel to the chassis and of the cable shields at both ends | A statement of the electrical lead | Electrical lead |
| Q10 | Link V1 at full bandwidth through the panel part P3 and two cables; link U1 with the cable of the user (with the route of issue 8, 1713.2 mm are left by the rule of the owner and 713.2 mm by the stricter figure of L1 and L4: section 6, with the ways, none chosen) | Cannot be shown on paper (sections 3.3 and 6): to confirm on the delivered unit. For U1 the figure that holds: a decision | Electrical lead; for U1 the owner of the design with the electrical lead |
| Q11 | Lengths of K1, K2, K3, A1 and A2 and the place of the two bulkhead jacks. Issue 7: the two jacks sit in the antenna bracket ABB-01 (PROPOSAL, kit part, HOLD) on the left side T-slot of the lift column (hole centres X -56, Y 398, Z -122 and Z -172); distances to the arms: arm motion record of the mechanical engineer (section 8.2). The coax row is open: no route in the model, from a jack to the envelope of the computer 335 mm in a straight line and 468 mm along the axes, so at least 470 mm plus the way inside the computer (place of the M.2 card not on record). Route lengths of issue 8 for C108 to C111: section 6. K1 and K2: no part on record covers the links (on record 0.5 m and 1.0 m for K1, 0.5 m for K2). K3: the 2 m part DP14VMM2M covers its link, the 1 m part does not (sections 4.2 and 4.4) | For K1, K2 and the coax a part at or above the way, with its document: none is on record. The routes are PRELIMINARY in the cable route list | Electrical lead for the coax lead; mechanical engineer, cable harness engineer; BOM writer for the part numbers |
| Q12 | Suppliers for P2 and P3 (and P1 with M3 threads) | Supplier pages refuse the fetch tool | BOM writer |
| Q13 | HDMI version of the kit (contradiction C1) | Two NVIDIA documents differ | none needed for the kit |
| Q14 | Temperature: D4 section 1.2 (page 3) gives 0 to 35 degC as the operating temperature range of the carrier board; the panel part P4 is rated to +50 degC. The computer sits in a closed base | A statement of the electrical lead for the Thor build as a whole; not a question of this kit alone | Electrical lead |

## 6. Route lengths of the harness of issue 8 against the limits of the interfaces (section of issue 5, 25 Dec 2026)

Status of this section: figures on paper only. Nothing was built, measured or powered by the design team; no link was tested. The lengths are those of the cable route list of issue 8 (harness build B1 plus kit of 30 Dec 2026). The paper of issue 6 still printed the lengths of the route list of issue 5.

Lengths: the internal length of the links U1, U2, E1 and V1 is the figure of the column "Total length, B1 (mm)" of the cable route list of issue 8 (rows C108 to C111; cable harness engineer). The body of each of these four cables runs from end to end in the build B1 plus kit; two service loops of 50 mm are in the modelled path, and no part of the length is an estimate. The links W1 and W2 (C112, C113) have no route and no body, so they have no length. The list is PRELIMINARY: no cable is released for cutting. The place of each port on the Thor body is assumed and is to confirm on the delivered unit.

Limits: those of section 3.3, the rule of the owner of the design of 27 Dec 2026 and the sources L1 to L4; no limit is added here. "Left for the cable of the user" is the limit less the internal length. Not counted in it: the panel part (P1 is 39 mm long overall, section 4.1) and the surplus of a bought lead that is longer than its route (note 2).

Verdict: PASS = the internal link with the cable of the user stays inside the limit that the cell names, up to the length that the cell names; FAIL = it does not. Where the sources opened give no length limit, no verdict on length is given and the cell says so.

| Cable | Link | Port and speed | Internal length | Limit and source (section 3.3) | Left for the cable of the user | Verdict |
|---|---|---|---|---|---|---|
| C108 | U1 | USB-C J81, 5 Gbit/s | 1286.8 mm | 3 m passive with a certified cable (rule of the owner); 2 m typical for a passive 5 Gbit/s cable (L1), about 2 m (L4) | 1713.2 mm by the rule of the owner; 713.2 mm by L1 and L4 | PASS by the rule of the owner with a user cable up to 1713.2 mm. By the stricter figure PASS only up to 713.2 mm (a user cable of 1.0 m gives 2286.8 mm in total). Which figure holds: to confirm by the electrical lead. Ways: below |
| C109 | U2 | USB-C debug J90, USB 2.0 | 1350.3 mm | 5 m passive (rule of the owner); 5 m typical for USB 2.0 (L1) | 3649.7 mm | PASS with a user cable up to 3649.7 mm |
| C110 | E1 | RJ45 J85, 1, 2.5 and 5 Gbit/s | 1350.7 mm | at least 100 m on Class E (Cat 6) cabling (L2) | 98.6 m | PASS |
| C111 | V1 | DisplayPort J104, DisplayPort 1.4a, HBR3 | 1395.3 mm | no length in the VESA pages opened; the rule is a certified cable, DP8K for HBR3 (L3) | no figure: the sources opened give no length limit | No verdict on length. Not shown, as in section 3.3: the panel part P3 and the sum of two cables are outside the cable certificate (Q10) |
| C112 | W1 | RP-SMA coaxial lead, 2.4 GHz and 5 GHz | no route, no length; at least 470 mm plus the way inside the computer | about 300 mm at most from the M.2 card (owner decision of 27 Dec 2026); no length rule in the sources; every decibel of cable loss is lost twice (section 3.3) | none: the antenna A3 is screwed to the jack at the bracket ABB-01, the user plugs no cable | Not met: the way is longer than the owner asks for and no catalogue lead is named as fitting. Open kit row, to confirm by the electrical lead |
| C113 | W2 | as W1 | no route, no length; at least 470 mm plus the way inside the computer | as W1 | as W1 | as W1 |

Notes to the table:
1. Before a route existed this paper counted on an extension of 0.5 m or 1.0 m for U1. The route of issue 8 is longer than both.
2. Bought leads. K1: the lengths on record are 0.5 m and 1.0 m, against 1286.8 mm (C108) and 1350.3 mm (C109): no part on record covers the links. K2: 0.5 m is on record, against 1350.7 mm (C110): no part on record covers the link. K3: the 2 m part DP14VMM2M covers 1395.3 mm (C111); the 1 m part does not (section 4.2). Longer parts of the series K1 and K2 are not on record in this paper and were not searched. A bought lead has a length of its series at or above the route, and its whole length counts against the limit: for U1 a lead of 1.5 m would leave 1500 mm by the rule of the owner and 500 mm by L1, a lead of 2.0 m would leave 1000 mm by the rule and nothing by L1 (arithmetic; no such part is chosen). Open point Q11.
3. L1 is a page of a cable maker with typical lengths. It is not the USB-IF specification, which could not be opened (section 3.3). Issue 6: a USB-IF paper gives the same figure for 5 Gbit/s, about 2 m (L4, section 7); no USB-IF figure in metres was opened for USB 2.0. Issue 7: the rule of the owner asks for a certified cable; the path of link U1 is an extension, a panel part and a cable of the user, and a plug to socket extension is not among the cable kinds of the USB-IF compliance document (L5). The limits of U1 and U2 stay fields to confirm by the electrical lead.

Ways for link U1 (C108), if the stricter figure of 2 m is to hold. None is chosen here: the decision is the owner's with the electrical lead. None needs a hub, and none needs a part that is not on record in this paper.

- a. A shorter route. Every millimetre taken out of the internal link is added to the length that is left for the user. The 1286.8 mm hold no estimated part, and the place of the port J81 on the Thor body is open. Work of the mechanical engineer and the cable harness engineer (place of the panel, route, loops); the gain is not known before that work.
- b. A limit on the cable of the user. The papers of the kit and the label of the panel (N4) say that the rear USB-C port U1 carries 5 Gbit/s with a user cable up to the length that is left: 713.2 mm by L1 and L4 or 1713.2 mm by the rule of the owner with the route of issue 8, less with a bought lead that is longer than its route (note 2).
- c. The rear port U1 is rated for USB 2.0 only. L1 and the rule of the owner give 5 m for USB 2.0, which leaves 3713.2 mm; 5 Gbit/s at the panel is then not promised. D4 gives J81 recovery mode and device mode (section 1.2); at which speed they work is not stated in the documents opened.
- d. A ruling on the limit. Issue 7: the rule of the owner of 27 Dec 2026 sets 3 m passive with a certified cable for 5 Gbit/s, which leaves 1713.2 mm; for a USB-C to USB-C path L1 and the USB-IF paper L4 give about 2 m. The 3 m figure of the USB-IF paper L6 (section 7) belongs to a USB 3 Standard-A to Standard-B lead with SuperSpeed pairs AWG 26. Whether the rule holds for the path through the panel part is for the electrical lead.
- e. Acceptance by test. The link is tested on the delivered unit with the longest user cable that is to be supported, and the papers print the tested length (Q10). No test is claimed here.

Named so that the list is complete: an active USB-C extension (a lead with a signal repeater; not a hub). Issues 6 to 8: no active USB extension is a part of issue 8 (none was a part of issues 6 and 7); section 7 gives one example with a maker document as a proposal for the electrical lead only.

## 7. USB length limits from USB-IF papers with the lengths of issue 8, the lines C40 and C108, an active extension as a proposal for the electrical lead only (section of issue 6, 26 Dec 2026)

Status of this section: proposal, figures on paper only. Nothing was built, measured or powered by the design team; no link was tested. Every USB line stays PRELIMINARY; the electrical lead confirms the choice per line. No active USB extension is a part of issue 6 (ruling of the system architect of 26 Dec 2026), of issue 7 or of issue 8: the active extension of this section is a proposal for the electrical lead only, and line C40 stays an open point for the electrical lead (open points register OP-500). Since issue 7 the wire list names the port speed and the limit by the rule of the owner for every USB data line. The table of all USB lines of the harness with ports, speeds and verdicts is a working paper of the design team (USB length limits, issue 6).

Sources opened on 26 Dec 2026 (USB-IF, usb.org; one reader, the senior electronics engineer):
- L4. USB-IF presentation "Active Cable" of the USB Active Cable Work Group, USB Developer Days 2019, Taipei, 20 Nov 2019, slide 3: the longest passive cable is about 2 m at USB 3.2 Gen 1 (5 Gbit/s), about 1 m at USB 3.2 Gen 2 (10 Gbit/s) and about 0.8 m at USB4 Gen 3. https://www.usb.org/sites/default/files/D2T2-3%20-%20USB%20Type-C%20Active%20Cables.pdf
- L5. USB-IF, Universal Serial Bus Type-C Connectors and Cable Assemblies Compliance Document, Revision 2.1b, June 2021. Table 3-4 (page 17), USB-C to USB-C cable assembly: insertion loss fit at 2.5 GHz not worse than -7 dB for USB 3.2 Gen 1 and not worse than -4 dB for USB 3.2 Gen 2; delay of the D+/D- pair 20 ns at most (page 19). Table 3-5 (page 20), USB-C to legacy USB cable assembly: SuperSpeed pairs not worse than -4 dB at 2.5 GHz (USB-C to Standard-A: -3.5 dB at 2.5 GHz, -6 dB at 5 GHz); delay of the D+/D- pair 20 ns at most. The document gives no length in metres; a plug to socket extension is not among its cable kinds. https://www.usb.org/sites/default/files/USB%20Type-C_Compliance%20Document_Rev_2_1b_June_2021.pdf
- L6. USB-IF white paper, Managing Connector and Cable Assembly Performance for USB SuperSpeed, Revision 1.0, 1 Feb 2013. Page 2: loss limit of the mated USB 3.0 cable assembly, -7.5 dB at 2.5 GHz. Page 13, paragraph "Raw Cable": a lead of 3 m needs AWG 26 to stay inside -7.5 dB. https://www.usb.org/sites/default/files/USB_SuperSpeed_CabCon_Whitepaper.pdf
- Not opened: the USB Type-C Cable and Connector Specification itself (a zip file of 28.38 MB on usb.org), the USB 2.0 and the USB 3.2 specifications (zip files). Their tables of cable kinds with a length are not cited.

Speeds: no port of the robot system or of the kit is used above 5 Gbit/s. The two USB-A ports J69 can run at 10 Gbit/s (section 1.2), but the devices on them are the base camera (data connection USB 3.0 Type-C on the maker page https://www.orbbec.com/products/stereo-vision-camera/gemini-336l/) and the LiDAR adapter (USB 2 lead in the cable list). The hub of issue 8, EXSYS EX-1274HMV, can do 10 Gbit/s at its USB-C input; the port J82 gives 5 Gbit/s, so the link runs at 5 Gbit/s. Every line therefore gets the passive limit of its speed, and none needs an active extension because of its speed. The rule of the owner counts the link speed at which the device runs, not the highest speed of the port, so C26 and C42 on the ports J69 need no active extension. Maker papers read for issue 8: data sheet of the hub, 2019, page 2, https://www.exsys.de/en/NetiMedia/download?mediaId=0195681a1eeb7370a9ca3a57f78af1de ; drawing U4SRC01C01-030 rev A of the lead, https://newnex.com/documents/drawings/U4SRC01C01-030.PDF .

| Line | Path and speed | Limit used | Length inside the robot (cable route list of issue 8) | Result |
|---|---|---|---|---|
| C108, link U1 | USB-C J81, extension, panel part, cable of the user; 5 Gbit/s | about 2 m for the whole passive path (L4); 3 m passive with a certified cable (rule of the owner) | 1286.8 mm | Passive is enough with a cable of the user up to 713.2 mm by L4 and up to 1713.2 mm by the rule of the owner. For a longer one: one of the ways a to e of section 6; an active extension is a proposal for the electrical lead only (below) and no part of issue 8 |
| C109, link U2 | USB-C debug J90, extension, panel part, cable of the user; USB 2.0 | 5 m typical (L1), 5 m passive (rule of the owner); the USB-IF papers opened give a delay (20 ns, L5) and no length | 1350.3 mm | Passive is enough: 3649.7 mm are left for the cable of the user |
| C40, hub uplink, on USB-C J82 (allocation of section 3.2; ruling R7 of the harness source of 25 Dec 2026); the same lead in configuration A1 | USB-C plug to USB-C plug, Newnex U4SRC01C01-030, 3 m, no electronics in the plugs by its drawing; 5 Gbit/s | about 2 m (L4); 3 m passive with a certified cable (rule of the owner) | 2498.4 mm (A1), 2515.6 mm (B1) | Inside the 3 m of the rule of the owner, longer than the about 2 m of L4, and the drawing of the lead names no certification: to confirm by the electrical lead (open points register OP-500). Bench check before the lead goes into the chain: host interface map, section 1a |

Proposal P-C40-B1 of issue 6 (C40 on a USB-A port, base camera C26 on J82) is not needed any more: the hub of issue 8 has a USB-C input. The base camera C26 stays on a USB-A port J69 with the lead from the camera box, USB-A to USB-C, 410 mm (route of C26: 403.3 mm); the LiDAR adapter C42 stays on the second USB-A port; J81 stays for link U1.

Active extension for link U1: proposal for the electrical lead only. It is no part of issue 6, of issue 7 or of issue 8: it stands in no parts list, no bill of materials, no cable list and no drawing of the package, it is not chosen and it is not to be ordered. The table gives one example with a maker document, so that the electrical lead can judge the way:

| Field | Value read, example only |
|---|---|
| Maker and series | Newnex Technology, FireNEX-uLINK-10GEX, USB-C active extension cable |
| Type number of the maker | ULK10G-CCEX04M in the data sheet; the product page prints ULK10G-CCEX-4M (the two forms differ; to settle with the maker if the electrical lead takes up the proposal) |
| Ends | USB-C plug at the host side (the direction is fixed), USB-C socket at the device side |
| Length | 4 m; the only length listed |
| Speed | USB 3.2 Gen 2 up to 10 Gbit/s; works at 5 Gbit/s and with USB 2.0; 2-lane DisplayPort alternate mode |
| Supply need | Fed from the bus, no additional power input (data sheet); power delivery up to 20 V and 3 A passes through in both directions. The current the electronics draw is not stated |
| Cable | 6.4 +/- 0.1 mm, PVC jacket. Bend radius not stated |
| Temperature | 0 to 40 deg C in the data sheet; the product page prints -20 to 40 deg C |
| Documents | Product page https://newnex.com/firenex-ulink-10gex.php ; data sheet v1.2 (2 pages, copyright 2022) https://newnex.com/documents/FireNEX-uLINK-10GEX-Data-Sheet_v1.2.pdf |

Fit of the example to link U1: the route of issue 8 is 1286.8 mm, so 2713.2 mm of the 4 m lead would have to be stowed in the base. The socket end mates with the rear plug of the panel part P1. The maker says that the user can plug in his own USB-C cable at the socket end; it does not say whether the socket end can be fixed, and it gives no bend radius for the stowed length. The power input question Q8 is not changed by the example. A shorter active USB-C extension (1.5 m to 2 m) with a maker document was not found on the maker pages that opened. To confirm on the delivered unit: the link at 5 Gbit/s through the active lead, the panel part and the longest cable of the user.

## 8. State of the kit in issue 8

Status of this section: figures of the model and of the papers of the design team. Nothing was built, weighed or powered by the design team, and no distance was measured on a robot. The kit is a PROPOSAL on HOLD; no part of it is released for purchase or for making. Frame of all coordinates: X forward, Y up, Z right, mm, floor at Y 0.

### 8.1 Why the kit stays on HOLD

The kit leaves HOLD only when its interference check and its bends pass. Today four points are open:

| Id | Finding in the model | What closes it | Owner |
|---|---|---|---|
| H1 | The right arm touches the rear panel RIO-01 (open points register OP-497). In the model the gripper of the right arm touches the panel, also inside the joint limits of issue 8: at joint 2 = 1 and 2 deg, when joint 1 swings the arm 32 to 46 deg to the rear with the lift in, and also with the lift out by 50 and 100 mm. At joint 2 = 3 deg the least distance is 2.336 mm. The joint limits were found on the robot without the kit and do not keep the arm away from it. Nothing was measured on a robot. All angles: arm motion record of the mechanical engineer, section 3 (file Thor_option_kit_arm_motion_check.md of this folder) | A change of the panel or of its place; no limit of the arm motion is part of this paper | Design team |
| H2 | The antenna coax (links W1 and W2, lines C112 and C113) has no route and no lead that fits. The way from a jack to the envelope of the computer is 335 mm in a straight line and 468 mm along the axes, so at least 470 mm plus the way inside the computer; the owner asks for at most about 300 mm. The left side of the lift column has no passage for a lead: the left rear shell of the standard build has no window and is not changed | The place of the M.2 card in the computer, the type, length and bend radius of the lead; a passage, for example a kit variant of the left rear shell with a window (proposal for the next round of the kit, not modelled) | Electrical lead for the lead; design team for the passage |
| H3 | The cables C108 to C111 share the ways of the standard build (front bay, lane, riser) with other cables, and with the assumed cable diameters these ways are over-full. Harness check of issue 8 (third harness build, 30 Dec 2026), build B1 plus kit: every one of the four cables has turns under the assumed bend rule (70 mm for C108 and C109, 42 mm for C110 and C111). The leads, or the bundles that hold them, touch the right rear shell LFS-01-B of the standard build (the kit has the variant shell LFS-01-C in its place) and one screw M3 x 5 at the drive bridge ZB-01. Nearer than 5.0 mm stand the breaker bracket QB-01 (0.235 mm), the lane yokes LS-01 (1.177 mm), the riser duct RD-01 (1.994 mm), the front bracket ELB-01 (3.100 mm), the drive bridge ZB-01 (3.559 mm). In the model the drawn bundles that hold the leads share room with the drawn bodies of C18, C19, C20, C22, C24, C26, C29r, C40, C45 and C46. The kit cannot be built as modelled | Thinner kit cables with a smaller bend radius, or a route of their own; a route of their own changes released printed parts and is not made in issue 8 | Electrical lead for the cable types; design team for the route |
| H4 | The edge and hole check of the drawing of the bracket ABB-01 has no finding, but no second person checked the drawing. The jack holes of 6.5 mm are PRELIMINARY: the value is that of a sister part of the maker (row A1 of section 4.3) | A check by a second person; the hole size on the delivered jack | Design team |

Every row of the harness check for the build with the kit stands with its owner in the file Harness_check_failures.csv of this folder (configuration B1K); the counts stand at the head of its readable form, Harness_check_failures.md.

### 8.2 Antennas and antenna bracket ABB-01

- Bracket ABB-01 (PROPOSAL, kit part, HOLD) stands on the left side T-slot of the lift column. Its sizes, bends, holes and fasteners stand in the drawing and in the parts list of the kit by the sheet metal engineer (files Thor_option_kit_rear_panel_drawing.pdf and Thor_option_kit_rear_panel_parts_list.csv of this folder).
- Bulkhead jacks: hole centres X -56, Y 398, Z -122 (W1) and Z -172 (W2); cable ends at X -39, same Y and Z (cable route list of issue 8, rows C112 and C113). The leads leave the jacks to the front.
- Antennas (row A3): they lie and point to the rear. Tilted upwards an antenna enters the zone of 50 mm around the arm: they are not tilted upwards.
- Reason for the left side: on the right side the rule of 50 mm asks for holes in RIO-01 or for the room of the kit cables. The antenna bracket of issues 5 and 6 is withdrawn.
- Distances of the bracket, the jacks and the antennas to the arms (rule of the design team: 50 mm), with the poses for which they hold: arm motion record of the mechanical engineer (file Thor_option_kit_arm_motion_check.md of this folder). This paper prints none of these distances.

### 8.3 Masses and payload limit

Source: static calculation of the structural engineer, 30 Dec 2026 (first static calculation, not validated). The payload limit is the payload of the two arms together. It is a use limit on paper; no software or firmware limit is part of this paper.

| Value | Issue 7 | Issue 8 |
|---|---|---|
| Kit mass | 1.515 kg | 1.515 kg |
| of it from bodies of the model (RIO-01, antenna bracket) | 0.705 kg | 0.705 kg |
| of it computed from standard sizes (screws, washers, blanking plates; upper bound) | 0.071 kg | 0.071 kg |
| of it allowances without a mass from a maker (panel parts, antennas, cables, leads, T-slot nuts) | 0.740 kg | 0.740 kg |
| Payload limit of configuration B1 without the kit | 6.2 kg | 5.8 kg |
| Payload limit of configuration B1 with the kit | 4.6 kg | 4.3 kg |

- The masses are rounded to 0.001 kg: the three parts add up to 1.516 kg as printed, the sum before rounding is 1.515 kg.
- Basis of the limit: 120 kg per pair for the motor wheel pair, by the written confirmation of the maker ZLTECH of 24 November 2026 (open points register OP-217). The kit is not changed; the robot of configuration B1 is 0.35 kg heavier than in issue 7, so both limits are lower.
- The rule of the calculation gives 4.3 kg with the kit. The limit of issue 7 was set one step below its rule because the dust cover of the charge inlet has no row in the mass budget; in issue 8 this step is not needed: 0.050 kg of room remain in the less favourable case with an assumed cover.
- The limit of 4.3 kg is to be confirmed by weighing the built robot with the kit fitted, before it is used (open points register OP-334).

Kit mass by lines, the same in issues 7 and 8 (sum 1.515 kg; the rows are rounded):

| Kit line | Part | Quantity | Mass | Basis |
|---|---|---|---|---|
| TK-RIO | Rear panel RIO-01 rev A | 1 | 0.585 kg | model |
| TK-WAB | Antenna bracket ABB-01 rev A | 1 | 0.120 kg | model |
| TK-LFS | Variant shell LFS-01-C in place of the standard shell | 1 | 0 kg | difference to the standard shell taken as 0 |
| TK-M6 | Screw M6 x 12 with washer | 5 | 0.037 kg | computed |
| TK-S1 | Screw M3 | 12 | 0.011 kg | computed |
| TK-P5 | Blanking plate | 2 | 0.023 kg | computed |
| TK-TN | T-slot nut M6 | 5 | 0.050 kg | allowance |
| TK-P1, TK-P2, TK-P3 | Panel feedthroughs | 4 | 0.160 kg | allowance |
| TK-A3 | Antenna | 2 | 0.060 kg | allowance |
| TK-A1 | Antenna lead | 2 | 0.020 kg | allowance for a lead of 200 mm; the longer lead that the model needs has no mass on record |
| TK-A2 | Extension lead | 2 | 0.060 kg | allowance |
| TK-K1 | USB-C lead | 2 | 0.160 kg | allowance |
| TK-K2 | Cat 6A lead | 1 | 0.080 kg | allowance |
| TK-K3 | DisplayPort lead | 1 | 0.150 kg | allowance |

### 8.4 Cables of the kit, lines C108 to C113

| Line | Link | End at the computer | Far end | Kit line and lead | Length | State |
|---|---|---|---|---|---|---|
| C108 | U1 | USB-C J81 (or the free one of J81, J82) | Rear panel, position 1, Cliff CP30211M3 | TK-K1, open: no part on record covers the link | 1286.8 mm | body in the build B1 plus kit, PRELIMINARY |
| C109 | U2 | USB-C debug J90 | Rear panel, position 2, Cliff CP30211M3 | TK-K1, open: no part on record covers the link | 1350.3 mm | as C108 |
| C110 | E1 | RJ45 J85 | Rear panel, position 3, Cliff CP30225SM3 | TK-K2, open: no part on record covers the link | 1350.7 mm | as C108 |
| C111 | V1 | DisplayPort J104 | Rear panel, position 4, Cliff CP30233M3 | TK-K3, StarTech.com DP14VMM2M (2 m) | 1395.3 mm | as C108 |
| C112 | W1 | M.2 Key E card J505 | Bulkhead jack W1 in ABB-01 | TK-A1 and TK-A2, open: no part chosen | no route, no length | open kit row |
| C113 | W2 | M.2 Key E card J505 | Bulkhead jack W2 in ABB-01 | TK-A1 and TK-A2, open: no part chosen | no route, no length | open kit row |

- Lengths: column "Total length, B1 (mm)" of the cable route list of issue 8 (harness build B1 plus kit of 30 Dec 2026). They are the lengths of the routes, not cut lengths: no cable is released for cutting.
- The wire list of configuration B1 prints "route open" for all six lines, because the build of configuration B1 without the kit carries no kit cable.
- The outer diameters are assumed: 7 mm for C108 to C111 and 4.8 mm for C112 and C113. The port places on the Thor body are assumed. To confirm by the electrical lead and on the delivered unit.
- No connection, conductor, contact, terminal or label of the standard build is changed by the kit.

### 8.5 New in issue 8

- Panel feedthroughs: in the model of issue 8 the four feedthroughs of the rear panel (positions 1 to 4: Cliff CP30211M3 twice, CP30225SM3, CP30233M3) are bodies from the STEP files of the maker. Up to issue 7 they were assumed envelopes. In the kit model the drawn ends of C108, C109 and C111 stop 2.8 mm and that of C110 0.6 mm before the rear faces of their sockets on RIO-01, because the maker bodies of the sockets are shorter than the envelopes the ends were laid to. These are bought leads, no cut length depends on it, and the kit stays on HOLD.
- Four lines of the standard build are longer in the build with the kit than in configuration B1: C22 by 5.1 mm, C24 by 4.4 mm, C29f by 0.4 mm, C29r by 0.4 mm. The printed cut length covers each of them (cable route list of issue 8, column Status). Ends, wires and connections are those of configuration B1.
- Breakers -Q16 to -Q20 on the bracket XB-01: in configuration B1, with the Thor, its supply and the cables in place, the model shows no straight way for a finger to any of the five levers. The check was made on configuration B1 without the kit. How they are switched is an open question to the electrical lead (open points register OP-527).
- Wheel load and payload limit: section 8.3.
- The kit stays on HOLD. No connection, device or rating is changed by this paper.

Signed: SENIOR ELECTRONICS ENGINEER of the design team. State of the paper: release date 2026-12-30.
