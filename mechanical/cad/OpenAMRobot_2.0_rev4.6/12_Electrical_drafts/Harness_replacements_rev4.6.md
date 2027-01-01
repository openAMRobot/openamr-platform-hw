Working paper of work package 4 of rev 4.6, state of 31 Dec 2026. Where it differs from the release notes, the open points register or a drawing of this package, those govern.

Verdict: DONE WITH OPEN POINTS. Seven items researched; the charge path, the breakers, the SB50 contact, the CAN board of the first issue (replaced in issue 7, section 6), the Jetson lead and one 7-pole connector pair are verified on maker documents opened today; the flange versions of the Phoenix Contact inverted plugs, the 4-pole, 17-pole and 5.08 mm numbers, the lug type for the BMS leads (4 AWG since issue 4) and a catalogue source for XT30(2+2) leads are NOT verified (maker sites answered HTTP 403) and carry "order number to confirm".

# Harness and loose part replacements, rev 4.6 (work package WP4, harness part)

> Package copy of a working paper of the design team, with its text as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it. Numbers of the form K46-n are decisions of the design team in its decisions record, a project record; the release notes state those that a reader of this package needs. A script, printout or table that the paper names without a folder and that is not found in this package is a file of the working folder, a project record as well. Line numbers that the paper cites are those of the working files; in a package copy the same text can stand a few lines further down.

Cable harness engineer, 20 Dec 2026. Digital review only: nothing here is validated on hardware and nothing is Production-approved. No pipeline file was edited for this paper.

State of this paper: 20 Dec 2026 19:56, with three places reworded on 21 Dec 2026 (section 11) and section 6 brought to package rev 4.6 issue 7 on 28 Dec 2026 (section 17). It was written before the harness of rev 4.6 was built and before the electrical BOM v5.6 proposal was closed. Where it differs from them, these govern: the wire list and the cable list of package rev 4.6 (ends, lengths, routes and cutting state of the harness build of 21 Dec 2026), the electrical BOM v5.6 proposal (order numbers and quantities), the open points register and the release notes. Every cable of this paper stays PRELIMINARY and none is released for cutting.

Basis: the design changes of the owner of the design for package rev 4.6 items 1, 3, 4, 5, 11 and section 3 "Harness and loose parts" (owner decisions, final); BOM 7.17-K v5.4 (text dump bom54__BOM.tsv (project record) and bom54__Harness.tsv); schematic v2 (sch_v2.txt (project record)); cable list cable_table.csv (project record) (the list that spec.py (project record) loads); datasheets_rev45.md (project record); no_solder_proposals.md (project record); dc_distribution_issue3.md (project record) and harness_changes_issue3.md; released wiring documents 12_Electrical_drafts (project record).

Status words used: Verified design / Implemented change / Prototype candidate / Awaiting physical validation. "Verified design" here means: the value was read by me on a maker document and the part fits by that document. It never means a test.

## 0. Maker documents opened in this run (20 Dec 2026) and what could not be opened

| No. | Subject | URL | Result |
|---|---|---|---|
| D1 | Anderson Power SB50 data sheet DS-SB50 REV 9 (2026-0026), 7 pages | https://p1.aprimocdn.net/idealindustries/d7c0a682-e691-4b60-8e76-b3f000737d74/ap-web_product-assets_default_data-sheets_ds-sb50_Original%20file.pdf (linked on https://www.andersonpower.com/product/sb50-standard-housings-black/) | read (text of the PDF) |
| D2 | Phoenix Contact data sheet of 1857935, IMC 1,5/ 7-ST-3,81, printed 12 Apr 2023, 19 pages | https://datasheet.octopart.com/1857935-Phoenix-Contact-datasheet-177353608.pdf (copy of the maker data sheet at a parts index) | read (text of the PDF) |
| D3 | Siemens 5SY4132-7 product data sheet, last modified 10/22/2026 | https://apim.industry.siemens.cloud/ted/datasheet?format=HTML&caller=Mall&mlfbs=5SY4132-7&language=en | read |
| D4 | Siemens 5SY4110-7 product data sheet, last modified 10/22/2026 | https://apim.industry.siemens.cloud/ted/datasheet?format=HTML&caller=Mall&mlfbs=5SY4110-7&language=en | read |
| D5 | Seeed Studio reComputer Robotics J4011, SKU 114110309, product page | https://www.seeedstudio.com/reComputer-Robotics-J4011-p-6504.html | read |
| D6 | Seeed wiki, reComputer Robotics J401 getting started | https://wiki.seeedstudio.com/recomputer_robotics_j401_getting_started/ | read |
| D7 | Waveshare SN65HVD230 CAN Board, SKU 3945, product page and wiki (record of issue 6: this board was replaced in issue 7, section 6) | https://www.waveshare.com/sn65hvd230-can-board.htm , https://www.waveshare.com/wiki/SN65HVD230_CAN_Board | read (the text names no connector) |
| D8 | Waveshare schematic CAN_board.SchDoc, dated 2011/9/5 (record of issue 6: the board of D7) | https://files.waveshare.com/upload/c/c5/SN65HVD230-CAN-Board-Schematic.pdf | read (text layer of the PDF) |
| D9 | Enactic OpenArm cable drawing "Cable:No30" (power extension), 2 pages, pictures | https://raw.githubusercontent.com/enactic/openarm/main/website/assets/file/hardware/bill-of-materials/electrical/power-extension.pdf | read (rendered and looked at) |
| D10 | LCSC listing of Changzhou Amass XT30(2+2)-F.G.B, C19268028 | https://www.lcsc.com/product-detail/C19268028.html | read (distributor listing, not a maker page); the data sheet link https://www.lcsc.com/datasheet/C19268028.pdf returned the title only |

| D11 | Blue Sea Systems drawing "Fuse Block ClassT IP 110-200A", part number 5007100, rev 1 (production release 2017.7.7), 1 sheet | https://d2pyqm2yd3fw2i.cloudfront.net/files/resources/dimensioned_drawing/5007100.pdf | read (text of the PDF) |
| D12 | Blue Sea Systems drawing "M SERIES SWITCH, LOCKING", part numbers 6004 and 6004200, rev 0, sheet 3 of 3 | https://d2pyqm2yd3fw2i.cloudfront.net/files/resources/dimensioned_drawing/6004.pdf | read (text of the PDF): outline and panel holes only, no stud size on this sheet |

| D13 | Weidmueller data sheet "W-Series WPD 100 2X25/6X10 GY", order number 1561910000, catalogue status 24.04.2019, 2 pages | https://assets.dam.weidmueller.com/assets/api/c954cc74-cbdf-4f40-9323-2ff88a77960c/original/DATA_SHEET_WPD-100_EN.pdf | read (text of the PDF): order number, size, 1,000 V, 101 A, the cross-section lists, stripping lengths 17 and 9 mm, screws M6 and M5, torques. Which fields of the table are hatched ("not allowed") is a graphic: carried from the reading of 18 Dec 2026 (datasheets_rev45.md (project record) 4.1) |
| D14 | KamamiLabs KAmod CAN TJA1051 (kamami.pl reference 1202965), maker page | https://wiki.kamamilabs.com/index.php?title=KAmod_CAN_TJA1051 | added for issue 7: read by the senior electronics engineer on 28 Dec 2026, not opened by me |

Carried from rev 4.5 records, not opened again today (each with its URL in the record): Siemens 5ST3730 and 5ST3768 data sheets (datasheets_rev45.md (project record) section 3, opened 18 Dec 2026); the stud data of Blue Sea 6004 (-QS1) from its product page (same file, section 5).

Not opened, with the reason:
- www.phoenixcontact.com: HTTP 403 on the product pages of 1857935 and of the 5.08 mm inverted plug, and on the PDF service. So no Phoenix Contact order number other than those of D2 is verified by me.
- www.bluesea.com (product page 5007100): HTTP 403 today (two requests). The maker drawings D11 and D12 on the maker's file server opened.
- www.klauke.com (cable lugs): HTTP 403. No lug data sheet was opened.
- Parts indexes and distributors tried for the Phoenix numbers (Mouser, TME, Octopart search, Arrow, Galco): no answer or access refused. No search engine was used.
- 8 PDF documents of makers were read (D1, D2, D8, D9, D11, D12, D13 and the LCSC data sheet link).

## 1. CTL-016-01 to 08: front-bay connectors, PCB headers replaced by cable-to-cable pairs

