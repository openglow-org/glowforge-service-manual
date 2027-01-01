---
title: Supervisor
description: Enables, rail monitoring and shutdown on the supervisor board 005-482
---

# Supervisor

--8<-- "includes/supply-danger.md"

<figure markdown>

[![Block diagram of the supervisor board 005-482 (sheet 1F). The mains side is on the right.](../images/theory/block-1f.svg)](../images/theory/block-1f.svg)

<figcaption markdown="span">Block diagram of the supervisor board 005-482 ([sheet 1F]). The mains side is on the right.</figcaption>

</figure>

## Enables and shutdown

<figure markdown>

[![Enable comparators and the two shutdown paths (from sheet 21).](../images/theory/excerpt-21.svg)](../images/theory/excerpt-21.svg)

<figcaption markdown="span">Enable comparators and the two shutdown paths (from [sheet 21]).</figcaption>

</figure>

**An LED that must be on:** U1 (Board B) and UX3 (Board A) hold SHDN_B and SHDN_A low only while their LED is lit. Any loss of power, a fault or a missing enable turns the LED off, and the supply stops. This is the safe direction.

**40V_EN high:** U9 pin 1 goes low, QX1 turns off, and the LED of U1 lights through RX6.

**12V_EN high:** U9 pin 2 pulls PSONB low. This wakes the rail monitor U10. When U10 sees no fault it pulls FPOB low, QX2 turns off, and the LED of UX3 lights.

**OPTO_OFF** stops both supplies when the 400 V bus is too low.

**PGO** of U10 also reaches QX1 through DX4. High stops Board B, so PGO is low while the supply runs.

## Rail monitor

<figure markdown>

[![Header J1 and rail monitor U10 (from sheet 20).](../images/theory/excerpt-20.svg)](../images/theory/excerpt-20.svg)

<figcaption markdown="span">Header J1 and rail monitor U10 (from [sheet 20]).</figcaption>

</figure>

| Rail | Too high above | Too low below | Current shunt |
|---|---|---|---|
| 3.3 V | 3.7 to 4.1 V | 2.55 to 2.83 V | R12, DC-DC board |
| 5 V | 5.7 to 6.5 V | 4.1 to 4.47 V | not watched |
| 12 V | 13.3 to 14.3 V | 9.5 to 10.5 V | R5, R504, Board A |

Limits from the data sheet of the WT7525, versions N140 and S140. The chip in this supply is marked S141, and its pins 3, 10 and 14 are used in another way.

U10 watches 12 V, 5 V and 3.3 V once PSONB is low. On a fault it sets FPOB high, and the 12 V supply stops. The fault stays latched until 12V_EN goes low and high again.

The current limits depend on RX44, which is not marked. A short delay lets the rails rise before U10 judges them.

## 40 V monitor

<figure markdown>

[![40 V rail and current checks UX5 (from sheet 22).](../images/theory/excerpt-22.svg)](../images/theory/excerpt-22.svg)

<figcaption markdown="span">40 V rail and current checks UX5 (from [sheet 22]).</figcaption>

</figure>

UX5 compares the 40 V rail and I40_MON (0.05 V per ampere) with fixed limits. A fault is latched through RX26 and DX3. Taking 40V_EN low clears it.

The check for a low rail is held off at first by Q5, so that the rail has time to rise.

The result is the signal 40V_GOOD. **As drawn, it ends at an unused pin on Board B**, so a 40 V fault does not stop the supply. The current limit of the buck stage protects it.

UX8 makes the 2.5 V reference (REF_2V5) for all these checks. Without it the 40 V monitor gives wrong results, but the rails still run.

## Bus detector

<figure markdown>

[![400 V bus detector on the mains side of the supervisor (from sheet 23).](../images/theory/excerpt-23.svg)](../images/theory/excerpt-23.svg)

<figcaption markdown="span">400 V bus detector on the mains side of the supervisor (from [sheet 23]).</figcaption>

</figure>

Three resistors on Board B (6.00 MΩ together) and R44 (35.7 kΩ) bring the bus down to BULK_SENSE: 2.37 V at 400 V (calculated). UX6 compares it with a part of the 2.5 V reference UX7. R60 and D7 add hysteresis.

**Bus good:** UX6 lights the LED of U12, and OPTO_OFF is low.

**Bus too low:** the LED goes out, OPTO_OFF rises, and both main supplies stop ([sheet 21]). The standby supply keeps running.

If the PFC does not run, the bus stays near 170 V at 120 VAC, and both main supplies probably stay off for this reason.
