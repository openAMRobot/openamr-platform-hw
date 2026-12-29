OpenAMRobot 2.0, aluminium plates, set for the fabricator, package rev 4.6 issue 7, 28 December 2026

Release state
   Released for build: 3 plates: MEC-019 rev G, MEC-022 rev E, MEC-004 rev L.
   Not released: no plate of this set.

What this set is
The 3 machined aluminium plates of the robot as one set. For each plate:
   STEP/           the 3D model, master geometry
   DXF/            the cut contour, 1:1, mm, view from above, origin at datums C (rear edge) and B (right edge); countersinks and chamfers are not in the DXF
   Drawings_PDF/   the drawing, A3, 2 sheets; sheet 2 carries the hole coordinate table from datums C and B
Every plate file is a byte copy of the file of the same name in package rev 4.6 issue 7 (folders 04_Aluminium_plates and 07_Drawings_and_DXF).

Parts (the same rows are in Parts_list_plates.csv)
   MEC-019 rev G   Lift base plate      374 x 140 x 10 mm   1.39 kg   1 per robot   12 holes (8 countersunk, 0 threaded)   unchanged, revision G as in package rev 4.6 issue 6 of 26 Dec 2026   released for build
   MEC-022 rev E   Arch backing plate   228 x 149.6 x 10 mm   0.91 kg   1 per robot   8 holes (0 countersunk, 8 threaded)   unchanged, revision E as in package rev 4.6 issue 6 of 26 Dec 2026   released for build
   MEC-004 rev L   Adapter plate        425 x 100 x 10 mm   1.12 kg   1 per robot   16 holes (10 countersunk, 6 threaded)   CHANGED: revision L replaces revision K   released for build
Material: Aluminium EN AW-6082-T6 or EN AW-6061-T6, plate 10 mm. Finish: None (bare), deburred. General tolerances ISO 2768-mK. No sharp edge or corner: every edge deburred as the drawings say.

What changed against package rev 4.6 issue 6 of 26 Dec 2026: only MEC-004.
   MEC-004 rev L (note of the drawing): Revision L replaces revision K of package rev 4.5. Geometry change: two more countersunk holes, H15 and H16, of the same form as H3, H4, H11 and H12, for the two middle screw channels of the lift column top; the plate is fixed with six screws in place of four. Texts: the tables name the arm post screw ISO 10642 M8 x 30, as the drawing of the arm post MEC-003 does (revision K printed another length); the countersink note states the acceptance; the smallest web is the web at the new countersinks. A plate of revision K already made is reworked and not made again: drill and countersink H15 and H16 as in this drawing on a machine, set up from datums A, B and C, with the plate taken off the robot. Never drill the plate on the robot.
   MEC-019 rev G and MEC-022 rev E: no change. STEP, DXF and drawing are the files of package rev 4.6 issue 6 of 26 Dec 2026, byte for byte (compared by sha256 when this set was built).

Other files
   Machining_notes_aluminium_plates_rev4.6.md   release state of the plates, what changed against the plates made before, machining review and inspection of the first plate
   Parts_list_plates.csv   one row per plate (column release_state: the status of the title block of the drawing)
   manifest_sha256.csv     every file of this folder with size and sha256 (this README included)

Status: Released for build, digital review only, not physically validated. Nothing was machined or measured: the first plate is checked against the drawing and with the mating parts.
