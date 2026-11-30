# Controller design

M5.4 is the M5 circuit packaged inside the opener. The100×55mm custom carrier holds a Seeed XIAO ESP32-C6, Pololu4035 DRV8874 driver, RECOM5V regulator, hardware interlocks and filtered sensor inputs. PCB routing, Gerbers and firmware behavior are unchanged by the relocation.

A stock external12V adapter supplies the head through a keyed DC inlet and5A fuse. Motor power uses direct driver pigtails; J1 is only the low-current PCB supply tap. Hall and endpoint wires stay local. Five thin wires connect the wall OPEN/CLOSE toggle and independent NC STOP loop. Matter uses Wi-Fi; no wireless wall-control hardware is required.

Hardware enable requires MCU RUN, the endpoint selected by actual direction and a healthy STOP loop. A broken selected endpoint or STOP conductor removes enable; the opposite endpoint permits backing away. Firmware latches driver/current/encoder/runtime faults and never starts automatically after reset, reconnection or fault recovery. External NTC values are telemetry, not invented thermal setpoints.

Mount the actual board in the T18 ASA side bay, with the external cabled antenna ahead of its ground-plane footprint. Keep the lid removable and nonstructural. Native/export, mechanical motion, connector access, added-weight/power screens and host firmware tests are recorded with the release. Physical fit, RF behavior and hot operation require commissioning on the built prototype.

- [Wiring and power](WIRING_OPTIONS.md)
- [Board and enclosure assembly](ASSEMBLY.md)
- [Temperature guidance](THERMAL_GUIDANCE.md)
- [Commissioning](COMMISSIONING.md)
- [Electrical installation parts](installation_bom.csv)
