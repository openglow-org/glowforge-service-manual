---
title: Board drawings
description: Line drawings of every board of the power supply with part names, child boards, ground areas and supply rails
---

# Board drawings

--8<-- "includes/supply-danger.md"

Line drawings of every board, drawn from photos, to scale, positions good to about
1 mm. They show REVISION 01 of the supply. Other revisions can differ: compare the
board number and revision first.

| Board | Drawings |
|---|---|
| [Board A](board-a.md), mains board 005-446 Rev 6 | Top side, bottom side, ground areas, supply rails |
| [Board B](board-b.md), HV board 005-455 Rev 8 | Top side, bottom side, ground areas, supply rails |
| [Supervisor](small-boards.md#supervisor-board) 005-482 Rev 2 | Parts, ground areas |
| [HV control](small-boards.md#hv-control-board) 005-730 Rev 3 | Both sides |
| [DC-DC](small-boards.md#dc-dc-board) 005-466 Rev 4 | Parts |
| [Isolator](small-boards.md#isolator-board) 005-733 Rev 1 | Parts, ground areas |
| [Capacitor board](small-boards.md#capacitor-board) 006-082 Rev 1 | Bottom side |
| [Mains filter](small-boards.md#mains-filter-board) 006-310 Rev 5 | Both sides |

The [part finder](../part-finder.md) lists the square, the value and the schematic
sheet of every part, and marks the part on its drawing.

## Reading the drawings

- **Squares.** Letters and numbers at the edge name squares of 20 mm on the large
  boards and 5 or 10 mm on the small ones. A square has the same name on both sides
  of a board.
- **Top side** is the side with the connectors, **bottom side** the one with their
  solder joints. In the bottom side drawings the board is turned over like a page of
  a book, so left and right change places and the letters run backward.
- **Joints.** A square joint is pin 1, plus or gate. A red + is the plus side of a
  capacitor. <span class="brown">Brown</span> names are joints of parts on the
  other side.
- **Dashed** is a heat sink or a transformer above the board. **Green** is a child
  board, standing on edge, drawn beside its pins.
- **An X in a name**, such as CX2 or DX1, marks a name of our own: the board has no
  readable print for that part.

## Colors of the ground areas

| Color | Area |
|---|---|
| <span class="sw" style="--c:#fde3bf"></span> Orange | AC line: live |
| <span class="sw" style="--c:#fbd9d6"></span> Red | PGND, mains side: live |
| <span class="sw" style="--c:#e4d6f3"></span> Purple | Half-bridge low end: floats, live |
| <span class="sw" style="--c:#d8e8f8"></span> Blue | GND, output side |

The areas follow the parts and show which ground each part uses. They are not a
copper map.

## Colors of the supply rails

| Color | Rail | Color | Rail |
|---|---|---|---|
| <span class="sw" style="--c:#f08c00"></span> | AC line | <span class="sw" style="--c:#12a5dc"></span> | +12 V |
| <span class="sw" style="--c:#8a4b14"></span> | Rectified mains, about +170 V | <span class="sw" style="--c:#00a38a"></span> | +12 V standby |
| <span class="sw" style="--c:#b59a7a"></span> | Bridge minus | <span class="sw" style="--c:#3f9b2f"></span> | +5 V |
| <span class="sw" style="--c:#e01b1b"></span> | +400 V | <span class="sw" style="--c:#a9cc1f"></span> | +3.3 V |
| <span class="sw" style="--c:#ec4fa8"></span> | VCC_PRI, mains side control | <span class="sw" style="--c:#f4c20d"></span> | +40 V |
| <span class="sw" style="--c:#7b3fb5"></span> | Half-bridge low end (HB low end) | <span class="sw" style="--c:#ff7a00"></span> | +60 V |
| <span class="sw" style="--c:#6b1414"></span> | PGND | <span class="sw" style="--c:#4d7c4a"></span> | Earth |
| <span class="sw" style="--c:#1d3f8f"></span> | GND |  |  |

Joints and legs are filled with the color of their rail. A white joint is a signal
or a switching node. A small part with two ends is filled with the color of its
supply rail, or of its ground if it has no supply rail. Which end is which is not
shown: see the [schematic](../schematic/index.md).
