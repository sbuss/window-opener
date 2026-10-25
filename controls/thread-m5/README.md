# M5 custom controller prototype

[Visual review](review.html) · [Parts and prices](PRICING.md) · [Build and wire](ASSEMBLY.md) · [Firmware and Google Home](INSTALL.md) · [Commissioning](COMMISSIONING.md) · [Electrical/thermal audit](CALCULATIONS.md)

A100×55mm custom carrier replaces the M4 hand-wired board. StockXIAO ESP32-C6 and Pololu4035 remain removable manufacturing stages:49 small components are factory SMT-assembled, stock modules/terminals installed afterward. Tap OPEN/CLOSE to move to a physical endpoint; tap either while moving to stop. Separate NC STOP gates enable electrically. Local controls operate without a network. The delivered binary uses Matter over Thread; the user has raised a range concern and Wi-Fi is recommended pending their choice. The same C6 supports either; there is no Ethernet/PoE interface on this carrier.

Electronics stay at the shaded wall box. T9 motor, pulley friction drive, metal base/plates, ASA guards and SendCutSend files remain unchanged. The optional quadrature port does not mean an encoder fits the actual pulley: that mount and extra cable are not released or purchased. No uncalibrated percentage is advertised to Google Home.

## Files to send to JLCPCB

- manufacturing/M5-gerbers.zip —two-layer100×55mm carrier,1.6mmFR4,1oz,green mask,lead-freeHASL.
- manufacturing/BOM-JLCPCB.csv —49 SMT placements; exact LCSC codes.
- manufacturing/CPL-JLCPCB.csv —top-side placement; factory preview must be compared to pad1 before ordering.

Order planning is five bare boards and two assembled top sides. Quote stopped at required login; user chose estimate. No parts matching, factory DFM approval, payment or order has occurred. Electronics files go to a PCB manufacturer, not SendCutSend.

Editable source: hardware/M5.kicad_pro, .kicad_sch and .kicad_pcb. Reproducible source: define_circuit.py→build_hardware.py→freerouting session→finish_route.py→export_release.py. The routed native board is already included; regenerating placement overwrites routes, so inspect Git/native edits first. Source, router session and exports are kept together.

Firmware source and four flash binaries are in firmware/; manifest records the pinnedEspressif3.3.12 board build and hashes. `verify.py` runs the host tests, KiCad checks, export comparisons and frozen T9 hash checks. It requires KiCad10 and aC++17 compiler. Physical RF,pairing,stopping,current and closed-box heat tests are not simulated by these checks; follow COMMISSIONING.md. This is a desktop-verified prototype, not a physically proven or certified actuator.
