---
title: Test points of the head board
description: The 42 test points of the head board on a photo, with their signals
---

# Test points of the head board

!!! danger "Unplug the machine first"

    This board runs on 12 V or less, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

The board has 42 round test points. They have no printed names. They go through the
board, so each can be reached from both sides. The letter and the first digit of a
name give the field on the photo.

<div class="photo" markdown="span">[![Test points of the head board, top side](images/test-points.jpg){ width="1400" height="1592" }](images/test-points.jpg)<a id="head-tp-m4a" class="pt" style="left:81.07%;top:7.72%"></a><a id="head-tp-m4b" class="pt" style="left:81.4%;top:11.45%"></a><a id="head-tp-m4c" class="pt" style="left:90.31%;top:12.33%"></a><a id="head-tp-m4d" class="pt" style="left:93.54%;top:12.33%"></a><a id="head-tp-n1a" class="pt" style="left:10.12%;top:41.52%"></a><a id="head-tp-n2a" class="pt" style="left:32.62%;top:40.93%"></a><a id="head-tp-n4a" class="pt" style="left:76.28%;top:25.75%"></a><a id="head-tp-n4b" class="pt" style="left:88.75%;top:26.34%"></a><a id="head-tp-n4c" class="pt" style="left:75.83%;top:30.55%"></a><a id="head-tp-n4d" class="pt" style="left:76.05%;top:33.09%"></a><a id="head-tp-n4e" class="pt" style="left:82.96%;top:39.27%"></a><a id="head-tp-n4f" class="pt" style="left:84.96%;top:41.32%"></a><a id="head-tp-p1a" class="pt" style="left:10.12%;top:43.67%"></a><a id="head-tp-p1b" class="pt" style="left:10.12%;top:49.45%"></a><a id="head-tp-p1c" class="pt" style="left:10.12%;top:51.71%"></a><a id="head-tp-p1d" class="pt" style="left:14.13%;top:51.71%"></a><a id="head-tp-p1e" class="pt" style="left:10.56%;top:57.98%"></a><a id="head-tp-p1f" class="pt" style="left:10.56%;top:60.91%"></a><a id="head-tp-p2a" class="pt" style="left:36.07%;top:49.36%"></a><a id="head-tp-p2b" class="pt" style="left:39.19%;top:49.36%"></a><a id="head-tp-p2c" class="pt" style="left:29.72%;top:52.1%"></a><a id="head-tp-p2d" class="pt" style="left:32.84%;top:52.1%"></a><a id="head-tp-p2e" class="pt" style="left:35.96%;top:52.1%"></a><a id="head-tp-p2f" class="pt" style="left:39.19%;top:52.2%"></a><a id="head-tp-p2g" class="pt" style="left:42.42%;top:52.2%"></a><a id="head-tp-p2h" class="pt" style="left:31.28%;top:58.17%"></a><a id="head-tp-p2j" class="pt" style="left:35.96%;top:58.27%"></a><a id="head-tp-p2k" class="pt" style="left:40.64%;top:58.27%"></a><a id="head-tp-p2l" class="pt" style="left:43.87%;top:58.37%"></a><a id="head-tp-p2m" class="pt" style="left:47.65%;top:59.54%"></a><a id="head-tp-r1a" class="pt" style="left:24.26%;top:63.76%"></a><a id="head-tp-r1b" class="pt" style="left:26.71%;top:72.77%"></a><a id="head-tp-r1c" class="pt" style="left:25.38%;top:77.76%"></a><a id="head-tp-r2a" class="pt" style="left:47.65%;top:62.38%"></a><a id="head-tp-r2b" class="pt" style="left:47.65%;top:65.13%"></a><a id="head-tp-r2c" class="pt" style="left:47.65%;top:67.97%"></a><a id="head-tp-r2d" class="pt" style="left:31.73%;top:68.95%"></a><a id="head-tp-r2e" class="pt" style="left:31.73%;top:71.1%"></a><a id="head-tp-r2f" class="pt" style="left:39.63%;top:71.2%"></a><a id="head-tp-r2g" class="pt" style="left:29.83%;top:72.77%"></a><a id="head-tp-t1a" class="pt" style="left:10.12%;top:94.71%"></a><a id="head-tp-t1b" class="pt" style="left:13.35%;top:94.71%"></a></div>

Here [J4][head-J4] is at the top left and [J1][head-J1] at the left. The photo shows version v17. The
points are at the same places on v18.

GND is the reference for all of them: [T1B][head-T1B] or [P2G][head-P2G].

