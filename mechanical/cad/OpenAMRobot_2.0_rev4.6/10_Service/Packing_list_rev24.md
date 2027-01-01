# OpenAMRobot 2.0 rev24: packing list for one robot

Package rev 4.6, model rev24, 30 December 2026. Replaces the packing list of package rev 4.5.

State in package rev 4.6 issue 3: this list was written for package rev 4.4. It was checked line by line against the mechanical BOM, the change list and the parts of package rev 4.6 (decision A12 of the owner of the design of 21 December 2026); section 5b names what the check changed and how the rows that it left open were closed in this issue. For part numbers, revisions and quantities the mechanical BOM and the drawings of package rev 4.6 hold.
Status: document only. No robot of rev24 has been built or packed. Source of the facts: the model and the assembly guide of package rev 4.4, the BOM of package rev 4.4 and the replacement instructions rev24.

OPEN (open point OP-99): the delivery state of the main fuse F0. This list keeps the state of the earlier packages (platform closed, F0 packed separately). The consequence was not stated before: F0 sits under the cover, so the fuse can be put in only with the upper module off and the cover off (replacement instructions, sections 0.1 and 0.4; existing condition since package rev 4.2). Whether the robot ships with F0 out, and how the fuse is then fitted at the site, is to decide. The first voltage check of the assembly guide (at the distribution block XD, on rail R2 of the rear tower cartridge) cannot be done on the closed robot either; the step at which F0 goes in and the measuring point are open with the electrical lead. This list writes no method.

## 1. Items

| No. | Item | Qty | Configuration | Check |
|---|---|---|---|---|
| 1 | Platform, closed, on its wheels, key switch OFF, main fuse F0 packed separately (delivery state of F0: OPEN, see the head of this list) | 1 | all | |
| 2 | Upper module (lift, chest, arms), separate, lift at the bottom, both arms supported, hanging, and tied (this delivery state depends on the riser connection: section 4) | 1 | all | |
| 3 | Lift foot cover: 4 shells LFS-01, 4 caps LFS-02, plug LFS-03 | 1 set | all | |
| 4 | Screws ISO 4762 M8 x 25 with Nord-Lock NL8 pairs, in a bag | 4 | all | |
| 5 | Hex key 6 mm, in the seats of the shells LFS-01-A | 2 | all | |
| 6 | Main fuse F0 (Blue Sea Systems 5112), packed separately; it goes in only with the upper module and the cover off | 1 | all | |
| 7 | Charger: Daly 500GB2420, smart charger 500 W, 8S, 27.6 V, 20 A (component list of the electrical lead, Daly data; electrical BOM v5.6 proposal, line PWR-005, item 1.08; the cell of v5.4 adds SKU G11-603-102546); AC lead 1.5 m; the DC lead (1.2 m, 12 AWG) is ordered with a bare end and is packed with a grey Anderson SB50 (line PWR-019). HOLD: no SB50 plug is bought or fitted from this paper before one colour set is confirmed. The list of the electrical lead of 29 Dec 2026 uses another set (charging red, left arm blue, right arm grey). Housings of one colour mate: with mixed sets the charger plug fits an arm connector. | 1 | all | |
| 8 | Assembly guide of package rev 4.6, the steps for the cover (guide step 36) and for joining the upper module to the platform (guide steps 50 and 51), printed | 1 | all | |
| 9 | Replacement instructions rev24 and spare parts list rev24 (package rev 4.6), printed | 1 each | all | |
| 10 | Record sheet (section 2) | 1 | all | |

"all" means both configurations, A1 and B1.

## 2. Record sheet content

1. Configuration: A1 or B1. A1 is the standard build. B1 is a reserved option until the electrical lead closes the blockers of the electrical review.
2. Breaker block fitted per Architecture E and every breaker labelled; compute on the C10 breaker in both configurations (to confirm by the electrical lead, OP-147).
3. Charge limit set on the charger: 27.6 V (the component list of the electrical lead names the charger with 8S, 27.6 V, 20 A; how the delivered unit is set, by the maker or in the app: to confirm on the delivered unit; OP-147). This value is the same in both configurations.
4. SB50 housing colours: HOLD, no check before one colour set is confirmed (HOLD in row 7; open points register OP-511). In every case the plug of the charger lead goes into no arm connector. Riser connection made after the upper module is fitted, as the electrical lead defines it. It is not defined: OPEN (open points register OP-89; assembly guide step 50). The service documents up to rev 4.3 named three riser connectors (R-PWR-L red, R-PWR-R blue, type SB50, and R-SIG); the model shows two envelopes, R-PWR and R-SIG, with the type open; number and type to confirm by the electrical lead.
5. Serial numbers: compute unit, arms, lift, battery packs, BMS (Daly DL-R10K-FTJ), LiDAR.
6. Revision and issue of the package (rev 4.6) and of the harness documents the cables were made from. The harness documents of package rev 4.6 are PRELIMINARY and not a basis for cutting cables (open points register OP-42).
7. Result of the screw penetration check of the reComputer (QA-M-34), for A1.
8. Result of the harness fixing check (QA-H-02): largest free span found.

## 3. State of the platform when packed

