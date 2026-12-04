# Project requirements

## Overview

Build a custom handheld game controller using the
[Pimoroni PGA2350 MCU board](https://shop.pimoroni.com/en-us/products/pga2350?variant=42092629229651)
and intended for GP2040-CE firmware. There is a single build, which includes the
[Pimoroni RM2 breakout](https://shop.pimoroni.com/en-us/products/rm2-breakout?variant=53492995719547)
for Bluetooth and wireless support.

The scope is physical fitment and electronics. Firmware development and
configuration are outside this project's scope.

## Core components

| Component | Role | Key details | Approx. size (L x W x H) |
| --- | --- | --- | --- |
| [Pimoroni PGA2350](https://shop.pimoroni.com/en-us/products/pga2350?variant=42092629229651) | Microcontroller | RP2350B; 48 GPIO, 8 of which (GP40-GP47) can be ADC inputs; 16 MB flash; 8 MB PSRAM with chip select on GP47 through a cuttable trace; 64 pins on a 2.54 mm pin grid; 3V-5.5V input on the VB pin; on-board 3V3 regulator rated for 300 mA | 25.4 x 25.4 x 3.6 mm |
| [Pimoroni LiPo Amigo Pro](https://shop.pimoroni.com/en-us/products/lipo-amigo?variant=39779302539347) | Charging and battery management | USB-C input; MCP73831 charger at 200 mA by default, or up to 500 mA with the FAST CHARGE pads bridged; XB6096I2S battery protection that limits charge and discharge to about 1 A; JST-PH battery and output connectors; power on/off button; charge LED; can power the load while charging | 36 x 23 x 7 mm, including connectors |
| [Pimoroni RM2 breakout](https://shop.pimoroni.com/en-us/products/rm2-breakout?variant=53492995719547) | Bluetooth and wireless | Raspberry Pi RM2 module (CYW43439), the same wireless chip used on Pico W; 3.0V-3.3V input; solder pads and an SP/CE connector | 23.8 x 20.4 x 4.7 mm |

## Controls and display

- Eight face buttons, including four directional buttons forming the D-pad.
- Select, Start, Home, and Capture buttons.
- Two analog sticks.
- Four shoulder buttons.
- An OLED module on the center front of the controller.

Control placement and display size are to be determined.

### Buttons and D-pad

- Mount small momentary tactile switches on perfboard. Each button is a
  3D-printed cap that sits over its switch and is guided by the shell.
- Group switches onto perfboard sections by cluster, such as the face buttons,
  the D-pad, and the Select, Start, Home, and Capture buttons. Off-the-shelf
  perfboard does not count as a custom PCB.
- Use a one-piece rocking D-pad that pivots on a center point, so the player
  cannot press opposite directions at the same time. This prevents
  simultaneous opposing cardinal directions (SOCD) mechanically, in addition to
  any firmware SOCD handling.

### Pin budget

The PGA2350 has enough I/O for the planned controls without additional
multiplexing hardware:

| Function | Pins | Notes |
| --- | --- | --- |
| Face buttons, D-pad, Select, Start, Home, and Capture | 12 digital | |
| Shoulder buttons | 4 digital | Assumes digital shoulder buttons. |
| Analog stick axes | 4 ADC | Uses GP40-GP46. GP47 is used for PSRAM chip select unless its trace is cut. |
| Analog stick click buttons | 2 digital | Only needed if the stick clicks are used. |
| OLED display | 2 (I2C) | Assumes an I2C module. |
| RM2 breakout | 4 | GP23, GP24, GP25, and GP29. |

Reserve GP23, GP24, GP25, and GP29 for the RM2 breakout. Do not assign them to
controls or the display.

## Power and connectivity

- Battery powered by a single-cell LiPo or Li-ion battery with a JST-PH
  connector.
- Use the
  [Pimoroni LiPo Amigo Pro](https://shop.pimoroni.com/en-us/products/lipo-amigo?variant=39779302539347)
  for battery management.
- Power the PGA2350 VB pin from the LiPo Amigo Pro's output connector. The
  output tracks battery or USB voltage, up to about 4.2V, which is within the
  VB pin's 3V-5.5V input range.
- Use the LiPo Amigo Pro's USB-C connector as the controller's only USB-C port
  for charging and data.
- Solder wires from the LiPo Amigo Pro's rear D+ and D- test pads (TP_D+ and
  TP_D- on the schematic) to the
  corresponding USB data connections on the PGA2350. USB 2.0 Full Speed
  tolerates short hand-wired runs, so strict differential-pair routing is not
  required. Keep the two wires short, about the same length, and twisted
  together where practical.
- The controller is intended for GP2040-CE firmware.
- Connect the Pimoroni RM2 breakout directly to the PGA2350 with wires, without
  additional supporting components for the RM2:

  | RM2 signal | PGA2350 pin |
  | --- | --- |
  | WL_ON | GP23 |
  | DAT | GP24 |
  | CS | GP25 |
  | CLK | GP29 |
  | 3V3 | 3V3 |
  | GND | GND |

  These are the default Pico W wireless pins, so no pin reassignment is needed.
  By default, the RM2 breakout ties BL_ON to WL_ON; a cuttable trace on the
  rear can separate them if needed.

## Enclosure and fabrication

- Design a custom handheld shell with a form factor similar to a PlayStation
  DualShock controller while creating a legally distinct design.
- Fabricate the shell and other custom physical parts using 3D printing or
  laser cutting. Electronic components and other purchased parts are not
  expected to be fabricated this way.
- Do not fabricate a custom PCB; use wires to connect the components.
- Make internal electrical connections by soldering or wire-wrapping. Make
  power connections with wire thick enough for the current. The battery and the
  LiPo Amigo Pro's output can use the board's JST-PH connectors.
- Design 3D-printed mounts for the components and grooves to route and retain
  the wires inside the enclosure.
- Allow user access to the USB-C port and the LiPo Amigo Pro's power button,
  and make the charge LED visible from outside the enclosure.
- Use M2 or M3 screws and other standard metric hardware for all mechanical
  fastening. In 3D-printed parts, use brass heat-set inserts for threads
  wherever the wall thickness allows; otherwise, screw directly into the plastic
  or use a nut.
- Select the enclosure construction, materials, mounting, and assembly methods
  during design.

### Electronics stack

Arrange the core electronics as a layered stack in the center of the
controller:

1. **Bottom layer:** the LiPo Amigo Pro, with its components facing the outside
   of the shell so the power button can be pressed through the enclosure.
   Position the board so the USB-C port lines up with an opening in the shell
   edge.
2. **Middle layer:** a 3D-printed mounting plate or carrier that holds the
   PGA2350 and the RM2 breakout. Include wire channels and pass-throughs between
   layers.
3. **Top layer:** the OLED module, behind a window in the center front of the
   shell.

The battery and the controls are not part of the stack. They mount elsewhere in
the shell and connect to the stack with wires.

## Design files

- Model the enclosure and mounts in Autodesk Fusion and publish the `.f3d`
  source files in this repository so others can modify them. If the `.f3d`
  files become too large for the repository, leave them out and host them
  elsewhere, such as [Printables](https://www.printables.com/), with a link from
  this repository.
- Publish print-ready `.stl` exports of each fabricated part alongside the
  source files.
- Keep the published exports up to date with the source designs.

## Open questions

### Electronics

- Which PGA2350 pins carry USB D+ and D-?
- Should the stick click buttons be wired?
- Should the shoulder buttons be digital, or should any of them be analog
  triggers that need additional ADC inputs?
- Which pin assignments should be used for the buttons, analog sticks, and
  OLED?
- Which OLED module should be used, and does it use I2C or SPI?
- Which analog stick modules should be used, and do they run from 3.3V?
- Which tactile switch should be used? Consider footprint (for example, 6 mm x 6
  mm or smaller), body and actuator height, actuation force, and tactile feel.
  Do all buttons use the same switch?
- How are button caps retained and guided? For example, a flange inside the
  shell, guide bosses, or a printed retainer plate. What travel and clearance
  are needed?
- How is the D-pad rocker built? Consider the pivot design (a center nub or
  post), the travel limit for each direction, whether diagonals are allowed,
  and how the rocker is retained.
- How do the perfboard sections mount to the shell? For example, M2 screws into
  heat-set inserts, and how standard 2.54 mm perfboard is cut and drilled.
- Do the shoulder buttons use the same tactile-switch-and-perfboard approach,
  or a different switch, such as a microswitch, for longer travel?
- How are the analog stick modules mounted and wired?
- Which wire gauges and types should be used, for example 30 AWG wire-wrap wire
  for signals and heavier stranded wire for power? Which parts need wire-wrap
  pins or headers?
- Does the 3.3V load, including the OLED and the RM2 breakout during wireless
  activity, fit the PGA2350 regulator's 300 mA rating?
- Is a battery voltage measurement needed? If so, it requires a voltage divider
  and an ADC input.

### Power

- What battery capacity and physical size fit the enclosure, and what runtime
  is required?
- Should the FAST CHARGE pads be bridged to charge at 500 mA instead of 200 mA?
- Near the bottom of the battery's voltage range, the PGA2350's 3.3V regulator
  may fall out of regulation. Is that acceptable, or is a different power path
  needed?
- Should the battery be replaceable without disassembling the enclosure, for
  example through a battery door?

### Enclosure

- Where does the electronics stack sit relative to the triggers, the shoulder
  buttons, and the shell's top edge, so the USB-C port and power button line up
  with shell openings?
- How tall is the stack, and does it fit the shell depth at the center? The
  bottom layer alone is about 7 mm.
- How will the stack layers be fastened together and to the shell, for example
  with M2 standoffs and screws?
- Where does the battery go: in a grip, under the stack, or elsewhere?
- How far must the RM2 antenna be kept from the battery, the ground wiring, and
  any metal in the shell?
- How will the LiPo Amigo Pro's power button and charge LED be exposed through
  the shell, for example with an extension button and a light pipe?
- Which screw size goes where? For example, M2 could hold the electronics and
  small mounts, and M3 could hold the shell halves together. Which screw lengths
  and heat-set insert sizes are needed?
- Which parts will be 3D printed and which will be laser cut, and with which
  materials?

### Repository and sharing

- Which license should apply to the shared `.f3d` and `.stl` files? The
  repository currently uses the MIT License, which is written for software. A
  Creative Commons license is more common for hardware design files.
- What file size makes the `.f3d` files too large to keep in the repository?
  For reference, GitHub warns about files over 50 MB and blocks files over
  100 MB.
