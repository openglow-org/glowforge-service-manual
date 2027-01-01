---
title: Checks and fault finding
description: Checks of the interconnect board, and what to look at when a fan, the pump, a motor or the head does not work
---

# Checks and fault finding

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 6 V and 12 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

Look at the cables and their contacts first. Many faults in this area are a plug
that is not fully in.

## From the symptom to the cause

| What you find | Look at |
|---|---|
| Exhaust fan and coolant pump both dead | 12 V from the power supply: cable at [J7][interconnect-J7], [J3][A-J3] on Board A |
| Only the exhaust fan is dead | [J1][interconnect-J1]: 12 V on pin 2, pulses at [H1C][interconnect-H1C]. Both there: the fan |
| The fan turns, but its speed reads zero | [H1B][interconnect-H1B], pin 3 of [J1][interconnect-J1] |
| Only the pump is dead | [L3A][interconnect-L3A] high and [L2A][interconnect-L2A] near 0 V: the pump or its cable. [L3A][interconnect-L3A] high and [L2A][interconnect-L2A] at 12 V: [Q1][interconnect-Q1], [RX5][interconnect-RX5] |
| The pump runs all the time | [Q1][interconnect-Q1] shorted, or [L3A][interconnect-L3A] always high |
| The cooler does not cool (Pro models) | [G1A][interconnect-G1A] high and [G1B][interconnect-G1B] near 0 V: the cooler or its cable. [G1A][interconnect-G1A] high and [G1B][interconnect-G1B] at 12 V: [Q3][interconnect-Q3], [RX8][interconnect-RX8] |
| The coolant heater does not heat | [J1B][interconnect-J1B] high, but no 12 V on pin 4 of [J11][interconnect-J11]: [U12][interconnect-U12], [RX11][interconnect-RX11]. 12 V there: the heater |
| One coolant temperature is far off | [K1A][interconnect-K1A] for sensor A, [K1B][interconnect-K1B] for sensor B, see [the table below](#coolant-sensors) |
| All coolant temperatures are far off | 3.3 V at [K2C][interconnect-K2C], the plug at [J11][interconnect-J11] |
| Nothing in the head works | 12 V at [H1D][interconnect-H1D], 6 V at [K2D][interconnect-K2D], the filters [FBX1][interconnect-FBX1] and [FBX2][interconnect-FBX2], the head cable at [J2][interconnect-J2] |
| The head has power but does not answer | I2C bus: [J3A][interconnect-J3A] and [J3B][interconnect-J3B], 12 V when idle. [U8][interconnect-U8], [RX23][interconnect-RX23], [RX24][interconnect-RX24] |
| The board temperature is missing | [G2B][interconnect-G2B] and [G2C][interconnect-G2C], 3.3 V when idle. [U6][interconnect-U6], [U8][interconnect-U8] |
| The X axis does not move, or only hums | Motor lines from [J8][interconnect-J8] to [J9][interconnect-J9], check 8 below |
| The left Y motor does not move, or only hums | Motor lines from [J8][interconnect-J8] to [J6][interconnect-J6], check 8 below |

## Checks with a meter

Machine unplugged, power supply [discharged](/power-supply/safety/#discharging), all
cables off the board. The good values follow from the [schematic](schematic.md). GND is
[H1A][interconnect-H1A] or [J2A][interconnect-J2A].

| Check | From | To | Good | If not |
|---|---|---|---|---|
| 1. 12 V input filter | pins 20 to 22 of [J5][interconnect-J5] | [H1D][interconnect-H1D] | below 1 Ω | Open: [FBX3][interconnect-FBX3] |
| 2. 12 V to the head | [H1D][interconnect-H1D] | pins 6, 7 of [J2][interconnect-J2] | below 1 Ω | Open: [FBX2][interconnect-FBX2] |
| 3. 6 V to the head | [K2D][interconnect-K2D] | pin 5 of [J2][interconnect-J2] | below 1 Ω | Open: [FBX1][interconnect-FBX1] |
| 4. 12 V from the power supply | right row of [J7][interconnect-J7] | [J1][interconnect-J1] pin 2, [J3][interconnect-J3] pin 1, [J4][interconnect-J4] pin 1 | below 1 Ω | Broken solder joint or track |
| 5. The two 12 V supplies | right row of [J7][interconnect-J7] | [H1D][interconnect-H1D] | no short | Solder bridge or damaged board |
| 6. Short on a supply | [H1D][interconnect-H1D], [K2D][interconnect-K2D], [K2C][interconnect-K2C], right row of [J7][interconnect-J7], one after the other | GND | climbs, does not stay near 0 Ω | A shorted capacitor or chip on that supply |
| 7. Pump and cooler switch | [L2A][interconnect-L2A], then [G1B][interconnect-G1B] | GND | no short | [Q1][interconnect-Q1] or [Q3][interconnect-Q3], or a part across the output: [DX7][interconnect-DX7], [RVX1][interconnect-RVX1], [DX8][interconnect-DX8], [RVX2][interconnect-RVX2] |
| 8. Motor lines | each pin of [J8][interconnect-J8] | its pin of [J6][interconnect-J6] or [J9][interconnect-J9] | below 1 Ω, and open to the pins beside it | Bent contact, broken solder joint, solder bridge |
| 9. Heater resistor | [RX11][interconnect-RX11] upper end | [RX11][interconnect-RX11] lower end | about 1 Ω | Open: [RX11][interconnect-RX11] |

The pin pairs for check 8 are on [Connectors](connectors.md#j8).

## Checks with power on

!!! danger "The power supply next to this board is live"

    Only for trained, qualified professionals, with the laser beam path closed. Clip the
    ground lead of the meter to [H1A][interconnect-H1A] or [J2A][interconnect-J2A] before the machine is switched on.
    Then keep one hand away from the machine.

| Point | Good | If not |
|---|---|---|
| [H1D][interconnect-H1D] | 12 V | [FBX3][interconnect-FBX3], cable at [J5][interconnect-J5], [12 V of the power supply][M7] |
| Right row of [J7][interconnect-J7] | 12 V | Cable to [J3][A-J3] on Board A, [12 V of the power supply][M7] |
| [K2D][interconnect-K2D] | 6 V | [U5][interconnect-U5], [LX1][interconnect-LX1], [DX5][interconnect-DX5], [RX1][interconnect-RX1] |
| [K2C][interconnect-K2C] | 3.3 V | [U3][interconnect-U3] |
| [L3A][interconnect-L3A], [G1A][interconnect-G1A], [J1B][interconnect-J1B] | high while the control board switches the output on | Main control board, cable at [J5][interconnect-J5] |
| [L2A][interconnect-L2A], [G1B][interconnect-G1B] | near 0 V with the output on, 12 V with it off and the load plugged in | [Q1][interconnect-Q1], [Q3][interconnect-Q3] |

### Coolant sensors

The sensors are 10 kΩ NTC thermistors (B3380). Each one works against a 10 kΩ
resistor to 3.3 V, and [U4][interconnect-U4] amplifies the voltage 1.3 times. Calculated values:

| Coolant | Sensor | [J11][interconnect-J11] pin 1 or 2 | [K1A][interconnect-K1A], [K1B][interconnect-K1B] |
|---|---|---|---|
| 10 °C | 18.2 kΩ | 2.13 V | 2.77 V |
| 20 °C | 12.1 kΩ | 1.81 V | 2.35 V |
| 25 °C | 10.0 kΩ | 1.65 V | 2.15 V |
| 30 °C | 8.3 kΩ | 1.50 V | 1.95 V |
| 40 °C | 5.8 kΩ | 1.21 V | 1.58 V |
| Sensor or cable open | open | 3.3 V | at the upper end |
| Sensor or cable shorted | 0 Ω | 0 V | 0 V |

To check a sensor alone, unplug [J11][interconnect-J11] and measure the resistance in the cable
between pin 1 or 2 and pin 3.

## Taking the board out

1. Unplug the machine, discharge the power supply and measure that it is discharged
   ([Discharging](/power-supply/safety/#discharging)).
2. Take photos of all cables. [J6][interconnect-J6] and [J9][interconnect-J9] have plugs with the same number of pins.
3. Pull the plugs. Hold them at the plug, not at the cable.
4. Take out the screws at the three mounting holes and lift the board out.

When it goes back in, check that [U1][interconnect-U1] on the bottom side sits over its hole in the
case.
