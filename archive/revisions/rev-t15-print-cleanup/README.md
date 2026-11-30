# T15.3 — screwless sliding lid

[Interactive CAD](output/motion_review.html) · [Four-file printer ZIP](print/window_opener_ASA_for_printer.zip) · [FreeCAD](cad/transom_t15.FCStd) · [Assembly STEP](cad/transom_t15.step) · [Hardware and assembly](ASSEMBLY.md)

The Hall sensor bonds directly to the fixed front channel of the ASA housing, beside the magnet circle. **No pickup arm, bracket06, mounting screw,
washer or nut.** Eight bare magnets at50.7mm radius bond to the pulley; no magnet capsules.
The decoupling capacitor sits inside the housing. Leads run around the open
front edge into the enclosure, clear of the rotating tire.

A3.175 mm steel plate replaces the12 mm thick printed front jaw. Width is now
50.8 mm instead of78 mm. The yoke contact, stock eyes and smooth shoulder pin
remain. Stock steel spacers carry eye loads into the plate. The rear uses a
stock steel L-angle and the retained bought hinge, with no printed saddle or
gussets. These are stock sections requiring ordinary drilling/filing and a
small angle-leg trim, **not finished predrilled bolt-on fittings**. Templates
are in [templates](templates/drilling_templates.svg).

Only four prints remain: chassis, roof and the two limit-switch collar halves.
The chassis has two internal bridge posts and front/rear wall channels.
The flat3mm lid slides out toward the right (+X) without screws. Its spring
slot opens to the trailing left edge,so the drawbolt exits as the lid slides.
The sensor and its wires stay on the fixed housing. The steel spring bridge
uses two internal M4x20 button-head screws,with heads below the lid;the two cover sleeves
are deleted. There are no rear hooks,nubs or attached lid wiring.

Channels have3.5mm height for the3mm panel and1.6mm total fore/aft clearance.
A50°C lid-to-frame temperature difference,assumed120µm/m/°C expansion and
0.4mm combined print error leave0.315mm length clearance and0.082mm height
clearance. The right side is open for expansion. These are explicit design
allowances;trial-fit the actual ASA print for shrinkage and warping.
See [lid service/heat checks](output/lid_service_checks.json).
The collars retain their previous geometry. T14 and all its files stay
preserved separately. Do not mix old04/05/06 prints into this version.

![Current assembly](output/assembled.png)

Digital checks cover native/STEP/STL identity, contacts, nominal interference,
sampled release/linkage poses, screw stacks, actual net steel/ASA sections and
bed/support-removal geometry. The print audit uses1.6 mm straight or dogleg
escape probes; small horizontal holes up to5 mm are designated bridges with
support disabled. Larger exterior overhangs still need removable supports.
This is **not a machine-specific slicer or hot-load qualification**. Real
sensor pulse pickup, actual magnet bond surfaces/runout, hot ASA creep and
unmeasured roof/endpoint geometry remain commissioning checks.
