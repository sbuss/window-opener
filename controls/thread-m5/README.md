# M5.3 Wi-Fi controller — documented thermal protection

[Visual review](review.html) · [Parts and prices](PRICING.md) · [Build package](release/M5.3-build-package.zip) · [Assembly](ASSEMBLY.md) · [Firmware and pairing](INSTALL.md) · [Commissioning](COMMISSIONING.md) · [Pulley pickup](ENCODER.md)

The custom 100 × 55 mm carrier has 49 factory-assembled SMT components. You install the stock XIAO ESP32-C6, Pololu motor driver, RECOM regulator and screw terminals afterward. Tap OPEN or CLOSE to travel to a physical endpoint; tap either direction while moving to stop. A separate normally closed STOP button gates motor enable electrically. Local operation works without a network.

The supplied firmware uses **Matter over Wi-Fi**. Your access point provides radio coverage; the Google TV Streamer communicates across the home network. Bluetooth supplies the Wi-Fi credentials during commissioning. No additional Thread router, Ethernet or PoE hardware is required. The existingPCB still uses its wall-box layout;opener integration is proposed. Both locations may be hot. M5.3 removes undocumented externalNTC temperature cutoffs and retains the driver’s built-in thermal fault handling. See[thermal guidance](THERMAL_GUIDANCE.md) and[wiring options](WIRING_OPTIONS.md).

The magnetic pickup measures the existing pulley itself, using eight evenly spaced captured magnets and a stock Hall sensor. One printed carrier attaches above an existing clamp nut;eight identical small capsules attach to the pulley. It needs no additional axle or coupling. The buying list includes its parts, a longer stock M4 bolt and three additional signal wires. Eight pulses per turn give about392counts per full stroke. Counts are diagnostic: direction is inferred while running, and Google Home receives open/close/stop functionality without percentage positioning. Independent endpoint switches remain required.

## Manufacturing files

Send these files to the PCB manufacturer:

- `manufacturing/M5-gerbers.zip`: two layers, 100 × 55 mm, 1.6 mm FR4, 1 oz copper, green mask, lead-free HASL.
- `manufacturing/BOM-JLCPCB.csv`: exact parts for 49 SMT placements.
- `manufacturing/CPL-JLCPCB.csv`: top-side placement. Compare the factory preview against pad 1 before ordering.

The estimate covers five bare boards with two top sides assembled. One set of stock modules is priced; the second assembled carrier is a spare. You chose an estimate instead of JLCPCB sign-in. Factory part matching, placement approval and ordering have not occurred.

Editable electronics are in `hardware/M5.kicad_pro`, `.kicad_sch` and `.kicad_pcb`. Generators, routed source, router session and exports are included. Rebuilding placement overwrites routes, so inspect native edits first. Firmware source, flash binaries and exact build manifest are in `firmware/`.

T9 metalwork and existing ASA guards remain unchanged. Use the preserved [SendCutSend ZIP](../../revisions/rev-t9-value-drive/output/sendcutsend_rev_t9.zip) and [existing print ZIP](../../revisions/rev-t9-value-drive/output/asa_print_rev_t9.zip). The separate pickup native CAD, STEP and two new STL files are under `encoder/`. Only the left front-jaw stock bolt changes from M4 × 20 to M4 × 25.

## Validation

`verify.py` checks circuit/control behavior, native KiCad consistency, exports and firmware hashes. `encoder/verify_pickup.py` checks the native pickup, STEP and printable meshes using FreeCAD Python. The pickup generator also checks full wheel rotation, setup slots and the permitted rocking range against the preserved T9 solids.

These are design checks. Current calibration, actual magnet field and bond, wheel runout, stopping distance, heat, radio reception and Google Home pairing require assembled hardware. Follow the commissioning checklist before operating the window. This is a prototype, not a physically proven or certified actuator.

The historical folder name `thread-m5` and M5 PCB silkscreen do not select the network. M5.2 explicitly selects Wi-Fi; the prior M5.0 Thread release remains in local Git commit `1a46a51`.

[Reproducible compiler setup](BUILDING.md). Toolchain versions/checksums and setup script are tracked;downloaded compilers use a persistent ignored project cache.
