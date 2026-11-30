# M4.1 firmware installation

This archive contains the official CircuitPython runtime and three normal-operation application files for **Adafruit QT Py RP2040, product 4900**. It is not for a QT Py ESP32 or original SAMD21. No runtime libraries or network are needed.

1. Unplug 12 V and the motor. Leave the QT Py USB-host solder jumper open.
2. Hold BOOT while connecting a USB-C data cable. Copy circuitpython-qtpy-rp2040-10.3.1.uf2 onto the RPI-RP2 drive.
3. When CIRCUITPY appears, copy code.py, controller.py and io_adapter.py from this archive to its root. Do not put them in a subfolder.
4. Eject CIRCUITPY, unplug USB and set the maintained wall toggle OFF. Restore 12 V only after completing continuity/voltage checks in NETLIST.md.
5. Leave OFF for 60 seconds after every power-up/reset. Select OPEN or CLOSE to run, OFF to stop midway. Limits stop and latch endpoint completion. A command rejected during cooling is never queued; return OFF and reselect after the rest.

The full assembly/commissioning guide is controls/manual-m4/README.md in the project, or the Manual wiring link on the current model review page. This archive includes the pin-by-pin netlist and overview/placement drawings. The placement drawing is not a manufactured copper routing.

Faults latch until OFF for at least 1 second with healthy inputs; faults also impose 60 seconds rest. After 15 seconds accumulated motor use, rest 60 seconds before another start. A single stroke is capped at 40 seconds. Verify real current calibration, endpoint stopping and hot operation before normal use. Current-only jam detection cannot detect every obstruction or tire slip. No hardware has been flashed or physically qualified by this release.

firmware_manifest.json lists SHA256 for every package member. RUNTIME_NOTICE.md records the upstream runtime source. diagnostic.py is optional motor-disabled bench code; do not copy it over code.py for normal use. ASSEMBLY.md contains the exact stock-board plan, and COMMISSIONING.md contains the physical acceptance procedure. Mechanical/SCS/print files are unchanged.
