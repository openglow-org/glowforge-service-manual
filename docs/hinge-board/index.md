---
title: Hinge board
description: Glowforge hinge board GF-PCA-00104, what it does and how it is built
---

# Hinge board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V and 12 V, but **the power supply of the same machine carries line voltage, about 400 V DC, and
    12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals only.
    Read [Safety](/safety/) first.

The hinge board joins the cable from the main control board to the flat cable of
the lid. Everything in the lid is connected through it: the lid camera, the lid
light, the four infrared sensors, the two lid switches and the lid
accelerometer.

<figure markdown>

[![Hinge board, front side](images/board-front.svg)](images/board-front.svg)

<figcaption markdown="span">Front side. J2 at the bottom goes to the main control board, J1 at the right to the lid.</figcaption>

</figure>

## Find what you need

| You want to | Go to |
|---|---|
| Know what is on a pin | [Connectors](connectors.md) |
| Find out why something in the lid does not work | [Checks and fault finding](service.md) |
| Find a part, a supply rail or a ground on the board | [Board drawings](board-drawings.md) |
| See the whole circuit | [Schematic](schematic.md) |

## Which board this covers

Printed on the board: **Glowforge Hinge v08, 2017.04, PCBA GF-PCA-00104, PCB
GF-ECA-00299**. Compare this with your board first. If the version differs, use
these pages as a guide, not as a reference.

## How it works

The board has no chips. The signals run straight through from [J2][hinge-J2] to
[J1][hinge-J1]. The two supply rails pass a filter each, made of a ferrite bead and
eight capacitors:

| Rail | Main board side | Bead | Lid side |
|---|---|---|---|
| 3.3 V | [CX1][hinge-CX1] to [CX4][hinge-CX4] | [LX1][hinge-LX1] | [CX5][hinge-CX5] to [CX8][hinge-CX8] |
| 12 V | [CX9][hinge-CX9] to [CX12][hinge-CX12] | [LX2][hinge-LX2] | [CX13][hinge-CX13] to [CX16][hinge-CX16] |

The board keeps three returns apart:

- **GND** is the copper area on the back. It carries the grounds of the lid camera
  and the metal shell of J2.
- **3V3_RTN** is the return of the 3.3 V. It joins GND only through [RX1][hinge-RX1] and
  [RX2][hinge-RX2], two 0 Ω resistors in series.
- **12V_RTN** is the return of the 12 V. It runs from cable to cable and does not join
  GND on this board.

On the main control board all three are GND.

The metal rings of the mounting holes [HX1][hinge-HX1] and [HX2][hinge-HX2] are not connected to
GND. The places for that, [RX3][hinge-RX3] to [RX6][hinge-RX6], are empty from the factory.

## How to read these pages

- **Names with an X**, such as CX1 or RX1, are ours. J1 and J2 are the only part
  names printed on the board.
- **Part names** are links. A click opens the drawing with the part marked.
- **Up, down, left and right** are meant with the lettering "Glowforge Hinge" upright.
- **The capacitors and beads** carry no markings, so no value is given.
- **What the signals mean** to the machine is described on docs.forgefirm.org:
  [cameras](https://docs.forgefirm.org/technical/machine/cameras/),
  [sensors](https://docs.forgefirm.org/technical/machine/sensors/) and
  [the safing chain](https://docs.forgefirm.org/technical/machine/safing-chain/),
  which the lid switches belong to.
