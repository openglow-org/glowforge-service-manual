---
title: Start, stop and protection
description: Order of events from the power switch to a shot and back, and what protects what
---

# Start, stop and protection

--8<-- "includes/supply-danger.md"

<figure markdown>

[![Order of events from switch-on to the first shot and back](../images/start-and-stop.svg)](../images/start-and-stop.svg)

<figcaption markdown="span">Order of events from switch-on to the first shot and back. Not to scale.</figcaption>

</figure>

### From the power switch to standby

1. C306 charges through D301 and RT1 to the line peak. U1 on Board B starts, and VCC_PRI and 12 V standby rise.
2. 3.3 V and 5 V follow. The line detector sees a good line and the relay closes.
3. The PFC starts and lifts the bus to 400 V. The supply is in standby.

### From standby to a shot

4. 12V_EN high. U10 checks the rails, and +12V rises with the soft start. The supply fan runs.
5. 40V_EN high. +60V and +40V rise together.
6. HV_EN and LASER_ON high. The HV drive starts, and the current follows LASER_PWM.
7. LASER_ON low ends the shot. The rails go down in reverse order. **C306 stays charged after switch-off** ([Discharging](../safety.md#discharging)).

## What protects what

This table helps to tell a protective stop from a dead part. "Latched" means that the stop stays until someone acts.

#### Mains side

| What goes wrong | What reacts | Limit | What happens | How it clears |
|---|---|---|---|---|
| Short on the mains side | FX1 on the filter board | 12 A slow | Fuse opens | Find the short, then replace FX1 |
| Surge on the line | RV1 on the filter board | not marked | Clamps, and in the worst case blows FX1 | Replace RV1 and FX1 |
| Inrush at switch-on | RT1, bypassed by RY1 |   | Limits the charging current | By itself |
| Line too low | U303, Q305, relay | off below about 73 VAC, on above about 80 VAC | PFC stops, relay opens, bus falls to the line peak | By itself when the line is back |
| Bus too high | U301 | 420 to 434 V | PFC pauses | By itself |
| Input current too high | U301 | about 14 A, peak 21 A | Pulses get shorter | By itself |
| Bus too low | UX6, U12 |   | Both main supplies stop | By itself when the bus is back |
| Buck current too high | U502 (12 V), U6 on Board B (40 V, 60 V) | about 5.5 A peak | Output voltage falls, no latch | By itself |

#### Output side

| What goes wrong | What reacts | Limit | What happens | How it clears |
|---|---|---|---|---|
| 12 V, 5 V or 3.3 V out of range, or 12 V or 3.3 V current too high | U10 on the supervisor board | table in [Supervisor](supervisor.md) | 12 V supply stops, latched | 12V_EN low, then high |
| 40 V out of range or its current too high | UX5 on the supervisor board |   | Only 40V_GOOD changes, and nothing uses it | 40V_EN low, then high |
| 60 V too low | U4 on the HV control board, LINE pin | stops below about 46 V, starts above about 51 V | HV drive stops | By itself |
| Primary current of the HV transformer too high | U4, I_SEN pin | about 13 A | Less power, then stop and retry | By itself |
| The same, much too high | U4, I_SEN pin | about 25 A | HV drive stops, latched, HV_OK low | Power switch off and on |
| Tube or return wire open | **nothing that we found** |   | HV rises to its maximum | Switch off at once |
| Supply too hot | NTC1 reports to the control board ([ribbon pin 15][ribbon 15]) |   | The control board decides | When cool |

Limits are calculated from part values and data sheets.
