Working paper of work package 6 of rev 4.6, state of 30 Dec 2026. Where it differs from the release notes, the open points register or a drawing of this package, those govern.

# Notes on the port of the lift controller firmware to the NUCLEO-G491RE (rev 4.6, WP6)

> Package copy of a working paper of the design team, with its text as written. Working file names are replaced by the names of the package files; a file name marked "project record" is a file of the design team outside this package. "The design brief" is the order of the owner of the design for package rev 4.6: his design changes and his solderless decision (Change_note_rev4.5_to_rev4.6.md). The approval of the alternative board NUCLEO-G474RE in issue 4 is superseded in issue 5; the lift controller is NUCLEO-G491RE only (input of the electrical lead of 24 Dec 2026). Where the paper names the board of the earlier design, which the NUCLEO-G491RE replaced, this copy prints that name in its history form (Nucleo-64 board and the type); a head note of the paper which says that this board is not a board of this design stays as its author wrote it. Numbers of the form K46-n are decisions of the design team in its decisions record, a project record; the release notes state those that a reader of this package needs. A script, printout or table that the paper names without a folder and that is not found in this package is a file of the working folder, a project record as well. Line numbers that the paper cites are those of the working files; in a package copy the same text can stand a few lines further down.

NUCLEO-G474RE is not a board of this design (input of the electrical lead of 24 Dec 2026): it is named in this paper only as the board that the earlier firmware was written for.

Analysis and non-safety items only. No E-stop, brake, contactor, watchdog, motor-enable, charge-inhibit or lift-permit logic is written or changed here. Where a point touches the bridge inputs it is a question for the electrical lead and the owner, never a change.

Status of every proposal in this file: Prototype candidate. Nothing here is measured; this is a review of documents.

## Package rev 4.6 issue 8: round of the electrical lead of 29 December 2026

Printed as his statement, approved by the owner of the design. No connection row of this paper is changed by it. The drafts named here were not read for this paper.

1. CAN of the lift controller on PB8 (receive) and PB9 (transmit): pending, per draft PR #30. The CAN block FDCAN1 and the lift permit messages stay the same. As he states it, the board files of Infineon show that the motor board leaves both pins free. Until the draft is merged, the rows of this paper that name PA11 and PA12 stay.
2. What the change means for this paper once it is merged: PB9 is then an output of the CAN block and no longer a pin at high impedance (section 5 and row N9), and PB8 is then the CAN input (section 1.2, row D15). Two checks get more weight: solder bridge SB34 must be open, because closed it would put the CAN output on the current reading A4; and D14 to A4 and D15 to A5 must be open on the screw shield (gate 2).
3. Question to the firmware owner: PB8 is the boot pin of the controller, and the CAN receive line rests at 3.3 V. If the option byte nSWBOOT0 leaves the boot choice to the pin, a reset with this line high can start the ST bootloader and not the lift firmware (UM Table 16 note 2; row 9 of the open list below). The electrical lead asks in his cable list draft 4 (cable U28): set the option bits nSWBOOT0 = 0 and nBOOT0 = 1 when the board is flashed, because PB8 is also the start pin (ST RM0440, section 2.6). Still open: is this step in draft PR #30 or in the flashing instruction, and is a cold start with the CAN bus connected part of the bench check?
4. Debugger of the lift controller: the electrical lead asks that the lift firmware leaves it on, because it is needed to test the watchdog on the bench: pending, per draft PR #30.
5. Screw shield: DFRobot DFR0060 in place of the DFR0131. The Hall wires go to D7 (PA8, Hall 1) and D8 (PA9, Hall 2). These are the pins of way B in section 1.2.
6. Resistors RH1 and RH2 (10 kOhm to 3.3 V) are fitted on every lift from the start; section 2.3 and test V-09d are changed for it.

## 0. Result in short

- Firmware source of the lift controller in the project files of the design team: none. Searched the working folder of the design team and the project folder (outside .venv) for *.ioc, main.c, *.ino, platformio.ini, CMakeLists.txt, stm32*.h, *.ld, Makefile, *.c, *.cpp, *.h, .git folders: 0 hits (one unrelated file, guide2\rast.c). The folder 14_Software_handoff of the released package holds three handoff documents and no code. So no patch file can be made. The GitHub command line tool is not installed, so no draft pull request either. The changes are carried in section 8 as a list of items that do not depend on any file (register, pin, timer, constant).
- Timer: STM32G491 has one 32-bit timer, TIM2. TIM5 does not exist. TIM2 can count the Hall pulses, but with the two shields stacked its two encoder inputs (CH1 and CH2) are not both free on the Arduino headers. See section 1 for the three ways out.
- Hall pins: the free header pins D2 (PA10), D4 (PB5), D7 (PA8), D8 (PA9) are 5 V tolerant (FT). D13 (PA5), D12 (PA6), D0 (PC5) are not (TT_a). 5 V tolerance holds only with the MCU supplied; with the MCU unpowered the limit is 3.6 V.
- Reset: PB4 is NJTRST with pull-up, PB3 is JTDO (floating, and TRACESWO if a debugger enables it), PB10, PB6, PA7, PC7 are in analog mode with no pull. The external 4.7 kOhm resistors are what holds the six bridge inputs low.
- ADC: the channel map of A0 to A5 is the same on both MCUs. VREF+ on the board is 3.25 V by default (jumper JP8), not 3.3 V.
- A4 is PC1 and A5 is PC0 with the bridges as shipped (SB35 and SB36 on, SB34 and SB37 off).
- Clock and flash size are the same (170 MHz, 512 KB). RAM is 112 KB against 128 KB (CCM SRAM 16 KB against 32 KB). The flash is single bank on G491.

## Sources (all opened on 20 Dec 2026)

| Tag | Document | URL |
|---|---|---|
| DS491 | STM32G491xC/xE data sheet, DS13122 Rev 4, April 2024 | https://www.st.com/resource/en/datasheet/stm32g491re.pdf |
| DS474 | STM32G474xB/xC/xE data sheet, DS12288 Rev 6, November 2021 | https://www.st.com/resource/en/datasheet/stm32g474re.pdf |
| RM | Reference manual RM0440 Rev 9, March 2025 (2140 pages) | https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf |
| UM | User manual UM2505 Rev 7, STM32G4 Nucleo-64 boards (MB1367) | https://www.st.com/resource/en/user_manual/um2505-stm32g4-nucleo64-boards-mb1367-stmicroelectronics.pdf |
| AN | Application note AN4899 Rev 4, May 2026, STM32 GPIO hardware settings (named by DS491 section 5.3.14 as the reference for GPIO properties) | https://www.st.com/resource/en/application_note/an4899-stm32-microcontroller-gpio-hardware-settings-and-lowpower-consumption-stmicroelectronics.pdf |
| IFXDS | Infineon IFX007T data sheet, Rev. 1.0, 2018-09-11 (address taken from memory, identity confirmed from the title page) | https://www.infineon.com/dgdl/Infineon-IFX007T-DS-v01_00-EN.pdf?fileId=5546d46265f064ff0166433484070b75 |
| IFXLIB | Infineon Arduino library for the BLDC shield IFX007T, source file with the default pin assignment | https://raw.githubusercontent.com/Infineon/IFX007T-Motor-Control/master/src/IFX007T-Motor-Control.cpp |
| DFR | DFRobot product page DFR0131 (record of issue 7; the shield of issue 8 is the DFR0060) | https://www.dfrobot.com/product-468.html |
| DFR60 | DFRobot wiki page DFR0060 (shield from package rev 4.6 issue 8 on) | https://wiki.dfrobot.com/dfr0060 |

