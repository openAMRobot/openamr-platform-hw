# Machining notes, aluminium plates, package rev 4.6 issue 7

For the maker of the plates. The drawings and the STEP files govern; these notes explain what changed in package rev 4.6 and what to watch when machining. Digital review only: nothing was machined or measured. Release state: all three plates are released for build (section 1). Status of the two changes, MEC-019 revision G (issue 3) and MEC-004 revision L (issue 7): Implemented change (model, drawing, DXF, STEP); Awaiting physical validation (first plates with the lift column and its screws).

## 1. The three plates

| Part | Revision | Size, mm | Mass, kg | Holes | State against package rev 4.5 issue 3 | Release state |
|---|---|---|---|---|---|---|
| MEC-019 Lift base plate | G | 374 x 140 x 10 | 1.39 | 12 (8 countersunk on the lower face) | changed in issue 3: 24 mm longer at the rear and four new holes H9 to H12; replaces revision E | released for build |
| MEC-022 Arch backing plate | E | 228 x 149.6 x 10 | 0.91 | 8 (4 threads STI M8 x 1.25, 4 threads M3) | unchanged, files byte-identical | released for build |
| MEC-004 Adapter plate | L | 425 x 100 x 10 | 1.12 | 16 (10 countersunk: 6 on the upper face, 4 on the lower face; 6 threads: 4 x M4, 2 x M5) | changed in issue 7: two more countersunk holes H15 and H16 on the upper face; replaces revision K | released for build |

Released for build: 3 plates, MEC-019 revision G, MEC-022 revision E and MEC-004 revision L. Not released: none.

Against package rev 4.6 issue 6 only MEC-004 changed. The STEP, DXF and drawing files of MEC-019 revision G and MEC-022 revision E are the files of that issue: nothing changes for a plate made to them. A plate MEC-004 already made to revision K is reworked to revision L (section 5.2).

History of MEC-019: Revision F (350 x 140 x 10 with H9 to H12) was drawn in package rev 4.6 issues 1 and 2, was on hold in issue 2, was not sent to a maker and was never made. Revision G takes its place.

The insulating plate PT-01 is not an aluminium plate and is not covered by these notes; its drawing carries its own hold.

Material of all three: aluminium EN AW-6082-T6 or EN AW-6061-T6, plate 10 mm, bare, deburred. General tolerances ISO 2768-mK. Hole positions of mating patterns +/-0.1 from datums B and C. No sharp edge or corner.

## 2. What changed

### 2.1 MEC-019, revision E to revision G (issue 3)

MEC-019 revision G is 24.00 mm longer at the rear than revision E: 374 x 140 x 10 in place of 350 x 140 x 10. The front edge, the two long edges, the thickness and the material are unchanged. The added length carries no hole. Revision G is used together with the cover OAMR2-COV-01 R9, whose lift cut-out is longer to the rear for this plate.

The plate carries two positions of the lift column. Position BP000 uses the holes H3 to H6 (as on revision E). Position BP050 uses the new holes H9 to H12, which are the pattern H3 to H6 moved 50.00 mm towards the front edge. The column is screwed to one pattern with 4 screws M8 from below; the four holes of the other pattern stay empty. No hole number changed.

Every hole is restated from the datums. Datum A is the lower face, datum B the right edge, datum C the rear edge (drawing, note 3 and sheet 2). Datum C moved 24.00 to the rear with the rear edge, so X from C of every hole is a new number: for H1 to H8 it is the value of revision E plus 24.00. Y from B is unchanged. No hole moved against the front edge or against another hole.

