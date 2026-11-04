# T14 — ASA structural box variant

[Interactive model](output/motion_review.html) · [Printer ZIP](print/T14_ASA_print_package.zip) · [FreeCAD](cad/transom_asa_t14.FCStd) · [Assembly STEP](cad/transom_asa_t14.step) · [Print instructions](PRINTING.md) · [Assembly](ASSEMBLY.md) · [Hardware BOM](hardware_bom.csv)

November4 update:both printed pin holders are now **stock steel WDS611-2005
swing bolts**. Their threaded stems bolt through the thick ASA lower plate with
wide washers and nuts. The pin is a shorter5mm×35mm stock shoulder screw.
The roof has clearance for the nuts and a reinforced front bridge. Reprint
**02_roof and04_front_jaw**;the other six STL files match`c51a6d4`.

Blue parts are printed ASA;dark gray eyes and silver fasteners are bought metal.
See [the metal-eye detail](CROSSPIN_CLAMP.md) and [hardware list](hardware_bom.csv).

This separate variant replaces the fabricated metal base/front jaw/rear hanger
and outer cover with printed ASA parts. It is intended for a **working powered
prototype**, unlike the earlier T9 disposable fit copy. T9 metal manufacturing
files,T13's model and the original fit-print package remain preserved.

The new housing is a thick-walled box:10mm floor,7mm walls,a12mm structural roof
with a broad spring bridge. The wheel is exposed. Six roof screws
and captive steel nuts/washers transfer spring load into the sidewalls. It has
no long thin bent-sheet overhang. A broad concave rear saddle and gusseted hinge
pad replace the bent hanger. At the front,two purchased steel eyes support the
stock shoulder pin across the existing yoke. There is no printed pin holder,
custom metal keeper or oversized washer stack. See [the clamp detail](CROSSPIN_CLAMP.md).
All **custom fabricated parts** are ASA. Purchased working hardware and normal
steel fasteners/load-spreading washers remain metal.

![Assembled ASA variant](output/assembled.png)

![Cutaway of actual model](output/cutaway.png)

## Fit and retained components

Motor,bearing,tire,axle,coupler,stock hinge and sensing locations are retained.
The motor and bearing remain on their purchased clamps and metal spacers;the
printed housing is not used as a journal bearing. The stock spring remains at
21mm nominal installed length. A larger18mm top washer and a0.4mm raised seat
spread force on ASA without changing preload. The Hall bracket has its own
mounting boss beside the metal eyes;its sensing face and magnets stay put.
The T13 switch collars are included unchanged.

The largest print has a90×164.5mm footprint,including enough room for a5mm brim
on a200×200mm bed. The roof,front jaw,rear hanger and sensing bracket are
separate jobs. Approximate solid ASA usage for the five new custom parts is0.67kg
before supports. Structural parts require100%infill;see the handoff rather than
reusing the sparse-infill T9 fit-copy settings.

Digital verification checks native/STEP/STL identity,solid/mesh validity,bed fit,
retained drive datums,stock screw stacks,nominal interference,release/travel
poses and the full pulley/magnet rotation envelope. Results: [exports/fit](output/export_verification.json), [motion](output/motion_checks.json), [load screen](output/load_screen.json), [viewer packaging](output/viewer_verification.json).

The load screen is simple beam/net-section math with deliberately reduced hot
ASA assumptions,not FEA or a material life rating. The static maximum spring
case is209N. No physical print,printer-specific slice,hot creep life or motor
ambient rating has been proven. Roof clearance and endpoint angles for the
retained T13 switches remain unmeasured site inputs. Those are commissioning
checks,not claims that a valid CAD assembly proves the real installation.

No supplier upload,order or remote push. This ASA box is not a new CNC quote
file;use the preserved T9 metal package if choosing metal fabrication instead.
