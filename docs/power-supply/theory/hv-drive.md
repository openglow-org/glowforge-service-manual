---
title: HV drive and tube current
description: Resonant HV drive, tube current measurement and current loop
---

# HV drive and tube current

--8<-- "includes/supply-danger.md"

<figure markdown>

[![Block diagram of the HV drive and the tube current control (sheet 1G).](../images/theory/block-1g.svg)](../images/theory/block-1g.svg)

<figcaption markdown="span">Block diagram of the HV drive and the tube current control ([sheet 1G]).</figcaption>

</figure>

## Output stage

<figure markdown>

[![HV transformer drive and potted transformer assembly (from sheet 18). Blue dashed lines and values marked  come from github.com/buxtronix/glowforge-psu.](../images/theory/excerpt-18.svg)](../images/theory/excerpt-18.svg)

<figcaption markdown="span">HV transformer drive and potted transformer assembly (from [sheet 18]). Blue dashed lines and values marked \* come from [github.com/buxtronix/glowforge-psu](https://github.com/buxtronix/glowforge-psu).</figcaption>

</figure>

**Resonant half-bridge:** Q6 and Q5 switch one end of the transformer primary between +60V and GND. C1 and C6 hold the other end near the middle and resonate with the transformer, so the primary current is nearly a sine. The frequency stays above the resonance. The closer it comes, the more power flows. The label of the transformer names 31.2 kHz at 20 mA.

**Potted assembly \*:** step-up transformer, voltage doubler (DX2, DX3, CX3, CX4) and bleed resistor RX2. A broken diode or capacitor inside can only be fixed by replacing the assembly.

**Current sense:** R6 to R8 (0.06 Ω together) report the current of Q5 to the controller as I_SEN.

## How the tube current is measured

<figure markdown>

[![Return path of the tube current and its amplifier (from sheet 18).](../images/theory/excerpt-18b.svg)](../images/theory/excerpt-18b.svg)

<figcaption markdown="span">Return path of the tube current and its amplifier (from [sheet 18]).</figcaption>

</figure>

**Return path:** the tube current flows from the cathode through RX3 (25.0 kΩ, outside the supply), the white wire and R26 (82.5 Ω) to GND. U3 amplifies the voltage on R26 by 2: **HV_I = 0.165 V per mA**, 3.3 V at 20 mA.

**U8 and Q4** buffer this signal for [ribbon pin 1][ribbon 1] (HV_I_MON). Q4 can only push current out. The load on the control board, or the divider of the test controller, pulls it down.

**If the return opens**, the white wire rises to the full high voltage. The control loop then sees no current and asks for more. **Never run the drive without a tube or a dummy load, and never with the white wire loose.**

RX3 drops 500 V and turns 10 W into heat at 20 mA (calculated). It is part of the machine, not of the supply. On the bench, the dummy load takes the place of both the tube and RX3 ([Test equipment and hookups](../test-equipment.md)).

## Power command and current loop

<figure markdown>

[![Current loop U2 (top) and frequency shift U3 (bottom) on the HV control board (from sheet 25). Both get the smoothed power command.](../images/theory/excerpt-25.svg)](../images/theory/excerpt-25.svg)

</figure>

<figure markdown>

[![Current loop U2 (top) and frequency shift U3 (bottom) on the HV control board (from sheet 25). Both get the smoothed power command.](../images/theory/excerpt-25b.svg)](../images/theory/excerpt-25b.svg)

<figcaption markdown="span">Current loop U2 (top) and frequency shift U3 (bottom) on the HV control board (from [sheet 25]). Both get the smoothed power command.</figcaption>

</figure>

**Command:** R16, R14 and their capacitors smooth LASER_PWM to a DC voltage: 100 % = 3.3 V = 20 mA.

**Coarse setting:** U3 amplifies the command by 3 and raises the voltage behind R18. Less current then leaves RFMIN ([sheet 26]), the frequency falls and the power rises. D3, D4 and VR1 limit the range.

**Fine setting:** U2 compares the measured tube current HV_I with the command. When the current is too high, U1 draws current from RFMIN through R12 ([sheet 26]), and the frequency rises until both agree.

The coarse path is quick, the fine path makes it exact.

## Laser on and off

<figure markdown>

[![Laser switch U5 on the HV control board (top, from sheet 25) and enable gate on Board B (bottom, from sheet 19).](../images/theory/excerpt-25c.svg)](../images/theory/excerpt-25c.svg)

</figure>

<figure markdown>

[![Laser switch U5 on the HV control board (top, from sheet 25) and enable gate on Board B (bottom, from sheet 19).](../images/theory/excerpt-19.svg)](../images/theory/excerpt-19.svg)

<figcaption markdown="span">Laser switch U5 on the HV control board (top, from [sheet 25]) and enable gate on Board B (bottom, from [sheet 19]).</figcaption>

</figure>

**Off:** with LASER_ON low, Q1 holds the soft start pin CSS at ground, and D6 on Board B holds LINE near 0.3 V. Either one alone keeps the drive off.

**On:** LASER_ON must pass about 1.8 V, and HV_EN must be high too. LINE then follows the 60 V rail through R17 and R16. The drive starts above about 51 V and stops below about 46 V (calculated, R17 is hard to read).

**Start kick:** C19 was charged while the laser was off. For a moment it keeps the frequency low, probably to strike the tube.

R9, R13 and R15 hold the lines low when the ribbon is unplugged.

## Resonant controller

<figure markdown>

[![Resonant controller U4 on the HV control board (from sheet 26).](../images/theory/excerpt-26.svg)](../images/theory/excerpt-26.svg)

<figcaption markdown="span">Resonant controller U4 on the HV control board (from [sheet 26]).</figcaption>

</figure>

The current that leaves pin RFMIN sets the frequency: **more current, higher frequency, less power**. R7 sets the base value, VR2 shifts it. C18 and R24 start every shot at a high frequency that glides down.

- **STBY below 1.24 V:** the drive pauses in short bursts. This is normal at very low power.
- **I_SEN above 0.8 V** (about 13 A, calculated): the frequency goes up. If this lasts, U4 stops, waits and tries again.

- **I_SEN above 1.5 V** (about 25 A): U4 stops for good, until 12 V standby is taken away. Switch the machine off to clear it.

**HV_OK** comes from pin 9 of U4. High (3.3 V through R42) = normal. It goes low when U4 has stopped on a fault, while it waits for a restart, and also for a moment when it pauses at low power. A single short dip is not a fault. HV_OK can be high while the 60 V rail is off, because U4 runs from 12 V standby.