| No. | Signal | Where | Sheet | Nominal |
|---|---|---|---|---|
| <span class="ref ref-g">M4A</span> | GND | - | [7](schematic.md#sheet-7) | 0 V |
| <span class="ref ref-g">M4B</span> | +1V5_CAM | U5 pin 5 | [7](schematic.md#sheet-7) | 1.5 V |
| <span class="ref ref-g">M4C</span> | +2V8_CAM | U3 pin 5 | [7](schematic.md#sheet-7) | 2.8 V |
| <span class="ref ref-g">M4D</span> | GND | - | [7](schematic.md#sheet-7) | 0 V |
| <span class="ref ref-g">N1A</span> | AIR_PWM | J4 pin 6 | [5](schematic.md#sheet-5) | pulses |
| <span class="ref ref-g">N2A</span> | LENS_HALL | U14 pin 1, U11 pin 6 | [4](schematic.md#sheet-4) | 3.3 V or 0 V, changes with the lens position |
| <span class="ref ref-g">N4A</span> | +3V0 | U2 pin 5, through LX1 | [6](schematic.md#sheet-6) | 3.0 V |
| <span class="ref ref-g">N4B</span> | Camera clock | U7 pin 3 | [7](schematic.md#sheet-7) | 24 MHz |
| <span class="ref ref-g">N4C</span> | GND | - | [6](schematic.md#sheet-6) | 0 V |
| <span class="ref ref-g">N4D</span> | BEAM_REF | U9 pin 1, U8 pin 11 | [6](schematic.md#sheet-6) | above 1.24 V, steady |
| <span class="ref ref-g">N4E</span> | Amplifier output + | U8 pin 12 | [6](schematic.md#sheet-6) | analog |
| <span class="ref ref-g">N4F</span> | Amplifier output - | U8 pin 10 | [6](schematic.md#sheet-6) | analog |
| <span class="ref ref-g">P1A</span> | LASER_K | J4 pin 10, U18 pin 3 | [5](schematic.md#sheet-5) | analog |
| <span class="ref ref-g">P1B</span> | LASER_MON | J4 pin 12, U18 pin 2 | [5](schematic.md#sheet-5) | analog |
| <span class="ref ref-g">P1C</span> | FAN_TACH | J4 pin 7 | [5](schematic.md#sheet-5) | pulses |
| <span class="ref ref-g">P1D</span> | LASER_SUPPLY | J4 pin 11, U15 pins 2, 3 | [5](schematic.md#sheet-5) | 6 V with the laser on |
| <span class="ref ref-g">P1E</span> | MEASURE_LASER_EN | U11 pin 26, U15 pin 5 | [3](schematic.md#sheet-3) | high = on |
| <span class="ref ref-g">P1F</span> | LASER_ON_HEAD | U11 pin 22, U20 pin 3 | [3](schematic.md#sheet-3) | logic level |
| <span class="ref ref-g">P2A</span> | PURGE_FAN_ON | U11 pin 32, Q4 gate | [3](schematic.md#sheet-3) | high = on |
| <span class="ref ref-g">P2B</span> | PURGE_CURRENT | U11 pin 31, Q4 source | [3](schematic.md#sheet-3) | fan current x 5.6 Ω |
| <span class="ref ref-g">P2C</span> | WHITE_LED_PWM | U11 pin 24, Q3 gate | [3](schematic.md#sheet-3) | high = on |
| <span class="ref ref-g">P2D</span> | UV_LED_PWM | U11 pin 25, Q2 gate | [3](schematic.md#sheet-3) | high = on |
| <span class="ref ref-g">P2E</span> | HEAD_SDA | U11 pin 21, U19 pin 1 | [3](schematic.md#sheet-3) | 3.3 V when idle |
| <span class="ref ref-g">P2F</span> | HEAD_SCL | U11 pin 20, U19 pin 7 | [3](schematic.md#sheet-3) | 3.3 V when idle |
| <span class="ref ref-g">P2G</span> | GND | - | [3](schematic.md#sheet-3) | 0 V |
| <span class="ref ref-g">P2H</span> | Z_MODE0 | U12 pin 13, U11 pin 17 | [4](schematic.md#sheet-4) | low = full steps, high = half steps |
| <span class="ref ref-g">P2J</span> | Z_VREF | U12 pin 8 | [4](schematic.md#sheet-4) | 1 V for 0.25 A |
| <span class="ref ref-g">P2K</span> | Z_DIR | U12 pin 3, U20 pin 6 | [4](schematic.md#sheet-4) | logic level |
| <span class="ref ref-g">P2L</span> | Z_HOME | U12 pin 2, U11 pin 18 | [4](schematic.md#sheet-4) | logic level |
| <span class="ref ref-g">P2M</span> | GND | - | [4](schematic.md#sheet-4) | 0 V |
| <span class="ref ref-g">R1A</span> | NMI | U11 pin 14 | [3](schematic.md#sheet-3) | 3.3 V |
| <span class="ref ref-g">R1B</span> | SWDIO | J3 pin 2, U11 pin 13 | [3](schematic.md#sheet-3) | 3.3 V logic |
| <span class="ref ref-g">R1C</span> | RESET | J3 pin 3, U11 pin 19 | [3](schematic.md#sheet-3) | 3.3 V, low = reset |
| <span class="ref ref-g">R2A</span> | Z_VCC | U12 pins 5, 10 | [4](schematic.md#sheet-4) | 3.3 V |
| <span class="ref ref-g">R2B</span> | GND | - | [4](schematic.md#sheet-4) | 0 V |
| <span class="ref ref-g">R2C</span> | +12V | J1 pins 6, 7 | [2](schematic.md#sheet-2) | 12 V |
| <span class="ref ref-g">R2D</span> | Z_RESET | U12 pin 17, U11 pin 27 | [4](schematic.md#sheet-4) | high = runs |
| <span class="ref ref-g">R2E</span> | Z_STEP | U12 pin 19, U20 pin 1 | [4](schematic.md#sheet-4) | pulses |
| <span class="ref ref-g">R2F</span> | Z_ENABLE | U12 pin 26, U11 pin 28 | [4](schematic.md#sheet-4) | low = enabled |
| <span class="ref ref-g">R2G</span> | SWCLK | J3 pin 4, U11 pin 10 | [3](schematic.md#sheet-3) | 3.3 V logic |
| <span class="ref ref-g">T1A</span> | +6V | J1 pin 5, J4 pin 2 | [2](schematic.md#sheet-2) | 6 V |
| <span class="ref ref-g">T1B</span> | GND | - | [2](schematic.md#sheet-2) | 0 V |
