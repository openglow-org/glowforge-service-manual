---
title: Test points of the interconnect board
description: The 22 test points of the interconnect board on a photo, with their signals
---

# Test points of the interconnect board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 6 V and 12 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

The board has 22 round test points, all on the top side. They have no printed names.
The first letter and the number say in which square of the photo a point is.

<div class="photo" markdown="span">[![Test points of the interconnect board](images/test-points.jpg){ width="1400" height="2244" }](images/test-points.jpg)<a id="interconnect-tp-g1a" class="pt" style="left:37.25%;top:16.16%"></a><a id="interconnect-tp-g1b" class="pt" style="left:16.1%;top:19.92%"></a><a id="interconnect-tp-g2a" class="pt" style="left:52.58%;top:6.09%"></a><a id="interconnect-tp-g2b" class="pt" style="left:49.62%;top:11.19%"></a><a id="interconnect-tp-g2c" class="pt" style="left:59.33%;top:11.51%"></a><a id="interconnect-tp-h1a" class="pt" style="left:37.05%;top:25.09%"></a><a id="interconnect-tp-h1b" class="pt" style="left:23.15%;top:29.42%"></a><a id="interconnect-tp-h1c" class="pt" style="left:23.15%;top:32.04%"></a><a id="interconnect-tp-h1d" class="pt" style="left:23.86%;top:35.67%"></a><a id="interconnect-tp-j1a" class="pt" style="left:27.75%;top:56.97%"></a><a id="interconnect-tp-j1b" class="pt" style="left:28.36%;top:59.26%"></a><a id="interconnect-tp-j2a" class="pt" style="left:41.44%;top:60.66%"></a><a id="interconnect-tp-j3a" class="pt" style="left:75.06%;top:51.55%"></a><a id="interconnect-tp-j3b" class="pt" style="left:75.06%;top:53.9%"></a><a id="interconnect-tp-k1a" class="pt" style="left:14.46%;top:66.85%"></a><a id="interconnect-tp-k1b" class="pt" style="left:28.26%;top:65.13%"></a><a id="interconnect-tp-k2a" class="pt" style="left:56.57%;top:75.2%"></a><a id="interconnect-tp-k2b" class="pt" style="left:54.93%;top:76.98%"></a><a id="interconnect-tp-k2c" class="pt" style="left:67.09%;top:78.13%"></a><a id="interconnect-tp-k2d" class="pt" style="left:62.8%;top:66.08%"></a><a id="interconnect-tp-l2a" class="pt" style="left:59.73%;top:82.47%"></a><a id="interconnect-tp-l3a" class="pt" style="left:80.28%;top:85.66%"></a></div>

GND is the reference for all of them: [H1A][interconnect-H1A] or [J2A][interconnect-J2A].

| No. | Signal | Where | Sheet | Nominal |
|---|---|---|---|---|
| <span class="ref ref-g">G1A</span> | TEC_EN | J5 pin 31 | [4](schematic.md#sheet-4) | high = on |
| <span class="ref ref-g">G1B</span> | Cooler output, switched | J4 pin 2, Q3 drain | [4](schematic.md#sheet-4) | near 0 V on, 12 V off |
| <span class="ref ref-g">G2A</span> | Temperature sensor OS | U6 pin 3 | [6](schematic.md#sheet-6) | 3.3 V when idle |
| <span class="ref ref-g">G2B</span> | SCL, 3.3 V side | U6 pin 2, U8 pin 7 | [6](schematic.md#sheet-6) | 3.3 V when idle |
| <span class="ref ref-g">G2C</span> | SDA, 3.3 V side | U6 pin 1, U8 pin 1 | [6](schematic.md#sheet-6) | 3.3 V when idle |
| <span class="ref ref-g">H1A</span> | GND | ground of the board | [3](schematic.md#sheet-3) | 0 V |
| <span class="ref ref-g">H1B</span> | EXH_TACH | J1 pin 3, J5 pin 24 | [4](schematic.md#sheet-4) | pulses |
| <span class="ref ref-g">H1C</span> | EXH_PWM | J1 pin 4, J5 pin 23 | [4](schematic.md#sheet-4) | pulses |
| <span class="ref ref-g">H1D</span> | +12V | FBX3, U5 pin 6, U12 pin 4 | [3](schematic.md#sheet-3) | 12 V |
| <span class="ref ref-g">J1A</span> | TEC_TEMP | U4 pin 8, J5 pin 26 | [5](schematic.md#sheet-5) | falls when warmer |
| <span class="ref ref-g">J1B</span> | HEATER_EN | J5 pin 25 | [4](schematic.md#sheet-4) | high = on |
| <span class="ref ref-g">J2A</span> | GND | ground of the board | [3](schematic.md#sheet-3) | 0 V |
| <span class="ref ref-g">J3A</span> | I2C4_SCL_BUF | J2 pin 10, J5 pin 12 | [6](schematic.md#sheet-6) | 12 V when idle |
| <span class="ref ref-g">J3B</span> | I2C4_SDA_BUF | J2 pin 9, J5 pin 11 | [6](schematic.md#sheet-6) | 12 V when idle |
| <span class="ref ref-g">K1A</span> | WATER_TEMP_A | U4 pin 1, J5 pin 28 | [5](schematic.md#sheet-5) | about 2.15 V at 25 °C |
| <span class="ref ref-g">K1B</span> | WATER_TEMP_B | U4 pin 7, J5 pin 29 | [5](schematic.md#sheet-5) | about 2.15 V at 25 °C |
| <span class="ref ref-g">K2A</span> | IR_UART_RX | U1 pin 3, J5 pin 18 | [6](schematic.md#sheet-6) | logic level |
| <span class="ref ref-g">K2B</span> | IR_UART_TX | U1 pin 2, J5 pin 19 | [6](schematic.md#sheet-6) | logic level |
| <span class="ref ref-g">K2C</span> | +3V3 | U3 pin 2 | [3](schematic.md#sheet-3) | 3.3 V |
| <span class="ref ref-g">K2D</span> | +6V | U3 pin 3 | [3](schematic.md#sheet-3) | 6 V |
| <span class="ref ref-g">L2A</span> | Pump output, switched | J3 pin 2, Q1 drain | [4](schematic.md#sheet-4) | near 0 V on, 12 V off |
| <span class="ref ref-g">L3A</span> | PUMP_EN | J5 pin 30, SW1 | [4](schematic.md#sheet-4) | high = on |
