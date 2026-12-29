## What this page is
A record. The first edition of this paper (rev 4.6 issue 6, 27 December 2026) was reviewed by three boards of AI review roles that did not write it (no person has reviewed it): electrical power, electronics and firmware; hardware integration, assembly, cable harness manufacturing, manufacturing technology and procurement; system architect, technical lead, product owner and functional safety. The boards have not reviewed the present edition. What they asked for is kept in it; what changed since then stands below.
## Changed after that review
- Termination detection: the ends are read from the connector field first (a plug is no longer drawn as a lug).
- Cut rule: no multiplier on a model line that already holds the loops; allowance per termination type; BP050 only where the wire list sets it; sections without a cut joined; bought leads get a minimum catalogue length; cables whose route is only partly modelled get no cut.
- Types: P2 is 16 mm2 and only for C61 behind a device of 63 A or less; C77, the K1/K2 pole links C65 to C67 and the returns U16, U17, U19 are P3 6 mm2 (a return is as large as its positive); C14/C14a stay 12 AWG as closed by the electrical lead; C37: 4 x 1.5 mm2 proposed, open (M-30, X-4), the wire list has 2 x 1.5 mm2; C04a and C04b are the bought Daly 4 AWG leads; S4 is industrial Cat 6A Ethernet for C106.
- C45 is not spliced: the CAN pair stays twisted up to the XT30 signal pins.
- Safety: the option "feed Q19/Q20 directly from X1" is out because it would take arm R and the lift out of the stop circuit; charge tap items are questions to the electrical lead, not fixes.
- Energy chain: outer layer balanced and under 60 % (40 of 68 mm), C53 in the inner layer behind a separator.
- Added: decision page with yes/no consequences, power single line, CAN topology with termination ends, shield and bonding rule, drawing content standard with length tolerance, test values, edge strip temperature finding (GEE62F-C rated 50 C), safety chain test coverage.
## Changed since the first edition (rev 4.6 issue 7)
- Routes, wire list and failures list of issue 7. The owner chose the cut rule of this paper for the issue: the cut column of the wire list carries its result, PRELIMINARY in every cell. This paper prints that column and computes no length of its own.
- Host link Ethernet C106 only; the wire list holds 106 rows and 103 cable IDs, three cable IDs of the first edition left it.
- Four CAN boards KAmod CAN TJA1051 on carriers CBC-01; which boards terminate, their supply, SLNT level, mating plugs and short leads are to confirm by the electrical lead.
- Uplink C40 of the USB hub: one cable without a coupler, part to confirm by the electrical lead.
- BOM v5.5.2: the workbook of the electrical BOM 7.17-K was not available for this edition. Its type, status and cut cells come from the table printed in the first edition (rev 4.6 issue 6).
- CAN shields at one end or at both ends: now an open question for the electrical lead. The bonding paper names the compute end only, the first edition of this paper named both ends. This edition makes no choice.
- Numbers of open findings (bend radius, fastener distance, separation, fixing points) are counted from the failures list of issue 7.
## Still open (needs data or a decision)
- Gauges for every row without one, the terminal schedule of Architecture E and the pin-outs of all connectors (electrical lead).
- Ratings at bay ambient: P1 above 110 A, P3 at 32 A, P5 2.5 mm2 at 16 A; bay temperature for derating.
- Inner height of the chain and the maker clearance; separator and comb parts (OP-159).
- Fixing points as positions with mount types.
- Bandwidth budget of the hub uplink C40 for two ZED Mini and two wrist cameras.
- Bonding plan (negative, power supply 0 V, shields, lift and arms).
- Colour code of all wires; insulation test voltage and pass value.
- Strip lengths and part numbers of every terminal (come with the chosen parts).
