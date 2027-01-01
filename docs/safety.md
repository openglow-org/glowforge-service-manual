---
title: Safety
description: Rules for work on an open Glowforge laser
---

# Safety

Read this page before you open a machine.

!!! danger "This work can kill you"

    **An open machine carries line voltage, about 400 V DC, and 12,000 V or
    more for the laser tube.** Capacitors hold a deadly charge long after the
    power cord is unplugged. Service by trained, qualified professionals only.
    If you are not sure that you are one, stop here.

## Rules

- Two people in the room. One knows how to switch off and how to help.
- Pull the plug before you open the machine. The power switch is not enough.
- Discharge the capacitors and measure them before you touch a board. How to do
  it is on the page of each system:
  [Power supply](power-supply/safety.md#discharging).
- Unplugged and discharged before any probe or clip moves.
- One hand in your pocket when you measure on a live board.
- Leads, clips and meters rated for 600 V CAT III or better on the mains side.
- Check your meter on a known voltage before and after. A dead meter also shows
  zero.
- No rings, no watch, dry shoes, clear bench.

## The laser beam

The beam is invisible, at 10.6 µm. It burns skin and eyes, it starts fires, and
a reflection is as dangerous as the beam itself.

- Never run a laser tube outside a closed machine. On the bench, test with a
  [dummy load](power-supply/test-equipment.md#hv-dummy-load) instead of a tube.
- Never defeat a lid switch or the interlock. How they block the laser is
  described in
  [The safing chain](https://docs.forgefirm.org/technical/machine/safing-chain/).
- Vent the exhaust outdoors, and keep a fire extinguisher within reach.

## When you put it back together

- Replace safety parts only with the same type and rating.
- The metal case must be connected to the earth pin of the inlet. Check it with
  a meter: below 1 Ω.
- Covers, cable ties and insulation go back where they were, above all at the
  high voltage wire.
- Run the performance test of the system before the machine goes back into use:
  [Power supply](power-supply/performance-test.md).

## No warranty

This manual was reverse engineered from the hardware. It is not guaranteed to be
complete or accurate. It is distributed in the hope that it will be useful, but
without any warranty. Use it at your own risk. Work on the machine may void your
warranty, and it may have legal and regulatory consequences. It is up to you to
follow the laws and rules that apply where you are.
