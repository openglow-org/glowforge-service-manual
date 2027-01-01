---
title: Schematic
description: "Schematic of the Glowforge power supply: Schematic"
---

# Schematic

--8<-- "includes/supply-danger.md"

The full circuit of the supply on 35 sheets: this cover sheet, seven block diagrams and 27 circuit sheets. The page [Test points](../test-points.md) takes the place of sheets 29 to 33: it has the photos and the list.

<span id="sheet-1"></span>

<figure markdown class="sheet">

[![Cover sheet: how the boards connect](../images/schematic/cover.svg){ loading=lazy }](../images/schematic/cover.svg)

</figure>

## Reading the sheets

- **Green line:** measured, or seen in photos.
- **Red dashed line:** inferred from the circuit or a data sheet.
- **Blue dashed line, and values with \*:** from [github.com/buxtronix/glowforge-psu](https://github.com/buxtronix/glowforge-psu), not confirmed first hand.
- **Numbers in parentheses** at a signal name are the other sheets with the same signal.
- **Ring with a number:** test point. The [photos](../test-points.md) show where it is on the board. The color gives the reference: blue GND, red PGND, purple floating, orange the other AC wire. "Pin 3" on [sheet 12] is ribbon 3 in the tables.
- **PGND** is the mains side ground: live, do not use it as a scope ground. **GND** is the output side ground.
- **A part without a value** has no marking. **?** = marking hard to read.
- **X in a part name**, such as QX1 or RX3: our own name, the board has no readable print.

A click on a sheet opens it in full size. Every sheet prints on one US Letter page, landscape.

## Sheets

| Sheet | Title |
|---|---|
| [1][sheet 1] | How the boards connect |
| [1A][sheet 1A] | Block diagram: the whole supply |
| [1B][sheet 1B] | Block diagram: AC input and 400 V stage |
| [1C][sheet 1C] | Block diagram: standby supply and low voltages |
| [1D][sheet 1D] | Block diagram: 12 V supply |
| [1E][sheet 1E] | Block diagram: 40 V and 60 V supply |
| [1F][sheet 1F] | Block diagram: supervisor, enables and shutdown |
| [1G][sheet 1G] | Block diagram: HV drive and tube current |
| [2][sheet 2] | Board A: AC input and PFC power stage |
| [3][sheet 3] | Board A: PFC controller and gate drivers |
| [4][sheet 4] | Board A: line detector and inrush relay |
| [5][sheet 5] | Board A: buck stage and PWM controller |
| [6][sheet 6] | Board A: soft start, shutdown and output feedback |
| [7][sheet 7] | Board A: half-bridge and gate transformer |
| [8][sheet 8] | Board A: transformer, rectifier and 12 V output |
| [9][sheet 9] | Isolator board: rectifier gate driver |
| [10][sheet 10] | Board A: connectors and output capacitors |
| [11][sheet 11] | Board B: connectors to Board A and child boards |
| [12][sheet 12] | Board B: ribbon to control board |
| [13][sheet 13] | Board B: standby supply |
| [14][sheet 14] | Board B: buck stage and PWM controller |
| [15][sheet 15] | Board B: soft start, shutdown and voltage feedback |
| [16][sheet 16] | Board B: half-bridge and gate transformer |
| [17][sheet 17] | Board B: 60 V and 40 V rectifiers, current monitor |
| [18][sheet 18] | Board B: HV output stage and tube current |
| [19][sheet 19] | Board B: HV control interface |
| [20][sheet 20] | Supervisor: header J1 and rail monitor |
| [21][sheet 21] | Supervisor: enables and shutdown |
| [22][sheet 22] | Supervisor: 40 V rail monitor |
| [23][sheet 23] | Supervisor: mains side |
| [24][sheet 24] | Supervisor: standby voltage regulation |
| [25][sheet 25] | HV control: power command and current loop |
| [26][sheet 26] | HV control: resonant half-bridge controller |
| [27][sheet 27] | DC-DC board: 3.3 V and 5 V supplies |
| [28][sheet 28] | Mains inlet and filter |
