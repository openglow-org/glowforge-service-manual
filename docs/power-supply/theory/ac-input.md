---
title: AC input and 400 V stage
description: Mains filter, rectifier, PFC stage, line detector and inrush relay
---

# AC input and 400 V stage

--8<-- "includes/supply-danger.md"

<figure markdown>

[![Block diagram of the AC input, the rectifier, the PFC stage and the line detector (sheet 1B).](../images/theory/block-1b.svg)](../images/theory/block-1b.svg)

<figcaption markdown="span">Block diagram of the AC input, the rectifier, the PFC stage and the line detector ([sheet 1B]).</figcaption>

</figure>

## Inlet, fuse and filter

<figure markdown>

[![Mains inlet, switch, fuse and filter board 006-310 Rev 5 (from sheet 28).](../images/theory/excerpt-28.svg)](../images/theory/excerpt-28.svg)

<figcaption markdown="span">Mains inlet, switch, fuse and filter board 006-310 Rev 5 (from [sheet 28]).</figcaption>

</figure>

### Switch and fuse

The power switch opens both wires. The filter board sits right behind it. Fuse FX1 (T12AH250V: 12 A, slow, ceramic, high breaking capacity) is in the line wire only. Varistor RV1 clamps surges. If RV1 has failed short, FX1 is blown as well.

### Filter

Three common mode chokes (LX1, LX2 and L3) and the capacitors CX1 to CX3 keep the switching noise of the supply off the line. CY1 and CY2 lead noise to the metal case, so the case must stay connected to earth.

### Discharge resistors

R1 to R3 (99 kΩ in series) empty the filter capacitors within a few seconds after the plug is pulled. They sit in front of the bridge rectifier, so they do **not** discharge C306 on Board A.

### Wires to Board A

H4 (FLINE) goes to J9 and H5 (FNEUTRAL) to J10. The rectifier works with either polarity. Never rely on the wire colors or the printed names: treat both wires as live.

## Rectifier and PFC power stage

<figure markdown>

[![Rectifier, PFC power stage, inrush limiter and bulk capacitor (from sheet 2).](../images/theory/excerpt-02.svg)](../images/theory/excerpt-02.svg)

<figcaption markdown="span">Rectifier, PFC power stage, inrush limiter and bulk capacitor (from [sheet 2]).</figcaption>

</figure>

Bridge BR1 rectifies the line. The capacitors behind it are small, so under load VRECT follows the line voltage from near zero to the peak, 120 times per second at 60 Hz. At light load they do not empty between two peaks.

**Boost converter:** when Q11 and Q12 conduct, the current in choke L4 rises. When they turn off, L4 pushes its current through D302 into the bus, which is higher than the line peak. The controller switches at about 70 kHz (calculated) and shapes the current so that it follows the line voltage.

**D301** charges the bus directly from the bridge at switch-on. With the PFC off, the bus stays at the peak of the line: about 170 V at 120 VAC or 325 V at 230 VAC.

**Inrush:** at switch-on, thermistor RT1 limits the current into the empty C306. A moment later relay RY1 closes and bypasses it. If the relay fails to close, the whole supply current heats RT1.

**Current sense:** the input current flows back through R317 and R318 (0.05 Ω together). RECT_NEG is therefore **negative** against PGND, by 0.05 V per ampere.

**C306** (470 µF) stores 38 J at 400 V. It sits on its own small board, 006-082, which stands on edge in two slots of Board A. The bus also goes to Board B through J506.

### VRECT and the bus on the scope

