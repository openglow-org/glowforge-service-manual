---
title: Hazards and discharging
description: What can hurt you in the power supply, the four references, and how to discharge it
---

# Hazards and discharging

!!! danger "400 V and 12 kV"

    **This supply can kill you, even after the power cord is unplugged.** It carries line voltage, about 400 V DC, and 12,000 V or more at the HV output. Trained, qualified professionals only.

Rules that apply to the whole machine are on [Safety](../safety.md).

## What can hurt you

| Where | Voltage | When it is there | What to do |
|---|---|---|---|
| Inlet, switch, filter board, J9, J10 | Line voltage | Whenever the cord is plugged in. Behind the switch: when it is on | Pull the plug. The switch is not enough |
| 400 V stage, buck stages, half-bridges, standby supply: all areas marked red or purple in [Board drawings](board-drawings/index.md) | About 400 V DC, spikes above that | With the power switch on, even when the machine looks off. After that until C306 is empty | Unplug, discharge C306, measure |
| Red wire, potted transformer, tube | 12 kV at 20 mA, treat as 22 kV | While the laser is on, and for a moment after | Touch it with a grounded stick before you touch it yourself |
| White wire (HV_RTN), series resistor RX3 | 500 V at the tube end. **Full HV if the return is open** | While the laser is on | Same as the red wire |
| 12 V output | 12 V, 32 A | With 12 V on | Low voltage, but enough current to melt a tool or a ring |
| Laser beam | invisible, 10.6 µm | While the tube runs | Never run a tube outside a closed machine. Use a dummy load on the bench |

## Safety parts

- Replace safety parts only with the same type and rating: FX1, RV1, CX1 to CX3, CY1, CY2, the transformers and the optocouplers.
- Keep the gap between the mains side and the output side clean and free of flux and wire ends.
- Cable ties and insulation go back where they were, above all at the red wire.

## Four references that look like ground

Clipping a scope to the wrong one shorts the supply through the scope. The picture shows which potential belongs to which circuit.

<figure markdown>

[![Which potential belongs to which circuit](images/grounds.svg)](images/grounds.svg)

</figure>

| Reference | Where to find it | What uses it |
|---|---|---|
| GND | Ribbon pins 6 to 8, 21 to 23 and 28 to 30, Board A J3 pins 2, 4, 6 ([A28]), Board B C4 minus ([B25]) | All outputs, the supervisor, the DC-DC board, the HV control board, the HV drive and the HV return |
| PGND | C306 minus ([A1]) or J506 pins 4 and 5 ([A14]) on Board A, C8 minus ([B1]) on Board B | Rectifier, PFC, both buck stages, both half-bridge oscillators, standby supply, relay |
| HB_NEG_A | Q9 source on Board A ([A21]) | The low transistor Q9 of the 12 V half-bridge |
| HB_NEG_B | Q2 source on Board B ([B12]) | The low transistor Q2 of the 40 V and 60 V half-bridge |
| Earth | Metal case, earth pin of the inlet | Protection. Do not take it for granted that GND is connected to it: check with a meter |

## Discharging

### C306, the 400 V capacitor

C306 (470 µF) stores 38 J at 400 V. That is enough to kill. **No part of the supply is made to empty it.**

- On a working supply, the standby supply draws the bus down after switch-off: from 400 V to 10 V in about 20 seconds (measured). **Do not count on it: measure.**
- When the standby supply is dead, only the voltage dividers are left (about 3 MΩ together). From 400 V to 50 V they need **about 50 minutes** (calculated).

**A supply that is dead is therefore more dangerous than one that works.**

### Discharge tool

A 2.2 kΩ, 50 W resistor with two insulated clips or probes. Across C306 it starts at 180 mA and empties the capacitor in about 5 seconds. Do not use a screwdriver: the spark damages C306 and can throw metal.

### Bare 400 V above the board

The two joints of C306 are on the outer face of its board 006-082, facing RT1 (plus) and RY1 (minus). Keep fingers and tools out of that gap until C306 is empty.

### Steps

1. Power switch off, cord out of the outlet.
2. Wait 10 seconds. R1 to R3 empty the filter capacitors.
3. Measure across C306 ([A2] to [A1]). Note the value.
4. Clip the discharge resistor across C306 for 10 seconds.
5. Measure again: below 10 V. If not, the resistor or a clip is open.
6. Measure between BULK_400V and HB_NEG_A ([A2] to [A21]) and on Board B between BULK_400V and HB_NEG_B ([B2] to [B12]). C10, C508, CX1 and C21 sit there. Both below 10 V.
7. Red wire: touch it with a grounded stick. The dummy load or the bleed resistor \* empties it, but do not count on it.
8. Leave the discharge resistor clipped on while you solder.

!!! danger

    Check your meter on a known voltage before and after. A dead meter also shows zero.
