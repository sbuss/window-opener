# Rev T5 — SendCutSend fit corrections

[Interactive current model](http://127.0.0.1:8784/output/comparison.html).
Two M4×12 countersunk screws from above retain both printed enclosure halves
to tapped M4 holes in the metal body. The bottom is solid3mm ASA with an
overlapping seam. No underside enclosure screws,retaining arms or captive nuts.
Stock5mm sleeves carry screw preload into metal;the printed lap joints float.
Motor,bearing,hinge and spring loads remain entirely on the metal chassis.

The enclosure splits laterally through the wheel/spring/hinge/conduit openings.
Support the unit,remove the two top screws/washers,lift out the two loose
sleeves,and separate the printed halves sideways. No suspension disassembly.
Nominal service paths and short hex-key access are checked in the native model.

53 required stock pieces,down from T2's61;27 purchase lines versus26.
Purchasing updateT5:listed stock subtotal$151.07 before shipping/tax/custom work.
H11 is now McMaster92871A063,$3.84;+$1.42 from the previous$149.65 list,
eliminating the separate Mouser mechanical order. Same20×8×5.3mm nominal
envelope;native CAD now identifies the selected McMaster sleeve.
One5mm spacer pack joins the existing goBILDA basket. S01 now has five bends,
four floor countersinks and two M4 taps;see the supplier quote check below.
Footprint86.5×204.5mm unchanged;solid bottom adds1.75mm to body depth.

- [Buying list](PARTS_LIST.md)
- [Assembly/service](MANUFACTURING.md)
- [SendCutSend files](sendcutsend/UPLOAD_GUIDE.md)
- [Print instructions](PRINTING.md)
- [Cover retention/service checks](output/cover_retention_checks.json)
- [Drive alignment](ALIGNMENT_AUDIT.md)

Digital fit/export/load/heat screens are not physical qualification. Supplier
bend/tapping preflight,existing site dimensions,conduit sourcing and actual
print/hot-duty checks remain receipt/commissioning work. Manual M1 remains
attended hold-to-run;no automatic jam/thermal protection or smart control.

Serve with `python3 revisions/rev-t5-supplier-fit/serve_review.py`.

T5 corrects the two bottom corner reliefs and adopts the supplier M4 countersink preset0.315 /0.164 /90 degrees. All four custom materials and sheet thicknesses remain as T3;T4 is an unreleased experiment on hold. Mount hardpoints and printed geometry are unchanged. See [supplier configuration record](SUPPLIER_REVIEW.md).

**Supplier cart validated:**five bends without relief warnings,four underside countersinks,two M4 taps,anddeburring. Corrected base$69.60;all four metal parts$99.36 with free shipping currently shown,before tax/final address validation. Saved cartC9756329. Nothing purchased.
