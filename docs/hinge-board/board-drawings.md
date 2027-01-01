---
title: Board drawings of the hinge board
description: Line drawings of the hinge board with part names, supply rails and a part finder
---

# Board drawings of the hinge board

!!! danger "Unplug the machine first"

    This board runs on 3.3 V and 12 V, but **the power supply of the same machine carries line voltage, about 400 V DC, and
    12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals only.
    Read [Safety](/safety/) first.

Line drawings, to scale, drawn from photos. They show version v08. Squares are 10 mm.
Top side: the side with both connectors and all parts.

## Top side

<figure markdown>

<div class="part-map" markdown>

[![Hinge board, top side](images/board-front.svg){ style="aspect-ratio:538.08/454.26" }](images/board-front.svg)

<a id="hinge-cx1" class="part" style="left:49.08%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx2" class="part" style="left:51.87%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx3" class="part" style="left:54.66%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx4" class="part" style="left:57.44%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx5" class="part" style="left:64.94%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx6" class="part" style="left:67.78%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx7" class="part" style="left:70.57%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx8" class="part" style="left:73.36%;top:50.00%;width:1.62%;height:4.38%"></a>
<a id="hinge-cx9" class="part" style="left:48.57%;top:65.73%;width:1.52%;height:4.02%"></a>
<a id="hinge-cx10" class="part" style="left:51.41%;top:65.73%;width:1.52%;height:4.02%"></a>
<a id="hinge-cx11" class="part" style="left:54.20%;top:65.73%;width:1.52%;height:4.02%"></a>
<a id="hinge-cx14" class="part" style="left:75.74%;top:65.73%;width:1.52%;height:4.02%"></a>
<a id="hinge-cx15" class="part" style="left:78.58%;top:65.73%;width:1.52%;height:4.02%"></a>
<a id="hinge-cx16" class="part" style="left:81.42%;top:65.73%;width:1.52%;height:4.02%"></a>
<a id="hinge-cx12" class="part" style="left:56.99%;top:63.49%;width:3.24%;height:8.56%"></a>
<a id="hinge-cx13" class="part" style="left:71.13%;top:63.49%;width:3.24%;height:8.56%"></a>
<a id="hinge-lx1" class="part" style="left:60.31%;top:50.33%;width:3.50%;height:1.92%"></a>
<a id="hinge-lx2" class="part" style="left:62.43%;top:70.02%;width:6.65%;height:3.48%"></a>
<a id="hinge-rx1" class="part" style="left:81.96%;top:46.90%;width:3.83%;height:4.63%"></a>
<a id="hinge-rx2" class="part" style="left:78.92%;top:50.57%;width:3.88%;height:4.69%"></a>
<a id="hinge-rx3" class="part" style="left:80.05%;top:11.13%;width:4.05%;height:1.80%"></a>
<a id="hinge-rx4" class="part" style="left:80.05%;top:14.25%;width:4.05%;height:1.80%"></a>
<a id="hinge-rx5" class="part" style="left:80.05%;top:84.13%;width:4.05%;height:1.80%"></a>
<a id="hinge-rx6" class="part" style="left:80.05%;top:87.37%;width:4.05%;height:1.80%"></a>
<a id="hinge-j1" class="part" style="left:88.06%;top:22.95%;width:9.98%;height:54.63%"></a>
<a id="hinge-j2" class="part" style="left:7.06%;top:81.67%;width:47.64%;height:12.01%"></a>
<a id="hinge-hx1" class="part" style="left:85.57%;top:4.76%;width:12.27%;height:14.53%"></a>
<a id="hinge-hx2" class="part" style="left:85.57%;top:81.07%;width:12.27%;height:14.53%"></a>

</div>

<figcaption markdown="span">Top side. The brown numbers are pin numbers of J1 and J2. RX3 to RX6 are empty from the factory.</figcaption>

</figure>

## Bottom side

<figure markdown>

[![Hinge board, bottom side](images/board-back.svg)](images/board-back.svg)

<figcaption markdown="span">Seen from the bottom side: the board is turned over like a page of a book, so left and right change places and the letters run backward. This side has no parts. Dashed: J1 and J2 on the top side.</figcaption>

</figure>


## Supply rails

<figure markdown>

