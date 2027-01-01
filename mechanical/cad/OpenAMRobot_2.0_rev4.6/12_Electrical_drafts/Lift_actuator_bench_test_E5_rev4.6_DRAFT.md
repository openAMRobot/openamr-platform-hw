Summary: by ruling of the owner of the design for package rev 4.6 issue 4 the bench test of the lift runs from the Mean Well LRS-200-24 (24 V, rated 8.8 A, built-in overload protection) through a 10 A fuse, not from the battery and not from the Mean Well SD-50B-24; no adjustable current limit is set, because the data sheet of the lift maker requires none; note 3 of the schematic of the electrical lead on a current-limited lab supply stands beside the ruling and is asked of him; the steps are written below (section 3), the answer to item E5 stands in the reply workbook to the first list of the fabricator (file 2026-12-16-issue-list_reply_rev4.6_issue8.xlsx, delivered with the release report, not a file of this package) and the open point is entry OP-169 of the open points register, and the procedure stays PRELIMINARY because the mating plug, the person who may test, the way of switching the output and of reading the current, and the answer on note 3 are not given yet. Since package rev 4.6 issue 8 the test is on HOLD: the motor wires of the lift plug are not confirmed (note of issue 8 below).

# Bench test of the lift actuator before wiring (fabricator item E5), DRAFT

> PRELIMINARY (state in package rev 4.6 issue 8 of 30 December 2026): draft for the electrical lead, not released for build and not a basis for making, cutting or wiring. Bench test with a separate supply: no robot circuit is connected, changed or judged. Paper of the design team for package rev 4.6 issue 8. It replaces the paper of package rev 4.5 issue 3 of 20 December 2026, which is a dated record and is not part of this package. It runs the bare lift column from a bench supply before the column is wired; no lift box is connected in it. The bench gates of the prototype set with lift box B cite it as [E5] and say which of its hold points and rules apply to the gates (11_QA/bench_gates.md).

Paper of the design team for the electrical lead. Written 19 Dec 2026 for issue 3 of package rev 4.5. The paper of issue 2 (12_Electrical_drafts/Lift_actuator_bench_test_E5_rev4.5_DRAFT.md of package rev 4.5 issue 2, not part of this package) stays as it is; this paper replaced it for issue 3 of package rev 4.5. The test uses a separate bench supply. The lift is not connected to the robot, to the lift driver -A11, to the breaker -Q20 or to any stop, brake, contactor, watchdog, enable or charge circuit, and nothing of these circuits is changed, defined or judged here.

Text of 24 Dec 2026 for package rev 4.6 issue 4, by the senior electronics engineer: the paper of 19 and 20 Dec 2026 with the ruling of the owner of the design of 23 December 2026 on the bench supply entered. Changed for it: the summary, the state line, three rows and one new row of section 1, the first paragraph of section 2 with the mains side of the supply, the box of section 2 (item 1 closed, new items 4 and 5, closing line), steps 4, 8, 9 and 12 of section 3, the first line of section 4 and item 1 of section 5. Every other step and stop criterion, the duty, the polarity check, the travel and end stops and the limits of the test are word for word those of 20 Dec 2026. The paper of 20 Dec 2026 stays as it is, as a dated record. Nothing was built, measured or powered by the design team.

HOLD of package rev 4.6 issue 8 (30 December 2026, senior electronics engineer of the design team): no voltage on the lift plug before the electrical lead has found and labelled the two motor wires (yellow, grey) with a meter on the delivered lift. No other pin pair is printed as right. The HOLD covers every step that puts motor voltage or sensor voltage on the plug or that goes by its positions: steps 3, 5, 6, 7, 8, 9, 11 and 12 of section 3. The steps are not carried out before this paper is printed again with the positions that the electrical lead has named in writing in the place of 1 and 8. Until then the numbers 1 and 8 stand in the steps as the places that he fills in, not as an instruction. Reason: the electrical lead writes in his cable list draft 4 (29 December 2026, cable C75): never go by pin number, the maker papers contradict each other; the wires are found with a meter and labelled before the lift is bolted down. The two sources: schematic v2 sheet 6 and the reported lift run of 18 December 2026 name pins 1 and 8 as the motor pins; the supplier sheet of the lift V4 (8 October 2026) names pins 1 and 7 motor plus (yellow), 2 and 4 motor minus (grey), 3 +5 V (white), 5 GND (brown), 6 Hall 2 (blue) and 8 Hall 1 (green). If the second list is right, 24 V on position 8 goes into a sensor output (box of section 2, point 6).

