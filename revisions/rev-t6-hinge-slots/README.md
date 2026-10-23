# Rev T6 — adjustable hinge mounts

Superseded by [T7 measured geometry](../rev-t7-measured-fit/README.md). This native/export package is preserved unchanged; use T7 for new fabrication quotes.

**Site update, 23 October:** [new caliper measurements](../../research/site-measurements-2026-10-23/README.md) supersede the 4 mm yoke and 22.225 mm pulley-width assumptions in this preserved CAD. Actual values are 4.48 mm and 23.62 mm; groove opening 9.93 mm. Yoke width is now 16.51 mm (previously estimated 30 mm), bare tube diameter 27 mm and the local attached-hardware envelope 34.7 mm. The reported 25 mm pulley-edge-to-yoke-center distance needs the documented datum conversion. Jaw insertion gap is 5.34 mm and actual pulley OD is 126 mm. Nominal tire overhang is now only 0.89 mm per side. Remaining site fit checks are still open; do not treat the unchanged T6 export/cart as confirmed against these new measurements.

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

57 required stock pieces,down from T2's61;28 purchase lines versus26.
Purchasing updateT6:listed stock subtotal$151.35 before shipping/tax/custom work.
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

Serve with `python3 revisions/rev-t6-hinge-slots/serve_review.py`.

T6 replaces four hinge clearance holes with4.8x6.8mm transverse slots,retains M4 screws/nuts and adds four stock WF4SS washers underneath the nuts. Nominal screw locations,all materials,the corrected T5 reliefs and countersinks,and the ASA cover geometry remain unchanged. The earlier request for hinge taps is superseded by adjustable slots;only the two cover holes are tapped.

See [supplier configuration record](SUPPLIER_REVIEW.md) for current cart status. No purchase is authorized or made.
