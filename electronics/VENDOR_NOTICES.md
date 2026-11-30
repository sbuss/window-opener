# Vendor sources and notices

This private prototype is not Matter-certified and may not use certification marks. Google Home private test-device commissioning is documented in INSTALL.md. Native electronics sources and generated manufacturing data are included for review; physical validation remains in COMMISSIONING.md.

The XIAO header footprint was derived from Seeed's published XIAO ESP32-C6 design, licensed **CC BY-SA4.0**. Attribution: Seeed Studio, XIAO ESP32-C6; https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/. Changes: removed title-frame/graphics, retained and independently compared manufacturer header-pad coordinates, added carrier-specific body outline. The derived footprint is distributed under that same license: https://creativecommons.org/licenses/by-sa/4.0/. Original source archives remain in research/vendor/.

KiCad standard footprints are from the KiCad libraries, **GPL3 with KiCad library exception** permitting their use in PCB designs: https://www.kicad.org/libraries/license/. Their library identifiers remain in the native design. Module footprints use the manufacturer drawings recorded in research/sources.json.

The firmware calls Arduino-ESP323.3.12 and its bundled Espressif Matter/CHIP APIs. Upstream licenses and notices remain with the installed toolchain: https://github.com/espressif/arduino-esp32 (LGPL2.1 for the Arduino core; bundled dependencies have their respective licenses), https://github.com/espressif/esp-matter and https://github.com/project-chip/connectedhomeip (Apache2.0). Redistributing a flashed product or combined binaries may require corresponding source/notices and other upstream-license obligations. This repository records the pinned toolchain and complete application source; it does not claim ownership of vendor SDKs or their trademarks.

Manufacturer datasheets and downloaded product materials are retained as research evidence, not relicensed as original work. Product prices and stock observations are dated and may change. No supplier order, certification or laboratory qualification has been performed.
