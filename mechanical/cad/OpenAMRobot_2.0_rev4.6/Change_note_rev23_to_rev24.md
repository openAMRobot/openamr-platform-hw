# OpenAMRobot 2.0: change note, model rev23 to rev24 (package rev 4.0), 15 Dec 2026

Base: rev23_A full assembly (package rev 3.0, issue 2). CAD frame: X forward, Y up, Z right, mm, floor at Y = 0.
Everything here is CAD and data sheet work. Nothing was built, measured or powered.

## 1. Four configurations instead of two variants

| Configuration | Compute | Thor supply | Arm supplies | STEP |
|---|---|---|---|---|
| A1 Orin Base (standard) | Seeed reComputer Robotics J4011 on carrier 1 | none | none | MMP_00_00_00_000_full_assembly_rev24_A1.step |
| A2 Orin Regulated Arms | as A1 | none | 2 x Mean Well DDR-480B-24 | ..._rev24_A2.step |
| B1 Thor Base (reserved option) | Jetson AGX Thor dev kit on carrier 1 | Mean Well RSD-300B-24 on the bridge deck | none | ..._rev24_B1.step |
| B2 Thor Regulated Arms (reserved option) | as B1 | RSD-300B-24 | 2 x DDR-480B-24 | ..._rev24_B2.step |

The converters are reserved, not bought. A2, B1 and B2 are options on paper until the electrical lead closes the blockers listed in 12_Electrical_drafts. Charge limit 27.6 V in all four (DALY smart charger 500 W, SKU G11-602-102544).

## 2. Mechanical changes

### Bridge ELB-01 rev M and its deck
1. Deck 25 mm lower: top at 165.2 mm, clear height under the deck 110 mm. Feet and base holes unchanged.
2. LiDAR on plate LDR-04 R2 on four aluminium hex standoffs M4 x 25 (male-female) in M4 rivet nuts of the tongue. Scan plane unchanged at 222.75 mm. The M3 screws, nuts and washers of rev23 are gone.
3. Tongue stiffened by one U-cut tab 97 x 10 mm bent down; the end cuts run past the bend line. Relief notches at the tongue root.
4. Cable opening 54 x 26 mm, corners R3, replaces the 40 x 8 slot. Edge protection strip.
5. Four tool access holes dia 10 above the strap screws of the reComputer. One of them is joined to the left cable slot on purpose (it would have been tangent to it).
6. Left compute cartridge ELP-L removed. Its thumb screw hole and two unused dia 6 holes at the rear edge are closed.
7. New M4 rivet nuts in the deck: 4 for the supply tray (B), 2 for the NAV-003 holder.
8. LiDAR adapter NAV-003 on a printed holder NAV-H01 rev C on the left deck. The inline connector J-LDR is removed.
9. B only: RSD-300B-24 on printed tray RSD-T01 rev B with two straps STR-03 rev B. Top of the straps 214.2 mm, under the 215 mm rule.

### Bay under the bridge
10. Three printed carriers CAR-01, CAR-02, CAR-03 rev B on the base, 11 x M4 x 10 from below into heat-set inserts. They replace the lower panel LWP-01 of rev23 (option B) and are fitted in every robot.
11. A: reComputer J4011 on carrier 1, I/O face towards the bay centre, two identical straps STR-01 rev B. B: Thor on carrier 1, I/O face to the front, two identical straps STR-02 rev B with side tabs.
12. A2, B2: one DDR-480B-24 per arm on its side on a vertical DIN rail stub on the post of carriers 2 and 3, locked by keeper DDR-K01 rev B. Replaces the DDR-240B-24 of rev23.
13. BASE-01 R9: 8 new holes dia 4.5 for the carriers; four unused blind recesses removed.
14. Forced order: everything in the bay goes in before the bridge. With the bridge on, only the reComputer can be exchanged (front panel off).

### Battery
15. Right battery tray with BMS holder rev D in one print, rear cap half included, lead slot 28 x 11 for the two 25 mm2 leads. Front cap BMS-C01 and two snap clips BMS-C02 are loose parts. No screws.
16. Daly BMS DL-R24AK-F08S100A (to be confirmed) as a placeholder 65 x 170 x 15.

