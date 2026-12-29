# Change note: package rev 4.1 (16 Dec 2026) to package rev 4.2 (16 Dec 2026)

Model: rev24. Sheet metal RFQ: issue 6 (replaces issue 5, which was not sent).
This note covers the documents and their generators. The model changes (new revisions, holes, reliefs, rear tower bodies) are listed by the model owner in rev24/REV_TABLE_rev4.2.md and in the model part of this note. Every document below reads the model at run time: revision letters, hole counts and countersinks on the drawings follow the model run of rev 4.2.
All changes are digital. Nothing was built, printed, bent or powered.

## 1. Sheet metal drawings (doc24/sheet24.py, doc24/dimx.py, new doc24/proc42.py)
| Change | Reason |
|---|---|
| GESIPA heads 7.1 / 8.1 / 10.1 / 12.1 x 0.70 in the rivet nut table, the caveats and every note (rev 4.1 used reviewer values, now replaced) | Fix list D15, decision 1: catalogue values |
| Countersink callout per type with count, angle, diameter, side (A or B) and purpose: rivet nut head seat (head top depth computed from the seat diameter and flagged when the seat is smaller than the head) or countersunk screw head | Decision 1, class C5 and C11 |
| Note on free rivet nut heads: count per size, 0.70 proud; mating part stands 0.7 on the heads (rule 1a) or has a relief (rule 1c) | Decision 1a, 1c |
| Part notes from the decisions: hem note on COV-01 and the cover flange (D26), 1.0 mm sheet accepted for cover, cover flange and side panel, castor countersink 10.5 on BASE-01 (1e), foot holes 8.7 on BASE-01 (decision 2), WHB-02 countersinks (1d), DIN rails standing on heads (1a), spare holes on TW-02 (former HS100 holes) and PT-01 (former SafetyHub holes), spare holes named on ELB-01, TW-01, ARCH-01 (D17) | Decisions 1, 2, 8; fix list D17, D26 |
| Holes of rivet nut size without a nut are named in the hole table and the callouts: "without rivet nut, leave open: clearance or spare" | Fix list D17 |
| Holes dia 7.7 / 8.7 / 10.7 / 12.7 are named "clearance over the rivet nut head of the part below, washer under the screw head (rule 1c)" | Decision 1c |
| Position tolerance +/-0.1 for every hole of a mating pattern, stated in the general tolerance note | Fix list D13, decision 3 |
| Tooling per part on sheet 1 and the process sheet: t 0.8 V6 punch R1; t 1.2 V8 punch R1.5; t 2.0 V12 punch R2.5 (R2.4), ARCH-01 V10 punch R1.5 (R1.5); shortest flange about 0.7 x V (rule of thumb, shop chart governs) | Decision 4 |
| Inspection dimensions for the foot holes of TW-01, ELB-01 and ZB-01: centre distance of the outer foot holes along X and Z, +/-0.3, after bending | Decision 2, fix list D10 |
| Process sheet rewritten (1 or more pages): laser (nitrogen, kerf by CAM, order, pierce and lead-in away from bends and mating edges, micro-joints, small features, corners, heat), deburring and countersinks, bending (tooling, reference face, holes near bends, special tooling per part: hem, box, gooseneck from the bend check, sequence with the reason and the check after every bend), rivet nuts (tool, mandrel, side, countersink rule, pull-test idea, masking), coating (pre-treatment, thickness, colours, masking, hang points), first-part inspection, packing and marking | Task 2 of the documents round |
| Date and issue stamp "package rev 4.2, RFQ issue 6"; status "RELEASE pkg 4.2"; output folder selectable (DOC_OUT) for test runs | Revision |
| Backups: every changed generator kept as *_rev41.py / *_rev41.sh | Rule of the round |

## 2. Plate drawings (doc24/platedwg23.py)
| Change | Reason |
|---|---|
| Drawings of MEC-004, MEC-019, MEC-022, MEC-003 and PT-01 are now made from the rev24 documentation dump (were the rev23 sheets) | Fix list D16, C14 |
| Sheet 2 per plate: plan from above with every hole numbered, and a hole coordinate table from datums B (right edge) and C (rear edge) with model X and Z, diameter, countersink diameter and face, feature (thread with standard and depth, insert, clearance class) and mating part | Fix list D16, F1 |
| Corner radii are given as an R note ("3 x R6"), not as holes | Fix list D01, D16 |
| DXF made from the mid-plane section of the STEP (OUTER, INNER, INFO); the table, the DXF and the STEP come from the same body | Class C3 |
| Merged or cut holes in the model are reported on the drawing as a CHECK note and block the release | Fix list D01 (F1) |
| Smallest web between holes (countersink rims included) and smallest edge distance printed on the drawing | Class C1 |
| Aluminium plates accept EN AW-6082-T6 and EN AW-6061-T6 | Promise to the customer team |
| PT-01 rev D assembly hint on the drawing (studs locked by thin nuts) | rt42 section 7 |

