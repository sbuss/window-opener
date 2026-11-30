# Rev T1 — stock bearing on flat base

[Interactive preserved T / new T1 comparison](http://127.0.0.1:8782/output/comparison.html).
Front bearing bend/countersinks removed. Purchased32mm clamp bolts to the
floor through two stock3mm spacers. Both motor and bearing use the same flat
floor datum. Four base bends remain;no custom precision bearing mount.

Retains T's smaller stock hinge,two-screw lid,common M4 nuts/two washer sizes
and metal-only drive/spring/suspension load path. Eight M4×20 ordinary screws,
four M4×20 countersunk hinge screws and two M4×14 bearing screws;one M5×70
spring bolt and four OEM wheel screws are explicit exceptions. Motor/coupling
return2mm forward;stock4mm rear axle spacer restores11mm axle grip.

- [Manufacturing/assembly](MANUFACTURING.md)
- [Buying list](PARTS_LIST.md),26 stock lines,$147.74 before shipping/tax/custom work
- [SendCutSend upload guide](sendcutsend/UPLOAD_GUIDE.md)
- [Print instructions](PRINTING.md)
- [Mount alignment audit](ALIGNMENT_AUDIT.md)
- [Design scope](DESIGN_PLAN.md)

Native/export/motion/load results are digital checks. Existing site dimensions,
purchased fits,actual load/grip and150°F target hot operation require physical
commissioning. Manual M1 remains attended hold-to-run;automatic jam/thermal
protection and smart control are deferred. Supplier bend preflight is required.

Serve locally with `python3 revisions/rev-t1-floor-bearing/serve_review.py`
from the project root. Bound only to127.0.0.1 with an explicit per-file allowlist.
