---
title: Theory of operation
description: How the Glowforge main control board works, with its supplies, processor, laser safety logic, motors, sensors and cameras
---

# Theory of operation

!!! danger "Unplug the machine first"

    This board runs on 3.3 V, 12 V and 40 V, but **the power supply of the same machine carries line voltage, about
    400 V DC, and 12,000 V or more**, and this board switches it on. The laser beam is invisible and can blind and burn.
    Trained, qualified professionals only. Read [Safety](/safety/) first.

The board is a small Linux computer with the electronics of the machine around it. The
processor [U18][control-U18] decides what happens. Two things do not depend on it alone: a logic
circuit holds back the two laser signals, and a small microcontroller, [U9][control-U9], reads the
analog sensors. "Calculated" means worked out from the part values.

## The board at a glance

<figure markdown>

[![What the board connects](images/theory-overview.svg)](images/theory-overview.svg)

<figcaption markdown="span">What the board connects (from sheet [1](schematic.md#sheet-1)).</figcaption>

</figure>

## Supplies

| Net | Comes from | Feeds |
|---|---|---|
| +3V3 | [J1][control-J1] pins 3 to 5, through [L2][control-L2] | All logic. There whenever the power switch is on |
| +12V | [J1][control-J1] pins 18 to 20, through [L3][control-L3] | Head and interconnect board, lid light, button, interlock |
| +40V | [J1][control-J1] pins 25 to 27, through [L6][control-L6] | The three motor drivers |
| VDD_DRAM | [U7][control-U7], from 3.3 V | Memory [U2][control-U2], [U3][control-U3] |
| VDD_CORE | [U4][control-U4], from 3.3 V | Processor [U18][control-U18] |
| +1V8 | [U14][control-U14], from 3.3 V | Wi-Fi module [U25][control-U25], clock [U16][control-U16], some pins of the processor |

<figure markdown>

[![The regulators for memory, processor core and 1.8 V](images/theory-supplies.svg)](images/theory-supplies.svg)

<figcaption markdown="span">The regulators for memory, processor core and 1.8 V (from sheet [3](schematic.md#sheet-3)).</figcaption>

</figure>

[U4][control-U4] and [U7][control-U7] are linear regulators. Two resistors at each set the output voltage.
[U14][control-U14] is a linear regulator with a fixed 1.8 V output. Its enable line comes from the
load switch [U13][control-U13].

## Start

1. The power switch is turned on. The power supply makes 3.3 V, and the regulators on this
   board make the memory, core and 1.8 V supplies.
2. [U8][control-U8] holds the processor in reset through [D2][control-D2] until the supply is good.
3. The processor starts on its 24 MHz crystal [Y1][control-Y1]. [RX40][control-RX40] and [RX41][control-RX41] hold both boot
   pins low, so that settings inside the processor choose where it starts from.
4. The firmware comes from the eMMC [U26][control-U26] and runs in the memory [U2][control-U2], [U3][control-U3].
5. The firmware sets 12V_EN high, and the power supply makes 12 V. With 40V_EN it does the
   same for the 40 V of the motors.

Before step 5 the motors and the high voltage part of the power supply have no supply: both
wait for the 40 V.

## Processor, memory and storage

[U18][control-U18] is an NXP i.MX 6 Solo. It works with two memory chips on a 32-bit bus: [U2][control-U2]
carries bytes 0 and 1, [U3][control-U3] bytes 2 and 3. They share the address lines and the clock
(sheets [5](schematic.md#sheet-5) and [6](schematic.md#sheet-6)). [U26][control-U26] keeps the firmware and the settings. [J9][control-J9] takes an
SD card (sheet [7](schematic.md#sheet-7)).

## Laser safety logic

Two signals to the power supply switch the laser: **HV_EN** turns the high voltage on, and
**LASER_ON** lets the beam through. Both come from logic chips, not from the processor. The
processor can ask for them, and the logic decides.

### Lid and button

<figure markdown>

[![Lid switches, button and button latch](images/theory-lid-button.svg)](images/theory-lid-button.svg)

<figcaption markdown="span">Lid switches, button and button latch (from sheet [8](schematic.md#sheet-8)).</figcaption>

</figure>

1. Each lid switch puts 3.3 V on its line while the lid is closed. [U17][control-U17] makes
   DOORS_CLOSED, which is high only when both lines are high.
2. When the lid opens, [U32][control-U32] sets the button latch in [U23][control-U23]. The processor can set it
   too, with LATCH_RESET.
3. Only a press of the button clears the latch. The button sends 12 V, and [RX80][control-RX80] and
   [RX81][control-RX81] bring it down to about 2.9 V (calculated). The processor cannot clear the
   latch.
4. While the lid is open, a press does not help: the set input of the latch wins.

So after every opening of the lid somebody has to press the button at the machine before
the laser can fire.

### Interlock, LASER_ON and HV_EN

<figure markdown>

[![Interlock latch, LASER_ON, charge pump and HV_EN](images/theory-laser.svg)](images/theory-laser.svg)

<figcaption markdown="span">Interlock latch, LASER_ON, charge pump and HV_EN (from sheet [9](schematic.md#sheet-9)).</figcaption>

</figure>

**Interlock loop.** [J8][control-J8] sends 12 V through the loop. [RX90][control-RX90] and [RX91][control-RX91] bring it
down to about 3.3 V (calculated). On the Pro the loop is the external interlock contact, on
the Basic and the Plus a jumper. A closed loop clears the interlock latch, the other half of
[U23][control-U23]. INTERLOCK_RESET from the processor sets it.

**An open loop does not set the latch by itself.** The processor sees the open loop on
INTERLOCK_N, and the firmware has to set the latch with INTERLOCK_RESET. From then on the
latch blocks the laser in hardware until the loop is closed.

**LASER_ON** passes two gates of [U17][control-U17]. It is high only while both latches are clear and the
processor holds LASER_ENABLE high.

**HV_EN** needs a closed lid and a living processor. The firmware sends pulses on
CHARGE_PUMP, and each pulse starts the timer [U1][control-U1] again. [CX90][control-CX90] and [RX92][control-RX92] set its
time, about 0.5 s (calculated). If the firmware hangs, the pulses stop, the timer runs out,
and HV_EN goes low.

| State | LASER_ON | HV_EN |
|---|---|---|
| Lid open | low | low |
| Lid closed again, button not pressed | low | high with pulses on CHARGE_PUMP |
| Button pressed, interlock latch clear | high when the processor sets LASER_ENABLE | high with pulses on CHARGE_PUMP |
| Interlock latch set | low | high with pulses on CHARGE_PUMP |
| Pulses on CHARGE_PUMP stop | not affected | low |

The processor reads back every stage through inverters, [U5][control-U5], [U6][control-U6] and [U24][control-U24], and can
tell which condition is missing. Both signals leave through [J1][control-J1]. What the power supply does with
them is on [HV drive and tube current](/power-supply/theory/hv-drive/), the firmware side on
docs.forgefirm.org: [safing chain](https://docs.forgefirm.org/technical/machine/safing-chain/).

LASER_PWM, the laser power, goes straight from the processor to [J1][control-J1]. It has no effect
while the two other signals are low.

!!! danger

    Never bridge or defeat a lid switch or the interlock circuit, also not for a test. They
    keep the laser off while the lid is open.

## Motors

<figure markdown>

[![Driver of the X motor. The two Y drivers are built the same way](images/theory-motor.svg)](images/theory-motor.svg)

<figcaption markdown="span">Driver of the X motor. The two Y drivers are built the same way (from sheet [10](schematic.md#sheet-10)).</figcaption>

</figure>

| Motor | Driver | Connector | Current set by |
|---|---|---|---|
| X | [U20][control-U20] | [J3][control-J3] pins 5 to 8 | X_VREF, [RX100][control-RX100], [RX101][control-RX101] |
| Left Y | [U21][control-U21] | [J3][control-J3] pins 1 to 4 | Y_VREF, [RX110][control-RX110], [RX111][control-RX111] |
| Right Y | [U22][control-U22] | [J7][control-J7] | Y_VREF, [RX120][control-RX120], [RX121][control-RX121] |

The drivers are DRV8825. The processor sends one pulse on STEP for each step and the
direction on DIR. Three MODE lines choose full steps or parts of a step. The driver chops
the 40 V to hold the current in each coil at the set value. It measures the current on a
0.50 Ω resistor per coil. The peak current is VREF / (5 × 0.50 Ω), so 1 V at VREF gives
0.4 A. [U9][control-U9] makes both reference voltages. A driver that is too hot or has a shorted
output pulls its FAULT line low.

The motor that moves the lens (Z) sits in the head and has its driver there. This board sends only Z_STEP and Z_DIR.

## Analog inputs, lid light and button light

<figure markdown>

[![The microcontroller U9 with its inputs and outputs](images/theory-pic.svg)](images/theory-pic.svg)

<figcaption markdown="span">The microcontroller U9 with its inputs and outputs (from sheet [13](schematic.md#sheet-13)).</figcaption>

</figure>

[U9][control-U9] is a PIC microcontroller on the SPI bus of the processor. It does three jobs:

- **It measures**: the two coolant sensors, the cooler sensor, the four infrared sensors in
  the lid, the temperature of the power supply, the high voltage and the tube current.
- **It dims** the lid light with LID_LED_PWM and the three colors of the button through
  [Q7][control-Q7], [Q8][control-Q8] and [Q9][control-Q9].
- **It sets the motor current** with X_VREF and Y_VREF.

If [U9][control-U9] fails, all of these fail together.

## Head, cooling and fans

The signals for the head, the coolant pump, the cooler, the heater and the exhaust fan leave
through [J2][control-J2] (sheet [14](schematic.md#sheet-14)). The power switches for them are on the
[interconnect board](/interconnect-board/). This board sends only logic signals, each
through a ferrite bead and a 100 Ω resistor.

The processor talks to the head over an I2C bus. [U40][control-U40] lifts this bus to 12 V for the long
cable, which makes it less sensitive to noise. A second buffer on the interconnect board
passes it on.

The two intake fans plug into the power supply. Their speed signal FAN_PWM and their
tachometer signals go through [J1][control-J1].

## Cameras

<figure markdown>

[![Camera switch](images/theory-camera.svg)](images/theory-camera.svg)

<figcaption markdown="span">Camera switch (from sheet [16](schematic.md#sheet-16)).</figcaption>

</figure>

The lid camera and the head camera share one input of the processor, so only one of them
can send a picture at a time. [U19][control-U19] switches between them: CAM_SEL low is the lid camera,
high the head camera. [U30][control-U30] and [U31][control-U31] filter the lines and protect them from static
electricity.

## Wi-Fi, sound and motion sensor

- **Wi-Fi** (sheet [17](schematic.md#sheet-17)): the module [U25][control-U25] with the antennas at [J11][control-J11] (antenna 1) and
  [J10][control-J10] (antenna 2). [U16][control-U16] gives it a 32.768 kHz clock.
- **Sound** (sheet [18](schematic.md#sheet-18)): the processor makes a PWM signal. Two resistors and two capacitors
  turn it into audio, [U11][control-U11] buffers it, and [U12][control-U12] drives the speaker at [J6][control-J6].
- **Motion sensor** (sheet [20](schematic.md#sheet-20)): [U15][control-U15] is an accelerometer on the I2C bus of the processor.
