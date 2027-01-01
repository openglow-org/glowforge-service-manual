---
title: Theory of operation
description: How the interconnect board works, with its supplies, switched outputs, temperature measurement, bus and signal lines
---

# Theory of operation

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 6 V and 12 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

This page starts with the whole board and then takes one area after the other. The
circuits are on the [schematic](schematic.md). "Calculated" means worked out from the
part values.

## The board at a glance

<figure markdown>

[![Block diagram of the interconnect board](images/block-diagram.svg)](images/block-diagram.svg)

<figcaption markdown="span">Red: supplies. Blue: signals. Gray boxes: the parts of the machine on the cables.</figcaption>

</figure>

The board has no processor. The main control board decides what runs. The
interconnect board passes its signals on, switches the large loads and sends the
temperatures back.

## What runs in which state

| State | Live on this board | Dead |
|---|---|---|
| Power supply off or in standby | nothing | everything |
| 12 V on, all enable signals low | +12V_PSU, +12V, 6 V, 3.3 V, temperature measurement, bus | pump, cooler, heater |
| PUMP_EN, TEC_EN or HEATER_EN high | the same, and the output of that signal | the other outputs |

[RX6][interconnect-RX6], [RX9][interconnect-RX9] and [RX31][interconnect-RX31] pull the three enable lines to ground. With [J5][interconnect-J5]
unplugged, the pump, the cooler and the heater stay off.

## Two 12 V supplies

