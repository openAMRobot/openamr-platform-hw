> State in package rev 4.6 issue 7 of 28 December 2026: EARLIER ISSUE, kept as history. This is the procedure of package rev 4.5 issue 3 with 120 kg on each driven wheel (decision number 1 of the owner of the design of 20 December 2026), written by the structural engineer of the design team. It is replaced by Check_at_rated_load_and_support_conditions_of_the_wheel_mounts.md of this folder, which holds the check at rated load of this package (decision A9 of the owner of the design of 21 December 2026: half of the rating of the motor wheel pair on each driven wheel, 1 minute; the load is that of point G3 of addendum 1 of the owner of the design of 24 December 2026); the step of the assembly guide follows that paper. The question Q32 of this paper is closed as a question: the rating of the motor wheel pair is decided (point G3 of addendum 1 of the owner of the design of 24 December 2026; open points register OP-219, closed; the check at rated load is OP-217). In this issue the places of this paper that spoke to the owner of the design state the present state with its register number (decision B1 of the owner of the design of 23 December 2026), and the places that named the rating as open name it as decided; no number, no load and no rule of the test is changed. A file name marked "project record" is a file of the design team outside this package.

> Package rev 4.6, material of the sheet steel parts: this paper is history. No number of it is changed; the places that spoke to the owner of the design state the present state with its register number (decision B1 of the owner of the design of 23 December 2026). Statement of the structural engineer of the design team: this paper names a yield of 140 MPa, the value of its issue, and is not written again; the parts are made of the sheet steel of package rev 4.6 (2.0 mm: S235JR (EN 10025-2) or SS400 (JIS G3101), EN 10204 3.1 certificate required; minimum yield 235 MPa or more). Table of the yield value of each calculation: sheet_parts_yield_used.csv (project record).

First-build proof test of the wheel mounts: load each driven wheel with 120 kg (1177 N) for 1 minute; accepted if OAMR2-WHB-01 shows no visible bend and its fasteners are still tight.

# Proof test of OAMR2-WHB-01 on the first robot (package rev 4.5 issue 3)

Written 19 Dec 2026, 23:41 PC clock; corrected 20 Dec 2026, 00:02 PC clock after the independent check (13_Calculations/Independent_check_of_the_calculations_issue3.md, findings C3-04 to C3-07, C3-11, C3-12). The test load is not changed: it is the decision of the owner of the design. What changed against the first state is listed in section 9. Basis: owner decision 1 on question Q1 (quoted): "Q1 WHB-01: option 5. This is an R&D laboratory robot. The acceptance criterion for WHB-01 and every bracket of the same kind is a safety factor of 1.5 against plastic collapse, with local yielding at the bump case accepted. WHB-01 (R12 in package rev 4.5) at 2.0 mm is released as it is (your values 0.61 and 0.51). Record it as owner decision with the calculation, and add a first-build proof test to the assembly manual and the open points: on the first robot, before the arms are fitted, load each driven wheel with 2 x its static share (model value) for 1 minute, then check that WHB-01 shows no visible bend and that its fasteners are still tight. No geometry change."

This paper is a procedure for the assembly guide. Calculation behind it: 13_Calculations/WHB-01_calculation_issue7.md, issue 7; numbers: issue3_calc_out.txt (project record).

## 1. When

On the first robot, after the drive group (OAMR2-WHB-01, OAMR2-WHB-02, tyre guard, hub motors), the base, the arch and the side panels are assembled and tightened as in the guide, and before the arms are fitted. Both driven wheels are tested, one after the other or together.

## 2. Test load

