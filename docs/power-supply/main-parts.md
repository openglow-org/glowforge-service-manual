---
title: Main parts
description: Parts that a repair is likely to need, with their ratings
---

# Main parts

--8<-- "includes/supply-danger.md"

Parts that a repair is likely to need. Ratings are those of the marked type, from its data sheet or from the marking itself. The complete list with places is the [part finder](part-finder.md). Use the same type or one with the same or better ratings, and for safety parts the same approvals.

Click the name of a part to see it marked on the drawing of its board.

#### Mains filter 006-310

| Ref | Part | Rating | Job | Sheet |
|---|---|---|---|---|
| [FX1][F-FX1] | T12AH250V | 12 A, slow, ceramic, high breaking capacity, 250 V | Mains fuse, with leads | [28][sheet 28] |
| [CX2][F-CX2], [CX3][F-CX3] | 2.2 µF film, class X2 | 275 VAC | Across the line | [28][sheet 28] |

#### Board A, 005-446

| Ref | Part | Rating | Job | Sheet |
|---|---|---|---|---|
| [BR1][A-BR1] | GBJ2506 | 25 A, 600 V | Bridge rectifier | [2][sheet 2] |
| [Q11][A-Q11], [Q12][A-Q12] | 65C7190 | 650 V, 0.19 Ω | PFC transistors | [2][sheet 2] |
| [D302][A-D302] | C3D06060 | 6 A, 600 V, silicon carbide | PFC diode | [2][sheet 2] |
| [D301][A-D301] | 1N5406 | 3 A, 600 V | Bypass diode | [2][sheet 2] |
| [RY1][A-RY1] | 835-1A-B-C | coil 12 VDC, one closing contact | Bypasses RT1 | [2][sheet 2], [4][sheet 4] |
| [C306][A-C306] | 470 µF electrolytic | 450 V, two solder pins, on board 006-082 | Bus capacitor | [2][sheet 2] |
| [U301][A-U301] | ICE2PCS01 |   | PFC controller | [3][sheet 3] |
| [U502][A-U502] | 3843B |   | Buck controller | [5][sheet 5] |
| [Q10][A-Q10] | 6R280 | 600 V, 0.28 Ω | Buck transistor | [5][sheet 5] |
| [D501][A-D501] | C3D02060 | 2 A, 600 V, silicon carbide | Buck diode | [5][sheet 5] |
| [C502][A-C502], [C508][A-C508] | 1 µF film | 450 V | Buck input and output | [5][sheet 5] |
| [U6][A-U6] | IRS21531D |   | Half-bridge oscillator | [7][sheet 7] |
| [Q8][A-Q8], [Q9][A-Q9] | 6R280P6 | 600 V, 0.28 Ω | Half-bridge | [7][sheet 7] |
| [C27][A-C27], [C28][A-C28] | 68 nF film | 400 V | Split capacitors | [7][sheet 7] |
| [T3][A-T3] | B82804A0264 |   | Gate transformer | [7][sheet 7] |
| [Q3][A-Q3] to [Q6][A-Q6] | 031N06NS | 60 V, 3.1 mΩ | Synchronous rectifier | [8][sheet 8] |
| [C6][A-C6], [C15][A-C15] to [C19][A-C19] | 470 µF electrolytic | read it from the part | 12 V output | [8][sheet 8] |
| [U602][A-U602], [U605][A-U605] | 817B, 431 type (AB6) |   | Feedback | [6][sheet 6] |

#### Isolator 005-733

| Ref | Part | Job | Sheet |
|---|---|---|---|
| [U1][G-U1] | Si8235BB | Isolated gate driver | [9][sheet 9] |

#### Board B, 005-455

