---
title: Connectors of the head board
description: Every connector of the head board, pin by pin
---

# Connectors of the head board

!!! danger "Unplug the machine first"

    This board runs on 12 V or less, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

| Connector | Side | Goes to |
|---|---|---|
| [J1](#j1) | top | Cable to the interconnect board, J2 there |
| [J2](#j2) | bottom | Lens motor |
| [J3](#j3) | top | Programming pads, Tag-Connect |
| [J4](#j4) | top | Head flex cable: LEDs, air assist fan, red laser |
| [J5](#j5) | bottom | Lens purge fan |

The pin numbers are printed in the pins on the
[board drawings](board-drawings.md).

## J1: cable to the interconnect board { #j1 }

[J1][head-J1], schematic sheet [2](schematic.md#sheet-2). Seen from the top side, pin 1 is at the left. The cable goes to
[J2][interconnect-J2] on the interconnect board, pin 1 to pin 1.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | LASER_ON_HEAD | Laser on, from the control board | logic level |
| 2 | HEAD_IRQ | Interrupt from the head processor | logic level |
| 3 | Z_DIR | Lens motor, direction | logic level |
| 4 | Z_STEP | Lens motor, step | pulses |
| 5 | +6V | 6 V from the interconnect board | 6 V |
| 6 | +12V | 12 V | 12 V |
| 7 | +12V | 12 V | 12 V |
| 8 | GND | Ground | 0 V |
| 9 | I2C4_SDA_BUF | I2C bus, data | 12 V when idle |
| 10 | I2C4_SCL_BUF | I2C bus, clock | 12 V when idle |
| 11 | GND | Ground | 0 V |
| 12 | HCAM_CLK_P | Camera, clock |  |
| 13 | HCAM_CLK_N | Camera, clock |  |
| 14 | GND | Ground | 0 V |
| 15 | HCAM_D0_P | Camera, data 0 |  |
| 16 | HCAM_D0_N | Camera, data 0 |  |
| 17 | GND | Ground | 0 V |
| 18 | HCAM_D1_P | Camera, data 1 |  |
| 19 | HCAM_D1_N | Camera, data 1 |  |
| 20 | GND | Ground | 0 V |

## J2: lens motor { #j2 }

[J2][head-J2] on the bottom side, schematic sheet [4](schematic.md#sheet-4). The four pins carry the two coils of the stepper
motor, from [U12][head-U12]. The voltage switches between 0 V and 12 V while the driver
is on.

## J3: programming pads { #j3 }

[J3][head-J3], schematic sheet [3](schematic.md#sheet-3). Pads for a 6-pin Tag-Connect cable without legs, for the
serial wire debug port of [U11][head-U11].

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | +3V3 | 3.3 V through [RX36][head-RX36] | 3.3 V |
| 2 | SWDIO | Debug data, also at [R1B][head-R1B] | 3.3 V logic |
| 3 | RESET | Reset of the processor, also at [R1C][head-R1C] | 3.3 V |
| 4 | SWCLK | Debug clock, also at [R2G][head-R2G] | 3.3 V logic |
| 5 | GND | Ground | 0 V |
| 6 | not connected | | |

## J4: head flex cable { #j4 }

[J4][head-J4], schematic sheet [5](schematic.md#sheet-5). Pin 1 is at the bottom, pin 12 at the top. The flex cable carries
the lights, the air assist fan and the red measuring laser.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | White LED - | White LED, switched by [Q3][head-Q3] through [RX16][head-RX16] | low = on |
| 2 | +6V | 6 V for both LEDs | 6 V |
| 3 | UV LED - | UV LED, switched by [Q2][head-Q2] through [RX18][head-RX18] | low = on |
| 4 | +12V | Air assist fan | 12 V |
| 5 | +12V | Air assist fan | 12 V |
| 6 | AIR_PWM | Air assist fan, speed | pulses |
| 7 | FAN_TACH | Air assist fan, tachometer | pulses |
| 8 | GND | Ground | 0 V |
| 9 | GND | Ground | 0 V |
| 10 | LASER_K | Measuring laser, laser diode - |  |
| 11 | LASER_SUPPLY | Measuring laser, common + | 6 V with the laser on |
| 12 | LASER_MON | Measuring laser, light sensor |  |

## J5: lens purge fan { #j5 }

[J5][head-J5] on the bottom side, schematic sheet [5](schematic.md#sheet-5). Seen from the bottom side, pin 1 is at the left.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | +6V | 6 V for the fan | 6 V |
| 2 | switched | Drain of [Q4][head-Q4] | below 1 V with the fan on, 6 V with the fan off |
