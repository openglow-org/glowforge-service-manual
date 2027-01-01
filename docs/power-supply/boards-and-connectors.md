---
title: Boards and connectors
description: Where the boards sit and what is on every connector pin
---

# Boards and connectors

--8<-- "includes/supply-danger.md"

## Where the boards are

<figure markdown>

[![Both boards of the supply from above, as they sit in the machine](images/boards/machine.svg)](images/boards/machine.svg)

<figcaption markdown="span">Both boards from above, component sides up, as they sit in the machine. Green: child boards, standing on edge. Blue: GND. Red: PGND, connected to the mains. Purple: floating with the half-bridges. Detailed drawings of every board are in [Board drawings](board-drawings/index.md).</figcaption>

</figure>

|   | Child board | Sits on | Attached |
|---|---|---|---|
| 1 | HV control 005-730 Rev 3 | Board B, J1 | 12-pin header |
| 2 | Supervisor 005-482 Rev 2 | Board B, SUPERVISOR1 | Two headers, soldered. Removing it is likely to damage Board B |
| 3 | DC-DC 005-466 Rev 4 | Board B, DCDC1 | Plugs into a socket |
| 4 | Isolator 005-733 Rev 1 | Board A, IGD_1 | Two 4-pin headers |
| 5 | Capacitor board 006-082 Rev 1 | Board A, two slots | Two solder tabs. The board carries C306: J1 = plus, J2 = minus |

## Ribbon connector to the control board (Board B J3)

| Pin | Signal | Direction | Nominal | Notes |
|---|---|---|---|---|
| 1 | HV_I_MON | out | 0.165 V per mA, 3.30 V at 20 mA | Tube current. The driver can only push current out, so the load must pull it down |
| 2 | HV voltage | none | 0 V | Grounded inside the supply |
| 3, 4, 5 | +3V3 | out | 3.39 V | Present whenever the power switch is on. 2.2 A by the label |
| 6, 7, 8 | GND |   | 0 V |   |
| 9 | FAN_PWM | in |   | Through to the intake fans at Board A J1 and J2 |
| 10, 11 | TACH1, TACH2 | out |   | Speed signals of the two intake fans |
| 12 | LASER_ON | in | above 1.8 V = on | 1.00 kΩ to GND in the supply |
| 13 | LASER_PWM | in | 3.3 V at 100 % = 20 mA | 100 kΩ to GND in the supply |
| 14 | HV_OK | out | 3.3 V = normal, low = fault | 3.3 kΩ pull-up in the supply |
| 15 | PS_TEMP | out | rises with temperature | NTC1 from +3V3, R46 to GND |
| 16 | HV_EN | in | 3.3 V = enabled | 1.00 kΩ to GND in the supply |
| 17 | 12V_EN | in | high = 12 V on | Held low when open |
| 18, 19, 20 | +12V | out | 12.1 V | For the control board. The heavy 12 V loads are on Board A |
| 21, 22, 23 | GND |   | 0 V |   |
| 24 | 40V_EN | in | high = 40 V and 60 V on | Held low when open |
| 25, 26, 27 | +40V_OUT | out | 42.7 V | 3 A by the label |
| 28, 29, 30 | GND |   | 0 V |   |

The connector is a 30-pin, 1.00 mm type for flat cable. The factory cable has its contacts on opposite sides, so pin n meets pin n. With a same-side cable pin 1 meets pin 30, and the rails end up on the wrong pins.

## Power connectors and cables

### Board A

| Connector | Pins | Goes to |
|---|---|---|
| J9, J10 | AC line, AC neutral | Filter board H4 (FLINE), H5 (FNEUTRAL). Live |
| J506 | 1, 2 BULK_400V. 3 not used. 4, 5 PGND. 6 SHDN_A. 7 VCC_PRI | Board B J5. **Live, 400 V** |
| J8 | 1, 3 +12V. 2, 4 GND. 5 and 6 sense lines of the 12 V shunt. 7 FAN_PWM. 8 TACH1. 9 TACH2 | Board B J4 |
| J1, J2 | 1 GND. 2 +12V. 3 tachometer. 4 FAN_PWM | Intake fans |
| J3 | 1, 3, 5 +12V. 2, 4, 6 GND | Interconnect board: exhaust fan, coolant pump, TEC |
| J5 | 1 +12V. 2 GND. 3 not used | Fan of the supply: 12 V DC, 0.35 A, 50 x 50 x 15 mm, 2 wires. It runs whenever +12V is on |