### Upper body
17. USB hub StarTech ST7300USBME on the UPR-J01 lid; screen supply Getac GAD6X4 on MEC-004 beside UPR-J01. Fixing holes not modelled yet.
18. Lift box lid MEC-024-B stays rev K. Closing its notch was tried and dropped: the lug of the box body sits in the notch.

### Sheet parts reissued
19. New coating plan: RAL 9006 satin for cover, cover flanges, front panel, rear panel, base and corner supports; RAL 9005 matt for the side panels; RAL 2004 gloss for all inner sheet parts. Printed parts under the cover orange, outside black with orange accents.
20. Rivet nut holes in the DXF: M4 6.1, M5 7.1, M6 9.1, M8 11.1; blind rivets in 4.2. Countersinks listed on the drawings. DXF contours with true arcs, no engraving layer.
21. TW-01 rev F: one spacer hole that was tangent to an edge is now an open slot. LDR-04 R2: 2 mm longer, 4 holes dia 4.5.
22. Revisions: COV-01 R6, cover flange rev C, corner supports rev B, side panel rev C, WHB-03 R9, WHB-01 R10, WHB-02 R4, ARCH-01 R6, TW-02 rev E, TW-01 rev F, front panel rev J, rear panel rev K, ZB-01 rev F, ELB-01 rev M, BASE-01 R9, LDR-04 R2.

## 3. Harness (preliminary, per configuration)
23. Front-bay routes re-made for the lower deck, the carriers and the supplies. Spine in the cable channel Z -14 to 9.
24. Compute cables start at the real ports of the reComputer (A) or at the Thor front face (B). New: C42 (LiDAR adapter to the compute), C45 and C46 (arm CAN), C49 (chest camera). C27, C40, C45, C46, C49 end at R-SIG; their path through the energy chain is open.
25. C34 (5 V converter feed) runs under the deck and rises through the right deck slot.
26. Not routed: C47 and C48 (leads of the arm supplies). The cable tables of A2 and B2 equal A1 and B1.

## 4. Documents
27. Sheet metal RFQ package issue 4 with 17 drawings, DXF, STEP, set PDF, parts list and cover letter. It replaces every earlier rev24 package of 15 Dec.
28. 46 printed part numbers with STL, 3MF, STEP and drawings; printing guide rev 4.0 with a page on the new parts.
29. Mechanical BOM rev 4.0 with one quantity column per configuration and a sheet Configurations.
30. Assembly guide rev 4.0: 35 steps. Steps 9 to 16 are new or rewritten. New pages: order of work in the front bay, service access under the arch.
31. Electrical drafts for the electrical lead, service documents, acceptance tests, calculations, software handoff (frames file, impact review, issue drafts).

## 5. Reviews held on 15 Dec 2026 (reports in 15_Role_reviews)
Sheet metal (two rounds), 3D printing, assembly and service access, electrical, platform software, procurement. Findings applied in the model and documents are listed in Release_review_rev24.md with the ones left open.

## 6. Known open points
1. Motor driver ZLAC8015D, brake supply SD-50B and fuse F-TRAC under the arch are hard to reach: cover off, 270 to 290 mm reach, fingers and long tools. Not changed in rev24. Proposal for the next revision: SD-50B and F-TRAC to the open front of the arch.
2. Electrical blockers: 0 V and bonding concept, voltage threshold ladder, energy returned by the arms into the DDR-480, USB 3 length above 3 m, Thor CAN, precharge and stop behaviour with converters on the SAFE bus.
3. Not modelled: driver fixing screws, hub and screen supply fixing holes. Daly BMS and charger models awaited. Arm drive voltage limit awaited.
4. Battery tray right: two rivet nut pockets leave a 0.8 mm skin.
5. Above the 215 mm rule: three plugs on the control cartridge ELP-R stand higher (J-FS and J-CAN1 to 223.2 mm, J-IO to 235.2 mm), 93 to 134 mm behind the LiDAR axis. They are in the rear sector that the body mask of the scan filter covers. To lower them the plugs must lie flat or the cartridge seats must drop; not changed in rev24.
6. No member of the design team wrote or changed E-stop, brake, contactor, watchdog, motor-enable or charge-inhibit logic.
