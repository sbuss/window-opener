# Motorized transom window opener

A retrofit motor drive for a manually operated transom window. A spring-loaded rubber wheel turns the existing pulley. An ESP32 controller provides wall-switch operation and Google Home control through Matter over Wi-Fi.

![Opener assembly with the housing cut away](mechanical/output/cutaway.png)

## How it works

- A geared DC motor drives the friction wheel inside a 3D-printed ASA housing.
- A spring maintains contact with the pulley; stock bearings and metal brackets carry the drive loads.
- Two limit switches stop the window at its open and closed positions.
- A Hall sensor counts pulley rotations to detect movement and wheel slip.
- OPEN/CLOSE buttons command travel. A separate STOP button directly disables the motor driver.

The controller sits inside the opener. A plug-in 12 V adapter supplies power; five thin wires connect the manual wall controls.

## Files

| What you need | Where to find it |
|---|---|
| Interactive CAD | [Private viewer](https://transom-cad-phone.cheerydrift32.chatgpt.site) |
| Editable mechanical model | [FreeCAD assembly](mechanical/cad/assembly.FCStd) |
| Mechanical exchange model | [STEP assembly](mechanical/cad/assembly.step) |
| Files for your printer | [Four STLs and printing instructions](mechanical/print/opener-print-files.zip) |
| Parts | [Parts lists and suppliers](docs/parts.md) |
| Controller, PCB and firmware | [Electronics guide](electronics/README.md) |
| Firmware build instructions | [Build setup](electronics/BUILDING.md) |

## Repository layout

```text
mechanical/    CAD, print files, parts and preview
electronics/  PCB, firmware, tests and build setup
docs/         Parts guide
scripts/      Preview server and export verification
archive/      Earlier designs
```

## Status

This is a prototype. CAD and firmware checks are complete; physical fit, sensor performance and operation in the hot sunroom still need testing.
