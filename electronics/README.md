# Opener electronics

An Adafruit ESP32-S3 Feather controls the transom through Matter over Wi-Fi. A purchased Pololu motor controller handles the motor, current limiting and two independent limit switches. Everything mounts inside the opener; an external plug-in 12 V adapter powers it.

**No custom PCB or factory assembly order is needed.** The Feather mounts directly to the housing. Solder six short leads to its labeled pads and the regulator’s pigtails on the bench; no pin headers or terminal carrier are needed.

- [Parts and prices](PRICING.md)
- [Assembly and wiring](ASSEMBLY.md)
- [First installation and pairing](INSTALL.md)
- [Wi-Fi firmware updates](OTA.md)
- [Commissioning checks](COMMISSIONING.md)
- [Firmware source](firmware/M6/M6.ino) and [compiled files](firmware/release/)
- [Reproducible build](BUILDING.md)

OPEN/CLOSE commands travel to the corresponding limit. STOP halts motion; unplug wall power for a physical disconnect. Faults remain stopped until corrected and power-cycled. The eight-magnet Hall pickup detects actual pulley movement. A future Home Assistant installation can connect the existing Pico/Lutron hub to this Matter device.

Automated checks verify software, file identities and CAD fit. The assembled device still needs its physical endpoint, loaded, hot-room, radio and OTA tests. The earlier M5 KiCad/manufacturing files are superseded reference files; do not order them.
