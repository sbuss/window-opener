# T7 ASA printing

Use only the T7 STEP/STL files in this directory/package. The spring opening follows Z = −61.81 mm and its previous position is closed. The whole drive/cover datum is 1.3662 mm closer to the pulley axis; do not mix old T6 prints with the new base and hanger. Part footprint and lateral half-lap service arrangement are retained.


Print S05_left_half and S06_right_half in light-colored ASA on an enclosed
ASA-capable printer.150°F=65.56°C remains a design target,not a tested device
rating. Prusament ASA's stated93°C resistance does not certify creep life
or motor/tire duty. Confirm the real filament/printer before slicing.

Millimetres,no scaling. Unsuffixed STEP/STL retain assembly coordinates;
`*_print_oriented.stl` files put each long outer side on the bed,Z up.
Both halves include top,side and solid bottom sections. They split atX=-18
through mechanism penetrations so they can separate laterally for service.
Two local top half-laps retain both halves under two top screws;the bottom
has a14mm-wide overlapping seam. No underside screw holes or nut cages.

Starting settings:0.4mm nozzle,0.2mm layers,5perimeters,5top/bottom layers,
30percent gyroid,5–7mm brim.204.5mm plus two7mm brims is218.5mm;confirm usable
220mm bed and clips. Larger brims require a larger bed. Review support under
local lap overhangs and sloping cover edges;remove support from all mating
surfaces. Do not assume the closed-mesh check establishes successful slicing.

Main walls/floor3mm. General split clearance0.2mm;top/bottom lap gaps0.1mm.
Print a representative lap/hole coupon and calibrate mating surfaces to
0.2mm local accuracy before full prints. Sand/deburr as normal print finishing,
not by forcing the halves together. Top holes8mm clear the stock6mm sleeves;
12mm flat recesses accommodate11mm finish washers. No conical ASA head seats.
Local top tab material totals3.7mm within a5mm metal hard-stop span,leaving
1.3mm float. Sleeves and metal returns carry preload;ASA only retains itself.

Use T7 halves with T7 metal and two M4×12 top screws. See
[assembly/service](MANUFACTURING.md) and [retention checks](output/cover_retention_checks.json).
Support unit,remove two screws/washers,lift two loose sleeves,and separate
halves sideways. The new bottom lies1.5mm below the metal floor underside.
Bottom seam is overlapping;wheel/spring/hinge/conduit openings remain unsealed.

Measure cooled prints and verify freely mating laps,metal hard-stop closure,
slight plastic freedom and wire clearance. Check full existing swivel/release
travel. Hot-soak at intended ambient with motor temperature logged,then run
representative cycles and inspect distortion,rubbing and retention. These
are commissioning instructions,not tests already performed. M1 is attended
manual control with normal end limits and no automatic jam/thermal cutoff.

References:
- https://help.prusa3d.com/article/asa_1809
- https://polymaker.com/product/polylite-asa
