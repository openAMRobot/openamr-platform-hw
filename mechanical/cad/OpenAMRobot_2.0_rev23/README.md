# OpenAMRobot 2.0 mechanical release rev23 (package rev 3.0, issue 2, 14 Dec 2026)

This folder holds the mechanical design files of OpenAMRobot 2.0 at model revision rev23. The files of the earlier platform in the other folders of `mechanical/cad` are unchanged.

Licence: CERN-OHL-P-2.0, see `LICENSING.md` in the repository root.

## Status

CAD and documents only. Nothing in this release has been cut, printed, assembled, powered or measured. Fuse ratings and tightening torques in the documents are proposed values. The stop circuit is not released by the electrical lead: do not power a robot built from these files until it is. No physical test stands behind any statement here; the checks listed below are digital.

## Two compute variants

The robot is built with one of two computers, never both.

- Variant A, the standard build: NVIDIA Jetson Orin on the J401 carrier.
- Option B: NVIDIA Jetson AGX Thor Developer Kit with a DC-DC converter Mean Well DDR-240B-24 on a printed lower panel under the electronics bridge.

## Contents

| Folder | Content |
|---|---|
| `01_Full_assembly` | Full assembly STEP of variant A (3 203 bodies) and option B (3 158 bodies), each zipped because the STEP is above the file size limit of GitHub. Body manifest of both variants. |
| `02_Printed_parts` | 41 print files (STL and 3MF), their STEP and one drawing per part. All parts fit a 256 mm bed with 244 mm as the limit. |
| `03_Sheet_metal_parts` | STEP of the 17 sheet metal part numbers (26 parts). Material DC01, 1.2 mm unless the drawing says otherwise. |
| `04_Aluminium_plates`, `05_Other_made_parts` | STEP of the machined plates, the arm post and the insulating plate. |
| `06_BOM` | Mechanical BOM rev 3.0 with quantities per variant. |
| `07_Drawings_and_DXF` | Drawing (PDF) and flat pattern (DXF) of every sheet metal part and plate, and the complete sheet metal set as one PDF. |
| `08_Assembly_guide` | Assembly guide rev 3.0 (31 steps, step 9 is option B only) and the 3D printing guide. |
| `09_Renders` | Pictures of the model. They show the colour scheme decided on 14 Dec 2026, which is not yet in the drawings and the BOM. |
| `Change_note_rev22_to_rev23.md` | Every added, removed and moved part against rev22. |
| `Traceability_matrix_rev23.csv` | The 54 findings of the design audit of rev22 and their state in rev23. |

## Main changes against rev22

- Electronics bridge ELB-01 rev L: 135 mm clear above the base, two more legs bent from the same sheet, and a flat trapezoidal tongue that carries the LiDAR. The separate LiDAR support, its spacer and shims are removed.
- Everything on the bridge deck sits 4.2 mm higher, the LiDAR 0.7 mm higher.
- Option B for the Jetson AGX Thor under the bridge.
- Lift base joint with four ISO 4762 M8 x 25 screws and wedge-locking washers; a 6 mm hex key is stored in the lift foot cover.
- Base plate R8 with the new hole pattern.

## Checks that were run (digital)

- Interference check of both assemblies: no cable touches a part, no new overlap of made parts against rev22.
- Lift travel 50 to 350 mm: clear.
- 17 flat patterns unfold without overlap; 21 DXF files have closed contours.
- 41 print meshes are closed and fit the bed.
- Fastener counts of the model and of the BOM agree (656 pieces in variant A, 676 in option B).

Not run: slicer, strength or thermal calculation by finite elements, arm sweep, any test on hardware.

## Known open points

- Holes close to bend lines remain on ELB-01 (2), ARCH-01 (28) and BASE-01 (30); the sheet metal shop has to confirm them or ask for a change.
- The LiDAR tongue has no stiffening flange. The hand calculation gives a first natural frequency of about 75 Hz or higher; it is not measured.
- The harness is preliminary and is not part of this folder.
- The colour scheme of 14 Dec 2026 (black side panels, satin cover and front and rear panels, orange parts inside) is not yet in the drawings and the BOM.
