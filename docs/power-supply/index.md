---
title: Power supply
description: Glowforge power supply GF-ECA-00282, what the section covers and how to use it
---

# Power supply

--8<-- "includes/supply-danger.md"

The supply takes the line voltage and makes everything the machine runs on:
3.3 V, 12 V and 40 V for the electronics, the motors, the fans and the cooling,
and 12 kV for the laser tube.

<figure markdown>

[![Both boards of the supply from above, as they sit in the machine](images/boards/machine.svg)](images/boards/machine.svg)

<figcaption markdown="span">Both boards from above, component sides up. Red: connected to the mains. Purple: floating with the half-bridges. Blue: output side, GND. The green numbers are the child boards.</figcaption>

</figure>

## Find what you need

| You want to | Go to |
|---|---|
| Open the supply without getting hurt | [Hazards and discharging](safety.md) |
| Repair a dead or weak supply | [Fault finding](fault-finding.md) |
| Prove that a supply is good | [Performance test](performance-test.md) |
| Know what a point should read | [Nominal voltages](voltages.md), [Test points](test-points.md) |
| Find a part on a board | [Part finder](part-finder.md), [Board drawings](board-drawings/index.md) |
| Understand a circuit | [Theory of operation](theory/index.md), [Schematic](schematic/index.md) |
| Run the supply on the bench | [Test equipment and hookups](test-equipment.md), [Test controller](test-controller.md) |

## Which supply this covers

Everything here was worked out on the supply labeled **GF-ECA-00282,
REVISION 01**, with these boards:

| Board | Number and revision |
|---|---|
| Mains board (Board A) | 005-446 Rev 6, underside 005-445 |
| HV board (Board B) | 005-455 Rev 8, underside 005-454 |
| Supervisor | 005-482 Rev 2, underside 005-481 |
| HV control | 005-730 Rev 3, underside 005-729 |
| DC-DC | 005-466 Rev 4, underside 005-465 |
| Isolator | 005-733 Rev 1, underside 005-732 |
| Mains filter | 006-310 Rev 5 |
| Capacitor board (C306) | 006-082 Rev 1 |

**Other revisions exist.** A REVISION A label gives 22 kV to 12 kV at 0 to 20 mA,
and production changed over the years. Compare the number and the revision printed
on each board with this list first. If they differ, use these pages as a guide,
not as a reference.

What the label says:

| Output | REVISION 01 | REVISION A |
|---|---|---|
| HV | 12 kV at 20 mA | 22 kV to 12 kV at 0 to 20 mA |
| 12 V | 32 A | 32 A |
| 40 V | 3 A | 3 A |
| 3.3 V | 2.2 A | 2.2 A |
| Total | 800 W | not given |

## How to read these pages

- **Voltages and currents** are calculated from the part values on the schematic,
  or come from a data sheet or the label.
- **\* (star)** marks a detail that comes from
  [github.com/buxtronix/glowforge-psu](https://github.com/buxtronix/glowforge-psu)
  and is not confirmed first hand.
- **Parts without a value** carry no marking.
- **Test points** are a letter and a number, such as [A5] on Board A or [B36] on
  Board B. SV = supervisor, HC = HV control board, DC = DC-DC board. "Ribbon 3" is
  pin 3 of the ribbon connector. A click opens the photo with a ring around the
  point. The schematic marks the points with rings and the same numbers.
- **Voltage lines** are an M and a number, such as [M18]. A click opens the line
  in [Nominal voltages](voltages.md).
- **"Sheet 7"** always means the sheet number printed in the title block of the
  [schematic](schematic/index.md).
- **Parts with the same name:** each board counts from 1, so U1 exists on four
  boards. The text names the board wherever it could be mistaken.
- **Parts in [Fault finding](fault-finding.md) and [Main parts](main-parts.md)**
  are links. A click opens the drawing of the board with the part marked.
- **Pictures** open in full size with a click.
