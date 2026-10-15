# Q9 — direct pivot drops

[Interactive Q8/Q9 comparison](http://127.0.0.1:8775/output/comparison.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [Assembly STEP](cad/transom_machined_rev_q.step) · [Parts](PARTS_LIST.md) · [Interface specification](Q9_INTERFACE_CONTROL.md) · [Audit](audit/FIT_AUDIT.md)

The front lower-leg clip includes its local pivot drop. One rear stock tube clamp carries a short second drop. Both enter the existing housing reliefs and connect directly to its pivots, spring anchors and stops. The long connecting bridge is gone. The clamp moves20mm forward toZ=-155;the unchanged enclosure is nominally192.5×71mm.

Fixed-mount aluminum falls from288.9to108.5g. Total custom aluminum falls from928.7to748.3g;the separate precision axle is12.9g. Six custom pieces replace five,and one nominal stock shim is added. Reduced mass is not a delivered CNC quote:the two drops need separate setups. Q05 can be flat-cut;Q01–Q04 and Q06 require machining.

The independently mounted pivots must be aligned. The rear seat provides +/-1mm lateral adjustment and a selected0/0.5/1mm stock shim stack. Clock and slide the pipe clamp while the assembled housing locates both seated pivots;verify common-axis tolerance and free release motion after tightening. Clamp contact,preload,slip and physical strength remain acceptance items. The stock clamp is not machined or modified.

Q8 is preserved at tag rev-q8-lower-gap-clip,in reference/q8.FCStd with its mesh,BOM,interface specification,image and complete machining package. Earlier tags and snapshots remain preserved. Q9 updates the native,assembly/custom STEP,manifest,ZIP,BOM,source,review and verification together.

[CAD/export/motion checks](output/verification.json) · [Mount contacts](output/support_checks.json) · [Direct-drop fitting checks](output/direct_drop_checks.json) · [Drivetrain](output/drivetrain_checks.json) · [Tolerance budgets](output/tolerance_checks.json) · [Clamp/site envelopes](output/interface_envelopes.json) · [Mass/service paths](output/comparison_metrics.json) · [Delivery integrity](output/delivery_checks.json).

Drivetrain and thermal provisions are retained from Q8. Read the [thermal audit](../../controls/rev-b/THERMAL_AUDIT.md):motor/tire service limits and installed heat/load/travel remain unqualified. The local yoke gap/thickness and absolute rear station remain photo-based assumptions. This is a checked digital prototype,not fabrication or hot-operation approval. Current linked parts include exact SKUs or manufacturing-service routes;no current delivered total,supplier upload,order or remote push is claimed.
