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
| Front cross-pin |1|5mm×35mm shoulder pin,M4×5mm thread|1.8mm beyond M4 plain nut|
| Stock steel eye stems |2|M5×25 center-to-tip WDS611-2005|2.02mm beyond M5 plain nut|
| Hall bracket |1|M4×30 socket cap|4mm beyond captive locknut|
| Spring adjuster |1|Retained M5×70 countersunk|8.30mm beyond adjusting locknut|

Socket-cap lengths exclude their heads. The front mount uses two purchased steel eyes and a stock shoulder
screw with a35mm smooth span and5mm M4 threaded end. Its plain nut is retention
only and seats on the metal shoulder;use metal-only medium-strength threadlocker on it and both M5eye nuts. The M5stems pass through the ASA plate and15ODwashers,not printed threads.
The Hall bracket has its own M4 screw and captive nut. The spring adjuster retains
its longer tail for preload adjustment and setup. The stock U-bolt is unchanged;
its ends project about4.64mm past the included nuts.

The nominal projections are independently calculated from the native solids in
the included `fastener_audit.json` report. The digital check requires at
least two full thread pitches beyond each checked nut. Confirm engagement with
the actual washers/nuts when assembling. The hinge-length correction did not
change drive axes,spring preload or purchased mounting components. The subsequent
wheel-guard removal deletes two M4×30 screws,two locknuts and four12OD washers,
and fills the two former guard holes in the chassis.
