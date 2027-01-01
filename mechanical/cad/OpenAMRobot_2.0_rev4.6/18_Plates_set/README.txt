OpenAMRobot 2.0, aluminium plates, set for the fabricator, package rev 4.6 issue 8, 30 December 2026

Release state
   Released for build: 3 plates: MEC-019 rev G, MEC-022 rev E, MEC-004 rev L.
   Not released: no plate of this set.

What this set is
The 3 machined aluminium plates of the robot as one set. For each plate:
   STEP/           the 3D model, master geometry
   DXF/            the cut contour, 1:1, mm, view from above, origin at datums C (rear edge) and B (right edge); countersinks and chamfers are not in the DXF
   Drawings_PDF/   the drawing, A3, 2 sheets; sheet 2 carries the hole coordinate table from datums C and B
Every plate file is a byte copy of the file of the same name in package rev 4.6 issue 8 (folders 04_Aluminium_plates and 07_Drawings_and_DXF).

Parts (the same rows are in Parts_list_plates.csv)
   MEC-019 rev G   Lift base plate      374 x 140 x 10 mm   1.39 kg   1 per robot   12 holes (8 countersunk, 0 threaded)   part unchanged, revision G, drawing drawn again   released for build
   MEC-022 rev E   Arch backing plate   228 x 149.6 x 10 mm   0.91 kg   1 per robot   8 holes (0 countersunk, 8 threaded)   unchanged, revision E as in package rev 4.6 issue 7 of 28 Dec 2026   released for build
   MEC-004 rev L   Adapter plate        425 x 100 x 10 mm   1.12 kg   1 per robot   16 holes (10 countersunk, 6 threaded)   part unchanged, revision L, drawing drawn again   released for build
Not in this set: PT-01 rev E, insulating plate, FR4, on hold. It is ordered separately from a supplier that machines plate or PCB base material, after its release.
MEC-022 rev E: process: drill, tap M3, tap STI M8 x 1.25 through for wire thread inserts.
Material: Aluminium EN AW-6082-T6 or EN AW-6061-T6, plate 10 mm. Finish: None (bare), deburred. General tolerances ISO 2768-mK. No sharp edge or corner: every edge deburred as the drawings say.

What changed against package rev 4.6 issue 7 of 28 Dec 2026: nothing.
   MEC-019 rev G: the part does not change, STEP and DXF are the files of package rev 4.6 issue 7 of 28 Dec 2026. Drawing drawn again in issue 8 of package rev 4.6: the note on the process is added, the process is the one of the BOM. No dimension, no hole and no tolerance is changed; revision G stays.
   MEC-004 rev L: the part does not change, STEP and DXF are the files of package rev 4.6 issue 7 of 28 Dec 2026. Drawing drawn again in issue 8 of package rev 4.6: the note on the process is added, the process is the one of the BOM; the M4 screws of the enclosure are named as in the model of issue 8. No dimension, no hole and no tolerance is changed; revision L stays.
   MEC-022 rev E: no change. STEP, DXF and drawing are the files of package rev 4.6 issue 7 of 28 Dec 2026, byte for byte (compared by sha256 when this set was built).

Other files
   Machining_notes_aluminium_plates_rev4.6.md   release state of the plates, what changed against the plates made before, machining review and inspection of the first plate
   Parts_list_plates.csv   one row per plate (column release_state: the status of the title block of the drawing)
   manifest_sha256.csv     every file of this folder with size and sha256 (this README included)

Status: Released for build, digital review only, not physically validated. Nothing was machined or measured: the first plate is checked against the drawing and with the mating parts.
