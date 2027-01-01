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

<div class="photo" markdown="span">[![Test points of the interconnect board](images/test-points.jpg){ width="1400" height="2169" }](images/test-points.jpg)<a id="interconnect-tp-g1a" class="pt" style="left:39.21%;top:15.97%"></a><a id="interconnect-tp-g1b" class="pt" style="left:18.71%;top:19.74%"></a><a id="interconnect-tp-g2a" class="pt" style="left:54.06%;top:5.88%"></a><a id="interconnect-tp-g2b" class="pt" style="left:51.19%;top:10.99%"></a><a id="interconnect-tp-g2c" class="pt" style="left:60.59%;top:11.31%"></a><a id="interconnect-tp-h1a" class="pt" style="left:39.01%;top:24.92%"></a><a id="interconnect-tp-h1b" class="pt" style="left:25.54%;top:29.27%"></a><a id="interconnect-tp-h1c" class="pt" style="left:25.54%;top:31.88%"></a><a id="interconnect-tp-h1d" class="pt" style="left:26.24%;top:35.53%"></a><a id="interconnect-tp-j1a" class="pt" style="left:30.00%;top:56.87%"></a><a id="interconnect-tp-j1b" class="pt" style="left:30.59%;top:59.17%"></a><a id="interconnect-tp-j2a" class="pt" style="left:43.27%;top:60.58%"></a><a id="interconnect-tp-j3a" class="pt" style="left:75.84%;top:51.44%"></a><a id="interconnect-tp-j3b" class="pt" style="left:75.84%;top:53.80%"></a><a id="interconnect-tp-k1a" class="pt" style="left:17.13%;top:66.77%"></a><a id="interconnect-tp-k1b" class="pt" style="left:30.50%;top:65.05%"></a><a id="interconnect-tp-k2a" class="pt" style="left:57.92%;top:75.14%"></a><a id="interconnect-tp-k2b" class="pt" style="left:56.34%;top:76.93%"></a><a id="interconnect-tp-k2c" class="pt" style="left:68.12%;top:78.08%"></a><a id="interconnect-tp-k2d" class="pt" style="left:63.96%;top:66.01%"></a><a id="interconnect-tp-l2a" class="pt" style="left:60.99%;top:82.43%"></a><a id="interconnect-tp-l3a" class="pt" style="left:80.89%;top:85.62%"></a></div>

GND is the reference for all of them: [H1A][interconnect-H1A] or [J2A][interconnect-J2A].

| Point | Signal | Where it goes | Nominal |
|---|---|---|---|
| <span class="ref ref-l">G1A</span> | TEC_EN | J5 pin 31 | high = on |
| <span class="ref ref-l">G1B</span> | Cooler output, switched | J4 pin 2, Q3 drain | near 0 V on, 12 V off |
| <span class="ref ref-l">G2A</span> | Temperature sensor OS | U6 pin 3 | 3.3 V when idle |
| <span class="ref ref-l">G2B</span> | SCL, 3.3 V side | U6 pin 2, U8 pin 7 | 3.3 V when idle |
| <span class="ref ref-l">G2C</span> | SDA, 3.3 V side | U6 pin 1, U8 pin 1 | 3.3 V when idle |
| <span class="ref ref-l">H1A</span> | GND |  | 0 V |
| <span class="ref ref-l">H1B</span> | EXH_TACH | J1 pin 3, J5 pin 24 | pulses |
| <span class="ref ref-l">H1C</span> | EXH_PWM | J1 pin 4, J5 pin 23 | pulses |
| <span class="ref ref-l">H1D</span> | +12V | from the control board | 12 V |
| <span class="ref ref-l">J1A</span> | TEC_TEMP | U4 pin 8, J5 pin 26 | falls when warmer |
| <span class="ref ref-l">J1B</span> | HEATER_EN | J5 pin 25 | high = on |
| <span class="ref ref-l">J2A</span> | GND |  | 0 V |
| <span class="ref ref-l">J3A</span> | I2C4_SCL_BUF | J2 pin 10, J5 pin 12 | 12 V when idle |
| <span class="ref ref-l">J3B</span> | I2C4_SDA_BUF | J2 pin 9, J5 pin 11 | 12 V when idle |
| <span class="ref ref-l">K1A</span> | WATER_TEMP_A | U4 pin 1, J5 pin 28 | about 2.15 V at 25 °C |
| <span class="ref ref-l">K1B</span> | WATER_TEMP_B | U4 pin 7, J5 pin 29 | about 2.15 V at 25 °C |
| <span class="ref ref-l">K2A</span> | IR_UART_RX | U1 pin 3, J5 pin 18 | logic level |
| <span class="ref ref-l">K2B</span> | IR_UART_TX | U1 pin 2, J5 pin 19 | logic level |
| <span class="ref ref-l">K2C</span> | +3V3 | U3 pin 2 | 3.3 V |
| <span class="ref ref-l">K2D</span> | +6V | U3 pin 3 | 6 V |
| <span class="ref ref-l">L2A</span> | Pump output, switched | J3 pin 2, Q1 drain | near 0 V on, 12 V off |
| <span class="ref ref-l">L3A</span> | PUMP_EN | J5 pin 30, SW1 | high = on |
