---
title: Test equipment and hookups
description: Tools, safe ways to hook up a scope, and the HV dummy load
---

# Test equipment and hookups

--8<-- "includes/supply-danger.md"

## What you need

| Item | Requirement | Used for |
|---|---|---|
| Meter | 600 V CAT III or better, diode test, capacitance | Everything |
| Scope | 4 channels, 100 MHz | Gate drives, pulses, ripple |
| Differential probe | Rated for 700 V or more between the inputs and to earth, for example 1,000 V with 1/20 and 1/200 ranges | **Every** scope measurement on the 400 V side |
| Isolation transformer | 300 VA is enough for tests up to about 200 W at the outputs | Several signals of the 400 V side at once |
| Series lamp | Incandescent, 60 to 100 W, in the line wire | First power-up after a repair on the 400 V side |
| Discharge resistor | 2.2 kΩ, 50 W, with insulated clips | C306 |
| HV dummy load | 600 kΩ in total, 240 W for short runs ([details](#hv-dummy-load)) | HV without a tube |
| Load resistors | 12 V: up to 4 x 2.0 Ω, 100 W. 40 V: 33 Ω, 100 W. 3.3 V: 4.7 Ω, 25 W | Rails under load |
| Test controller | The [hand-wired RP2040-Zero](test-controller.md), or the control board of a working machine | Switches the rails and the HV through the ribbon connector |

An HV probe is not needed: the HV output is the measured current times the measured resistance of the dummy load.

## Three safe hookups

### Output side

<figure markdown class="narrow">

[![Hookup for the output side](images/hookup-output-side.svg)](images/hookup-output-side.svg)

</figure>

GND gets one link to earth on purpose, for example at the GND wires of the test controller. Then 10x probes clip to GND without risk, and the HV return can never rise.

Dummy load, controller, logic probe and trigger cable stay connected.

### Differential probe, supply on the wall outlet

<figure markdown class="narrow">

[![Hookup with the differential probe](images/hookup-differential-probe.svg)](images/hookup-differential-probe.svg)

</figure>

The normal way to look at the 400 V side. 1/200 range for the bus and for every node that switches to it, 1/20 range for gates and current signals. Clip on with the power off and C306 empty, then switch on. The other scope channels stay on GND signals.

Neither probe lead is tied to earth, so any two points may be compared. **No 10x clip may touch PGND or HB_NEG here:** that would short the line through the scope.

### Isolation transformer

<figure markdown class="narrow">

[![Hookup with the isolation transformer](images/hookup-isolation-transformer.svg)](images/hookup-isolation-transformer.svg)

</figure>

For two or more signals of the 400 V side at once. All 10x clips go to PGND, never one to PGND and one to HB_NEG. The scope keeps its earth pin and stays on the normal outlet, only the supply plugs into the transformer. PGND is then tied to earth through the scope, and **touching the bus is as deadly as before**. This is only safe for the scope because the secondary floats. A GFCI does not protect you behind the transformer.

The node that swings to 400 V still goes on the differential probe. Check with the transformer unplugged that its secondary really floats: open from each blade to the earth pin.

## HV dummy load

<figure markdown>

[![HV dummy load: twelve 50 kilohm resistors, sense resistor and varistor](images/dummy-load.svg)](images/dummy-load.svg)

</figure>

- **HV output = current x total resistance.** Measure every resistor once, add them up and note the sum on the board. With exact values it is 610 kΩ with the sense resistor: 20 mA means 12.2 kV.
- **Sense resistor:** 10 kΩ, 25 W. It reads 10 V per mA, on a meter or on a 10x probe clipped to GND. The varistor takes over if it opens: stop when the reading passes 250 V.
- **Limits** for 50 W resistors without a heat sink: full current for 30 seconds, then 5 minutes off. Up to 10 mA (5 W each) without a limit, with some air. These times are estimates.

- **Never run it with the load or the return open.**
- **The aluminum housings float** at up to kilovolts. Mount them on wood or plastic, not on a common metal plate, and keep a hand's width between the ends of the string.
- **Never put a mA meter in the return.** If its fuse opens, the white wire goes to full HV.

| PWM | Current | Sense | HV output | HV_I_MON | Power |
|---|---|---|---|---|---|
| 5 % | 1 mA | 10 V | 0.61 kV | 0.17 V | 1 W |
| 10 % | 2 mA | 20 V | 1.22 kV | 0.33 V | 2 W |
| 25 % | 5 mA | 50 V | 3.05 kV | 0.83 V | 15 W |
| 50 % | 10 mA | 100 V | 6.10 kV | 1.65 V | 61 W |
| 75 % | 15 mA | 150 V | 9.15 kV | 2.48 V | 137 W |
| 100 % | 20 mA | 200 V | 12.20 kV | 3.30 V | 244 W |
