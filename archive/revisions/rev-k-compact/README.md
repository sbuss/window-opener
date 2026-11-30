# Rev K — compact integrated saddles

[Interactive comparison: Rev J → Rev K](http://127.0.0.1:8768/output/comparison.html) · [CAD comparison](output/comparison.png) · [FreeCAD](cad/transom_compact_rev_k.FCStd) · [STEP](cad/transom_compact_rev_k.step) · [Mechanical parts](PARTS_LIST.md)

Rev K replaces the three stock pipe clamps, long threaded pivot eyes and pedestal pivot mounts with two custom split saddles. Each saddle incorporates its hinge support; the rear saddle also carries the spring anchor. The entire mechanism follows the existing housing swivel. Rev I and Rev J remain untouched.

## What improved, and what did not

Dimensions below are the added mechanism's axis-aligned bounding box in housing coordinates at nominal engagement. They exclude the original pulley, housing and building structure, include fastener protrusions, and are not the full motion swept envelope.

| Measure | Rev J | Rev K |
|---|---:|---:|
| Width |121.8mm|89.6mm|
| Height |149.7mm|154.6mm|
| Length |200.0mm|196.5mm|
| Hinge distance from housing axis |101.3mm|71.7mm|
| Tray length |189mm|172mm|

About26% narrower and25% less bounding-box volume. Height increases about5mm; overall length is still governed by the motor and roller shaft. The older pulley itself remains about129mm across, so this is a reduction of added hardware, not a26% reduction of the whole existing window mechanism.

The custom pieces increase from4 to12 (five unique profiles). Rev K's custom aluminum totals about369g versus173g for J's plates, but K also removes stock clamps/eyes/mounts. Total assembly weight and cost have not been established. Compactness is the demonstrated improvement; lower weight, fewer pieces and lower cost are not claimed.

## Load path and motion

Tire force goes through the stock6mm roller shaft and two bearings into the tray. Two custom cheeks attach to purchased3/8-inch clamping hubs and a common pin. Two nylon bushings carry that pin in the custom saddles,64mm apart along the housing. The saddles grip the existing tube. The motor clamp carries motor weight/torque; it is not the roller's bearing support. The spring reacts against the rear saddle, so a third housing clamp is unnecessary.

The two stations retain an axial lever arm against rocking. The shortened radial distance removes the long threaded cantilevers, but the new plate joints and clamp pockets introduce their own compliance. Tab shoulders carry shear; bolt preload keeps the shoulders seated. Do not assume doubled sheets behave as a fully bonded monolithic plate.

[Conditional rigid-body calculations](output/compact_analysis.json) evaluate both traction directions. With5lbf pull, assumed friction0.4 and1.2kg moving mass, required spring force is37.3N versus49.2N for J; peak hinge reaction is88.1N versus96.1N. These use the same assumed CG/mass for comparison, not a weighed assembly.10lbf is a sensitivity case, not a validated safety factor. This is equilibrium analysis, not FEA, fatigue, bolt preload or old-tube crushing qualification. Motor torque is internal to the carriage free body and is not added a second time.

Nominal spring span is68.6–77.6mm over0–8° release. That fits the candidate's48–80mm geometric span; its actual force at these lengths remains unknown. Grease, paint, rim shape and tire runout can change traction substantially. Current limits, directional endpoint switches and maximum run-time protection remain necessary before use.

## Construction and unresolved fit

The saddle/cap profiles are two6.35mm aluminum layers per half, giving12.7mm contact width at each station. The carriage uses3.175mm sheet. All profiles are flat cuts: no bends, welds, edge drilling or tapping. M4 clamp bolts run in open in-plane channels with side-access head pockets and captured nut pockets. Lamination bolts hold the layers together. The proposed hex-head bolts need a suitable thin7mm wrench; actual assembly and tightening access are not certified.

The27.45mm nominal clamp bore and0.6mm split are a starting fit for the circumference-derived27.375mm tube. Paint, out-of-roundness, actual wall thickness and the old tube's allowable clamping pressure are unknown. Do not infer torque capacity from the model. A representative saddle fit/grip test is the first physical gate.

The12.75mm pivot hole is not a proven press fit for McMaster6389K445. The supplier's bushing OD range and laser-cut tolerance can produce either interference or looseness. Test coupons or a revised hole/retention process are required before release. The thrust shim stack is a dimensional placeholder pending an exact stock SKU and measured endfloat. The prototype can be assembled around the tube; its end cap does not need removal.

The wheel still bridges the pulley rims, rather than entering the6.35–9.525mm rope groove. The existing carrier, roof and linkage are included, with the correct housing swivel topology, but their dimensions and motion range remain photo-based assumptions. Site clearance checks cannot substitute for measured endpoint poses.

## Validation and reproduction

[Verification report](output/verification.json):128 valid native component shapes;266 STEP solids match the native export.5,376 changed-pair checks have no unclassified interference at nominal engagement;9 release positions and45 combined site/release poses also pass.1,001 linkage closure samples remain straight. Five DXFs independently reconstruct as closed faces and match their flat STEP volumes. Intentional threaded engagements and tire compression are excluded from interference claims. The extension spring is a schematic envelope; release hides its undeformed coil in the viewer.

Run `cad/build_compact.py` and `cad/verify_compact.py` with FreeCAD's Python runtime. Run `research/analyze_compact.py` and `build_review.py` with the bundled NumPy/Pillow runtime, then `research/verify_delivery.py`. The generator reads Rev I's preserved purchased components and writes only K. Rev J is the visual comparison. Source parameters/generator control dimensions; the native component shapes are editable but must be preserved before regeneration.

Manufacturer CAD for the new hubs is retained unchanged under`cad/vendor`; internal thread detail is suppressed only in the derived assembly to avoid an invalid STEP trim. Fastener/nut/bushing envelopes are simplified where indicated. [Source notes](research/sources.md) distinguish catalog dimensions from assumed fit.

**Status: compact design study, not manufacturing release or physically proven mechanism.** No quote, upload, purchase or remote Git push was performed.
