---
title: Connectors of the hinge board
description: Every pin of J1 and J2, with the pin of the main control board
---

# Connectors of the hinge board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V and 12 V, but **the power supply of the same machine carries line voltage, about 400 V DC, and
    12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals only.
    Read [Safety](/safety/) first.

[J2][hinge-J2] takes the cable from J4 of the main control board. [J1][hinge-J1] takes the flat
cable of the lid.

- **J2** has 31 pins. 1 and 31 are printed beside the end pins.
- **J1** has 40 contacts and no pin mark. It is counted here from the top end, next to
  the mounting hole [HX1][hinge-HX1]: contact 1 is the ground beside the camera lines.
- **J4 on the main control board** counts the other way: J2 pin n is J4 pin 32 - n.

| J1, lid | J2, cable | J4, main control board | Signal | What it is | Nominal |
|---|---|---|---|---|---|
| 1 | 1 | 31 | GND | Ground | 0 V |
| 2 | 2 | 30 | LCAM_D1_N | Lid camera, data 1 |  |
| 3 | 3 | 29 | LCAM_D1_P | Lid camera, data 1 |  |
| 4 | 4 | 28 | GND | Ground | 0 V |
| 5 | 5 | 27 | LCAM_D0_N | Lid camera, data 0 |  |
| 6 | 6 | 26 | LCAM_D0_P | Lid camera, data 0 |  |
| 7 | 7 | 25 | GND | Ground | 0 V |
| 8 | 8 | 24 | LCAM_CLK_N | Lid camera, clock |  |
| 9 | 9 | 23 | LCAM_CLK_P | Lid camera, clock |  |
| 10 | 10 | 22 | GND | Ground | 0 V |
| 11 | 11 | 21 | I2C1_SCL | I2C bus of the camera and the accelerometer | 3.3 V when idle |
| 12 | 12 | 20 | I2C1_SDA | I2C bus of the camera and the accelerometer | 3.3 V when idle |
| 13 to 15 | 13, 14 | 18, 19 | +3V3, after the bead +3V3_LID | Supply of the lid | 3.3 V |
| 16, 17 | 15, 16 | 16, 17 | 3V3_RTN | Return of the 3.3 V | 0 V |
| 18 | 17 | 15 | LID_IR_4 | Infrared sensor 4 | rises with light |
| 19 | 18 | 14 | LID_IR_3 | Infrared sensor 3 | rises with light |
| 20 | 19 | 13 | DOOR_SW1 | Left lid switch | 3.3 V with the lid closed |
| 21 | 20 | 12 | DOOR_SW2 | Right lid switch | 3.3 V with the lid closed |
| 22 | 21 | 11 | LID_IR_2 | Infrared sensor 2 | rises with light |
| 23 | 22 | 10 | LID_IR_1 | Infrared sensor 1 | rises with light |
| 24, 25 |  |  | not connected |  |  |
| 26 to 32 | 23 to 26 | 6 to 9 | 12V_RTN | Return of the 12 V | 0 V |
| 33 | 27 | 5 | LID_LED_PWM | Brightness of the lid light | pulses, logic level |
| 34 to 40 | 28 to 31 | 1 to 4 | +12V, after the bead +12V_LID | Supply of the lid light | 12 V |

The 3.3 V is there whenever the power switch is on. It comes from [ribbon 3] to 5 of
the power supply through the main control board. The 12 V comes from [ribbon 18] to 20
and is there only while the main control board switches the 12 V supply on.