Both cables between the boards run straight through, pin 1 to pin 1.

### Board B

| Connector | Pins | Goes to |
|---|---|---|
| J5 | same as J506 | Board A J506. **Live, 400 V** |
| J4 | same as J8 | Board A J8 |
| J3 | see [the ribbon connector](#ribbon-connector-to-the-control-board-board-b-j3) | Ribbon to the control board |
| J6 | 1 to 3 +40V. 4, 7 GND. 5 +12V_STBY. 6 LASER_PWM. 8 HV_EN. 9 HV_OK. 10 LASER_ON. 11 HV_I_MON | J2 of the same board, by a short cable. J6 pin 11 goes to J2 pin 12 |
| HV_RTN | HV_RTN | White wire from the tube through RX3 |
| Red wire | HV+ | Tube anode. Comes straight out of the potted transformer |

**Without the short cable from J6 to J2 the HV cannot start:** LASER_ON, HV_EN and LASER_PWM reach the HV control board only through it.

## Headers of the child boards

### Supervisor J1 (output side, GND)

| Pin | Signal | Nominal |
|---|---|---|
| 1 | +3V3 | 3.39 V |
| 2 | 40V_GOOD | not used on Board B |
| 3, 8, 12 | +5V | 5.0 V |
| 4 | +12V_STBY | 12.1 V |
| 5 | 3V3_SNS_HI | 3.39 V, sense line of R12 |
| 6 | 40V_EN | from [ribbon pin 24][ribbon 24] |
| 7 | PGO | not used on Board B |
| 9 | 12V_EN | from [ribbon pin 17][ribbon 17] |
| 10, 15 | 12 V shunt, low and high side | 12.1 V |
| 11 | I40_MON | 0.05 V per ampere |
| 13 | +40V | 42.7 V |
| 14 | GND | 0 V |
| 16 | DCDC_OFF | 0 V |

### Supervisor J2 (mains side, PGND, live)

| Pin | Signal | Nominal |
|---|---|---|
| 1 | SHDN_A | low = 12 V supply runs |
| 2 | STBY_FB | feedback to U1 pin 4 |
| 3, 4 | HB_B_HO, HB_B_LO | square waves, 0 V to VCC_PRI |
| 5 | VCC_PRI | above 11.8 V |
| 6 | BULK_SENSE | 2.37 V |
| 7 | PGND | 0 V |
| 8 | VREF_B | 5.0 V |
| 9 | SHDN_B | low = 40 V and 60 V supply runs |

### HV control J1 (GND)

| Pin | Signal | Nominal |
|---|---|---|
| 1 | HV_SW | 0 to 64 V square wave while firing |
| 2, 5 | HVG, LVG | gate drive of Q6 and Q5 |
| 3 | GND | 0 V |
| 4 | +12V_STBY | 12.1 V |
| 6 | LASER_ON | from [ribbon pin 12][ribbon 12] |
| 7 | HV_OK | 3.3 V = normal |
| 8 | DIS | 0 V, not used |
| 9 | I_SEN | 0.06 V per ampere of primary current |
| 10 | LASER_PWM | from [ribbon pin 13][ribbon 13] |
| 11 | LINE | about 0.3 V off, 1.7 V while firing |
| 12 | HV_I | 0.165 V per mA |

### DC-DC J1 (GND)

| Pin | Signal | Nominal |
|---|---|---|
| 1, 2, 12 | not connected |   |
| 3, 4, 5 | GND | 0 V |
| 6, 7 | +3V3 | 3.39 V |
| 8 | +12V_STBY | 12.1 V |
| 9 | +5V | 5.0 V |
| 10 | DCDC_OFF | 0 V |
| 11 | 3V3_SNS_HI | 3.39 V |

### Isolator J1 (PGND, live) and J2 (GND)

| Pin | Signal | Nominal |
|---|---|---|
| J1: 1, 2 | HB_HO, HB_LO | square waves, 0 V to VCC_PRI |
| J1: 3, 4 | VREF_A, PGND | 5.0 V, 0 V |
| J2: 1, 3 | GND, +12V | 0 V, 12.1 V |
| J2: 2, 4 | SR_DRV_B, SR_DRV_A | gate drive, 0 to 12 V |