| Quantity | Value | Basis |
|---|---|---|
| Static share of one driven wheel (model value) | 60 kg (588.6 N) | owner decision of 19 Dec 2026 used in the calculation: robot mass 120 kg maximum, castors ignored, two driven wheels |
| Test load on one driven wheel, 2 x the static share | **120 kg (1177 N)**, measured between tyre and floor | owner decision 1 |
| What OAMR2-WHB-01 (outboard) sees | 79.9 kg (783 N) | 2 x 39.9 kg: 66.5 percent of the wheel load, lever arms of the model |
| What OAMR2-WHB-02 (inboard) sees | 40.1 kg (394 N) | 2 x 20.1 kg: 33.5 percent |
| Duration at the full load | 1 minute | owner decision 1 |
| Test load on the pair of driven wheels | 240 kg (2354 N) | 2 x 120 kg |
| Load rating of the hub motors as the project files print it | 100 kg (motor drawing B2 V1.01) or 120 kg (maker list and written answer), for the pair | the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 134 |

The test load is the load of case (a) of the calculation. It is a fixed value: it does not depend on the mass of the robot as built.

**The test load is above the load rating of the hub motors.** The test puts 120 kg on each hub motor wheel, 240 kg on the pair; the maker rates the pair at 100 kg or 120 kg. The test load is 2.4 or 2.0 times this rating, at standstill, for 1 minute. The test and its load are the decision of the owner of the design; the load is not changed here. Present state: this test is no longer a procedure of the package (the paper is kept as history), the check at rated load took its place (open point OP-217); the load on the pair of hub motors against its rating was the earlier question Q32, register entry OP-219, which is closed as a question (section 8). Whether the hub motor may carry twice its rated load at standstill for 1 minute is a statement of the maker: to confirm by the electrical lead with the maker before the test.

Mass and ballast: by the mass budget the robot without payload has 109.9 to 112.2 kg with 12.1 kg of arms (the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) lines 115 and 107), that is 97.8 to 100.1 kg without arms. This figure holds for the complete robot without arms and without payload (budget, not weighed); for that build state the ballast would be 139.9 to 142.2 kg if the castors carry nothing. It does not hold for the build state of the test: at the step of the assembly guide at which the test is done (step 35) the cover (step 36) and the upper module (steps 37 to 49, set on in step 50) are not fitted (finding GC3-01 of guide_check3.md (project record); the guide itself was not read for this paper), so the robot on the scales is lighter than the budget figure and the ballast is more. The mass of that build state cannot be taken from the mass budget, which is listed by kind of part and not by module: to confirm on the scales. Rule: the scales under the driven wheels give the real figure; ballast is added until each of them reads 120 kg (1177 N). "At least about 140 kg" stays true as a lower limit if the castors carry nothing; it is more if they carry. The robot then stands with 240 kg or more, twice its maximum mass of 120 kg, on a base floor and on castors that are not calculated for it (castor rating: to confirm on the delivered unit).

## 3. How to apply and measure the load

Plain means: two platform scales (one under each driven wheel), ballast, packers, wheel chocks. What counts is the reading of the scale under the driven wheel; it is the force that goes through the axle into the two brackets, whatever the castors carry.

### 3.1 Safety rules of the test

These rules are set by the structural engineer; the rules of the workshop come first where they ask for more.

1. No weight is added for this test: it is no longer a procedure of the package, and its load on the pair is above the rating of the motor wheel pair (register entry OP-219, the entry of Q32; sections 2 and 8).
2. Firm and level floor. At least two persons. Nobody under the robot at any time.
3. Chock both driven wheels on the scales, in front of and behind each tyre. The motor brakes may be applied in addition; they do not replace the chocks.
4. Set the height of the castor packers before any ballast is on. Change it only with the ballast off.
5. Ballast in pieces that one person can lift (limit by the rules of the workshop), placed from the side, low and evenly left and right, on the base floor only (not on covers, not on printed parts), fixed against sliding and tipping before the next piece is added.
6. While any ballast is on: look only. No hand, no tool and no feeler gauge under the base or in the wheel opening. The gaps are measured with the feeler gauge before loading and after unloading only; under load a gap may be read on a dial gauge that was set before loading and is read from outside.
7. The stop criteria of section 5 are looked at after every load step and during the minute at full load. Unload in the reverse order, evenly left and right.

### 3.2 Steps

