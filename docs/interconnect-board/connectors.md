---
title: Connectors of the interconnect board
description: Every connector of the interconnect board, pin by pin
---

# Connectors of the interconnect board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 6 V and 12 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

| Connector | Goes to |
|---|---|
| [J1](#j1) | Exhaust fan |
| [J2](#j2) | Head cable |
| [J3](#j3) | Coolant pump |
| [J4](#j4) | Cooler (Pro models) |
| [J5](#j5) | Main control board J2 |
| [J6](#j6) | Left Y motor |
| [J7](#j7) | Power supply Board A J3, 12 V |
| [J8](#j8) | Main control board J3, motors |
| [J9](#j9) | X motor |
| [J10](#j10) | Cooler sensor (Pro models) |
| [J11](#j11) | Coolant sensor board |

The pin numbers are printed in the pins on the
[board drawing](board-drawings.md).

## J1: exhaust fan { #j1 }

[J1][interconnect-J1], schematic sheet [3](schematic.md#sheet-3). Pin 1 is at the top.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | GND | Ground | 0 V |
| 2 | +12V_PSU | 12 V from the power supply | 12 V |
| 3 | EXH_TACH | Tachometer of the fan | pulses |
| 4 | EXH_PWM | Speed of the fan | pulses |

## J2: head cable { #j2 }

[J2][interconnect-J2], schematic sheet [1](schematic.md#sheet-1). Pin 1 is at the bottom.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | LASER_ON_HEAD | Laser on, to the head | logic level |
| 2 | HEAD_IRQ | Interrupt from the head | logic level |
| 3 | Z_DIR | Focus motor, direction | logic level |
| 4 | Z_STEP | Focus motor, step | pulses |
| 5 | +6V_HEAD | 6 V for the head | 6 V |
| 6 | +12V_HEAD | 12 V for the head | 12 V |
| 7 | +12V_HEAD | 12 V for the head | 12 V |
| 8 | GND | Ground | 0 V |
| 9 | I2C4_SDA_BUF | I2C bus of the head, data | 12 V when idle |
| 10 | I2C4_SCL_BUF | I2C bus of the head, clock | 12 V when idle |
| 11 | GND | Ground | 0 V |
| 12 | HCAM_CLK_P | Head camera, clock |  |
| 13 | HCAM_CLK_N | Head camera, clock |  |
| 14 | GND | Ground | 0 V |
| 15 | HCAM_D0_P | Head camera, data 0 |  |
| 16 | HCAM_D0_N | Head camera, data 0 |  |
| 17 | GND | Ground | 0 V |
| 18 | HCAM_D1_P | Head camera, data 1 |  |
| 19 | HCAM_D1_N | Head camera, data 1 |  |
| 20 | GND | Ground | 0 V |

## J3: coolant pump { #j3 }

[J3][interconnect-J3], schematic sheet [3](schematic.md#sheet-3). Pin 1 is at the left.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | +12V_PSU | 12 V from the power supply | 12 V |
| 2 | switched | Drain of [Q1][interconnect-Q1] | near 0 V with the pump on, 12 V with the pump off |

## J4: cooler, Pro models { #j4 }

[J4][interconnect-J4], schematic sheet [3](schematic.md#sheet-3). Pin 1 is at the right.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | +12V_PSU | 12 V from the power supply | 12 V |
| 2 | switched | Drain of [Q3][interconnect-Q3] | near 0 V with the cooler on, 12 V with the cooler off |

## J5: main control board { #j5 }

[J5][interconnect-J5], schematic sheet [1](schematic.md#sheet-1). Pin 1 is at the bottom, pin 31 at the top. J2 on the main
control board counts the other way: J5 pin n is its pin 32 - n.

| J5 | Control board J2 | Signal | What it is | Nominal |
|---|---|---|---|---|
| 1 | 31 | GND | Ground | 0 V |
| 2 | 30 | HCAM_D1_N | Head camera, data 1 |  |
| 3 | 29 | HCAM_D1_P | Head camera, data 1 |  |
| 4 | 28 | GND | Ground | 0 V |
| 5 | 27 | HCAM_D0_N | Head camera, data 0 |  |
| 6 | 26 | HCAM_D0_P | Head camera, data 0 |  |
| 7 | 25 | GND | Ground | 0 V |
| 8 | 24 | HCAM_CLK_N | Head camera, clock |  |
| 9 | 23 | HCAM_CLK_P | Head camera, clock |  |
| 10 | 22 | GND | Ground | 0 V |
| 11 | 21 | I2C4_SDA_BUF | I2C bus of the head, data | 12 V when idle |
| 12 | 20 | I2C4_SCL_BUF | I2C bus of the head, clock | 12 V when idle |
| 13 | 19 | Z_STEP | Focus motor, step | pulses |
| 14 | 18 | Z_DIR | Focus motor, direction | logic level |
| 15 | 17 | GND | Ground | 0 V |
| 16 | 16 | HEAD_IRQ | Interrupt from the head | logic level |
| 17 | 15 | LASER_ON_HEAD | Laser on, to the head | logic level |
| 18 | 14 | IR_UART_RX | Infrared port, from the port | logic level |
| 19 | 13 | IR_UART_TX | Infrared port, to the port | logic level |
| 20 | 12 | +12V_CTRL | 12 V from the main control board | 12 V |
| 21 | 11 | +12V_CTRL | 12 V from the main control board | 12 V |
| 22 | 10 | +12V_CTRL | 12 V from the main control board | 12 V |
| 23 | 9 | EXH_PWM | Exhaust fan, speed | pulses |
| 24 | 8 | EXH_TACH | Exhaust fan, tachometer | pulses |
| 25 | 7 | HEATER_EN | Coolant heater on | high = on |
| 26 | 6 | TEC_TEMP | Cooler sensor, amplified | falls when warmer |
| 27 | 5 | GND | Ground | 0 V |
| 28 | 4 | WATER_TEMP_A | Coolant sensor A, amplified | about 2.15 V at 25 °C, falls when warmer |
| 29 | 3 | WATER_TEMP_B | Coolant sensor B, amplified | about 2.15 V at 25 °C, falls when warmer |
| 30 | 2 | PUMP_EN | Coolant pump on | high = on |
| 31 | 1 | TEC_EN | Cooler on | high = on |

## J6: left Y motor { #j6 }

[J6][interconnect-J6], schematic sheet [6](schematic.md#sheet-6). Pin 1 is at the right.

| Pin | From | Signal |
|---|---|---|
| 1 | J8 pin 9 | Shield |
| 2 | J8 pin 1 | Y1_A1 |
| 3 | J8 pin 2 | Y1_A2 |
| 4 | J8 pin 3 | Y1_B2 |
| 5 | J8 pin 4 | Y1_B1 |

## J7: 12 V from the power supply { #j7 }

[J7][interconnect-J7], schematic sheet [2](schematic.md#sheet-2). The cable comes from [J3][A-J3] on Board A of the power
supply.

| Pins | Place | Signal | Nominal |
|---|---|---|---|
| 1, 3, 5 | right row | +12V_PSU | 12 V |
| 2, 4, 6 | left row | GND | 0 V |

## J8: motors, from the main control board { #j8 }

[J8][interconnect-J8], schematic sheet [6](schematic.md#sheet-6). Pin 1 is at the bottom. The cable comes from J3 of the
main control board.

| Pin | Signal | Goes to |
|---|---|---|
| 1 | Y1_A1 | J6 pin 2 |
| 2 | Y1_A2 | J6 pin 3 |
| 3 | Y1_B2 | J6 pin 4 |
| 4 | Y1_B1 | J6 pin 5 |
| 5 | X_A1 | J9 pin 2 |
| 6 | X_A2 | J9 pin 3 |
| 7 | X_B2 | J9 pin 4 |
| 8 | X_B1 | J9 pin 5 |
| 9 | Shield | J6 pin 1, J9 pin 1 |

## J9: X motor { #j9 }

[J9][interconnect-J9], schematic sheet [6](schematic.md#sheet-6). Pin 1 is at the top.

| Pin | From | Signal |
|---|---|---|
| 1 | J8 pin 9 | Shield |
| 2 | J8 pin 5 | X_A1 |
| 3 | J8 pin 6 | X_A2 |
| 4 | J8 pin 7 | X_B2 |
| 5 | J8 pin 8 | X_B1 |

## J10: cooler sensor, Pro models { #j10 }

[J10][interconnect-J10], schematic sheet [4](schematic.md#sheet-4). Two pins: one is the sensor input, the other is ground.

## J11: coolant sensor board { #j11 }

[J11][interconnect-J11], schematic sheet [4](schematic.md#sheet-4). Pin 1 is at the left.

| Pin | Signal | What it is | Nominal |
|---|---|---|---|
| 1 | SENSE A | Coolant thermistor A | about 1.65 V at 25 °C, falls when warmer |
| 2 | SENSE B | Coolant thermistor B | about 1.65 V at 25 °C, falls when warmer |
| 3 | GND | Ground | 0 V |
| 4 | HEATER_12V | Coolant heater, switched by [U12][interconnect-U12] | 12 V with the heater on |
| 5 | GND | Ground | 0 V |
