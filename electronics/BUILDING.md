# Build the controller

From the repository root on this Apple Silicon Mac:

```sh
python3 electronics/setup_toolchain.py
python3 electronics/setup_stock_tools.py
python3 electronics/build_firmware.py
.toolchains/controller-python/bin/python electronics/verify.py
```

The pinned ArduinoCLI/core remain in the ignored `.toolchains/arduino/`cache. Python tools remain in`.toolchains/controller-python/`;versions are pinned in`stock/requirements.txt`. A fresh clone recreates these dependencies. Restore the owner's local OTA signing credentials from secure backup before producing a signed release;they are intentionally outside Git.

M6 source is in[firmware/M6](firmware/M6/). Its partition table has two3.87MB application slots in8MB. The compiler output,source hashes,toolchain hash and binary hashes are recorded in[the manifest](firmware/manifest.json). The merged8MB image is for first USB flash at`0x0`;the small signed application is for[OTA](OTA.md).

The verifier runs the controller/protocol/configuration tests,checks real binary partitions and hashes,and verifies signed-image authenticity/rejection. No KiCad or PCB assembly tools are needed for the active stock-module design. Physical hardware/network/thermal behavior still requires[commissioning](COMMISSIONING.md).

Rebuild the portable current source/model package with`python3 electronics/package_release.py`. The result is[controller-build.zip](release/controller-build.zip).

For the first USB flash, with the regulator 5V lead disconnected as described in [installation](INSTALL.md):

```sh
.toolchains/arduino/data/packages/esp32/tools/esptool_py/5.3.1/esptool --chip esp32s3 --port /dev/cu.YOUR_FEATHER write-flash 0x0 electronics/firmware/release/M6.ino.merged.bin
```

Use this merged image for factory USB installation. The stock Arduino upload recipe hardcodes a different application address and must not be used with this partition table. The build script merges the bootloader, compiled partition table, OTA initializer and app at their verified addresses.
