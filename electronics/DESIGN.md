# Controller design

M5.4 is the M5 circuit packaged inside the opener. The100×55mm custom carrier holds a Seeed XIAO ESP32-C6, Pololu4035 DRV8874 driver, RECOM5V regulator, hardware interlocks and filtered sensor inputs. PCB routing and Gerbers are unchanged. The wireless build accepts a fresh remote command after the boot inhibit; faults remain latched until power cycle.

A stock external12V adapter supplies the head through an external inline connector and the shared rear entry and5A fuse. Motor power uses direct driver pigtails; J1 is only the low-current PCB supply tap. Hall and endpoint wires stay local. No wall-control wires are installed. J3 is unused and J4 has an insulated service jumper; unplug AC for physical power removal. Matter uses Wi-Fi; the planned Pico path uses the Lutron hub and Home Assistant.

Hardware enable requires MCU RUN, the endpoint selected by actual direction and a closed J4 service loop. A broken selected endpoint or J4 conductor removes enable; the opposite endpoint permits backing away. Firmware latches driver/current/encoder/runtime faults and never starts automatically after reset, reconnection or fault recovery. External NTC values are telemetry, not invented thermal setpoints.

Mount the actual board in the T18 ASA side bay, with the external cabled antenna ahead of its ground-plane footprint. Keep the lid removable and nonstructural. Native/export, mechanical motion, connector access, added-weight/power screens and host firmware tests are recorded with the release. Physical fit, RF behavior and hot operation require commissioning on the built prototype.

- [Wiring and power](WIRING_OPTIONS.md)
- [Board and enclosure assembly](ASSEMBLY.md)
- [Temperature guidance](THERMAL_GUIDANCE.md)
- [Commissioning](COMMISSIONING.md)
- [Electrical installation parts](installation_bom.csv)
