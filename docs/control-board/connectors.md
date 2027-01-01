---
title: Connectors of the main control board
description: Every connector of the main control board, pin by pin
---

# Connectors of the main control board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 12 V and 40 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**, and this board switches it on. The laser beam is invisible and can blind and burn.
    Trained, qualified professionals only. Read [Safety](/safety/) first.

| Connector | Goes to |
|---|---|
| [J1](#j1) | Power supply ribbon |
| [J2](#j2) | Interconnect board |
| [J3](#j3) | Interconnect board J8, X and left Y motor |
| [J4](#j4) | Hinge board |
| [J5](#j5) | Button |
| [J6](#j6) | Speaker |
| [J7](#j7) | Right Y motor |
| [J8](#j8) | Interlock |
| [J9](#j9) | SD card |
| [J10](#j10) | Wi-Fi antenna 2 |
| [J11](#j11) | Wi-Fi antenna 1 |
| [J12](#j12) | USB, processor |
| [J13](#j13) | USB console, not on every board |
| [J14](#j14) | PIC programming |
| [J15](#j15) | Debug port of the processor |
| [J117](#j117) | Ethernet adapter |

The pin numbers are printed in the pins on the
[board drawings](board-drawings.md). The last column of the tables names a
[test point](test-points.md) with the same signal.

## J1: power supply { #j1 }

[J1][control-J1], schematic sheet [2](schematic.md#sheet-2). Pin 1 is at the right. The row nearer the edge of the board
has the odd numbers. The ribbon goes to J3 on Board B of the power supply, pin 1 to
[pin 1][ribbon 1].

| Pin | Signal | What it is | Nominal | Test point |
|---|---|---|---|---|
| 1 | HV_I_MON | Tube current, measured | 0 to 3.3 V | [B2F][control-B2F] |
| 2 | HV_V_MON | High voltage, measured | 0 to 3.3 V | [A2F][control-A2F] |
| 3 to 5 | +3V3 | 3.3 V from the power supply | 3.3 V | [+3.3VDC][control-+3.3VDC] |
| 6 to 8 | GND | Ground | 0 V |  |
| 9 | FAN_PWM | Speed of the intake fans | pulses | [B2E][control-B2E] |
| 10 | TACH1 | Intake fan 1, tachometer | pulses | [A2E][control-A2E] |
| 11 | TACH2 | Intake fan 2, tachometer | pulses | [B2D][control-B2D] |
| 12 | LASER_ON | Laser on | high = on | [A2D][control-A2D] |
| 13 | LASER_PWM | Laser power | pulses | [B2C][control-B2C] |
| 14 | HV_OK | High voltage supply good | 3.3 V when good | [A2C][control-A2C] |
| 15 | PS_TEMP | Temperature of the power supply | rises when warmer | [B2B][control-B2B] |
| 16 | HV_EN | High voltage on | high = on | [A2B][control-A2B] |
| 17 | 12V_EN | 12 V on | high = on | [B2A][control-B2A] |
| 18 to 20 | +12V | 12 V from the power supply | 12 V | [+12VDC][control-+12VDC] |
| 21 to 23 | GND | Ground | 0 V |  |
| 24 | 40V_EN | 40 V on | high = on | [A2A][control-A2A] |
| 25 to 27 | +40V | 40 V from the power supply | 40 V | [+40VDC][control-+40VDC] |
| 28 to 30 | GND | Ground | 0 V |  |

## J2: interconnect board { #j2 }

[J2][control-J2], schematic sheet [14](schematic.md#sheet-14). Pin 1 is at the right. [J5][interconnect-J5] on the interconnect board
counts the other way: J2 pin n is its pin 32 - n.

| J2 | Interconnect J5 | Signal | What it is | Nominal | Test point |
|---|---|---|---|---|---|
| 1 | 31 | TEC_EN | Cooler on | high = on | [A4C][control-A4C] |
| 2 | 30 | PUMP_EN | Coolant pump on | high = on | [A4F][control-A4F] |
| 3 | 29 | WATER_TEMP_B | Coolant sensor B, amplified | falls when warmer | [A4E][control-A4E] |
| 4 | 28 | WATER_TEMP_A | Coolant sensor A, amplified | falls when warmer | [A4B][control-A4B] |
| 5 | 27 | GND | Ground | 0 V |  |
| 6 | 26 | TEC_TEMP | Cooler sensor, amplified | falls when warmer | [B4A][control-B4A] |
| 7 | 25 | HEATER_EN | Coolant heater on | high = on | [A4G][control-A4G] |
| 8 | 24 | EXH_TACH | Exhaust fan, tachometer | pulses | [A4D][control-A4D] |
| 9 | 23 | EXH_PWM | Exhaust fan, speed | pulses | [A4A][control-A4A] |
| 10 | 22 | +12V | 12 V for the interconnect board and the head | 12 V | [+12VDC][control-+12VDC] |
| 11 | 21 | +12V | 12 V for the interconnect board and the head | 12 V | [+12VDC][control-+12VDC] |
| 12 | 20 | +12V | 12 V for the interconnect board and the head | 12 V | [+12VDC][control-+12VDC] |
| 13 | 19 | IR_UART_TX | Infrared port, to the port | logic level | [A3L][control-A3L] |
| 14 | 18 | IR_UART_RX | Infrared port, from the port | logic level | [A3M][control-A3M] |
| 15 | 17 | LASER_ON_HEAD | Laser on, to the head | logic level | [A3K][control-A3K] |
| 16 | 16 | HEAD_IRQ | Interrupt from the head | logic level | [A3J][control-A3J] |
| 17 | 15 | GND | Ground | 0 V |  |
| 18 | 14 | Z_DIR | Focus motor, direction | logic level | [A3H][control-A3H] |
| 19 | 13 | Z_STEP | Focus motor, step | pulses | [A3G][control-A3G] |
| 20 | 12 | I2C4_SCL_BUF | I2C bus of the head, clock | 12 V when idle | [B4C][control-B4C] |
| 21 | 11 | I2C4_SDA_BUF | I2C bus of the head, data | 12 V when idle | [B4D][control-B4D] |
| 22 | 10 | GND | Ground | 0 V |  |
| 23 | 9 | HCAM_CLK_P | Head camera, clock |  | [A3F][control-A3F] |
| 24 | 8 | HCAM_CLK_N | Head camera, clock |  | [A3E][control-A3E] |
| 25 | 7 | GND | Ground | 0 V |  |
| 26 | 6 | HCAM_D0_P | Head camera, data 0 |  | [A3B][control-A3B] |
| 27 | 5 | HCAM_D0_N | Head camera, data 0 |  | [A3A][control-A3A] |
| 28 | 4 | GND | Ground | 0 V |  |
| 29 | 3 | HCAM_D1_P | Head camera, data 1 |  | [A3D][control-A3D] |
| 30 | 2 | HCAM_D1_N | Head camera, data 1 |  | [A3C][control-A3C] |
| 31 | 1 | GND | Ground | 0 V |  |

## J3: X motor and left Y motor { #j3 }

[J3][control-J3], schematic sheets [10](schematic.md#sheet-10) and [11](schematic.md#sheet-11). Pin 1 is at the right. The cable goes to
[J8][interconnect-J8] on the interconnect board, pin 1 to pin 1.

| Pin | Signal | Driver |
|---|---|---|
| 1 | Y1_A1 | [U21][control-U21] pin 5 |
| 2 | Y1_A2 | [U21][control-U21] pin 7 |
| 3 | Y1_B2 | [U21][control-U21] pin 8 |
| 4 | Y1_B1 | [U21][control-U21] pin 10 |
| 5 | X_A1 | [U20][control-U20] pin 5 |
| 6 | X_A2 | [U20][control-U20] pin 7 |
| 7 | X_B2 | [U20][control-U20] pin 8 |
| 8 | X_B1 | [U20][control-U20] pin 10 |
| 9 | GND | Shield |

## J4: hinge board { #j4 }

[J4][control-J4], schematic sheet [15](schematic.md#sheet-15). Pin 1 is at the bottom, next to J5. [J2][hinge-J2] on the hinge
board counts the other way: J4 pin n is its pin 32 - n.

| J4 | Hinge J2 | Signal | What it is | Nominal | Test point |
|---|---|---|---|---|---|
| 1 | 31 | +12V | 12 V for the lid light | 12 V | [+12VDC][control-+12VDC] |
| 2 | 30 | +12V | 12 V for the lid light | 12 V | [+12VDC][control-+12VDC] |
| 3 | 29 | +12V | 12 V for the lid light | 12 V | [+12VDC][control-+12VDC] |
| 4 | 28 | +12V | 12 V for the lid light | 12 V | [+12VDC][control-+12VDC] |
| 5 | 27 | LID_LED_PWM | Brightness of the lid light | pulses, logic level | [B6B][control-B6B] |
| 6 | 26 | GND | Ground | 0 V |  |
| 7 | 25 | GND | Ground | 0 V |  |
| 8 | 24 | GND | Ground | 0 V |  |
| 9 | 23 | GND | Ground | 0 V |  |
| 10 | 22 | LID_IR_1 | Infrared sensor 1 | rises with light | [C5E][control-C5E] |
| 11 | 21 | LID_IR_2 | Infrared sensor 2 | rises with light | [C5D][control-C5D] |
| 12 | 20 | DOOR_SW2 | Right lid switch | 3.3 V with the lid closed | [D1G][control-D1G] |
| 13 | 19 | DOOR_SW1 | Left lid switch | 3.3 V with the lid closed | [D1C][control-D1C] |
| 14 | 18 | LID_IR_3 | Infrared sensor 3 | rises with light | [C5C][control-C5C] |
| 15 | 17 | LID_IR_4 | Infrared sensor 4 | rises with light | [C5B][control-C5B] |
| 16 | 16 | GND | Ground | 0 V |  |
| 17 | 15 | GND | Ground | 0 V |  |
| 18 | 14 | +3V3 | 3.3 V for the lid | 3.3 V | [+3.3VDC][control-+3.3VDC] |
| 19 | 13 | +3V3 | 3.3 V for the lid | 3.3 V | [+3.3VDC][control-+3.3VDC] |
| 20 | 12 | I2C1_SDA | I2C bus of the lid, data | 3.3 V when idle | [C6A][control-C6A] |
| 21 | 11 | I2C1_SCL | I2C bus of the lid, clock | 3.3 V when idle | [C6B][control-C6B] |
| 22 | 10 | GND | Ground | 0 V |  |
| 23 | 9 | LCAM_CLK_P | Lid camera, clock |  | [A6D][control-A6D] |
| 24 | 8 | LCAM_CLK_N | Lid camera, clock |  | [A6C][control-A6C] |
| 25 | 7 | GND | Ground | 0 V |  |
| 26 | 6 | LCAM_D0_P | Lid camera, data 0 |  | [A6B][control-A6B] |
| 27 | 5 | LCAM_D0_N | Lid camera, data 0 |  | [A6A][control-A6A] |
| 28 | 4 | GND | Ground | 0 V |  |
| 29 | 3 | LCAM_D1_P | Lid camera, data 1 |  | [A6F][control-A6F] |
| 30 | 2 | LCAM_D1_N | Lid camera, data 1 |  | [A6E][control-A6E] |
| 31 | 1 | GND | Ground | 0 V |  |

## J5: button { #j5 }

[J5][control-J5], schematic sheet [18](schematic.md#sheet-18). Pin 1 is at the top, next to J4.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | BUTTON | From the button | 12 V while pressed |
| 2 | +12V | Supply of the button and its lights | 12 V |
| 3 | RED | Red light, drain of [Q7][control-Q7] | near 0 V with the light on |
| 4 | GREEN | Green light, drain of [Q8][control-Q8] | near 0 V with the light on |
| 5 | BLUE | Blue light, drain of [Q9][control-Q9] | near 0 V with the light on |

## J6: speaker { #j6 }

[J6][control-J6], schematic sheet [18](schematic.md#sheet-18). The two pins are the two outputs of the amplifier [U12][control-U12].
Neither of them is ground.

## J7: right Y motor { #j7 }

[J7][control-J7], schematic sheet [12](schematic.md#sheet-12). Pin 1 is at the bottom.

| Pin | Signal | Driver |
|---|---|---|
| 1 | GND | Shield |
| 2 | Y2_A1 | [U22][control-U22] pin 5 |
| 3 | Y2_A2 | [U22][control-U22] pin 7 |
| 4 | Y2_B2 | [U22][control-U22] pin 8 |
| 5 | Y2_B1 | [U22][control-U22] pin 10 |

## J8: interlock { #j8 }

[J8][control-J8], schematic sheets [9](schematic.md#sheet-9) and [18](schematic.md#sheet-18). Pin 1 is at the bottom. On the Pro it goes to the
external interlock contact. On the Basic and the Plus a jumper closes it.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | INTERLOCK | Return of the loop | 12 V with the loop closed |
| 2 | +12V | Supply of the loop | 12 V |

## J9: SD card { #j9 }

[J9][control-J9], schematic sheet [7](schematic.md#sheet-7). Pin 8 is at the top.

| Pin | Signal | Test point |
|---|---|---|
| 1 | SD_DAT2 | [C2C][control-C2C] |
| 2 | SD_DAT3 | [C2A][control-C2A] |
| 3 | SD_CMD | [C2B][control-C2B] |
| 4 | +3V3 | [+3.3VDC][control-+3.3VDC] |
| 5 | SD_CLK | [B2J][control-B2J] |
| 6 | GND | |
| 7 | SD_DAT0 | [B2H][control-B2H] |
| 8 | SD_DAT1 | [B2G][control-B2G] |
| CD | SD_CARD_DETECT | [C2D][control-C2D] |

## J10 and J11: Wi-Fi antennas { #j10 }

<span id="j11"></span>[J11][control-J11] is antenna 1, [J10][control-J10] antenna 2, schematic sheet [17](schematic.md#sheet-17). The plugs are
U.FL. They snap on and wear out after a few dozen cycles.

## J12: USB { #j12 }

[J12][control-J12], schematic sheet [19](schematic.md#sheet-19). Micro USB, wired to the USB OTG port of the processor.

## J13: USB console { #j13 }

[J13][control-J13], schematic sheet [19](schematic.md#sheet-19). Micro USB to the serial converter [U37][control-U37]. It is not fitted on
every board. The console lines are also at [D3B][control-D3B] (from the processor) and [D3D][control-D3D] (to
the processor), 1.8 V level, 115200 baud, 8N1.

!!! warning

    The console pins are 1.8 V pins. An adapter for 3.3 V or 5 V can damage the processor.

## J14: PIC programming { #j14 }

[J14][control-J14], schematic sheet [13](schematic.md#sheet-13). Pads for a programming adapter for [U9][control-U9]: 1 MCLR, 2 +3V3,
3 GND, 4 PGD, 5 PGC.

## J15: processor debug port { #j15 }

[J15][control-J15], schematic sheet [19](schematic.md#sheet-19). Ten pads for the JTAG port of the processor: 3 TMS, 4 TRST,
6 TDI, 7 TCK, 10 TDO.

## J117: header { #j117 }

[J117][control-J117], schematic sheet [20](schematic.md#sheet-20). A header with 18 pins for an Ethernet adapter.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | GND | 2 | GND |
| 3 | GPIO7_IO11 | 4 | TXD0 |
| 5 | TXD1 | 6 | MDC |
| 7 | GND | 8 | GND |
| 9 | RXD0 | 10 | TX_EN |
| 11 | RXD1 | 12 | RX_EN |
| 13 | +3V3 | 14 | +3V3 |
| 15 | RX_ER | 16 | MDIO |
| 17 | PHY_RESET | 18 | GPIO5_IO12 |
