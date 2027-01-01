---
title: Home
description: Service manual for Glowforge Basic, Plus and Pro lasers, from the OpenGlow project
---

# Unofficial Service Manual

How the hardware of Glowforge brand lasers is built, how it works, how to test
it, and how to repair it. The manual is written for trained technicians. It is
an [OpenGlow](https://community.openglow.org) project, worked out from the
hardware itself.

!!! danger "High voltage and an invisible laser beam"

    **The machine contains line voltage, about 400 V DC, and 12,000 V or more
    for the laser tube.** Any of these can kill, even after the power cord is
    unplugged. The laser beam is invisible and can blind and burn. Service by
    trained, qualified professionals only. Read [Safety](safety.md) first.

!!! info "Is this manual for you?"

    - **Glowforge Basic, Plus and Pro only.** It does not cover any other model.
    - **Not for routine maintenance.** It is not intended for people who are
      looking for basic, routine maintenance instructions.
    - **Everything in here would likely void your warranty.**

!!! warning "No warranty"

    This manual was reverse engineered from the hardware. It is not guaranteed
    to be complete or accurate, and it comes **without any warranty. Use it at
    your own risk.**

## The systems

Each major system of the machine has its own section.

| System | What the section has |
|---|---|
| [Power supply](power-supply/index.md) | Theory of operation, schematic, board drawings, test points, nominal voltages, performance test, fault finding, adjustments, parts |
| [Hinge board](hinge-board/index.md) | Connectors, theory of operation, checks and fault finding, board drawings, schematic |
| [Interconnect board](interconnect-board/index.md) | Connectors, theory of operation, checks and fault finding, test points, board drawings, schematic |
| [Main control board](control-board/index.md) | Connectors, theory of operation, checks and fault finding, test points, board drawings, schematic |
| [Head board](head-board/index.md) | Connectors, theory of operation, checks and fault finding, test points, board drawings, schematic |

## The machine as a whole

This manual covers the hardware and its repair. How the control board, the
sensors, the motion system and the firmware work together is on
[docs.forgefirm.org](https://docs.forgefirm.org/technical/machine/), the
documentation of ForgeFIRM. Start there for the
[safing chain](https://docs.forgefirm.org/technical/machine/safing-chain/), the
[laser signals](https://docs.forgefirm.org/technical/machine/laser/) and
[coolant and airflow](https://docs.forgefirm.org/technical/machine/coolant-and-airflow/).

## Before you rely on a page

- **Compare the numbers first.** Every section names the boards it was worked
  out on, with number and revision. Production changed over the years. If a
  number or revision on your board differs, use the manual as a guide, not as a
  reference.
- **Something is wrong or different on your machine?** Corrections are welcome:
  [Contribute](contribute/index.md).
- **Questions** go to the [community forum](https://community.openglow.org).