State: PRELIMINARY. Decision 5 answers question Q31 of issue 2 and takes two of the three supplies of issue 2 out (the battery with an inline fuse and the Mean Well unit). It does not change the state: the supply model is named (statement of the electrical lead of 21 and 22 December 2026); the mating plug and the person who may test are still not named; how the output of the supply is switched and the current is read, and whether note 3 of the schematic of the electrical lead stays, are not answered (box, points 4 and 5). State of 24 December 2026; the mating lead was named on 29 December 2026 (box, point 2), and the HOLD of issue 8 stands before every step.

## 1. Facts and their sources

| Fact | Value | Source |
|---|---|---|
| decision 5 of the owner of the design (final) | "no lift test from the battery (25.6 to 29.2 V is above the 24 V maximum). The lift test runs from a current-limited 24 V supply that can deliver at least 7 A; the SD-50B-24 is not used for it. Write it this way in the manual and answer E5 with it. The exact supply model is an open point for the electrical lead." | decision 5 of the owner of the design of 20 December 2026 (decisions record of rev 4.5, ruling K-145); order of the architect of 19 Dec 2026 (date of the open point: 9 January 2027). For the supply and the current limit this decision is followed by the ruling of the owner of the design of 23 December 2026 (row "first motion" and section 2); the quoted words stay as the record of 20 December 2026 |
| lift | DOLD Mechatronik Hexalift V4, order code BS-HM240G350530-OFF24 (upper plate without brackets), 350 mm stroke | BOM v5.8 of the electrical lead, line X-03; it replaces the order code of BOM v5.4 (row 79, MEC-018) and of schematic v2, sheet 6 |
| maker data sheet | "telescopic_lifters_en.pdf", 18 pages, opened 19 Dec 2026 | https://www.dold-mechatronik.de/documents/Datasheets/AluminumProfiles/TelescopicLifters/telescopic_lifters_en.pdf |
| motor voltage | 24 V DC | DOLD p. 5, row "Voltage"; schematic sheet 6. The maker prints 24 V DC and no tolerance; "24 V maximum" in sections 2 and 7 is the wording of decision 5 |
| maximum current | 7 A (maximum power input 144 W) | DOLD p. 5. Schematic sheet 6 says "8 A max": mismatch already listed for the electrical lead (decision K-20). The 7 A of the maker are the reading that stops this test (section 5, item 1); no current limit is set on the supply. |
| plug of the lift | Molex Mini Fit jr., cable 2000 mm | DOLD p. 5 |
| motor contacts and sensor contacts | HOLD, not confirmed: pins 1 and 8, direction by polarity; Hall 2 and 7; Hall +5 V pin 4, GND pin 3 | schematic sheet 6; decision of the owner of the design of 19 Dec 2026 (supply on pin 1 and pin 8). The supplier sheet of the lift V4 names other pins (note of issue 8 at the head of this paper). No pin pair is printed as right |
| which polarity is "up" | not printed for the Molex plug | DOLD p. 13 has a pin table only for the round plug of the maker's own controllers. Step 8 finds it by test |
| end switches | two, inside the actuator, they cut the motor at each end | DOLD p. 5; schematic sheet 6 note 1 |
| speed without load | 18 mm/s | DOLD p. 5 |
| stroke, lengths, mass | 350 mm (2 mm more or less), retracted 530, extended 880, 11.7 kg | DOLD p. 5 |
| duty | S3, 1 min on / 9 min off (10 %) | DOLD p. 3 and p. 5 |
| force | 800 N push, 400 N pull | DOLD p. 5 |
| first motion | "First lift motion only on a current-limited lab supply (DOLD)" | schematic sheet 6 note 3. Beside this note stands the ruling of the owner of the design of 23 December 2026: the supply is the Mean Well LRS-200-24 through a 10 A fuse, and no adjustable current limit is set, because the data sheet of the lift maker requires none. Whether the note stays, and whether this supply meets it, is asked of the electrical lead (open points register OP-169; box, point 5). Until his written answer the test is not started. |
| test lead | 2 x 1.5 mm2 to the Mini-Fit Jr. plug | BOM v5.4 sheet "Harness" row 46 (LIFT-MOT) |
| battery (not used for the test) | 25.6 V nominal, up to 29.2 V | BOM row 3; schematic sheet 4 |
| Mean Well SD-50B-24 (not used for the test) | 24 V, 2.1 A rated | BOM row 47; Mean Well SD-50-SPEC, https://www.meanwell.com/Upload/PDF/SD-50/SD-50-SPEC.PDF |
| bench supply of the test (ruling of the owner of the design of 23 December 2026) | Mean Well LRS-200-24, 24 V, rated 8.8 A, overload protection at 110 to 140 % of the rated output power, hiccup mode | Mean Well LRS-200-SPEC, page 2, https://www.meanwell.com/Upload/PDF/LRS-200/LRS-200-SPEC.PDF (data sheet opened by the test and validation engineer on 23 December 2026) |

