# Vendor sources and notices

The active electronics are purchased Adafruit 5885/2926 and Pololu 1364/2858 modules. No custom PCB or SMT assembly is required. Manufacturer drawings and design files establish component dimensions; they are not original designs claimed by this project.

Pololu's original SMC G2 STEP is retained in `../mechanical/reference/stock/` for assembly fit. Source: https://www.pololu.com/file/0J1602/pololu-smc-g2-18v15-or-24v12.step. The USB settings layout and current-calibration formula follow the published Pololu USB SDK: https://github.com/pololu/pololu-usb-sdk/tree/master/SimpleMotorControllerG2. This project implements a small Python configuration/readback tool; it is not Pololu's Windows application.

Adafruit source geometry: https://github.com/adafruit/Adafruit-Feather-ESP32-S3-PCB and https://github.com/adafruit/Adafruit-Terminal-Block-FeatherWing-PCB. Only extracted dimensions and simplified packaging envelopes are included here; the original board sources remain upstream.

Firmware uses Arduino-ESP32 3.3.12 and bundled Espressif Matter/CHIP APIs. The pinned toolchain retains upstream licenses: https://github.com/espressif/arduino-esp32 (Arduino core LGPL 2.1; dependencies have their own licenses), https://github.com/espressif/esp-matter and https://github.com/project-chip/connectedhomeip (Apache 2.0). Redistributing combined binaries can require corresponding source/notices under those licenses. Complete application source and toolchain versions are recorded here.

Python tools use PyUSB, pyserial and cryptography; their distributions retain upstream notices in the local environment. This private prototype is not Matter-certified and may not use certification marks. Physical checks remain in [COMMISSIONING.md](COMMISSIONING.md).

The superseded M5 board files retain their original Seeed CC BY-SA 4.0 footprint attribution and KiCad GPL 3 library-exception obligations. They are excluded from the active stock-electronics build package. Manufacturer product names, trademarks and CAD are not relicensed as this project's original work. No supplier webpages or credentials are required in the package.
