# Labelling standard for cables, package rev 4.6

PRELIMINARY: harness of package rev 4.6. Not released for cutting or building.

Date: 2026-12-30. Applies to every cable of the wire list (Wire_list_rev4.6), configurations A1 and B1. Digital review only, not validated on hardware.

## 1 Rule

1. Every cable carries one heat-shrink label at each end. A pair made of two single cores carries one label per core at each end.
2. The label text is the same at both ends: the cable number, then "from > to". "From" and "to" are the designation where the end has one (connector name, for example J-STOP-R, or the designation of schematic v2, for example -K2), otherwise the device name of the wire list. A cable made of more than one piece (in-line connector) carries the section number after a slash (C07/1, C07/2) and the end names of the piece.
3. A cable whose row does not read "known" in the column "Status" ("to confirm by the electrical lead", "end point placeholder (K46-2), on hold", "route open") gets its number only: the column "Note" of the label list says so. The full text is printed when the end names are confirmed. A cable that reads "not for build" carries no print order.
4. Position: 20 mm from the termination, measured from the end of the lug barrel, the ferrule collar, the plug housing or the strain relief. The text faces the side from which the connector is reached in service.
5. No label inside the energy chain, inside a grommet or under a tie. Cables that run through the chain carry their labels outside the strain relief at both chain ends as well, if the cable end cannot be seen from there.
6. The label is printed and pushed on before the end is terminated. It is shrunk after the termination is checked.

## 2 Sleeve

Reference type: Brady PermaSleeve B-342, printable heat-shrink wire marker sleeve (irradiated polyolefin, shrink ratio 3:1, operating temperature -55 to +135 C, smallest shrink temperature 150 C, UL 224 recognized). Source: Brady TDS B-342, effective date 12/01/2025, https://tds.bradyid.com/TDSdocs/B-342.pdf (opened on 18 Dec 2026).
The family is the example of the data sheet research. The choice of the label family and of the printer is a purchase decision of the owner; another family with the same diameter ranges can take its place.

Size by the outer diameter of the cable or core (column "OD, mm" of the wire list). Three sizes are used; the smallest size whose range holds the diameter is taken.

| Sleeve size | Part number root | Wire diameter range, mm | Used for |
|---|---|---|---|
| 3/16 in | PS-187 | 1.57 to 3.81 | thin single cores and leads |
| 3/8 in | PS-375 | 3.18 to 8.13 | signal, CAN and USB cables, single cores up to 8 mm |
| 3/4 in | PS-750 | 6.35 to 17.78 | power cables 25 mm2 and pairs laid as one cable |

The other sizes of the family (3/32, 1/8, 1/4, 1/2, 1 in) are not needed for the diameters of this harness.
Full order numbers (sleeve length, colour, cartridge format) depend on the printer and are selected by the person who buys the printer (data sheet research, item 12).

## 3 Print rules