Method: the three small ST PDFs and AN4899 were opened with the fetch tool and read as text (pdftotext, pdfplumber). The pin definition tables and the alternate function tables of both data sheets were extracted with pdfplumber and compared pin by pin: script and output in evidence (project record)/` (af.py, af_cmp.txt; q.py; sb.py and sb.txt for the bold default states of the solder bridge table). RM0440 is larger than the fetch tool allows (10 MB limit), so it was read page by page in a remote sandbox tool (pages 75 to 78, 95, 150, 255, 348, 355, 356, 610, 1287, 1309 to 1311, 2091, 2092, 2108, 2113, 2114); the copy there was deleted. PDF fetches used: 6 of the 8 allowed (DS491, DS474, UM, RM refused for size, AN, IFXDS). The scripts in `evidence/` read the PDF copies that the fetch tool keeps; to run them again, open the PDFs again and set the paths at the top of each script. Not opened: the Infineon board manual and the schematic of the IFX007T shield (the Infineon product page gave no content to the fetch tool), the DFRobot schematic, any DOLD document.

How the ST text is given: the documents are under ST copyright, so their statements are reported in my own words with the table or section next to each, and values, pin names and register values are copied exactly. One fragment is word for word (RM section 9.3.1, on PB3). Anyone who needs the original wording opens the table or section named.

Project inputs used: schematic v2 sheet 6 (sch_v2.txt (project record)), BOM v5.4 rows 6.03 to 6.06 and Notes rows 78 and 80, Validation plan V-09a to V-09d, controller_board_check.md (project record) section 4, the design changes and the solderless decision of the owner of the design for package rev 4.6.

## 1. Timers

### 1.1 What exists

| Timer | G474 (DS474 Table 7, Table 2) | G491 (DS491 Table 7, Table 2) |
|---|---|---|
| 32-bit general purpose | TIM2, TIM5 | TIM2 only |
| 16-bit general purpose | TIM3, TIM4, TIM15, TIM16, TIM17 | same |
| Advanced motor control, 16-bit | TIM1, TIM8, TIM20 | same |
| Basic, 16-bit | TIM6, TIM7 | same |
| Low power, 16-bit | LPTIM1 | same |
| High resolution | HRTIM1 | none |

RM Table 2 (section 1.6) says the same: general purpose timers "TIM2/3/4/5" for STM32G474, "TIM2/3/4" for STM32G491; HRTIM1 "Yes" for G474, "No" for G491.

### 1.2 Replacement for the Hall pulse counter

TIM2 is the only 32-bit timer of the G491 (DS491 section 3.24.2: 32-bit counter with autoreload, up and down counting, four channels, quadrature encoder support). Its pins on the LQFP64 package (DS491 Table 12 and Table 13, extracted in evidence/af_cmp.txt and q.py):

| TIM2 signal | Pin (AF) | Where on MB1367 (UM Table 15, 16) | I/O structure | Free with DFR0131 (record of issue 7) and IFX007T stacked |
|---|---|---|---|---|
| CH1 / ETR | PA0 (AF1 / AF14) | A0 | TT_a | no, shield analog input (A0) |
| CH1 / ETR | PA5 (AF1 / AF2) | D13 | TT_a | not used by the bridge shield, but loaded: LD2 driver on the Nucleo (SB6 on) and the D13 LED of the DFR0131 (DFR) |
| CH1 / ETR | PA15 (AF1 / AF14) | morpho CN7-17 only (SB7 on) | FT_f | free, not on the Arduino headers |
| CH2 | PA1 (AF1) | A1 | TT_a | no, shield analog input (A1) |
| CH2 | PB3 (AF1) | D3 | FT | no, INH W |
| CH3 | PA9 (AF10) | D8 | FT_fd | free |
| CH3 | PB10 (AF1) | D6 | TT_a | no, INH U |
| CH3 | PA2 (AF1) | ST-LINK virtual COM port (SB17 on) | TT_a | no |
| CH4 | PA10 (AF10) | D2 | FT_da | free |
| CH4 | PA3 (AF1) | ST-LINK virtual COM port (SB23 on) | TT_a | no |
| CH4 | PB11 (AF1) | morpho CN10-18 only | TT_a | free, not on the Arduino headers |

"Free" rests on the Infineon library default assignment (IFXLIB): IN U/V/W = 11/10/9, INH U/V/W = 6/5/3, A0 to A5 all used, pin 12 only in a debug build. Whether the shield boards connect anything else to D2, D4, D7, D8, D12, D13 on the copper is not checked by me (Infineon board manual and DFRobot schematic not opened): to confirm on the delivered unit at bench gate 2 (continuity). From package rev 4.6 issue 8 on the shield is the DFR0060; the same check is done on it. Whether the DFR0060 has an LED on D13 is to confirm on the delivered unit.

Consequence:
- Hardware quadrature counting with TIM2 (encoder mode needs CH1 and CH2) is not possible on free Arduino pins: both CH2 pins are taken (A1 and D3), and the only CH1 pin on the header (D13) is loaded by two LED circuits and is not 5 V tolerant.
- Hardware counting of one Hall channel in external clock mode needs CH1 or ETR (RM section 30.4, external clock source mode 1 and mode 2; mode 2 counts the edges of the ETR input, and the input frequency may be at most one quarter of the timer clock, otherwise the ETR prescaler has to divide it). On the headers that is D13 only (see above), or PA15 on the morpho connector.

Three ways out, in my order of preference. The choice needs the Hall data of the delivered column and is not mine to take (pins are HOLD in schematic v2 sheet 6):

| Way | Timer use | Pins | Width | Remarks |
|---|---|---|---|---|
| A | TIM2 as free-running 32-bit time base, Hall 1 on TIM2_CH3 and Hall 2 on TIM2_CH4 as input captures; edges counted in the capture interrupt, direction from the level of the other channel | D8 = PA9 (AF10), D2 = PA10 (AF10) | 32-bit time stamps, 32-bit software position | Both pins FT and on the shield screw terminals. Gives pulse period for the "Hall pulses stop" test of the homing proposal. PA9 and PA10 are the UCPD dead battery control pins: see section 3.4 |
| B | TIM1 in encoder mode on TIM1_CH1 and TIM1_CH2, 16-bit counter extended to 32 bits in the overflow interrupt | D7 = PA8 (AF6), D8 = PA9 (AF6) | 16-bit hardware, 32-bit in software | Both pins FT, on the screw terminals. TIM1 is not named for any other use in schematic v2 (PWM is on TIM3 and TIM4). Only valid if the two Hall signals are in quadrature (to confirm on the delivered unit). Encoder mode of TIM1: the advanced timer chapter of RM0440 was not opened; DS491 section 3.24.1 says only that the advanced timers can also work as complete general purpose timers, so the developer confirms it there |
| C | TIM2 hardware counter, Hall 1 on TIM2_CH1 or TIM2_ETR at PA15, Hall 2 as plain input | morpho CN7-17 (PA15), second pin free choice | 32-bit hardware | Needs a morpho connection (the design already uses CN7-6, CN7-8, CN10-12, CN10-14). PA15 would then carry a Hall signal; if SB37 were ever closed, that signal would lie on A5 (section 5). Not preferred |

Statement of the electrical lead (his input of 24 Dec 2026, printed here as his statement, not as a result of this paper): the Hall inputs move from PB2 to 5 V tolerant pins; the pin is to be set by the electrical lead (open point register OP-445). Until he names it, the two Hall lines carry the text "pin to be set by electrical lead". His cable list draft 4 of 29 Dec 2026 names them: Hall 1 on D7 (PA8), Hall 2 on D8 (PA9). The ways A, B and C above stay options of this paper; no pin is chosen here. Section 2.1 does not list PB2, and the I/O structure of PB2 was not read for this paper.

What the G474 firmware did with TIM5 is unknown without the source. On the G474 the TIM5 channel pins of the 64-pin package are PA0, PA1, PA2, PA3, PB2, PC12 and ETR on PB12 (DS474 Table 13): none of them is a free Arduino pin either, so the Hall inputs were never fixed for the earlier firmware (BOM v5.4 Notes row 78, as read when this paper was written, about the earlier board: "Actual G474 timer/Hall routing ... remain open"; history only). If the old code used TIM5 only as a 32-bit time base, TIM2 replaces it one to one, unless TIM2 is already in use there (open point 11).

Do not use D15 (PB8) for a Hall signal: PB8 is the BOOT0 pin (DS491 Table 12, pin name PB8-BOOT0; UM Table 16 note 2: the boot selection is read from this pin unless the option byte nSWBOOT0 hands it to the option byte nBOOT0). A Hall line resting high there could start the system bootloader at reset.

### 1.3 Other peripherals of the G474 that the G491 lacks

From DS474 Table 2 against DS491 Table 2, with the instance names from RM Table 2 and DS491 sections 3.18 to 3.33:

| Peripheral | G474RE | G491RE | Lost on G491 |
|---|---|---|---|
| 32-bit timers | TIM2, TIM5 | TIM2 | TIM5 |
| High resolution timer | HRTIM1 (12 channels) | none | HRTIM1 and every HRTIM1_x pin function |
| ADC | 5 (ADC1 to ADC5), 26 channels on 64 pins | 3 (ADC1 to ADC3), 24 channels on 64 pins | ADC4, ADC5 (on G491 ADC3 works in single mode only, RM Table 2) |
| DAC | 7 channels (DAC1, DAC2 external; DAC3, DAC4 internal) | 4 channels (DAC1 external, DAC3 internal) | DAC2, DAC4 |
| Comparators | 7 (COMP1 to COMP7) | 4 (COMP1 to COMP4) | COMP5, COMP6, COMP7 |
| Operational amplifiers | 6 (OPAMP1 to OPAMP6) | 4 (OPAMP1, OPAMP2, OPAMP3, OPAMP6) | OPAMP4, OPAMP5 |
| FDCAN | 3 (FDCAN1 to FDCAN3) | 2 (FDCAN1, FDCAN2) | FDCAN3 |
| I2C | 4 | 3 | I2C4 |
| SPI | up to 4 (SPI1 to SPI4, RM Table 2; DS474 Table 2 prints 3 or 4 by package) | 3 (SPI1 to SPI3) | SPI4 |
| PWM channels (all), 64 pins | 41 | 38 | 3 |
| SRAM | 128 KB (80 + 16 + 32 CCM) | 112 KB (80 + 16 + 16 CCM) | 16 KB of CCM SRAM |
| Flash organisation | single or dual bank (RM section 3.3.1) | single bank (RM section 4.3.1) | dual bank, read while write, dual boot |

The lift needs FDCAN1 only (PA11 / PA12, AF9 on both MCUs, evidence/q.py), the PWM timers TIM3 and TIM4 (schematic v2 sheet 6) and ADC1 with ADC2. All of these exist on the G491. Any use of TIM5, HRTIM1, ADC4, ADC5, DAC2, DAC4, COMP5 to COMP7, OPAMP4, OPAMP5, FDCAN3 or I2C4 in the old code must be removed or moved.

## 2. 5 V tolerant pins for the DOLD Hall outputs

### 2.1 Candidates (DS491 Table 12, LQFP64; Table 11 for the legend)

| Header pin | MCU pin | I/O structure | 5 V tolerant | Remarks |
|---|---|---|---|---|
| D2 | PA10 | FT_da | yes, as digital input | UCPD1_DBCC2 and PVD_IN are its additional functions: keep both off |
| D4 | PB5 | FT_f | yes | LPTIM1_IN1 (AF11), TIM3_CH2, TIM17_CH1 |
| D7 | PA8 | FT_f | yes | TIM1_CH1 (AF6). On G474 this pin is FT_a |
| D8 | PA9 | FT_fd | yes | TIM1_CH2 (AF6), TIM2_CH3 (AF10). UCPD1_DBCC1 |
| D14 | PB9 | FT_f | yes | must stay high impedance, section 5 |
| D15 | PB8-BOOT0 | FT_f | yes | do not use, BOOT0 (section 1.2) |
| D1 | PC4 | FT_fa | yes with no analog function enabled | USART1_TX by default (UM note under Figure 18) |
| morpho CN7-17 | PA15 | FT_f | yes | JTDI with pull-up after reset |
| D13 | PA5 | TT_a | no | 3.6 V tolerant only; LED loads |
| D12 | PA6 | TT_a | no | |
| D0 | PC5 | TT_a | no | |
| A0 to A4 | PA0, PA1, PA4, PB0, PC1 | TT_a | no | shield analog inputs |
| A5 | PC0 | FT_a | not while the ADC input is active | shield analog input |
| D6 | PB10 | TT_a | no | INH U |
| D3, D9 | PB3, PC7 | FT | yes | INH W, IN W (in use) |
| D5, D10 | PB4, PB6 | FT_c | 5 V, see below | INH V, IN V (in use) |
| D11 | PA7 | TT_a | no | IN U (in use) |

Legend (DS491 Table 11): FT means 5 V tolerant, TT means 3.6 V tolerant, the suffix _a marks a pin with an analog switch that is supplied from VDDA.

### 2.2 The rules for FT pins

- Operating limit (DS491 Table 17, VIN): TT_xx: -0.3 V to VDD + 0.3 V. FT_c: -0.3 V to 5 V. All other I/O: -0.3 V to the smaller of 5.5 V and (the lower of VDD and VDDA) + 3.6 V (note 2). Note 3: above (the lower of VDD and VDDA) + 0.3 V the internal pull-up and pull-down of the pin have to be off.
- Absolute maximum (DS491 Table 14): FT_xxx except FT_c: min(VDD, VDDA) + 4.0 V, and note 4: above 4 V the internal pull resistors have to be off. FT_c: 5.5 V. TT_xx: 4.0 V.
- MCU unpowered: with VDD = 0 the formula gives 3.6 V operating and 4.0 V absolute. AN section 5.2.2 states the same limit of 3.6 V for VDD = 0 V, and AN section 6.3 says that 5 V tolerance is guaranteed only while the STM32 is supplied. So a 5 V signal on an FT pin while the G491 is unpowered is outside the data sheet.
- Analog switch on: AN section 4.2 (note after Figure 2): once an analog peripheral is enabled on the pin, an FT pin is no longer 5 V tolerant, because the pin is then tied to the VDDA domain. AN section 5.2.2: for FT_a, FT_fa and TT_a pins with an analog input function enabled (ADC, comparator or op-amp input) the operating limit is min(VDDA, VREF+) + 0.3 V. The same section: the 5 V tolerance holds in input mode only, not with the output enabled.
- Injection (DS491 Table 15 note 3, Table 52): positive injection is not possible on FT and TT pins; for the TT_a pins and for PA9 and PA10 the positive injection limit is 0 mA. There is no clamp diode to VDD (AN section 4.2, Caution), so a series resistor does not make a TT pin safe against 5 V.

### 2.3 With open collector outputs and 10 kOhm to 3.3 V

From package rev 4.6 issue 8 on the two resistors RH1 and RH2 are fitted on every lift from the start, on the 3.3 V block (electrical lead, 29 Dec 2026). Reason that he gives: the catalogue of the lift maker of August 2022, page 73, calls the two sensor outputs open collector for the round plug; for the Molex plug the same page has the same wire colours without these words, so for this plug it is his reading.

If the Hall outputs are open collector and the two 10 kOhm pull-ups go to the 3.3 V of the Nucleo (PTFIX RD 3002765), the pin sees 0 V or 3.3 V. No 5 V reaches the pin, and with the Nucleo unpowered the pull-up rail is at 0 V too. Then even a TT pin would be inside its limits; FT pins are still the right choice because the output type is "to confirm on the delivered unit".

What must be measured on the delivered unit (V-09d of the validation plan), as the electrical lead changed it on 29 Dec 2026. The resistors are in from the start, and the sensors share the 5 V feed of the controller board. Stop rule in his words: "If a sensor line shows more than 3.6 V, we stop and I look for the cause before the lift is used." The rule "never 5 V into a controller without power" stays.
1. Taken out: the measurement of the outputs without pull-up.
2. With 10 kOhm to 3.3 V: high level and low level at the controller end of the cable. Required by DS491 Table 53: low level at most 0.3 x VDD = 0.99 V, high level at least 0.7 x VDD = 2.31 V (VDD 3.3 V); hysteresis 200 mV typical. The Hall output must sink 0.33 mA at that low level.
3. Highest voltage on the two lines with controller and sensors on, at rest and during motor PWM: not above 3.6 V (stop rule above). Taken out: the state "Hall supply on with Nucleo off", because both share one feed.
4. The Hall 5 V comes from the screw 5V of the shield, the same net as the feed of the controller board (cable list draft 4, cables C24 and C76). Check it by continuity before the first power-on.
5. Leakage of the Hall output when off, edge time with the real cable, pulses per mm and the highest pulse frequency (for the input filter and the capture prescaler), and whether the two channels are in quadrature.
If the outputs are push-pull at 5 V: FT pins accept it only while the MCU is supplied; a divider or a level shifter is then a hardware change for the senior electronics engineer, not a firmware matter.

## 3. Reset state of the bridge input pins

Bridge inputs (the solderless decision of the owner of the design): IN U/V/W = D11/D10/D9 = PA7/PB6/PC7; INH U/V/W = D6/D5/D3 = PB10/PB4/PB3.

### 3.1 What ST prints

- DS491 Table 12 note 6, attached to PA13, PA14, PA15, PB3 and PB4: after reset these five pins are in their JTAG / serial wire debug alternate function, with the internal pull-up active on PA15, PA13 and PB4 and the internal pull-down active on PA14. DS474 Table 12 note 5 says the same. Alternate function 0 of PB3 is JTDO/TRACESWO, of PB4 JTRST (DS491 Table 13).
- RM section 9.3.1: during and just after reset most I/O ports are in analog mode and the alternate functions are not active; the debug pins are the exception: PA15 is JTDI with pull-up, PA14 JTCK/SWCLK with pull-down, PA13 JTMS/SWDAT with pull-up, PB4 NJTRST with pull-up, and, in the words of the manual, "PB3: JTDO in floating state no pull-up/pull-down".
- RM section 9.4.1, GPIOx_MODER reset values: 0xABFF FFFF (port A), 0xFFFF FEBF (port B), 0xFFFF FFFF (ports C to G). For port B this is alternate function mode on PB3 and PB4 and analog mode on every other pin. RM section 9.4.4, GPIOx_PUPDR reset values: 0x6400 0000 (port A), 0x0000 0100 (port B, pull-up on PB4 only), 0 for the other ports.
- RM section 47.4.3 lists the same internal pulls on the JTAG pins (pull-up on NJTRST, JTDI and JTMS/SWDIO, pull-down on JTCK/SWCLK, none on JTDO).
- DS491 Table 11 says in general that I/Os are floating inputs during and after reset unless a note says otherwise (the reference manual is more exact: analog mode).
- DS491 Table 53: pull-up and pull-down resistors 25 / 40 / 55 kOhm (min / typ / max).

### 3.2 Consequence until the firmware configures the pins

| Signal | Pin | State after reset | With 4.7 kOhm to GND |
|---|---|---|---|
| INH V | PB4 | NJTRST input, pull-up 25 to 55 kOhm to VDD | 3.3 V x 4.7 / (4.7 + Rpu) = 0.52 V (25 k), 0.35 V (40 k), 0.26 V (55 k). Without the resistor the pin sits at VDD: half bridge V enabled |
| INH W | PB3 | JTDO in alternate function mode, floating, no pull (RM section 9.3.1). It becomes a driven output when a probe works in JTAG mode or when TRACESWO is enabled (RM Table 445); the level it then drives is not stated in the pages opened | about 0 V. Without the resistor: floating. With TRACESWO enabled: driven by the MCU against the resistor |
| INH U | PB10 | analog mode, no pull | about 0 V (leakage of a TT pin at most 150 nA, DS491 Table 53, gives under 1 mV). Without the resistor: floating |
| IN V | PB6 | analog mode, no pull (5.1 kOhm to GND possible, section 3.4) | about 0 V. Without: floating |
| IN U | PA7 | analog mode, no pull | about 0 V. Without: floating |
| IN W | PC7 | analog mode, no pull | about 0 V. Without: floating |

This is why all six 4.7 kOhm pull-downs are needed (decision of the electrical lead of 20 Dec 2026): one input is pulled up by the MCU, one is a debug output, four float. The resistors hold the inputs low from the first moment of power-up, during reset, during programming and with the Nucleo unplugged from USB, without any line of firmware. The 0.26 to 0.52 V on INH V (0.57 V at the VDD maximum of 3.6 V) must be below the low threshold of the IFX007T inhibit input. IFXDS Table 11 (section 5.4.6, VS = 24 V, Tj = 25 degC): low level voltage of INH and IN 1.1 V minimum, 1.3 V typical; high level voltage 1.6 V typical, 2 V maximum; hysteresis 300 mV typical; input current 15 to 50 uA into the pin at 0.4 V. So the computed level stays at least 0.53 V under the guaranteed low level at 25 degC. Not covered: other temperatures (the table is given at 25 degC only) and any series part between the header pin and the IFX007T on the shield (shield schematic not opened, open point 4). This time span is covered by bench gate 3.

The same reset state returns after every system reset (reset button, watchdog reset, software reset, debugger reset): RM section 9.3.2 says that the debug pins are handed to the debugger host after each device reset, and the reset values of section 9.4 apply to every reset.

### 3.3 PB3, serial wire output and the debug probe

- RM Table 445 (section 47.4.1): PB3 is JTDO in JTAG mode and becomes TRACESWO in serial wire mode when asynchronous trace is enabled. RM section 47.17.2 and Table 457: asynchronous trace needs one pin, TRACESWO on PB3, and exists in serial wire mode only.
- RM section 47.17.2: the trace pins are not assigned by default; they are assigned by the bits TRACE_IOEN and TRACE_MODE of the register DBGMCU_CR, which the debugger host writes; that register is cleared by a power-on reset and not by a system reset. RM section 47.16.3: DBGMCU_CR at 0xE004 2004, power-on reset value 0, not affected by system reset; bit 5 TRACE_IOEN, bits 7:6 TRACE_MODE.
- RM section 47.4.2: after reset all five debug port pins belong to the debugger host; the trace output is not assigned unless the debugger host programs it.
- UM Table 12: SB15 is on by default and connects T_SWO to PB3; open, it separates T_SWO from PB3 and from D3. UM Table 17 lists PB3 as D3, TIM2_CH2 and T_SWO. So on the board as shipped, D3 (INH W) is also wired to the SWO input of the on-board ST-LINK.

What follows for the start-up (analysis; I write no enable logic):
1. PB3 stays in alternate function 0 until the firmware changes GPIOB_MODER. As long as it does, a debugger that switches on the serial wire viewer turns PB3 into the trace output, and a 4.7 kOhm resistor cannot hold a driven output low. INH W belongs to the W half bridge (head light, low side), not to the lift motor, but it is one of the six inputs of bench gate 3.
2. The firmware must not set TRACE_IOEN itself and must not use SWO or ITM output (no printf over SWO) on this board. Debug text has to use another path (the ST-LINK virtual COM port on LPUART1, PA2 / PA3, SB17 and SB23 on by default, UM Table 12).
3. Debug probe setting: serial wire debug only, serial wire viewer and trace off. JTAG mode must not be used: in JTAG mode PB3 is the driven JTDO line and PB4 is NJTRST driven by the probe.
4. Because DBGMCU_CR survives every system reset, a session that had the trace on leaves PB3 driven after the reset button, after a watchdog reset and after the debugger disconnects, until the power is cycled. A power cycle of the Nucleo belongs after every debug session, before the bridge supply is applied.
5. The level that the ST-LINK SWO input puts on D3 through SB15 (pull, leakage, ST-LINK unpowered while the board runs from E5V) is not in UM2505: to measure at bench gate 3. Gate 6 forbids bridge changes, so SB15 stays as shipped.
6. Order of writes when the firmware takes over the pins: this is motor-enable logic and stays with the developer, the electrical lead and the owner (questions S1 to S4 in section 8).

### 3.4 UCPD dead battery pull-downs on PB4 and PB6

DS491 Table 12 note 5 (note 6 in DS474): after reset the USB Type-C block can switch a pull-down Rd of 5.1 kOhm onto PB6 (UCPD1_CC1) and PB4 (UCPD1_CC2). A high level on PA9 (UCPD1_DBCC1) switches it onto PB6, a high level on PA10 (UCPD1_DBCC2) onto PB4. Setting bit UCPD1_DBDIS in the register PWR_CR3 switches this behaviour off. RM section 6.4.3, PWR_CR3 bit 14 UCPD1_DBDIS: the dead battery behaviour is active after reset, and ST recommends to disable it in every application. RM section 47.4.3 repeats this for NJTRST on PB4.

Meaning here: a high level on D8 (PA9) or D2 (PA10) adds 5.1 kOhm to ground on IN V (PB6) or INH V (PB4) until the firmware sets UCPD1_DBDIS. The direction is towards low, the same as the external resistors. It matters if Hall lines with pull-ups are put on D8 or D2 (ways A and B of section 1.2): the bridge input pins then change their pull state with the Hall level until that bit is set. The same behaviour exists on the G474. Whether and when to set the bit touches INH V and IN V: question S3.

## 4. ADC

### 4.1 Channel map

| Arduino | MCU pin | G474 (DS474 Table 12) | G491 (DS491 Table 12) | Fast or slow (DS491 Table 61 notes 3, 4) | UM Table 15 |
|---|---|---|---|---|---|
| A0 | PA0 | ADC12_IN1 | ADC12_IN1 | fast | ADC12_IN1 |
| A1 | PA1 | ADC12_IN2 | ADC12_IN2 | fast | ADC12_IN2 |
| A2 | PA4 | ADC2_IN17 | ADC2_IN17 | slow | ADC2_IN17 |
| A3 | PB0 | ADC3_IN12 / ADC1_IN15 | ADC1_IN15 / ADC3_IN12 | slow | ADC3_IN12 or ADC1_IN15 |
| A4 | PC1 | ADC12_IN7 | ADC12_IN7 | slow | ADC12_IN7 |
| A5 | PC0 | ADC12_IN6 | ADC12_IN6 | slow | ADC12_IN6 |

"ADC12" means the pin reaches ADC1 and ADC2. The map is identical on both MCUs. A2 exists on ADC2 only and A3 on ADC1 or ADC3 only, so the six inputs need two converters (ADC1 with ADC2, as on the G474). ADC4 and ADC5 do not exist on the G491.

### 4.2 Resolution and reference

- Resolution: 12-bit native on both, with built-in calibration (DS491 and DS474 section 3.18). Conversion range 0 to VREF+ (DS491 Table 60, VAIN).
- Reference on the Nucleo: UM section 7.6.3 and Table 4: jumper JP8 on [1-2] is the default and feeds VREF+ from the on-board reference VREF; JP8 on [2-3] feeds it from VDD. VREF comes from a TL1431 with R33 = 10 kOhm and R34 = 33 kOhm: with SB14 open, VREF = 2.5 V x (1 + 10 / 33) = 3.258 V, which the manual calls 3.25 V; with SB14 closed it is 2.5 V. Default of SB14: off (UM Table 12, bold state, evidence/sb.txt). SB10 off by default: ferrite L2 in the VREF+ line.
- So the full scale of the lift ADC is nominally 3.25 V, not 3.3 V, on the NUCLEO-G491RE; it was the same on the board of the earlier firmware (same board MB1367). A constant of 3.3 V in the code reads 1.3 % low in volts. The tolerance of the TL1431 reference is not in UM2505; the code can measure the real VREF+ with the internal reference: VREFINT calibration value at 0x1FFF 75AA, taken at VDDA = VREF+ = 3.0 V (DS491 Table 6, same address in DS474 Table 6); temperature sensor values at 0x1FFF 75A8 and 0x1FFF 75CA (Table 5), also unchanged.
- VREF+ must be at least 2 V and at most VDDA (DS491 Table 60).

### 4.3 Scaling constants that change

Nothing changes because of the MCU: same resolution, same reference circuit (same board MB1367), same channels, same calibration addresses. What changes comes from the rev 4.6 hardware and must be set in the code as named constants:

| Constant | Old assumption (to check in the source) | Rev 4.6 value | Source |
|---|---|---|---|
| ADC reference voltage | 3.3 V if the code assumed VDD | 3.25 V nominal (JP8 [1-2], SB14 off), or measured through VREFINT | UM section 7.6.3 |
| Counts per volt | 4095 / 3.3 | 4095 / 3.258 = 1257 counts per volt | computed |
| Divider low side of A0 to A3 | 10 kOhm (shield as delivered) or 3.9 kOhm (BOM v5.4 row 6.05) | 6.49 kOhm trim in parallel with the resistor on the shield. If that is 10 kOhm (BOM v5.4 Notes row 80: "documented 47 kOhm / 10 kOhm"): 3.936 kOhm | the solderless decision of the owner of the design; shield values to confirm by the senior electronics engineer (WP2) |
| Divider ratio of A0 to A3 | 5.70 (47 k / 10 k) or 13.05 (47 k / 3.9 k) | (47 + 3.936) / 3.936 = 12.94; 29.2 V gives 2.256 V, 35.7 V gives 2.758 V; full scale 42.2 V; 10.3 mV of bus voltage per count | computed from the values above |
| A4 current sense | direct | 1 kOhm in series: no change of the DC scale (ADC input current is leakage only); two BAT85 limit the node | the solderless decision of the owner of the design |

### 4.4 Sampling time against the source impedance

DS491 Table 61 (maximum RAIN, 12 bits, ADC clock 60 MHz):

| Sampling cycles | Sampling time, ns | RAIN max, fast channels | RAIN max, slow channels |
|---|---|---|---|
| 2.5 | 41.67 | 100 Ohm | not allowed |
| 6.5 | 108.33 | 330 Ohm | 100 Ohm |
| 12.5 | 208.33 | 680 Ohm | 470 Ohm |
| 24.5 | 408.33 | 1.5 kOhm | 1.2 kOhm |
| 47.5 | 791.67 | 2.2 kOhm | 1.8 kOhm |
| 92.5 | 1541.67 | 4.7 kOhm | 3.9 kOhm |
| 247.5 | 4125 | 12 kOhm | 10 kOhm |
| 640.5 | 10675 | 39 kOhm | 33 kOhm |

The settings are SMP = 000 to 111 in ADC_SMPR1 and ADC_SMPR2 (RM section 21.4.12), and the same section requires the minimum sampling time of the data sheet to be respected for every channel. The table is the same in DS474 (Table 67). At another ADC clock the time in ns is what counts. ADC clock limit: 60 MHz for one ADC, 52 MHz with all ADCs running (DS491 Table 60).

- A0 to A3 (trim nodes): source resistance 47 k parallel 10 k parallel 6.49 k = 3.63 kOhm (with the assumed shield values). A0 and A1 are fast channels: 92.5 cycles is enough (4.7 kOhm). A2 and A3 are slow channels: 92.5 cycles allows 3.9 kOhm, a margin of 7 % only. Proposal: 247.5 cycles (SMP = 110, 4.125 us at 60 MHz) on all four. That setting also stays valid if a trim resistor opens (47 k parallel 10 k = 8.25 kOhm, under the 10 kOhm of the table), so the reading stays true while the voltage at the pin rises (the overvoltage itself is the WP2 calculation).
- A4 (PC1, slow channel): at least 1 kOhm plus the source resistance of the current sense network on the shield (not known to me). 24.5 cycles would cover 1.2 kOhm, which leaves no margin. Proposal: 92.5 cycles (3.9 kOhm) as the minimum, 247.5 cycles if the control loop allows.
- A5 (PC0, slow channel): the filtered current sense; its source resistance is the filter resistor on the shield (not known to me). Same proposal as A4.
- With 247.5 cycles one conversion takes 247.5 + 12.5 = 260 clock cycles (RM section 21.4.12), 4.33 us at 60 MHz, 26 us for six channels on one converter.
- A capacitor at an ADC node (on the shield) relaxes these numbers; the shield schematic was not opened by me.

### 4.5 Note for the ADC overvoltage calculation of WP2

AN section 5.2.1 and 5.2.2: with an analog input function enabled the maximum operating voltage at the pin is min(VDDA, VREF+) + 0.3 V. With VREF+ = 3.25 V on this board that is 3.55 V, lower than the VDD + 0.3 V = 3.6 V of DS491 Table 17. Absolute maximum for TT_xx pins: 4.0 V (DS491 Table 14). A BAT85 to 3.3 V clamps above 3.3 V by its forward voltage: the author of the WP2 calculation should use 3.55 V as the operating limit.

## 5. A4 on PC1, A5 on PC0, PB9 and PA15 high impedance

UM Table 12 (solder bridge configuration), default states from the bold print (evidence/sb.txt):

| Bridge | Default | What UM Table 12 says the bridge does |
|---|---|---|
| SB35 | ON | joins PC1 to A4 (and to CN7 pin 36) |
| SB34 | OFF | closed, it would join PB9 to A4 (and to CN7 pin 36) |
| SB36 | ON | joins PC0 to A5 (and to CN7 pin 38) |
| SB37 | OFF | closed, it would join PA15 to A5 (and to CN7 pin 38) |
| SB7 | ON | joins PA15 to morpho CN7 pin 17 |
| SB2 | ON | joins PB8 to the Arduino header; the table prints D14, while UM Table 15 gives D15 = PB8 and D14 = PB9 |
| SB15 | ON | joins T_SWO of the ST-LINK to PB3 |
| SB6 | ON | lets PA5 (D13) drive the user LED LD2 |

UM Table 15: A4 is PC1 or PB9 (ADC12_IN7 or I2C1_SDA), A5 is PC0 or PA15 (ADC12_IN6 or I2C1_SCL); default PC1 and PC0. So as shipped A4 is PC1 and A5 is PC0, and bench gate 6 keeps it so. No bridge is changed.

Why PB9 and PA15 must still be high impedance:
- Through SB34 and SB37 they are the alternative MCU pins of the same two Arduino pins: PB9 shares A4 with PC1, PA15 shares A5 with PC0. If a board ever arrives with SB34 or SB37 closed (rework, another board revision, a solder splash), PB9 lies directly on the current sense node A4 and PA15 on the filtered current sense A5. An output there, or a pull resistor, falsifies the two current readings.
- PA15 is not harmless by default: after reset it is JTDI with the internal pull-up active (RM section 9.3.1, 25 to 55 kOhm to VDD). With SB37 closed this pull-up would lie on A5.
- PB9 is also D14 (UM Table 15, CN5 pin 9, the SDA position). Shields in the Uno R3 format can join the SDA and SCL positions to A4 and A5 on their own copper. Whether the DFR0060 or the IFX007T shield does so is not known to me: bench gate 2 should show D14 to A4 and D15 to A5 open. D15 is PB8 and has the same question.

How to configure (GPIO registers, RM sections 9.4.1 and 9.4.4):
- PB9: GPIOB_MODER bits 19:18 = 11 (analog, the reset state), GPIOB_PUPDR bits 19:18 = 00. Never select I2C1_SDA (AF4), FDCAN1_TX (AF9) or a timer output on it. This line is the state before the change of the CAN pins; FDCAN1_TX on PB9 is pending, per draft PR #30.
- PA15: GPIOA_MODER bits 31:30 = 11 (analog) and GPIOA_PUPDR bits 31:30 = 00. This releases JTDI and removes its pull-up; serial wire debug keeps working on PA13 and PA14 (RM Table 446, the row with JTAG off and serial wire on). Never select I2C1_SCL (AF4) on it.
- PB8 (D15): GPIOB_PUPDR bits 17:16 = 00; DS491 Table 12 note 7 recommends a mode other than analog for PB8 after start-up if the pin is left unconnected (input without pull, MODER 00), to limit consumption.
- Analog mode keeps the pin at high impedance: output buffer off, Schmitt trigger input off, pull resistors switched off by the hardware (AN section 4.3.4, Analog configuration).
- Way C of section 1.2 (Hall on PA15) contradicts this rule and is therefore not preferred.

## 6. Clock, flash, RAM and pin functions

| Item | G474RE | G491RE | Source |
|---|---|---|---|
| Core, maximum frequency | Cortex-M4 with FPU, 170 MHz | same | DS474, DS491 page 1 and Table 2 |
| External clock on the board | 24 MHz crystal X3, default (SB25, SB26 on) | same board | UM section 7.5.1, Table 12 |
| Internal oscillators | 16 MHz RC (1 %), 32 kHz RC (5 %) | same | page 1 of both |
| Flash | 512 KB, single or dual bank; page 2 KB in dual bank mode, 4 KB in single bank mode | 512 KB, one bank, page 2 KB | DS Table 2; RM sections 3.3.1 and 4.3.1; RM Table 2 |
| SRAM1 / SRAM2 / CCM SRAM | 80 / 16 / 32 KB, total 128 KB | 80 / 16 / 16 KB, total 112 KB | DS Table 2; RM Table 2 |
| Product category in RM0440 | Category 3 | Category 4 | RM Table 1 |
| Supply | 1.71 to 3.6 V | same | DS Table 2 |

For the build this means: a new device selection (STM32G491RETx), its start-up file and interrupt vector table, its linker script (CCM SRAM half the size, total RAM 16 KB smaller), and a check of every piece of code that erases or writes flash pages (page size and bank handling differ if the G474 ran in single bank mode; the option bits DBANK and BFB2 belong to the dual bank devices, RM section 3.3.1). The same clock tree settings can be kept. Memory addresses: RM section 2.2.2, not opened.

Pins of the Arduino headers whose functions differ (evidence/af_cmp.txt, all 16 alternate functions of each pin compared):

| Header pin | MCU pin | I/O structure G474 / G491 | Alternate or additional functions missing on G491 |
|---|---|---|---|
| A0 | PA0 | same | TIM5_CH1 (AF2) |
| A1 | PA1 | same | TIM5_CH2 (AF2) |
| A3 | PB0 | same | HRTIM1_FLT5 |
| D0 | PC5 | same | HRTIM1_EEV10 |
| D2 | PA10 | FT_fda / FT_da | COMP6_OUT, HRTIM1_CHB1 |
| D3 | PB3 | same | FDCAN3_RX, HRTIM1_SCOUT, HRTIM1_EEV9 |
| D4 | PB5 | same | HRTIM1_EEV6 |
| D5 | PB4 | same | FDCAN3_TX, HRTIM1_EEV7 |
| D6 | PB10 | same | HRTIM1_FLT3; COMP5_INM, OPAMP4_VINM |
| D7 | PA8 | FT_a / FT_f | COMP7_OUT, FDCAN3_RX, HRTIM1_CHA1; ADC5_IN1, OPAMP5_VOUT |
| D8 | PA9 | FT_fda / FT_fd | COMP5_OUT, HRTIM1_CHA2; ADC5_IN2 |
| D9 | PC7 | FT_f / FT | HRTIM1_FLT5, COMP5_OUT, I2C4_SDA, HRTIM1_CHF2 |
| D10 | PB6 | same | HRTIM1_SCIN, HRTIM1_EEV4 |
| D12 | PA6 | same | DAC2_OUT1 |
| D14 | PB9 | same | HRTIM1_EEV5 |
| D15 | PB8 | same | HRTIM1_EEV8 |
| morpho CN10-12, -14 | PA12, PA11 | same | HRTIM1_FLT1, HRTIM1_CHB2 (FDCAN1 on AF9 unchanged) |
| morpho CN7-17 | PA15 | same | FDCAN3_TX, HRTIM1_FLT2; G491 adds TIM20_ETR on AF3 |
| ST-LINK COM port | PA2 | FT_a / TT_a | TIM5_CH3 |

No difference at all: A2 (PA4), A4 (PC1), A5 (PC0), D1 (PC4), D11 (PA7), D13 (PA5). Every function that schematic v2 sheet 6 uses is on the same pin with the same alternate function number on the G491: TIM3_CH2 on PA7 (AF2), TIM4_CH1 on PB6 (AF2), TIM3_CH2 (AF2) or TIM8_CH2 (AF4) on PC7, FDCAN1 on PA11 / PA12 (AF9), the six ADC inputs.

## 7. Option B bench robot (ZBLD drives): questions only

Owner decision (design change 11 of the owner of the design): on the ZBLD drives FWD or REV closed to COM means run, so there are no pull-downs on those inputs. Schematic v2 sheet 2 routes FWD / REV from H723 GPIO through the B-IO conditioning to DI1 / DI2 (NPN) and the speed as PWM to VAR / AI2 (0 to 5 V), pins HOLD. This concerns the H723 firmware, not the lift controller. The consequences are for the developer; I list questions and write no logic.

1. What is the state of the B-IO outputs to DI1 and DI2 while the H723 is in reset, unpowered, being programmed or halted by the debugger (its pins are then in analog mode or floating)? Does the conditioning stage keep "open = stop" by itself in all of these states?
2. Which level of the H723 pin means run, and what does the firmware write to these pins first at start-up?
3. What does the drive do with FWD and REV both closed, and is that state excluded by the conditioning stage or only by firmware?
4. What is the speed input level during reset and before the PWM starts (0 V = no speed?), and what are the PWM frequency and the filter time of the 0 to 5 V stage?
5. Each drive now has its own breaker 5SY4110-7. ERR / DO1 of the drives is "no conductor, not fitted" in schematic v2: how does the firmware learn that one drive is without supply, and what should it do with the other wheel?
6. After the hardware stop chain has cut and restored the drive supply, can a FWD or REV contact that is still closed start the motor without a new command?
7. Is Option B a build switch of the same H723 firmware or a setting at run time, and how is a wrong selection excluded?
8. What happens to FWD / REV during a watchdog reset of the H723 while driving? To be seen on the scope at the bench.
9. Confirm that the lift controller firmware has no interface to the ZBLD drives (none is drawn).

## 8. Change list for the developer

File-independent. "Safety-related: yes" means: a question for the electrical lead and the owner, never a change made by this team. Bench gates as in the solderless decision of the owner of the design (gate 3: reset, power-up, debug halt, watchdog reset, all six bridge inputs low on the scope, no motion; gate 4: A4 / A5 transients with the motor running, clamp current, no back-feed into the unpowered G491; gate 6: solder bridges as shipped).

| No | Item | Description | Safety-related | Test that proves it |
|---|---|---|---|---|
| N1 | Target device | Select STM32G491RETx: device define, start-up file, vector table and header of the G491 (no TIM5, HRTIM1, ADC4, ADC5, FDCAN3, I2C4 interrupts). Board name NUCLEO-G491RE | no | Build without reference to a missing peripheral; board starts, CAN3 heartbeat seen at 500 kbit/s. Precondition of gate 3 |
| N2 | RAM layout | SRAM1 80 KB, SRAM2 16 KB, CCM SRAM 16 KB (was 32 KB), total 112 KB (was 128 KB): linker regions, stack and heap limits | no | Map file inside the regions; stack fill pattern after a run on the bench |
| N3 | Flash layout | One bank of 512 KB, page 2 KB; no DBANK, no BFB2, no second bank: every page erase, parameter store or boot code address | no | Parameter save, power cycle, read back; erase addresses reviewed against RM section 4.3.1 |
| N4 | Hall counter | Replace TIM5. Way A: TIM2 clock on (RCC), 32-bit free running, ARR = 0xFFFF FFFF, input capture on CH3 (PA9, AF10) and CH4 (PA10, AF10), pins as inputs without internal pull, input filter per the measured edge. Way B: TIM1 encoder mode on CH1 (PA8, AF6) and CH2 (PA9, AF6), 16-bit count extended in the overflow interrupt. Pins are HOLD until the Hall data exist | no (counting only; the use of the count in homing and fault reaction is S6) | V-09d: pulses per mm within 1 % over 100 mm, no lost count over the full stroke in both directions. Gate 3 repeated with the Hall lines connected and both levels on D8 / D2 (section 3.4) |
| N5 | Removed peripherals | Remove or move any use of TIM5, HRTIM1, ADC4, ADC5, DAC2, DAC4, COMP5 to COMP7, OPAMP4, OPAMP5, FDCAN3, I2C4, SPI4 | no | Build; search of the source for these names gives no hit |
| N6 | ADC channels | Keep: A0 = ADC1 or ADC2 IN1, A1 = IN2, A2 = ADC2 IN17, A3 = ADC1 IN15 (or ADC3 IN12), A4 = ADC1 or ADC2 IN7, A5 = ADC1 or ADC2 IN6. Two converters (ADC1 and ADC2). ADC calibration at start as before | no | V-09a: ADC within 1 % of the meter at 0, 29.2 and 35.7 V on each of A0 to A3 |
| N7 | ADC sampling time | A0 to A3: SMP = 110 (247.5 cycles, at least 4.1 us). A4, A5: at least SMP = 101 (92.5 cycles, 1.54 us), SMP = 110 if the loop timing allows. Check the ADC clock against 60 MHz (52 MHz with all ADCs on) | no | V-09a; the reading does not change by more than 2 counts between SMP = 110 and SMP = 111. Gate 4 for A4 / A5 with the motor running |
| N8 | ADC scale constants | Reference 3.25 V nominal (JP8 [1-2]) or measured with VREFINT (calibration word at 0x1FFF 75AA, taken at 3.0 V); divider ratio from the fitted parts (12.94 with 47 k and 10 k parallel 6.49 k, to confirm); one named constant each | no (the limits that use these values are not changed by this item) | V-09a; bus voltage shown over CAN against the meter within 1 % |
| N9 | PB9 and PA15 high impedance | PB9 analog, no pull. PA15 analog, no pull (releases JTDI). PB8 input without pull. Never I2C1 on these pins | no | Gate 6: bridges as shipped. Gate 2: A4 to D14 open, A5 to CN7-17 open, A5 to D15 open. A4 / A5 readings equal with and without this setting |
| N10 | CAN | FDCAN1 on PA11 / PA12, AF9: unchanged. No FDCAN3 on this MCU. FDCAN1 on PB8 / PB9 (AF9): pending, per draft PR #30 | no | CAN3 at 500 kbit/s, no error frames, with the lift end transceiver |
| N11 | Clock tree | Unchanged: 24 MHz crystal, same PLL result. Review only | no | Timer period and CAN bit time measured on the scope |
| S1 | PB3 (INH W) and serial wire output | After reset PB3 is JTDO / TRACESWO. When does the firmware take the pin, and is it agreed that SWO, ITM and JTAG mode are never used on this board and that the Nucleo is power cycled after each debug session? | yes | Gate 3 with the probe connected, trace off and (for information) trace on, and after a system reset following a trace session |
| S2 | PB4 (INH V) pull-up | NJTRST pull-up of 25 to 55 kOhm against 4.7 kOhm gives 0.26 to 0.52 V (0.57 V at VDD 3.6 V) until the firmware takes the pin; the IFX007T reads low up to 1.1 V at 25 degC (IFXDS Table 11). Is this margin accepted over temperature, and is there any part on the shield between D5 and the INH pin? | yes | Gate 3: level of D5 on the scope from power-up to the first firmware write |
| S3 | UCPD dead battery | Should PWR_CR3 bit 14 (UCPD1_DBDIS) be set, and where in the start-up, given that it changes the pull state of PB4 and PB6, and that D8 / D2 may carry Hall lines? | yes | Gate 3 with D8 and D2 held high and held low |
| S4 | Reset causes and debug halt | The reset state of section 3.2 returns after a watchdog reset and a debugger reset. What do the PWM timers and the independent watchdog do while the core is halted (debug freeze bits, RM section 47.16, pages not opened)? The existing logic is not changed | yes | Gate 3: watchdog reset and debug halt cases, six inputs on the scope |
| S5 | PWM pins | TIM3_CH2 on PA7, TIM4_CH1 on PB6, TIM3_CH2 or TIM8_CH2 on PC7 keep pin and alternate function number on the G491. Confirm that nothing in the PWM or enable code is touched by the port | yes | Gate 3, then gate 7 after the existing approvals |
| S6 | Use of the Hall count | Homing and the Hall fault reaction (schematic v2 sheet 6, proposal awaiting the owner) read the count. If the counter changes from a 32-bit hardware count to captures or to a 16-bit count with software extension, who confirms that overflow and missed-edge handling cannot look like "Hall pulses stop"? | yes | V-09d and V-09f (gate 7), after the owner's decision on homing |

Count: 11 items that are not safety-related (N1 to N11), 6 safety-related items (S1 to S6, questions only). The 9 questions of section 7 concern the H723 firmware and are not in this count.

## 9. Open points and what blocks each

| No | Open point | Blocked by | Proposed owner |
|---|---|---|---|
| 1 | No patch, no draft pull request | No lift firmware source in the project files of the design team; GitHub command line tool not installed | the owner (access to the repository), then the firmware developer |
| 2 | Hall pins and the way (A, B or C) | Hall pins are HOLD in schematic v2; output type, pulses per mm and phase relation of the DOLD Hall signals are "to confirm on the delivered unit" (V-09d) | the electrical lead measures and sets the pins (his input of 24 Dec 2026, open point register OP-445). His cable list draft 4 of 29 Dec 2026 names PA8 and PA9; open: pulses per mm and phase relation |
| 3 | D2, D4, D7, D8, D12, D13, D14, D15 free on the copper of both shields (from issue 8 on: DFR0060 and IFX007T) | Infineon board manual and DFRobot schematic not opened by me (the Infineon page returned no content, the DFRobot wiki address returned 404) | senior electronics engineer (WP2 wiring table); bench gate 2 |
| 4 | INH V level of 0.26 to 0.57 V against the IFX007T low level of 1.1 V minimum: margin over temperature, and parts on the shield between the header and the IN / INH pins | IFXDS gives the thresholds at 25 degC only; shield schematic not opened by me | senior electronics engineer; the electrical lead at bench gate 3 |
| 5 | Resistor and capacitor values of the shield at A0 to A5 (divider ratio 12.94 and source resistance 3.63 kOhm are computed with 47 k and 10 k from BOM v5.4 Notes row 80) | shield schematic not opened by me | senior electronics engineer (WP2) |
| 6 | Level that the on-board ST-LINK puts on D3 through SB15 | not stated in UM2505 | the electrical lead, bench gate 3 |
| 7 | Timer and watchdog behaviour during debug halt | RM section 47.16 freeze registers not opened; behaviour is safety-related | firmware developer with the electrical lead |
| 8 | VREF+ is 3.25 V on the board: operating limit of the analog pins 3.55 V (section 4.5); position of JP8 and state of SB14 on the delivered boards | WP2 calculation is another author's file; boards not delivered | author of the WP2 ADC calculation; the electrical lead adds JP8 [1-2] and SB14 off to the gate 6 check |
| 9 | State of option byte nSWBOOT0 on the delivered boards (PB8 as BOOT0) | boards not delivered | firmware developer; until then D15 stays unused. This point must be answered before the CAN pair moves to PB8 and PB9 (pending, per draft PR #30); value asked for by the electrical lead: nSWBOOT0 = 0 and nBOOT0 = 1 |
| 10 | UM Table 12 names D14 as the header pin of PB8 (SB2), UM Table 15 gives D15 = PB8 | contradiction inside the ST manual | the electrical lead, continuity at gate 2 |
| 11 | Whether TIM2 is already used by the G474 firmware, and what TIM5 did there | no source | firmware developer |
| 12 | Memory map addresses and the device ID of the G491 for the build | RM section 2.2.2 not opened; they come with the ST device files | firmware developer |

## What I did not do

- No firmware was read, written or built. No patch file exists. Nothing was posted or merged.
- No measurement. Every level in this file is computed from data sheet values.
- Not opened: Infineon board manual and shield schematic, DFRobot schematic, any DOLD document, RM0440 outside the pages listed under "Method".
- The remote sandbox tool used for RM0440 showed no price; the request named only the public ST document.
- The comparison of alternate functions covers the Arduino header pins, PA2, PA3, PA11 to PA15 and PB11, not every pin of the package.

Written by the embedded firmware engineer of the design team, 2026-12-20 18:11

Text changed on 25 Dec 2026 05:12 by the firmware engineer, after the input of the electrical lead of 24 Dec 2026: title, head note, statement of the electrical lead in section 1.2, one sentence each in sections 1.2 and 4.2, owner cell of open point 2 in section 9. No technical result and no number of a section or of an open point changed; no pin chosen; no data sheet opened for this change.