Schematic sheet [3](schematic.md#sheet-3). The board gets 12 V twice, and does not join the two:

| Net | Comes from | Feeds |
|---|---|---|
| +12V_PSU | [J7][interconnect-J7], from [J3][A-J3] on Board A of the power supply | Exhaust fan, coolant pump, cooler |
| +12V | [J5][interconnect-J5], from the main control board, through the filter [FBX3][interconnect-FBX3] | Head, 6 V converter, coolant heater, I2C bus buffer |

The fan, the pump and the cooler draw their current straight from the power supply. Their
noise stays away from the 12 V of the electronics and the head. [CX4][interconnect-CX4] on
+12V_PSU and [CX1][interconnect-CX1] on +12V store energy for load steps. The ground is common.

## 6 V for the head

Schematic sheet [3](schematic.md#sheet-3). [U5][interconnect-U5] is a step-down converter with the switch inside. While the
switch is on, current flows from +12V through [RX1][interconnect-RX1] and [LX1][interconnect-LX1] into [CX11][interconnect-CX11]. When it
turns off, the current in [LX1][interconnect-LX1] keeps flowing through [DX5][interconnect-DX5].

- **Regulation:** [RX3][interconnect-RX3] and [RX4][interconnect-RX4] divide the 6 V. [U5][interconnect-U5] keeps the divided voltage at
  its 1.25 V reference.
- **Current limit:** [U5][interconnect-U5] ends each pulse when [RX1][interconnect-RX1] drops about 0.3 V. That is
  about 1.7 A peak (calculated).
- **Frequency:** set by [CX9][interconnect-CX9].
- **Ringing:** [RX2][interconnect-RX2] and [CX10][interconnect-CX10] damp the switch node.

The 6 V goes to the head through the filter [FBX1][interconnect-FBX1], the 12 V through [FBX2][interconnect-FBX2].

## 3.3 V

[U3][interconnect-U3] is a linear regulator that makes 3.3 V from the 6 V. It feeds [U1][interconnect-U1], [U4][interconnect-U4], [U6][interconnect-U6],
the 3.3 V side of [U8][interconnect-U8] and the thermistors. The main control board has its own
3.3 V. The chain is +12V, 6 V, 3.3 V: when one fails, all that follow are dead too.

## Coolant pump and cooler

Schematic sheet [4](schematic.md#sheet-4). Both circuits work the same way. The load has 12 V on pin 1 all
the time, and a transistor connects pin 2 to ground.

| | Coolant pump | Cooler (Pro models) |
|---|---|---|
| Signal, high = on | PUMP_EN | TEC_EN |
| Transistor | [Q1][interconnect-Q1] | [Q3][interconnect-Q3] |
| Gate resistor | [RX5][interconnect-RX5] | [RX8][interconnect-RX8] |
| Gate clamp | [DX10][interconnect-DX10] | [DX11][interconnect-DX11] |
| Clamps across the output | [DX7][interconnect-DX7], [RVX1][interconnect-RVX1] | [DX8][interconnect-DX8], [RVX2][interconnect-RVX2] |
| Output | [J3][interconnect-J3] | [J4][interconnect-J4] |

The pump is a motor. When [Q1][interconnect-Q1] turns off, the current of the winding flows back to
+12V_PSU through [DX6][interconnect-DX6], so the voltage at [L2A][interconnect-L2A] can't rise far above 12 V.

[SW1][interconnect-SW1] is a place for a push button between 3.3 V and PUMP_EN. It runs the pump by
hand and is empty from the factory.

## Exhaust fan

Schematic sheet [4](schematic.md#sheet-4). The fan has its own electronics. It gets +12V_PSU all the time.
EXH_PWM sets its speed, EXH_TACH reports it. Both run straight between [J5][interconnect-J5] and [J1][interconnect-J1].

## Coolant heater

Schematic sheet [4](schematic.md#sheet-4). [U12][interconnect-U12] switches the 12 V side: HEATER_EN turns on a small transistor
inside [U12][interconnect-U12], which pulls the gate of the main transistor down. [RX29][interconnect-RX29] holds that
gate at 12 V when the heater is off. The 12 V reaches pin 4 of [J11][interconnect-J11] through
[RX11][interconnect-RX11]. This resistor of 1 Ω limits the current into a short circuit. [DX9][interconnect-DX9] and [RVX3][interconnect-RVX3]
clamp the output.

## Temperature measurement

Schematic sheet [5](schematic.md#sheet-5). Three sections of [U4][interconnect-U4] do the same job:

| Sensor | Input | Resistor to 3.3 V | Gain set by | Output |
|---|---|---|---|---|
| Coolant A | [J11][interconnect-J11] pin 1 | [RX12][interconnect-RX12] | [RX13][interconnect-RX13], [RX14][interconnect-RX14] | WATER_TEMP_A |
| Coolant B | [J11][interconnect-J11] pin 2 | [RX15][interconnect-RX15] | [RX16][interconnect-RX16], [RX17][interconnect-RX17] | WATER_TEMP_B |
| Cooler (Pro models) | [J10][interconnect-J10] | [RX18][interconnect-RX18] | [RX19][interconnect-RX19], [RX20][interconnect-RX20] | TEC_TEMP |

The thermistor and the resistor divide the 3.3 V. The thermistor loses resistance as
it warms up, so a higher temperature gives a lower voltage. [U4][interconnect-U4] amplifies it and
drives the line to the main control board. The values for the coolant are in
[Coolant sensors](service.md#coolant-sensors).

The fourth section of [U4][interconnect-U4] is not used.

## I2C bus and board temperature

Schematic sheet [6](schematic.md#sheet-6). The bus of the head runs from [J5][interconnect-J5] to [J2][interconnect-J2]. [RX23][interconnect-RX23] and [RX24][interconnect-RX24]
pull it up to 12 V. The larger swing makes it less sensitive to noise on the long
head cable.

[U8][interconnect-U8] connects this bus to a short 3.3 V bus with pull-ups [RX25][interconnect-RX25] and [RX26][interconnect-RX26]. Only
[U6][interconnect-U6] sits there, the temperature sensor of the board, at address 0x48. Its alarm
output goes to [G2A][interconnect-G2A] only.

## Lines to the head

Schematic sheet [2](schematic.md#sheet-2). The signals run from [J5][interconnect-J5] straight to [J2][interconnect-J2]:

- **Camera:** two data pairs and one clock pair. [U2][interconnect-U2] filters noise that is the same on
  both wires of a pair, and clamps static discharge.
- **Step and direction of the focus motor, laser on, interrupt:** [RNX1][interconnect-RNX1] to [RNX4][interconnect-RNX4]
  and [DX1][interconnect-DX1] to [DX4][interconnect-DX4] are series resistors and clamps at the lines of [J5][interconnect-J5].

## Motors

Schematic sheet [7](schematic.md#sheet-7). The drivers are on the main control board. Their lines come in at
[J8][interconnect-J8] and leave at [J6][interconnect-J6] (left Y) and [J9][interconnect-J9] (X). No part sits between them.

## Infrared port

Schematic sheet [6](schematic.md#sheet-6). [U1][interconnect-U1] on the bottom side sends and receives infrared light through a
hole in the bottom of the case. It links the main control board to an external air
filter. [RX27][interconnect-RX27] and [RX28][interconnect-RX28] are in its supply, [RX33][interconnect-RX33] holds its transmit input low when
nothing drives it.