1. Put a platform scale under each driven wheel and chock the wheels on it. Put packers under the four castors, so that the robot stands level and cannot tip. Scale: range of at least 150 kg, reading step 0.5 kg or finer (both set by the structural engineer: the range above the test load, the step below one percent of it); the type of the scales is to confirm by the assembly engineer.
2. Read both scales with the robot alone and write the values down (the two readings are the loads on the driven wheels at this build state: arms, cover and upper module not fitted; their sum is the mass of the robot only if the castors carry nothing).
3. Measure and mark as in section 4 (gaps, straight edge, paint marks) before any ballast is on.
4. Add ballast in steps until each scale under a driven wheel reads 120 kg. Load steps, set by the structural engineer: first to 60 kg (the static share), then to 90 kg, then to 120 kg on each driven wheel; after each step look at the bracket and at the stop criteria (section 5).
5. Ballast needed: at least about 140 kg by the mass budget if the castors carry nothing, more if they carry, and more at this build state (section 2; the real figure is to confirm on the delivered unit). If 120 kg on the driven wheels cannot be reached because the castors take a large share: take the ballast off, lower the castor packers (they stay under the castors as a guard against tipping), then load again.
6. Hold the full load for 1 minute by the clock. Read the scales at the start and at the end of the minute.
7. Take the ballast off, then inspect (section 4).

If two scales are not at hand: one scale under one driven wheel and a packer of the same height under the other, then change sides. If the reading of 120 kg cannot be reached with ballast that can be placed safely, stop and record the load that was reached; do not use a jack, a strap or a press against the robot without a new instruction, because that loads other parts in a way that was not calculated.

## 4. Acceptance (as the owner wrote it) and how each point is looked at

| Acceptance of the owner | How it is looked at |
|---|---|
| "WHB-01 shows no visible bend" | Before the test, on each OAMR2-WHB-01: look at the web face and at the two ends of the bracket from the wheel opening and note their state; lay a straight edge on the web only and note that it lies flat (on the bottom flange it cannot lie: the rivet nuts and the ends of the foot screws stand above it); measure the gap between the flange tip or the flange end and the base with a feeler gauge where it can enter, at the two ends of the bracket (places: to confirm on the delivered unit), and write the places and the values down. After the test, with the ballast off: the same checks at the same places. Accepted: no bend or kink to be seen by eye, the straight edge lies on the web as before, the gaps are as before within the reading of the feeler gauge. The two places to look at first are the two ends of the bracket, where the end rivet nuts are |
| "its fasteners are still tight" | Before the test: tighten as in the guide and put a paint mark across each screw head and the part beside it: the 3 foot screws M5 x 16 under the base, the 4 screws M4 of the top flange, the 3 screws M4 of the tyre guard, and the axle nut. After the test: every mark unbroken; then set the torque wrench to the tightening torque of the guide and check that no screw turns before the wrench clicks (4.0 Nm for the foot screws M5 by the rev 4.4 manual, step 2; the other torques, the torque of the axle nut among them, as in the guide: to confirm there) |

The same marks and the same look are put on OAMR2-WHB-02 (4 foot screws, 4 lug screws) for information; the owner's acceptance names OAMR2-WHB-01.

Access: the test is done with the side panel fitted, because the top flange of the bracket is screwed to it. The bottom flange is then hidden from above by the side panel and from below by the base; what can be seen is the web face in the wheel opening and the two ends of the bracket (finding C3-11 of the independent check). Where the feeler gauge can enter is to confirm on the delivered unit. The foot screws and their paint marks are under the base: they are looked at with the ballast off.

## 5. Stop criteria during loading

