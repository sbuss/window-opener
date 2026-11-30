# Motorized transom window opener

A retrofit motor drive for a manually operated transom window. A spring-loaded rubber wheel turns the existing pulley. An ESP32 controller provides wall-switch operation and Google Home control through Matter over Wi-Fi.

![Opener assembly with the housing cut away](revisions/rev-t17-bearing-spring/output/cutaway.png)

## How it works

- A geared DC motor drives the friction wheel inside a 3D-printed ASA housing.
- A spring maintains contact with the pulley; stock bearings and metal brackets carry the drive loads.
- Two limit switches stop the window at its open and closed positions.
- A Hall sensor counts pulley rotations to detect movement and wheel slip.
- OPEN/CLOSE buttons command travel. A separate STOP button directly disables the motor driver.

The current controller fits a separate wall-switch box. Moving it into the opener housing is under consideration.

## Files

| What you need | Where to find it |
|---|---|
| Interactive CAD | [Private viewer](https://transom-cad-phone.cheerydrift32.chatgpt.site) |
| Editable mechanical model | [FreeCAD assembly](revisions/rev-t17-bearing-spring/cad/transom_t17.FCStd) |
| Mechanical exchange model | [STEP assembly](revisions/rev-t17-bearing-spring/cad/transom_t17.step) |
| Files for your printer | [Four STLs and printing instructions](revisions/rev-t17-bearing-spring/print/window_opener_ASA_for_printer.zip) |
| Parts | [Parts lists and suppliers](PARTS_TO_BUY.md) |
| Controller, PCB and firmware | [Electronics guide](controls/thread-m5/README.md) |
| Firmware build instructions | [Build setup](controls/thread-m5/BUILDING.md) |

## Status

This is a prototype. CAD and firmware checks are complete; physical fit, sensor performance and operation in the hot sunroom still need testing.
