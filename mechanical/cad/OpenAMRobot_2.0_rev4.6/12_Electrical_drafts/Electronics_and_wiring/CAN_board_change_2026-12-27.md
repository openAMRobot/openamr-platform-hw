# CAN transceiver board change, 27 December 2026

Status: Decided by the electrical lead, approved by the owner. In the model since rev 4.6 issue 7 (carrier holes PRELIMINARY until the delivered board is measured). BOM: electrical lead.

PRELIMINARY. Nothing here was built, wired, powered or measured by the design team.

## Change

| | Board |
|---|---|
| Used in the model from issue 7 on, all four places | KamamiLabs KAmod CAN TJA1051 with the transceiver NXP TJA1051T/3, reference 1202965 of the maker shop: https://kamami.pl/en/CAN-converters/1202965-kamod-can-tja1051-can-transceiver-module-compatible-with-3-v-and-5-v-systems.html |
| Replaced board (record, superseded; planned until issue 6) | CAN board with the transceiver SN65HVD230 |

| Place | Bus | Carrier |
|---|---|---|
| Control cartridge ELP-R rev 10, rear | CAN1, motor driver | CBC-01 on standoffs M3 x 8 |
| Control cartridge ELP-R rev 10, front | CAN3, base end | CBC-01 on standoffs M3 x 8 |
| Control cartridge ELP-R rev 10, raised place beside the 5 V converter | CAN2, battery management system | CBC-01 on standoffs M3 x 20 |
| Lift box A MEC-024-A rev T | CAN3, lift end | CBC-01 on standoffs M3 x 8 |

CBC-01 rev A is one printed part for the four places (PETG, PRELIMINARY). It is not printed before the delivered board is measured (OP-502).

## Facts from the maker

Sources: the wiki page of the maker with its dimension drawing, connector picture and schematic
(https://wiki.kamamilabs.com/index.php?title=KAmod_CAN_TJA1051), read on 28 December 2026, and the shop page above.

- Board 32 x 19 mm. Two mounting holes of 3.2 mm, 24 mm apart, 3.5 mm from the long edge at the bus plug.
- Supply 3 V to 5 V DC, from a source that can give at least 100 mA. A step-up converter on the board makes the 5 V of
  the transceiver. The logic levels of RX and TX follow the voltage at VCC.
- Up to 1 Mbit/s. No isolation: header, bus plug and termination share one GND.
- Bus side: 3-pin Phoenix MC connector, 3.81 mm pitch: CAN H, GND, CAN L.
- Controller side: 1 x 7 pin header, 2.54 mm pitch, supplied loose: VCC, GND, RX, TX, SLNT, CAN H, CAN L.
- Termination: 120 Ohm between CAN H and CAN L, connected with a slide switch marked TERM ON/OFF.
- SLNT: silent mode, active high. In silent mode the board only listens. There is no pull resistor on the board.

Not given by the maker, to confirm on the delivered unit: board thickness, component height, distance of the holes from
the short edges, overhang of the bus plug, position of the header, slider position that means ON, delivered position of
the switch.

## State in rev 4.6 issue 7

| Item | State |
|---|---|
| Holders | Done in the model: four carriers CBC-01, twelve bosses on ELP-R rev 10, four bosses in lift box A MEC-024-A rev T. The two board holes of the carrier are nominal: after the measurement of the delivered board the design team confirms the files or issues a new revision. |
| Height | All boards on ELP-R stay below the height limit for the LiDAR. The raised CAN2 board may carry parts of at most 14.2 mm height: to confirm on the delivered unit. |
| Board screws | ISO 7045 M2 x 10 with washer, round spacer M2 x 3 and nut M2, two per board. |
| Bus plug and switch | In the model both can be reached with power off and the cover or lid taken off. |
| Cable ends | The board ends of C22, C24, C105 and of the lift-end lead become the 3-pin Phoenix MC 3.81 plug. |
| Harness | PRELIMINARY as a whole, cut lengths included. |

## Open, for the final rev 4.6 round

1. Supply: 3.3 V, so that RX matches the 3.3 V inputs of the controllers. The source is not named yet. To confirm by the
   electrical lead.
2. SLNT: a fixed level or an output of the controller, per board. To confirm by the electrical lead.
3. Loose header: seven solder joints per board, 28 per robot. Under the owner ruling of solderless assembly it is fitted by
   the supplier or a contract shop, or the electrical lead names another route.
4. Termination: which boards terminate their bus is to confirm by the electrical lead. The position of each switch is set
   and recorded at assembly (about 60 Ohm between CAN H and CAN L, power off).
5. Ground of the battery management system: whether its isolated CAN ground joins the ground of the CAN2 board is to
   confirm by the electrical lead.
6. Mating bus plug: not in the equipment of the board. Article to confirm.
7. BOM: the lines of the electrical BOM are updated by the electrical lead.