### 1.1 What each connector is today (BOM v5.4 lines 8.12 to 8.19, cable list)

| BOM id | Name | Poles, pitch | Cables and conductors (BOM v5.4 notes) | Load named in the BOM | Plug half on the harness (stays) | Fixed half today: PCB header for soldering on a carrier PCB that does not exist |
|---|---|---|---|---|---|---|
| CTL-016-01 | J-PWR-L | 7, 5.08 mm | C14a 2 x 12 AWG (computer supply, branch -Q14 C10), C73 supplied computer lead | 12 A per contact, 0.2 to 2.5 mm2, AWG 24 to 12 | MSTB 2,5/7-STF-5,08, 1778030 | MSTB 2,5/7-GF-5,08, 1776553 |
| CTL-016-02 | J-RS | 17, 3.81 mm | C29r 14 x 0.25 mm2 shielded (rear sensor insert) | signal | MC 1,5/17-STF-3,81, 1848481 | MC 1,5/17-GF-3,81, 1848410 (made to order) |
| CTL-016-03 | J-FS | 17, 3.81 mm | C29f 14 x 0.25 mm2 shielded (front sensor insert) | signal | MC 1,5/17-STF-3,81, 1848481 | MC 1,5/17-GF-3,81, 1848410 |
| CTL-016-04 | J-LIFT | 7, 3.81 mm | C24 CAN3 + 2 x 0.5 mm2 (lift logic 5 V) | signal, 5 V logic | MC 1,5/7-STF-3,81, 1827758 | MC 1,5/7-GF-3,81, 1827910 |
| CTL-016-05 | J-CAN1 | 7, 3.81 mm | C22 CAN1 2 x 2 x 0.34 mm2 | signal | MC 1,5/7-STF-3,81, 1827758 | MC 1,5/7-GF-3,81, 1827910 |
| CTL-016-06 | J-IO | 7, 3.81 mm | C39 2 x 0.34 mm2 (RESET contact, diagnostic), C86 (Y32 status) | signal | MC 1,5/7-STF-3,81, 1827758 | MC 1,5/7-GF-3,81, 1827910 |
| CTL-016-07 | J-LID | 4, 3.81 mm | C38 2 x 0.75 mm2 (5 V to the LiDAR adapter) | 1.2 A at start | MC 1,5/4-STF-3,81, 1827729 | MC 1,5/4-GF-3,81, 1827884 |
| CTL-016-08 | J-5V | 4, 3.81 mm | C37 4 x 1.5 mm2, 2 poles per polarity | at most 6 A per pole | MC 1,5/4-STF-3,81, 1827729 | MC 1,5/4-GF-3,81, 1827884 |

The numbers in this table are those of BOM v5.4 (its own maker URLs are in the BOM). I did not open the pages of the plug halves (HTTP 403).

### 1.2 Replacement: inverted plugs of the same maker family (Phoenix Contact COMBICON)

Principle: the fixed half is no longer a header on a board. It is an "inverted" plug: pin contacts like a header, screw connection like a plug, on the end of the short lead that goes to the board or module in the cartridge. The maker states the use in words (D2, page 1): "Inverted connector with pin contacts for touch-proof device outputs or free-hanging cable/cable connections".

Verified today on D2 (one type, 7 poles, 3.81 mm):

| Value | IMC 1,5/ 7-ST-3,81, order number 1857935 (D2) |
|---|---|
| Contact | male (pin), inverted; plug-in system COMBICON MC 1,5 |
| Positions, pitch | 7, 3.81 mm |
| Nominal current, nominal voltage | 8 A, 160 V |
| Rated voltage | 160 V (III/3), 160 V (III/2), 320 V (II/2) |
| Connection | screw connection with tension sleeve, slotted screw; tightening torque 0.22 to 0.25 Nm; stripping length 7 mm |
| Conductor | solid 0.14 to 1.5 mm2; flexible 0.14 to 1.5 mm2; AWG 28 to 16; flexible with ferrule without plastic sleeve 0.25 to 1.5 mm2; flexible with ferrule with plastic sleeve 0.25 to 0.5 mm2 |
| Lock, flange | "locking: without", "mounting flange: without" |
| Size | width 27.46, height 11.1, length 18.45 mm |
| Mating plug of the range MC 1,5/..-ST named in the same sheet | MC 1,5/ 7-ST-3,81, order number 1803620 (female, 8 A, 160 V, screw connection, "locking: without") |
| Coding | CP-MSTB coding profile, order number 1734634: "is inserted into the slot on the plug or inverted header, red" (accessory list of D2) |
| Strain relief | KGG-MC 1,5/ 7 cable housing, order number 1834398 (pitch 3.81 mm, 7 positions) |

Findings that follow from D2:
1. A verified cable-to-cable pair exists for 7 poles: MC 1,5/ 7-ST-3,81 (1803620) with IMC 1,5/ 7-ST-3,81 (1857935). This pair has no lock and no flange: it holds by contact friction only.
2. The plug of BOM v5.4, MC 1,5/7-STF-3,81 (1827758), has a screw flange. The flangeless inverted plug 1857935 gives its two screws nothing to screw into, and D2 does not list 1827758 among its mating parts (the sheet lists flangeless plugs only; its derating diagram is headed "MCV(W/R) 1,5/...-STF-3,81 with IMC 1,5/...-ST-3,81"). So 1827758 with 1857935 is not a locked pair.
3. The inverted plug with a threaded flange, type key IMC 1,5/..-STGF-3,81, is the half that a ..-STF plug screws to. Rev 4.5 saw this type key in listings only; I could not open any maker document of it today. Its order numbers are not verified.
4. Ferrules: 1.5 mm2 (C37) and 0.75 mm2 (C38) enter the 3.81 mm terminals only with ferrules without a plastic sleeve (with sleeve the printed limit is 0.5 mm2).

Chosen parts per connector:

| Connector | Plug half (socket contacts, harness side) | New fixed half (pin contacts, screw connection, on the lead of the cartridge side) | Lock | Rating of the pair | Wire range | Status |
|---|---|---|---|---|---|---|
| J-LIFT, J-CAN1, J-IO (7 poles, 3.81 mm), choice A | MC 1,5/ 7-STF-3,81, 1827758 (BOM v5.4, stays) | IMC 1,5/ 7-STGF-3,81, inverted plug with threaded flange; order number to confirm on the maker page | screw flange, two screws | 8 A, 160 V expected from the family; to confirm on its data sheet | as D2 expected; to confirm | Prototype candidate; not a drop-in until its data sheet is read |
| J-LIFT, J-CAN1, J-IO, choice B (verified today) | MC 1,5/ 7-ST-3,81, 1803620 (replaces 1827758) | IMC 1,5/ 7-ST-3,81, 1857935 | none; needs a tie or clip across the pair, plus KGG-MC 1,5/ 7 (1834398) as strain relief | 8 A, 160 V (III/2) (D2) | 0.14 to 1.5 mm2, AWG 28 to 16 (D2) | Verified design for the electrical data; Awaiting physical validation for retention under vibration |
| J-LID, J-5V (4 poles, 3.81 mm) | MC 1,5/ 4-STF-3,81, 1827729 (BOM v5.4, stays) | IMC 1,5/ 4-STGF-3,81 (with flange) or IMC 1,5/ 4-ST-3,81 (without); order numbers to confirm on the maker page | as above | 8 A, 160 V expected from the family (D2 is the 7-pole sheet of the same range); to confirm | to confirm | Prototype candidate |
| J-RS, J-FS (17 poles, 3.81 mm) | MC 1,5/17-STF-3,81, 1848481 (BOM v5.4, stays if a 17-pole inverted plug exists) | IMC 1,5/17-STGF-3,81 or IMC 1,5/17-ST-3,81: existence not shown by any document I opened (D2 shows the range tested with 16 positions) | - | - | - | Prototype candidate, pole count not confirmed. Nearest options if no 17-pole inverted plug is sold: two pairs of 8 and 9 poles of the same range per connector (the different pole counts also code them), or one 16-pole pair if the electrical lead confirms that 16 poles carry the 14 cores and the shield |
| J-PWR-L (7 poles, 5.08 mm) | MSTB 2,5/ 7-STF-5,08, 1778030 (BOM v5.4, stays) | inverted plug of the range COMBICON MSTB 2,5 with screw connection and threaded flange, type key IC 2,5/ 7-STGF-5,08; no document of this type was opened; order number to confirm on the maker page | screw flange | 12 A per contact, 0.2 to 2.5 mm2, AWG 24 to 12 are the values of the plug in BOM v5.4; the inverted half: to confirm | to confirm | Prototype candidate. Fallback already read in rev 4.5: panel feed-through header DFK-MSTB 2,5/ 7-GF-5,08 with flat pins 2.8 x 0.8 for crimped receptacles (read on the 9-pole type 0710099: 12 A, 320 V; order number for 7 poles to confirm); crimp, no solder, but no screw termination |

