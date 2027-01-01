---
title: Removing and refitting the boards
description: Order of work when the boards come out, and the list before power comes back
---

# Removing and refitting the boards

--8<-- "includes/supply-danger.md"

Follow this order when you take the boards out of the supply, and go through the last list before the supply gets power again.

## Before you start

- Machine unplugged, C306 discharged and checked ([Discharging](safety.md#discharging)).
- Photograph every connector and every wire before you pull it.
- Mark the red wire and keep it away from everything else.

## Cables to take off

- Ribbon at Board B J3. Lift the latch first.
- J8 to J4 and J506 to J5 between the boards.
- J1, J2, J3 and J5 on Board A (fans, interconnect board).
- J9 and J10 on Board A (from the filter board).
- Red wire at the tube, white wire at RX3. Both only after the HV is discharged.

## Child boards

- The DC-DC board pulls out of its socket.
- C306 comes off together with its board 006-082. Two tabs are soldered into slots of Board A, and gray glue can hold the board to RT1.
- The HV control board, the isolator board and the supervisor sit on headers. **Leave the supervisor in place:** it is soldered to 25 pins, and Board B is likely to be damaged. All its signals can be reached at the solder side of Board B.

## Before the first power-up

- Everything that was taken off is back: isolator board, child boards, C306, RT1, both cables between the boards, the short cable J6 to J2.
- The supply fan is plugged in at J5 and turns freely.
- No loose screws or wire ends under the boards.
- The case is connected to earth.