## 3. Sheet metal set and RFQ (doc24/sheetset24.py, doc24/rfq24.py, doc24/verify_sheet24.py)
| Change | Reason |
|---|---|
| RFQ issue 6: new folder OpenAMRobot_2.0_RFQ_sheet_metal_rev24_issue6_2026-12-16; change list against issue 5 from the DXF files; revision table of the model owner added when present | Task |
| Letter: tooling per thickness, hem allowance, countersinks before setting with the head rule, 1.0 mm sheet accepted for cover, flange and side panels, catalogue heads, equivalent only with identical body, hole and head, process detail list, bend relief note | Tasks 1 and 2 |
| Parts list: new sheet "Process per part" (tooling, shortest flange, special tooling, countersinks with sides, part notes, process texts) | Task 2 |
| Coating plan page: pre-treatment, thickness, colours (decision 15), masking, hang points, packing | Task 2 |

## 4. BOM (bom24/bom24.py), output OpenAMRobot_2.0_mechanical_BOM_rev4.2.xlsx
| Change | Reason |
|---|---|
| GESIPA heads 7.1 / 8.1 / 10.1 / 12.1 x 0.70 | D15 |
| Lift column BS-HM240G350530-OFF24 (no tabs) | Decision 12 |
| Rear tower and front bay set on Purchased mechanical (Architecture E, owner 16 Dec 10:27): Pilz PNOZ s3 750103; K1 and K2 = two ABB AF26-30-00-11 (1SBL237001R1100) with CA4-01 each, CA4-10 1 on K1 and 2 on K2; 2 DIN rails (150, 152), 5 end clamps, 6 terminals, distribution block, fuse holders of the PNOZ feed (0.5 A fast with SMBJ24A) and of the PNOZ output contacts, overvoltage cut-off; Siemens 5SY4 breakers 3 x 5SY4106-7, 5SY4110-7, 2 x 5SY4113-7, 5SY4116-7, 2 x 5SY4132-7 with pin busbar and 1 reserved position; F0 holder Blue Sea 5007100; HS100 5R0 F only as the ZLAC regen resistor. Every row: owned by the electrical BOM 7.17-K (v5.3 to come), do not order twice | Architecture E |
| Not to buy (note on the sheet): Gigavac GX11CAB (superseded by ABB AF26-30-00-11), Siemens 3RH2, Finder 55.34 and 80.01, soft-start HS100 5R0 F with its cutout, SafetyHub FB-A and FB-B, all ATO and MIDI blade fuses, GX terminals, CYCLE/MAKE modules, RESET NC block, panel voltmeters; earlier in rev 4.2: SW80A-182 (superseded by ABB AF26-30-00-11), P6KE39CA, HS100 22R, Finder 55.33, old terminals and rail | Architecture E, electrical lead input |
| Electrical cross-check: PNOZ s3, K1, K2, breaker block, fuse holders, overvoltage cut-off, distribution block and rails checked against the model bodies | Architecture E |
| New sheet "Lift boxes and USB": LB-01 to LB-20 with source and ownership | Decision 9, lb42 |
| Fasteners: block "rev 4.2 additions" with model count and difference to order: PT-01 studs for F0 (4 x ISO 10642 M6 x 25, 4 x ISO 4035 M6, 4 x ISO 7089 6, 4 x ISO 10511 M6), rail screws, hub screws, lift box screws and inserts, chain end screws ISO 10642 M6 x 20 (D23). Fastener class unchanged (8.8; DIN 967, ISO 7045, ISO 7046 class 4.8) | rt42 section 7, lb42, D23 |
| Washers of rule 1c: taken from the model when modelled, else from the model report, else a marked placeholder for the coordinator | Decision 1c |
| Cables: C27 now hub to head ZED Mini, upper body only; C49 USB-C at the computer; C40 back face; C42 front port | Decision 10 |
| USB hub row: hub check of decision 11; fallback Coolgear USBG-4U3MLR2 row | Decision 11 |

