# Electronics dimensions in the housing

Checked 2026-11-30 against the native PCB, retained manufacturer drawings and current supplier specifications. The custom carrier is the large green board; the ESP32 module is only one component on it.

| Item | Published or native size | Current CAD representation |
|---|---|---|
| M5 carrier PCB | 100 × 55 × 1.6 mm; M3 hole centers (32,5), (95,46) mm | Native dimensions and hole locations; square-corner clearance envelope |
| Seeed XIAO ESP32-C6 | 21 × 17.8 mm footprint | Same footprint; 1.6 mm substrate and simplified component-height allowance |
| Pololu 4035 driver | 0.6 × 0.7 in = 15.24 × 17.78 mm | Same footprint; actual installed header-pad positions, with power pads left free |
| RECOM R-78E5.0-0.5 | 11.6 × 8.5 × 10.4 mm nominal | 11.7 × 8.6 × 10.4 mm body; overall board clearance reserve includes dimensional variation |
| TB0011-350 terminals | 3.5 mm pitch, 6.9 mm depth, 8.5 mm body height | Native pad positions; 8 mm depth and 10 mm height reserved |
| Panasonic EEU-FM1V471 | Ø10 × 20 mm nominal; catalog allows +0.5 mm diameter and +2 mm length | Oversized Ø12.5 × 25 mm clearance cylinder; this is not the purchased part's nominal size |
| Molex 1461530100 antenna | 34.9 × 9 mm FPC, 100 mm cable | 35.4 × 9.5 mm outline and 1.8 mm cable-joint allowance |
| FHAC fuse holder | 50 ±1 mm long; closed cap 21.2 ±0.25 mm wide | 51 × 21.5 × 20.5 mm reserved body envelope |

The board stands 5 mm off the wall, with a separate 2 mm underside solder allowance. Module undersides are assembled 6 mm above the main PCB top. The integration audit reserves a full 20 mm populated depth (13 mm tallest modeled body plus 7 mm extra depth) from the carrier underside, rather than relying on every simplified small-component body being an exact replica. It also checks terminal wire-exit space, bench tool access, USB service, mounting hardware, lid removal and the surrounding mechanics.

The current independent fit audit passes with no reported interference. This establishes a nominal digital fit with clearance allowances; it does not measure actual soldering, wire dressing, print shrinkage or received component tolerances. T19 narrows the chassis to 98 mm, moves the PCB 8 mm inward and places the same oversized capacitor envelope crosswise below the motor. Its 10 mm floor and 7 mm sidewalls are retained.

Sources: [native carrier](hardware/M5.kicad_pcb), [Seeed module](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/), [Pololu dimensions](https://www.pololu.com/product/4035/specs), [RECOM drawing](research/vendor/recom.pdf), [terminal drawing](research/vendor/tb0011-350.pdf), [Panasonic FM catalog, EEUFM1V471 row](https://industrial.panasonic.com/cdbs/www-data/pdf/RDF0000/ABA0000C1018.pdf), [Molex](https://www.molex.com/en-us/products/part-detail/1461530100), [fuse-holder drawing](research/vendor/fhac.pdf), [fit report](../mechanical/output/controller_fit_checks.json).
