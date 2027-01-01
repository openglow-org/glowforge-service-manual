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

[![Hinge board, top side](images/board-front.svg)](images/board-front.svg)

<figcaption markdown="span">Top side, the side with both connectors. J2 at the bottom goes to the main control board, J1 at the right to the lid.</figcaption>

</figure>

## Find what you need

| You want to | Go to |
|---|---|
| Know what is on a pin | [Connectors](connectors.md) |
| Understand what the board does | [Theory of operation](theory.md) |
| Find out why something in the lid does not work | [Checks and fault finding](service.md) |
| Find a part, a supply rail or a ground on the board | [Board drawings](board-drawings.md) |
| See the whole circuit | [Schematic](schematic.md) |

## Which board this covers

Printed on the board: **Glowforge Hinge v08, 2017.04, PCBA GF-PCA-00104, PCB
GF-ECA-00299**. Compare this with your board first. If the version differs, use
these pages as a guide, not as a reference.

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
