# Current working model —T9 mechanics / M5 controller prototype

[Controller review](controls/thread-m5/review.html) · [Assembly and firmware](controls/thread-m5/README.md) · [Current parts](procurement/2026-10-25/BUYING_LIST.md) · [Price estimate](controls/thread-m5/PRICING.md) · [Mechanical cutaway](revisions/rev-t9-value-drive/output/comparison.html) · [FreeCAD](revisions/rev-t9-value-drive/cad/transom_hybrid_rev_t9.FCStd)

M5 replaces M4hand wiring with a100×55mm customPCB, stockXIAOC6 and Pololu4035. User chose tapOPEN/CLOSE plus separateNCSTOP and GoogleHomecontrol. Compiledbinary is MatteroverThread; with distantStreamer/goodWiFi, MatteroverWiFi is now recommended and awaiting the user's preference. Electronics are in the shaded wall-switch box; motor is connected over the20ftwire route. No new hub is needed.

T9motor/tractionmechanics, all metal/ASAgeometry and [SendCutSend ZIP](revisions/rev-t9-value-drive/output/sendcutsend_rev_t9.zip) remain unchanged. Existing M4manual controls remain archived under controls/manual-m4/. No custom axle or CNC housing.

Stockmerchandise$388.42;PCBminimumlotestimated$53–93 before freight/tax. Metalwork/printing,shipping,tax and optionalencoder are additional. User chose an estimate instead of signing in toJLCPCB;factorymatching/placementapprovalnotperformed. No final delivered total or order.

Desktopchecks pass; physical currentcalibration/limiting, railramps, stops, traction, heat, RF and Googlepairing remain required. Read [commissioning](controls/thread-m5/COMMISSIONING.md). Currentloop3.870Anominal is an engineering setting; upperrangeaccuracyis not guaranteed byTIabove4A. No140°Fqualification or physically proven mechanism claim. LocalGitmilestones preserve source/native/exports; no off-device backup or push.
