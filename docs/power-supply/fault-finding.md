---
title: Fault finding
description: From the symptom to the part
---

# Fault finding

--8<-- "includes/supply-danger.md"

## Where to start

Begin outside. The ribbon connector and your ears tell most of the story before anything is opened. All of these readings are safe low voltages, but **the open supply is not**: 400 V is present in standby.

Click the name of a part to see it marked on the drawing of its board.

| What you find | What it means | Go to |
|---|---|---|
| Nothing at all: no 3.3 V at [ribbon pin 3][ribbon 3], no click | No line voltage, no bus, or no standby supply | [No 3.3 V](#nothing-at-all-no-33-v) |
| Fuse [FX1][F-FX1] is open | A short on the mains side. Do not just replace it | [Fuse FX1 is open](#fuse-fx1-is-open) |
| 3.3 V is there, but no click of the relay | VCC_PRI missing or the line detector does not see a good line | [The PFC does not run](#the-bus-stays-near-170-v-the-pfc-does-not-run) |
| 3.3 V and click, but 12V_EN and 40V_EN bring up neither rail | Bus too low, VCC_PRI missing, or the supervisor holds both off | [The PFC does not run](#the-bus-stays-near-170-v-the-pfc-does-not-run), then [Neither rail starts](#standby-is-good-but-neither-12-v-nor-40-v-starts) |
| 12 V missing or it starts and stops again | 12 V supply, a short at a 12 V load, or a fault that [U10][S-U10] sees | [No 12 V](#no-12-v) |
| 12 V good, 40 V missing | 40 V and 60 V supply | [No 40 V and no 60 V](#no-40-v-and-no-60-v) |
| A rail is too high, too low, or drops under load | Feedback, output capacitors, buck stage | [A rail is out of its limits](#a-rail-is-out-of-its-limits-or-drops-under-load) |
| All rails good, no HV | Enable signals, HV control board, HV drive, transformer | [No HV](#all-rails-good-but-no-hv) |
| HV current too low, too high or unsteady | Command, current loop, trimmers, 60 V rail, tube | [HV current is wrong](#hv-current-too-low-too-high-or-unsteady) |
| HV stops, HV_OK stays low | Latched stop of the HV controller: a short in [Q5][B-Q5], [Q6][B-Q6] or the transformer | [The HV stops](#the-hv-stops-and-hv_ok-stays-low) |
| Supply fan does not turn, or the temperature reading is wrong | [J5][A-J5], fan, [NTC1][B-NTC1] | [Fan and temperature](#fan-and-temperature) |

### Three habits that save time

- Exchange the ribbon cable before you open the supply.
- Unplug loads one after the other. A shorted fan or pump looks like a dead 12 V supply.
- Compare with the twin. Boards A and B have nearly the same buck stage and half-bridge (table in [40 V and 60 V supply](theory/40v-60v.md)).

### When a power transistor has failed short

Its driver and its current sense usually suffer too. Check the gate resistor, the driver transistors, the source resistor and the controller **before** the new part goes in, or it dies as well. First power-up only with the series lamp.

## Cold checks with a meter

Unplugged, [C306][A-C306] discharged and measured below 10 V. Diode test, red lead on the first point, black lead on the second. The values are typical, not limits. In the other direction the reading climbs while capacitors charge, and ends at open. **A reading near 0 both ways is a short.**

#### Mains side, Board A

| Part | Points | Good | A short here means |
|---|---|---|---|
| Fuse [FX1][F-FX1], ohms | [H2][F-H2] to the [J9][A-J9] wire, wire taken off | below 1 Ω | Not a short, but the reading should be near 0. Open: FX1, or a choke on the filter board |
| Filter board, ohms | [J9][A-J9] wire to [J10][A-J10] wire, both off | about 99 kΩ | Near 0: [RV1][F-RV1] or a filter capacitor. Open: [R1][F-R1] to [R3][F-R3] or a choke |
| Bridge [BR1][A-BR1] | [A5] to [A3], [A6] to [A3] | 0.4 to 0.6 V | BR1. [FX1][F-FX1] has probably blown as well |
| Bridge [BR1][A-BR1] | [A4] to [A5], [A4] to [A6] | 0.4 to 0.6 V | BR1 |
| PFC transistors [Q11][A-Q11], [Q12][A-Q12] | [A1] to [A9] | 0.4 to 0.6 V | Q11 or Q12 (they are in parallel). Check [R13][A-R13], [R15][A-R15], [Q306][A-Q306], [Q307][A-Q307], [Q309][A-Q309], [Q310][A-Q310], [D303][A-D303], [D304][A-D304], [R317][A-R317], [R318][A-R318], [U301][A-U301] |
| PFC diode [D302][A-D302] | [A9] to [A2] | 0.6 to 1 V, through [RT1][A-RT1] | D302 |
| Bus | [A1] to [A2] | 0.7 to 1.2 V, several diodes in a row | [C306][A-C306], a film capacitor, or a pair of shorted transistors. Take off [J506][A-J506] to see on which board |
| Buck transistor [Q10][A-Q10] | [A14] to [A20] | 0.4 to 0.6 V | Q10. Check [R4][A-R4], [R510][A-R510], [QX1][A-QX1], [U502][A-U502] |
| Buck diode [D501][A-D501] | [A20] to [A2] | 0.6 to 1 V | D501 |
| Half-bridge [Q8][A-Q8], [Q9][A-Q9] | [A23] to [A2], [A21] to [A23] | 0.4 to 0.6 V | Q8 or Q9. Check the gate parts ([sheet 7]) |

#### Mains side, Board B

| Part | Points | Good | A short here means |
|---|---|---|---|
| Standby [U1][B-U1] | [B1] to [B5] | 0.4 to 0.7 V | U1. Check [D16][B-D16], [R73][B-R73], [R74][B-R74], [C33][B-C33] |
| Buck transistor [Q1][B-Q1], diode [D18][B-D18] | [B1] to [B10], [B10] to [B2] | 0.4 to 0.6 V, 0.6 to 1 V | Q1 or D18. Check [R66][B-R66], [R69][B-R69], [Q10][B-Q10], [U6][B-U6] |
| Half-bridge [Q3][B-Q3], [Q2][B-Q2] | [B14] to [B2], [B12] to [B14] | 0.4 to 0.6 V | Q3 or Q2. Check the gate parts ([sheet 16]) |

#### Output side

| Part | Points | Good | A short here means |
|---|---|---|---|
| 12 V output, [Q3][A-Q3] to [Q6][A-Q6] | [A28] to [A27] | 0.3 to 0.6 V | Q3 to Q6 or a capacitor. Take off [J1][A-J1] to [J3][A-J3], [J5][A-J5] and [J8][A-J8] first |
| 60 V rail, [D1][B-D1] | [B25] to [B24] | 0.2 to 0.6 V | D1, [C3][B-C3], [C4][B-C4], or [Q5][B-Q5] and [Q6][B-Q6] both |
| HV transistors [Q5][B-Q5], [Q6][B-Q6] | [B25] to [B30], [B30] to [B24] | 0.4 to 0.6 V | Q5 or Q6. Check [R11][B-R11], [R18][B-R18], [R6][B-R6] to [R8][B-R8], [U4][H-U4] on the HV control board |
| 40 V rail, [D2][B-D2] | [Ribbon 6] to [ribbon 25] | 0.2 to 0.6 V | D2, [C2][B-C2], [C5][B-C5], or the load on the ribbon |

## Nothing at all: no 3.3 V

|   | Check | Good | If not |
|---|---|---|---|
| 1 | AC at [J9][A-J9] and [J10][A-J10] ([M16]) | Line voltage | Cord, outlet, power switch, [FX1][F-FX1] ([Fuse FX1 is open](#fuse-fx1-is-open)), chokes on the filter board |
| 2 | VRECT ([M17]) | 140 to 170 V on a DC meter | [BR1][A-BR1] or its joints |
| 3 | BULK_400V ([M18]) | 170 V or more | [RT1][A-RT1] open: with the relay off it is the only way to [C306][A-C306]. Then [D301][A-D301], [D302][A-D302], [L4][A-L4] |
| 4 | VCC_PRI ([M19]) and +12V_STBY ([M1]) | Both there and steady | Both missing: [U1][B-U1], [R57][B-R57], [D19][B-D19], [C14][B-C14], [T2][B-T2]. **Both pulse:** an output is overloaded or the feedback is wrong, go to 5 |
| 5 | Pull the DC-DC board and measure +12V_STBY again | 12.1 V | Now good: DC-DC board. Still pulsing: [D17][B-D17], [CX2][B-CX2], [D15][B-D15], [C10][B-C10], a short on the HV control board or the supervisor |
| 6 | +12V_STBY too high (above 13 V) |   | Feedback open: [UX4][S-UX4], [RX3][S-RX3], [RX4][S-RX4], [U6][S-U6] on the supervisor, STBY_FB (supervisor [J2][S-J2] pin 2) |
| 7 | +12V_STBY good, 3.3 V or 5 V missing |   | DC-DC board: [U2][D-U2] for 3.3 V, [U3][D-U3] for 5 V. DCDC_OFF (pin 10) must be near 0 V |

!!! danger

    When the standby supply is dead, nothing drains [C306][A-C306]. It can hold 400 V for the better part of an hour.

## Fuse FX1 is open

[FX1][F-FX1] rarely blows without a cause. Work from the inlet inward and find the short with the [cold checks](#cold-checks-with-a-meter), in this order:

1. Filter board: [RV1][F-RV1], [CX1][F-CX1] to [CX3][F-CX3].
2. Board A with [J506][A-J506] taken off: [BR1][A-BR1], then [Q11][A-Q11] and [Q12][A-Q12], then [D302][A-D302], [C306][A-C306], then [Q10][A-Q10] with [D501][A-D501], then [Q8][A-Q8] with [Q9][A-Q9].
3. Board B with [J5][B-J5] taken off: [Q1][B-Q1] with [D18][B-D18], [Q2][B-Q2] with [Q3][B-Q3], [U1][B-U1].
4. When you find a shorted transistor, check its driver and its source resistor as well.
5. Replace [FX1][F-FX1] only with T12AH250V: 12 A, slow, high breaking capacity, 250 V. First power-up with the series lamp ([Performance test](performance-test.md#standby)).

## The bus stays near 170 V: the PFC does not run

At 120 VAC the bus sits at about 170 V when the PFC is off. Both main supplies then probably stay off as well, because the supervisor sees the bus too low.

|   | Check | Good | If not |
|---|---|---|---|
| 1 | VCC_PRI ([M19]) | Above 11.8 V | On Board B but not on Board A: cable [J5][B-J5] to [J506][A-J506], pin 7. Missing on both: [No 3.3 V](#nothing-at-all-no-33-v), step 4 |
| 2 | LINE_OK ([M21]) | About 2 V | High: is the line above 80 VAC? [D305][A-D305], [D306][A-D306], [C307][A-C307], [R319][A-R319], [R332][A-R332], [R335][A-R335], [U303][A-U303] |
| 3 | Relay: voltage across [RT1][A-RT1] | Near 0 V | LINE_OK is good, but the relay is off: [Q1][A-Q1], [Q2][A-Q2], [R19][A-R19], [C14][A-C14], [D1][A-D1], relay coil |
| 4 | PFC feedback ([M20]) while the bus is at 170 V | About 1.27 V | Near 0 V: [Q304][A-Q304] or [Q305][A-Q305] shorted, [C309][A-C309], or [R305][A-R305], [R312][A-R312], [R322][A-R322] open. Much more than 1.27 V: [R327][A-R327] open |
| 5 | Gate drive of [Q11][A-Q11] ([A8]) | Pulses, 0 V to VCC_PRI | None: current sense [R317][A-R317], [R318][A-R318], [R321][A-R321], then [U301][A-U301]. At the driver but not at the gate: [Q306][A-Q306], [Q309][A-Q309], [R10][A-R10], [R13][A-R13] |
| 6 | Bus rises, but not to 400 V, or falls under load | 382 to 419 V | [D302][A-D302], one of [Q11][A-Q11] and [Q12][A-Q12] open, [L4][A-L4], [C306][A-C306] worn, divider [R305][A-R305] to [R327][A-R327] off value |

## Standby is good, but neither 12 V nor 40 V starts

|   | Check | Good | If not |
|---|---|---|---|
| 1 | Bus ([M18]) | 382 to 419 V | [The PFC does not run](#the-bus-stays-near-170-v-the-pfc-does-not-run) |
| 2 | 12V_EN and 40V_EN at Board B [J3][B-J3] pins 17 and 24 | About 3.3 V | Control board, ribbon cable, connector J3 |
| 3 | +5V ([M2]) | 5.0 V | DC-DC board, [U3][D-U3]. Without 5 V the LEDs of [UX3][S-UX3] and [U1][S-U1] stay dark, and both supplies stay off |
| 4 | VCC_PRI on both boards ([A12], [B3]) | Above 11.8 V | [No 3.3 V](#nothing-at-all-no-33-v), step 4 |
| 5 | BULK_SENSE ([M24]) | 2.22 to 2.51 V | Divider on Board B ([sheet 15]) or [R44][S-R44] on the supervisor |
| 6 | OPTO_OFF: supervisor [D6][S-D6] pin 2 to GND | Near 0 V | High with a good bus: [UX6][S-UX6], [UX7][S-UX7], [U12][S-U12] on the supervisor |

## No 12 V

A fault that the supervisor sees is latched. Take 12V_EN low and high again after every try.

|   | Check | Good | If not |
|---|---|---|---|
| 1 | PSONB ([SV1]) with 12V_EN high | Below 0.8 V | [U9][S-U9] on the supervisor, [RX14][S-RX14] to [RX19][S-RX19] |
| 2 | FPOB ([SV2]) at the moment of switching on | Goes low and stays low | High at once: +5V or +3V3 is out of its limits ([M2], [M3]). **Low, then high:** 12 V did not come up or is overloaded, go on |
| 3 | Take the loads off: [J1][A-J1], [J2][A-J2], [J3][A-J3], [J5][A-J5] and the ribbon loads. **Leave [J8][A-J8] in place**, the sense lines run through it | 12 V comes up | Now good: one of the loads is shorted. Plug them back one by one |
| 4 | SHDN_A ([M23]) | Near 0 V while it tries | Above 5 V: [UX3][S-UX3], [QX2][S-QX2], [RX10][S-RX10] on the supervisor, cable [J5][B-J5] to [J506][A-J506] pin 6 |
| 5 | VREF_A ([M22]) | 5.0 V | [R65][A-R65], [U502][A-U502], or a short on VREF_A (isolator board, [U11][A-U11]) |
| 6 | Buck A COMP ([A19]) and gate drive ([A16]) | COMP above about 1.5 V, pulses | COMP held low: [Q603][A-Q603], [Q601][A-Q601], [C603][A-C603], [U602][A-U602]. COMP good and no pulses: [R7][A-R7], [C548][A-C548], [C549][A-C549], [U502][A-U502] |
| 7 | BULK_400V to HB_NEG_A ([M25]) | Rises to about 320 V when the supply starts | Pulses at [A16] but no voltage: [Q10][A-Q10], [R4][A-R4], [D501][A-D501], [L3][A-L3] |
| 8 | HB_HO and HB_LO ([A25], [A26]) | Square waves in opposite phase | [U6][A-U6], [R6][A-R6], [C33][A-C33], or [Q13][A-Q13] holding pin 3 low |
| 9 | HB_MID ([A23]) and the gates ([A22], [A24]) | HB_MID: square wave. Gates: as in [these pictures](theory/12v.md#gate-pulses-on-the-scope) | One half missing: [Q8][A-Q8] or [Q9][A-Q9], [T3][A-T3], [D4][A-D4] to [D10][A-D10], [Q17][A-Q17], [Q18][A-Q18], [C36][A-C36] |
| 10 | Output side: [Q3][A-Q3] to [Q6][A-Q6], [L5][A-L5], capacitors, isolator board | No short, gates driven ([A29], [A31]) | A shorted transistor there looks like an overload to the buck stage |

## No 40 V and no 60 V

|   | Check | Good | If not |
|---|---|---|---|
| 1 | 40V_EN at Board B [J3][B-J3] pin 24, with 12 V already on | About 3.3 V | Control board, ribbon |
| 2 | SHDN_B ([M23]) | Near 0 V | Above 5 V: [U9][S-U9], [DX1][S-DX1], [QX1][S-QX1], [RX6][S-RX6], [U1][S-U1] on the supervisor. Also PGO ([B34]): when it is high, it keeps Board B off |
| 3 | VREF_B ([M22]) | 5.0 V | [R64][B-R64], [U6][B-U6] on Board B, a short on VREF_B |
| 4 | BULK_400V to HB_NEG_B ([M26]) | Rises to about 200 V when the supply starts, 340 V with HV on | Buck stage: [Q1][B-Q1], [D18][B-D18], [L1][B-L1], [R69][B-R69], [U6][B-U6], COMP held low by [Q8][B-Q8] or [Q9][B-Q9], [U5][B-U5] |
| 5 | HB_B_HO and HB_B_LO ([B15], [B16]) | Square waves | [U7][S-U7], [U2][S-U2], [Q3][S-Q3] on the supervisor |
| 6 | HB_SW_B ([B14]) and the gates ([B11], [B13]) | HB_SW_B: square wave. Gates: as in [these pictures](theory/40v-60v.md#gate-pulses-on-the-scope) | [Q2][B-Q2], [Q3][B-Q3], [T3][B-T3], [D20][B-D20] to [D27][B-D27], [Q11][B-Q11], [Q12][B-Q12], [C38][B-C38] |
| 7 | Load on +60V: diode test [B25] to [B30] and [B30] to [B24] | No short | [Q5][B-Q5] or [Q6][B-Q6] shorted. Both rails then stay down |
| 8 | [D1][B-D1], [D2][B-D2], [C2][B-C2] to [C5][B-C5] | No short | Replace. Check the snubbers [R80][B-R80], [R81][B-R81] with [C51][B-C51], [C52][B-C52] |
| 9 | +40V good at [DX1][B-DX1] or [J6][B-J6] pin 1, but not at [ribbon pin 25][ribbon 25] |   | Shunt [R54][B-R54], [R55][B-R55], connector [J3][B-J3] |

## A rail is out of its limits or drops under load

| What you see | Look at |
|---|---|
| 12 V too high, then [U10][S-U10] stops the supply | Feedback open: [U605][A-U605], [U602][A-U602], [R615][A-R615], [R616][A-R616], [R611][A-R611], [R606][A-R606] |
| 12 V sags under load, 40 V stays good | Current limit of the buck stage reached too early: [R510][A-R510], [Q10][A-Q10], [L3][A-L3]. Synchronous rectifiers not driven: isolator board. Shunt [R5][A-R5], [R504][A-R504] and its joints |
| 40 V and 60 V both wrong by the same share | [U4][B-U4], [U5][B-U5], [R23][B-R23], [R25][B-R25], [R28][B-R28], [R30][B-R30] |
| 60 V good, 40 V low (or the other way round) | [D2][B-D2], [C2][B-C2], [C5][B-C5] (or [D1][B-D1], [C3][B-C3], [C4][B-C4]). Remember that the two rails share one feedback: a load on one moves the other |
| Every rail sags when the HV fires | Bus sags: [C306][A-C306] worn, PFC limited, low line voltage, [RT1][A-RT1] not bypassed by the relay |
| Ripple at 120 Hz | [C306][A-C306], PFC control loop ([C313][A-C313], [C314][A-C314], [R323][A-R323]) |
| Ripple at the switching frequency | Output capacitors: 12 V: [C6][A-C6], [C15][A-C15] to [C19][A-C19]. 60 V: [C3][B-C3], [C4][B-C4]. 40 V: [C2][B-C2], [C5][B-C5]. 12 V standby: [CX2][B-CX2] |
| Whine or ticking | A stage that starts and stops: short load, worn capacitor in a control supply ([C10][B-C10] on Board B, [C14][B-C14]) |

## All rails good, but no HV

Work with the dummy load, never with an open output. The machine sends HV_EN and LASER_ON only when the lid, the coolant and its own checks allow it.

|   | Check | Good | If not |
|---|---|---|---|
| 1 | HV_EN and LASER_ON at Board B [J3][B-J3] pins 16 and 12, LASER_PWM at pin 13, while firing | 3.3 V, 3.3 V, pulses | Control board, interlocks, ribbon |
| 2 | Short cable [J6][B-J6] to [J2][B-J2] on Board B | Plugged in, no broken wire | Without it the HV control board gets no signals |
| 3 | LINE ([M11]) while firing | 1.7 V | Near 0.3 V: HV_EN or LASER_ON missing, [D6][B-D6]. About 1.2 V or less: +60V too low, [R17][B-R17], [R16][B-R16] |
| 4 | +12V_STBY at HV control [J1][H-J1] pin 4 | Above 11 V | Joint of J1, a short on the HV control board |
| 5 | LVG and HVG ([B28], [B29]) | Pulses, 0 to about 12 V | CSS ([HC1]) stays low: [U5][H-U5], [Q1][H-Q1]. CSS rises, still no pulses: [U4][H-U4], I_SEN ([B27]) not near 0 V |
| 6 | HV_SW ([B30]) | Square wave 0 to 64 V | [Q5][B-Q5], [Q6][B-Q6], [R11][B-R11], [R18][B-R18], [R6][B-R6] to [R8][B-R8] |
| 7 | HV current at the sense resistor ([M13]) | Follows the PWM | HV_SW good, no current: load or red wire open, **stop at once**. Otherwise the potted transformer |
| 8 | HV_I_MON ([M15]) against [M13] | 0.165 V per mA | Current flows but [M15] reads 0: [R26][B-R26], [R27][B-R27], [U3][B-U3]. **The loop then drives the tube to maximum.** HV_I good, [M15] wrong: [U8][B-U8], [Q4][B-Q4] |

## HV current too low, too high or unsteady

| What you see | Look at |
|---|---|
| Steady on the dummy load, unsteady in the machine | The tube, its wiring, RX3, the return wire. The supply is good |
| Reaches the set current at low power only | +60V sags while firing ([A rail is out of its limits](#a-rail-is-out-of-its-limits-or-drops-under-load)), frequency range too narrow ([VR1][H-VR1], [VR2][H-VR2], [Adjustments](adjustments.md)), [Q5][B-Q5] or [Q6][B-Q6] weak, a part of the doubler \* |
| Always too high or too low by the same share | PWM voltage at [HC2] on the HV control board (must be 3.3 V x PWM), [R26][B-R26] (82.5 Ω), [R20][B-R20], [R21][B-R21], [U3][B-U3] on Board B |
| Does not follow the PWM at all | [R16][H-R16], [R14][H-R14], [C15][H-C15], [C13][H-C13], [U3][H-U3], [U2][H-U2], [U1][H-U1] on the HV control board |
| Ripple at the PWM frequency | [C15][H-C15], [C13][H-C13]. Too low a PWM frequency at the control board or the controller |
| Bursts below a few percent | Normal: the controller pauses at very low power |

## The HV stops and HV_OK stays low

[U4][H-U4] has seen more than about 25 A in [Q5][B-Q5] (I_SEN above 1.5 V) and has latched. It stays off until the power switch has been off for some seconds. If it happens again at the lowest power, look for a short:

- [Q5][B-Q5] and [Q6][B-Q6] ([Cold checks](#cold-checks-with-a-meter)). One shorted transistor puts the full 60 V across the other.
- [R6][B-R6] to [R8][B-R8]: together 0.06 Ω. A cracked resistor makes the reading too high, and [U4][H-U4] stops too early.
- The potted transformer: compare the frequency and the current of [Q5][B-Q5] with a good supply. Inside it, a shorted diode or capacitor of the doubler \* or a shorted turn loads the bridge. The assembly can only be replaced as a whole.
- Arcs: look and listen in the dark at the red wire, the tube ends and the transformer. A flashover shows up as a short overload.

HV_OK low without any firing: +12V_STBY at the HV control board, [R42][B-R42] and +3V3, [U4][H-U4]. A dip of a few milliseconds at low power is normal.

## Fan and temperature

### Supply fan at J5

It gets +12V directly, without speed control and without a speed signal. The control board cannot see that it stands still. It must turn whenever +12V is on. 12 V at [J5][A-J5] and no movement: fan. Ratings: 12 V DC, 0.35 A, brushless, 50 x 50 x 15 mm. The new one should move at least as much air.

### Intake fans at J1 and J2

Speed control (FAN_PWM) and speed signals (TACH1, TACH2) only pass through the supply: ribbon pins 9 to 11, Board B [J4][B-J4], cable, Board A [J8][A-J8].

### Temperature signal

[NTC1][B-NTC1] on Board B lies between +3V3 and [ribbon pin 15][ribbon 15], [R46][B-R46] between pin 15 and GND. Warmer means a higher voltage. Stuck at 0 V: NTC1 open or [C32][B-C32] shorted. Stuck at 3.3 V: NTC1 shorted or R46 open.

The supply itself does not switch off when it gets hot. Only the control board reacts. A clogged fan or blocked air path therefore ages the capacitors first.

## After the repair

Clean off the flux, check the gap between the mains side and the output side, and run the whole [performance test](performance-test.md) from step 1.
