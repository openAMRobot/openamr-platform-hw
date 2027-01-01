# Electrical documents of OpenAMRobot 2.0 hardware rev 4.6 issue 7, configuration A1 (PRELIMINARY)

Date: 28 December 2026. Status: rev 4.6 issue 7, PRELIMINARY. Working documents, not for building or wiring.

> **Not updated for issue 8.** Since the hardware release rev 4.6 issue 8 (30 December 2026) this folder is kept as the
> record of issue 7. Where it differs from the issue 8 papers in `12_Electrical_drafts`, from the wire list or from the
> BOM exports in `06_BOM`, those papers hold. Known differences: the USB hub is the EXSYS EX-1274HMV (issue 7: StarTech
> ST7300USBME); the screw shield of lift box B is the DFRobot DFR0060 (issue 7: DFR0131); breaker -Q20 is the
> 5SY4110-7 (C10, 10 A) with cable C16 as two single wires of 0.75 mm2; new cables C99 (fuse F0 to breaker -Q17,
> 25 mm2) and C114 (-X1 to -Q16, 25 mm2, PRELIMINARY); the chassis fan and cable C33 are removed; C27 is the lead from
> the USB hub to the head camera. See `RELEASE.md` of the release folder.

The safety chain is shown as the sources give it and is decided by the electrical lead. Nothing here was built, wired,
powered or measured by the design team.

## Files

| File | What it is |
|---|---|
| [Electronics_layout_book_rev4.6_issue7_A1.pdf](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue7/Electronics_layout_book_rev4.6_issue7_A1.pdf) (release asset) | 136 pages A3: every electronic part by zone (front bay, front panel, centre, rear tower, rear panel, lift boxes, lift top), views with cables, wiring diagrams terminal by terminal, device cards, solderless chapter, safety chain as listed, open grounding questions |
| [Harness_design_proposal_rev4.6_issue7_A1.pdf](https://github.com/openAMRobot/openamr-platform-hw/releases/download/hw-rev4.6-issue7/Harness_design_proposal_rev4.6_issue7_A1.pdf) (release asset) | 69 pages A3: harness groups, cable and connector types, cut rule, cable drawings, energy chain layout, fixing plan, power single line, CAN topology, decision page for the electrical lead |
| [`CAN_board_change_2026-12-27.md`](CAN_board_change_2026-12-27.md) | KAmod CAN TJA1051 on the four CAN places: facts of the maker, state in issue 7, open points |
| [`tables/Electronics_devices_rev4.6_issue7_A1.csv`](tables/Electronics_devices_rev4.6_issue7_A1.csv) | Device table: 85 parts with zone, function, mounting, supply, bus, soldering status, state and warnings |
| [`tables/Electronics_connectors_rev4.6_issue7_A1.csv`](tables/Electronics_connectors_rev4.6_issue7_A1.csv) | Connector table: 212 cable ends with connector, pin, cable, type, termination, far end, class and safety mark |
| [`views/`](views/) | 36 pictures of the CAD model, 1920 px wide: electronics and cables alone, zones in the chassis, zone map |
| [`wiring/`](wiring/) | 23 wiring diagrams per zone, CAN topology, terminal diagram of lift box B |
| [`sources/`](sources/) | Generator scripts of both PDFs (Python, Graphviz, VTK, ReportLab), MIT, see [`sources/README.md`](sources/README.md) |

The two PDF links work after the owner publishes the pre-release `hw-rev4.6-issue7`, which happens after the change that
adds this folder is merged.

The joints of the solderless chapter are counted from this edition, rev 4.6 issue 7, configuration A1:
162 joints in 23 rows; 158 have a decided route and 4 are open (row SA-035), the same as in issue 6.

## Basis

Model and package of rev 4.6 issue 7 (28 December 2026, model rev24), wire list A1 with PRELIMINARY cut lengths, connector and
riser table, wiring paper of lift box B, host interface map, protection schedule, bonding paper, solder audit, electrical
BOM 7.17-K v5.5.2, owner rulings of 27 December 2026 (host link Ethernet with cable C106, USB hub in the lift-top enclosure,
manual charging through the SB50 inlet only, all field buses CAN, solderless assembly) and the CAN board change of
27 December 2026.

## Open

What no source gives is marked "to confirm by the electrical lead" or "to confirm on the delivered unit". Cables, feed block,
breaker layout and terminal schedule follow with the input of the electrical lead in the final rev 4.6 round.

## Licences

Documents and pictures CC-BY-4.0, scripts in `sources/` MIT, as in `LICENSING.md` in the repository root.
