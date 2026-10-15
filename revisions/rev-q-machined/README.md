# Q11 — springs directly on clamp saddles

[Interactive Q10/Q11 comparison](http://127.0.0.1:8775/output/comparison.html) · [Spring mount detail](http://127.0.0.1:8775/output/lower_clip_detail.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [STEP](cad/transom_machined_rev_q.step) · [Parts](PARTS_LIST.md) · [Fit specification](Q11_INTERFACE_CONTROL.md)

The old offset spring tabs and long stud/spacer assemblies are removed. A short integral fork directly under each clamp saddle supports both sides of the fixed spring pin. Each moving pin is supported by two cheeks integral with the floor. The spring load reaches the clamp and floor through short paired sections. The separate hinge webs retain only pivot and stop loads.

Fixed eyes areX=-21,Y=-45;rear/front planes areZ=-143.5/-26.5. The new nominal force reference is22.31N each,subject to purchased-spring calibration and real traction/load. Six custom pieces remain;modeled component groups change107to99. Custom aluminum changes710.8to710.4g. The design changes the load path,not the aluminum alloy;mass alone is not a CNC quote or stiffness rating.

Native,assembly/custom STEP,updated jaw DXF,BOM,source/specification and machining ZIP are synchronized. Q10 remains inreference/ and atrev-q10-simple-jaws. [Fork/load-path checks](output/spring_mount_checks.json) · [Motion/export checks](output/verification.json) · [Mount contacts](output/support_checks.json) · [Tolerances](output/tolerance_checks.json) · [Delivery](output/delivery_checks.json).

Checked digital prototype;physical old-yoke gap/thickness,site positions,clamp grip,actual spring calibration,wear/retention and hot commissioning remain required. [Thermal audit](../../controls/rev-b/THERMAL_AUDIT.md) remains applicable;no new heat qualification or supplier order is claimed.