| Hole | X from datum C | Y from datum B | X from datum C on revision E | Size | Mates with |
|---|---|---|---|---|---|
| H1 | 54.00 | 20.00 | 30.00 | dia 9.0 through | MEC-022 below the arch top |
| H2 | 174.00 | 20.00 | 150.00 | dia 9.0 through | MEC-022 below the arch top |
| H3 | 62.00 | 50.00 | 38.00 | dia 9.0 through, countersink 90 deg to dia 17.5 on the lower face | lift column, position BP000 |
| H4 | 286.00 | 50.00 | 262.00 | the same as H3 | lift column, position BP000 |
| H5 | 62.00 | 90.00 | 38.00 | the same as H3 | lift column, position BP000 |
| H6 | 286.00 | 90.00 | 262.00 | the same as H3 | lift column, position BP000 |
| H7 | 54.00 | 120.00 | 30.00 | dia 9.0 through | MEC-022 below the arch top |
| H8 | 174.00 | 120.00 | 150.00 | dia 9.0 through | MEC-022 below the arch top |
| H9 | 112.00 | 50.00 | new hole | the same as H3 | lift column, position BP050 |
| H10 | 336.00 | 50.00 | new hole | the same as H3 | lift column, position BP050 |
| H11 | 112.00 | 90.00 | new hole | the same as H3 | lift column, position BP050 |
| H12 | 336.00 | 90.00 | new hole | the same as H3 | lift column, position BP050 |

The pattern H9 to H12 is a rectangle of 224.00 x 40.00, the same as H3 to H6.

### 2.2 MEC-004, revision K to revision L (issue 7)

MEC-004 revision L has two more countersunk holes, H15 and H16, of the same form as H3, H4, H11 and H12. They serve the two middle screw channels of the moving lift profile: the plate is fixed to the lift column top with six screws DIN 7500 form M M8 x 35 from above, in place of four screws. Size, thickness, material and the holes H1 to H14 are those of revision K; no hole moved and no hole number changed.

| Hole | X from datum C | Y from datum B | Size | Mates with |
|---|---|---|---|---|
| H15 | 98.00 | 50.00 | dia 9.0 through, countersink 90 deg to dia 17.5 on the upper face | lift column top |
| H16 | 272.00 | 50.00 | the same as H15 | lift column top |

Datum A is the lower face, datum B the right edge, datum C the rear edge, as on revision K. The maker works from X and Y of this table. For the assembler: in the model the two holes stand at X -27.00 and X 147.00, both at Z 0.00.

## 3. Machining review of MEC-019 revision G

