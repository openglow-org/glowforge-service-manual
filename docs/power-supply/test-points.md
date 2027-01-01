---
title: Test points
description: All 86 test points of the power supply on photos of the boards
---

# Test points

--8<-- "includes/supply-danger.md"

Every point that these pages name, marked on photos of the boards. The number of a point is the same in the text, the tables and the photos. Click a point anywhere in this manual, and its photo opens with a ring around the point. The [schematic](schematic/index.md) marks each point with a ring and the same number.

!!! danger

    Switch off, pull the plug, [discharge](safety.md#discharging) C306 and the HV output and check both with a meter before you touch a board or solder a test lead. The red, purple and orange points are connected to the AC line while the supply is plugged in.

## Colors

| Color | Reference | What to use |
|---|---|---|
| <span class="ref ref-g">Blue</span> | GND, the output ground. Tie it to earth before you clip a scope to it | Meter or 10x probe, clip on the GND point given in the table |
| <span class="ref ref-p">Red</span> | PGND, the minus side of the 400 V capacitor. It is **not** earth: it follows the AC line | Meter, or differential probe with the supply on the wall outlet. A 10x probe clip goes on PGND only when the supply runs from the isolation transformer and the GND clips are off |
| <span class="ref ref-h">Purple</span> | The point named in the list: the source of the same transistor, PGND or BULK_400V. This circuit floats on both boards | Differential probe between the two points. A meter for M25 and M26. Never a 10x probe |
| <span class="ref ref-l">Orange</span> | The other AC wire | Meter only |

The hookups are on [Test equipment and hookups](test-equipment.md#three-safe-hookups), the nominal values on [Nominal voltages](voltages.md).

## Test leads

- Solder a lead before power-up, or clip to a joint, with the power off. Do not hold a probe against a joint on the 400 V side while the supply runs.
- Use wire with 600 V insulation for the red and purple points. Keep leads short, about 100 mm, and twist each signal lead with its reference lead.
- Fix every lead with polyimide tape so that a pull on the probe does not lift the pad. Look for solder bridges before you switch on.
- Connect the reference lead first and take it off last.
- If a point cannot be reached with the boards mounted, solder the lead first and lead it out before you put the board back.

The photos show the board revisions named under each heading. If a number or revision differs on your board, the points can be in other places, so check each one against the schematic and with a continuity test.

## Board A, AC input side

Mains board 005-446/005-445 Rev 6, solder side. Schematic sheets [2][sheet 2], [3][sheet 3], [4][sheet 4].

<div class="photo" markdown="span">[![Test points: Board A, AC input side](images/test-points/board-a-input.jpg){ width="1965" height="1042" }](images/test-points/board-a-input.jpg)<a id="a1" class="pt" style="left:68.27%;top:32.46%"></a><a id="a2" class="pt" style="left:68.27%;top:47.89%"></a><a id="a3" class="pt" style="left:25.13%;top:71.04%"></a><a id="a4" class="pt" style="left:46.12%;top:70.74%"></a><a id="a5" class="pt" style="left:18.86%;top:70.24%"></a><a id="a6" class="pt" style="left:13.76%;top:70.24%"></a><a id="a7" class="pt" style="left:87.19%;top:32.77%"></a><a id="a8" class="pt" style="left:63.28%;top:68.83%"></a><a id="a9" class="pt" style="left:65.3%;top:62.72%"></a><a id="a10" class="pt" style="left:45.35%;top:24.91%"></a><a id="a11" class="pt" style="left:64.98%;top:17.43%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-p">A1</span> | PGND | PGND | C306 minus | [2][sheet 2] | [M17], [M18], [M20], [M21] |
| <span class="ref ref-p">A2</span> | BULK_400V | PGND | C306 plus | [2][sheet 2] | [M18], [M25] |
| <span class="ref ref-p">A3</span> | VRECT | PGND | BR1, plus leg | [2][sheet 2] | [M17] |
| <span class="ref ref-p">A4</span> | RECT_NEG | PGND | BR1, minus leg | [2][sheet 2] |   |
| <span class="ref ref-l">A5</span> | AC_L | AC line | J9, Line tab | [2][sheet 2] | [M16] |
| <span class="ref ref-l">A6</span> | AC_N | AC line | J10, Neutral tab | [2][sheet 2] | [M16] |
| <span class="ref ref-p">A7</span> | PFC feedback | PGND | U301 pin 6 | [3][sheet 3] | [M20] |
| <span class="ref ref-p">A8</span> | Q11 gate | PGND | Q11, square joint | [2][sheet 2] |   |
| <span class="ref ref-p">A9</span> | Q11 drain | PGND | Q11, middle leg | [2][sheet 2] |   |
| <span class="ref ref-p">A10</span> | LINE_OK | PGND | U303, leg next to C13 | [4][sheet 4] | [M21] |
| <span class="ref ref-p">A11</span> | Relay coil | PGND | D1, right end: Q2 drain | [4][sheet 4] |   |

- **[A5] to [A6] is the AC line.** Meter only, both leads on the marked joints. J9 and J10 are the tabs of the line wires. Which one is the hot side depends on the outlet and the wiring, so treat both as hot.
- [A4] is the current sense side of the bridge. It is below PGND by 0.05 V per ampere.
- [A9] swings between 0 and 400 V at about 70 kHz. Differential probe only.

## Board A, 400 V side: buck stage A and the 12 V half-bridge

Mains board 005-446/005-445 Rev 6, solder side. Schematic sheets [5][sheet 5], [6][sheet 6], [7][sheet 7], [10][sheet 10].

<div class="photo" markdown="span">[![Test points: Board A, 400 V side: buck stage A and the 12 V half-bridge](images/test-points/board-a-400v.jpg){ width="1648" height="1580" }](images/test-points/board-a-400v.jpg)<a id="a12" class="pt" style="left:60.99%;top:9.15%"></a><a id="a13" class="pt" style="left:60.99%;top:11.9%"></a><a id="a14" class="pt" style="left:60.99%;top:14.64%"></a><a id="a15" class="pt" style="left:29.25%;top:89.68%"></a><a id="a16" class="pt" style="left:29.25%;top:86.26%"></a><a id="a17" class="pt" style="left:36.78%;top:86.26%"></a><a id="a18" class="pt" style="left:36.78%;top:84.55%"></a><a id="a19" class="pt" style="left:36.78%;top:89.76%"></a><a id="a20" class="pt" style="left:49.18%;top:60.47%"></a><a id="a21" class="pt" style="left:26.21%;top:30.06%"></a><a id="a22" class="pt" style="left:32.64%;top:30.56%"></a><a id="a23" class="pt" style="left:45.43%;top:30.56%"></a><a id="a24" class="pt" style="left:51.95%;top:30.56%"></a><a id="a25" class="pt" style="left:69.38%;top:9.75%"></a><a id="a26" class="pt" style="left:71.85%;top:9.75%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-p">A12</span> | VCC_PRI | PGND | J506 pin 7 | [10][sheet 10] | [M19] |
| <span class="ref ref-p">A13</span> | SHDN_A | PGND | J506 pin 6 | [10][sheet 10] | [M23] |
| <span class="ref ref-p">A14</span> | PGND | PGND | J506 pin 5 | [10][sheet 10] | [M19], [M22], [M23] |
| <span class="ref ref-p">A15</span> | VREF_A | PGND | U502 pin 8 | [5][sheet 5] | [M22] |
| <span class="ref ref-p">A16</span> | Buck A gate drive | PGND | U502 pin 6 | [5][sheet 5] |   |
| <span class="ref ref-p">A17</span> | Buck A current | PGND | U502 pin 3 | [5][sheet 5] |   |
| <span class="ref ref-p">A18</span> | Buck A ramp | PGND | U502 pin 4 | [5][sheet 5] |   |
| <span class="ref ref-p">A19</span> | Buck A COMP | PGND | U502 pin 1 | [5][sheet 5] |   |
| <span class="ref ref-p">A20</span> | Q10 drain | PGND | Q10, middle leg | [5][sheet 5] |   |
| <span class="ref ref-h">A21</span> | HB_NEG_A | floating | Q9 source | [7][sheet 7] | [M25] |
| <span class="ref ref-h">A22</span> | Q9 gate | floating | Q9, square joint | [7][sheet 7] |   |
| <span class="ref ref-h">A23</span> | HB_MID | floating | Q8 source | [7][sheet 7] |   |
| <span class="ref ref-h">A24</span> | Q8 gate | floating | Q8, square joint | [7][sheet 7] |   |
| <span class="ref ref-p">A25</span> | HB_HO | PGND | Isolator header, pin 1 | [7][sheet 7] |   |
| <span class="ref ref-p">A26</span> | HB_LO | PGND | Isolator header, pin 2 | [7][sheet 7] |   |

- **[A21] to [A24] float.** Their reference is the source of the same transistor: [A22] to [A21], [A24] to [A23]. Differential probe on the 1/20 range.
- [A14] is the short PGND lead for this area.
- [A15] to [A19] are chip pins. Solder a thin insulated wire to the pin or to the part it leads to, and tape it down.

## Board A, 12 V output

Mains board 005-446/005-445 Rev 6, solder side. Schematic sheets [8][sheet 8], [9][sheet 9], [10][sheet 10].

<div class="photo" markdown="span">[![Test points: Board A, 12 V output](images/test-points/board-a-output.jpg){ width="1635" height="1161" }](images/test-points/board-a-output.jpg)<a id="a27" class="pt" style="left:67.99%;top:64.96%"></a><a id="a28" class="pt" style="left:61.43%;top:64.96%"></a><a id="a29" class="pt" style="left:40.14%;top:68.84%"></a><a id="a30" class="pt" style="left:21.77%;top:58.71%"></a><a id="a31" class="pt" style="left:54.51%;top:19.42%"></a><a id="a32" class="pt" style="left:36.96%;top:31.43%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">A27</span> | +12V | GND | J3 pin 1, square joint | [10][sheet 10] | [M7] |
| <span class="ref ref-g">A28</span> | GND | GND | J3 pin 2 | [10][sheet 10] | [M7] |
| <span class="ref ref-g">A29</span> | Q3 gate | GND | R516, end next to Q3 | [8][sheet 8] |   |
| <span class="ref ref-g">A30</span> | Q3 drain | GND | Transformer joint next to R517 | [8][sheet 8] |   |
| <span class="ref ref-g">A31</span> | Q5 gate | GND | Q5, corner leg next to Q6 | [8][sheet 8] |   |
| <span class="ref ref-g">A32</span> | Q5 drain | GND | Transformer joint next to Q5 | [8][sheet 8] |   |

- [A27] and [A28] are the 12 V output at J3. The load resistors go on this connector too.
- [A31] is a chip leg between two transistors: fix the wire with tape so that it cannot move to the next leg.

## Board B, 400 V side: standby supply, buck stage and half-bridge

HV board 005-455/005-454 Rev 8, solder side. Schematic sheets [11][sheet 11], [13][sheet 13], [14][sheet 14], [15][sheet 15], [16][sheet 16], [23][sheet 23].

<div class="photo" markdown="span">[![Test points: Board B, 400 V side: standby supply, buck stage and half-bridge](images/test-points/board-b-400v.jpg){ width="1664" height="1759" }](images/test-points/board-b-400v.jpg)<a id="b1" class="pt" style="left:54.69%;top:79.76%"></a><a id="b2" class="pt" style="left:75.38%;top:79.76%"></a><a id="b3" class="pt" style="left:76.5%;top:90.36%"></a><a id="b4" class="pt" style="left:73.7%;top:90.36%"></a><a id="b5" class="pt" style="left:45.62%;top:84.0%"></a><a id="b6" class="pt" style="left:37.11%;top:78.85%"></a><a id="b7" class="pt" style="left:37.11%;top:75.51%"></a><a id="b8" class="pt" style="left:45.33%;top:75.51%"></a><a id="b9" class="pt" style="left:45.33%;top:73.81%"></a><a id="b10" class="pt" style="left:35.12%;top:59.31%"></a><a id="b11" class="pt" style="left:30.23%;top:38.78%"></a><a id="b12" class="pt" style="left:29.92%;top:45.53%"></a><a id="b13" class="pt" style="left:30.43%;top:22.19%"></a><a id="b14" class="pt" style="left:30.23%;top:28.85%"></a><a id="b15" class="pt" style="left:24.66%;top:90.77%"></a><a id="b16" class="pt" style="left:24.75%;top:88.07%"></a><a id="b17" class="pt" style="left:24.95%;top:82.67%"></a><a id="b18" class="pt" style="left:25.24%;top:74.57%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-p">B1</span> | PGND | PGND | C8 minus | [14][sheet 14] | [M22], [M23], [M24] |
| <span class="ref ref-p">B2</span> | BULK_400V | PGND | C8 plus | [14][sheet 14] | [M26] |
| <span class="ref ref-p">B3</span> | VCC_PRI | PGND | J5 pin 7 | [11][sheet 11] |   |
| <span class="ref ref-p">B4</span> | SHDN_A | PGND | J5 pin 6 | [11][sheet 11] | same net as [A13] |
| <span class="ref ref-p">B5</span> | U1 drain | PGND | U1 pin 5 | [13][sheet 13] |   |
| <span class="ref ref-p">B6</span> | VREF_B | PGND | U6 pin 8 | [14][sheet 14] | [M22] |
| <span class="ref ref-p">B7</span> | Buck B gate drive | PGND | U6 pin 6 | [14][sheet 14] |   |
| <span class="ref ref-p">B8</span> | Buck B current | PGND | U6 pin 3 | [14][sheet 14] |   |
| <span class="ref ref-p">B9</span> | Buck B ramp | PGND | U6 pin 4 | [14][sheet 14] |   |
| <span class="ref ref-p">B10</span> | Q1 drain | PGND | Q1, middle leg | [14][sheet 14] |   |
| <span class="ref ref-h">B11</span> | Q2 gate | floating | Q2, square joint | [16][sheet 16] |   |
| <span class="ref ref-h">B12</span> | HB_NEG_B | floating | Q2 source | [16][sheet 16] | [M26] |
| <span class="ref ref-h">B13</span> | Q3 gate | floating | Q3, square joint | [16][sheet 16] |   |
| <span class="ref ref-h">B14</span> | HB_SW_B | floating | Q3 source | [16][sheet 16] |   |
| <span class="ref ref-p">B15</span> | HB_B_HO | PGND | Supervisor J2 pin 3 | [11][sheet 11] |   |
| <span class="ref ref-p">B16</span> | HB_B_LO | PGND | Supervisor J2 pin 4 | [11][sheet 11] |   |
| <span class="ref ref-p">B17</span> | BULK_SENSE | PGND | Supervisor J2 pin 6 | [11][sheet 11] | [M24] |
| <span class="ref ref-p">B18</span> | SHDN_B | PGND | Supervisor J2 pin 9 | [11][sheet 11] | [M23] |

- **[B11] to [B14] float.** Measure [B11] to [B12] and [B13] to [B14] with the differential probe, 1/20 range.
- [B5] peaks well above 400 V. Differential probe only, never a 10x probe.
- [B10] swings between 0 and 400 V. Differential probe only.

## Board B, output side: 40 V, 60 V and HV drive

HV board 005-455/005-454 Rev 8, solder side. Schematic sheets [17][sheet 17], [18][sheet 18], [19][sheet 19], [26][sheet 26].

<div class="photo" markdown="span">[![Test points: Board B, output side: 40 V, 60 V and HV drive](images/test-points/board-b-output.jpg){ width="1940" height="1451" }](images/test-points/board-b-output.jpg)<a id="b19" class="pt" style="left:20.31%;top:44.65%"></a><a id="b20" class="pt" style="left:20.31%;top:26.77%"></a><a id="b21" class="pt" style="left:20.31%;top:62.77%"></a><a id="b22" class="pt" style="left:20.31%;top:35.88%"></a><a id="b23" class="pt" style="left:20.31%;top:54.12%"></a><a id="b24" class="pt" style="left:43.3%;top:37.75%"></a><a id="b25" class="pt" style="left:48.72%;top:37.99%"></a><a id="b26" class="pt" style="left:60.5%;top:13.08%"></a><a id="b27" class="pt" style="left:60.6%;top:18.94%"></a><a id="b28" class="pt" style="left:60.79%;top:30.67%"></a><a id="b29" class="pt" style="left:60.94%;top:39.47%"></a><a id="b30" class="pt" style="left:35.87%;top:94.68%"></a><a id="b31" class="pt" style="left:57.99%;top:94.68%"></a><a id="b32" class="pt" style="left:13.92%;top:97.48%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">B19</span> | GND | GND | T1 center tap | [17][sheet 17] |   |
| <span class="ref ref-g">B20</span> | D1 anode | GND | T1 end joint next to C52 | [17][sheet 17] |   |
| <span class="ref ref-g">B21</span> | D1 anode | GND | T1 end joint next to C51 | [17][sheet 17] |   |
| <span class="ref ref-g">B22</span> | D2 anode | GND | T1, next to R81 | [17][sheet 17] |   |
| <span class="ref ref-g">B23</span> | D2 anode | GND | T1, next to R80 | [17][sheet 17] |   |
| <span class="ref ref-g">B24</span> | +60V | GND | C4 plus, square joint | [17][sheet 17] | [M9] |
| <span class="ref ref-g">B25</span> | GND | GND | C4 minus | [17][sheet 17] | [M9], [M11], [M14] |
| <span class="ref ref-g">B26</span> | LINE | GND | HV control J1 pin 11 | [19][sheet 19] | [M11] |
| <span class="ref ref-g">B27</span> | I_SEN | GND | HV control J1 pin 9 | [19][sheet 19] |   |
| <span class="ref ref-g">B28</span> | LVG, to Q5 gate | GND | HV control J1 pin 5 | [19][sheet 19] |   |
| <span class="ref ref-g">B29</span> | HVG, to Q6 gate | GND | HV control J1 pin 2 | [19][sheet 19] |   |
| <span class="ref ref-g">B30</span> | HV_SW | GND | HV transformer joint next to R18 | [18][sheet 18] |   |
| <span class="ref ref-g">B31</span> | HV primary, C1 end | GND | HV transformer joint next to R11 | [18][sheet 18] |   |
| <span class="ref ref-g">B32</span> | HV_RTN | GND | Pad of the white wire | [18][sheet 18] | [M14] |

- **The HV transformer is next to [B30] and [B31].** Keep test leads flat on the board and away from the red output wire.
- [B32] is safe to measure only with the HV return connected. If the return opens, this pad goes to kilovolts.
- [B28] and [B29] go to the gates through the gate resistors.

## Board B, control end

HV board 005-455/005-454 Rev 8, solder side. Schematic sheets [13][sheet 13], [17][sheet 17], [20][sheet 20], [21][sheet 21], [24][sheet 24], [27][sheet 27].

<div class="photo" markdown="span">[![Test points: Board B, control end](images/test-points/board-b-control-end.jpg){ width="1776" height="1344" }](images/test-points/board-b-control-end.jpg)<a id="b33" class="pt" style="left:38.44%;top:49.56%"></a><a id="b34" class="pt" style="left:19.48%;top:42.24%"></a><a id="b35" class="pt" style="left:19.48%;top:21.67%"></a><a id="b36" class="pt" style="left:63.65%;top:86.19%"></a><a id="b37" class="pt" style="left:59.88%;top:86.31%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">B33</span> | GND | GND | Round joint next to C29 | [13][sheet 13] | [M1], [M2], [M6], [M10] |
| <span class="ref ref-g">B34</span> | PGO | GND | Supervisor J1 pin 7 | [20][sheet 20] | [M6] |
| <span class="ref ref-g">B35</span> | I40_MON | GND | Supervisor J1 pin 11 | [11][sheet 11] | [M10] |
| <span class="ref ref-g">B36</span> | +12V_STBY | GND | DC-DC socket pin 8 | [11][sheet 11] | [M1] |
| <span class="ref ref-g">B37</span> | +5V | GND | DC-DC socket pin 9 | [11][sheet 11] | [M2] |

- [B33] is the ground lead for the supervisor and DC-DC points.
- [B34] and [B35] are pins of the soldered supervisor board. Pin 1 is at the lower end of the row, pin 16 at the upper end.

## Board B, ribbon connector J3

HV board 005-455/005-454 Rev 8, solder side. Schematic sheet [12][sheet 12].

<div class="photo" markdown="span">[![Test points: Board B, ribbon connector J3](images/test-points/ribbon.jpg){ width="2024" height="783" }](images/test-points/ribbon.jpg)<a id="ribbon-1" class="pt" style="left:94.21%;top:56.51%"></a><a id="ribbon-3" class="pt" style="left:88.21%;top:56.8%"></a><a id="ribbon-6" class="pt" style="left:79.6%;top:40.06%"></a><a id="ribbon-12" class="pt" style="left:61.55%;top:40.93%"></a><a id="ribbon-13" class="pt" style="left:58.17%;top:58.26%"></a><a id="ribbon-14" class="pt" style="left:55.53%;top:41.22%"></a><a id="ribbon-15" class="pt" style="left:52.16%;top:58.55%"></a><a id="ribbon-16" class="pt" style="left:49.51%;top:41.51%"></a><a id="ribbon-17" class="pt" style="left:46.15%;top:58.84%"></a><a id="ribbon-18" class="pt" style="left:43.49%;top:41.8%"></a><a id="ribbon-24" class="pt" style="left:25.44%;top:42.68%"></a><a id="ribbon-25" class="pt" style="left:22.12%;top:60.01%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">Ribbon 1</span> | HV_I_MON | GND | Ribbon J3 pin 1 | [12][sheet 12] | [M15] |
| <span class="ref ref-g">Ribbon 3</span> | +3V3 | GND | Ribbon J3 pin 3 | [12][sheet 12] | [M3] |
| <span class="ref ref-g">Ribbon 6</span> | GND | GND | Ribbon J3 pin 6 | [12][sheet 12] | [M3], [M4], [M5], [M7], [M8], [M15] |
| <span class="ref ref-g">Ribbon 12</span> | LASER_ON | GND | Ribbon J3 pin 12 | [12][sheet 12] |   |
| <span class="ref ref-g">Ribbon 13</span> | LASER_PWM | GND | Ribbon J3 pin 13 | [12][sheet 12] |   |
| <span class="ref ref-g">Ribbon 14</span> | HV_OK | GND | Ribbon J3 pin 14 | [12][sheet 12] | [M4] |
| <span class="ref ref-g">Ribbon 15</span> | PS_TEMP | GND | Ribbon J3 pin 15 | [12][sheet 12] | [M5] |
| <span class="ref ref-g">Ribbon 16</span> | HV_EN | GND | Ribbon J3 pin 16 | [12][sheet 12] |   |
| <span class="ref ref-g">Ribbon 17</span> | 12V_EN | GND | Ribbon J3 pin 17 | [12][sheet 12] |   |
| <span class="ref ref-g">Ribbon 18</span> | +12V | GND | Ribbon J3 pin 18 | [12][sheet 12] | [M7] |
| <span class="ref ref-g">Ribbon 24</span> | 40V_EN | GND | Ribbon J3 pin 24 | [12][sheet 12] |   |
| <span class="ref ref-g">Ribbon 25</span> | +40V_OUT | GND | Ribbon J3 pin 25 | [12][sheet 12] | [M8] |

- Upper row: even pins, pin 2 on the right, pin 30 on the left. Lower row: odd pins, pin 1 is the square joint on the right.
- Pins 25 to 27 carry the 40 V next to logic pins. Never bridge two joints with a clip.

## Supervisor board

Supervisor 005-482/005-481 Rev 2, parts side. It is soldered to Board B. Schematic sheets [20][sheet 20], [21][sheet 21].

<div class="photo" markdown="span">[![Test points: Supervisor board](images/test-points/supervisor.jpg){ width="1650" height="840" }](images/test-points/supervisor.jpg)<a id="sv1" class="pt" style="left:36.52%;top:66.0%"></a><a id="sv2" class="pt" style="left:36.52%;top:69.65%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">SV1</span> | PSONB | GND | U10 pin 4 | [20][sheet 20] | [M6] |
| <span class="ref ref-g">SV2</span> | FPOB | GND | U10 pin 3 | [20][sheet 20] | [M6] |

- Pin 1 of U10 is at the lower right, and the numbers run upward on that side. The third output signal (PGO, pin 14) is easier to reach at [B34].
- The right part of this board, beyond the four optocouplers, belongs to the 400 V side.

## HV control board and DC-DC board

HV control 005-730/005-729 Rev 3 and DC-DC 005-466/005-465 Rev 4, parts side. Schematic sheets [25][sheet 25], [26][sheet 26], [27][sheet 27].

<div class="photo" markdown="span">[![Test points: HV control board](images/test-points/hv-control.jpg){ width="1403" height="840" }](images/test-points/hv-control.jpg)<a id="hc1" class="pt" style="left:39.43%;top:83.57%"></a><a id="hc2" class="pt" style="left:61.65%;top:36.43%"></a></div>

<div class="photo" markdown="span">[![Test points: DC-DC board](images/test-points/dcdc.jpg){ width="1233" height="719" }](images/test-points/dcdc.jpg)<a id="dc1" class="pt" style="left:54.36%;top:6.21%"></a></div>

| Point | Signal | Reference | Where | Sheet | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">HC1</span> | CSS | GND | U4 pin 1 | [26][sheet 26] |   |
| <span class="ref ref-g">HC2</span> | PWM voltage | GND | U2 pin 3 | [25][sheet 25] |   |
| <span class="ref ref-g">DC1</span> | Switch node | GND | L2, end next to U2 | [27][sheet 27] |   |

- [HC1] is pin 1 of U4, [HC2] is pin 3 of U2. Both boards plug into Board B, so solder the leads before you plug them in.
- [DC1] is the switch side of the coil L2, the end next to U2.
