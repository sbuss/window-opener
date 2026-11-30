# T15.1 — thin lid,two screws and housing-mounted sensor

[Interactive CAD](output/motion_review.html) · [Four-file printer ZIP](print/window_opener_ASA_for_printer.zip) · [FreeCAD](cad/transom_t15.FCStd) · [Assembly STEP](cad/transom_t15.step) · [Hardware and assembly](ASSEMBLY.md)

The Hall sensor bonds directly to a small pad at the front edge of the ASA
roof, beside the magnet circle. **No pickup arm, bracket06, mounting screw,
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
The chassis now has two bridge posts and rear tongue sockets. The lid is
3mm thick. A separate stock steel crossbar carries the spring;two shared
M4x25 screws and metal sleeves bypass the lid. Rear tongues replace the other
cover screws. The collars retain their previous geometry. T14 and all its files stay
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