## 2. Supply for the test

One supply only. Before the first lift stroke on the bench: the lift is supplied from the Mean Well LRS-200-24 (24 V, rated 8.8 A, built-in overload protection) through a 10 A fuse. The supply and its overload protection limit the current; the fuse protects the wiring. Maker data sheet of the supply, page 2: rated current 8.8 A; overload protection at 110 to 140 % of the rated output power, hiccup mode, automatic recovery. No current limit is set: the data sheet of the lift maker gives a maximum current of 7 A (page 5) and a duty of 1 min in 10 min (pages 3 and 5) and requires no current limit of the supply. The output voltage is set to 24.0 V at the output adjustment of the supply and read with a voltmeter across its output; the current is read in the plus core with the meter that the electrical lead names (box, point 4).

Mains side of the bench supply, before it is connected to the mains: (1) the mains side is wired by a qualified person and the mains terminals are covered; (2) the input voltage switch of the supply is set to the local mains; (3) the earth is checked: continuity between the earth pin of the mains plug and terminal FG of the supply. Who counts as a qualified person here is said by the electrical lead with the point "who may test". Details: OAMR2-DOC-030 (11_QA/First_power_on_and_commissioning_rev4.6.md), section 6, notes on the bench supply, and section 3, check 3.5.

The lift is not tested from the battery: the battery is at 25.6 V nominal and up to 29.2 V, above the 24 V maximum of the lift motor. The Mean Well SD-50B-24 is not used for the test.

> **To confirm by the electrical lead before first use** (no value is invented here)
>
> 1. The exact model of the supply: open point, by 9 January 2027. Closed by the statement of the electrical lead of 21 and 22 December 2026, passed on by the owner of the design: for bench tests the lift is run directly from a Mean Well LRS-200-24 power supply through a 10 A fuse.
> 2. The part number of the mating plug for the Molex Mini Fit jr. plug of the lift and of its contacts, and the number of its positions (BOM sheet "Harness" row 46: "verify DOLD plug"; the number of positions is to confirm on the delivered unit). Named by the electrical lead on 29 December 2026: ready-made lead Molex 215328-2083, 8 positions, 0.6 m, eight open wires, all black. Still open: whether the two plugs go together and latch, to check on the delivered lift first.
> 3. Who may carry out the test (instructed person, second person present or not).
> 4. How the output of the bench supply is switched off and on, with which meter the current is read, which 10 A fuse in which holder is used and which tolerance applies to the 24.0 V at the output: to confirm by the electrical lead before the first powered stroke (open points register OP-169). No current limit is set on the supply: the data sheet of the lift maker requires none.
> 5. Note 3 of sheet 6 of the schematic v2 of the electrical lead says: "First lift motion only on a current-limited lab supply (DOLD)." The data sheet of the lift maker requires no current limit, and the supply of this paper has overload protection but no adjustable limit. Whether the note stays, and whether this supply with the 10 A fuse meets it: to confirm by the electrical lead before the first powered stroke (open points register OP-169).
> 6. Which two wires of the lift lead are the motor wires (yellow, grey), and which four are the sensor wires (white, brown, green, blue), found with a meter on the delivered lift and not by pin number: to confirm by the electrical lead, with the record line of section 4. What the person does if two wires beep for yellow or for grey: to confirm by the electrical lead as well (the supplier sheet names two contacts for each of the two). Until then no motor voltage and no sensor voltage goes to the plug of the lift. The steps are not carried out before this paper is printed again with the positions that the electrical lead has named in writing in the place of 1 and 8.
>
> Until point 6 is answered and this paper is printed again, the mating plug is checked on the delivered lift, the electrical lead has said who may test (open points register OP-326 and OP-169), he has answered point 4 and he has answered in writing whether his note 3 stays (point 5; OP-169), the bench test is not started. This is a hold point for missing values; no value is invented here.

## 3. Step text for the manual

Preparation
1. Stand the lift upright on the bench and clamp or bolt it at its lower end: it weighs 11.7 kg and is 880 mm long when extended. Nothing stands on the lift: the test runs without load. 350 mm above it are free. Room temperature 10 to 40 C (DOLD p. 3).
2. The lift cable goes to nothing but the test lead. No robot harness, no driver board, no controller, no battery is connected.
3. Test lead: two cores 1.5 mm2, one red, one black, with crimped contacts in the mating housing, in positions 1 and 8 only (HOLD: point 6 of the box in section 2 comes first). No soldering, no loose wires pushed into the plug. All other positions stay empty.
4. Supply, lift not plugged in, output off: red core to plus, black core to minus. The 10 A fuse is in the plus core. Set 24.0 V.