Take the ballast off and stop, and record what was seen, if at any step:
- the gap between the bottom flange of OAMR2-WHB-01 and the base at an end of the bracket opens by more than 0.15 mm, or keeps growing while the load is held. The limit of 0.15 mm is set by the structural engineer (the independent check proposed the same value). Reasoning: the predicted elastic opening of this gap at the full test load is 0.04 mm (389 N on the end screw over the stiffness of the flange strip, 9909 N/mm); the give of the base under the end screw (together with it up to 0.41 mm, the calculation WHB-01, issue 5 of 18 Dec 2026 (earlier issue, project record) line 371 scaled to the test load) moves flange and base together and is not seen in the gap; 0.15 mm is a value a feeler gauge or a dial gauge reads, it is 3.8 times the prediction, and it is below the 0.17 mm of lift at which the calculation has the mechanism with two hinge lines formed at the earliest. The first state of this paper had 0.5 mm here; that value lay inside the range in which the mechanism has formed and is withdrawn. Under load the gap is read on a dial gauge set before loading and read from outside; if no dial gauge can be set (to confirm on the delivered unit), the rule under load is: stop if a gap or a lift of the flange can be seen by eye that was not there before;
- a bend, a kink or a crack is seen on a bracket, on the base floor beside the wheel opening, on the arch or on a castor, or a crack is heard;
- a paint mark breaks or a screw head moves;
- the scale reading drops by itself while the ballast is unchanged;
- the robot does not stand safely, or the ballast cannot be placed safely.

## 6. Record

| Item | Left driven wheel | Right driven wheel |
|---|---|---|
| Date, robot number, name of the tester | | |
| State: arms not fitted (yes / no); side panels fitted (yes / no) | | |
| Scale (type, range, reading step) | | |
| Reading with the robot alone, kg | | |
| Reading at step 1 (target 60 kg), kg | | |
| Reading at step 2 (target 90 kg), kg | | |
| Reading at the full load (target 120 kg), start of the minute, kg | | |
| Reading at the end of the minute, kg; time held, s | | |
| Ballast used in total, kg; where it stood; fixed against sliding (yes / no) | | |
| Wheels chocked (yes / no); register entry OP-219 (Q32) read (date) | | |
| Gap flange to base before loading, feeler gauge: places and values, mm | | |
| Gap opening under load at 60 / 90 / 120 kg, only with a dial gauge read from outside, mm (stop limit 0.15 mm) | | |
| Gap after unloading, feeler gauge, same places, mm | | |
| Straight edge on the web, before / after | | |
| Visible bend of OAMR2-WHB-01 after the test (yes / no) | | |
| Paint marks unbroken: 3 foot screws, 4 top flange screws, 3 guard screws, axle nut (yes / no each) | | |
| Torque check: any screw turned (yes / no, which) | | |
| OAMR2-WHB-02, information: marks unbroken, bend seen (yes / no) | | |
| Stop criterion met (no / which) | | |
| Result: accepted / not accepted | | |

## 7. Facts: what the calculation predicts at the test load

The test load is case (a). With the minimum yield of DC01 (140 MPa) the calculation predicts, at the critical section (net section of the bottom flange at the two end rivet nuts, load split by stiffness): an elastic stress of 187.3 MPa, that is 1.34 times the minimum yield. So local yielding of the flange surface at the two end rivet nuts is to be expected in the test if the sheet is at the minimum yield; it begins at 0.747 of the test load (89.6 kg on the driven wheel, rounded down). If the delivered sheet has a yield of 188 MPa or more, no yielding is predicted (the range of the grade is 140 to 280 MPa; the mill certificate tells). The load on an end screw is 389 N: 0.410 of the governing plastic collapse load (949 N, two hinge lines, the one on the screw line in the base floor), 0.405 of the collapse load with both hinge lines in the bracket (962 N) and 0.886 of the load with one hinge line (440 N). So a collapse or a visible bend is not predicted at the test load, and the section on the screw line is not fully plastic; a permanent set too small to see (hundredths of a millimetre at the bend line; not calculated in detail) cannot be excluded for a sheet near the minimum yield. The test loads the part with 1.0 times case (a); it shows that the part does not bend visibly at that load and does not prove the safety factor 1.5.

What the test means beyond the bracket: the test load is 240 kg on the pair of hub motor wheels, against a maker rating of 100 kg or 120 kg for the pair (2.4 or 2.0 times); the ballast is at least about 140 kg; the robot stands with 240 kg or more, twice its maximum mass, on a base floor and on castors that are not calculated for it. The test load against the rating of the delivered motor wheel was the earlier question Q32 (register entry OP-219, closed as a question; section 8); the test itself gave way to the check at rated load (open point OP-217).

