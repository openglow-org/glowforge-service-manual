---
title: Checks and fault finding
description: Checks of the main control board, and what to look at when something in the machine does not work
---

# Checks and fault finding

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 12 V and 40 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**, and this board switches it on. The laser beam is invisible and can blind and burn.
    Trained, qualified professionals only. Read [Safety](/safety/) first.

Look at the cables and their contacts first. Then check the supplies. A missing
supply explains more faults than a broken chip.

## From the symptom to the cause

### The machine does not start

| What you find | Look at |
|---|---|
| No light, no fan, no network | 3.3 V at [+3.3VDC][control-+3.3VDC]. Missing: the ribbon at [J1][control-J1], [3.3 V of the power supply][ribbon 3] |
| 3.3 V is there, still nothing | [E3A][control-E3A], [E4A][control-E4A] and [C4D][control-C4D], see [power on](#checks-with-power-on). Reset: [C3C][control-C3C] must be high |
| The supplies and the reset are good, still nothing | The console at [D3B][control-D3B]. Text there: the processor runs and the fault is in the firmware or the eMMC [U26][control-U26]. No text: [U18][control-U18], [U2][control-U2], [U3][control-U3], [Y1][control-Y1] |
| The processor runs, 12 V is missing | [B2A][control-B2A] high: the [power supply][M7] or the ribbon. Low: the firmware does not switch it on |
| The processor runs, 40 V is missing | [A2A][control-A2A] high: the [power supply][M8] or the ribbon. Low: the firmware does not switch it on |

### Motors

| What you find | Look at |
|---|---|
| No motor moves | 40 V at [+40VDC][control-+40VDC] |
| Only the X axis is dead | [U20][control-U20], [B4G][control-B4G] (X_FAULT, low = the driver reports a fault), [B4B][control-B4B] (X_VREF), motor lines at [J3][control-J3] |
| Only the left Y motor is dead | [U21][control-U21], [B5B][control-B5B] (Y1_FAULT), motor lines at [J3][control-J3] |
| Only the right Y motor is dead | [U22][control-U22], [E5A][control-E5A] (Y2_FAULT), motor lines at [J7][control-J7] |
| Both Y motors are dead | [A5A][control-A5A] (Y_VREF) |
| A motor hums or loses steps | One coil open: check 5 below. Current sense resistor of its driver, 0.50 Ω: [RX100][control-RX100] to [RX121][control-RX121] |

### Laser

| What you find | Look at |
|---|---|
| The machine reads the lid as open | [D1C][control-D1C] (left switch) and [D1G][control-D1G] (right switch), 3.3 V with the lid closed. Low: [hinge board](/hinge-board/service/), the lid switches |
| The button does nothing | [D1B][control-D1B], about 2.9 V while pressed. Missing: 12 V, cable at [J5][control-J5], [RX80][control-RX80], [RX81][control-RX81] |
| The interlock is reported as open | [C1E][control-C1E], about 3.3 V with the loop closed. Missing: jumper or contact at [J8][control-J8], [RX90][control-RX90], [RX91][control-RX91] |
| HV_EN stays low at [A2B][control-A2B] | [D1E][control-D1E] high with the lid closed, pulses at [D1H][control-D1H]. Both there: [U1][control-U1], [U17][control-U17] |
| LASER_ON stays low at [A2D][control-A2D] | [D1F][control-D1F] high, both latches clear: [U23][control-U23], [U17][control-U17] |
| Both signals are good, no laser | HV_OK at [A2C][control-A2C], pulses at [B2C][control-B2C], then the [power supply](/power-supply/fault-finding/) |

!!! danger

    Never bridge or defeat a lid switch or the interlock circuit, also not for a test. They
    keep the laser off while the lid is open.

### Cameras, lights and the rest

| What you find | Look at |
|---|---|
| No picture from either camera | [U19][control-U19], [B4E][control-B4E] (low = switched on) |
| No picture from the lid camera | Cable at [J4][control-J4], [U30][control-U30], [hinge board](/hinge-board/service/) |
| No picture from the head camera | Cable at [J2][control-J2], [U31][control-U31], [interconnect board](/interconnect-board/service/) |
| The lid light stays dark | Pulses at [B6B][control-B6B] and 12 V at [J4][control-J4]. Both there: [hinge board](/hinge-board/service/), the lid |
| One color of the button stays dark | [Q7][control-Q7] red, [Q8][control-Q8] green, [Q9][control-Q9] blue |
| All temperatures and lights are wrong | [U9][control-U9] and its 3.3 V |
| The head does not answer | [B4C][control-B4C] and [B4D][control-B4D], 12 V when idle. [U40][control-U40] |
| The pump, the cooler, the heater or the exhaust fan is dead | [A4F][control-A4F], [A4C][control-A4C], [A4G][control-A4G] high, pulses at [A4A][control-A4A]. There: [interconnect board](/interconnect-board/service/) |
| An intake fan is dead | Pulses at [B2E][control-B2E], tachometer at [A2E][control-A2E] and [B2D][control-B2D]. The fans plug into the power supply |
| Wi-Fi is weak | Antenna plugs [J10][control-J10] and [J11][control-J11] |
| No Wi-Fi at all | 1.8 V at [C4D][control-C4D], [U16][control-U16], [U25][control-U25] |
| No sound | [E6A][control-E6A] high, [D5C][control-D5C] pulses. [U11][control-U11], [U12][control-U12], speaker at [J6][control-J6] |

## Checks with a meter

Machine unplugged, power supply [discharged](/power-supply/safety/#discharging), all
cables off the board. The good values follow from the [schematic](schematic.md). GND is
any mounting hole or [green ring](test-points.md).

| Check | From | To | Good | If not |
|---|---|---|---|---|
| 1. 3.3 V input | [+3.3VDC][control-+3.3VDC] | [CX1][control-CX1], + end | below 1 Ω | Open: [L2][control-L2] |
| 2. 12 V input | [+12VDC][control-+12VDC] | [CX3][control-CX3], + end | below 1 Ω | Open: [L3][control-L3] |
| 3. 40 V input | [+40VDC][control-+40VDC] | [CX106][control-CX106], + end | below 1 Ω | Open: [L6][control-L6] |
| 4. Short on a supply | [+3.3VDC][control-+3.3VDC], [+12VDC][control-+12VDC], [+40VDC][control-+40VDC], [E3A][control-E3A], [E4A][control-E4A], [C4D][control-C4D], one after the other | GND | see below | A shorted capacitor or chip on that supply |
| 5. Motor lines | each motor pin of [J3][control-J3] and [J7][control-J7] | GND | no short, and all pins of a kind alike | The driver of that motor |
| 6. Current sense | [RX100][control-RX100] and the five others like it, end to end | | 0.5 Ω, plus the leads of the meter | Burnt resistor, often with its driver |
| 7. Boot resistors | [C4B][control-C4B], [C4C][control-C4C] | GND | not open | [RX40][control-RX40], [RX41][control-RX41] |

Check 4: the reading on 12 V and 40 V climbs while the capacitors charge. The core
supply at [E4A][control-E4A] and the memory supply at [E3A][control-E3A] can read only a few ohms on a good
board, because the chips draw current there. Compare with a good board if you can.

## Checks with power on

!!! danger "The power supply next to this board is live"

    Only for trained, qualified professionals, with the laser beam path closed. Clip the
    ground lead of the meter to a mounting hole before the machine is switched on. Then keep
    one hand away from the machine.

| Point | Signal | Good | If not |
|---|---|---|---|
| [+3.3VDC][control-+3.3VDC] | +3V3 | 3.3 V as soon as the power switch is on | Ribbon at [J1][control-J1], power supply |
| [E3A][control-E3A] | VDD_DRAM | 1.35 to 1.5 V | [U7][control-U7], [FBX21][control-FBX21] |
| [E4A][control-E4A] | VDD_CORE | 1.2 to 1.5 V | [U4][control-U4], [FBX31][control-FBX31] |
| [C4D][control-C4D] | +1V8 | 1.8 V | [U14][control-U14], [FBX30][control-FBX30], its enable from [U13][control-U13] at [B4J][control-B4J] |
| [C3C][control-C3C] | RESET_N | 3.3 V | [U8][control-U8] |
| [+12VDC][control-+12VDC] | +12V | 12 V with [B2A][control-B2A] high | [12 V of the power supply][M7] |
| [+40VDC][control-+40VDC] | +40V | 40 V with [A2A][control-A2A] high | [40 V of the power supply][M8] |
| [B4B][control-B4B], [A5A][control-A5A] | X_VREF, Y_VREF | above 0 V while the motors are on | [U9][control-U9] |
| [C1E][control-C1E] | INTERLOCK | about 3.3 V with 12 V on and the loop closed | [J8][control-J8], [RX90][control-RX90] |

The full list of signals is on [Test points](test-points.md).

## Taking the board out

1. Unplug the machine, discharge the power supply and measure that it is discharged
   ([Discharging](/power-supply/safety/#discharging)).
2. Wear a grounded wrist strap. The chips on this board are sensitive to static
   electricity.
3. Take photos of all cables.
4. Pull the plugs. Hold them at the plug, not at the cable. Lift the antenna plugs
   [J10][control-J10] and [J11][control-J11] straight up.
5. Take out the screws at the four mounting holes in the corners and lift the board out.

The network address and the identity of the machine are stored on the board. Another
control board makes it another machine for the network and for the Glowforge service.
