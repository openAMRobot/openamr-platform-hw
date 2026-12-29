# Change note: package rev 4.0 (15 Dec 2026) to package rev 4.1 (16 Dec 2026)

Model: rev24. Sheet metal RFQ: issue 5 (replaces issue 4, which was never sent).
All changes are digital. Nothing was built, printed, bent or powered.
The older note Change_note_rev23_to_rev24.md stays in the package as history; where it mentions the configurations A2 and B2, the DDR-480B-24, the carriers 2 and 3, the straps or the tray of the RSD-300, this note replaces it.

## 1. Configurations: four become two

| Configuration | State |
|---|---|
| A1 Orin Base | Standard build. Seeed reComputer Robotics J4011. |
| B1 Thor Base | Reserved option, not bought. Jetson AGX Thor Developer Kit and Mean Well RSD-300B-24. |
| A2, B2 (arm supplies DDR-480B-24) | Withdrawn. |

Reason for the withdrawal: Mean Well allows the DDR-480 only upright on a DIN rail with 40 mm free above and 20 mm below. Upright it needs about 185 mm. The clear height under the bridge is 110 mm. Lying or on its side is prohibited by the installation manual, with no derating option.
The arms run directly from the 8S battery bus through F-ARM-L and F-ARM-R (30 A). The arm supplier states a motor supply range of 15 to 32 V. The charge limit stays 27.6 V.
The right half of the front bay stays free and reserved.

## 2. Front bay: units are held by their own mounting provisions

| Item | rev 4.0 | rev 4.1 |
|---|---|---|
| Carriers | CAR-01, CAR-02, CAR-03 | One flat carrier CAR-01 rev C, 140 x 244 mm, prints flat without a tall feature |
| reComputer fixing | Two straps STR-01 from above | 4 x ISO 4762 M3 x 8 from below into the four M3 press-in nuts of the unit (pattern 110 x 89.5 mm). No strap. |
| reComputer position | Housing Z -220.5 to -99.5 | Moved 25 mm towards the bay centre: Z -195.5 to -74.5 |
| reComputer exchange | Straps through four holes in the deck | Four access holes dia 8 in BASE-01 R10 under the M3 screws. Unit out to the front with carrier and bridge in place. CAD-derived, not tried. |
| Thor fixing (B1) | Two straps STR-02 | Stop rim on the carrier plus two identical clamp bars STR-02 rev C (band 20 x 10, legs 12.1 x 20, one foot per leg), 4 x ISO 7380-1 M4 x 20 into inserts pressed into the carrier from below. The developer kit has no mounting threads. |
| Thor supply RSD-300B-24 (B1) | Printed tray RSD-T01 and two straps STR-03 | Bolted to the steel deck through its own four base slots: 4 x M4 x 10, 4 washers, 4 rivet nuts M4 in the deck |
| Arm supplies | DIN rail stubs and keepers DDR-K01 | Removed |
| Carrier to base | 11 x M4 x 10 from below | 4 x M4 x 10 from below into 4 heat-set inserts (the carrier has 8 inserts, all from below: 4 for the base screws, 4 for the clamp bars) |

Removed parts: CAR-02, CAR-03, STR-01, STR-03, RSD-T01, DDR-K01, two DIN rail stubs, their screws and inserts.
New parts: cable saddle CS-01 rev A (2 per robot).

## 3. Sheet metal

| Part | Was | Is | Change |
|---|---|---|---|
| ELB-01 bridge | rev M | rev N | Access holes dia 10 and the notch in the left side slot removed. Rivet nut holes of the old tray replaced by 4 holes dia 6.1 for the RSD-300 at X 152 and 233, Z -232 and -24. 8 tie slot pairs (16 obround slots 5 x 2) in the deck. |
| OAMR2-BASE-01 | R9 | R10 | 4 access holes dia 8 under the reComputer screws. Of the 14 bay holes, 4 hold the carrier, 2 hold cable saddles, 8 are spare. |
| OAMR2-WHB-02 inboard wheel bracket | R4 | R5 | The two laser-cut windows in the web are closed. Axle slot and holes unchanged. |
| ZB-01 drive bridge | rev F | rev G | Two lightening windows 52 x 60, corners R8, in the web behind the motor driver. The two holes of the brake supply moved 4 mm forward. About 57 g lighter. |
| TW-02 rear wall | rev E | rev F | One lightening window 74 x 42, corners R6, in the rear wall. About 29 g lighter. The deck of TW-02 is not lightened: the contactor type is open. |

