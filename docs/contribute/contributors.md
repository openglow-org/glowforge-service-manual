---
title: Contributors and credits
description: The people and projects behind the service manual
---

# Contributors and credits

The manual is maintained by [OpenGlow](https://community.openglow.org).
Everyone on this page agreed to be named, or published their work under their
handle. Thank you.

## Power supply

**buxtronix** and **trappitsch**, with
[github.com/buxtronix/glowforge-psu](https://github.com/buxtronix/glowforge-psu)
(wiki, files and issue 1). The following details come from there. They are marked
\* in this manual, or drawn as blue dashed lines, because they are not confirmed
first hand:

- The inside of the potted HV transformer 005-513: doubler diodes and capacitors,
  bleed resistor, turns.
- The value of C6, and the place of RX3 in the machine.
- The values of VR1 and VR2, and the ground ends of C4, C6, C7, C9 and C10 on the
  HV control board.
- Readings on other supplies: 60 V rail, 30.5 to 30.8 kHz, 120 V peak to peak on
  the primary, 19 kV without load.

The drawing of the HV control board started from the schematic on that site and
was then checked on the board.

## Data sheets

Limits of the control chips come from their data sheets:
[WT7525](https://www.rom.by/files/WT7525_v0.20.pdf),
[L6599A](https://www.farnell.com/datasheets/2815796.pdf),
[ICE2PCS01](https://www.infineon.com/assets/row/public/documents/24/49/infineon-ice2pcs01-datasheet-en.pdf).
Product names belong to their owners.

## Software

The site is built with [Zensical](https://zensical.org/). The firmware file of
the [test controller](../power-supply/test-controller.md) contains code of the
Raspberry Pi Pico SDK and of TinyUSB
([license texts](../power-supply/files/firmware-licenses.txt)).