| Ref | Part | Rating | Job | Sheet |
|---|---|---|---|---|
| [U1][B-U1] | NCP1077 | 700 V transistor inside, 65 kHz | Standby controller | [13][sheet 13] |
| [D17][B-D17], [D15][B-D15], [D16][B-D16] | V10P10, SS16, ES1J | 10 A 100 V, 1 A 60 V, 1 A 600 V | Standby rectifiers and clamp | [13][sheet 13] |
| [CX2][B-CX2], [C10][B-C10] | 330 µF 16 V, 150 µF 25 V |   | Standby outputs | [13][sheet 13] |
| [U6][B-U6], [Q1][B-Q1], [D18][B-D18] | 3843B, 6R280, C3D02060 | as on Board A | Buck stage | [14][sheet 14] |
| [Q2][B-Q2], [Q3][B-Q3], [T3][B-T3] | 6R280P6, B82804A0264 | as on Board A | Half-bridge | [16][sheet 16] |
| [D1][B-D1] | STPS30150CFP | 2 x 15 A, 150 V | 60 V rectifier | [17][sheet 17] |
| [D2][B-D2] | TS40100CG | 2 x 20 A, 100 V | 40 V rectifier | [17][sheet 17] |
| [C3][B-C3], [C4][B-C4] | 470 µF | 80 V | 60 V output | [17][sheet 17] |
| [C2][B-C2], [C5][B-C5] | 330 µF, 680 µF | 63 V | 40 V output | [17][sheet 17] |
| [U4][B-U4], [U5][B-U5] | 431 type (AB6), 817B |   | Feedback | [15][sheet 15] |
| [U7][B-U7] | ZXCT1080 |   | 40 V current monitor | [17][sheet 17] |
| [Q5][B-Q5], [Q6][B-Q6] | 082N10N | 100 V, 8.2 mΩ | HV half-bridge | [18][sheet 18] |
| [C1][B-C1], [C6][B-C6] | 1 µF film (C6 \*) | 400 V (C1) | Resonant capacitors | [18][sheet 18] |
| [R6][B-R6] to [R8][B-R8] | 0.18 Ω |   | HV current sense | [18][sheet 18] |
| [U3][B-U3], [U8][B-U8] | TLV271 |   | Tube current amplifiers | [18][sheet 18] |
| [TX3][B-TX3] | 005-513, potted | 12 kV at 20 mA | HV transformer with doubler | [18][sheet 18] |

#### Supervisor 005-482

| Ref | Part | Job | Sheet |
|---|---|---|---|
| [U10][S-U10] | WT7525, version S141 | Rail monitor | [20][sheet 20] |
| [U9][S-U9], [UX5][S-UX5] | LM2901 | Enables, 40 V monitor | [21][sheet 21], [22][sheet 22] |
| [UX6][S-UX6], [U2][S-U2] | LM2903 | Bus detector, oscillator stop | [23][sheet 23] |
| [U7][S-U7] | IRS21531D | Oscillator for Board B | [23][sheet 23] |
| [U1][S-U1], [U6][S-U6], [U12][S-U12], [UX3][S-UX3] | 817B | Optocouplers across the isolation | [21][sheet 21], [23][sheet 23], [24][sheet 24] |

#### HV control 005-730

| Ref | Part | Job | Sheet |
|---|---|---|---|
| [U4][H-U4] | L6599A | Resonant controller | [26][sheet 26] |
| [U2][H-U2], [U3][H-U3], [U5][H-U5] | TLV271 | Loop, frequency shift, laser on | [25][sheet 25] |
| [U1][H-U1] | TLP293 | Loop optocoupler | [25][sheet 25] |

#### DC-DC 005-466

| Ref | Part | Job | Sheet |
|---|---|---|---|
| [U2][D-U2], [U3][D-U3] | TS30013, 78L05 | 3.3 V and 5 V | [27][sheet 27] |

#### Outside the supply

| Ref | Part | Rating | Job | Sheet |
|---|---|---|---|---|
| RX3 | 25.0 kΩ, 1 %, MP925 | 25 W on a heat sink | Series resistor in the tube return | [18][sheet 18] |

The transformers [TX1][A-TX1], [T1][B-T1] (005-516), [T2][B-T2] (005-591), the chokes [L1][B-L1] (005-567), [L4][A-L4], [L3][A-L3] and the HV assembly [TX3][B-TX3] (005-513) are made for this supply. No source for them is known.
