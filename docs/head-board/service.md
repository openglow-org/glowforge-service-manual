---
title: Checks and fault finding
description: Checks of the head board, and what to look at when a light, a fan, the lens or the camera does not work
---

# Checks and fault finding

!!! danger "Unplug the machine first"

    This board runs on 12 V or less, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

Look at the cables and their contacts first. The head moves all the time, so the
head cable and its two plugs, [J1][head-J1] here and [J2][interconnect-J2] on the interconnect board,
come before any part on the board.

## From the symptom to the cause

| What you find | Look at |
|---|---|
| Nothing in the head works | 12 V at [R2C][head-R2C], 6 V at [T1A][head-T1A], 3.3 V at [R2A][head-R2A]. The first one that is missing shows the way: [interconnect board](/interconnect-board/service/), head cable, [U1][head-U1] |
| The head has power but does not answer | I2C bus: 3.3 V at [P2E][head-P2E] and [P2F][head-P2F] when idle. [U19][head-U19], reset at [R1C][head-R1C] high, [U11][head-U11] |
| The lens does not move | [R2F][head-R2F] low, [R2D][head-R2D] high, pulses at [R2E][head-R2E], a voltage at [P2J][head-P2J]. All there: [U12][head-U12], the motor at [J2][head-J2]. No pulses: head cable, main control board |
| The lens motor hums or loses steps | One coil open: check 7 below. [RX12][head-RX12], [RX13][head-RX13], 0.5 Ω each |
| The lens does not find its home position | [N2A][head-N2A] must change when the lens moves through its range. [U14][head-U14], [RX40][head-RX40], the magnet on the lens carrier |
| The white LED stays dark | Pulses or high at [P2C][head-P2C], 6 V at [J4][head-J4] pin 2. Both there: [Q3][head-Q3], [RX16][head-RX16], the flex cable, the LED |
| The UV LED stays dark | Pulses or high at [P2D][head-P2D], 6 V at [J4][head-J4] pin 2. Both there: [Q2][head-Q2], [RX18][head-RX18], the flex cable, the LED |
| The air assist fan does not turn | 12 V at [J4][head-J4] pins 4 and 5, pulses at [N1A][head-N1A]. Both there: the flex cable, the fan |
| The air assist fan turns, but its speed reads zero | Pulses at [P1C][head-P1C]. There: [RX27][head-RX27], [DX1][head-DX1], [RX28][head-RX28]. Missing: the fan |
| The lens purge fan does not turn | [P2A][head-P2A] high, 6 V at [J5][head-J5] pin 1. Both there: [Q4][head-Q4], [RX21][head-RX21], the fan |
| The lens purge fan is reported as faulty, but turns | The voltage at [P2B][head-P2B], [RX21][head-RX21] |
| No red dot | [P1E][head-P1E] high and 6 V at [P1D][head-P1D]: [U18][head-U18], the flex cable, the laser. [P1E][head-P1E] high, nothing at [P1D][head-P1D]: [U15][head-U15] |
| No picture from the head camera | [N4A][head-N4A], [M4C][head-M4C], [M4B][head-M4B], clock at [N4B][head-N4B]. All there: head cable, [U6][head-U6] |
| The beam is not detected | [N4D][head-N4D], above 1.24 V and steady. [U8][head-U8], [U9][head-U9], [U10][head-U10] |

## Checks with a meter

Machine unplugged, power supply [discharged](/power-supply/safety/#discharging), all
cables off the board. The good values follow from the [schematic](schematic.md). GND is
[T1B][head-T1B] or [P2G][head-P2G]. Test points go through the board and can be reached from both sides.

| Check | From | To | Good | If not |
|---|---|---|---|---|
| 1. 6 V | [T1A][head-T1A] | [J1][head-J1] pin 5, [J4][head-J4] pin 2, [J5][head-J5] pin 1 | below 1 Ω | Broken solder joint or track |
| 2. 12 V | [R2C][head-R2C] | [J1][head-J1] pins 6 and 7, [J4][head-J4] pins 4 and 5 | below 1 Ω | Broken solder joint or track |
| 3. Ground | [T1B][head-T1B] | [J1][head-J1] pins 8, 11, 14, 17 and 20, [J4][head-J4] pins 8 and 9 | below 1 Ω | Broken solder joint or track |
| 4. Short on a supply | [T1A][head-T1A], [R2C][head-R2C], [R2A][head-R2A], [N4A][head-N4A], [M4C][head-M4C], [M4B][head-M4B], one after the other | GND | climbs, does not stay near 0 Ω | A shorted capacitor or chip on that supply |
| 5. Purge fan current sense | [P2B][head-P2B] | GND | 5.6 Ω | [RX21][head-RX21] |
| 6. Lens motor current sense | upper end of [RX12][head-RX12], then of [RX13][head-RX13] | lower end | 0.5 Ω | That resistor |
| 7. Lens motor, at its plug | each pin | each other pin | Two pairs with the same low value, open between the pairs | A coil or the motor cable is open |

## Checks with power on

!!! danger "The power supply of this machine is live"

    Only for trained, qualified professionals. Clip the ground lead of the meter to [T1B][head-T1B] or
    [P2G][head-P2G] before the machine is switched on. Then keep one hand away from the machine.

| Point | Good | If not |
|---|---|---|
| [R2C][head-R2C] | 12 V | Head cable, [H1D][interconnect-H1D] and [FBX2][interconnect-FBX2] on the interconnect board |
| [T1A][head-T1A] | 6 V | Head cable, [K2D][interconnect-K2D] and [FBX1][interconnect-FBX1] on the interconnect board |
| [R2A][head-R2A] | 3.3 V | [U1][head-U1], [RX8][head-RX8] |
| [N4A][head-N4A] | 3.0 V | [U2][head-U2], [LX1][head-LX1] |
| [M4C][head-M4C] | 2.8 V | [U3][head-U3] |
| [M4B][head-M4B] | 1.5 V | [U5][head-U5] |
| [R1C][head-R1C] | 3.3 V | [RX32][head-RX32], [CX16][head-CX16] |
| [P2E][head-P2E], [P2F][head-P2F] | 3.3 V when idle | [U19][head-U19], or a chip that holds the bus low: [U11][head-U11], [U4][head-U4], [U6][head-U6] |
| [J1][head-J1] pins 9 and 10 | 12 V when idle | [U19][head-U19], [RX4][head-RX4], [RNX2][head-RNX2], head cable |
| [N4D][head-N4D] | above 1.24 V, steady | [U9][head-U9], [RX29][head-RX29], [RX30][head-RX30] |
| [P2B][head-P2B] | 0 V with the purge fan off. On: fan current x 5.6 Ω | [Q4][head-Q4], the fan |

With an oscilloscope: [N4B][head-N4B] shows the 24 MHz clock of the camera. [R2E][head-R2E] shows pulses while
the lens moves.

## Taking the board out

1. Unplug the machine, discharge the power supply and measure that it is discharged
   ([Discharging](/power-supply/safety/#discharging)).
2. Take photos of all cables.
3. Pull the plugs at [J1][head-J1], [J2][head-J2] and [J5][head-J5], and the flex cable at [J4][head-J4]. Hold them at the
   plug, not at the cable.
4. Take out the screws and lift the board out. Do not touch the camera [U6][head-U6] and the
   window of [U10][head-U10].
