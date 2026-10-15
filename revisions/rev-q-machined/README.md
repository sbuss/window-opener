# Q12 — spring hooks directly through plate holes

[Interactive Q11/Q12 comparison](http://127.0.0.1:8775/output/comparison.html) · [Spring detail](http://127.0.0.1:8775/output/lower_clip_detail.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [STEP](cad/transom_machined_rev_q.step) · [Parts](PARTS_LIST.md) · [Fit specification](Q12_INTERFACE_CONTROL.md)

Front and rear springs hook directly through single short plates on their clamp saddles and enclosure floor. Four spring pins,eight washers,four nuts,and all fork cheeks are deleted. No spring-anchor fasteners are added. Local thin lips admit hooks;3mm roots carry the load directly into the parent metal.

The stainless replacement has specified coplanar hooks and a reference load curve:nominal66.30mm overall span gives21.47N,versus conditional target21.36N. AUS hooks are specified coplanar;the90degree BUSS variant is not interchangeable. Published initial tension/rate are reference values,so real force still needs calibration.

Six custom pieces remain. Component groups change99to83. Finished custom aluminum changes710.4to697.6g. This simplifies hardware;it is not a new supplier quote.

Native,assembly/custom STEP,jaw DXF,BOM and machining ZIP are synchronized. Q11 is preserved inreference/ and atrev-q11-direct-springs. [Spring-hole checks](output/spring_mount_checks.json) · [Motion/export checks](output/verification.json) · [Mount contacts](output/support_checks.json) · [Delivery](output/delivery_checks.json).

Digital prototype;physical site fit,old-yoke gap,clamp grip,spring force/retention/wear and hot commissioning remain required. [Thermal audit](../../controls/rev-b/THERMAL_AUDIT.md) remains applicable;no new heat qualification or order is claimed.
