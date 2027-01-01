---
title: Test controller
description: Hand-wired RP2040-Zero that switches the rails and the HV through the ribbon connector
---

# Test controller

--8<-- "includes/supply-danger.md"

The test controller is a Waveshare RP2040-Zero module, wired by hand to a 30-pin ribbon connector. It takes the place of the control board of the machine: it switches 12 V and 40 V, fires the HV, reads the two rails and the HV current, and gives the scope a trigger. A terminal program on the USB port shows its screen. Nothing else needs to be installed on the computer.

!!! danger

    The controller switches a supply that puts out 12,000 V or more. **It switches every output when you tell it to, in any order. It does not check anything first, and no reading switches an output off.** It is a measuring aid, not a safety device. Tie GND to earth, connect the HV dummy load, keep the ARM switch off while you touch anything, and discharge the supply before you work on it.

## Wiring

<figure markdown>

[![Wiring of the test controller in short](images/controller-wiring-overview.svg)](images/controller-wiring-overview.svg)

<figcaption markdown="span">The wiring in short.</figcaption>

</figure>

<figure markdown class="sheet">

[![Circuit of the test controller wiring](images/schematic/test-controller-wiring.svg){ loading=lazy }](images/schematic/test-controller-wiring.svg)

<figcaption markdown="span">The full circuit.</figcaption>

</figure>

- **ARM switch** in the wire of HV_EN and **FIRE button** in the wire of LASER_ON: with either one open the HV stays off, whatever the program does.
- **D1** protects the input for the HV current. Do not leave it out.
- The 3.3 V of the supply (ribbon pins 3 to 5) must never touch the 3V3 pin of the module.
- Loads at the ribbon: at most 0.5 A per contact and 1.5 A for each rail.

## Firmware

[Download gf-test-controller.uf2](files/gf-test-controller.uf2){ .md-button download }

Firmware 0.3 for the RP2040-Zero. It contains code of the Raspberry Pi Pico SDK (BSD 3-Clause license) and of TinyUSB (MIT license): [license texts](files/firmware-licenses.txt).

### Load the firmware

1. Unplug the module. Hold its **BOOT** button, plug in the USB cable, then let go. A drive named **RPI-RP2** appears.
2. Copy **gf-test-controller.uf2** to that drive. The drive disappears and the module starts. The LED turns green.
3. With an older version already on the module, type `:update` in the terminal instead of using the button. All outputs go off first. Saved settings stay.

### Open the terminal

| Computer | What to use |
|---|---|
| Windows | Find the COM number in Device Manager under Ports. In PuTTY choose Serial, enter for example COM5, and open. The speed does not matter. The window needs at least 80 columns and 25 rows. |
| Linux, macOS | `screen /dev/ttyACM0` or `screen /dev/tty.usbmodem*` |
| Odd characters in place of lines | Type `:ascii on` and Enter, then `:save`. |

### Dry check: module alone, no supply connected

