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

## Where the components are

Left and right are as seen from the front. In the drawings of this page, the
name of a component that has its own section is a link to it. A click anywhere
else opens the drawing in full size.

<figure class="unit" markdown>

<div class="part-map" markdown>

[![The machine from the front right with the lid open and the name of every component](images/component-locations.svg){ style="aspect-ratio:1600/1015" }](images/component-locations.svg)

<a class="go" href="interconnect-board/" title="Interconnect board" aria-label="Interconnect board" style="left:2.74%;top:47.00%;width:9.45%;height:2.56%"></a>
<a class="go" href="hinge-board/" title="Hinge board" aria-label="Hinge board" style="left:87.50%;top:22.36%;width:6.46%;height:2.56%"></a>
<a class="go" href="power-supply/" title="Power supply" aria-label="Power supply" style="left:87.50%;top:53.89%;width:7.27%;height:2.56%"></a>
<a class="go" href="control-board/" title="Main control board" aria-label="Main control board" style="left:87.50%;top:60.79%;width:9.44%;height:2.56%"></a>
<a class="go" href="head-board/" title="Head board" aria-label="Head board" style="left:33.24%;top:61.77%;width:16.01%;height:2.56%"></a>

</div>

<figcaption markdown="span">From the front right, with the lid open. The top and side panels are cut away, and the gantry is at the rear.</figcaption>
</figure>

<figure class="unit" markdown>

<div class="part-map" markdown>

[![The machine from above with the name of every component](images/component-locations-top.svg){ style="aspect-ratio:1600/860" }](images/component-locations-top.svg)

<a class="go" href="interconnect-board/" title="Interconnect board" aria-label="Interconnect board" style="left:2.74%;top:32.21%;width:9.45%;height:3.02%"></a>
<a class="go" href="hinge-board/" title="Hinge board" aria-label="Hinge board" style="left:56.77%;top:5.70%;width:6.46%;height:3.02%"></a>
<a class="go" href="power-supply/" title="Power supply" aria-label="Power supply" style="left:87.81%;top:19.42%;width:7.27%;height:3.02%"></a>
<a class="go" href="control-board/" title="Main control board" aria-label="Main control board" style="left:87.81%;top:33.37%;width:9.44%;height:3.02%"></a>
<a class="go" href="head-board/" title="Head board" aria-label="Head board" style="left:33.24%;top:89.19%;width:16.01%;height:3.02%"></a>

</div>

<figcaption markdown="span">From above, without the lid and the top panels. The gantry is near the front.</figcaption>
</figure>

## How the boards connect

Each line is one cable or one group of wires, with the connector at both ends.

<figure class="unit" markdown>

<div class="part-map" markdown>

[![Interconnect diagram of all boards, sensors, motors and fans, with connector references](images/interconnect-diagram.svg){ style="aspect-ratio:1600/1090" }](images/interconnect-diagram.svg)

<a class="go" href="interconnect-board/" title="Interconnect board" aria-label="Interconnect board" style="left:16.25%;top:8.26%;width:10.62%;height:74.77%"></a>
<a class="go" href="hinge-board/" title="Hinge board" aria-label="Hinge board" style="left:58.44%;top:14.68%;width:7.81%;height:6.61%"></a>
<a class="go" href="head-board/" title="Head board" aria-label="Head board" style="left:36.88%;top:68.35%;width:9.38%;height:9.63%"></a>
<a class="go" href="power-supply/" title="Power supply" aria-label="Power supply" style="left:73.12%;top:5.50%;width:11.88%;height:37.61%"></a>
<a class="go" href="control-board/" title="Main control board" aria-label="Main control board" style="left:73.12%;top:49.54%;width:11.88%;height:33.49%"></a>

</div>

<figcaption markdown="span">Interconnect diagram of the whole machine. A and B are the two large boards of the power supply.</figcaption>
</figure>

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