## 5. Assembly guide (guide24/steps24.py, guide24/guide24.py), output rev 4.2
| Change | Reason |
|---|---|
| 43 steps (was 39). New: breaker block in the front bay (PRELIMINARY placement, fixing to be detailed later); PT-01 rev D studs for F0 on the bench; TW-02 cartridge on the bench (rails R1 and R2, PNOZ s3, K1, K2, fuse holders, overvoltage cut-off, terminals); TW-02 cartridge into the tower; lift boxes split into a bench step (inserts, modules, flashing) and a fitting step | Architecture E, rt42 sections 3 and 7, lb42 section 3 |
| Tower order: TW-01 on the base, PT-01 with 3 x M4 before the battery packs and before TW-02, then F0 on its 4 studs (4 PT-01 holes spare) | rt42 section 7, Architecture E |
| Junction box step: hub check on the delivered unit, fallback, hub on the lid on the bench, cable passage dia 14, lid screws outside the hub footprint, chain end screws M6 x 20 | Decision 11, D23 |
| Wiring 1: USB port allocation (C49 USB-C host, C40 back face, C42 and C26 front) | Decision 10 |
| Wiring 3: traction from the K2 traction pole to the C32 breaker, brakes through the K1 and K2 NO auxiliary contacts; C05 and C06 preliminary | Architecture E |
| Arms and upper wiring: hub ports (head ZED port 1, wrist cameras 2 and 3, port 4 reserved), CAN pins and H/L check | Decision 10, electrical lead input |
| Second page per step "how to do it well": order and why, access and tool path, tools with size, torques, tips, common mistakes, cable route and tie points | Task 4 |
| New pages: USB ports of the computer and the hub; rear tower and breaker block, what sits where | Decisions 8, 10, Architecture E |
| First power-on checklist: PNOZ s3 supply, K2 then K1 on RESET, mirror contacts block a reset, bench checks of Architecture E section 8 before battery-powered motion | Architecture E |
| RESET labelled blue, emergency stops red; render colours RAL 9006 for cover, flanges, front and rear panels, RAL 9005 for the side panels (colours of 14 Dec) | Decisions 14, 15 |
| Step references by key ({s:key}) so that numbers follow the step list; general pages renumbered | Consistency |
| Pictures: re-rendered by the coordinator after the final model run (run41.sh) | Ownership |

## 6. Printing guide (pguide24/pguide24.py) and printed part files (doc24/print24.py)
| Change | Reason |
|---|---|
| Heat-set inserts step by step (check, temperature 230 to 240 C, set, cool, side, torque, rules, mistakes) | Task 3 |
| Caliper checks after printing per part: size on the bed to ISO 2768-c, insert hole diameter and depth, fits from the review | Task 3 |
| Edges: R2 on STR-02 rev C, R1 on the MEC-024-A floor opening | Decision 13, lb42 |
| Page of the printed parts changed in rev 4.2 | Decisions 9, 11, 13; D04, D05, D14, D20, D21, D25, D29 |
| File names: no revision twice, no word cut inside the description (for example UPR-J01-LID_rev_<new rev>_junction_box_lid) | D29 |
| "Changed" marks against the released package rev 4.1 | Revision |

## 7. Electrical drafts (rel24/pkg42/12_Electrical_drafts)
| Change | Reason |
|---|---|
| New: Wiring_step_by_step_rev4.2.md (rear tower bench and robot, lift boxes A and B, UPR-J01 with the emergency stop and the hub, front bay and computer ports), cable by cable with route, surface, fixing, connector, crimp or ferrule, cross-section and test; unknowns marked | Task 5 |
| Rewritten for Architecture E: Wiring_step_by_step_rev4.2.md zone A (rails R1 and R2), zone D (breaker block), checks and unknowns. New Protection_schedule_rev4.2_DRAFT.md replaces the rev24 fuse schedule draft (withdrawn). The other rev24 drafts carry an Architecture E notice at the top and their fuse position names are replaced by the breakers | Architecture E |

## 8. Model (rev24/REV_TABLE_rev4.2.md, rev24/MODEL_FIX_REPORT_rev4.2.md)
One line per changed part is in the revision table of the model owner; the release report lists them again against rev 4.1 and rev 3.0. Architecture E in the model: GX11CAB (superseded by ABB AF26-30-00-11), timer, soft-start resistor, GX terminals, 3RH2 and breaker block 2 removed; rail R1: PNOZ s3, K1, K2; rail R2: terminals, fuse holders, overvoltage cut-off, distribution block; breaker block in the front bay right half. No sheet metal change for Architecture E.

## 9. Coordinator decisions written into this package
| Item | Decision |
|---|---|
| D24 | Accepted as is: the M6 x 25 of the duct cover engages 4.0 mm in the T-slot nut; low load. Noted, no change. |
| D25 | The 4 unused countersinks on ARM-011-3 are named "spare, no fastener" on its drawing. No model change. |
| D30 | Sharp outside corners of the DXF outlines: drawing note "break all outside corners R1.5". No DXF change in this issue. |
| Breaker block, K1 area, PNOZ | PRELIMINARY placement, fixing to be detailed later. |
| Colours | RAL 9006 satin (cover with flanges, front and rear panels, base, corner supports), RAL 9005 matt (side panels), RAL 2004 (inside parts), as decided on 14 Dec. |
| Fastener class | 8.8, DIN 967, ISO 7045 and ISO 7046 class 4.8, as in the BOM. |
| Electrical parts | Owned by the electrical BOM 7.17-K (v5.3 to come). The mechanical BOM lists them for fit and space only: owned by the electrical BOM, do not order twice. |

## 10. Not done in this issue
- No physical test of any kind; no slicer run; no FEA.
- Model corner radii (D30), RD-01 back wall window, lift box A CAN board case turn, WAGO carrier and switch module seat: next round.
- Fixing of the breaker block and of the HS100 regen resistor: to be detailed later.