Polarity check before the first movement
5. (HOLD, not confirmed: note at the head of this paper) Output on. Measure with a multimeter at the mating housing between position 1 and position 8: 24.0 V. Write down which position is plus ("polarity P1": plus on pin 1, minus on pin 8).
6. (HOLD, not confirmed: note at the head of this paper) Output off. Look into the mating housing: contacts sit in positions 1 and 8 only; no contact and no strand of a core is in any other cavity. If one is found: do not plug in; the test lead is corrected and step 5 is repeated.
7. (HOLD, not confirmed: note at the head of this paper) Compare the position numbers moulded on the lift plug and on the mating housing: position 1 meets pin 1, position 8 meets pin 8. If the numbers cannot be read: do not plug in, to confirm by the electrical lead.

Direction by polarity
8. (HOLD: box of section 2, point 6) The output is off (step 6). Plug the lift in with the output off. Output on for about one second with polarity P1, then off (the one second is a choice of this procedure, not a maker value). Watch the lift and read the current.
   - It moves: write down the direction for P1.
   - It does not move and no current flows: if the lift stands on the end switch of this direction (for example delivered retracted), this is the expected result. Go on with step 9.
   - It does not move and the meter shows current: end the test (section 5).
9. (HOLD, not confirmed: note at the head of this paper) Output off. Unplug the lift. Change the polarity (P2: plus on pin 8, minus on pin 1): the red and the black core change places at the supply. Output on, measure as in step 5, output off. Plug the lift in. Output on for about one second, then off. The lift must move, or move the other way than in step 8.
10. Write the result on the record: "plus on pin ... = up", and send the record to the electrical lead.

Travel and end stops
11. (HOLD: box of section 2, point 6) Polarity "up" (if it is not the polarity that is connected now: change it as in step 9, with the output off and the lift unplugged). Output on. The lift runs out and stops by itself at the upper end switch; the current falls to about 0 A. Output off. Time for the stroke: about 19 s (350 mm at 18 mm/s without load, computed from DOLD p. 5). Output off at the latest after 60 s of running in one direction. Measure the stroke: 350 mm, 2 mm more or less; extended length 880 mm.
12. (HOLD: box of section 2, point 6) Output off. Unplug the lift. Change to polarity "down" at the supply and measure it as in step 9, with the lift unplugged; output off. Plug the lift in. Output on. The lift runs in and stops by itself at the lower end switch. Output off. Retracted length 530 mm.
13. The output is off before every change of polarity and whenever the lift is plugged in or unplugged. Never reverse a running lift.

Duty
14. One run up and one run down are about 39 s of running time; the pulses of steps 8 and 9 count into it. The maker allows 1 min of running in 10 min. So: one cycle (up and down), then wait until 10 min have passed since the start of that cycle.
15. Number of cycles: one full cycle is the minimum for this check. A larger number: to confirm by the electrical lead.

## 4. What is read and recorded

- before any voltage (HOLD, box of section 2, point 6): motor wires and sensor wires found on the delivered lift lead: who, date, position and wire colour found;
- model of the supply and rating of the fuse, voltage measured in step 5;
- polarity for "up" (step 10);
- current at the start and while running, up and down;
- time per stroke, measured stroke, retracted and extended length;
- both end switches cut the motor (current about 0 A at each end);
- smooth run without jerks; noise; plug and cable not warm;
- date, name of the tester, serial number of the lift.

## 5. What stops the test (output off at once; then unplug the lift, with the output off; the lift stays unplugged; report to the electrical lead)

1. The current read on the meter stays above 7 A, the maximum current of the lift maker (maker data sheet page 5), for longer than about one second after the start (the one second is a choice of this procedure, not a maker value), or the current rises during the run, or the output voltage of the supply drops or pulses (its overload protection has acted), or the fuse blows. A blown fuse is replaced only by a fuse of the same rating and only after the cause is found.
2. No motion while current flows.
3. The lift does not stop at an end by itself. Output off at the latest after 60 s of running in one direction (DOLD duty S3, 1 min on / 9 min off).
4. Jerks, grinding noise, smell, a warm plug or cable, the lift not standing firm.
5. A contact or a strand in a position that step 3 leaves empty, or position numbers that do not match (steps 6, 7).
6. No motion and no current with both polarities: output off, unplug the lift, then check the seat of the contacts and the positions of the test lead; do not raise the voltage.

## 6. Limits of this test

- It proves that the delivered lift runs without load, in which polarity, with what current, and that its end switches cut the motor. It does not test the driver -A11, the controller -A10, the Hall signals, the holding force or any robot circuit.
- Keep hands and tools away from the moving profile: 800 N push.
- The robot stays "not for power-on" (schematic v2); this test does not change that.
