---
title: Theory of operation
description: How the head board works, with supplies, processor, lens motor, lights, fans, measuring laser, beam detector and camera
---

# Theory of operation

!!! danger "Unplug the machine first"

    This board runs on 12 V or less, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**. The laser beam is invisible and can blind and burn. Trained, qualified professionals
    only. Read [Safety](/safety/) first.

The control board of the machine leads, the head follows. It sends the steps for
the lens motor over two lines of its own and everything else as commands over the
I2C bus. The head processor [U11][head-U11] carries out these commands, and it measures. The
pictures of the camera go straight to the control board.

| Block | Main parts | Sheet |
|---|---|---|
| [Supplies](#supplies) | [U1][head-U1], [U2][head-U2], [U3][head-U3], [U5][head-U5] | [2](schematic.md#sheet-2), [6](schematic.md#sheet-6), [7](schematic.md#sheet-7) |
| [Head cable and I2C bus](#head-cable-and-i2c-bus) | [J1][head-J1], [U19][head-U19], [U20][head-U20] | [2](schematic.md#sheet-2) |
| [Processor](#processor) | [U11][head-U11] | [3](schematic.md#sheet-3) |
| [Lens motor](#lens-motor) | [U12][head-U12], [U14][head-U14] | [4](schematic.md#sheet-4) |
| [Accelerometer](#accelerometer) | [U4][head-U4] | [4](schematic.md#sheet-4) |
| [Lights](#lights) | [Q2][head-Q2], [Q3][head-Q3] | [5](schematic.md#sheet-5) |
| [Fans](#fans) | [Q4][head-Q4] | [5](schematic.md#sheet-5) |
| [Measuring laser](#measuring-laser) | [U15][head-U15], [U18][head-U18] | [5](schematic.md#sheet-5) |
| [Beam detector](#beam-detector) | [U10][head-U10], [U8][head-U8], [U9][head-U9] | [6](schematic.md#sheet-6) |
| [Camera](#camera) | [U6][head-U6], [U7][head-U7] | [7](schematic.md#sheet-7) |

## Supplies

Two supplies come in over [J1][head-J1]. The board makes the rest from the 6 V.

| Net | Made by | Feeds | Point |
|---|---|---|---|
| +12V | main control board, through the interconnect board | Lens motor driver, air assist fan, bus side of [U19][head-U19] | [R2C][head-R2C] |
| +6V | [U5][interconnect-U5] on the interconnect board | LEDs, lens purge fan, measuring laser, [U1][head-U1] | [T1A][head-T1A] |
| +3V3 | [U1][head-U1], from +6V | Processor, lens motor logic, sensors, beam amplifier, [U2][head-U2], [U3][head-U3], [U5][head-U5] | [R2A][head-R2A], through [RX8][head-RX8] |
| +3V0 | [U2][head-U2] and the filter bead [LX1][head-LX1], from +3V3 | Camera | [N4A][head-N4A] |
| +2V8_CAM | [U3][head-U3], from +3V3 | Camera | [M4C][head-M4C] |
| +1V5_CAM | [U5][head-U5], from +3V3 | Camera | [M4B][head-M4B] |

[U2][head-U2], [U3][head-U3] and [U5][head-U5] are always on. Without 6 V, everything on the board is dead
except the 12 V side of the motor driver and of the bus buffer.

## Head cable and I2C bus

- **Control lines:** LASER_ON_HEAD, HEAD_IRQ, Z_DIR and Z_STEP pass the resistor
  array [RNX1][head-RNX1]. [U20][head-U20] clamps voltage spikes on them.
- **I2C bus:** on the cable, the bus works at 12 V, because a higher voltage stands up
  better to noise on a long, moving cable. Its two lines pass the resistor array [RNX2][head-RNX2]. [U19][head-U19] translates between this bus and
  the 3.3 V bus on the board.
- **On the 3.3 V bus**, at [P2E][head-P2E] (data) and [P2F][head-P2F] (clock): the processor [U11][head-U11], the
  accelerometer [U4][head-U4] at address 0x1e and the camera [U6][head-U6] at address 0x36.

## Processor

[U11][head-U11] is a small microcontroller with its own firmware. The control board reads and
writes its registers over the I2C bus. With HEAD_IRQ it calls the control board.

| It does | With |
|---|---|
| Sets the brightness of the white and the UV LED | [P2C][head-P2C], [P2D][head-P2D] |
| Sets the speed of the air assist fan and counts its turns | [N1A][head-N1A], [P1C][head-P1C] |
| Switches the lens purge fan and measures its current | [P2A][head-P2A], [P2B][head-P2B] |
| Switches the measuring laser | [P1E][head-P1E] |
| Enables the lens motor and sets its current and step size | [R2F][head-R2F], [P2J][head-P2J], [P2H][head-P2H] |
| Reads the lens position sensor | [N2A][head-N2A] |
| Measures the signal of the beam detector | [N4E][head-N4E], [N4F][head-N4F] |

It starts when 3.3 V is there: [RX32][head-RX32] and [CX16][head-CX16] hold the reset line [R1C][head-R1C] low for a
moment, then it goes high. [RX5][head-RX5] keeps the NMI line [R1A][head-R1A] high. LASER_ON_HEAD
reaches pin 22 at [P1F][head-P1F], but the factory firmware does not use it.

## Lens motor

[U12][head-U12] drives the small stepper motor that moves the focus lens.

- **Steps:** each pulse on Z_STEP ([R2E][head-R2E]) moves the motor one step. Z_DIR ([P2K][head-P2K]) sets the
  direction. Both come directly from the control board. [RX34][head-RX34] and [RX11][head-RX11] hold them
  low when the cable is off.
- **Step size:** [P2H][head-P2H] low gives full steps, high gives half steps.
- **Enable and reset:** the driver works with ENABLE ([R2F][head-R2F]) low and RESET ([R2D][head-R2D]) high. Both
  come from the processor.
- **Current:** the processor sets a voltage with its digital-to-analog converter. It
  reaches the driver through [RX15][head-RX15] as Z_VREF ([P2J][head-P2J]). The driver switches each
  coil so that the voltage across its resistor, [RX12][head-RX12] or [RX13][head-RX13], follows Z_VREF:
  the current is Z_VREF / (8 x 0.5 Ω), so 1 V gives 0.25 A.
- **Gate supply:** [CX7][head-CX7], [CX8][head-CX8] and [CX9][head-CX9] belong to the charge pump, which makes a
  voltage above 12 V for the upper transistors in the driver.
- **HOME:** [P2L][head-P2L] goes low when the driver is at the start of its step table. It does not show
  the position of the lens.

The position comes from [U14][head-U14], a magnetic sensor. Its output LENS_HALL ([N2A][head-N2A]) has the
pull-up [RX40][head-RX40] to 3.3 V. The machine moves the lens until this signal changes, and
counts the steps from there.

## Accelerometer

[U4][head-U4] measures the movement of the head. It is on the I2C bus, and its interrupt goes
to the processor through [RX31][head-RX31].

## Lights

Both LEDs hang on 6 V. Their lower ends come back over the flex cable and are
switched to ground:

| LED | Signal | Transistor | Current set by |
|---|---|---|---|
| White | WHITE_LED_PWM, [P2C][head-P2C] | [Q3][head-Q3] | [RX16][head-RX16], 5.6 Ω |
| UV | UV_LED_PWM, [P2D][head-P2D] | [Q2][head-Q2] | [RX18][head-RX18], 4.3 Ω |

A high level switches the LED on. The brightness follows from the pulse width. [RX17][head-RX17]
and [RX19][head-RX19] keep the LEDs off while the processor starts.

## Fans

- **Air assist fan:** it gets 12 V all the time over [J4][head-J4]. AIR_PWM ([N1A][head-N1A]) sets its speed. Its
  tachometer gives 8 pulses per turn and comes back through [RX27][head-RX27]; [DX1][head-DX1] clamps the signal and [RX28][head-RX28] pulls it up
  to 3.3 V.
- **Lens purge fan:** it gets 6 V at [J5][head-J5]. [Q4][head-Q4] switches the other wire to ground with a high
  level at [P2A][head-P2A]. The fan has no tachometer. The processor measures its current at
  [RX21][head-RX21] instead: current = voltage at [P2B][head-P2B] / 5.6 Ω.

## Measuring laser

The red laser puts a dot on the material. From the place of the dot in the camera
picture, the machine gets the height of the material.

[P1E][head-P1E] high switches [U15][head-U15] on, and 6 V reaches the laser at [P1D][head-P1D]. [U18][head-U18] keeps the light
constant: the light sensor in the laser housing sends a current back ([P1B][head-P1B]). Much light
turns on the first transistor of [U18][head-U18], which takes drive away from the second one. The second one
carries the current of the laser diode ([P1A][head-P1A]), so the light goes down again.

## Beam detector

[U10][head-U10] sees infrared light that the laser beam scatters on its way to the mirror. Its signal is small and goes as a
pair through [RX38][head-RX38] and [RX39][head-RX39] to the amplifier [U8][head-U8].

- **Gain:** the processor sets it with two pins, each high, low or open. This gives
  steps from 1 to 1000. At power-on it is 1000.
- **Reference:** [U9][head-U9] with [RX29][head-RX29], [RX30][head-RX30] and [CX12][head-CX12] makes BEAM_REF ([N4D][head-N4D]), the middle of
  the range of the amplifier. So the signal can move up and down.
- **Output:** the pair at [N4E][head-N4E] and [N4F][head-N4F] goes through a filter to the analog-to-digital
  converter of the processor.

## Camera

[U6][head-U6] takes its clock, 24 MHz, from [U7][head-U7] ([N4B][head-N4B]) and its three supplies from [U2][head-U2], [U3][head-U3] and
[U5][head-U5]. The control board sets it up over the I2C bus. The pictures go over
two data pairs and one clock pair straight to [J1][head-J1] and through the
interconnect board to the main control board.