Coding: one coding profile CP-MSTB 1734634 per pair, in a different pole position on each look-alike pair (J-RS and J-FS; J-LIFT, J-CAN1 and J-IO; J-LID and J-5V), as BOM line CTL-016-K asks. D2 confirms the profile for the 3.81 mm inverted plug. How the mating half is prepared at the coded position (the maker's assembly note) was not opened: to confirm on the maker page. For J-PWR-L (5.08 mm) no look-alike exists in the front bay.

Rules that stay from BOM v5.4: ferrules on every conductor; never plug or unplug under load.

Consequence for the cartridge: no carrier PCB. Each fixed half hangs on a short lead and needs a holding point (tie base or clip) on the cartridge ELP-R; the model needs the envelopes (7 poles: 27.46 x 11.1 x 18.45 mm for the inverted half, D2; the other sizes: to confirm).

What blocks the open numbers: the Phoenix Contact site (HTTP 403 on the requests of the design team). Proposed owner: procurement manager (WP7) or the coordinator with a browser: open the pages of IMC 1,5/ 4-STGF-3,81, IMC 1,5/ 7-STGF-3,81, IMC 1,5/17-STGF-3,81 and IC 2,5/ 7-STGF-5,08, read order number, mating list, current, voltage and wire range.

## 2. J-ARM leads and the Jetson supply lead

### 2.1 J-ARM-L and J-ARM-R (BOM v5.4 lines 8.21 and 8.21.1)

Today: female plug Changzhou Amass XT30(2+2)-F.G.B (LCSC C19268028) with solder cups, a 16 AWG pigtail of at most 0.3 m soldered by us, and a crimped step-down splice from the 6 mm2 chain cores (lines J-ARM-L/R and J-ARM-PT).

Maker and kit data read today:
- D10: "Connector XT30(2+2)-F.G.B Female Plug Power + Signal Connector Solder Type Gold Plated Black". The connector exists as a solder type only in this listing; I found no screw or crimp version (same result as rev 4.5, case S-2).
- D9, drawing "Cable:No30" of the arm kit: U0 = XT30(2+2)-F.G.B, U1 = XT30(2+2)PB-M.G.B, power cores "AWG22 BLACK" on PIN- and "AWG22 RED" on PIN+, signal cores "AWG26 BLACK" and "AWG26 RED" on pins 3 and 4 with the note "If possible, twist these two wires.", "length :600mm".
- Ratings of the connector (15 A rated, 20 A at 16 AWG, signal 1 A, no latch, 100 mating cycles) are the note of BOM v5.4 line 8.21. The Amass data sheet was not readable today: no maker document is on record. Rated current of the 16 AWG lead and of the XT30(2+2) power contacts behind the 13 A breakers -Q15 and -Q19 (cables C07 and C09): to confirm by the electrical lead.

Replacement (solderless for us): buy the lead with the plug fitted by the supplier.

| Property | Value | Source |
|---|---|---|
| Connector | Amass XT30(2+2)-F.G.B, female, mates the XT30(2+2)PB-M.G.B of kit cable No30 | BOM v5.4 line 8.21, D9, D10 |
| Power cores | 2 x 16 AWG (1.31 mm2), red and black, fine-strand, insulation at least 105 deg C | BOM v5.4 line 8.21.1 |
| Length | 300 mm | BOM v5.4: pigtail at most 0.3 m |
| Pins 3 and 4 | not wired (arm CAN runs in kit cable No24) | BOM v5.4 line 8.21 |
| Free end | stripped; ferrule 1.5 mm2 crimped by us or by the supplier | - |
| Joint to the 6 mm2 cores of C07 and C09 | lever splicing connector WAGO 221-612 (0.5 to 6 mm2), proposal N-04 of rev 4.5; its place is still open (not placed in the model) | no_solder_proposals.md (project record) N-04 |
| Quantity | 4 per robot (2 fitted, 2 spare) | BOM v5.4 line 8.21 |
| Source | 1: the arm kit supplier, ordered with the kit (the same plug as end U0 of his cable No30); 2: a cable contract shop with the Amass part. No catalogue item with a maker page was opened today | to confirm by procurement (WP7) |
| Status | Prototype candidate | - |

For the electrical lead, as a fact and not as a harness change: kit cable No30 behind our J-ARM is drawn with AWG22 power cores (D9), while our branch in front of it is 6 mm2 and 16 AWG behind the 13 A breakers -Q15 and -Q19. Whether the AWG22 cores of the kit cable are protected for that: to confirm by the electrical lead with the arm kit maker.

### 2.2 Jetson supply lead (BOM v5.4 line 8.06, EB-017; cable C73)

"As supplied" means the lead that is in the box of the reComputer Robotics J4011:
- D5, part list of SKU 114110309: "XT30 to DC cable x1". Carrier board data, D5 and D6: "19-54V XT30(2+2) (XT30 to 5525 DC Jack Cable included)".
- Length and wire gauge of this lead are printed on neither page: to confirm on the delivered unit. No power adapter is in the part list.

Use: the XT30 end is factory fitted and goes into the J4011 unchanged. The 5525 jack end is cut off and the two cores get crimped ferrules into the fixed half of J-PWR-L (as BOM v5.4 line 8.06: core size at least 0.5 mm2 and pin-out to check before the first power-up). No soldering. Status: Verified design for "a factory lead exists and is included"; Awaiting physical validation for gauge, length and pin-out.

State of issue 8: closed (open points register OP-80). The second XT30(2+2) socket of the J4011 is live: it stays empty, and no arm lead goes into it. The computer gets one lead, C73: Seeed Studio BCCA4009 (100003495), 16 AWG with two CAN wires, 0.3 m, one plug cut off; it takes the place of the lead that comes with the computer. Pins at the J4011: 1 plus, 2 minus, 3 CANH, 4 CANL. The arm L CAN cable C45 is joined to the two CAN wires of C73 with a 4-way plug; the poles of this plug have other numbers: 1 = CANH, 2 = CANL, 3 = shield (wire list row C45). Record of issue 7: The arm L CAN lead on the second XT30(2+2) socket of the J4011 (pins 3 and 4 only, cable C45) needs the same plug type: it is bought with the J-ARM leads from the same source, with only pins 3 and 4 wired (2 x 26 AWG as on D9). Status: Prototype candidate.

## 3. Charge path: SB50 inlet, breaker -Q17, tap on the battery side of -QS1

HOLD: no SB50 plug is bought or fitted from this paper before one colour set is confirmed. The list of the electrical lead of 29 Dec 2026 uses another set (charging red, left arm blue, right arm grey). Housings of one colour mate: with mixed sets the charger plug fits an arm connector.

### 3.1 Parts

| Part | Data read | Source | Status |
|---|---|---|---|
| Charge inlet PWR-019: Anderson SB50 housing, 2 poles, genderless; colours 992 grey, 992G1 red, 992G2 black, 992G4 blue, 992G5 yellow, 992G6 green, 992G7 orange ("-BK" bulk); black and grey have the same key and intermate | UL 1977: 600 V; wire-to-wire 120 A with 6 AWG; hot plug rating up to 50 A; -20 to 105 deg C; wire contacts for 16 to 6 AWG | D1 | Verified design; colour and key still to choose (must differ from R-PWR-L and R-PWR-R) |
| Wire contact 5915 (bulk 5915-BK) | "12 to 10" AWG, "4 to 6" mm2, mating force "High", silver plated, barrel bore 0.14 in = 3.56 mm (contact table); the tooling table of the same sheet gives "10 to 12" AWG as "5.3 to 3.3" mm2 | D1 | Verified design for 12 AWG and 10 AWG |
| How 5915 is terminated | "Contact Termination Methods: Crimp: Wire Contacts; Hand Solder: Wire and PCB Contacts". We use crimp only. Tools for 5915: hand tool 1309G4, or pneumatic tool 1387G1 with die 1388G7 and locator 1389G6, single crimp. Note 3 of the sheet: "Use Anderson Power recommended tooling only." | D1 | Verified design |
| Charger lead 12 AWG (Daly charger, bare-end DC lead) with the mating SB50 (SB50-MATE, same colour as the inlet) and 2 x 5915 | 12 AWG is inside the printed range of 5915 | D1; BOM v5.4 lines 1.07, 1.08 | Verified design; Awaiting physical validation (pull test of the crimp) |
| Breaker -Q17, Siemens 5SY4132-7 | "Miniature circuit breaker 230/400 V 10kA, 1-pole, C, 32 A, D=70 mm"; DC: rated 60 V, maximum 72 V; breaking capacity at DC according to IEC 60947-2: 15 kA; conductor solid or stranded 0.75 to 35 mm2, finely stranded with end sleeve 0.75 to 25 mm2, AWG 18 to 4; torque 2.5 to 3.5 Nm; 18 x 90 x 76 mm, DIN rail | D3 | Verified design |
| -F0 holder Blue Sea 5007100 | "1/4"-20 STUDS ACCEPT 1/4" OR M6 RING TERMINALS", "SERRATED FLANGE NUTS - USE 7/16" SOCKET", "MAXIMUM TORQUE: 72 in-lb [8.1 Nm]" | D11 | Verified design: ring lugs with an M6 hole fit the studs of -F0 (C01, C02; the tap C99 only if the electrical lead names this stud) |
| -QS1 Blue Sea 6004 | terminal studs 3/8 in-16 (M10), tinned copper, stud length 7/8 in (22 mm) | product page as recorded in datasheets_rev45.md (project record) section 5 (opened 18 Dec 2026; page HTTP 403 today; drawing D12 shows no stud) | carried: ring lugs with an M10 hole (C02, C03, and the tap) |
| Negative stud bar Blue Sea 2127 | 4 studs 5/16 in | BOM v5.4 line 1.05; rev 4.4 record | carried |

Point to settle before the inlet wires are cut: C11 and C13 are 6 mm2 in schematic v2 ("C13 6 mm2"). The contact table of D1 prints 4 to 6 mm2 for 5915, its tooling table prints 5.3 mm2 as the top, and the barrel bore is 3.56 mm. A fine-strand 6 mm2 conductor must be checked against that bore on the data sheet of the chosen wire and with a test crimp (check V-12b of BOM v5.4). If it does not enter: contact 5952 (8 AWG, 8.4 mm2, bore 4.83 mm, D1) is the next size and is too large for 6 mm2 without the maker's word: to confirm by the electrical lead. Awaiting physical validation.

### 3.2 Cables that the decision adds or changes

| Cable | From | To | Cross-section | Terminals | Length | State |
|---|---|---|---|---|---|---|
| C99: charge tap | battery side of -QS1 between -F0 and -QS1 (node P0). Tap stud (stud of -QS1 on the -F0 side, 3/8 in-16, beside the lug of C02, or load stud of -F0, 1/4 in-20): to confirm by the electrical lead | -Q17 line side | to confirm by the electrical lead: no maker document on record for this conductor; it is protected by -F0 (110 A) only and is at pack voltage with -QS1 off (the rest of the charge path is labelled "C13 6 mm2" in schematic v2) | ring lug for the stud that the electrical lead names; ferrule at -Q17; sizes follow the cross-section | to confirm by the electrical lead: not routed, not measured. -Q17 keeps its place in the breaker row of the front bay (K46-4), so the tap runs from the rear tower to the front bay. BOM v5.4 held this tap to a cut of at most 170 mm (sheet Harness, row C13) | new; mark: build only after written confirmation by the electrical lead (K46-2) |
| C11 / C13 | -Q17 load side | SB50 inlet, plus contact | 6 mm2 (schematic v2 sheet 8) | ferrule 6 mm2 at -Q17; SB50 contact 5915, crimped (test crimp, 3.1) | from the model; -Q17 keeps its place in the breaker row (K46-4), so the route of issue 3 holds | ends unchanged, source of -Q17 changed; both rows keep their mark |
| U19 | SB50 inlet, minus contact | negative stud bar 2127; the stud is to confirm by the electrical lead (BOM v5.4, sheet Harness, row C11: "C11- to stud bar stud 4") | 6 mm2 (BOM v5.4, sheet Harness, row C11) | SB50 contact 5915, crimped; ring terminal at the bar: to confirm by the electrical lead (the bar has 5/16 in studs, BOM v5.4 line 1.05) | no body in the model | inlet contact defined; landing on the bar open as before |
| C61 (group) | - | -Q17 line side | - | - | - | the wire of the group to -Q17 is dropped: -Q17 is no longer fed from the node after -QS1 |
| charger lead (off-board) | charger 27.6 V | SB50 mating plug | 12 AWG (owner decision item 5) | 2 x 5915, hand tool 1309G4 | as delivered by the charger maker | not a robot cable |

Note, issue 8, place of -Q17 in the rows C99 and C11 / C13: up to issue 7 -Q17 stood in the breaker row of the front bay (decision K46-4). In issue 8 it stands with -Q16, -Q18, -Q19 and -Q20 on the bracket XB-01 in the arch (PRELIMINARY). What the two rows say about the place of -Q17 and about the routes is the state before issue 8; the routes of issue 8 stand in the cable route list. No connection changes.

Lug part numbers: none chosen. No lug data sheet could be opened today (section 0). Required properties: tinned copper ring lug, closed barrel, for 6 mm2 fine-strand, hole for the stud named above, crimped with the die of the lug maker. To confirm by procurement with the lug data sheet (BOM line EB-020).

Position of -Q17 (decision K46-4): -Q17 keeps its place in the breaker row of the front bay, where schematic v2 draws it. The tap is then a long wire behind -F0 only; its cross-section and its length are to confirm by the electrical lead (the terminal of -Q17 takes up to 25 mm2 with a ferrule, D3). Schematic v2 itself says: "front-bay -Q17 position and QS1 state while charging to confirm" (sheet 1, note 3). This team names no cross-section and adds no logic to the charge path.

Note, issue 8: -Q17 stands with -Q16, -Q18, -Q19 and -Q20 on the bracket XB-01 in the arch (PRELIMINARY; up to issue 7 in the front bay, decision K46-4).

## 4. Daly BMS leads (cables C04a and C04b, BOM v5.4 lines 1.02 and 8.01.2)

| Lead | Cable id | Gauge | Length | Lugs | Ends |
|---|---|---|---|---|---|
| P- | C04b | 4 AWG (7 AWG up to issue 3) | 700 mm (BOM v5.4 asked 750 mm; owner decision item 5 of rev 4.6: 700 mm) | BMS end: stud size M6 or M8, open with the electrical lead (the supplier data and a second written source disagree; open points register OP-342); bar end M8 (BOM v5.4 line PWR-017) | BMS P- to the negative stud bar 2127 (studs 5/16 in) |
| B- | C04a | 4 AWG (7 AWG up to issue 3) | 200 mm | pack end M6 (BOM v5.4 line PWR-002, requested there for the 7 AWG lead: to confirm by the electrical lead for the 4 AWG lead); BMS end: stud size M6 or M8, open with the electrical lead (the supplier data and a second written source disagree; open points register OP-342) | pack minus (tray terminal) to BMS B- |

- Issue 4 (24 Dec 2026): both leads are 4 AWG, upgraded from 7 AWG to suit the 110 A fuse -F0. Source: supplier data of 22 Dec 2026 (Daly) (passed on by the owner of the design on 23 Dec 2026; the file is not in the workspace). The NTC lead 1000 mm and the balance lead 1000 mm are included with the BMS. The terminal at the BMS end is not picked by this team: M6 or M8 stays open. Also open with the electrical lead: the insulation temperature rating of the 4 AWG leads, and whether the CAN lead comes with the BMS (RS485 is not used).
- 4 AWG is 21.15 mm2 by the definition of the gauge (diameter 5.189 mm solid; my arithmetic, not a maker value). No lug data sheet was opened for this conductor, so no lug type is chosen by us.
- Decision for the build: the two leads are bought from Daly with both lugs fitted (pre-terminated by the supplier). The order text must give: 4 AWG, 700 mm (P-) and 200 mm (B-), ring lugs fitted; bar end M8; pack end M6 (to confirm for the 4 AWG lead); BMS end M6 or M8, which the electrical lead must settle before the order text is closed; closed-barrel tinned copper lugs, crimped. We do not crimp them. Status: Prototype candidate.
- Check on delivery (to confirm on the delivered unit): hole diameters against the studs (BMS terminals: M6 or M8, open with the electrical lead, the supplier data and a second written source disagree, open points register OP-342; bar studs 5/16 in = 7.94 mm), palm width against the neighbouring lug on the bar, lug marking, pull test, outer diameter of the wire (the cable list has "OD and lug: to confirm on the delivered unit").
- Fallback if Daly cannot fit the M8 lug: a cable contract shop re-terminates the lead with a lug that its own tooling is qualified for on this conductor. Never by our assemblers.
- The 700 mm must cover the modelled route of C04b with the slack rule of the cable table: to check after the placement (the builder writes "length needed against length supplied").

## 5. Power distribution: WPD 100 and the pin busbar; Blue Sea 2301 and 2304 leave

State in issue 8: the feed block -X1 is the Weidmueller WPD 230 2X50/2X50 BN (2502610000) by the BOM v5.8 of the electrical lead of 29 December 2026. This section is the record of the choice of issue 4 for the WPD 100; where it differs, the wire list of issue 8 holds.

### 5.1 Data of the parts (WPD 100: D13, read again today, hatched fields as read on 18 Dec 2026; 5ST3730 and 5ST3768: carried from datasheets_rev45.md (project record) section 3; breaker terminal: D3, D4)

| Part | Data |
|---|---|
| Weidmueller WPD 100 2X25/6X10 GY, 1561910000 (data sheet https://assets.dam.weidmueller.com/assets/api/c954cc74-cbdf-4f40-9323-2ff88a77960c/original/DATA_SHEET_WPD-100_EN.pdf) | one potential; 2 points 25 mm2 and 6 points 10 mm2; rated current 101 A (1 x 25 mm2), 1000 V; 30.2 x 55.4 x 49 mm, terminal rail mounting. Points 25 mm2: stranded or solid copper 25, 16, 10, 6, 4, 2.5 mm2 at 3 Nm; finely stranded with ferrule 16, 10, 6, 4, 2.5, 1.5 mm2 (25 mm2 with ferrule is hatched: not allowed); stripping length 17 mm, screw M6. Points 10 mm2: stranded or solid 10, 6, 4, 2.5, 1.5 mm2 at 2 Nm; finely stranded with ferrule 6, 4, 2.5, 1.5 mm2 (10 mm2 with ferrule not allowed); stripping length 9 mm, screw M5. Short-circuit withstand: not printed |
| Siemens 5ST3730 | pin busbar 10 mm2, 63 A, 12 pins at 18 mm, 213 x 13 x 4 mm, can be cut, end caps; DC rating not printed (owner accepted as a known risk at 24 V DC, up to 63 A) |
| Siemens 5ST3768 | infeed terminal 25 mm2, short; conductor solid or stranded 6 to 25 mm2; finely stranded with end sleeve 4 to 16 mm2; torque 1 to 2 Nm; 38.2 x 17 x 17.7 mm; where it sits on the bar and which way the conductor leaves: to confirm on the delivered unit |
| Siemens 5SY4 breaker terminal | 0.75 to 35 mm2 solid or stranded, 0.75 to 25 mm2 finely stranded with end sleeve, 2.5 to 3.5 Nm (D3, D4); "combined terminal" at top and bottom (5SY4125-7 sheet, rev 4.5 record) |

### 5.2 Which cables end there (nodes unchanged against schematic v2 and issue 3; hardware of the nodes changed by owner decision item 1)

One statement of the pin busbar form, valid for this whole paper and for the tables of the harness: the breaker row carries the Siemens pin busbar 5ST3730 with the feed terminal 5ST3768 (the form of the text of the design brief). The pin cut positions and the separation of the nodes at -Q17 and -Q18 are to confirm by the electrical lead. This team names no piece length and no cut position.

Nothing is moved in this release: the cables C61 and C64 land on the feed terminal 5ST3768 as drawn, and no connection, contact assignment or logic of the safety circuit is changed. The proposal (feed of the pin busbar through the line terminal of the first breaker, 5ST3768 dropped) is a question to the electrical lead; if he accepts it, the landing point of C61 and C64 moves to the line terminal of the first breaker in a later release, and he says with his answer whether that is a change of a connection of the circuit. The question is point L-44 of the questions to the electrical lead (open points register OP-331).

| Cable | Node | From | To | Cross-section and ferrule that fit the printed ranges | State |
|---|---|---|---|---|---|
| C03 | P1, battery plus after -QS1 | -QS1 stud on the load side (3/8 in-16), ring lug 25 mm2 M10 | WPD 100, 25 mm2 point 1 | 25 mm2 fine-strand with a ferrule is outside the printed range of the WPD 100 (16 mm2 is the top with a ferrule). Open: see 5.3 point 1 | end changed (was the 1/4 in stud of the 2301) |
| C61 | P1 | WPD 100, 25 mm2 point 2 | feed terminal 5ST3768 of the pin busbar 5ST3730 on the breaker row (form: statement above) | 16 mm2 fine-strand with ferrules 16 mm2 at both ends is inside both printed ranges (WPD 100: up to 16 mm2 with ferrule; 5ST3768: 4 to 16 mm2 with end sleeve). Ferrule length for the 17 mm stripping length of the WPD 100: to choose on the ferrule data sheet. Size: to confirm by the electrical lead | changed: one feed wire again, as in issue 2 ("feed block to bar feed terminal"), in place of the seven single wires of issue 3 |
| C77 | P1 | WPD 100, one 10 mm2 point | -Q18 line side | 6 mm2 fine-strand with ferrules 6 mm2 (top of the WPD 100 output range with ferrule; -Q18 is C25) | from-end changed (was a screw of the 2301) |
| C64 | P2, plus after -K2 main pole 6 | -K2 main pole 6 (one conductor, as drawn) | feed terminal 5ST3768 of the pin busbar 5ST3730 over -Q19 and -Q20 (form: statement above) | size to confirm by the electrical lead (5ST3768: 4 to 16 mm2 with end sleeve) | to-end changed (was the stud of the 2304) |
| C97, C98 | P2 | 2304 screws | -Q19, -Q20 line sides | - | removed: the pin busbar over -Q19 and -Q20 takes their place |
| C99, charge tap (3.2) | P0, battery plus before -QS1 | -QS1 battery side, tap stud to confirm by the electrical lead | -Q17 | cross-section and length: to confirm by the electrical lead | new; fed from node P0, not from the bar |

Five 10 mm2 points of the WPD 100 stay free.

### 5.3 Open points of this distribution (owner: the electrical lead, unless written otherwise)

1. C03 at the WPD 100: a 25 mm2 fine-strand conductor with a ferrule is not allowed by the data sheet. Ways out: a stranded (not fine-strand) 25 mm2 conductor without a ferrule (inside the printed range); or 16 mm2 with a ferrule (BOM v5.4 line 8.01.1 rejected 16 mm2 for the conductors behind -F0: no margin against 110 A). Decision needed before C03 is cut.
2. Load on the bar: the rated currents of -Q11 to -Q16 add up to 73 A (6 + 6 + 6 + 10 + 13 + 32) against the 63 A of the bar; with -Q18 on the bar as well it would be 98 A. I keep -Q18 on its own wire C77 for that reason. The real load sum must stay under 63 A: to confirm with the power calculation.
3. Pin cut positions of the bar and the separation at -Q17 and -Q18: to confirm by the electrical lead (statement in 5.2). -Q17 stays in the row (K46-4) and is fed from node P0, -Q18 from node P1 by its own wire C77.
4. Three nodes stand side by side on the row: P1 on the bar, P0 on the line terminal of -Q17, P1 on -Q18, P2 on the bar from -Q19 (for P1 and P2 as in issue 3, dc_distribution_issue3.md note 6; P0 is new). Separation (gap, end caps, barrier): to confirm by the electrical lead.
5. In issue 8 the WPD 230 sits on XB-01 rev D with a 35 x 7.5 rail of 152 mm (PRELIMINARY). On which side of the breakers the bar runs and where the feed terminals sit: to confirm on the delivered unit, then the routes.

### 5.4 Every harness row and connector of rev 4.5 issue 3 that names Blue Sea 2301 or 2304

Cable rows (cable_table.csv (project record); released Wire_list_rev4.5_A1.csv and _B1.csv, lines 5, 39, 42, 44, 45, 46, 63; Wire_list_rev4.5.md, 27 lines):

| Row | Text in issue 3 |
|---|---|
| C03 | to: DC bus bar P1, "Blue Sea 2301, stud 1/4 inch at the -Z end" |
| C61 | from: DC bus bar P1, "Blue Sea 2301, 7 screws #8-32"; to: -Q11 to -Q17, line side |
| C77 | from: DC bus bar P1, "Blue Sea 2301, screw #8-32"; to: -Q18 |
| C64 | to: DC bus bar P2, "Blue Sea 2304, stud #10-32 at the -Z end" |
| C97 | from: DC bus bar P2, "Blue Sea 2304, screw #8-32"; to: -Q19 |
| C98 | from: DC bus bar P2, "Blue Sea 2304, screw #8-32"; to: -Q20 |
| U23 | "replaced by C61, C64, C77, C97, C98" |

Connectors and terminals: device "DC bus bar P1" (2301 with cover 2715): stud S1 (1/4 in) with C03, screws L1 to L5 and U3 to U5 (#8-32) with C77 and the seven wires of C61; device "DC bus bar P2" (2304 with cover 2713): stud S1 (#10-32) with C64, screws 1 and 2 with C97 and C98. Both stand in the terminal table of the build with the status OPEN.

Other places that name the bars:
- Label list: Label_list_A1.csv and Label_list_B1.csv, lines 9 (C03), 74 (C61), 81 (C64), 84 (C77), 86 (C97), 88 (C98).
- Assembly steps: Harness_steps_A1.json and Harness_steps_B1.json (49 lines each name a bar).
- Edge protection entries at the plate of XB-01: EP-XB1, EP-XB2, EP-XB3; and the front-bay entries that name C97 and C98 (A1: EP05, EP12, EP24, EP25, EP26, EP34; B1: EP05, EP14, EP27, EP28, EP29, EP37).
- State fields and hold reasons: build.py (project record) (C61, C64, C77), wirelist.py (project record).
- Sources of the rows: cables45.py (project record) (27 lines), spec45_routes.py (21 lines), wire_list_map.csv (11), docs_handover.json (13) and docs_handover.md (2), edge_A1.json and edge_B1.json (1 each).
- The DRAFT papers of 12_Electrical_drafts carry the bars in their state note (one line each): Bonding_and_0V_question, Connector_and_riser_table, Electrical_open_points, Harness_routing_findings, Host_interface_map, Power_calculation, Protection_schedule, Wiring_and_fixing, Wiring_step_by_step.

## 6. CAN: four KAmod CAN TJA1051 boards per robot (state of package rev 4.6 issue 7)

Board since package rev 4.6 issue 7: KamamiLabs KAmod CAN TJA1051 (kamami.pl reference 1202965, maker page D14) at all four places; source: CAN board change note of the electrical lead of 27 December 2026, approved by the owner of the design. It replaced the Waveshare "SN65HVD230 CAN Board", SKU 3945, that BOM v5.4 names (lines 3.06, 5.06, 6.06). Rev 4.6 added the fourth board, for CAN2 (BOM v5.4 had an isolated transceiver CTL-014 on "not to buy"). Status: Prototype candidate.

Which board is bought, record of issue 6 (added on 21 Dec 2026, section 12; the question is closed by the change note of 27 December 2026): the component list of the electrical lead of 20 Dec 2026 names a shop article "SN65HVD230 CAN module" (article number on the internal purchase list, procurement list line CAN-MOD). It is not shown to be the Waveshare board; its board type is to confirm by the electrical lead. What this section takes from the maker documents D7 and D8 (supply 3.3 V, header P1 and its pin order, connector "can1", the fixed 120 Ω without a jumper, no isolation) holds for the Waveshare board. For the shop article the supply voltage, the connectors and their pin order, the termination resistor and the isolation are to confirm on the delivered unit, and the termination result below (no loose resistor on CAN3 and CAN2, at most one on CAN1) holds only if every delivered board carries a fixed 120 Ω. The check of about 60 Ω between CANH and CANL stands for either board.

| Bus | Board | Place | Bus partner |
|---|---|---|---|
| CAN1, 500 kbit/s | CTL-003 | control cartridge, at the H723 (model of rev 4.6: on the part ELP-R) | ZLAC8015D driver (cable C22 through J-CAN1) |
| CAN3, 500 kbit/s | CTL-015 | control cartridge, at the H723 (model of rev 4.6: on the part ELP-R) | lift end (cable C24 through J-LIFT) |
| CAN3 | CTL-017-CAN | lift box A (model of issue 7, body "CAN board KAmod CAN TJA1051, CAN3 lift end"); its controller, the NUCLEO-G491RE, stands in lift box B | base end |
| CAN2, 250 kbit/s | new, fourth board | control cartridge, at the H723 (model of issue 7: raised place on the part ELP-R, beside the 5 V converter) | Daly BMS (cables C71 and C105) |

In the model of issue 7 each of the four boards sits on its own printed CAN board carrier CBC-01 rev A (PRELIMINARY): three on ELP-R, one in lift box A MEC-024-A.

What the change note says about the connections (facts of the maker page, D14):
- Controller side: 1x7 pin header, 2.54 mm pitch, supplied loose with the module.
- Bus side: 3-pin Phoenix MC plug, 3.81 mm pitch; print on the board CAN H, GND, CAN L, with GND in the middle (wire list, rows C22 and C105).
- Supply 3 V to 5 V DC, at least 100 mA per board; the RX and TX levels follow the voltage at VCC. The note powers the boards at 3.3 V, so that RX matches the 3.3 V inputs of the controllers: to confirm by the electrical lead. The +3V3 source is not named in any source yet.
- SLNT input (silent mode, active high): tied to a defined level or to a GPIO, to confirm by the electrical lead.

What the maker documents say about the board that was replaced:
- D7 (record of issue 6; product page and wiki): "SKU:3945", "It is powered from 3.3V and features ESD protection", package content "SN65HVD230 CAN Board x 1". The text names no connector and does not say whether the headers are fitted.
- D8 (record of issue 6; maker schematic): P1 "Header 4" with CAN_TX, CAN_RX, GND and 3.3V; "can1" "Header 2" with CANH and CANL; R2 "120" directly across CANH and CANL, no jumper; R1 10K at pin Rs; U1 SN65HVD230.

Connection without soldering:

| Side | Connector on the board | Lead | Status |
|---|---|---|---|
| Controller side | 1x7 pin header, 2.54 mm pitch | crimp housing with pre-crimped leads, the housing tied to the board so that it cannot walk off | Prototype candidate; the pins that are used: to confirm by the electrical lead; "header fitted" to confirm on the delivered unit |
| Bus side (CAN H, GND, CAN L) | 3-pin Phoenix MC plug, 3.81 mm pitch | conductors with ferrules in the mating plug, a purchased part that is not supplied with the board (wire list, row C22) | article of the mating plug: to confirm by the electrical lead |
| Controller side (3.3 V, GND, CAN_TX, CAN_RX), record of issue 6 | 4-pin header P1 | crimp housing 1 x 4 with four pre-crimped leads (rev 4.5 record: Pololu 1903 and pre-crimped wires), the housing tied to the board so that it cannot walk off | board replaced |
| Bus side (CANH, CANL), record of issue 6 | connector "can1" with two contacts: "Header 2" in the schematic, a screw terminal in the product picture (rev 4.5 record) | screw terminal: two ferrules 0.34 mm2; pin header: crimp housing 1 x 2 | board replaced |

The header is supplied loose with the module: 7 joints per board, 28 per robot. It is fitted by the supplier or by a contract shop, or the electrical lead names another route (change note); never by our assemblers.

Termination, as the change note says: 120 Ω between CAN-H and CAN-L, switchable (how it is switched is not stated: to confirm on the delivered unit). CAN1, CAN2 and CAN3 keep the same ends. The switch position of each board is set and recorded at assembly (about 60 Ω between CAN-H and CAN-L, power off). Which of the four boards has its termination on is not named in the note: to confirm by the electrical lead.

Ends of the buses and loose resistors, record of issue 6. The board that was replaced carried a fixed 120 Ω (R2) that could not be switched off (D8), so every board had to stand at a physical end of its bus, and it did:
- CAN1: board at the H723 end; the other end is the ZLAC driver. BOM line CTL-009 (two loose 120 Ω) shrinks to at most one resistor at the ZLAC end, and only if the delivered driver has none: to confirm on the delivered unit. A loose resistor, if needed, goes with ferrules into the bus terminal or into a component plug (rev 4.5 proposal N-03); no solder.
- CAN3: one board at each end: no loose resistor.
- CAN2: board at the H723 end; schematic v2 sheet 3 prints "BMS internal 120 Ω" for the other end: no loose resistor.
- Check for all three buses, unchanged with the new board (change note): about 60 Ω between CANH and CANL with the bus unpowered (BOM v5.4 line 3.07).

For the electrical lead, as a fact: the KAmod CAN TJA1051 board is not isolated (wire list, row C105); nor was the board that it replaced. BOM v5.4 planned an isolated transceiver for CAN2; the Daly port has its own ISO_GND pin (Daly spec A12 section 10.1 as quoted in BOM v5.4 line 1.02.4: pin 3 ISO_GND, 4 CAN_H, 5 CAN_L). How ISO_GND is referenced to the board: to confirm by the electrical lead.

Cables that change:

| Cable | Change |
|---|---|
| C71 (BMS to CAN2 transceiver; today a row without ends) | gets its ends: Daly CAN/485 lead, 26 AWG, 300 mm, GH1.25 5-pin (BOM v5.4 line PWR-002-CAN, option of Daly) from the BMS port in the rear tower; it does not reach the cartridge in the front bay, so a second section of CAN cable 2 x 2 x 0.34 mm2 shielded (BOM line EB-011) follows, joined without solder (lever connectors or a 4-pole pair of section 1). How CAN2 enters the cartridge (free poles of J-CAN1 or its own small pair): to confirm by the electrical lead |
| C22 (J-CAN1 to the ZLAC driver) | unchanged; its cartridge-side connector becomes a cable-to-cable pair (section 1) |
| C24 (J-LIFT to lift box B) | cells unchanged; the row text names the NUCLEO-G491RE (owner decision item 2); cartridge-side connector as section 1. The cable passes lift box A, where the CAN board of the lift end stands, and ends in lift box B at the controller. Where the CAN pair leaves the jacket and how the supply cores land on CN7-6 and CN7-8 without solder (pins of the morpho connector; 12_Electrical_drafts/Lift_box_B_wiring_and_analysis_rev4.6.md open point B-15): to confirm by the electrical lead |
| short leads board to controller, 4 x per robot: 3 in the cartridge, 1 between the board in lift box A and the NUCLEO-G491RE in lift box B (schematic row S6-04) | not routed in the harness model. The three in the cartridge belong to the wiring table of the cartridge. The lead between lift box A and lift box B has no body and no length: type and path to confirm by the electrical lead |
| board ends of C22, C24 and C105 (since issue 7) | the 3-pin Phoenix MC 3.81 plug takes the place of the screw terminal of the board before (change note); the cables and their cores are not changed |

## 7. Option B bench robot: supply wiring of the two drives (text and table for the documents)

Scope of this section: the supply conductors only. It contains no enable, stop or cut-off logic. For those, the input of the electrical lead and schematic v2 sheet 2 are quoted and nothing is added.

### 7.1 Text for the wiring documents

Option B bench robot (lead-acid, ZD drives): supply of the wheel drives.

The bench robot runs on two 12 V lead-acid batteries in series (BOM line B-PWR). Each wheel drive ZD ZBLD.C20-120L2R (BOM line B-DRV, tags -U-L and -U-R) has its own miniature circuit breaker in its plus conductor: Siemens 5SY4110-7, 1-pole, characteristic C, 10 A (rated DC voltage 60 V, maximum 72 V, breaking capacity at DC 15 kA according to IEC 60947-2; conductors 0.75 to 25 mm2 with end sleeve, 2.5 to 3.5 Nm; 18 x 90 x 76 mm on a 35 mm DIN rail; Siemens data sheet, https://apim.industry.siemens.cloud/ted/datasheet?format=HTML&caller=Mall&mlfbs=5SY4110-7&language=en, read 20 Dec 2026). The two breakers take the places that schematic v2 sheet 2 draws as "-F-L 10 A" and "-F-R 10 A" ("proposed"; BOM line B-FUSE; whether these places lie behind -K-B and PWR-017: to confirm by the electrical lead). One breaker per drive, so each drive can be cut on its own (owner decision of 20 Dec 2026, design change 11 of the owner of the design).

The two breakers are bought once. They are the type of BOM line MCB-C10 and move to robots 1 and 2 later (same owner decision).

The per-drive DC cut-off (2 x Siemens 5SY4110-7) is not fitted yet (statement of the electrical lead of 21 and 22 December 2026): no powered base motion before it is fitted and tested.

Run command of the drives, input of the electrical lead of 20 Dec 2026 as given in the design brief of rev 4.6 (design change 11): "On the ZBLD drives FWD/REV to COM means run, so no pull-downs there." So no pull-down resistors are fitted on the FWD and REV inputs of the ZBLD drives (the six 4.7 kΩ pull-downs of the lift box belong to the IFX007T bridge inputs only).

Unchanged and quoted from schematic v2, sheet 2 (the electrical lead owns them): "Until the hardware cut-off is fitted and checked: stationary and wheels-up tests only"; "Never use the hand-pulled battery terminal as an emergency stop. No brakes: wheels coast when power is cut."; the hardware cut-off -K-B ("E-stop + DC contactor + RESET", "must cut both drives, compute stays on") and the power switch -QS-B ("rated DC disconnect, type TBD") are parts and logic of the electrical lead and are not described here.

### 7.2 Table

| Conductor (name of schematic v2 sheet 2) | From | To | Device in the conductor | Cross-section | Termination | State |
|---|---|---|---|---|---|---|
| B-PWR-L-P, plus of the left drive | plus node behind the hardware cut-off -K-B, as drawn on sheet 2 | line side of the left breaker | - | to confirm by the electrical lead | ferrule; breaker terminal 2.5 to 3.5 Nm | supply wiring |
| B-PWR-L-P, continued | load side of the left breaker | supply plus terminal of drive -U-L (ZBLD.C20-120L2R) | left breaker: Siemens 5SY4110-7, C10, at the place of -F-L | same | ferrule at the breaker; drive terminal: to confirm on the delivered unit | supply wiring |
| B-PWR-L-N, minus of the left drive | supply minus terminal of drive -U-L | P- bar (Blue Sea 2127, "drive returns") | - | same as the plus conductor | ring lug for a 5/16 in stud (M8) at the bar | supply wiring |
| B-PWR-R-P, plus of the right drive | plus node behind -K-B | line side of the right breaker | - | to confirm by the electrical lead | ferrule | supply wiring |
| B-PWR-R-P, continued | load side of the right breaker | supply plus terminal of drive -U-R | right breaker: Siemens 5SY4110-7, C10, at the place of -F-R | same | as left | supply wiring |
| B-PWR-R-N, minus of the right drive | supply minus terminal of drive -U-R | P- bar | - | same | ring lug M8 | supply wiring |

Notes to the table.
1. Device tags of the two breakers: schematic v2 uses -F-L and -F-R for the two places; a new tag is given by the electrical lead.
2. Rail: the two breakers need 36 mm of 35 mm DIN rail on the bench base. The bench base is not in the CAD model: place to confirm by the electrical lead.
3. Conductor size, drive terminal type and the current of the drive: to confirm by the electrical lead on the ZD data sheet (BOM v5.4 line 4.06 gives its URL; not opened by me). The conductor must be protected by the 10 A breaker.
4. Status: Prototype candidate. Awaiting physical validation by the checks V-20a and V-20c of BOM v5.4.

## 8. Section 3 parts that are not harness parts of this work order

UI-SW (Pololu 2812), SNS-002 (MaxBotix MB1240), PWR-010 (braking resistor), MIKROE-191 and SparkFun COM-21337 are in the solderless decision of the owner of the design but not in the seven items of my work order. I did not research them. Their owner is the procurement manager: 12_Electrical_drafts/Loose_parts_replacements_rev4.6.md (seen on disk at 18:04; I read its summary only and checked nothing in it). The harness rows they touch are listed in harness_change_plan.md (section 2, last paragraph, and row C31) so that the result of their owner can be applied. One consequence I take from its summary for the harness, not checked by me: the pre-wired braking resistor "HS100F 5R F" has 200 mm flying leads, so the RES leads to the ZLAC driver get a solderless joint or go straight into the driver terminal if 200 mm reach it.

## 9. Not done, not verified

- Phoenix Contact order numbers of the inverted plugs with flange (4, 7, 17 poles at 3.81 mm; 7 poles at 5.08 mm), of the 4-pole and 17-pole inverted plugs without flange, and the preparation of the mating half for the coding profile: not verified (maker site HTTP 403).
- Amass XT30(2+2) ratings: not verified on a maker data sheet (taken from BOM v5.4).
- A catalogue source with a page for factory-terminated XT30(2+2) leads: none opened; two supplier routes named.
- Lug part numbers for 6 mm2, 25 mm2 and for the BMS leads (4 AWG since issue 4): none chosen, no lug data sheet opened.
- Blue Sea 6004 stud size, Blue Sea 2127, Siemens 5ST3730 and 5ST3768, and the hatched fields of the WPD 100 table: values carried from the rev 4.4 and rev 4.5 records, not opened again today.
- No model was loaded and no length was measured for this paper; every length is "from the model after the placement".
- No pipeline file was edited. Scratch files of this work order: scratch (project record) (text extracts) and harness46 (project record) (text of the PDFs, two pictures): deleted at the end of this work order (see the report).

## 10. Corrections of work order H2 (20 Dec 2026)

After the independent safety review review_wp4_by_safety.md (project record) and the design brief of the system architect. The cells above hold the corrected text.

1. Section 7.1: two sentences that went beyond the owner's words are struck (the sentence on isolating one drive for work while the other stays supplied, and the sentence on what a breaker is and is not). The text keeps only what design change 11 of the owner of the design says: two Siemens 5SY4110-7 (C10) DC breakers, one per drive, so each drive can be cut on its own; they move to robots 1 and 2 later; FWD/REV to COM means run, so no pull-downs there.
2. Sections 5.2 and 5.3: one statement of the pin busbar form (5ST3730 with the feed terminal 5ST3768; pin cut positions and separation at -Q17 and -Q18 to confirm by the electrical lead). The names that the first issue gave to the two parts of the busbar and to shortening it are withdrawn. The model of this run names the two parts "Pin busbar Siemens 5ST3730 over -Q11 to -Q16" and "Pin busbar Siemens 5ST3730 over -Q19 and -Q20"; the electrical BOM v5.6 names its line MCB-BUS "Pin busbar and feed terminal for the 5SY4 breaker row". Nothing is moved in this release: the cables C61 and C64 land on the feed terminal 5ST3768 as drawn, and no connection, contact assignment or logic of the safety circuit is changed. The proposal (feed of the pin busbar through the line terminal of the first breaker, 5ST3768 dropped) is a question to the electrical lead; if he accepts it, the landing point of C61 and C64 moves to the line terminal of the first breaker in a later release, and he says with his answer whether that is a change of a connection of the circuit. The question is point L-44 of the questions to the electrical lead (open points register OP-331); see section 5.2.
3. Section 3.2: C99 cross-section, length and tap stud to confirm by the electrical lead; -Q17 keeps its place in the front bay row (K46-4).
4. Section 2.1: rated current of the bought J-ARM leads (C07, C09) to confirm by the electrical lead; no maker document on record.
5. Section 6, after the model of rev 4.6: the CAN board of the lift end stands in lift box A and its controller in lift box B (the first issue put the board into lift box B); the three boards of the cartridge stand on the part ELP-R. The lead between the board in lift box A and the controller in lift box B and the solderless landing of the supply cores of C24 on CN7-6 and CN7-8: to confirm by the electrical lead.
6. Section 3.2: the landing of U19 on the negative bar and its ring terminal stay open (the first issue called the termination defined; only the inlet contact 5915 is defined).

Note to point 3, issue 8: -Q17 stands on the bracket XB-01 in the arch, see the notes in section 3.2.

## 11. Corrections of 21 Dec 2026 (decision K46-33 item 1: the paper goes into the package)

Wording only; no value, cable, end or state of the paper changed.

1. Section 3.2, rows C99 and U19: the source of the three quoted values is named as it is in this package, BOM v5.4, sheet Harness, rows C13 and C11 (the cable list that this sheet names as its source is not part of the package).
2. Section 10 item 2: the two parts of the pin busbar are named as the model of this run and the electrical BOM v5.6 name them; the names of the first issue are not quoted any more.
3. Head of the paper: one line that gives the date of the paper and names what governs where later work of this run differs.

## 12. Addition of 21 Dec 2026 (an order: board type of the CAN module of the component list open)

Wording only; no value, cable, end or state of the paper changed.

1. Section 6, new paragraph "Which board is bought" (record of issue 6; the board was replaced in issue 7, section 17): the statements taken from the Waveshare documents D7 and D8 hold for the Waveshare SN65HVD230 CAN Board; for the shop article of the component list of the electrical lead they are to confirm on the delivered unit.
2. The same change stands in the note of cable C105 (cables45.py (project record)), the only row of the cable table that states a property of the board.

## 13. Correction of 21 Dec 2026 (remark of the independent reader)

Wording only; no value, cable, end or state of the paper changed.

1. Section 1.2, sentence "What blocks the open numbers": the place of the web requests is named as the design team.

## 14. Addition of 21 Dec 2026 (decision A15 of the owner: feed terminal 5ST3768)

Wording only; no value, cable, end or state of the paper changed. The circuit is not changed.

1. Section 5.2, new paragraph after the statement of the pin busbar form, and section 10 item 2, new last sentence: the state of the feed terminal 5ST3768 (question L-44 to the electrical lead, open points register OP-331). The wording of both places was replaced on 22 Dec 2026 (section 15).
2. The rows of C61 and C64 in section 5.2 are as they were: they keep the feed terminal as their landing point.

## 15. Wording of 22 Dec 2026 (decision A8 of the owner: one sentence on the feed terminal 5ST3768)

Wording only; no value, cable, end or state of the paper changed. The circuit is not changed.

1. Section 5.2 and section 10 item 2 carry the sentence that is fixed for every paper of the package, word for word. The wording of 21 Dec 2026 is withdrawn.
2. The rows of C61 and C64 in section 5.2 are as they were: they keep the feed terminal as their landing point.

## 16. Addition of 22 Dec 2026 (addition of the owner of the design: state of the per-drive DC cut-off)

Wording only; no value, cable, end or state of the paper changed. No circuit, wiring or logic is changed.

1. Section 7.1 carries the sentence on the state of the per-drive DC cut-off that is fixed for every paper of the package, word for word. It is a statement of the electrical lead, passed on by the owner of the design on 22 Dec 2026; the design team did not witness it.
2. This paper does not speak of the host link cable C25 or of UART9 (the "C25" in section 5.2 is the trip characteristic C, 25 A, of breaker -Q18) and not of the supply of the lift for bench tests: the fixed sentences on those two facts stand in the papers that state them. At the date of this section the sentence on the host link stood in the note of cable C25 of the cable list and the wire list; C25 was removed in issue 7 (section 17).

## 17. Change of 28 Dec 2026 (package rev 4.6 issue 7: the CAN boards are the KAmod CAN TJA1051)

Sources: CAN board change note of the electrical lead of 27 December 2026, approved by the owner of the design; wire list and model of package rev 4.6 issue 7. No circuit and no logic is changed by this paper.

1. Section 6 states the board of this issue, its connections and its termination as the change note gives them. The text on the board before stays in the paper as a record and is labelled so (section 0 rows D7 and D8, section 6, section 12). Section 0 has the new row D14.
2. Section 6, table of the places: the body name of the board in lift box A and the place of the board of CAN2 are those of the model of issue 7, and the carrier CBC-01 is named.
3. Section 6, table of the cables: the board ends of C22, C24 and C105 are the 3-pin plug of the new board. No length, core or route is changed.
4. Section 16 item 2: cable C25 was removed in issue 7. The host link is Ethernet, in A1 the cable C106 (wire list).

Written by the cable harness engineer of the design team, 20 Dec 2026 18:04 (first issue), 20 Dec 2026 19:42 (corrections of work order H2), 20 Dec 2026 19:56 (points 5 and 6), 21 Dec 2026 04:10 (section 11), 21 Dec 2026 10:37 (section 12), 21 Dec 2026 15:20 (section 13), 21 Dec 2026 15:48 (section 14), 22 Dec 2026 02:49 (section 15), 22 Dec 2026 15:22 (section 16) and 28 Dec 2026 23:32 (section 17)