## 8. What is open

- Register entry OP-219 (the entry of Q32): the test load (120 kg per driven wheel, 240 kg on the pair) against the rating of the delivered motor wheel (100 kg or 120 kg for the pair in the project files when this paper was written). Present state: the rating is 120 kg for the pair by decision of the owner of the design, the value 100 kg is dropped, and the register entry OP-219 is closed as a question; the test with this load is replaced by the check at rated load (open point OP-217), and no weight is added before the answer of the electrical lead on the rating of the hub motor pair is on record. Statement of the maker on twice the rated load at standstill for 1 minute: to confirm by the electrical lead.
- Mass of the robot at the build state of the test (guide step 35, cover and upper module not fitted; no figure from the mass budget, which gives 97.8 to 100.1 kg for the complete robot without arms) and ballast needed (at least about 140 kg as a lower limit, more at this build state): to confirm on the scales. Rating of the castors; where the feeler gauge can enter and whether a dial gauge can be set: to confirm on the delivered unit.
- Type of the scales; tightening torques other than the 4.0 Nm of the foot screws, the torque of the axle nut among them (item E6); pieces and fixing of the ballast by the rules of the workshop: to confirm by the assembly engineer in the guide.
- The test is on the first robot only and is not a release test of each unit (first-build check, open point OP-217).

## 9. What changed against the first state of 19 Dec 2026, 23:41 PC clock

| Value or rule | First state | Now |
|---|---|---|
| Test load, duration, acceptance | 120 kg per driven wheel, 1 minute, no visible bend, fasteners still tight | unchanged |
| Stop limit for the gap flange to base | 0.5 mm | 0.15 mm (predicted elastic opening 0.04 mm) |
| Share of the collapse load at the test load | 0.405 | 0.410 (governing collapse load 949 N in place of 962 N) |
| Hub motor rating | "not read" | 100 kg or 120 kg for the pair; the test load is 240 kg on the pair; register entry OP-219 (Q32) |
| Ballast | "not known" | at least about 140 kg by the mass budget (139.9 to 142.2 kg), to confirm on the delivered unit |
| Gap measurement | feeler gauge at the bend line at X -106, 0, 106, also at the full load | feeler gauge at flange tip or flange end, before loading and after unloading only; under load a dial gauge read from outside, or by eye |
| Straight edge | on the web and on the bottom flange | on the web only |
| Safety rules | none | section 3.1 (chocks, ballast pieces fixed, packers set before loading, no hand under the loaded base) |
| Steps of section 3 | 6 steps | 7 steps (new step 3: measure and mark before loading) |

Change of 20 Dec 2026, 03:35 PC clock (finding GC3-01 of the independent guide check, guide_check3.md (project record)): the mass figure 97.8 to 100.1 kg and the ballast range 139.9 to 142.2 kg of the row "Ballast" above hold for the complete robot without arms; at the guide step of the test the cover and the upper module are not fitted, the robot is lighter and the ballast is more; no number is stated for that build state, the scales under the driven wheels give the real figure. Sentences changed: section 2 "Mass and ballast", section 8 second point. The test load of 120 kg (1177 N) per driven wheel and every other value are unchanged.

Change of 23 Dec 2026 (package rev 4.6 issue 4, decision B1 of the order for that issue): 8 places of sections 2, 3.1, 6, 7, 8 and 9 name the register entries OP-217 and OP-219 with their present state in place of the earlier question Q32; the paper asks nothing. No number, no load and no rule of the test changed. Change of 24 Dec 2026 (addendum 1 of the owner of the design to package rev 4.6 issue 4): the rating of the motor wheel pair is decided, so the places that named it as an open point name the register entry OP-219 as closed as a question, and section 8 gives the present state of the rating; rule 1 of section 3.1 says that no weight is added for this test. The text as issued in package rev 4.5 issue 3 is kept by the design team (project record).

Structural engineer, 20 Dec 2026
