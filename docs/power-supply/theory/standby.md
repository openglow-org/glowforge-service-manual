---
title: Standby supply and low voltages
description: Standby flyback converter, 12 V standby, 5 V and 3.3 V
---

# Standby supply and low voltages

--8<-- "includes/supply-danger.md"

<figure markdown>

[![Block diagram of the standby supply, the DC-DC board and the rails that they feed (sheet 1C).](../images/theory/block-1c.svg)](../images/theory/block-1c.svg)

<figcaption markdown="span">Block diagram of the standby supply, the DC-DC board and the rails that they feed ([sheet 1C]).</figcaption>

</figure>

## Flyback converter

<figure markdown>

[![Standby flyback converter on Board B (from sheet 13).](../images/theory/excerpt-13.svg)](../images/theory/excerpt-13.svg)

<figcaption markdown="span">Standby flyback converter on Board B (from [sheet 13]).</figcaption>

</figure>

**U1** contains the controller and a 700 V transistor. It switches at 65 kHz and starts by itself from the 400 V bus. Once it runs, it is powered through D19 and R57 from its own output VCC_PRI.

**T2** stores energy while U1 conducts and hands it to the two outputs when U1 turns off. D16, R73, R74 and C33 catch the voltage spike at the drain. The drain still swings well above 400 V: never put a 10x probe there.

**Output side:** D17 and CX2 make **+12V_STBY**, reference GND. This is the output that is regulated.

**Mains side:** D15 and C10 make **VCC_PRI**, reference PGND. It follows the turns ratio of T2 and is not regulated by itself. It has to be above 11.8 V for the PFC to start.

VCC_PRI feeds the PFC, the relay, both buck controllers, both half-bridge oscillators and the mains side of the supervisor. **Without VCC_PRI nothing but the standby supply runs.**

## Regulation

<figure markdown>

[![Feedback of the standby supply, on the supervisor board (from sheet 24).](../images/theory/excerpt-24.svg)](../images/theory/excerpt-24.svg)

<figcaption markdown="span">Feedback of the standby supply, on the supervisor board (from [sheet 24]).</figcaption>

</figure>

RX3 and RX4 divide +12V_STBY down to the reference pin of UX4, a 2.5 V shunt regulator: 2.5 V x (1 + 23.7 k / 6.19 k) = **12.1 V** (calculated). When the output rises, UX4 draws more current through the LED of optocoupler U6. U6 pulls pin 4 of U1 lower (STBY_FB), and U1 delivers less.

DX5, CX18 and RX43 let the voltage rise gently at switch-on. RX42, CX17 and CX16 keep the loop steady.

**The feedback sits on the supervisor board, the converter on Board B.** A fault on the supervisor can therefore take the standby supply with it, and then nothing works.

## 3.3 V and 5 V

<figure markdown>

[![DC-DC board 005-466 Rev 4 (from sheet 27). Red dashed lines are inferred, mostly from the data sheet of U2.](../images/theory/excerpt-27.svg)](../images/theory/excerpt-27.svg)

<figcaption markdown="span">DC-DC board 005-466 Rev 4 (from [sheet 27]). Red dashed lines are inferred, mostly from the data sheet of U2.</figcaption>

</figure>

**U2** converts 12 V standby to **3.39 V**: 0.9 V x (1 + 27.7 k / 10.0 k), calculated. This rail leaves the supply on ribbon pins 3 to 5. R12 (0.010 Ω) is the current shunt for the supervisor.

**U3** makes **5 V** for the supervisor logic and the 40 V current monitor. This rail does not leave the supply.

**DCDC_OFF** could turn off U2 through Q2. Nothing in this supply drives it, so 3.3 V and 5 V are present as long as 12 V standby is.

The board plugs into a socket on Board B, so it can be swapped as a unit.
