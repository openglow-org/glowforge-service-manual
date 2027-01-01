---
title: Interconnect board
description: Glowforge interconnect board GF-ECA-00300, what it does and how it is built
---

# Interconnect board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 6 V and 12 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

The interconnect board joins the main control board, the power supply and the
parts around them. The cables of the head, the exhaust fan, the coolant pump,
the cooler, the coolant sensors, the X motor and the left Y motor all end here.
The board switches the pump, the cooler and the coolant heater, makes the 6 V
for the head and measures the temperature of the coolant.

<figure markdown>

[![Interconnect board, top side](images/board-top.svg)](images/board-top.svg)

<figcaption markdown="span">Top side, with J4 at the top left.</figcaption>

</figure>

## Find what you need

| You want to | Go to |
|---|---|
| Know what is on a pin | [Connectors](connectors.md) |
| Find out why a fan, the pump, a motor or the head does not work | [Checks and fault finding](service.md) |
| Find a place to put the probe | [Test points](test-points.md) |
| Find a part on the board | [Board drawings](board-drawings.md) |
| See the circuit | [Schematic](schematic.md) |

## Which board this covers

Printed on the board: **PCB: GF-ECA-00300, 2017.04**. The label on it starts with
**GF-00105-12**. Compare this with your board first. If the numbers differ, use
these pages as a guide, not as a reference.

## How it works

### Two 12 V supplies

The board gets 12 V twice, and does not join the two:

| Net | Comes from | Feeds |
|---|---|---|
| +12V_PSU | [J7][interconnect-J7], from [J3][A-J3] on Board A of the power supply | Exhaust fan, coolant pump, cooler |
| +12V | [J5][interconnect-J5], from the main control board, through the filter [FBX3][interconnect-FBX3] | Head, 6 V converter, coolant heater, I2C bus buffer |

### 6 V and 3.3 V

- **6 V:** [U5][interconnect-U5] with [LX1][interconnect-LX1], [DX5][interconnect-DX5] and [CX11][interconnect-CX11] is a step-down converter.
  The 6 V goes to the head through [FBX1][interconnect-FBX1].
- **3.3 V:** [U3][interconnect-U3] makes it from the 6 V. It feeds the chips on this board. The
  main control board has its own 3.3 V.

No 12 V from the control board means no 6 V and no 3.3 V here either.

### Switched outputs

| Output | Signal | Switch | Connector |
|---|---|---|---|
| Coolant pump | PUMP_EN | [Q1][interconnect-Q1], to ground | [J3][interconnect-J3] |
| Cooler, Pro models | TEC_EN | [Q3][interconnect-Q3], to ground | [J4][interconnect-J4] |
| Coolant heater | HEATER_EN | [U12][interconnect-U12], 12 V side | [J11][interconnect-J11] pin 4, through [RX11][interconnect-RX11] |

All three switch on with a high level. Pump and cooler have 12 V on pin 1 all the
time, the transistor connects pin 2 to ground. The exhaust fan is not
switched here: it gets 12 V, and the control board sets its speed with EXH_PWM.

### Measuring

- **Coolant temperature:** two thermistors on the coolant sensor board, amplified by
  [U4][interconnect-U4]. A third channel is for the cooler sensor of Pro models at [J10][interconnect-J10].
- **Temperature of the board:** [U6][interconnect-U6], on the I2C bus of the head.
- **I2C bus:** [U8][interconnect-U8] separates the 3.3 V side with [U6][interconnect-U6] from the bus that
  goes to the main control board and the head. That bus works at 12 V.

### Straight through

The motor lines run straight from [J8][interconnect-J8] to [J6][interconnect-J6] and [J9][interconnect-J9]. The camera
and signal lines of the head run from [J5][interconnect-J5] to [J2][interconnect-J2] through small series
parts and clamps: [U2][interconnect-U2] for the camera, [RNX1][interconnect-RNX1] to [RNX4][interconnect-RNX4] and
[DX1][interconnect-DX1] to [DX4][interconnect-DX4] for the rest.

### Infrared port

[U1][interconnect-U1] on the bottom side looks out through a hole in the bottom of the case. It is
the link to an external air filter.

## How to read these pages

- **Names with an X**, such as CX1 or RX1, are ours. Only U, Q, J and SW names are
  printed on the board.
- **Part names** are links. A click opens the drawing with the part marked. Names of
  test points, such as [H1D][interconnect-H1D], open the [test point photo](test-points.md).
- **Up, down, left and right** are meant with J4 at the top left.
- **What the signals mean** to the machine is described on docs.forgefirm.org:
  [coolant and airflow](https://docs.forgefirm.org/technical/machine/coolant-and-airflow/),
  [sensors](https://docs.forgefirm.org/technical/machine/sensors/) and
  [motion hardware](https://docs.forgefirm.org/technical/machine/motion-hardware/).
