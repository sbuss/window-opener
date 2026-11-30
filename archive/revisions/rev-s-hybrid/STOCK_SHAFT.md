# S stock axle

Buy **goBILDA2101-0006-0060**, a finished6mm D-shaft,60mm long, stainless steel.
Listed price is **$3.39**, checked2026-10-15, before shipping and tax.
[Purchase](https://www.gobilda.com/2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/).
No cutting, turning, grinding, heat treatment or custom flat is required.

The user selected this ordinary stock-shaft approach on2026-10-15 and does
not require a certified high-strength axle for this build. The material
information below records the change in assumptions,not a procurement hold.

The supplier explicitly lists6mm D-shafts as compatible with the retained
[1614-0016-0006 bearing cartridge](https://www.gobilda.com/dual-bearing-pillow-block-6mm-bore/).
Its official STEP is archived unchanged under ../rev-r2-stock-shaft/research/vendor and placed in the
native assembly. It replaces the custom R06 axle;no custom CNC parts remain. The formed aluminum base,flat jaws and bent hanger are sheet parts.

## Nominal fit and retention

The shaft remains atZ=-52.85..+7.15. It has11mm coupling insertion,10mm Nub
engagement and1.5mm separation from the motor shaft. Its full-length D-flat
faces the existing Nub profile. The stock coupling still has a clamp and
set screw. The unchanged2mm front spacer seats between the Nub and front
inner ring. The4mm rear spacer leaves0.15mm nominal cold axial clearance
before the rear inner ring. Accept0.10–0.30mm with free rotation;do not
preload the two bearings by squeezing the stack. Check the actual purchased
shaft, Nub, screws and warm/cold movement during assembly.

Remove the641 retaining compound and activator from this version's BOM.
The supplier's intended stock shaft/cartridge fit replaces the special
bonded-journal arrangement. Do not machine the shaft to the old5.985±.002mm
journal specification or add the old local D-flat/runout.

## What the change does to the strength claim

The earlier custom17-4shaft was selected to provide a specified alloy and
high-strength condition for conservative overload calculations. A finished
stock shaft is available;the missing information is its material rating.
The catalog identifies stainless steel but gives no alloy, heat treatment,
yield strength, fatigue rating or numerical diameter tolerance. Compatibility
with the bearing does not establish those properties.

S therefore **withdraws the old17-4strength qualification**. The separate
stock_shaft_checks.json reports nominal section properties and calculated
stress demands for the estimated5lbf operating case and an independent
150N/1.35Nm sensitivity. K2 is displayed as a sensitivity, not waived or
converted into a claimed safety factor. No900MPa yield is assigned to this
stock shaft. These numbers are demands, not evidence that this particular
shaft has a guaranteed strength or fatigue life. Real preload, traction,
overload protection, hot operation and representative reversing duty require
bench validation before unattended use. This remains a stock-parts prototype.

R1's specified17-4custom-shaft alternative is preserved unchanged in
../rev-r-hanger and Git tag rev-r1-external-hanger.