Measured on a working supply, REVISION 01, at 123 VAC, with the [differential probe](../test-equipment.md#differential-probe-supply-on-the-wall-outlet) on its 1/200 range.

**VRECT**, tip on [A3], clip on [A1]. DC coupling, 40 V and 2 ms per division. The marker 1 at the left edge is 0 V. The more the supply draws, the deeper VRECT falls between two peaks.

<div class="waves" markdown>

<figure markdown class="small">

[![Scope picture of VRECT in standby](../images/waveforms/vrect-standby.png)](../images/waveforms/vrect-standby.png)

<figcaption markdown="span">**Standby:** 98 to 171 V, average 142 V</figcaption>

</figure>

<figure markdown class="small">

[![Scope picture of VRECT with all rails on and no load](../images/waveforms/vrect-all-rails.png)](../images/waveforms/vrect-all-rails.png)

<figcaption markdown="span">**All rails on, no load:** 43 to 171 V, average 123 V</figcaption>

</figure>

<figure markdown class="small">

[![Scope picture of VRECT with HV on at 10 mA](../images/waveforms/vrect-hv-10ma.png)](../images/waveforms/vrect-hv-10ma.png)

<figcaption markdown="span">**HV on at 10 mA:** 5 to 168 V, average 109 V</figcaption>

</figure>

</div>

**BULK_400V**, tip on [A2], clip on [A1]. AC coupling, 2 V and 2 ms per division, average of many sweeps. A ripple much larger than this at the same load points to a worn C306.

<div class="waves" markdown>

<figure markdown class="small">

[![Scope picture of the ripple on the 400 V bus with HV on at 10 mA](../images/waveforms/bus-ripple-hv-10ma.png)](../images/waveforms/bus-ripple-hv-10ma.png)

<figcaption markdown="span">**HV on at 10 mA:** ripple of 1.1 V peak to peak at 120 Hz</figcaption>

</figure>

</div>

## PFC controller

<figure markdown>

[![Bulk voltage divider, PFC controller U301 and gate drivers (from sheet 3).](../images/theory/excerpt-03.svg)](../images/theory/excerpt-03.svg)

<figcaption markdown="span">Bulk voltage divider, PFC controller U301 and gate drivers (from [sheet 3]).</figcaption>

</figure>

**Voltage:** R305, R312 and R322 (6 MΩ) and R327 (45.3 kΩ) bring the bus down to VSENSE. U301 holds this pin at 3.00 V, which sets the bus to 3.00 V x (1 + 6.00 M / 45.3 k) = **400 V**. This loop is slow on purpose, so the bus carries a ripple at twice the line frequency: about 4 V peak to peak at 300 W (calculated).

**Current:** U301 needs no sample of the line voltage. It compares the current signal ISENSE with its own ramp and so makes the current follow the line.

**Gate drive:** Q306 and Q309 drive Q11, Q307 and Q310 drive Q12. D303 and D304 speed up the turn-off.

**What stops the PFC:**

- Line too low: LINE_OK goes high, Q305 pulls VSENSE to ground. Below 0.6 V U301 stops.
- The first moment after VCC_PRI appears: Q304 does the same until C308 is charged.
- A broken divider also gives less than 0.6 V, so the stage does not run away.
- Bus too high: above 3.15 to 3.25 V at VSENSE, that is 420 to 434 V on the bus.
- Input current too high: limiting begins at −0.68 V on the current sense input (about 14 A), and at −1.04 V (about 21 A) each pulse is cut off.
- VCC_PRI below 11.0 V. The start needs 11.8 V.

## Line detector and relay

<figure markdown>

[![Line voltage detector and inrush relay driver (from sheet 4).](../images/theory/excerpt-04.svg)](../images/theory/excerpt-04.svg)

<figcaption markdown="span">Line voltage detector and inrush relay driver (from [sheet 4]).</figcaption>

</figure>

**Line detector:** D305 and D306 take the line voltage before the bridge, C307 holds its peak, and the divider R319, R332 and R335 brings it to the reference pin of U303. Above 2.5 V, U303 conducts and pulls **LINE_OK low: the line is good**.

**Hysteresis:** while LINE_OK is high, Q308 puts R338 in parallel with R335. The stage therefore turns on at about 80 VAC and off at about 73 VAC (calculated).

**Relay:** LINE_OK low turns Q1 off. Q2 gets its gate voltage from VCC_PRI through R19, delayed by C14, and pulls the coil of the relay to PGND. D1 takes the coil current at turn-off.

**When the line is too low**, LINE_OK rises, the relay opens and Q305 on [sheet 3] stops the PFC. The bus then falls to the peak of the line voltage.

A click at switch-on tells you that VCC_PRI is there and the line detector works.
