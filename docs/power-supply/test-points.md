---
title: Test points
description: All 86 test points of the power supply on photos of the boards
---

# Test points

--8<-- "includes/supply-danger.md"

Every point that these pages name, marked on photos of the boards. The number of a point is the same in the text, the tables, the photos and the board drawings. Click a point anywhere in this manual, and its photo opens with a ring around the point. The [schematic](schematic/index.md) marks each point with a ring and the same number.

!!! danger

    Switch off, pull the plug, [discharge](safety.md#discharging) C306 and the HV output and check both with a meter before you touch a board or solder a test lead. The red, purple and orange points are connected to the AC line while the supply is plugged in.

## Colors

| Color | Reference | What to use |
|---|---|---|
| <span class="ref ref-g">Blue</span> | GND, the output ground. Tie it to earth before you clip a scope to it | Meter or 10x probe, clip on the GND point given in the table |
| <span class="ref ref-p">Red</span> | PGND, the minus side of the 400 V capacitor. It is **not** earth: it follows the AC line | Meter, or differential probe with the supply on the wall outlet. A 10x probe clip goes on PGND only when the supply runs from the isolation transformer and the GND clips are off |
| <span class="ref ref-h">Purple</span> | The point named in the list: the source of the same transistor, PGND or BULK_400V. This circuit floats on both boards | Differential probe between the two points. A meter for M25 and M26. Never a 10x probe |
| <span class="ref ref-l">Orange</span> | The other AC wire | Meter only |

On the photos blue is a light blue, easier to see on the green boards.

The hookups are on [Test equipment and hookups](test-equipment.md#three-safe-hookups), the nominal values on [Nominal voltages](voltages.md).

## Test leads

- Solder a lead before power-up, or clip to a joint, with the power off. Do not hold a probe against a joint on the 400 V side while the supply runs.
- Use wire with 600 V insulation for the red and purple points. Keep leads short, about 100 mm, and twist each signal lead with its reference lead.
- Fix every lead with polyimide tape so that a pull on the probe does not lift the pad. Look for solder bridges before you switch on.
- Connect the reference lead first and take it off last.
- If a point cannot be reached with the boards mounted, solder the lead first and lead it out before you put the board back.

The photos show the board revisions named under each heading. If a number or revision differs on your board, the points can be in other places, so check each one against the schematic and with a continuity test.

## Board A, AC input side

Mains board 005-446/005-445 Rev 6, bottom side. Schematic sheets [2][sheet 2], [3][sheet 3], [4][sheet 4].

<div class="photo" markdown="span">[![Test points: Board A, AC input side](images/test-points/board-a-input.jpg){ width="1400" height="661" }](images/test-points/board-a-input.jpg)<a id="a1" class="pt" style="left:69.21%;top:29.28%"></a><a id="a2" class="pt" style="left:69.21%;top:47.51%"></a><a id="a3" class="pt" style="left:23.85%;top:74.85%"></a><a id="a4" class="pt" style="left:45.92%;top:74.5%"></a><a id="a5" class="pt" style="left:17.26%;top:73.91%"></a><a id="a6" class="pt" style="left:11.89%;top:73.91%"></a><a id="a7" class="pt" style="left:89.1%;top:29.64%"></a><a id="a8" class="pt" style="left:63.96%;top:72.25%"></a><a id="a9" class="pt" style="left:66.08%;top:65.03%"></a><a id="a10" class="pt" style="left:45.11%;top:20.36%"></a><a id="a11" class="pt" style="left:65.75%;top:11.52%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-p">A1</span> | PGND | C306 minus | [2][sheet 2] | PGND | [M17], [M18], [M20], [M21] |
| <span class="ref ref-p">A2</span> | BULK_400V | C306 plus | [2][sheet 2] | PGND | [M18], [M25] |
| <span class="ref ref-p">A3</span> | VRECT | BR1, plus leg | [2][sheet 2] | PGND | [M17] |
| <span class="ref ref-p">A4</span> | RECT_NEG | BR1, minus leg | [2][sheet 2] | PGND |   |
| <span class="ref ref-l">A5</span> | AC_L | J9, Line tab | [2][sheet 2] | AC line | [M16] |
| <span class="ref ref-l">A6</span> | AC_N | J10, Neutral tab | [2][sheet 2] | AC line | [M16] |
| <span class="ref ref-p">A7</span> | PFC feedback | U301 pin 6 | [3][sheet 3] | PGND | [M20] |
| <span class="ref ref-p">A8</span> | Q11 gate | Q11, square joint | [2][sheet 2] | PGND |   |
| <span class="ref ref-p">A9</span> | Q11 drain | Q11, middle leg | [2][sheet 2] | PGND |   |
| <span class="ref ref-p">A10</span> | LINE_OK | U303, leg next to C13 | [4][sheet 4] | PGND | [M21] |
| <span class="ref ref-p">A11</span> | Relay coil | D1, right end: Q2 drain | [4][sheet 4] | PGND |   |

- **[A5] to [A6] is the AC line.** Meter only, both leads on the marked joints. J9 and J10 are the tabs of the line wires. Which one is the hot side depends on the outlet and the wiring, so treat both as hot.
- [A4] is the current sense side of the bridge. It is below PGND by 0.05 V per ampere.
- [A9] swings between 0 and 400 V at about 70 kHz. Differential probe only.

## Board A, 400 V side: buck stage A and the 12 V half-bridge

Mains board 005-446/005-445 Rev 6, bottom side. Schematic sheets [5][sheet 5], [6][sheet 6], [7][sheet 7], [10][sheet 10].

<div class="photo" markdown="span">[![Test points: Board A, 400 V side: buck stage A and the 12 V half-bridge](images/test-points/board-a-400v.jpg){ width="1400" height="2027" }](images/test-points/board-a-400v.jpg)<a id="a12" class="pt" style="left:65.91%;top:4.63%"></a><a id="a13" class="pt" style="left:65.91%;top:7.51%"></a><a id="a14" class="pt" style="left:65.91%;top:10.39%"></a><a id="a15" class="pt" style="left:15.58%;top:89.15%"></a><a id="a16" class="pt" style="left:15.58%;top:85.56%"></a><a id="a17" class="pt" style="left:27.53%;top:85.56%"></a><a id="a18" class="pt" style="left:27.53%;top:83.77%"></a><a id="a19" class="pt" style="left:27.53%;top:89.24%"></a><a id="a20" class="pt" style="left:47.19%;top:58.49%"></a><a id="a21" class="pt" style="left:10.77%;top:26.57%"></a><a id="a22" class="pt" style="left:20.97%;top:27.1%"></a><a id="a23" class="pt" style="left:41.25%;top:27.1%"></a><a id="a24" class="pt" style="left:51.58%;top:27.1%"></a><a id="a25" class="pt" style="left:79.21%;top:5.25%"></a><a id="a26" class="pt" style="left:83.13%;top:5.25%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-p">A12</span> | VCC_PRI | J506 pin 7 | [10][sheet 10] | PGND | [M19] |
| <span class="ref ref-p">A13</span> | SHDN_A | J506 pin 6 | [10][sheet 10] | PGND | [M23] |
| <span class="ref ref-p">A14</span> | PGND | J506 pin 5 | [10][sheet 10] | PGND | [M19], [M22], [M23] |
| <span class="ref ref-p">A15</span> | VREF_A | U502 pin 8 | [5][sheet 5] | PGND | [M22] |
| <span class="ref ref-p">A16</span> | Buck A gate drive | U502 pin 6 | [5][sheet 5] | PGND |   |
| <span class="ref ref-p">A17</span> | Buck A current | U502 pin 3 | [5][sheet 5] | PGND |   |
| <span class="ref ref-p">A18</span> | Buck A ramp | U502 pin 4 | [5][sheet 5] | PGND |   |
| <span class="ref ref-p">A19</span> | Buck A COMP | U502 pin 1 | [5][sheet 5] | PGND |   |
| <span class="ref ref-p">A20</span> | Q10 drain | Q10, middle leg | [5][sheet 5] | PGND |   |
| <span class="ref ref-h">A21</span> | HB_NEG_A | Q9 source | [7][sheet 7] | floating | [M25] |
| <span class="ref ref-h">A22</span> | Q9 gate | Q9, square joint | [7][sheet 7] | floating |   |
| <span class="ref ref-h">A23</span> | HB_MID | Q8 source | [7][sheet 7] | floating |   |
| <span class="ref ref-h">A24</span> | Q8 gate | Q8, square joint | [7][sheet 7] | floating |   |
| <span class="ref ref-p">A25</span> | HB_HO | Isolator header, pin 1 | [7][sheet 7] | PGND |   |
| <span class="ref ref-p">A26</span> | HB_LO | Isolator header, pin 2 | [7][sheet 7] | PGND |   |

- **[A21] to [A24] float.** Their reference is the source of the same transistor: [A22] to [A21], [A24] to [A23]. Differential probe on the 1/20 range.
- [A14] is the short PGND lead for this area.
- [A15] to [A19] are chip pins. Solder a thin insulated wire to the pin or to the part it leads to, and tape it down.

## Board A, 12 V output

Mains board 005-446/005-445 Rev 6, bottom side. Schematic sheets [8][sheet 8], [9][sheet 9], [10][sheet 10].

<div class="photo" markdown="span">[![Test points: Board A, 12 V output](images/test-points/board-a-output.jpg){ width="1400" height="1376" }](images/test-points/board-a-output.jpg)<a id="a27" class="pt" style="left:74.9%;top:64.96%"></a><a id="a28" class="pt" style="left:65.8%;top:64.96%"></a><a id="a29" class="pt" style="left:36.34%;top:68.84%"></a><a id="a30" class="pt" style="left:10.91%;top:58.71%"></a><a id="a31" class="pt" style="left:56.23%;top:19.42%"></a><a id="a32" class="pt" style="left:31.94%;top:31.43%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">A27</span> | +12V | J3 pin 1, square joint | [10][sheet 10] | GND | [M7] |
| <span class="ref ref-g">A28</span> | GND | J3 pin 2 | [10][sheet 10] | GND | [M7] |
| <span class="ref ref-g">A29</span> | Q3 gate | R516, end next to Q3 | [8][sheet 8] | GND |   |
| <span class="ref ref-g">A30</span> | Q3 drain | Transformer joint next to R517 | [8][sheet 8] | GND |   |
| <span class="ref ref-g">A31</span> | Q5 gate | Q5, corner leg next to Q6 | [8][sheet 8] | GND |   |
| <span class="ref ref-g">A32</span> | Q5 drain | Transformer joint next to Q5 | [8][sheet 8] | GND |   |

- [A27] and [A28] are the 12 V output at J3. The load resistors go on this connector too.
- [A31] is a chip leg between two transistors: fix the wire with tape so that it cannot move to the next leg.

## Board B, 400 V side: standby supply, buck stage and half-bridge

HV board 005-455/005-454 Rev 8, bottom side. Schematic sheets [11][sheet 11], [13][sheet 13], [14][sheet 14], [15][sheet 15], [16][sheet 16], [23][sheet 23].

<div class="photo" markdown="span">[![Test points: Board B, 400 V side: standby supply, buck stage and half-bridge](images/test-points/board-b-400v.jpg){ width="1400" height="2278" }](images/test-points/board-b-400v.jpg)<a id="b1" class="pt" style="left:55.78%;top:79.73%"></a><a id="b2" class="pt" style="left:87.63%;top:79.73%"></a><a id="b3" class="pt" style="left:89.36%;top:90.34%"></a><a id="b4" class="pt" style="left:85.04%;top:90.34%"></a><a id="b5" class="pt" style="left:41.82%;top:83.97%"></a><a id="b6" class="pt" style="left:28.72%;top:78.82%"></a><a id="b7" class="pt" style="left:28.72%;top:75.49%"></a><a id="b8" class="pt" style="left:41.38%;top:75.49%"></a><a id="b9" class="pt" style="left:41.38%;top:73.79%"></a><a id="b10" class="pt" style="left:25.66%;top:59.3%"></a><a id="b11" class="pt" style="left:18.13%;top:38.77%"></a><a id="b12" class="pt" style="left:17.66%;top:45.51%"></a><a id="b13" class="pt" style="left:18.44%;top:22.19%"></a><a id="b14" class="pt" style="left:18.13%;top:28.84%"></a><a id="b15" class="pt" style="left:9.55%;top:90.75%"></a><a id="b16" class="pt" style="left:9.7%;top:88.05%"></a><a id="b17" class="pt" style="left:10.0%;top:82.65%"></a><a id="b18" class="pt" style="left:10.45%;top:74.55%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-p">B1</span> | PGND | C8 minus | [14][sheet 14] | PGND | [M22], [M23], [M24] |
| <span class="ref ref-p">B2</span> | BULK_400V | C8 plus | [14][sheet 14] | PGND | [M26] |
| <span class="ref ref-p">B3</span> | VCC_PRI | J5 pin 7 | [11][sheet 11] | PGND |   |
| <span class="ref ref-p">B4</span> | SHDN_A | J5 pin 6 | [11][sheet 11] | PGND | same net as [A13] |
| <span class="ref ref-p">B5</span> | U1 drain | U1 pin 5 | [13][sheet 13] | PGND |   |
| <span class="ref ref-p">B6</span> | VREF_B | U6 pin 8 | [14][sheet 14] | PGND | [M22] |
| <span class="ref ref-p">B7</span> | Buck B gate drive | U6 pin 6 | [14][sheet 14] | PGND |   |
| <span class="ref ref-p">B8</span> | Buck B current | U6 pin 3 | [14][sheet 14] | PGND |   |
| <span class="ref ref-p">B9</span> | Buck B ramp | U6 pin 4 | [14][sheet 14] | PGND |   |
| <span class="ref ref-p">B10</span> | Q1 drain | Q1, middle leg | [14][sheet 14] | PGND |   |
| <span class="ref ref-h">B11</span> | Q2 gate | Q2, square joint | [16][sheet 16] | floating |   |
| <span class="ref ref-h">B12</span> | HB_NEG_B | Q2 source | [16][sheet 16] | floating | [M26] |
| <span class="ref ref-h">B13</span> | Q3 gate | Q3, square joint | [16][sheet 16] | floating |   |
| <span class="ref ref-h">B14</span> | HB_SW_B | Q3 source | [16][sheet 16] | floating |   |
| <span class="ref ref-p">B15</span> | HB_B_HO | Supervisor J2 pin 3 | [11][sheet 11] | PGND |   |
| <span class="ref ref-p">B16</span> | HB_B_LO | Supervisor J2 pin 4 | [11][sheet 11] | PGND |   |
| <span class="ref ref-p">B17</span> | BULK_SENSE | Supervisor J2 pin 6 | [11][sheet 11] | PGND | [M24] |
| <span class="ref ref-p">B18</span> | SHDN_B | Supervisor J2 pin 9 | [11][sheet 11] | PGND | [M23] |

- **[B11] to [B14] float.** Measure [B11] to [B12] and [B13] to [B14] with the differential probe, 1/20 range.
- [B5] peaks well above 400 V. Differential probe only, never a 10x probe.
- [B10] swings between 0 and 400 V. Differential probe only.

## Board B, output side: 40 V, 60 V and HV drive

HV board 005-455/005-454 Rev 8, bottom side. Schematic sheets [17][sheet 17], [18][sheet 18], [19][sheet 19], [26][sheet 26].

<div class="photo" markdown="span">[![Test points: Board B, output side: 40 V, 60 V and HV drive](images/test-points/board-b-output.jpg){ width="1400" height="1497" }](images/test-points/board-b-output.jpg)<a id="b19" class="pt" style="left:11.42%;top:44.64%"></a><a id="b20" class="pt" style="left:11.42%;top:26.76%"></a><a id="b21" class="pt" style="left:11.42%;top:62.75%"></a><a id="b22" class="pt" style="left:11.42%;top:35.88%"></a><a id="b23" class="pt" style="left:11.42%;top:54.11%"></a><a id="b24" class="pt" style="left:44.29%;top:37.75%"></a><a id="b25" class="pt" style="left:52.04%;top:37.98%"></a><a id="b26" class="pt" style="left:68.88%;top:13.07%"></a><a id="b27" class="pt" style="left:69.02%;top:18.94%"></a><a id="b28" class="pt" style="left:69.3%;top:30.67%"></a><a id="b29" class="pt" style="left:69.51%;top:39.46%"></a><a id="b30" class="pt" style="left:33.66%;top:94.66%"></a><a id="b31" class="pt" style="left:65.29%;top:94.66%"></a><a id="b32" class="pt" style="left:2.29%;top:97.46%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">B19</span> | GND | T1 center tap | [17][sheet 17] | GND |   |
| <span class="ref ref-g">B20</span> | D1 anode | T1 end joint next to C52 | [17][sheet 17] | GND |   |
| <span class="ref ref-g">B21</span> | D1 anode | T1 end joint next to C51 | [17][sheet 17] | GND |   |
| <span class="ref ref-g">B22</span> | D2 anode | T1, next to R81 | [17][sheet 17] | GND |   |
| <span class="ref ref-g">B23</span> | D2 anode | T1, next to R80 | [17][sheet 17] | GND |   |
| <span class="ref ref-g">B24</span> | +60V | C4 plus, square joint | [17][sheet 17] | GND | [M9] |
| <span class="ref ref-g">B25</span> | GND | C4 minus | [17][sheet 17] | GND | [M9], [M11], [M14] |
| <span class="ref ref-g">B26</span> | LINE | HV control J1 pin 11 | [19][sheet 19] | GND | [M11] |
| <span class="ref ref-g">B27</span> | I_SEN | HV control J1 pin 9 | [19][sheet 19] | GND |   |
| <span class="ref ref-g">B28</span> | LVG, to Q5 gate | HV control J1 pin 5 | [19][sheet 19] | GND |   |
| <span class="ref ref-g">B29</span> | HVG, to Q6 gate | HV control J1 pin 2 | [19][sheet 19] | GND |   |
| <span class="ref ref-g">B30</span> | HV_SW | HV transformer joint next to R18 | [18][sheet 18] | GND |   |
| <span class="ref ref-g">B31</span> | HV primary, C1 end | HV transformer joint next to R11 | [18][sheet 18] | GND |   |
| <span class="ref ref-g">B32</span> | HV_RTN | Pad of the white wire | [18][sheet 18] | GND | [M14] |

- **The HV transformer is next to [B30] and [B31].** Keep test leads flat on the board and away from the red output wire.
- [B32] is safe to measure only with the HV return connected. If the return opens, this pad goes to kilovolts.
- [B28] and [B29] go to the gates through the gate resistors.

## Board B, control end

HV board 005-455/005-454 Rev 8, bottom side. Schematic sheets [13][sheet 13], [17][sheet 17], [20][sheet 20], [21][sheet 21], [24][sheet 24], [27][sheet 27].

<div class="photo" markdown="span">[![Test points: Board B, control end](images/test-points/board-b-control-end.jpg){ width="1400" height="1265" }](images/test-points/board-b-control-end.jpg)<a id="b33" class="pt" style="left:29.62%;top:49.56%"></a><a id="b34" class="pt" style="left:6.99%;top:42.24%"></a><a id="b35" class="pt" style="left:6.99%;top:21.67%"></a><a id="b36" class="pt" style="left:59.71%;top:86.19%"></a><a id="b37" class="pt" style="left:55.21%;top:86.31%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">B33</span> | GND | Round joint next to C29 | [13][sheet 13] | GND | [M1], [M2], [M6], [M10] |
| <span class="ref ref-g">B34</span> | PGO | Supervisor J1 pin 7 | [20][sheet 20] | GND | [M6] |
| <span class="ref ref-g">B35</span> | I40_MON | Supervisor J1 pin 11 | [11][sheet 11] | GND | [M10] |
| <span class="ref ref-g">B36</span> | +12V_STBY | DC-DC socket pin 8 | [11][sheet 11] | GND | [M1] |
| <span class="ref ref-g">B37</span> | +5V | DC-DC socket pin 9 | [11][sheet 11] | GND | [M2] |

- [B33] is the ground lead for the supervisor and DC-DC points.
- [B34] and [B35] are pins of the soldered supervisor board. Pin 1 is at the lower end of the row, pin 16 at the upper end.

## Board B, ribbon connector J3

HV board 005-455/005-454 Rev 8, bottom side. Schematic sheet [12][sheet 12].

<div class="photo" markdown="span">[![Test points: Board B, ribbon connector J3](images/test-points/ribbon.jpg){ width="1400" height="453" }](images/test-points/ribbon.jpg)<a id="ribbon-1" class="pt" style="left:96.39%;top:58.14%"></a><a id="ribbon-3" class="pt" style="left:90.09%;top:58.5%"></a><a id="ribbon-6" class="pt" style="left:81.05%;top:37.48%"></a><a id="ribbon-12" class="pt" style="left:62.11%;top:38.57%"></a><a id="ribbon-13" class="pt" style="left:58.56%;top:60.33%"></a><a id="ribbon-14" class="pt" style="left:55.79%;top:38.94%"></a><a id="ribbon-15" class="pt" style="left:52.26%;top:60.7%"></a><a id="ribbon-16" class="pt" style="left:49.47%;top:39.3%"></a><a id="ribbon-17" class="pt" style="left:45.95%;top:61.06%"></a><a id="ribbon-18" class="pt" style="left:43.16%;top:39.67%"></a><a id="ribbon-24" class="pt" style="left:24.21%;top:40.76%"></a><a id="ribbon-25" class="pt" style="left:20.73%;top:62.52%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">Ribbon 1</span> | HV_I_MON | Ribbon J3 pin 1 | [12][sheet 12] | GND | [M15] |
| <span class="ref ref-g">Ribbon 3</span> | +3V3 | Ribbon J3 pin 3 | [12][sheet 12] | GND | [M3] |
| <span class="ref ref-g">Ribbon 6</span> | GND | Ribbon J3 pin 6 | [12][sheet 12] | GND | [M3], [M4], [M5], [M7], [M8], [M15] |
| <span class="ref ref-g">Ribbon 12</span> | LASER_ON | Ribbon J3 pin 12 | [12][sheet 12] | GND |   |
| <span class="ref ref-g">Ribbon 13</span> | LASER_PWM | Ribbon J3 pin 13 | [12][sheet 12] | GND |   |
| <span class="ref ref-g">Ribbon 14</span> | HV_OK | Ribbon J3 pin 14 | [12][sheet 12] | GND | [M4] |
| <span class="ref ref-g">Ribbon 15</span> | PS_TEMP | Ribbon J3 pin 15 | [12][sheet 12] | GND | [M5] |
| <span class="ref ref-g">Ribbon 16</span> | HV_EN | Ribbon J3 pin 16 | [12][sheet 12] | GND |   |
| <span class="ref ref-g">Ribbon 17</span> | 12V_EN | Ribbon J3 pin 17 | [12][sheet 12] | GND |   |
| <span class="ref ref-g">Ribbon 18</span> | +12V | Ribbon J3 pin 18 | [12][sheet 12] | GND | [M7] |
| <span class="ref ref-g">Ribbon 24</span> | 40V_EN | Ribbon J3 pin 24 | [12][sheet 12] | GND |   |
| <span class="ref ref-g">Ribbon 25</span> | +40V_OUT | Ribbon J3 pin 25 | [12][sheet 12] | GND | [M8] |

- Upper row: even pins, pin 2 on the right, pin 30 on the left. Lower row: odd pins, pin 1 is the square joint on the right.
- Pins 25 to 27 carry the 40 V next to logic pins. Never bridge two joints with a clip.

## Supervisor board

Supervisor 005-482/005-481 Rev 2, top side. It is soldered to Board B. Schematic sheets [20][sheet 20], [21][sheet 21].

<div class="photo" markdown="span">[![Test points: Supervisor board](images/test-points/supervisor.jpg){ width="1200" height="727" }](images/test-points/supervisor.jpg)<a id="sv1" class="pt" style="left:40.3%;top:66.0%"></a><a id="sv2" class="pt" style="left:40.3%;top:69.65%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">SV1</span> | PSONB | U10 pin 4 | [20][sheet 20] | GND | [M6] |
| <span class="ref ref-g">SV2</span> | FPOB | U10 pin 3 | [20][sheet 20] | GND | [M6] |

- Pin 1 of U10 is at the lower right, and the numbers run upward on that side. The third output signal (PGO, pin 14) is easier to reach at [B34].
- The right part of this board, beyond the four optocouplers, belongs to the 400 V side.

## HV control board and DC-DC board

HV control 005-730/005-729 Rev 3 and DC-DC 005-466/005-465 Rev 4, top side. Schematic sheets [25][sheet 25], [26][sheet 26], [27][sheet 27].

<div class="photo" markdown="span">[![Test points: HV control board](images/test-points/hv-control.jpg){ width="1100" height="991" }](images/test-points/hv-control.jpg)<a id="hc1" class="pt" style="left:39.06%;top:83.57%"></a><a id="hc2" class="pt" style="left:72.5%;top:36.43%"></a></div>

<div class="photo" markdown="span">[![Test points: DC-DC board](images/test-points/dcdc.jpg){ width="1000" height="782" }](images/test-points/dcdc.jpg)<a id="dc1" class="pt" style="left:68.11%;top:6.21%"></a></div>

| No. | Signal | Where | Sheet | Reference | See |
|---|---|---|---|---|---|
| <span class="ref ref-g">HC1</span> | CSS | U4 pin 1 | [26][sheet 26] | GND |   |
| <span class="ref ref-g">HC2</span> | PWM voltage | U2 pin 3 | [25][sheet 25] | GND |   |
| <span class="ref ref-g">DC1</span> | Switch node | L2, end next to U2 | [27][sheet 27] | GND |   |

- [HC1] is pin 1 of U4, [HC2] is pin 3 of U2. Both boards plug into Board B, so solder the leads before you plug them in.
- [DC1] is the switch side of the coil L2, the end next to U2.
