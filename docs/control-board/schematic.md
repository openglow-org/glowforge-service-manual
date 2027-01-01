---
title: Schematic of the main control board
description: Schematic of the Glowforge main control board GF-PCA-00101
---

# Schematic of the main control board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 12 V and 40 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**, and this board switches it on. The laser beam is invisible and can blind and burn.
    Trained, qualified professionals only. Read [Safety](/safety/) first.

A click opens a sheet in full size. Each prints on one US Letter page, landscape. Sheets 21
and 22 of the set are the picture and the list of the [test points](test-points.md).

- **Names with an X** are ours, see [Board drawings](board-drawings.md).
- **A part without a value** has no marking.
- **Rings with a letter, number, letter**, such as A2D, are [test points](test-points.md).
- **Green wires** were measured or seen in photos. **Red dashed wires** are inferred from
  the circuit, a data sheet or the firmware.

| Sheet | What it shows |
|---|---|
| [1](#sheet-1) | Cover: how the board connects |
| [2](#sheet-2) | J1: ribbon cable to the power supply |
| [3](#sheet-3) | Low-voltage regulators and supervisors |
| [4](#sheet-4) | Processor supplies, clocks, reset and boot pins |
| [5](#sheet-5) | Memory chip U2 and address bus |
| [6](#sheet-6) | Memory chip U3 |
| [7](#sheet-7) | eMMC flash and microSD card |
| [8](#sheet-8) | Safety logic 1: lid switches and button latch |
| [9](#sheet-9) | Safety logic 2: interlock, LASER_ON and HV_EN |
| [10](#sheet-10) | X axis stepper driver |
| [11](#sheet-11) | Y1 axis stepper driver (left) |
| [12](#sheet-12) | Y2 axis stepper driver (right) |
| [13](#sheet-13) | PIC: analog inputs, lamp and motor current |
| [14](#sheet-14) | J2: signals to the interconnect board |
| [15](#sheet-15) | J4: signals to the hinge board |
| [16](#sheet-16) | Camera switch |
| [17](#sheet-17) | Wi-Fi module |
| [18](#sheet-18) | Speaker amplifier, button and interlock connectors |
| [19](#sheet-19) | USB, serial console and JTAG |
| [20](#sheet-20) | Ethernet header and other parts |

## Sheet 1: Cover: how the board connects { #sheet-1 }

<figure markdown class="sheet">

[![Sheet 1: Cover: how the board connects](images/sheet-1.svg){ loading=lazy }](images/sheet-1.svg)

</figure>

## Sheet 2: J1: ribbon cable to the power supply { #sheet-2 }

<figure markdown class="sheet">

[![Sheet 2: J1: ribbon cable to the power supply](images/sheet-2.svg){ loading=lazy }](images/sheet-2.svg)

</figure>

## Sheet 3: Low-voltage regulators and supervisors { #sheet-3 }

<figure markdown class="sheet">

[![Sheet 3: Low-voltage regulators and supervisors](images/sheet-3.svg){ loading=lazy }](images/sheet-3.svg)

</figure>

## Sheet 4: Processor supplies, clocks, reset and boot pins { #sheet-4 }

<figure markdown class="sheet">

[![Sheet 4: Processor supplies, clocks, reset and boot pins](images/sheet-4.svg){ loading=lazy }](images/sheet-4.svg)

</figure>

## Sheet 5: Memory chip U2 and address bus { #sheet-5 }

<figure markdown class="sheet">

[![Sheet 5: Memory chip U2 and address bus](images/sheet-5.svg){ loading=lazy }](images/sheet-5.svg)

</figure>

## Sheet 6: Memory chip U3 { #sheet-6 }

<figure markdown class="sheet">

[![Sheet 6: Memory chip U3](images/sheet-6.svg){ loading=lazy }](images/sheet-6.svg)

</figure>

## Sheet 7: eMMC flash and microSD card { #sheet-7 }

<figure markdown class="sheet">

[![Sheet 7: eMMC flash and microSD card](images/sheet-7.svg){ loading=lazy }](images/sheet-7.svg)

</figure>

## Sheet 8: Safety logic 1: lid switches and button latch { #sheet-8 }

<figure markdown class="sheet">

[![Sheet 8: Safety logic 1: lid switches and button latch](images/sheet-8.svg){ loading=lazy }](images/sheet-8.svg)

</figure>

## Sheet 9: Safety logic 2: interlock, LASER_ON and HV_EN { #sheet-9 }

<figure markdown class="sheet">

[![Sheet 9: Safety logic 2: interlock, LASER_ON and HV_EN](images/sheet-9.svg){ loading=lazy }](images/sheet-9.svg)

</figure>

## Sheet 10: X axis stepper driver { #sheet-10 }

<figure markdown class="sheet">

[![Sheet 10: X axis stepper driver](images/sheet-10.svg){ loading=lazy }](images/sheet-10.svg)

</figure>

## Sheet 11: Y1 axis stepper driver (left) { #sheet-11 }

<figure markdown class="sheet">

[![Sheet 11: Y1 axis stepper driver (left)](images/sheet-11.svg){ loading=lazy }](images/sheet-11.svg)

</figure>

## Sheet 12: Y2 axis stepper driver (right) { #sheet-12 }

<figure markdown class="sheet">

[![Sheet 12: Y2 axis stepper driver (right)](images/sheet-12.svg){ loading=lazy }](images/sheet-12.svg)

</figure>

## Sheet 13: PIC: analog inputs, lamp and motor current { #sheet-13 }

<figure markdown class="sheet">

[![Sheet 13: PIC: analog inputs, lamp and motor current](images/sheet-13.svg){ loading=lazy }](images/sheet-13.svg)

</figure>

## Sheet 14: J2: signals to the interconnect board { #sheet-14 }

<figure markdown class="sheet">

[![Sheet 14: J2: signals to the interconnect board](images/sheet-14.svg){ loading=lazy }](images/sheet-14.svg)

</figure>

## Sheet 15: J4: signals to the hinge board { #sheet-15 }

<figure markdown class="sheet">

[![Sheet 15: J4: signals to the hinge board](images/sheet-15.svg){ loading=lazy }](images/sheet-15.svg)

</figure>

## Sheet 16: Camera switch { #sheet-16 }

<figure markdown class="sheet">

[![Sheet 16: Camera switch](images/sheet-16.svg){ loading=lazy }](images/sheet-16.svg)

</figure>

## Sheet 17: Wi-Fi module { #sheet-17 }

<figure markdown class="sheet">

[![Sheet 17: Wi-Fi module](images/sheet-17.svg){ loading=lazy }](images/sheet-17.svg)

</figure>

## Sheet 18: Speaker amplifier, button and interlock connectors { #sheet-18 }

<figure markdown class="sheet">

[![Sheet 18: Speaker amplifier, button and interlock connectors](images/sheet-18.svg){ loading=lazy }](images/sheet-18.svg)

</figure>

## Sheet 19: USB, serial console and JTAG { #sheet-19 }

<figure markdown class="sheet">

[![Sheet 19: USB, serial console and JTAG](images/sheet-19.svg){ loading=lazy }](images/sheet-19.svg)

</figure>

## Sheet 20: Ethernet header and other parts { #sheet-20 }

<figure markdown class="sheet">

[![Sheet 20: Ethernet header and other parts](images/sheet-20.svg){ loading=lazy }](images/sheet-20.svg)

</figure>
