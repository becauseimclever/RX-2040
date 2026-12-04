# RX-2040

RX-2040 is an open hardware handheld game controller built around the
[Pimoroni PGA2350](https://shop.pimoroni.com/en-us/products/pga2350) (RP2350B)
and intended for [GP2040-CE](https://gp2040-ce.info/) firmware. It has a
DualShock-style form factor with a custom, legally distinct shell.

The project focuses on physical fitment and electronics. Firmware development
and configuration are out of scope.

## What we're building

- **Controls:** eight face buttons, including a four-button D-pad; Select,
  Start, Home, and Capture buttons; two analog sticks; and four shoulder buttons.
- **Display:** an OLED module on the center front of the controller.
- **Power:** a rechargeable LiPo battery managed by a
  [Pimoroni LiPo Amigo Pro](https://shop.pimoroni.com/en-us/products/lipo-amigo),
  with one USB-C port for charging and data.
- **Wiring:** no custom PCB. Buttons use small tactile switches on perfboard
  under printed caps, with a rocking D-pad that prevents SOCD (pressing
  opposite directions at once). Connections are soldered or wire-wrapped and
  routed through 3D-printed mounts and grooves inside the shell.
- **Fabrication:** the shell and other custom parts are 3D printed or laser cut.
  They are assembled with M2 and M3 screws, using heat-set inserts where
  possible.
- **Wireless:** a
  [Pimoroni RM2 breakout](https://shop.pimoroni.com/en-us/products/rm2-breakout)
  wired directly to the PGA2350 for Bluetooth support.

## Project status

The project is in the requirements stage. See the
[requirements](docs/requirements.md) for the component details, pin budget, and
open questions.

## Repository contents

| Path | Contents |
| --- | --- |
| [`docs/`](docs/README.md) | Requirements and design documentation. |
| `cad/` | Autodesk Fusion `.f3d` source files for the enclosure, mounts, and other custom parts. |
| `cad/scripts/` | Fusion Python scripts that generate reference models of purchased components, such as the LiPo Amigo Pro. Each component is built in its own document for reuse. |
| `stl/` | Print-ready `.stl` exports of the custom parts. |

The `cad/` and `stl/` folders will be added as the design develops. We share the
design files so others can build, modify, and remix the controller. If the
`.f3d` files become too large for the repository, they will be hosted elsewhere,
such as [Printables](https://www.printables.com/), and linked from here.

## License

See [LICENSE](LICENSE).
