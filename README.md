# Motorized transom window opener

A retrofit motor drive for a manually operated transom window. A spring-loaded rubber wheel turns the existing pulley. An ESP32 controller provides Google Home control through Matter over Wi-Fi.

![Opener assembly with the housing cut away](mechanical/output/cutaway.png)

## How it works

- A geared DC motor drives the friction wheel inside a 3D-printed ASA housing.
- A spring maintains contact with the pulley; stock bearings and metal brackets carry the drive loads.
- Two limit switches stop the window at its open and closed positions.
- A Hall sensor counts pulley rotations to detect movement and wheel slip.
- Matter over Wi-Fi provides OPEN/CLOSE/STOP commands. Unplug wall power for a physical disconnect.

The controller uses off-the-shelf modules; no custom PCB is required. It sits inside the opener. A plug-in 12 V adapter supplies power; there are no wall-control wires.

## Files

| What you need | Where to find it |
|---|---|
| Interactive CAD | [Private viewer](https://transom-cad-phone.cheerydrift32.chatgpt.site) |
| Editable mechanical model | [FreeCAD assembly](mechanical/cad/assembly.FCStd) |
| Mechanical exchange model | [STEP assembly](mechanical/cad/assembly.step) |
| Files for your printer | [Four STLs and printing instructions](mechanical/print/opener-print-files.zip) |
| Parts | [Parts lists and suppliers](docs/parts.md) |
| Stock electronics and firmware | [Electronics guide](electronics/README.md) |
| Firmware build instructions | [Build setup](electronics/BUILDING.md) |

## Repository layout

```text
mechanical/    CAD, print files, parts and preview
electronics/  Stock modules, firmware, tests and build setup
docs/         Parts guide
scripts/      Preview server and export verification
archive/      Earlier designs
```

## Status

This is a prototype. CAD and firmware checks are complete; physical fit, sensor performance and operation in the hot sunroom still need testing.
