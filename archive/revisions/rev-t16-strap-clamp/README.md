# T16.1 — use the factory holes

[Interactive CAD](output/motion_review.html) · [Four-STL printer ZIP](print/window_opener_ASA_for_printer.zip) · [FreeCAD](cad/transom_t16.FCStd) · [Assembly](ASSEMBLY.md)

The clamp and spring anchor now use **two identical stock three-hole straight
straps and one stock T-plate**. No new or elongated holes in any of these parts.

- Upper straight strap: outer factory holes take two M4 clamp screws.
- T below the yoke: matching outer holes take those screws; the existing stem
  hole takes the spring bolt.
- Lower straight strap: outer holes mount it to the ASA body; its center hole
  takes the spring bolt. Sensor wires go around the end instead of through an
  extra hole.

Only two edge cuts remain: shorten the T's stem and trim 5.5 mm from the front
edge of the lower straight strap for wheel clearance. Deburr both cuts. The
upper strap is unmodified. The measured yoke needs no drilling.

Buy **two [Maker PLATE-STRIP-3](https://makerstore.cc/product/3-hole-joining-plate/)**
at $2.53 each and **one [Maker PLATE-T-5](https://makerstore.cc/product/5-hole-t-joining-plate/)**
at $5.75: **$10.81 for all three plates**, before shipping/tax, checked 2026-11-29.
All three are 4 mm 6105-T5. The former drilled steel anchor bar is removed.
[Hardware inventory](hardware_bom.csv) groups both straight straps into one order line.

![Factory-hole clamp and spring anchor, collar hidden](output/factory_holes.png)

The centered spring, M3 tie bolt, guide sleeve, motor, bearing and eight-pulse
pickup remain. Spring preload/hinge moment are unchanged. The thin lid still
rests in a plain open recess; it has no screws, retaining lips or spring hole.
The chassis alone changes in the printer set; the lid and two collar halves
retain their previous geometry. The ZIP contains four STLs and one short README.

[Export/fit](output/export_verification.json), [motion](output/motion_checks.json),
[load](output/load_screen.json), [lid service/heat](output/lid_service_checks.json)
and [print access](output/print_constraints.json) reports document the digital
screens. Stock receipt fit, print shrink/warp, hot creep, spring/washer seating,
clamp slip, actual magnet pulses/runout and unmeasured roof/endpoints remain
physical commissioning checks. Previous T16 is preserved at Git commit21790b5.
