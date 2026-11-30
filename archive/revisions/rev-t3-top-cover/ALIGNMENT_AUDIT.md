# T3 bearing alignment and base mounting

The old front bearing wall/bend is removed. Four underside floor countersinks seat the motor/bearing fasteners. Stock
[goBILDA1400-0032-0032](https://www.gobilda.com/1400-series-1-side-2-post-clamping-mount-32mm-bore/)
clamps the existing dual-bearing cartridge and bolts to the base through two
stock3mm spacers. Motor and bearing are referenced to the same flat sheet.
The T bend-correction procedure is superseded;T is preserved unchanged.

The [current-native seat/axis check](output/mount_alignment_checks.json)
independently reads the purchased CAD faces. Both motor feet touch the top of
their10mm spacers;both bearing feet touch the top of their3mm spacers within
0.000007mm CAD import precision. Metal floor exists directly below all four
spacers. Shaft center heights are17+10=24+3=27mm above the floor. Native
shaft-axis offset is0.000011mm and axes are parallel,within supplier STEP
roundoff. This is nominal geometry,not a manufacturing tolerance claim.

Two M4×12 DIN7991 bearing screws replace T1's socket screws/washers.
With0.1mm recessed heads,4.3502mm nominal thread insertion is screened over
3.5422–5.1582mm,including supplier±0.381mm depth accuracy and the length,
sheet and spacer budgets. Minimum tip reserve1.3418mm against6.5mm usable
thread acceptance. Motor M4×20 insertion5.3502mm has0.9418mm reserve against
7.1mm usable depth. Both nominal thread cores pass witness checks including
0.5mm beyond tips. Any head-size/depth or automatic minor-hole resize needs
reconciliation before manufacture;do not substitute T1 screws.

Front floor/rails stop atZ=-18 behind the tire. Clamp bolt row isZ=-29.7;
32mm transverse pattern. M4 countersunk heads seat in the metal floor. The same metal
base carries bearing/motor/spring/hinge forces;ASA covers carry no drive load.
Load and moment demands are in [the static screen](output/load_checks.json).
Component clamp grip,thread strength and physical wear are not certified by
that calculation. Manufacturer internal clamp screws remain included stock
parts,not additional custom mount hardware.

Purchased center-height/parallelism tolerances are not published in the
checked product information. Dry-fit real parts before tightening the coupling;
use the floor-hole clearance for position and a metal shim if height needs
correction,then recheck screw engagement. Retain specified shaft grips/end gap
and0.10–0.30mm cold endplay. Confirm the tire-disengaged drive operates in both
directions without new binding,then test contact load and warm operation.
No tighter SendCutSend bend tolerance or precision sheet-metal bearing bore is
required by this mounting arrangement. Sheet flatness and real purchased fit
still need normal assembly checks. Supplier bend sequence/access and the
existing site/thermal/traction checks remain separate requirements.

T3 changes only enclosure retention and one short rear return bend;both purchased drive mounts remain on the same floor. Two top cover screws do not set either shaft axis.