1. Key switch OFF. Main fuse F0 out and packed as item 6. F0 is out before the cover is fitted (assembly guide step 36): once the cover is on, the fuse holder cannot be reached. The cover of the platform is held by 4 x DIN 967 M8 x 25; the upper module is not on the platform when it is packed.
2. Front bay complete: carrier CAR-01 with the compute unit, cable saddles, bridge ELB-01 fitted. A1: the reComputer is screwed to the carrier from below and its back face USB plug is plugged. B1: the Thor lies under the two clamp bars STR-02, and the RSD-300B-24 is bolted to the deck.
3. Every under-deck cable run is tied to the deck at its slot pairs, and the grommet strip is in place at every sheet passage.
4. BMS front cap BMS-C01 and both clips BMS-C02 fitted.
5. LiDAR fitted on its plate and standoffs. A protection for the LiDAR in transport is not designed (open point OP-340).
6. Regeneration resistor HS100: hold point. If it is not fitted when the robot is packed, it travels bagged and labelled with its 4 screws ISO 7380-1 M4 x 12 and 4 washers ISO 7089 - 4, and the record sheet says so. It is fitted when the electrical lead has released the resistor. Heat sink compound: Fischer Elektronik WLPF 07 20, 10 ml (BOM v5.8 of the electrical lead, item A-24). Its two leads are fitted by the supplier or a contract shop before it is delivered (decision A2 of the owner of the design of 21 December 2026); no lead joint is made at the site.

## 4. Transport

Platform and upper module travel apart. This delivery state needs a riser connection that can be separated and made again at the site; the riser connection is not defined (OPEN, owner: electrical lead; open points register OP-89), and by the electrical BOM cable C19 is one unbroken cable between the upper module and the platform. The upper module travels upright in its own frame. The frame is not designed (open point OP-106). The mass of the upper module is recorded at the first build.

## 5. Changes against package rev 4.3

1. Header and sources carried to package rev 4.4.
2. Head, items 1 and 6, section 3 item 1: the consequence of "F0 packed separately" is stated (F0 goes in only with the upper module and the cover off); the delivery state of F0 is an open point.
3. Item 8: assembly guide of package rev 4.4, steps named. Item 9: package rev 4.4.
4. Record sheet item 4: the riser connection is an open point of the electrical lead (open points register OP-89); the red and the blue SB50 are no longer named as a check.
5. Section 3 item 6: regeneration resistor HS100 at its hold point.
6. No person is named. Roles only.
7. Item 2 and section 4: the delivery state with the upper module apart depends on the riser connection (open points register OP-89).
8. Record sheet items 2 and 3: the breaker statement and the charge limit are to confirm by the electrical lead (open points register OP-147).

Carried over from the earlier packages: the reComputer is bolted to its carrier from below and is exchanged through four access holes in BASE-01, so no stubby hex driver is packed; record sheet items 7 and 8; BMS type named; carrier, clamp bars, bolted supply and deck ties named in the packed state.

## 5b. Check of this list in package rev 4.6 issue 2

By decision A12 of the owner of the design of 21 December 2026 the list was read line by line against the mechanical BOM (as it stood in issue 1 of package rev 4.6), the assembly guide and the parts of this issue. What the check changed:

1. Item 7: type and SKU of the charger as the electrical BOM v5.4 names them (line PWR-005); the SKU of the earlier lists was G11-602-102544. Second pass (21 December 2026) against the mechanical BOM workbook of this issue: the BOM names the same SKU; it stays to confirm by the electrical lead. Issue 3 (22 December 2026): the charger is Daly 500GB2420, 8S, 27.6 V, 20 A, AC lead 1.5 m, DC lead 1.2 m, 12 AWG, bare end, as the component list of the electrical lead names it (Daly data, 4 pieces; electrical BOM v5.6 proposal, line PWR-005, item 1.08; state: "component list prepared by the electrical lead, 20 Dec"); the cell of v5.4 of that line adds SKU G11-603-102546, which the component list does not name; how the delivered unit is set to 27.6 V (by the maker or in the app) is to confirm on the delivered unit. Item 7 and record sheet item 3 say so.
2. Items 8 and 9 and record sheet item 6: package rev 4.6.
3. Section 3 item 6: the two leads of the regeneration resistor (decision A2 of the owner of the design of 21 December 2026).

No item came or left with the design changes of package rev 4.6: the power distribution block, the pin busbar, the CAN boards, the parts of lift box B and the relay interface module are fitted in the platform or in the lift boxes and are not packed apart.


## 6. Not verified

1. Upper module joint: step "Upper module onto the platform" of the assembly guide rev 4.4.
2. Rev23 listed no key for the key switch. Whether the keys belong on this list is not decided (open point OP-340).
3. Nothing in this list was checked on a physical robot.
4. Whether a platform with F0 out and the cover on can be put into service at the site without a trained person taking the cover off: no. This follows from the model; a way around it is not in the package.

## History (superseded, for reference only)
- Two configurations in place of four: withdrawn in package rev 4.1 are the configurations A2 and B2 with two DDR-480B-24 arm supplies, because the supply may only stand upright on a rail and the bay is too low for that.
