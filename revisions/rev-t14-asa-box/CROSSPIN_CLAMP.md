# Printed front clevis — 2026-11-04

Replaces the oversized washer stack with a printed ASA capture and one stock
steel shoulder pin. This is the user's approved printed-clamp concept;the
dimensions,stock pin and independent sensor mount below are designer choices.
The older washer-clamp design remains in Git at `ac0d041`.

The original12mm lower plate remains under the yoke. Two cheeks stand outside
its16.51mm strip width,with0.30mm clearance per side. Each cheek is16.445mm thick;
overall cheek width is50mm. A5.3mm bore passes through both. Its top is tangent
to the5mm pin in the modeled loaded pose;the0.15mm bore-center offset accounts
for radial clearance. The pin sits directly on the steel leg,not on a plastic
ledge. Its upper surface has0.34mm nominal clearance within the measured5.34mm
gap. The pin center isY=-24.35,Z=-45.31. Its5mm contact diameter occupies5mm of
the measured28mm flat length,with1.0mm rear margin in the nominal site model.

The stock pin is **McMaster92981A779**:5mm shoulder diameter,50mm shoulder
length,M4×0.7×5mm threaded end,9mm head diameter and4mm head height. McMaster's
[metric steel shoulder-screw table](https://www.mcmaster.com/products/metric-steel-shoulder-screws/)
lists140,000psi tensile strength. This is an alloy-steel pin,not a stainless
generic screw. The smooth shoulder carries bending and yoke contact;threads
remain outside the span. One3.2mm-thick M4 plain nut leaves1.8mm exposed thread.
Retain it with medium-strength threadlocker on the metal threads only. The nut
seats against the metal shoulder;it does not apply vertical clamp preload.
No nested washers or machined keeper are needed.

Under spring load,the drawbolt pulls the clevis down. The cross-pin bears on top
of the existing steel leg;the jaw's front heel reacts beneath it. This contact
couple resists the fore/aft spring overhang. The two cheeks and opposing contact
pressure across the strip resist roll from the off-center drawbolt. The rear
hinge/tube mount locates the housing;this clevis remains positively captured
over the leg even without relying on a thin plastic hook.

The load screen includes the fore/aft lever arms and transverse eccentricity.
It uses a14.5mm-deep underside heel patch,with its center atZ=-30.06. At209N
spring load,the pin reaction is about435N and the underside reaction226N.
Transverse reaction centroids at±5.69mm fit inside the±8.255mm steel strip.
Assuming triangular heel pressure gives about4.05MPa peak ASA bearing pressure.
Putting the entire pin reaction on just one cheek gives about5.29MPa bore
bearing pressure and2.58MPa shear-out. Conservative point-loaded pin bending is
about298MPa,with0.056mm elastic deflection. These pass the explicitly assumed
hot-ASA screens and half-published-tensile steel screen;they are hand calculations,
not a print-specific creep qualification or an FEA result. The corrected plate
screen bounds supports at the cheek outer faces,checks admissible contact
centroids and the drawbolt slot,and sums separate absolute bending maxima. It
gives5.76MPa at209N and8.65MPa at313.6N,within the stated6/10MPa assumptions.

The upper eye has a5.55mm ligament behind the casting relief. The fore edge
is locally reduced by the22mm-radius casting clearance;the shear screen
integrates that reduced section rather than assuming a full rectangular eye. A separate boss supports the revised Hall foot with an M4×30 screw,
two washers and captive M4 locknut. Sensor and magnet locations are unchanged.

Print updated04_front_jaw and06_pickup_bracket. Retain the other six STLs from
the exposed-wheel release. Check the stock pin slides through the actual gap,
both printed bores and the accessible left insertion path. Ensure the retaining
nut reaches its metal shoulder without crushing over-width printed cheeks.
Warm loaded seating,print tolerances,real casting outline and actual motion
still need commissioning. All custom fabricated parts remain ASA.
