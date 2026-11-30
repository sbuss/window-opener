# Window opener controller

An ESP32-based controller for the transom opener, using Matter over Wi-Fi for Google Home integration. The 100 × 55 mm custom PCB carries a Seeed XIAO ESP32-C6 module, a Pololu DRV8874 motor driver, a 5 V regulator and the sensor/control interfaces.

The current layout fits a separate wall-switch box. See [wiring options](WIRING_OPTIONS.md) for placing the controller at the opener instead.

## Operation

Tap OPEN or CLOSE to travel to a limit switch. Tap either button while moving to stop. A separate normally closed STOP button directly disables the motor driver. Wired controls work without a network.

Two limit switches define the endpoints. A Hall sensor measures pulley movement; current sensing detects stalls. Driver faults stop and latch the controller until locally acknowledged. The external thermistor reports temperature; the driver provides its own internal thermal shutdown. See [thermal guidance](THERMAL_GUIDANCE.md).

## Build and install

- [Assembly instructions](ASSEMBLY.md)
- [Wiring, firmware installation and pairing](INSTALL.md)
- [Commissioning checks](COMMISSIONING.md)
- [Parts and pricing](PRICING.md)
- [Rebuild the firmware](BUILDING.md)
- [Controller build package](release/M5.3-build-package.zip)

## PCB files

| File | Purpose |
|---|---|
| [Gerbers and drills](manufacturing/M5-gerbers.zip) | PCB fabrication |
| [Assembly BOM](manufacturing/BOM-JLCPCB.csv) | Parts for 49 SMT placements |
| [Placement file](manufacturing/CPL-JLCPCB.csv) | Top-side factory assembly |
| [KiCad schematic](hardware/M5.kicad_sch) | Editable circuit |
| [KiCad board](hardware/M5.kicad_pcb) | Editable PCB layout |
| [Firmware source](firmware/M5/M5.ino) | ESP32 application |
| [Compiled firmware](firmware/release/) | Flashable binaries |

PCB specification: two layers, 1.6 mm FR4, 1 oz copper. Stock modules, regulator and screw terminals are installed after SMT assembly.

## Validation

Host tests cover controller behavior and fault handling. Release checks bind the compiled firmware to its source and verify manufacturing-file hashes. The hardware has not yet been commissioned on the window; follow the commissioning checks before operation.