[![Hinge board, supply rails, top side](images/board-rails.svg)](images/board-rails.svg)

<figcaption markdown="span">Pads and pins in the color of their rail. White: signal, or not connected.</figcaption>

</figure>

| Color | Rail | Color | Rail |
|---|---|---|---|
| <span class="sw" style="--c:#a9cc1f"></span> | +3V3, main board side | <span class="sw" style="--c:#2f8f3a"></span> | +3V3_LID, after the bead |
| <span class="sw" style="--c:#12a5dc"></span> | +12V, main board side | <span class="sw" style="--c:#7b3fb5"></span> | +12V_LID, after the bead |
| <span class="sw" style="--c:#f4c20d"></span> | 3V3_RTN, return of the 3.3 V | <span class="sw" style="--c:#ff7a00"></span> | 12V_RTN, return of the 12 V |
| <span class="sw" style="--c:#1d3f8f"></span> | GND |  |  |

## Part finder

Click a name to see the part marked on the drawing. Parts without a value carry no
marking.

| Part | Square | Value | What it does | Sheet |
|---|---|---|---|---|
| [CX1][hinge-CX1] | C3 |  | 3.3 V filter, main board side | [1](schematic.md) |
| [CX2][hinge-CX2] | C3 |  | 3.3 V filter, main board side | [1](schematic.md) |
| [CX3][hinge-CX3] | C3 |  | 3.3 V filter, main board side | [1](schematic.md) |
| [CX4][hinge-CX4] | C3 |  | 3.3 V filter, main board side | [1](schematic.md) |
| [CX5][hinge-CX5] | D3 |  | 3.3 V filter, lid side | [1](schematic.md) |
| [CX6][hinge-CX6] | D3 |  | 3.3 V filter, lid side | [1](schematic.md) |
| [CX7][hinge-CX7] | D3 |  | 3.3 V filter, lid side | [1](schematic.md) |
| [CX8][hinge-CX8] | D3 |  | 3.3 V filter, lid side | [1](schematic.md) |
| [CX9][hinge-CX9] | C3 |  | 12 V filter, main board side | [1](schematic.md) |
| [CX10][hinge-CX10] | C3 |  | 12 V filter, main board side | [1](schematic.md) |
| [CX11][hinge-CX11] | C3 |  | 12 V filter, main board side | [1](schematic.md) |
| [CX12][hinge-CX12] | C3 |  | 12 V filter, main board side | [1](schematic.md) |
| [CX13][hinge-CX13] | D3 |  | 12 V filter, lid side | [1](schematic.md) |
| [CX14][hinge-CX14] | D3 |  | 12 V filter, lid side | [1](schematic.md) |
| [CX15][hinge-CX15] | E3 |  | 12 V filter, lid side | [1](schematic.md) |
| [CX16][hinge-CX16] | E3 |  | 12 V filter, lid side | [1](schematic.md) |
| [HX1][hinge-HX1] | E1 |  | Mounting hole with metal ring | [1](schematic.md) |
| [HX2][hinge-HX2] | E4 |  | Mounting hole with metal ring | [1](schematic.md) |
| [J1][hinge-J1] | E3 |  | Lid cable, 40 contacts | [1](schematic.md) |
| [J2][hinge-J2] | B4 |  | Main control board J4, 31 pins | [1](schematic.md) |
| [LX1][hinge-LX1] | D3 | ferrite bead | 3.3 V filter, bead between the two sides | [1](schematic.md) |
| [LX2][hinge-LX2] | D4 | ferrite bead | 12 V filter, bead between the two sides | [1](schematic.md) |
| [RX1][hinge-RX1] | E3 | 0 Ω | Joins the 3.3 V return to GND | [1](schematic.md) |
| [RX2][hinge-RX2] | E3 | 0 Ω | Joins the 3.3 V return to GND | [1](schematic.md) |
| [RX3][hinge-RX3] | E1 |  | GND to the ring HX1, not fitted | [1](schematic.md) |
| [RX4][hinge-RX4] | E1 |  | GND to the ring HX1, not fitted | [1](schematic.md) |
| [RX5][hinge-RX5] | E4 |  | GND to the ring HX2, not fitted | [1](schematic.md) |
| [RX6][hinge-RX6] | E4 |  | GND to the ring HX2, not fitted | [1](schematic.md) |
