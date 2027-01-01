---
title: Main control board
description: Glowforge main control board GF-PCA-00101, what it does and how it is built
---

# Main control board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 12 V and 40 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**, and this board switches it on. The laser beam is invisible and can blind and burn.
    Trained, qualified professionals only. Read [Safety](/safety/) first.

The main control board is the computer of the machine. It runs the firmware,
talks to the network, drives the three stepper motors, reads the cameras and
sensors and tells the power supply when to make 12 V, 40 V and laser power. The
interlock circuit that blocks the laser while the lid is open sits here too.

<figure markdown>

[![Main control board, top side](images/board-top.svg)](images/board-top.svg)

<figcaption markdown="span">Top side, with J1, J2 and J3 at the top.</figcaption>

</figure>

## Find what you need

| You want to | Go to |
|---|---|
| Understand how the board works | [Theory of operation](theory.md) |
| Know what is on a pin | [Connectors](connectors.md) |
| Find out why something does not work | [Checks and fault finding](service.md) |
| Find a place to put the probe | [Test points](test-points.md) |
| Find a part on the board | [Board drawings](board-drawings.md) |
| See the circuit | [Schematic](schematic.md) |

## Which board this covers

Printed on the board: **Glowforge Control v20 2017.04, PCBA: GF-PCA-00101, PCB:
GF-ECA-00296**. It is used in the Basic, the Plus and the Pro. Compare this with your
board first. If the numbers differ, use these pages as a guide, not as a reference.

Some boards of this version have the USB console with [J13][control-J13], [U36][control-U36] and
[U37][control-U37] fitted, others have empty places there.

## How to read these pages

- **Names with an X**, such as CX1 or RX1, are ours. Only U, Q, D, L, Y and J names are
  printed on the board.
- **Part names** are links. A click opens the drawing with the part marked. Names of
  test points, such as [A2D][control-A2D], open the [test point photo](test-points.md).
- **Up, down, left and right** are meant with J1, J2 and J3 at the top.
- **What the signals mean** to the machine is described on docs.forgefirm.org:
  [laser](https://docs.forgefirm.org/technical/machine/laser/),
  [sensors](https://docs.forgefirm.org/technical/machine/sensors/),
  [cameras](https://docs.forgefirm.org/technical/machine/cameras/),
  [coolant and airflow](https://docs.forgefirm.org/technical/machine/coolant-and-airflow/) and
  [motion hardware](https://docs.forgefirm.org/technical/machine/motion-hardware/).
