# T13 — rotating dual-limit collar

[Interactive model](output/motion_review.html) · [FreeCAD](cad/transom_endpoint_t13.FCStd) · [Assembly STEP](cad/transom_endpoint_t13.step) · [Mount BOM](mount_bom.csv) · [Complete candidate parts CSV](purchase_candidate.csv)

Two stock **Omron D2HW-C222M** normally closed long-lever switches mount on a two-piece printed collar around the measured **21.5 mm rotating rod**. One sensor mounts on each half. The assembled halves act as one dual-limit unit; this is not a specialty switch containing two contacts operated together. Each switch has its own independently adjustable M3/locating-post seat and its own two-wire NC loop.

As the rod turns, the first lever approaches the existing stationary cover's underside at one end of travel; the second approaches it at the other end. Both are released between endpoints. The two printed halves are approximately78.70×32.88×17.0 mm and61.36×32.39×17.0 mm in their supplied print orientations. The tall fixed carrier, metal edge clamp, 1/4-inch carrier bolt and carrier washer are removed. No new roof holes, rotating tab, machined metal or SendCutSend parts are introduced. The original T9 base and M5.2 controller/pickup remain unchanged. T12 is preserved in its own directory and Git history.

## What is measured, and what remains assumed

The rod diameter21.5 mm, axial cover-to-arm gap37 mm and local flange thickness5 mm are user measurements. The inherited roof proxy has its underside42 mm above the rod center, or **31.25 mm above the top of the rod**. That vertical clearance has NOT been physically confirmed, and the cover's nonlocal outline remains photo-derived. Do not mistake the measured37 mm axial gap for this vertical clearance.

The inherited endpoint angles **−68° and +48° are illustrative**, not measured OPEN/CLOSE settings. The proposed contacts use actual modeled roof material; no hidden stop has been added. The collar may be rotated as a unit for initial alignment and each switch has ±2 mm trim, but that does not accommodate an arbitrary difference in actual angular travel. If the real span differs materially, update the two angle parameters and reprint the halves. Do not force the factory levers to compensate.

This is a completed digital concept/fit study, not physical fabrication approval. Before installed use, confirm the roof clearance at this collar station, actual endpoint positions, cover continuity beneath each tip, shaft roundness/paint grip, free space for the service loop, real stopping allowance and hot retention.

## Mechanics and wires

The nominal printed bore is21.7 mm on the21.5 mm rod, with0.8 mm split clearance. Two M3x16 screws with washers and locking nuts close the sensing collar. This small printed clamp carries switch reaction only; it is not a replacement for the window's structural shaft bearings. Print tolerances and ASA creep mean its real grip must be tested. Tighten gently, mark its position and check it after hot cycling. Do not crush the print or rely on the nominal clearance alone to guarantee grip.

Each switch keeps its unmodified factory M3 ear, locating post and20 mm lever. An M3x16 screw, two washers and locknut secure each switch. All four new screws are the same M3x16 size. The endpoint target depresses a lever by approximately3.5 mm, keeping its position below the manufacturer's lowest operating-position tolerance while retaining more than1 mm above the maximum total-travel position. That geometric reserve is not a measured motor stopping distance. The switch must trip before existing metal contact or sash overload.

The two300 mm molded-lead pairs follow separate paths outside the collar and merge into a loose four-wire service loop. The browser bends this loop as the bar turns; it remains fixed at the field-harness end. Its constant-diameter segmented CAD envelope is illustrative cable routing, not a cable-fatigue qualification or a mandatory sharp-corner pattern. Dress actual smooth bends, retain slack, secure both ends, protect existing metal edges, and keep moving portions away from the rod and crank. Do not tie the molded switch exits tightly. No extra conduit entry is needed. The same two controller NC loops still permit backing away from the operated endpoint without a PCB or firmware change.

## Parts and cost

The [mount supplement](mount_bom.csv) lists two existing switch types, four M3x16 screws, four M3 locking nuts, eight M3 washers and two printed halves. Stock hardware is retained or joins the existing vendors. The beam clamp, 1/4-inch button screw pack and M6 carrier washer are omitted.

The complete **candidate** stock budget is **$414.68**, versus T12's$420.64: a$5.96 reduction using the same historical prices/allowances. With the retained$53–93 PCB lot estimate it is$467.68–507.68 before shipping, tax, custom base fabrication and printing. This is not a refreshed cart or delivered quote. The original procurement ledger is preserved; use the separate T13 candidate list only if this concept is selected after checking the roof geometry. No order or upload has been made.

## Print and assembly

Print one `Collar_half_A.stl` and one `Collar_half_B.stl` in their supplied millimetre orientations at100% scale. Each fits a200×200 mm bed. ASA for installation; PLA is suitable only for a cool, unpowered fit check. Suggested starting settings:0.4 mm nozzle,0.2 mm layers,4–5 walls,5 top/bottom layers,40% infill and5 mm brim. Supports are needed under projecting switch seats/arms. Inspect the actual slice; no printer-specific slice or physical print has been validated. See [PRINTING.txt](print/PRINTING.txt).

Fit both switches to their own half before putting the collar on the rod. Assemble the collar without clamping fully, manually sweep the mechanism and establish real endpoint directions. Adjust the assembly/switches to trip before each real end stop, stay operated at that endpoint, and release on reversal. Tighten, dress the leads and repeat the unpowered sweep. Initial powered checks require STOP available and measured stopping/coast margin. Recheck grip, flex, wire retention and repeatability at operating temperature before automatic use.

## Verification

The generator checks117 nominal rod positions at1° intervals for rigid mount, fastener, OEM lead and contact-adjusted lever interference with the modeled rod, roof, cover, arms, pin, solved lead screw and inherited drive. It separately checks new-part interference and switch travel. The service loop passes a separate59-pose deforming-envelope check in2° steps, including self-crossing checks. All49 independent export/preservation checks pass. The viewer passes6,840 matrix point checks and120 fixed-camera poses. Independent native/STEP/print verification uses `research/verify_exports.py --endpoint-mount revisions/rev-t13-rotating-limits`. GPU packaging retains every source triangle; the Three.js viewer keeps the fixed-scale camera behavior.

[Build report](output/build_report.json) · [Independent export report](output/export_verification.json) · [Service-loop check](output/service_loop_checks.json) · [Viewer checks](output/viewer_verification.json)

Digital checks cover the nominal inherited geometry and sampled travel only. Actual roof/angle measurements, printed fit/grip, switch settings, lead flex life, heat behavior and stopping margin remain physical commissioning work.

Mobile preview update: the model appears above controls at phone widths. The
review HTML embeds its scripts and meshes, with an actual CAD image fallback
when interactive graphics are unavailable. See [mobile preview checks](../../research/viewer_runtime/mobile_browser_checks.json).