1. Blank and rear edge. The blank is 374 long (revision E: 350). Datum C is the rear end face and every X is taken from it: machine the rear end face before the holes are placed and set the X zero on it. A program made for revision E, run with its zero on the rear edge of the longer blank, puts every hole 24.00 too near to the rear edge: take the X values of the table of revision G.
2. Countersink depth against the plate thickness. A countersink of 90 deg from dia 9.0 to dia 17.5 is 4.25 deep (half of the difference of the two diameters). In the 10 mm plate 5.75 of straight hole remain: no knife edge, and the remaining hole wall is more than half of the thickness. The same values are measured on the eight countersinks of the model.
3. Depth is the diameter. At 90 deg the rim diameter grows by 0.2 for every 0.1 of depth. The drawing of MEC-019 gives no special tolerance for the countersink, so the general tolerance ISO 2768-m applies to dia 17.5 (class m gives +/-0.2 for sizes over 6 up to 30; this value was not read from an opened copy of the standard in this review: confirm it there). That is a depth window of about +/-0.1 around 4.25. Set the depth from the actual lower face of the plate, not from the machine table.
4. Screw head. The drawing governs: countersink 90 deg to dia 17.5 on the lower face. A 90 deg countersunk head rests in it with the largest diameter d of its cone (17.5 - d) / 2 below the lower face; the head face lies nearer to the face by the height of the rim of the head. The CAD model does not settle the head diameter: its screw body (Screw DIN 7500 form M M8 x 35, measured in this review on the four bodies at H3 to H6) has a head of dia 14.5 with a rim of 0.2, and it is placed with the head face 0.75 below the lower face, which is the seat of a sharp-rimmed head of dia 16.0. The countersink dia 17.5 of the drawing covers both values: the cone of a head of dia 16.0 rests 0.75 below the face, that of a head of dia 14.5 rests 1.5 below it. The head diameter of the delivered screws was not read from a maker document: it is to confirm on the delivered screw. The requirement of the drawing is: no head stands above the lower face, because that face lies on the top sheet of the arch; a head may sit below it. Check on the first plate with one of the delivered screws and a straightedge across the lower face.
5. Distances. Between the countersink rims of the two patterns (H3 to H9, H4 to H10, H5 to H11, H6 to H12): 32.5; between the straight holes: 41.0. Inside the new pattern (H9 to H11, H10 to H12): 22.5 between the rims, the same as H3 to H5. From the rims of H10 and H12 to the front edge: 29.25. From the rims of H9 and H11 to the nearest long edge: 41.25. From the edges of H1 and H7 to the rear edge: 49.5 (revision E: 25.5). The smallest web of the plate stays 17.8 (H1 to H3) and the smallest edge distance stays 15.5 (H1, to the long edge); neither belongs to a new hole. No wall is thin enough to need a special drilling order.
6. Tool access. All holes are square to the faces and go through an open flat plate; no long tool is needed. Proposed order: clamp with the lower face up on a backing plate, centre, drill dia 9.0 through into the backing, countersink 90 deg to dia 17.5 in the same clamping (the tool needs a cutting diameter above 17.5), then turn the plate and break the hole edges on the upper face. In this clamping the plate is seen from below, mirrored against sheet 2 of the drawing: take X from the rear edge C and Y from the right edge B on the part itself, not from the picture. The pattern is symmetric to the long centre line of the plate (Y 50 and 90 of 140), so a mirrored Y still gives the same holes; X must be taken from the rear edge C (item 7).
7. Which end is the rear edge. On revision G the two ends differ. The countersunk holes stand 62, 112, 286 and 336 from the rear edge C and 38, 88, 262 and 312 from the front edge. The plain holes H1, H2, H7, H8 stand 54 and 174 from the rear edge C. The rear end is the end with the wider margin: the first holes stand 54 from the rear edge (plain holes H1 and H7) and 38 from the front edge (countersunk holes H10 and H12). Take the orientation from these values or from the STEP.
8. Deburring and edge break on both faces. Upper face: break the edge of every hole 0.2 to 0.4 and leave no raised burr; the foot of the lift column lies on this face around H3 to H6 or H9 to H12. Lower face: the rim of each countersink is broken lightly and must not be raised above the face; the face lies on the arch. Outline: outside corners broken R0.5 or more, all edges 0.2 to 0.4, as on revision E.
9. Countersunk screws do not float in their holes. The four screws of one pattern centre themselves in the cones, so the 224.00 x 40.00 rectangle of H9 to H12 must be as true as that of H3 to H6. Keep +/-0.1 inside the pattern.
10. Inspection of the first plate: length 374 and width 140; X and Y of all twelve holes from datums C and B; dia 9.0; rim dia 17.5 and 90 deg on the lower face of the eight countersunk holes; straight hole length about 5.75; no burr on either face; one delivered screw in each countersunk hole, head not above the lower face.

## 4. A plate MEC-019 made to revision E: no rework, a new part

A plate MEC-019 made to revision E (or to revision D: revision E was a drawing-only revision of D, the geometry is the same) cannot be reworked to revision G. It is 350 long, revision G is 374 long, and no material can be added at the rear. Revision G is a new part, made from new stock.

How to tell them apart: length 350 with eight holes is revision E or D; length 374 with twelve holes is revision G. A plate of 350 is never marked as revision G, also not when the holes H9 to H12 were added to it. What is done with a plate that exists already is decided by the sender.

Mark the bag of the new plate with part number and revision G (no engraving on visible faces). The plate has no surface treatment.

## 5. MEC-004 revision L: machining review, and rework of a plate made to revision K

### 5.1 Machining review

