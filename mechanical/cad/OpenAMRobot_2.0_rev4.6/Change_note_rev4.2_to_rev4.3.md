# Change note: package rev 4.2 (16 Dec 2026) to package rev 4.3 (16 Dec 2026)

All changes are digital. Nothing was built, printed, bent, coated or powered.

## 1. Model
No sheet metal part changed: the 17 sheet metal DXF files are identical to RFQ issue 6, which is reissued unchanged. Revisions of all made parts are those of Revision_table_rev4.3.md (unchanged letters).

| Change | Reason |
|---|---|
| Rail R1 on the TW-02 deck cut to 119 mm (Z -77 to 42): end clamp, K1, K2, end clamp | PNOZ moved to R2 |
| Safety relay PNOZ s3 on rail R2 on the TW-02 rear wall; R2 order: end clamp, TB1 to TB6, PNOZ fuse terminal, distribution block, end clamp, overvoltage cut-off 22.5 mm, PNOZ, end clamp. PNOZ 3.5 mm or more all round (rail clip assumed at the centre of its 98 mm height) | Clearance to the TW-01 front wall on R1 was 0.8 mm |
| PNOZ terminals and diagnostic LEDs face forward and are reached only with TW-02 slid out to the rear | Consequence of the R2 position; stated in the assembly guide, wiring paper and replacement instructions |
| Real envelopes: PNOZ s3 17.5 x 98 x 120, AF26 45 x 80 x 86 with front blocks, 5SY4 18 x 90 x 76; K1 and K2 now 36.8 mm below PT-01 | Electrical lead data |
| Breaker block: rail 231 mm at X 159.5 to 167 (breakers end at X 243, before the castor rivet nut tails at X 248); 9 breakers, reserved position and busbar feed terminal as named bodies in the order of the breaker map | Real breaker depth 76 mm |
| PNOZ output fuse holder and SMBJ24A removed from the model; PNOZ feed fuse terminal 8 mm wide (HOLD) | BOM 7.17-K v5.3 |
| PT-01 rev D: the moved M4 hole is dia 4.6 with countersink 8.6, like the other two M4 holes (package rev 4.2 drawing: 4.5 / 9.0). No new revision letter: open point OP-24 | Unified M4 holes |
| Body names no longer name removed parts | Cleanup |
| Interference: no new contact (A1 focus and B1 all, harness to part 0) | Model check of 18:10 |

## 2. Electrical (electrical BOM 7.17-K v5.3, electrical lead input of 16 Dec 2026, 17:07)
| Change | Reason |
|---|---|
| Sizes of PNOZ s3 750103 (17.5 x 98 x 120), AF26-30-00-11 (45 x 80 x 77, about 86 deep with front blocks) and 5SY4 (18 x 90 x 76) in BOM, guide, wiring and protection schedule | Data from the electrical lead |
| PNOZ feed: 0.5 A fast 5x20 fuse in a DIN fuse terminal; no TVS; 22.5 mm reserved for the overvoltage cut-off | Electrical lead |
| No fuse holder on the PNOZ output contacts (C6 control breaker, short-circuit current check at or below 1 kA; conditional 6 A gG fallback) | Electrical lead |
| No extra contact blocks on the stops: the H723 reads the PNOZ Y32 output | Electrical lead |
| Breaker map: C6 control; C6 5 V supply and hub; C6 panel, head light, fan; C10 computer; C32 traction and C13 left arm before K1; reserved breaker for the shared right arm and lift feed before K1; C13 right arm and C16 lift after K2; C32 charge inlet at the source | Electrical lead |
| Every electrical row of the mechanical BOM: owned by the electrical BOM 7.17-K v5.3, do not order twice; HOLD rows with the reason (PNOZ fuse terminal, overvoltage cut-off, distribution block, rails, pin busbar, reserved breaker, F0 fuse) | BOM v5.3 status |
| Protection_schedule_rev4.3_DRAFT and Wiring_step_by_step_rev4.3 rewritten; PDF versions added | BOM v5.3 |

## 3. Package and documents
| Change | Reason |
|---|---|
| New folder 00_Start_here: cover sheet and document index with approval block, How to use this package, release notes, open points register (PDF and xlsx) | Professional release |
| New folder 16_Work_packs: WP-01 laser cutting, WP-02 bending, WP-03 rivet nuts, WP-04 powder coating, WP-05 3D printing, WP-06 mechanical assembly, WP-07 electrical assembly, each with its instruction and the files of the trade | Professional release |
| Document numbers (OAMR2-DOC-000 to -022, OAMR2-WP-01 to -07); status "Released for build, digital review only, not physically validated" and prepared, checked, approved line on every drawing title block, guide footer and package PDF | Professional release |
| Internal work references (decision numbers, fix list items, working folder names) removed from drawings, guides, BOM and RFQ texts | Role reviews |
| Carried service, QA, calculation, software and electrical papers cleaned; superseded statements in marked history sections | T10 |
| Printing guide: revision page rewritten with the final facts; changed parts marked against package rev 4.2 | Printing review |
| BOM: Pololu screws matched correctly; open order wording; cable end names per the breaker block | Procurement review |
| Assembly guide: notes without withdrawn orders or removed parts; cable list end names per the electrical BOM | Assembly review |
| Role reviews of rev 4.3 (laser, bending, rivet nuts, coating, printing, assembly, wiring, procurement, product owner) | Release read-through |
| Change list against rev 3.0 updated to rev 4.3 | Customer team |
