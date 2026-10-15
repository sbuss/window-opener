# Q6 machining review — NOT a fabrication release

Units mm. Material 6061-T6 for Q01 body, Q02 cover, Q03 fixed bridge. Use the matching Q6 files/manifest as one set; older Q4 files are preserved in Git. No vendor upload, order or supplier acceptance is implied.

## Files and geometry

- `Q01_body.step`: integral bearing saddle, motor pedestals, sidewall pivot ears, floor and walls. 5 mm floor/side walls, nominal 8 mm end walls. The front tool port has a local 2 mm land.
- `Q02_cover.step`: stepped removable cover, with 0.5 mm exposed outer edge rounding and openings for moving interfaces and pin service. Its slots are functional; do not fill them when smoothing the exterior.
- `Q03_bridge.step`: fixed backbone, pipe-clamp connections and two threaded pivot bosses. Original 1 mm outside perimeter rounding retained.
- `*_finished_reference.step`: nominal finished pivot bores. Q01 quote has two 7.8 mm pilots, reference has 8 mm bores. Q02/Q03 quote and finished reference are identical nominal geometry. Thread forms are not modeled.
- `manifest.json`: bounding dimensions, calculated volume and coordinate/axis/depth table for every tap. Frame: Z follows axle toward wheel, Y toward roof, X transverse; origin is pulley centre. Shaft centre Y = -89.4162025.

## Wheel bearings — integral support

Selected dimensional basis: SMB F626-2RS, 6 mm ID, 19 mm OD, 6 mm total width, flange 22 mm OD by 1.5 mm INCLUDED in width. Do not substitute a non-flanged 626 or infer that all alternate F626 products have the same flange dimensions. Simplified bearing solids represent catalog envelopes, not internal race/ball geometry.

- Integral saddle spans Z=-38.2 to -23.2, 15 mm long. One continuous straight 19 H7 bore, nominal axis (X=0,Y=-89.4162025), keeps both bearing seats coaxial.
- At 20 C, requested bore size is 19.000–19.021 mm. Confirm this close sliding fit with the selected bearing supplier for low-speed reversing load and hot aluminum. This is not an interference-fit specification. Do not anodize or coat precision seats without controlling final size.
- Bearing centres: -36.7 and -24.7; centre spacing 12 mm. Opposed flanges seat at -38.2 and -23.2. Front/rear complete bearing extents are -27.7..-21.7 and -39.7..-33.7.
- Saddle entry breaks are 0.3 mm. Keep flange seating faces flat and perpendicular to the common bore; proposed face-position/perpendicularity control 0.02 mm, subject to supplier process review. Final tolerances must account for bearing width/flange tolerances.
- A 25.4 mm front access port allows a straight boring tool to reach the entire 19 mm bore with motor/shaft/wheel/bearings absent. CAD verifies an 18.98 mm cylindrical tool envelope; tool holder, boring-head geometry and machine fixturing still require shop confirmation. The Ø31 mm inner port recess ends at Z=27, leaving 2 mm to the Z=29 front face.
- Stock Heyco 2713 plug: 25.4 mm mounting hole, 30.6 mm head, 11.5 mm overall height, up to 3.2 mm panel. CAD uses a 13.5 mm conservative envelope; snap fingers and dome are simplified. Standard nylon is rated to 85 C, not certified here for UV/weather ingress. No water-tight rating is claimed.

Assemble bearings from opposite ends with force applied to their outer rings. The shaft passes through both and couples to the motor. Retained wheel hub clamps the axle at the wheel side; coupling clamps it at the rear. Put one 2 mm spacer outside each bearing against its inner ring. Nominal rear gap is 0.15 mm between coupling face and rear spacer. Adjust the coupling position to measured 0.10–0.20 mm free axial movement while preserving at least 10 mm shaft insertion; verify after warming. Do not clamp bearing preload through the pair or stretch/compress the flexible coupling. Wheel centring on the pulley remains the controlling assembly datum. Clamp grip, inner-ring abutment and thermal endplay must be physically checked before powered use.

## Short pivots

Use two McMaster 90323A335 screws: 6 mm diameter x10 mm shoulder, M5x0.8 x6 mm thread, head Ø10 x3. Each enters from the wheel side. Only moving-side QFM-0608-03 bushings remain; remove the old stationary bushings, 8 mm spacers, shims, washers and nuts.