1. Two faces. H3, H4, H11, H12, H15 and H16 are countersunk on the upper face, H5 to H8 (arm post) on the lower face. The plate is turned once. With the lower face up it is seen mirrored against sheet 2 of the drawing: take X from the rear edge C and Y from the right edge B on the part itself, not from the picture. The two threads M5 tell the edges apart: H9 and H10 stand 15.00 and 57.00 from the rear edge C, and 70.00 from the right edge B, that is 30.00 from the left edge.
2. Countersink. 90 deg from dia 9.0 to dia 17.5: 4.25 deep, 5.75 of straight hole remain, as on MEC-019. The drawing of MEC-004 states the acceptance (note 7): rim diameter 17.5 +/-0.2, measured across the rim on its face, and no countersunk head above that face; a head may sit below it. For the six screws of the lift column top the calculation gives the head top 0.10 to 0.75 below the upper face, depending on the head of the delivered screw (to confirm on the delivered screw). The limit of the drawing of revision K, flush or up to 0.2 below the face, no longer applies.
3. Distances. The rims of the new countersinks stand 5.82 from the rims of their neighbours (H15 from H3 and H11, H16 from H4 and H12). This is now the smallest web of the plate (revision K: 12.5, H5 to H6). Do not go over the rim diameter, and break the rims no more than the deburring of 0.2 to 0.4. The smallest edge distance stays 6.25 (H6, to the front edge).

### 5.2 Rework of a plate made to revision K

A plate MEC-004 already made to revision K is reworked to revision L and not made again (drawing, note 10). How to tell them apart: fourteen holes is revision K (or revision J: revision K was a drawing-only revision of J, the geometry is the same), sixteen holes is revision L.

1. The plate is off the robot. Never drill it on the robot: the open screw channels of the lift profile lie under the two new holes, and chips would fall into the column. On a robot where the plate is fitted, the arms come off first, then the lift-top enclosure, then the plate (replacement instructions, section 26). A robot whose arm post was fitted by issue 5 or an earlier issue is reported to the design team before anything is taken off.
2. Work on a machine, set up from datums A, B and C. A hand drill does not keep the position tolerance of +/-0.1.
3. Check the places before drilling. Each new centre lies on the long centre line of the plate (Y 50.00), midway between its two neighbours, and 12.00 from their common line towards the middle of the plate: H15 at X 98.00 against H3 and H11 at X 86.00, H16 at X 272.00 against H4 and H12 at X 284.00.
4. Drill H15 and H16 dia 9.0 through, then countersink 90 deg to dia 17.5 on the upper face. That is the face with the countersinks of H3, H4, H11 and H12, not the face with those of H5 to H8.
5. Deburr both faces 0.2 to 0.4 and check the two holes as in section 5.3.
6. Mark the bag with part number and revision L (no engraving on visible faces).

The reworked plate is fitted with six screws DIN 7500 form M M8 x 35. A plate of revision K is never fitted again with four screws. Tightening torque into the channels of the lift profile: to confirm by DOLD.

### 5.3 Inspection of the first plate of revision L

Length 425 and width 100; X and Y of all sixteen holes from datums C and B (on a reworked plate: of H15 and H16); dia 9.0; rim dia 17.5 +/-0.2 and 90 deg, six on the upper face and four on the lower face; threads 6H, 4 x M4 (H1, H2, H13, H14) and 2 x M5 (H9, H10); no burr on either face; one delivered screw in each countersunk hole, no head above its face.

## 6. Not part of this review

These notes do not cover the strength of the plate MEC-019 with twelve holes and of the structure under it with the column at position BP050 (calculation papers 13_Calculations/MEC-019_lift_base_plate_BP050_strength.md and 13_Calculations/BP050_support_structure_strength.md of the package rev 4.6) and the clearances of the column at BP050 in the robot (clearance study 13_Calculations/BP050_study_rev4.6.md of the package rev 4.6). They also do not cover the joint of MEC-004 to the lift with six screws, with its open questions to DOLD (calculation paper 13_Calculations/MEC-003_arm_post_fixing_addendum_issue7.md of the package rev 4.6 issue 7, section 3), and the cut-out of the cover OAMR2-COV-01 R9, which is a sheet metal part.
