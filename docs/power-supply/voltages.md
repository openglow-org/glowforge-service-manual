---
title: Nominal voltages
description: Nominal values, limits and measured values at the test points of the supply, M1 to M26
---

# Nominal voltages

--8<-- "includes/supply-danger.md"

States: **Standby** = power switch on, nothing enabled. **12 V on** = [ribbon pin 17][ribbon 17] high. **All rails** = pins 17 and 24 high. **HV on** = pins 16 and 12 high as well, PWM on pin 13, dummy load connected. Points are shown in [Test points](test-points.md). The nominal voltages are calculated from the part values, the limits from 1 % resistors and 2 % references.

## Output side, reference GND

| No. | Signal | Point | To | State | Nominal | Limits |
|---|---|---|---|---|---|---|
| **M1**{ #m1 } | +12V_STBY | [B36] | [B33] | Standby | 12.1 V | 11.6 to 12.5 V |
| **M2**{ #m2 } | +5V | [B37] | [B33] | Standby | 5.0 V | 4.8 to 5.2 V |
| **M3**{ #m3 } | +3V3 | [Ribbon 3] | [Ribbon 6] | Standby | 3.39 V | 3.27 to 3.51 V |
| **M4**{ #m4 } | HV_OK | [Ribbon 14] | [Ribbon 6] | each | 3.3 V when good | above 3.0 V |
| **M5**{ #m5 } | PS_TEMP | [Ribbon 15] | [Ribbon 6] | each | rises with temperature |   |
| **M6**{ #m6 } | PSONB | [SV1] (supervisor U10 pin 4) | [B33] | each | near 5 V in standby, near 0 V with 12 V on | below 0.8 V = on |
|   | FPOB | [SV2] (supervisor U10 pin 3) | [B33] | 12 V on | low | high = fault |
|   | PGO | [B34] | [B33] | All rails | low | high = Board B stopped |
| **M7**{ #m7 } | +12V | [Ribbon 18], or [A27] | [Ribbon 6], or [A28] | 12 V on | 12.1 V, no load to full load | 11.7 to 12.6 V |
| **M8**{ #m8 } | +40V_OUT | [Ribbon 25] | [Ribbon 6] | All rails | 42.7 V, moves with the load on +60V | 41 to 44.3 V at light load |
| **M9**{ #m9 } | +60V | [B24] | [B25] | All rails | 64 V. 60 V measured by buxtronix \* | 61.6 to 66.3 V at light load |
| **M10**{ #m10 } | I40_MON | [B35] | [B33] | All rails | 0.05 V per ampere on +40V_OUT | 0 V without load |
| **M11**{ #m11 } | LINE | [B26] | [B25] | All rails | about 0.3 V until LASER_ON and HV_EN are high, then 1.7 V | above 1.24 V while firing |
| **M12**{ #m12 } | HV output | calculated |   | HV on | current x resistance of the dummy load |   |
| **M13**{ #m13 } | HV return current | across the 10 kΩ sense resistor |   | HV on | 10 V per mA, 200 V at 20 mA |   |
| **M14**{ #m14 } | HV_RTN | [B32] | [B25] | HV on | 0.0825 V per mA, 1.65 V at 20 mA |   |
| **M15**{ #m15 } | HV_I_MON | [Ribbon 1] | [Ribbon 6] | HV on | 0.165 V per mA, 3.30 V at 20 mA | within 3 % of the true current |

## 400 V side, reference PGND

!!! danger

    The supply is on the wall outlet. Clip the meter leads on with the power off. Every point in this table is live.

**Measured** = read with a multimeter on a working supply, REVISION 01, with 123 VAC at the input and no load on +12V and +40V_OUT. HV on = 50 % PWM, 10 mA into the dummy load.

| No. | Signal | Point | To | State | Nominal | Limits | Measured |
|---|---|---|---|---|---|---|---|
| **M16**{ #m16 } | AC input | [A5] | [A6] | Standby | line voltage, about 120 VAC |   | 123 VAC |
| **M17**{ #m17 } | VRECT | [A3] | [A1] | each | average of the rectified line, about 108 V under load and more without. The peak is 170 V |   | Standby: 142&nbsp;V<br>12&nbsp;V on: 132&nbsp;V<br>All rails: 122&nbsp;V<br>HV on: 107&nbsp;V (at 15&nbsp;mA, 75&nbsp;% PWM) |
| **M18**{ #m18 } | BULK_400V | [A2] | [A1] | each | 400 V. About 170 V means that the PFC does not run | 382 to 419 V | 400&nbsp;V<br>HV on: 399&nbsp;V |
| **M19**{ #m19 } | VCC_PRI | [A12] | [A14] | each | steady, follows the turns ratio of T2 | above 11.8 V | Standby: 13&nbsp;V<br>12&nbsp;V on: 12.9&nbsp;V<br>All rails, HV on: 12.8&nbsp;V |
| **M20**{ #m20 } | PFC feedback | [A7] | [A1] | Standby | 3.00 V | 2.92 to 3.08 V | 3.0&nbsp;V |
| **M21**{ #m21 } | LINE_OK | [A10] | [A1] | Standby | about 2 V = line good. About 0.6 of VCC_PRI = line low | below 2.5 V = good | 1.8&nbsp;V |
| **M22**{ #m22 } | VREF_A | [A15] | [A14] | Standby | 5.0 V | 4.9 to 5.1 V | 5.0&nbsp;V |
|   | VREF_B | [B6] | [B1] | Standby | 5.0 V | 4.9 to 5.1 V | 5.0&nbsp;V |
| **M23**{ #m23 } | SHDN_A | [A13] | [A14] | each | near 0 V = 12 V supply runs, above 5 V = off |   | Off: 12.4&nbsp;V<br>Running: 0&nbsp;V |
|   | SHDN_B | [B18] | [B1] | each | near 0 V = 40 V and 60 V supply runs, above 5 V = off |   | Off: 12.5&nbsp;V<br>Running: 0&nbsp;V |
| **M24**{ #m24 } | BULK_SENSE | [B17] | [B1] | Standby | 2.37 V | 2.22 to 2.51 V | 2.3&nbsp;V |
| **M25**{ #m25 } | BULK_400V to HB_NEG_A | [A2] | [A21] | 12 V on | 0 V when off, rises with the soft start. It feeds the 12 V half-bridge | steady at constant load | Off: 0&nbsp;V<br>12&nbsp;V on, all rails, HV on: 320&nbsp;V |
| **M26**{ #m26 } | BULK_400V to HB_NEG_B | [B2] | [B12] | All rails | the same for the 40 V and 60 V half-bridge | steady at constant load | Off: 0&nbsp;V<br>All rails: 200&nbsp;V<br>HV on: 340&nbsp;V |