Rivet nuts: one supplier and one series for the whole robot. GESIPA blind rivet nut, steel zinc plated, knurled round body, small head, open end: M4 1433711 (hole 6.1), M5 1433712 (hole 7.1), M6 1433713 (hole 9.1), M8 1433714 (hole 11.1). The DXF holes already had these sizes. The head stands 0.6 mm proud of the sheet; the model shows the joints flush. Stock at a German distributor was confirmed for M5 only. Hole tolerance and some head sizes are reviewer values, not confirmed by the manufacturer.
Drawings: every sheet part drawing now carries running dimensions of the bend lines and of the critical holes from two datums, a callout per hole and slot type, a bend table with flange heights, and 3 to 6 boxed inspection dimensions with tolerance.

## 4. Printed parts

| Part | Was | Is | Change |
|---|---|---|---|
| CAR-01 carrier | rev B | rev C | See section 2 |
| STR-02 Thor clamp bar | rev B (strap) | rev C | See section 2 |
| CS-01 cable saddle | none | rev A | New: 22 x 12 x 11, one insert M4, tunnel for one cable tie |
| BT-R battery tray right with BMS holder | rev D | rev E | Holder for the Daly DL-R10K-FTJ (125 x 65 x 13) |
| BMS-C01 front cap, BMS-C02 clips | rev A | rev B | Follow the smaller BMS |
| MEC-024-B lift box body | rev M | rev N | Lug of the removed chain bracket cut off |
| MEC-024-B lift box lid | rev K | rev L | Notch for that lug closed |

## 5. Purchased parts

- BMS: Daly DL-R10K-FTJ (named by the electrical lead; specification sheet read).
- Castors: Blickle LPA-VSTH 35K, article 603175.
- Motors and driver: ZLTECH stays.
- The brake supply SD-50B-24 stands 4 mm further forward: 11 mm in front of the driver (was 7). More is not possible: the hub motor bodies begin 3 mm in front of it.
- Arm CAN: can0 and can1 of the reComputer J401 carrier. The power unit offered by the arm supplier is not used and has no place in the robot. Open: the 5 Mbit/s data phase of the J401 transceivers is not confirmed from a Seeed document.
- USB hub: StarTech ST7300USBME stays on the lid of the upper junction box UPR-J01.

## 6. Harness

Rule, checked by script on every route of the base (0 runs off the rule in A1 and in B1): every run is parallel to an axis or at 45 degrees; every run lies on structure and is fixed to it; a free pigtail between the last fixing point and a device port is at most 150 mm.
The second and third part of the rule are a design target. The wiring draft lists every span that is still longer than 150 mm.

- Under-deck runs in the front bay moved from mid-air (height 138) to the deck underside and are tied through slot pairs in the deck. The tie head stays below the deck.
- The 5 V converter feed C34 runs on the floor of the right bay: two tie eyes in the carrier edge, two cable saddles, then up through the right deck side slot.
- The LiDAR adapter cable C42 lies on the deck with two tie slot pairs and bends into the left side slot along X.
- B1: the Thor supply output C44 goes down through the U-cut window of the deck. The Thor cables rise in front of the port face and join the front-left group under the deck.
- 13 runs that were neither axis-parallel nor at 45 degrees were corrected.
- BMS leads, brake supply leads and compute cables follow the moved units.
- New document: 12_Electrical_drafts/Wiring_and_fixing_rev24_DRAFT.md with one table per zone, the fixing points, the free spans, the connectors, the upper junction box and the open questions for the electrical lead.

## 7. Documents

- Assembly guide rev 4.1: tools named on every step, a page "Tools and consumables", new steps for the bay and the wiring, detail pictures as exploded and assembled views (the clipped section views that came out distorted are gone).
- 3D printing guide rev 4.1, BOM rev 4.1 with two configuration columns, RFQ issue 5.
- Role reviews of this round in 15_Role_reviews.