Fixed stations Z=-151.5 and -54. Moving ears start 6 mm ahead of them, with 3.175 mm local web. Each bridge boss extends rearward and has a 6.1 mm shoulder register ending at Z=station+0.475. The M5 tap continues 7 mm farther rearward; the screw engages nominally 6 mm, leaving 1 mm depth reserve. Finish the shoulder seat square; allow for thread runout and screw end chamfer. The tightened shoulder sets the head seat 10 mm ahead, leaving 0.30 mm nominal clearance beyond the moving bushing flange. It must rotate freely after the screw is tightened. Use the existing removable low-strength threadlocker in the fixed metal thread, away from bushings; final torque and fatigue/loosening qualification remain required.

Body pivot bores: finish two 7.8 mm pilots to 8 H7 (8.000–8.015 mm) for the retained bushings. The fixed bridge no longer needs 8 H7 bushing bores. Do not use ordinary drill clearance as the bushing fit. Support the module and unload springs before releasing pins. Unscrew and withdraw 17 mm toward the wheel, then lift the freed screw out; do not attempt an arbitrary long axial withdrawal through the existing pulley. A nominal CAD service check covers the 0–17 mm path through the three custom parts.

## Other fasteners and interfaces

- Motor clamp feet at Z=-85.85 seat on 10 mm integral pedestals. Two M4x18 screws: 4 mm counterbored floor grip +10 mm pedestal +4 mm nominal thread engagement.
- Both old wheel-bearing pedestals and all four M4 bearing screws are removed. No unsupported or floating mounts remain in the modeled load path.
- Four cover M4x10 flat-head screws have 7 mm nominal engagement into 8 mm taps. M4 screw centres and axes are in the manifest. CAD hole cylinders show nominal major thread diameter: **do not drill the tapped holes to the CAD major diameter**. Use the shop's appropriate M4x0.7/M5x0.8 tap drill and process, and preserve the depth table. Model does not represent helical threads.
- C01 stock pipe clamps remain unresolved, obsolete placeholders. The 26–28 mm nominal range covers inferred 27.375 mm old housing OD; mounting boss size/thread are not confirmed. Q03 assumes original clamp spacing -145/-40 and 3/8-16 connections with original grip. Resolve a current dimensioned clamp before releasing Q03; no custom clamp is required.
- Rear gland entry is now a through M12x1.5 tap at X=-12.5,Y=-104.5,Z=-163.5, directed+Z. It accepts the stock LAPP53111200 8mm thread directly, without an internal nut. The STEP has the nominal12mm major diameter, not the tap-drill diameter (nominal10.5mm). Wall8±0.1mm; combined thread-end allowances≤1mm, and inspect≥6mm usable engagement with the actual gland. External body/tool envelopes checked; gland-to-motor gap6.593mm. Cable bend/stripped-lead routing and sealing are not qualified.
- Bench cover removal requires supporting/disconnecting the moving module first. It is not verified as an in-place extraction with surrounding fixed bridge attached.

## Load and release gates

This revision is a smaller comparative prototype, not a load-rated mechanism. Moving the supports behind the wheel increases axle bending: bearing spacing 12 mm, wheel centre overhang 24.7 mm. The conditional 150 N radial screen produces 459 N front and 309 N rear reactions. A conservative 5 mm circular core inside the 6 mm D shaft gives 302 MPa bending and 0.192 mm tip deflection; adding 1.35 Nm torque gives 317 MPa equivalent stress. The selected shaft's alloy/yield/fatigue properties are unspecified. Do not interpret the supplier bearing static rating as a complete mechanism safety factor. Establish actual preload/traction force and qualify the shaft, hub, bearing flanges, boss and pivot roots; use a stronger shaft/material or a larger axle redesign if required. No FEA or fatigue proof is claimed.

Other existing gates: real window load and travel, site dimensions, obsolete clamp replacement, spring force curve/preload calibration, coupling torque/axial grip, humidity corrosion, sun/heat tolerance, gland/wiring/service access, locally enforced end limits, latched jam cutoff and runtime timeout. A valid STEP file does not resolve these. Supplier must review tooling, setups, minimum fillets, thin cover machining, precision fits, surface finish and cost before fabrication release.

## Q6 contact travel and tolerance requirements

Contact-side stop-slot angular extent increases2degrees. Clearance verification includes−2…8degrees; do not restore the old stop-slot outline. Actual spring tension sets tire contact; the nominal0.35mm tire indentation is not a certified preload. The full interface disposition and proposed inspection requirements are in audit/FIT_AUDIT.md (retained in the source package). Shaft/bearing fit, paired-pivot alignment, actual purchased fastener stacks and clamp replacement remain open. These requirements must be agreed with the shop before fabrication; ordinary default machining tolerance does not close them.
