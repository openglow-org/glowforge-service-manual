---
title: Theory of operation
description: How the Glowforge hinge board passes the signals and the supply of the lid through
---

# Theory of operation

!!! danger "Unplug the machine first"

    This board runs on 3.3 V and 12 V, but **the power supply of the same machine carries line voltage, about 400 V DC, and
    12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals only.
    Read [Safety](/safety/) first.

The hinge board passes signals through. It has no chips and makes no decisions: what
comes in from the main control board at [J2][hinge-J2] goes out to the lid at [J1][hinge-J1],
and the other way around. On the way it filters the two supply rails.

## Signals

Every signal is one copper trace from J2 to J1, with no part in it:

- **Lid camera:** two data pairs and one clock pair. The traces of a pair run side by
  side and have matched lengths, with a ground contact between the pairs.
- **I2C bus:** clock and data, shared by the lid camera and the lid accelerometer.
- **Infrared sensors:** four analog signals from the lid.
- **Lid switches:** one signal each for the left and the right switch. The circuit that
  keeps the laser off while the lid is open is on the main control board, see
  [the safing chain](https://docs.forgefirm.org/technical/machine/safing-chain/).
- **Lid light:** one signal from the main control board that sets the brightness.

[Connectors](connectors.md) lists every pin.

## Supply rails

The 3.3 V and the 12 V pass a filter each, made of a ferrite bead with four capacitors
on each side. The filter keeps fast noise from passing between the main control board
and the lid.

| Rail | Main board side | Bead | Lid side |
|---|---|---|---|
| 3.3 V | [CX1][hinge-CX1] to [CX4][hinge-CX4] | [LX1][hinge-LX1] | [CX5][hinge-CX5] to [CX8][hinge-CX8] |
| 12 V | [CX9][hinge-CX9] to [CX12][hinge-CX12] | [LX2][hinge-LX2] | [CX13][hinge-CX13] to [CX16][hinge-CX16] |

## Returns

The board keeps three returns apart:

- **GND** is the copper area on the bottom side. It carries the grounds of the lid camera
  and the metal shell of J2.
- **3V3_RTN** is the return of the 3.3 V. It joins GND only through [RX1][hinge-RX1] and
  [RX2][hinge-RX2], two 0 Ω resistors in series.
- **12V_RTN** is the return of the 12 V. It runs from cable to cable and does not join
  GND on this board.

On the main control board all three are GND.

## Mounting holes

The metal rings of the mounting holes [HX1][hinge-HX1] and [HX2][hinge-HX2] are not connected to
GND. The places for that, [RX3][hinge-RX3] to [RX6][hinge-RX6], are empty from the factory.
