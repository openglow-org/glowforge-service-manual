---
title: Adjustments
description: The two trimmers on the HV control board
---

# Adjustments

--8<-- "includes/supply-danger.md"

The supply has two trimmers, VR1 and VR2 on the HV control board 005-730. All other voltages are fixed by resistors. **This is not the factory procedure.** It is worked out from the circuit.

## Where the trimmers are

<figure markdown>

[![Board B from above with the HV control board marked, and the HV control board with VR1 and VR2 marked](images/boards/trimmers.svg)](images/boards/trimmers.svg)

<figcaption markdown="span">Board B from above, and the HV control board from the side with the trimmers. Blue: output side, GND. Red and purple: connected to the mains.</figcaption>

</figure>

- The HV control board stands on edge at J1 of Board B, at the end with the cut-off corner, next to the HV transformer.
- Both trimmers are on its outer side, printed 005-729. This side faces the mounting hole in the corner, not the large capacitors.
- The names VR1 and VR2 are printed on the board beside the trimmers.
- VR1 is the upper one, at the top edge. VR2 is below it, with D4 between them.
- With Board B on the bench, both can be reached from the corner. The HV control board stays plugged in.

<figure markdown class="photo-place">

[![Photo of the HV control board on Board B with VR1 and VR2 marked](images/photos/trimmers.jpg)](images/photos/trimmers.jpg)

<figcaption markdown="span">The HV control board in its place on Board B, seen from the corner.</figcaption>

</figure>

## VR2: base frequency

<figure markdown>

[![VR2 (from sheet 26).](images/theory/excerpt-26b.svg)](images/theory/excerpt-26b.svg)

<figcaption markdown="span">VR2 (from [sheet 26]).</figcaption>

</figure>

VR2 with R19 feeds a small current from 12 V standby into RFMIN. Less resistance = less current out of pin 4 = lower frequency at every setting.

## VR1: end of the range

<figure markdown>

[![VR1 (from sheet 25).](images/theory/excerpt-25d.svg)](images/theory/excerpt-25d.svg)

<figcaption markdown="span">VR1 (from [sheet 25]).</figcaption>

</figure>

D4 and VR1 limit the voltage behind R18, and with it how far a high power command can lower the frequency. More resistance = lower frequency at full power.

## When to touch them

- Only when the tube current cannot reach 20 mA with good rails, a good dummy load and a command of 100 %, or after VR1, VR2, U4 or the HV transformer was replaced.
- Not to get "more power". The current loop sets the current. The trimmers only set how much room it has.

## Before you touch them

- Mark both positions with a fine pen and take a photo.
- Power off, measure the resistance across each trimmer in circuit, and write it down.
- Note the frequency at HV_SW ([B30]) at 5, 10, 15 and 20 mA.

## Procedure

1. Dummy load, 100 % PWM, runs of 5 seconds. Watch HV_SW ([B30]) and the sense resistor.
2. The label of the transformer names 31.2 kHz at 20 mA. The public site shows 30.5 to 30.8 kHz on other units \*.
3. If 20 mA is not reached, lower the frequency in small steps with VR2, a few degrees at a time, HV off for every turn.
4. Stop when 20 mA is reached at 100 %, with +60V steady. Going lower brings the drive close to the resonance: the primary current rises steeply and U4 trips.
5. Check 5 % and 10 % again: the current must still be steady.
6. Write down the new values and mark the new positions.
