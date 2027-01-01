---
title: Theory of operation
description: What the power supply does, how the power flows, and what runs in which state
---

# Theory of operation

--8<-- "includes/supply-danger.md"

These pages start with the whole supply and then take one functional area after the other: first the block diagram, then the circuit on excerpts of the [schematic](../schematic/index.md). "Calculated" means worked out from the part values.

## The supply at a glance

<figure markdown>

[![Block diagram of the whole supply (sheet 1A). Red: connected to the mains, reference PGND. Blue: output side, reference GND.](../images/theory/block-1a.svg)](../images/theory/block-1a.svg)

<figcaption markdown="span">Block diagram of the whole supply ([sheet 1A]). Red: connected to the mains, reference PGND. Blue: output side, reference GND.</figcaption>

</figure>

## Power, states and isolation

### The way of the power

- **AC input.** Inlet, power switch, fuse and filter feed the bridge rectifier on Board A.
- **400 V stage.** A power factor correction stage (PFC) turns the rectified line into about 400 V DC on capacitor C306. All other stages run from this bus, BULK_400V.
- **Standby supply.** A small flyback converter on Board B runs whenever the bus is up. It makes 12 V standby for the output side and VCC_PRI for all control circuits on the mains side.
- **12 V supply** on Board A, **40 V and 60 V supply** on Board B. Both have the same two stages: a buck stage that regulates, followed by a half-bridge that runs at a fixed frequency and carries the power across the isolation.
- **HV drive** on Board B. A resonant half-bridge runs from the 60 V rail and drives the potted HV transformer. Its frequency sets the tube current.
- **Supervisor.** It takes the enable signals from the control board, watches the rails and lets the two main supplies run or stops them.

### What runs in which state

| State | Ribbon signals | Stages that run | Rails |
|---|---|---|---|
| Off | none | none | C306 may still hold up to 400 V |
| Standby | none | PFC, standby supply, DC-DC board | BULK_400V, VCC_PRI, 12 V standby, 5 V, 3.3 V |
| 12 V on | 12V_EN (pin 17) high | plus the 12 V supply | plus +12V |
| All rails | plus 40V_EN (pin 24) high | plus the 40 V and 60 V supply | plus +40V and +60V |
| HV on | plus HV_EN (16) and LASER_ON (12) high, LASER_PWM on 13 | plus the HV drive | plus HV, up to 20 mA |

The control board turns the rails on. Without the ribbon cable all enable inputs are held low, and the supply stays in standby.

**In standby the 400 V bus is live.** The machine looks off, but Board A and Board B carry full bus voltage as long as the power switch is on.

### What crosses the isolation

| Part | Where | What it carries |
|---|---|---|
| TX1 | Board A | Power of the 12 V supply |
| T1, T2 | Board B | Power of the 40 V and 60 V supply (T1) and of the standby supply (T2) |
| U602, U5 | Board A, Board B | Feedback of the 12 V supply (U602) and of the 40 V and 60 V supply (U5) to their buck controllers |
| U6, U1, UX3, U12 | Supervisor board | U6: standby feedback. UX3: run or stop for Board A. U1: run or stop for Board B. U12: "400 V bus is good" from the mains side to the output side |
| U1 | Isolator board | Gate signals for the synchronous rectifiers of the 12 V supply |
| CY1 | Board B | Safety capacitor between PGND and GND. It lets high-frequency noise pass, so a sensitive meter can show a voltage between the two grounds |

!!! danger

    Every part in this table must be replaced by one with the same safety rating. A wrong part can put mains voltage on the machine.