1. Thermal transfer print, ribbon Brady R6600 or R4300 (source: Brady TDS B-342, effective date 12/01/2025, https://tds.bradyid.com/TDSdocs/B-342.pdf (opened on 18 Dec 2026)).
2. White sleeve, black text, one line, capital letters and numbers as in the label list. No hand-written labels.
3. Largest character size that the printer offers for the sleeve size. The text runs along the cable.
4. Print from the label list of the configuration (Label_list_A1.csv, Label_list_B1.csv), column "Label text". Do not retype the text. Where the column "Note" says "print the cable number only until the end names are confirmed", print the cable number only, for example C99, and not the text of the column "Label text".
5. Shrink with a hot air gun at 150 C or more until the sleeve lies on the cable all round. Shield the neighbouring cables and printed parts from the hot air.
6. After shrinking: the text is readable, the sleeve does not turn or slide by hand. A label that fails is cut off and replaced.

## 4 Label lists

| Configuration | File | Cables and other rows | Labels (two ends, one per core) | Rows with the cable number only | Sleeves PS-187 / PS-375 / PS-750 | Size to confirm |
|---|---|---|---|---|---|---|
| A1 | Label_list_A1.csv | 112 | 263 | 110 | 44 / 87 / 20 | 112 |
| B1 | Label_list_B1.csv | 117 | 275 | 128 | 48 / 97 / 20 | 110 |

Column "Rows with the cable number only": the rows that carry the order "print the cable number only until the end names are confirmed" in the column "Note" (rule 3). Rows of cables not for build are not counted.
A1: in 54 of these rows the column "Label text" holds the end names that the cable data give (C04a from, C04a to, C04b from, C04b to, C07/1 from, C07/1 to, C07/2 from, C07/2 to, C09/1 from, C09/2 to, C09/3 from, C09/3 to, C26 from, C26 to, C27 from, C27 to, C38 from, C38 to, C53 from, C53 to, C64 from, C64 to, C99 from, C99 to, C56 from, C56 to, C71 from, C71 to, C72 from, C72 to, C74 from, C74 to, C107 from, C107 to, U09 from, U09 to, U10 from, U10 to, U15 from, U15 to, N08 from, N08 to, N09 from, N09 to, N10 from, N10 to, N11 from, N11 to, N18 from, N18 to, N19 from, N19 to, N07 from, N07 to); the order of the column "Note" applies. The column "Labels" counts every row; 32 of its labels belong to 30 rows of cables not for build, which carry no print order.
B1: in 50 of these rows the column "Label text" holds the end names that the cable data give (C04a from, C04a to, C04b from, C04b to, C07/1 from, C07/1 to, C07/2 from, C07/2 to, C09/1 from, C09/2 to, C09/3 from, C09/3 to, C27 from, C27 to, C38 from, C38 to, C53 from, C53 to, C64 from, C64 to, C99 from, C99 to, C56 from, C56 to, C71 from, C71 to, C72 from, C72 to, C74 from, C74 to, C107 from, C107 to, U09 from, U09 to, U10 from, U10 to, U15 from, U15 to, N08 from, N08 to, N09 from, N09 to, N10 from, N10 to, N11 from, N11 to, N19 from, N19 to, N07 from, N07 to); the order of the column "Note" applies. The column "Labels" counts every row; 32 of its labels belong to 30 rows of cables not for build, which carry no print order.

Columns of the label list: cable, section, end, device, connector, label text, cable diameter and its source, sleeve family, sleeve size, part number root, diameter range of the size, sleeves at this end, position, status, note, state of the harness (the same sentence in every row; it is not label text).

## 5 Label at the charge inlet

Text: "Switch QS1 off before charging". It is an instruction label on the robot, no cable label: last row of each label list. It stands beside the warning label PWR-019-LBL and does not replace it.

WARNING: the charge inlet and breaker -Q17 can be live with key switch -QS1 off. Breaker -Q17 off is no dead state of the charge path. Treat these cables as live also with key switch -QS1 open and fuse F0 out: C00, C01, C02, C04a, C04b, C11, C13, C99 and the balance harness in U29 (its cell side stays live after any disconnect of the main path). The dead state is to be named by the electrical lead (OP-98).

## 6 Open points

- LB-1 (owner: procurement and the electrical assembler): bought cables with moulded plugs (USB, Ethernet patch cable, the cable set of the LiDAR) and bought leads with ring lugs fitted (the two leads of the BMS). A heat-shrink sleeve has to pass over a plug or a lug. The data sheet extract gives the wire diameter ranges of the sleeves, not their expanded diameter. To confirm on the delivered sleeve; if no size passes the plug or the lug and still grips the cable, a wrap-around label of real type is to be named for these cables.
- LB-2 (owner: electrical lead): cables with the status "to confirm by the electrical lead" carry the number only. Polarity marks of the single cores of a pair follow the schematic.
- LB-3 (owner: owner of the project): label family and printer are not chosen; the full order numbers follow from that choice.

