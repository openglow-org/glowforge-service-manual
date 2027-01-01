---
title: Performance test
description: Step by step proof that a supply is good, from standby to 20 mA into a dummy load
---

# Performance test

--8<-- "includes/supply-danger.md"

Do this after every repair and before a supply goes back into a machine. It uses the [test controller](test-controller.md), and the dummy load and the load resistors of [Test equipment and hookups](test-equipment.md). Lines that start with a colon are commands for the controller.

## Before power

|   | Do this | Read | Good | If not |
|---|---|---|---|---|
| 1 | Unplugged and discharged ([Discharging](safety.md#discharging)). Compare board numbers and revisions | Labels, prints | As in [Which supply this covers](index.md#which-supply-this-covers) | Use the manual with care |
| 2 | [Cold checks](fault-finding.md#cold-checks-with-a-meter) | The table there | No shorts | [Fuse FX1 is open](fault-finding.md#fuse-fx1-is-open) |
| 3 | Everything that was taken off is back ([Removing and refitting the boards](removing-boards.md)) |   |   |   |

## Standby

|   | Do this | Read | Good | If not |
|---|---|---|---|---|
| 4 | After a repair on the 400 V side: put the series lamp in the line wire. Switch on | Lamp | Flashes, then goes dark or glows dimly | Bright: a short, [Fuse FX1 is open](fault-finding.md#fuse-fx1-is-open) |
| 5 | Lamp out of the line, supply on the wall outlet. Switch on | [Ribbon 3] to [6][ribbon 6] | 3.27 to 3.51 V within a second or two | [No 3.3 V](fault-finding.md#nothing-at-all-no-33-v) |
| 6 | Listen | Relay | One click shortly after switch-on | [The PFC does not run](fault-finding.md#the-bus-stays-near-170-v-the-pfc-does-not-run) |
| 7 | Measure the bus | [M18], [A2] to [A1] | 382 to 419 V | [The PFC does not run](fault-finding.md#the-bus-stays-near-170-v-the-pfc-does-not-run) |
| 8 | Measure 12 V standby and 5 V | [M1], [M2] | 11.6 to 12.5 V, 4.8 to 5.2 V | [No 3.3 V](fault-finding.md#nothing-at-all-no-33-v) |

## Rails

|   | Do this | Read | Good | If not |
|---|---|---|---|---|
| 9 | Press 1 (12 V on) | Controller, or [ribbon 18] | 11.7 to 12.6 V, supply fan runs | [No 12 V](fault-finding.md#no-12-v) |
| 10 | Press 2 (40 V on) | Controller, or [ribbon 25]. [B24] for +60V | 41 to 44.3 V, 61.6 to 66.3 V | [No 40 V and no 60 V](fault-finding.md#no-40-v-and-no-60-v) |
| 11 | 12 V load: one 2.0 Ω resistor at [J3][A-J3] (6 A), then two, then four (24 A) | Voltage at J3 | Stays within 11.7 to 12.6 V at the board | [A rail is out of its limits](fault-finding.md#a-rail-is-out-of-its-limits-or-drops-under-load) |
| 12 | 40 V load: 33 Ω (1.3 A) from ribbon pins 25, 26 and 27 to pins 28, 29 and 30 | Voltage at [ribbon 25] | Above 38 V | [A rail is out of its limits](fault-finding.md#a-rail-is-out-of-its-limits-or-drops-under-load) |
| 13 | 3.3 V load: 4.7 Ω (0.7 A) from ribbon pins 3, 4 and 5 to pins 6, 7 and 8 | Voltage at [ribbon 3] | 3.2 to 3.51 V | DC-DC board |
| 14 | Load 12 V and 40 V together for 10 minutes | Voltages, fan, PS_TEMP | Steady, no smell, no new noise | [A rail is out of its limits](fault-finding.md#a-rail-is-out-of-its-limits-or-drops-under-load) |

## High voltage into the dummy load

!!! danger

    Dummy load and sense resistor connected and checked, load in open air, nobody near it. Know where the stop is: the space bar, the ARM switch, the FIRE button. The controller writes a note when the load is open or the current is too high, but it does not switch the HV off by itself.

|   | Do this | Read | Good | If not |
|---|---|---|---|---|
| 15 | :load and :sense with your measured values, then :save | Screen | The values appear |   |
| 16 | :pulse 10% 1ms x1, ARM switch on. Hold the FIRE button and press F | Peak current on the screen | Close to 2 mA | [No HV](fault-finding.md#all-rails-good-but-no-hv) |
| 17 | :cw 5s, then :power 10%, 25%, 50%, 75%, 100%, each followed by F | Sense resistor ([M13]) | 2, 5, 10, 15, 20 mA, each within 5 % | [HV current is wrong](fault-finding.md#hv-current-too-low-too-high-or-unsteady) |
| 18 | At each step | HV_I_MON ([M15]) | 0.165 V per mA, within 3 % of [M13] | [R26][B-R26], [U3][B-U3], [U8][B-U8] |
| 19 | At each step | HV_SW frequency ([B30], scope) | Falls as the current rises, about 31 kHz at 20 mA | [Adjustments](adjustments.md) |
| 20 | :pulse 100% 1ms x20 every 100ms | HV_I_MON ([ribbon 1], scope) | Every pulse reaches the same height | [HV current is wrong](fault-finding.md#hv-current-too-low-too-high-or-unsteady) |
| 21 | After each run | HV_OK | High | [The HV stops](fault-finding.md#the-hv-stops-and-hv_ok-stays-low) |

## Shutdown

|   | Do this | Read | Good | If not |
|---|---|---|---|---|
| 22 | ARM switch off, press 2, press 1 | Rails | Both fall to 0 V, 3.3 V stays |   |
| 23 | Power switch off, pull the plug, wait 10 seconds |   |   |   |
| 24 | Discharge [C306][A-C306] and the HV output ([Discharging](safety.md#discharging)) | [A2] to [A1] | Below 10 V |   |
| 25 | Check the case | Case to earth pin of the inlet | Below 1 Ω | Do not return the supply |

### With fewer tools

Without the controller, a jumper from [ribbon pin 3][ribbon 3] to pin 17 turns on 12 V, and a second one from pin 3 to pin 24 turns on 40 V. Use a ribbon breakout, not bare wires in the connector. **Never fire the HV this way:** there is no stop key and no limit of time. Without a dummy load the test ends after step 14.

### What the result means

A supply that passes every step works on the bench. The machine can still show a fault: the ribbon cable, the fans, the coolant and lid switches, the control board and the tube are outside this test. Exchange the ribbon cable first: it is the cheapest part to rule out.
