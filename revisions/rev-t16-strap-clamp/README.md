# T16 — stock straight/T clamp and recessed lid

[Interactive CAD](output/motion_review.html) · [Four-STL printer ZIP](print/window_opener_ASA_for_printer.zip) · [FreeCAD](cad/transom_t16.FCStd) · [Assembly STEP](cad/transom_t16.step) · [Assembly](ASSEMBLY.md)

The front mount now uses a stock 4 mm straight joining plate above the existing
C-yoke's bottom leg and a matching T-plate below it. Two M4 screws clamp the leg.
The spring sits on the T's forward stem, centered across the yoke. Its bolt pulls
a narrow steel anchor in the housing upward. This deletes both eye bolts,
the shoulder cross-pin, their spacers and retaining hardware.

The stock plates cost **$8.15 before shipping/tax**: [straight $2.40](https://makerstore.cc/product/2-hole-joining-plate/)
and [T $5.75](https://makerstore.cc/product/5-hole-t-joining-plate/), checked
2026-11-29. They require drilling/filing and a stem trim; they are purchased stock,
not finished bolt-on fittings. [Shop templates](templates/drilling_templates.svg)
and [changed hardware inventory](hardware_bom.csv) describe the modifications.

A shorter [Lee LCM125DA01M spring](https://www.leespring.com/compression-specific-new/425281)
provides about 112 N nominal preload. One stock steel sleeve keeps this short coil centered on the M3 bolt. Its forward location preserves the previous
calculated 18.33 N·m spring moment at the rear hinge, with zero lateral spring
offset. The motor, tire, shaft, bearing, rear hinge and limit-switch collars stay.
The spring tie bolt becomes M3 × 45; eight thinner Eclipse N801 4 × 2 mm
magnets replace N802 discs so the complete magnet circle clears it. The same
Hall sensor and eight pulses/revolution remain.

The **solid 3 mm lid rests in a plain open-top depression**. It has no retaining
lips, clips, screws, spring opening or attached wiring. Lift it 5 mm, then take
it out sideways. The spring and Hall pickup stay installed. A 50°C differential
expansion screen plus 0.4 mm combined print error leaves 0.348 mm total length
clearance and 0.696 mm total width clearance. Actual ASA warp/shrink needs a trial fit.

![Current clamp, with collar hidden for visibility](output/clamp_detail.png)

Only four prints: chassis, lid and two retained limit-collar halves. The ZIP
contains exactly those STLs and one short README. Use the set together.
Prior revisions are preserved separately.

[Export/fit](output/export_verification.json), [motion](output/motion_checks.json),
[load](output/load_screen.json), [lid service/heat](output/lid_service_checks.json)
and [print access](output/print_constraints.json) reports record the digital
checks. The load screen includes bending and torsion in the T, net sections,
clamp-bolt tension and ASA anchor posts. These are prototype screens, not physical
proof or a hot-life rating. Receipt inspection must confirm the stock T outline
and hole sizes; physical commissioning must confirm preload/travel, clamp slip,
real pulley runout/magnet clearance, print creep and the unmeasured roof/endpoints.
