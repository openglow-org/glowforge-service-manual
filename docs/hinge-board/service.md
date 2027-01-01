---
title: Checks and fault finding
description: Meter checks of the hinge board, and what to look at when something in the lid does not work
---

# Checks and fault finding

!!! danger "Unplug the machine first"

    This board runs on 3.3 V and 12 V, but **the power supply of the same machine carries line voltage, about 400 V DC, and
    12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals only.
    Read [Safety](/safety/) first.

The board carries only passive parts. Look at both cables and their contacts first,
then use a meter.

## From the symptom to the cause

| What you find | Look at |
|---|---|
| Nothing in the lid works, except perhaps the lid light | The 3.3 V: cable at [J2][hinge-J2], bead [LX1][hinge-LX1], contacts 13 to 17 of [J1][hinge-J1] |
| Only the lid light stays dark | The 12 V and the brightness signal: bead [LX2][hinge-LX2], contacts 26 to 40 of [J1][hinge-J1] |
| No picture from the lid camera, the rest works | Contacts 1 to 12 of [J1][hinge-J1], pins 1 to 12 of [J2][hinge-J2] |
| The machine reads the lid as open | Contacts 20 (left switch) and 21 (right switch) of [J1][hinge-J1] |
| One infrared sensor reads zero with the lid light on | Its contact, 18, 19, 22 or 23 of [J1][hinge-J1] |
| The fault comes and goes when the lid moves | The lid cable and its seat in [J1][hinge-J1] |

If the board passes the checks below, the fault is in one of the two cables, in the
lid or on the main control board.

!!! danger

    Never bridge or defeat a lid switch, also not for a test. The lid switches keep the
    laser off while the lid is open.

## Checks with a meter

Machine unplugged, both cables off the board. The good values follow from the
[schematic](schematic.md). "Upper" and "lower" are meant with the lettering upright. The
[drawing of the rails](board-drawings.md#supply-rails-and-returns) shows every point in
color.

| Check | From | To | Good | If not |
|---|---|---|---|---|
| 1. 3.3 V bead | [LX1][hinge-LX1] left end | [LX1][hinge-LX1] right end | below 1 Ω | Open: LX1. The lid gets no 3.3 V |
| 2. 12 V bead | [LX2][hinge-LX2] left end | [LX2][hinge-LX2] right end | below 1 Ω | Open: LX2. The lid light gets no 12 V |
| 3. 3.3 V return to GND | [CX1][hinge-CX1] lower end | metal shell of [J2][hinge-J2] | below 1 Ω | Open: [RX1][hinge-RX1] or [RX2][hinge-RX2] |
| 4. 12 V return to GND | [CX9][hinge-CX9] upper end | metal shell of [J2][hinge-J2] | open | Solder bridge or damaged board |
| 5. Short on 3.3 V | [CX1][hinge-CX1] upper end | [CX1][hinge-CX1] lower end | climbs and ends open | One of [CX1][hinge-CX1] to [CX8][hinge-CX8] |
| 6. Short on 12 V | [CX12][hinge-CX12] lower end | [CX12][hinge-CX12] upper end | climbs and ends open | One of [CX9][hinge-CX9] to [CX16][hinge-CX16] |
| 7. 3.3 V to 12 V | [LX1][hinge-LX1] left end | [LX2][hinge-LX2] left end | no short | Solder bridge or damaged board |
| 8. Signals | each signal pin of [J2][hinge-J2] | its contact of [J1][hinge-J1] | below 1 Ω, and open to the pins beside it | Bent or dirty contact, broken solder joint, solder bridge |

The pin numbers for check 8 are in the table on [Connectors](connectors.md).

## Taking the board out

1. Unplug the machine, discharge the power supply and measure that it is discharged
   ([Discharging](/power-supply/safety/#discharging)).
2. Take photos of both cables where they enter the board.
3. Open the black latch of [J1][hinge-J1] and pull the flat cable straight out.
4. Pull the plug out of [J2][hinge-J2]. Hold it at the plug, not at the cable.
5. Take out the screws at [HX1][hinge-HX1] and [HX2][hinge-HX2].

When it goes back in, push the flat cable in evenly until it stops, then close the
latch. A cable that sits at an angle can connect 12 V to a signal contact.
