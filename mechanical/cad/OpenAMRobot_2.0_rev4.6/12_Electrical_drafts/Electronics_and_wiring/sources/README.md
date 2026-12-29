# Scripts of the electronics layout book and the harness design proposal

Edition: OpenAMRobot 2.0, hardware rev 4.6 issue 7, configuration A1, PRELIMINARY. Working documents, not for building or wiring.
License: MIT (see LICENSE.txt). The scripts are published as they were run. They read the A1 assembly model and the lists of the package and write the two PDFs, the two CSV tables and the pictures of this folder. No commercial cell of the BOM is read or written.

## What you need
| Tool | Version used | License | For |
|---|---|---|---|
| Python | 3.13 | PSF | all scripts |
| vtk | 9.6.2 | BSD-3-Clause | pictures of the model, offscreen |
| numpy | 2.5.3 | BSD-3-Clause | arrays |
| Pillow | 12.2.0 | MIT-CMU | labels, JPEG and PNG |
| PyMuPDF | 2.3 | AGPL-3.0 or commercial, install it yourself | drawing of the diagrams, text checks |
| ReportLab | 5.0.1 | BSD | PDF |
| OCP (CadQuery) | any recent | Apache-2.0 | only `model_to_pkl.py tess` |
| Node.js with `@hpcc-js/wasm-graphviz` | 26.15.1 with 1.32.1 (Graphviz 16.1.2) | MIT, Apache-2.0 | layout of the diagrams, in the place of the program `dot` |
| DejaVu Sans fonts | 4 files | Bitstream Vera license | texts |

## Folders (environment variables)
| Variable | What it names |
|---|---|
| `OAMR_ELEC_BASE` | one working folder; everything is read and written below it: `rend`, `wl`, `ev`, `fonts`, `el`, `hr` |
| `OAMR_NODE`, `OAMR_NODE_MODULES` | the Node program and the folder with the graphviz package |
| `OAMR_MODEL_DUMP` | dump of the A1 assembly STEP: `index.json` (path of names and box of every body) and `b/<i>.brep` |
| `OAMR_MODEL_MESH` | meshes `<i>.npy` (triangles, shape [m, 3, 3]) where they exist already |
| `OAMR_LISTS`, `OAMR_ROUTES`, `OAMR_FAILURES` | folder of the wire list and the label list, cable route list, harness failures list |
| `OAMR_PAPERS`, `OAMR_SOLDER` | folder `12_Electrical_drafts` of the package, table of the solder audit |
| `OAMR_FONTS` | folder with the DejaVu fonts |
| `OAMR_DROP` | optional: pattern of a phrase that is left out of the cells of the wire list |
| `OAMR_CHECKS` | word lists of the text check, one per line: name, pattern, allowed text around a hit, separated by tabs (not part of this folder) |

## Order of the calls
1. Inputs: `inputs.py`, then `bom_cells.py FIRST_EDITION_OF_THE_HARNESS_PROPOSAL.pdf` (type, status and cut cells of BOM v5.5.2 as the first edition printed them; the BOM file itself is not read).
   `links.py` splits every cable end of the wire list by device: where an end cell names two devices, each one gets its own contacts, in the words of the row. Run alone it lists these cables. A changed row stops it.
2. Model: `model_to_pkl.py names`, `model_to_pkl.py tess`, `model_to_pkl.py pack`.
3. Electronics layout book, folder `electronics_book`: `prep.py`, `render.py all`, `clean.py`, `diag.py`, `wiring.py`, `tables.py OUT/tables`, `book.py OUT/book.pdf` (run `book.py` twice, the second run fills the contents page).
   The diagrams: `dotpng.py` takes the layout from Graphviz and draws it. Where the line of another cable stood nearer to a label than its own line, the label moves along its own line to a free place.
4. Harness design proposal, folder `harness_proposal`: `subsys.py`, `build2.py OUT/proposal.pdf`.
   The picture scripts use `spots.py`: it sets the point of a label on a place where the part can be seen and marks a hidden part with an open ring.
5. Web pictures and checks: `export.py OUT`, `check.py OUT`.

`render.py`, `clean.py` and `subsys.py` can be run in parts to keep the memory low, and `views.py` does the zone views, the clean views and the cards in one load of the model: `OAMR_ONLYZ=Z2` (one zone), `OAMR_ONLYV=0,2` (single views), `OAMR_RUN=sub`, `all` or `harn` and `OAMR_ONLY=H3` or a number. `OAMR_DRAFT=1` puts grey fields in the place of missing pictures, for a test of the texts.

## What the scripts do not do
They change no connection, no contact assignment and no safety logic. The safety chain is printed as the wire list gives it. What no source gives is printed as "to confirm by the electrical lead" or "to confirm on the delivered unit".
