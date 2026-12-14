# OpenAMRobot 2.0: change note rev22 to rev23 (package rev 2.0 to rev 3.0), 13 Dec 2026

Baseline: MMP_00_00_00_000_full_assembly_rev22.step, 3 240 bodies, unchanged and kept. Rev23 is issued as two models from one source:
- MMP_00_00_00_000_full_assembly_rev23_A.step, 3 203 bodies: variant A, Orin on the J401 carrier. This is the standard build.
- MMP_00_00_00_000_full_assembly_rev23_B.step, 3 158 bodies: option B, Jetson AGX Thor Developer Kit with DC-DC converter DDR-240B-24.
The two computers are never fitted together. Body_manifest_variant_A_and_B_rev23.csv lists every body as common, A only or B only.

Reasons: the audit of rev22 (54 findings, see Traceability_matrix_rev23.csv) and the Product Owner decisions of 13 Dec 2026.

## 1. Changed parts
| Part | Old | New | Change |
|---|---|---|---|
| Electronics bridge ELB-01 | rev J | rev L | Clear height under the deck 135 mm (was 130.8). Two front legs, 40 mm wide, bent down from the front edge at Z = +/-144, each with a foot and a rivet nut M5. The notch of rev J in the front edge is closed: straight front edge, and a plain flat trapezoidal tongue for the LiDAR in the plane of the deck (148 mm wide at the edge, 84 mm at the tip, 61 mm long, tip corners R6), without flanges or slots; 4 holes dia 3.4 and 4 holes dia 5.5. Flat 827.8 x 340.9 mm, 7 bends, 10 rivet nuts. Rev K (LiDAR on a stepped shelf) existed for two hours on 13 Dec, was never published and is withdrawn: two bends in series under the LiDAR were harder to make and could tilt it. |
| Base OAMR2-BASE-01 | R7 | R8 | 11 holes closed (7 of the old compute holders, 4 of the LiDAR support). New: 6 holes dia 4.5 for the lower panel, 2 holes dia 5.5 for the bridge legs. |
| Lift foot cover shell LFS-01-A (2 per robot) | rev A | rev B | Two snap seats inside for a 6 mm hex key. |
| Corner supports MMP.05.00.00.001 and .002 | no revision in the name | rev A in the name | Name only. |
| LiDAR junction J-LDR | on the LiDAR support | on the bridge deck behind the LiDAR | Position only. |
| LiDAR adapter plate OAMR2-LDR-04 R1 | on spacer and shims | on the bridge tongue | Position only, 0.7 mm higher. Part unchanged. |

## 2. New parts
| Part | Variant | Description |
|---|---|---|
| LWP-01-L, LWP-01-R rev A | B | Lower panel in two printed halves with a dovetail. Sits on the base with pockets over the rivet nut heads. Thor seat with fences, two clamp posts, two walls with DIN rail (converter and reserve), cable tie anchors. 12 heat-set inserts M4. |
| LWP-02 rev A (2x) | B | Printed clamp over the Thor edge. |
| DIN rail NS 35/7,5, 45 mm (2x) | B | One for the converter, one reserve. |
| Screw ISO 4762 M8 x 25, 8.8 (4x) and Nord-Lock NL8 (4 pairs) | both | Lift base joint through MEC-019 into MEC-022. |
| Hex key 6 mm (2x) | both | Stored in the two shells LFS-01-A. |
| Rivet nut M5 and screw ISO 4762 M5 x 12 (2 each) | both | Feet of the bridge legs. |
| Nut ISO 4032 M3 and spring washer DIN 7980 - 3 (4 each) | both | Under the bridge tongue, on the four M3 x 12 screws of the LiDAR plate. |
| Connector J-CMP (envelope) | both | End of the compute feed C14 behind the bridge. |

## 3. Removed parts
| Part | Reason |
|---|---|
| LiDAR support OAMR2-LDR-01 R4 with 4 rivet nuts, 4 screws, washers | LiDAR now on the tongue of the bridge. |
| LiDAR spacer OAMR2-LDR-02 R4 with 6 heat-set inserts M3, 2 shims OAMR2-LDR-03 R2, 2 screws ISO 7045 M3 x 6 | The LiDAR plate LDR-04 sits directly on the tongue. Shims of 2 mm can be printed again to raise the LiDAR. |
| Thor cradle THB-01, clamp bars THB-02, converter holder DDH-01 with their inserts and screws | Replaced by the lower panel LWP-01 (option B only). |
| Knurled thumb screws DIN 464 M8 x 25 (4x) | Replaced by M8 screws with Nord-Lock. |
| 2 spring washers DIN 7980 - 4 under the base at X 249, Z +/-78 | Had no screw; left from an earlier LiDAR support. |
| Empty assembly node MMP.07.00.00.000 | Its content was the hardware of LDR-01. |
| Variant B only: J401 carrier and its 4 standoffs | Not fitted with the Thor. |

## 4. Moved
All content of the bridge deck (cartridges, boards, connectors, thumb screws, rivet nuts M4) is 4.2 mm higher with the deck. The LiDAR with its plate LDR-04 is 0.7 mm higher, at the same X and Z. Nothing else moved.

## 5. Option B layout
The Thor lies flat on the lower panel, I/O to the front, 20 mm left of the centre line. The converter stands upright on the right DIN rail, 44 mm from the Thor. Reason for the 20 mm: a rivet nut of the right castor stands 10 mm above the base where the converter would be with a centred Thor and 50 mm between them. Free space in front of the Thor I/O face: 40 mm without parts.

## 6. Harness (PRELIMINARY, rev22 numbers)
- Compute feed C14 from the one fuse position F-CMP to connector J-CMP. Variant A: lead C14a to J-PWR-L. Option B: lead C43 to the converter, C44 to the Thor.
- Option B data cables start at the Thor (preliminary routes).
- C02, C03, C04b run clear of the rear tower plate and the corner support. The front stop and reset cables pass inside the new legs. C29f rises in the front shaft. C34 runs under the deck at 150 mm.
- 72 bodies in A (67 cables and bundles, 5 connector envelopes), 75 in B (70 and 5).

## 7. Documents
Every drawing, DXF, STL, 3MF, the BOM, both guides and the sheet metal set are generated again from the rev23 models. New folders: 10_Service, 11_QA (with machine-readable test results), 12_Electrical_drafts, 13_Calculations.
- Material on all sheet drawings: DC01 (EN 10130, 1.0330) or SPCC.
- Datums A, B, C on the sheet drawings.
- Plates, arm post and insulating plate redrawn with the current title block; geometry unchanged.
- Guide: step 9 is option B, step 10 the bridge, step 11 the LiDAR on the tongue, step 12 the cartridges; lid screws 4 and 4; lift base joint with torque; no insulation test voltage, no hot plugging, no temperature check by hand.

## 8. Naming
Every own part has a readable name. Generic names remain only inside purchased models. LFS-01-B, LFS-02 and LFS-03 carry no revision in their names (unchanged parts).
