# Rev L — stock clamps, custom carriage

The custom clamp jaws from Rev K are removed. Three purchased split pipe clamps and three short stock threaded eyes support a compact custom carriage. Only four laser-cut pieces remain: a base, two matching pivot cheeks and one spring rail. All are 3.175 mm 6061-T6. Rev K and all earlier revisions are preserved unchanged.

The two pivot clamps carry the common shaft through solid rod-end eyes, 64 mm apart. Two stock face-mount hubs grip that shaft and bolt to the carriage cheeks. The third clamp independently anchors the tension spring; it is not a third hinge support. Both motor directions load the same pair of supports. The spring and drive follow the swiveling old housing.

Stock parts provide the tube grip, pivot eyes, shaft, hubs, motor clamp, roller bearings and tire. Custom cutting is limited to connecting those parts in a compact shape. No custom clamp teeth, layered jaws, side-loaded clamp bolt pockets, bushing press fits or unresolved thrust shim stack remain. Two stock shaft collars bracket the front eye, with nominal0.6mm face gaps that can be adjusted during assembly. Rear eye floats axially. Actual running clearances and wear require checking.

## Comparison

See `output/comparison.html` for synchronized Rev K / Rev L views, or `output/comparison.png`. Measurements and static load screening are generated in `output/compact_analysis.json`; verification is in `output/verification.json`. The new carriage retains the compact motor position. Purchased clamp/eye envelopes can make the complete assembly wider than K; this is a deliberate simplification, not a claim that every dimension shrinks.

The stock clamps are nVent CADDY 454005 candidates. Manufacturer nominal OD range covers the measured 27.375 mm housing, with EPDM lining and a 3/8-inch mounting nut. Band width uses the manufacturer's 29/32-inch B dimension. Boss face radius35 mm, depth and closure shapes remain packaging assumptions. The exact casing and thread engagement must be checked before cutting plates. Manufacturer suspension capacity does not establish resistance to rotation on this old painted tube.

McMaster 2434K556 solid stainless eyes use a 2-inch eye-center length, 3/8-16 shank, 3/8-inch bore/thickness and 13/16-inch head OD. Their purchase dimensions were checked against the primary catalog. Shank/head blend is simplified. Nominal pivot insertion is10.33 mm and spring-eye insertion13.33 mm into the assumed clamp boss; actual female depth and shaft/eye running fit are unverified. A nominal3/8-inch shaft in a nominal3/8-inch hole does not by itself guarantee a free pivot.


Nominal added-hardware bounds in housing coordinates are109.3 ×145.8 ×196.5mm versus K89.6 ×154.6 ×196.5mm:19.7mm wider,8.8mm shallower, unchanged length. Four custom plates total115g versus369g for K’s twelve cut pieces; this is not a complete assembly weight comparison. Hinge radius is75.5mm versus71.7mm for K and101.3mm for J.

Under the same assumed5lbf pull,0.4 friction and1.2kg moving mass, static screening gives36.7N required spring force and80.5N peak hinge reaction. The spring eye span is59.5–69.6mm over the modeled release. These conditional figures do not prove spring preload, grip, wear, stiffness or strength.

Verification:106 valid native shapes, matching assembly STEP solids, three independently rebuilt DXF profiles, nominal changed-part checks, nine release samples and45 combined site/release poses pass. The linkage solver retains a straight screw over1,001 poses. Checks use modeled envelopes, not a scan of the actual installation.

## Supply and physical checks

The manufacturer page currently says the selected clamp is no longer available, while distributors still list it. Grainger displayed $5.06 each on2026-10-14; stock for three units is unconfirmed. The BOM flags this explicitly. No supplier uploads or purchases were made, and no complete cost is claimed.

The approximate5lbf pull, friction, moving mass/CG, spring force curve, pulley rim/runout and site travel remain unmeasured. Static screening is not a structural or installation rating. Clamps must resist both rotation and sliding without crushing the old tube. The short eyes still experience bending; a catalog tensile strength alone does not rate this joint. Verify plate/tab stiffness, bolt seating, tool access and all running fits on a prototype. Restore/retain the separate limit, current, runtime and thermal protections before powered commissioning.

## Files and reproduction

- `cad/build_hybrid.py`: source geometry, imports preserved Rev I and K vendor CAD read-only.
- `cad/transom_hybrid_rev_l.FCStd` and `.step`: matching native and assembly export.
- `cut-files/`: three DXF/STEP profiles and quantity manifest; quote/prototype files, not production release.
- `parts_list.csv` and `PARTS_LIST.md`: mechanical list with source links and unresolved selection notes. Controls/limit-station hardware remain the prior separate specification.
- `cad/verify_hybrid.py`: native/STEP/DXF consistency and sampled interference checks.
- `research/analyze_hybrid.py`: conditional rigid-body load and envelope comparison.
- `build_review.py`, `serve_review.py`: deterministic CAD render and loopback-only review.

Build and verify with installed FreeCAD Python. Analyze/render with the bundled NumPy/Pillow Python. Run `research/verify_delivery.py` for source/browser/link/history checks. Parameters and generator are authoritative for these feature solids; preserve GUI changes before any regeneration.
