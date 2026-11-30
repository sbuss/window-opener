# Rev T2 — countersunk assembly hardware

[Interactive preserved T1 / new T2](http://127.0.0.1:8783/output/comparison.html).
All added metric screws use DIN7991 socket flat heads:12 M4×20,2 M4×12 bearing,
1 M5×70 spring adjuster. Four base countersinks recess the drive heads;stock
solid finishing washers seat the other new heads on flat metal/plastic faces.
Finishing-washer rims sit proud;this is not flush hardware everywhere.
Factory wheel and clamp/set fasteners retain their specified head styles.

Stock floor bearing,common mounting datum,shaft geometry,four base bends and
metal load paths remain. Base right side moves1.5mm for countersink/die
clearance;guard width grows0.5mm to86.5mm.61 stock pieces/26 purchase lines,listed subtotal
$149.39 before shipping/tax/custom fabrication:hardware increases$1.65 fromT1.
Same vendor baskets. Four countersink operations are unquoted fabrication work.

- [Assembly and length conventions](MANUFACTURING.md)
- [Current buying list](PARTS_LIST.md)
- [SendCutSend files/configuration](sendcutsend/UPLOAD_GUIDE.md)
- [Print instructions](PRINTING.md)
- [Floor mount alignment](ALIGNMENT_AUDIT.md)
- [Hardware seats](output/countersunk_checks.json)
- [Design scope](DESIGN_PLAN.md)

Nominal CAD/load/thermal/export checks are not physical validation. Existing
site/part fits,conduit sourcing,supplier preflight and hot traction/duty checks
remain. Manual M1 is attended hold-to-run with normal end limits;automatic
jam/thermal protection and smart control are deferred.

Serve locally with `python3 revisions/rev-t2-countersunk/serve_review.py`.
Loopback127.0.0.1 only,explicit per-file allowlist.
