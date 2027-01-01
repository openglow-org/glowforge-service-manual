---
title: Head board
description: Glowforge head board GF-PCA-00102, what it does and how to use these pages
---

# Head board

!!! danger "Unplug the machine first"

    This board runs on 12 V or less, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

The head board sits in the laser head. It has the processor of the head, the
driver of the lens motor, the head camera, the detector for the laser beam, and
the switches for the lights, the fans and the red measuring laser. One cable
joins it to the [interconnect board](/interconnect-board/).

<figure markdown>

[![Head board, top side](images/board-top.svg)](images/board-top.svg)

<figcaption markdown="span">Top side, with J1 at the top left.</figcaption>

</figure>

## Find what you need

| You want to | Go to |
|---|---|
| Know what is on a pin | [Connectors](connectors.md) |
| Understand how the board works | [Theory of operation](theory.md) |
| Find out why a light, a fan, the lens or the camera does not work | [Checks and fault finding](service.md) |
| Find a place to put the probe | [Test points](test-points.md) |
| Find a part on the board | [Board drawings](board-drawings.md) |
| See the circuit | [Schematic](schematic.md) |

## Which board this covers

Printed on the board: **Head v18, 2018.04**, with the numbers **GF-PCA-00102** and
**GF-ECA-00297**. Compare this with your board first. If the numbers differ, use
these pages as a guide, not as a reference.

## How to read these pages

- **Names with an X**, such as CX1 or RX1, are ours. Only U, Q and J names are
  printed on the board.
- **Part names** are links. A click opens the drawing with the part marked. Names of
  test points, such as [R2C][head-R2C], open the [test point photo](test-points.md).
- **Top side** is the side with [J1][head-J1]. **Up, down, left and right** are meant with J1 at
  the top.
- **What the signals mean** to the machine is described on docs.forgefirm.org:
  [sensors](https://docs.forgefirm.org/technical/machine/sensors/) and
  [motion hardware](https://docs.forgefirm.org/technical/machine/motion-hardware/).
