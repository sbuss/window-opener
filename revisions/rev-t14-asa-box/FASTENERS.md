# Screw-length audit — 2026-11-04

The four hinge screws are now **M4×25 DIN7991**, replacing M4×30. Their
length includes the countersunk head. Each passes through the purchased hinge,
11mm ASA pad,1mm washer and5mm locknut. Nominal projection beyond the nut is
4mm rather than9mm. M4×20 would stop1mm inside the locknut,so25mm is the
shortest usable length in the existing5mm length series.

Other selections were checked against the actual installed solid geometry:

| Location | Quantity | Screw | Beyond final nut / female engagement |
|---|---:|---|---:|
| Hinge leaves |4|M4×25 countersunk|4mm beyond locknut|
| Structural roof |6|M4×25 socket cap|2mm beyond locknut|
| Motor floor mount |2|M4×25 socket cap|4mm into purchased female thread|
| Bearing floor mount |2|M4×20 socket cap|4mm into purchased female thread|
| Front clamp,Hall side |1|M4×35 socket cap|1.82mm beyond final nut|
| Front clamp,other side |1|M4×30 socket cap|3.82mm beyond nut|
| Spring adjuster |1|Retained M5×70 countersunk|8.30mm beyond adjusting locknut|

Socket-cap lengths exclude their heads. The Hall-side screw also carries the
pickup bracket and its secondary nut. Shortening the other front screw to25mm
would stop inside its nut. Those existing lengths remain to avoid new recesses
or less common intermediate lengths. The spring adjuster retains its longer
tail for spring-preload adjustment and setup. The stock U-bolt is unchanged;
its ends project about4.64mm past the included nuts.

The nominal projections are independently calculated from the native solids in
the included `fastener_audit.json` report. The digital check requires at
least two full thread pitches beyond each checked nut. Confirm engagement with
the actual washers/nuts when assembling. The hinge-length correction did not
change drive axes,spring preload or purchased mounting components. The subsequent
wheel-guard removal deletes two M4×30 screws,two locknuts and four12OD washers,
and fills the two former guard holes in the chassis.
