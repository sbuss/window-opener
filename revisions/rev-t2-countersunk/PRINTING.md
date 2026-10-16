# T2 ASA print package

Two parts:S05_shell and S06_lid. STEP and STL use millimetres. The
`*_print_oriented.stl` files are rigidly rotated/translated for printing;
the unsuffixed STEP/STL retain assembly coordinates. No scaling.

Use light-colored ASA. A credible example is Prusament ASA;Prusa lists
temperature resistance up to93°C and good UV resistance.150°F=65.56°C is
the design target,not a physical qualification. PLA is unsuitable and
ordinary PETG has inadequate margin for this build. A suitable enclosed
ASA-capable printer and ventilation are needed. Confirm the actual printer
and filament before slicing;Prusa suggests260°C nozzle/105–110°C bed for
its ASA,not a universal setting for every printer/material.

Starting settings:0.4mm nozzle,0.2mm layers,5perimeters,5top/bottom layers,
30percent gyroid infill,5–7mm brim on a220mm bed. Use8–12mm only
on a larger bed;204.5mm plus two7mm brims is218.5mm. Confirm the actual
usable bed area and clips. Wall geometry is3mm;
local shell mounting webs are2.5mm. The shell sits on its bottom skirt
and mounting webs. Support only the two small inward nut-loading pocket
roofs if the slicer cannot bridge them cleanly. Also inspect the rear27mm
clearance opening;use local support under its upper arc if the slicer needs
it. Remove support cleanly so the24mm fitting clears. Do not alter drive bores.
The lid stands on its long side edge in the oriented STL;use a brim.
This makes its stepped profile continuous through the build height and
avoids supporting the whole raised front face. Check actual sliced adhesion
and stability;the dimensions/build-volume report is inprint_checks.json.

Two ordinary M4 hex nuts slide into the lid pockets. Test one pocket and
one mounting-hole coupon using the chosen printer's calibration before
printing the whole shell. Do not force nuts and split a boss. Deburr/clean
holes as normal printed-part finishing;do not alter stock drive parts.
Check the2.5mm web fits loosely within the3.2mm ordinary M4 nut used as its metal compression limiter.

Measure the real print,assemble without force,and check shaft/wheel contact
through full existing housing swivel and rear-hinge travel. Hot-soak the
assembled guard at the intended environment with motor temperature logged,
then operate representative opening/closing cycles. Inspect for distortion,
rubbing,loose fasteners and trapped wiring before routine use. Manual M1 remains attended.
This is a proposed commissioning test,not a test performed by CAD.

Sources:
- https://help.prusa3d.com/article/asa_1809
- https://polymaker.com/product/polylite-asa
- https://sendcutsend.com/bending-calculator/

Rev T2 shifts both captive M4 lid nuts/pockets2.5mm upward. Use two M4x20 countersunk screws with stock WFNSH4SS metal finishing washers on the lid. The holes remain straight,not tapered ASA seats. Use T2 files together;the shell differs fromT1. Metal nut shell limiters remain. See MANUFACTURING.md.
