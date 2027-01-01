---
title: Main control board
description: Glowforge main control board GF-PCA-00101, what it does and how it is built
---

# Main control board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 12 V and 40 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**, and this board switches it on. The laser beam is invisible and can blind and burn.
    Trained, qualified professionals only. Read [Safety](/safety/) first.

The main control board is the computer of the machine. It runs the firmware,
talks to the network, drives the three stepper motors, reads the cameras and
sensors and tells the power supply when to make 12 V, 40 V and laser power. The
interlock circuit that blocks the laser while the lid is open sits here too.

<figure markdown>

[![Main control board, top side](images/board-top.svg)](images/board-top.svg)

<figcaption markdown="span">Top side, with J1, J2 and J3 at the top.</figcaption>

</figure>

## Find what you need

| You want to | Go to |
|---|---|
| Know what is on a pin | [Connectors](connectors.md) |
| Find out why something does not work | [Checks and fault finding](service.md) |
| Find a place to put the probe | [Test points](test-points.md) |
| Find a part on the board | [Board drawings](board-drawings.md) |
| See the circuit | [Schematic](schematic.md) |

## Which board this covers

Printed on the board: **Glowforge Control v20 2017.04, PCBA: GF-PCA-00101, PCB:
GF-ECA-00296**. It is used in the Basic, the Plus and the Pro. Compare this with your
board first. If the numbers differ, use these pages as a guide, not as a reference.

Some boards of this version have the USB console with [J13][control-J13], [U36][control-U36] and
[U37][control-U37] fitted, others have empty places there.

## How it works

### Supplies

| Net | Comes from | Feeds |
|---|---|---|
| +3V3 | [J1][control-J1] pins 3 to 5, through [L2][control-L2] | All logic. There whenever the power switch is on |
| +12V | [J1][control-J1] pins 18 to 20, through [L3][control-L3] | Head and interconnect board, lid light, button, interlock |
| +40V | [J1][control-J1] pins 25 to 27, through [L6][control-L6] | The three motor drivers |
| VDD_DRAM | [U7][control-U7], from 3.3 V | Memory [U2][control-U2], [U3][control-U3] |
| VDD_CORE | [U4][control-U4], from 3.3 V | Processor [U18][control-U18] |
| +1V8 | [U14][control-U14], from 3.3 V | Wi-Fi module [U25][control-U25], clock [U16][control-U16], some pins of the processor |

The processor starts on 3.3 V alone. It then switches the 12 V on with 12V_EN and the
40 V with 40V_EN.

### Processor, memory and storage

[U18][control-U18] is an NXP i.MX 6 Solo with two memory chips, [U2][control-U2] and [U3][control-U3]. The
firmware is in the eMMC [U26][control-U26]. [J9][control-J9] takes an SD card. Two resistors,
[RX40][control-RX40] and [RX41][control-RX41], set where the processor starts from. [U8][control-U8] holds the
processor in reset until the 3.3 V is good.

### Interlock

The interlock works in hardware, beside the firmware (sheets [8](schematic.md#sheet-8) and [9](schematic.md#sheet-9)):

1. A closed lid switch puts 3.3 V on DOOR_SW1 or DOOR_SW2. [U17][control-U17] makes DOORS_CLOSED
   from the two.
2. Opening the lid sets a latch in [U23][control-U23]. Only a press of the button clears it. The
   processor can set it too, with LATCH_RESET, but cannot clear it.
3. A second latch in [U23][control-U23] belongs to the interlock loop at [J8][control-J8]. A closed loop
   clears it, INTERLOCK_RESET sets it.
4. **LASER_ON** goes high only while both latches are clear and the processor holds
   LASER_ENABLE high.
5. **HV_EN** goes high only while the lid is closed and the processor sends pulses on
   CHARGE_PUMP. If the pulses stop, the timer [U1][control-U1] runs out and HV_EN goes low.

Both signals go through [J1][control-J1] to the power supply. The firmware side of it is on
docs.forgefirm.org: [safing chain](https://docs.forgefirm.org/technical/machine/safing-chain/).

### Motors

| Motor | Driver | Connector | Current set by |
|---|---|---|---|
| X | [U20][control-U20] | [J3][control-J3] pins 5 to 8 | X_VREF, [RX100][control-RX100], [RX101][control-RX101] |
| Left Y | [U21][control-U21] | [J3][control-J3] pins 1 to 4 | Y_VREF, [RX110][control-RX110], [RX111][control-RX111] |
| Right Y | [U22][control-U22] | [J7][control-J7] | Y_VREF, [RX120][control-RX120], [RX121][control-RX121] |

The drivers are DRV8825. The peak current is VREF / (5 × 0.50 Ω), so 1 V at VREF gives
0.4 A. [U9][control-U9] makes both reference voltages.

### Analog inputs and lights

[U9][control-U9] is a small PIC microcontroller on the SPI bus of the processor. It measures the
two coolant sensors, the cooler sensor, the four infrared sensors in the lid, the
temperature of the power supply, the high voltage and the tube current. It also dims
the lid light and drives the three colors of the button through [Q7][control-Q7], [Q8][control-Q8] and
[Q9][control-Q9].

### Cameras

The lid camera and the head camera share one input of the processor. [U19][control-U19] switches
between them: CAM_SEL low is the lid camera, high the head camera. [U30][control-U30] and
[U31][control-U31] filter the lines and protect them from static electricity.

### Wi-Fi, sound and motion sensor

[U25][control-U25] is the Wi-Fi module, with the antennas at [J11][control-J11] (antenna 1) and
[J10][control-J10] (antenna 2). [U11][control-U11] and [U12][control-U12] drive the speaker. [U15][control-U15] is an
accelerometer.

## How to read these pages

- **Names with an X**, such as CX1 or RX1, are ours. Only U, Q, D, L, Y and J names are
  printed on the board.
- **Part names** are links. A click opens the drawing with the part marked. Names of
  test points, such as [A2D][control-A2D], open the [test point drawing](test-points.md).
- **Up, down, left and right** are meant with J1, J2 and J3 at the top.
- **What the signals mean** to the machine is described on docs.forgefirm.org:
  [laser](https://docs.forgefirm.org/technical/machine/laser/),
  [sensors](https://docs.forgefirm.org/technical/machine/sensors/),
  [cameras](https://docs.forgefirm.org/technical/machine/cameras/),
  [coolant and airflow](https://docs.forgefirm.org/technical/machine/coolant-and-airflow/) and
  [motion hardware](https://docs.forgefirm.org/technical/machine/motion-hardware/).