| Do this | You should see |
|---|---|
| Open the terminal | The screen shown in [The screen](#the-screen). The inputs are open, so ignore the voltages. The LED is green. If it is red, type `:led swap` and `:save`: some modules have red and green exchanged. |
| Press 1, then 2 | GP2, then GP3 goes to 3.3 V (meter to GND). After 3 seconds a note says that the rail did not come up. The pins stay on. |
| Press 3, 4, 5 | GP6 (HV_EN) and GP7 (LASER_ON) go to 3.3 V. GP8 (LASER_PWM) shows about 0.8 V on a meter, which is 25 %. The LED turns amber, then red. The ARM switch and the FIRE button are in the wires, so measure at the module. |
| Press the space bar | GP6, GP7 and GP8 go to 0 V. GP2 and GP3 stay on. |
| Press 0 | Everything is off. |
| Pull the USB cable | Everything is off. |

## The screen

```text
┌─ GF-ECA-00282 TEST CONTROLLER ─────────────── fw 0.3 ── 00:00:06 ───────┐
│ OUTPUTS                            │ HV DRIVE                           │
│ [1] 12 V       ON   12.07 V ok     │ State    HV ON, pattern            │
│ [2] 40 V       ON   42.54 V ok     │ Power     50.0 %  (10.00 mA)       │
│ [3] HV_EN      ON                  │ Mode     CONTINUOUS                │
│ [4] LASER_ON   ON    pattern       │          until stopped             │
│ [5] LASER_PWM  ON    50.0 %        │ Trigger  50 us before LASER_ON     │
│                                    │ ARM and FIRE are in the wires      │
│ Temp sensor      1.71 V            │ HV OK    high                      │
├────────────────────────────────────┴────────────────────────────────────┤
│ HV current  10.00 mA   peak 10.03   [##########..........]  20 mA       │
│ HV (calc)    6.10 kV   load 610k     61 W   resistor heat   0 %         │
├─────────────────────────────────────────────────────────────────────────┤
│ 00:00:00  12 V up in 50 ms                                              │
│ 00:00:00  40 V up in 58 ms                                              │
│ 00:00:01  Power 50.0 %, 10.00 mA                                        │
│ 00:00:01  Pulse 1 ms x 20 every 100 ms at 50.0 %                        │
│ 00:00:03  HV off, all pulses sent. Average 7.13 mA, peak 9.59 mA        │
│ 00:00:04  Continuous until stopped                                      │
├─────────────────────────────────────────────────────────────────────────┤
│ 1-5 outputs  0 all off  F fire  SPACE HV off  P power  M mode  E edit   │
│ T trigger  S sweep  C calibrate  L log  : type a command  ? help        │
└─────────────────────────────────────────────────────────────────────────┘
HV IS ON. SPACE stops it
```

|   | Area | Meaning |
|---|---|---|
| 1 | Outputs | One line for each output, with the key that switches it. Rails show their reading: **ok** in range, **..** on its way, **??** not in range after 3 seconds. Below them: the voltage of the temperature signal. |
| 2 | HV drive | State, power, pattern for the F key, trigger, HV_OK of the supply. The controller cannot see the ARM switch and the FIRE button. |
| 3 | HV current | Reading of the supply's own current signal, with the peak of the last run. |
| 4 | HV (calc) | Not a measurement: HV current times the load resistance that you set. Resistor heat estimates how warm one dummy load resistor is. 100 % is 450 J. |
| 5 | Messages | The last six, with the time since start. Lines with **Note:** point out a reading. They switch nothing. |
| 6 | Keys and entry line | Keys act at once. A command starts with a colon and ends with Enter. |

Shown: a continuous run with a simulated supply. The colors of the module LED: green = HV off, amber = HV_EN on, red = HV on.

## First run with a supply

| Step | Do this |
|---|---|
| 1 | Tie GND to earth. Connect the dummy load and the 10 kΩ sense resistor, load in open air, nobody near it. ARM switch off. |
| 2 | Plug in the USB cable first, open the terminal, then switch on the mains. |
| 3 | Type `:load 610k` and `:sense 10k` with your measured values, then `:save`. 610k is the whole string with the sense resistor. |
| 4 | Press 1, wait for `12 V up`. Press 2, wait for `40 V up`. The supply fan runs from 12 V. |
| 5 | Type `:pulse 10% 1ms x1`. |
| 6 | Turn the ARM switch on. Hold the FIRE button and press F: one pulse goes out. Check LASER_ON, LASER_PWM and the HV current on the scope. If FIRE is open, no HV comes out until you press it. |
| 7 | Raise power and length in small steps and watch the HV current. The space bar stops the HV. |
| 8 | Before you go near the load: ARM switch off, mains off, then discharge the HV output to GND. |

## Keys and commands

### Keys

| Key | What it does | Key | What it does |
|---|---|---|---|
| 1, 2 | 12 V, 40 V on or off | F | Fire: starts the pattern that the screen shows |
| 3 | HV_EN on or off, steady | M | Next pattern: continuous, pulse, step, sweep |
| 4 | LASER_ON on or off, steady. The scope trigger goes with it | E | Edit the numbers of the current pattern |
| 5 | LASER_PWM on or off, at the set power | S | Set up a sweep |
| 0 | Everything off | T | Set the trigger offset |
| Space, Esc | HV off: pattern, HV_EN, LASER_ON, LASER_PWM. The rails stay on | P, + and - | Set the power, 1 % more or less, also while the HV is on |
| : or ? | Type a command, show the help | C, L | Calibrate the HV current, start the data log |

The outputs 1 to 5 work at any time, also while the HV is on. The pattern of the F key uses HV_EN, LASER_ON and LASER_PWM itself, so 3, 4 or 5 ends a running pattern. While the HV is on, any key without a job during HV (0 to 5, +, -, P, L, colon and ? have one) switches it off too.

### Commands (type a colon first, Esc cancels)

| Command | Meaning | Limits |
|---|---|---|
| `12v on|off`, `40v on|off` | Rails |   |
| `hven on|off`, `laser on|off`, `pwm on|off` | HV_EN, LASER_ON and LASER_PWM, steady until you switch them off |   |
| `off`, `stop`, `fire` | Everything off, HV off, start the pattern |   |
| `power 50%` or `power 10mA` | Laser current. 100 % is 20 mA. Works during a continuous run too | 0 to 100 % |
| `cw 5s`, `cw on` | Continuous run that ends after this time, or runs until you stop it | from 1 ms |
| `pulse 100% 1ms x20 every 100ms` | Pulse train: power, length, number, period | 10 µs to 50 s, period 1 ms to 50 s |
| `step 20% 80% at 50ms for 200ms` | One run that changes power on the way. The scope trigger marks the change | 1 ms before and after it, 50 s in all |
| `sweep 5% 100% x10 500ms` | Power in equal steps, for a curve of current against setting | 1 to 99 steps of 50 ms or more |
| `trig 50us`, `trig -2ms` | Scope trigger on GP9 before LASER_ON, or after it with a minus. Cut to fit a short pulse period | 10 ms each way |
| `pwm 20kHz` | Frequency of LASER_PWM | 1 to 50 kHz |
| `load 610k`, `sense 10.02k` | Measured resistance of the whole HV load, and of the sense resistor in its return | 100k to 2M, 100 to 100k |
| `cal 100.3V` | After a steady run: the voltage your meter showed across the sense resistor | Corrects by 10 % at most |
| `detach on|off` | On: the HV stays on when the terminal closes. Off is the setting at delivery |   |
| `log on|off`, `status` | Readings as comma-separated text for the log function of the terminal program, one line with all readings |   |
| `plain`, `screen`, `ascii on`, `led swap` | Plain text lines for scripts, back to the screen, plain line characters, exchange red and green |   |
| `save`, `update` | Keep the settings, load new firmware. Both end a running pattern |   |

## What switches the HV off

| Cause | How |
|---|---|
| You: space bar, Esc, 0, the `stop` and `off` commands, any key without a job during HV | The firmware takes HV_EN, LASER_ON and LASER_PWM low |
| The end of the time, pulse count or sweep that you set for a pattern | The same |
| ARM switch off or FIRE button released | They open the wires of HV_EN and LASER_ON. The supply pulls both low |
| The terminal closes, because then no key can stop it. `detach on` turns this off | The same |
| The USB cable is pulled | The module has no power, and the supply pulls every enable signal low |
| The firmware hangs | The watchdog restarts the module after 100 ms, with all outputs off |

### Notes on the screen

These readings write one yellow line for each run. **They do not stop the HV, and they do not keep you from starting it.**

| Note | When |
|---|---|
| HV current | Above 22 mA |
| Under half of the set current | For 20 ms of on-time: load open, ARM switch or FIRE button open |
| 12 V or 40 V | Outside 11.0 to 13.2 V or 38 to 46 V, or not there 3 seconds after switching on |
| HV OK is low | For more than 5 ms. Shorter dips are counted beside HV OK |
| Dummy load resistors at 100 % heat | 450 J in one 50 kΩ resistor, about 30 s at 20 mA |
| No readings from the ADC | Nothing has come from the converter for 5 ms. Pull the USB cable and plug it in again |

### Numbers you can adjust

- **Heat of the dummy load.** The heat on the screen assumes 5 W of cooling and 450 J per resistor, for 50 W resistors without a heat sink. Nothing stops a run that is too long for them. Check a resistor after each run with an infrared thermometer, from a distance.
- **HV current.** 20 mA is 2.20 V at GP26. Compare it with the voltage across the sense resistor in a `cw` run at 10 mA or more, then use `cal`.
- **LASER_PWM.** It starts at 20 kHz. 100 % is 3.3 V on the pin.
- **Settings.** `save` reads the flash back and says so if that fails.

### Scope and logic probe

GP9 is the trigger output. In the pulse and continuous modes it rises 50 µs before LASER_ON unless you change it. In the step mode it rises at the change of power. LASER_ON is GP7, LASER_PWM is GP8. Pulse edges are timed by hardware in steps of 0.1 µs.
