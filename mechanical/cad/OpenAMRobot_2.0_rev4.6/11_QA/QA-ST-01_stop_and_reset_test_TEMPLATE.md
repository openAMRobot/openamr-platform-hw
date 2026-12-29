# QA-ST-01: stop and reset test (TEMPLATE, derived from the approved stop circuit; to be issued by the electrical lead)

Precondition: stop circuit drawing approved, revision ____________. Robot on blocks, wheels free, arms supported, lift at the bottom. Configuration: A1 / B1.

| No. | Action | Expected: traction | Expected: arm L, arm R | Expected: lift | Expected: brakes | Restart only after RESET | Result |
|---|---|---|---|---|---|---|---|
| 1 | Press the front emergency stop while driving | | | | | | |
| 2 | Press the upper emergency stop while driving | | | | | | |
| 3 | Press a stop while an arm moves | | | | | | |
| 4 | Press a stop while the lift moves | | | | | | |
| 5 | Release the stop without RESET | | | | | | |
| 6 | Press RESET with a stop still pressed | | | | | | |
| 7 | Key switch OFF and ON with motion commands pending | | | | | | |
| 8 | Loss of the base controller (unplug Ethernet or reset the board) | | | | | | |

The expected cells are filled from the approved circuit, not by the tester. Signed: ____________  Date: ____________
