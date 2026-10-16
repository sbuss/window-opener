# Materials review —2026-10-16

This is an analysis of material use. The released CAD and cut/print geometry
remain T3. The only adopted change is the purchasing substitution below.

## Adopted:consolidate the spring-stop sleeve

H11 changes from MouserRAF M0609-5-SS,$2.42,to
[McMaster92871A063](https://www.mcmaster.com/92871A063/),$3.84each.
Same20mm length×8mmOD×5.3mmID,18-8 stainless. Length andOD±0.13mm;
bore+0.3/-0mm. Native frozen RAF reference is geometrically compatible.
[Independent check](output/sleeve_substitution_checks.json) reads the native
part and screens the new tolerance extremes,bolt fit and spring clearance.

Adds$1.42 in parts;stock subtotal$151.07 before shipping/tax/fabrication.
Eliminates the separate Mouser mechanical order because McMaster already
supplies the spring,wheel bolts and threadlocker. Delivered saving is avoided
Mouser shipping less$1.42 and any incremental McMaster shipping;no cart quote.
No purchases made. BOM/CSV/HTML/current purchasing pointer updated.

## Best material candidate:rear hanger to base-grade aluminum

Current S02 is3.175mm304 stainless,90.39g. A4.7498mm5052-H32 version could
share the existing base material/thickness. Same-planform screening estimates
about46g,roughly half the weight. Using representative room-temperature
E=70GPa aluminum versus200GPa steel gives a flat-strip EI ratio about1.17:
the increased thickness compensates for aluminum's lower modulus.

This is a candidate,not a direct substitution. The aluminum bend radius must
increase from3.81 to6.35mm under the current SCS stock bend tables. Redraw
bend development and check the tube grip,U-bolt fit,hinge alignment,reliefs,
fastener lengths and formed bracket load paths. Material/operation quote
must confirm actual savings. This would reduce custom sheet selections from
three to two,while leaving the two6061 front clamp plates unchanged.

[Hydro5052 overview](https://www.hydro.com/us/us/aluminum/products/extruded-profiles/north-america-resources/extruded-aluminum-products/aluminum-extrusion-alloys/5052-aluminum/)
supports forming/corrosion suitability. [SCS5052](https://sendcutsend.com/materials/5052-aluminum/)
lists the selected thicknesses and forming services. Representative density/
modulus assumptions are recorded in [the calculation](output/material_options_screen.json);
they are not supplier hot-strength minima or an installation rating.

## Do not simply thin the metal base

Uniform4.7498→3.175mm reduction raises simple local plate stress by2.24×.
The inherited96.4MPa rear-bend demand screen becomes about216MPa,above its
150MPa comparison. Spring-shelf screen also rises above that comparison.
These scaling screens are not a substitute for a redesigned section/FEA,
but they provide no basis for a blanket thinner-sheet substitution.
Four countersinks use1.7mm nominal depth plus0.381mm depth budget;2.081mm
exceeds60percent of3.175mm stock(1.905mm). Cover screw engagement also shrinks.
Keep the current base thickness for the released design.

## Secondary option:less ASA in broad panels

Change selected nonstructural3mm panels to2.4mm while keeping thick seam,
screw and lap regions. That saves20percent of material in the areas actually
thinned,not20percent of the complete enclosure. Flat-panel bending stiffness
drops to51percent,so heat warping and handling may justify shallow ribs.
Slicer time,mass and hot fit should be compared before adopting this change.

Keep light-colored ASA. Prusa's [ASA guidance](https://help.prusa3d.com/article/asa_1809)
identifies UV resistance and temperature resistance up to93°C;that does not
certify creep life or the complete device at150°F. Switching to cheaper
ordinary PLA/PETG is not the recommended saving for this location.

The current base/jaws can be quoted unfinished;extra coating is optional,
not assumed in current prices. Removing metal from large low-stress regions
might save grams,but laser perimeter/handling/minimum charges can outweigh
those savings for a single unit. Seek a quote before adding decorative holes.
