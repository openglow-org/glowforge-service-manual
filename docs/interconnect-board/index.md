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
| Understand how the board works | [Theory of operation](theory.md) |
| Find out why a fan, the pump, a motor or the head does not work | [Checks and fault finding](service.md) |
| Find a place to put the probe | [Test points](test-points.md) |
| Find a part on the board | [Board drawings](board-drawings.md) |
| See the circuit | [Schematic](schematic.md) |

## Which board this covers

Printed on the board: **PCB: GF-ECA-00300, 2017.04**. The label on it starts with
**GF-00105-12**. Compare this with your board first. If the numbers differ, use
these pages as a guide, not as a reference.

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
