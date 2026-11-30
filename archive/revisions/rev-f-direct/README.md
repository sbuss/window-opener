# Rev F — direct motor on a housing-mounted spring hinge

A wide split clamp on the non-spinning operator housing carries a compact braced hinge. The whole motor, coupling and supported friction roller swing on that hinge; a tension spring pulls the wheel against the old pulley. The housing and everything attached to it still swivel about the user's identified pivot A.

This removes the belt, timing pulleys, additional shaft/bearings, long mounting rail and lower compression-spring floor from Rev E. The drive's lowest point rises by approximately **36 mm in housing coordinates**. This is the simpler design direction; the custom clamp and carriage still need fabrication detail and a physical load test.

[Interactive review](output/motion_review.html) · [Comparison with Rev E](output/direct_comparison.png) · [FreeCAD model](cad/transom_direct_rev_f.FCStd) · [STEP assembly](cad/transom_direct_rev_f.step) · [Parts changes](PARTS_CHANGES.md)

## The two different pivots

- **A:** the existing short pin on the capped-tube side. Housing, pulley and motor mounting move together around this axis, parallel to the long output shaft C.
- **S:** the new spring hinge beside the roller. Its axis is parallel to the pulley shaft. It allows small radial engagement/release movement while keeping the roller shaft parallel to the pulley.
- **C/B:** the existing output shaft and screw-to-crank pin. Their motion and the straight coaxial screw are retained from Rev D.

S is placed at the roller center height, with a 44 mm horizontal lever. At nominal contact, the sideways tangential drive force has zero moment arm about S; the spring controls radial tire pressure. Putting S far above the roller would give that tangential force a large lever, increasing contact in one motor direction and unloading it in the other. This is a geometric moment-arm observation, not a tested traction guarantee. Release changes that balance and is a power-off service movement.

The direct motor still uses a flexible coupling and two small roller bearings. These keep tire pressure out of an unverified motor output bearing. A wheel directly cantilevered on the bare motor shaft would require a documented radial-load rating.

## Construction and spring

The modeled collar is 44 mm wide on an assumed 32 mm housing. Four M4 screw envelopes clamp its two halves. Its lower jaw carries two broad triangular webs supporting a 6 mm hinge pin in double shear. A short metal carriage connects the motor face directly to the roller cheek. There are no long unbraced bent arms or lower rail. The native collar and carriage are integrated fabrication envelopes; their welded, bent or bolted construction is not yet specified.

The illustrative extension spring has approximately 47.9 mm eye spacing at engagement and 56.0 mm at 8° release. An assumed 25 N spring tension gives approximately 31.6 N tire-normal force before motor weight/gravity and other loads. These values size a layout, **not a purchased spring**. Real pull force, spring rate, initial tension, hook travel and attachment strength remain to establish. A spring adjuster, positive travel stop/service catch, pin retention and final bearing/fastener stacks need detail.

No existing seized mounting screw has to be removed in this concept. The old housing's wall thickness, condition and resistance to clamp slip must still support the new load. The broad collar is not a measured or commercially matched part.

## Review and validation

The crank slider controls the existing linkage; the release slider swings the entire motor carriage about S. The illustrative undeformed spring is hidden while released. Pulley spin is omitted. The -68° to +48° crank range remains an assumed review range, not the measured open/closed window endpoints.

Checks cover native/STEP validity and matching volume; 1,001 analytic screw-axis closure samples; 30 nominal crank poses; nine spring-release positions against the housing/clamp; 90 combined crank/release poses against the fixed site, A stubs, output shaft, crank and screw; moving-part internal overlaps; and selected load-path interface distances. The actual native motor shaft, roller shaft, screw and hinge axes are checked through combined poses. See [verification.json](output/verification.json).

The 0.4 mm split-collar seam is intentional. Tire compression and the roller set screws biting the hub are excluded from interference failure. Spring coil deformation, threads, unmodeled bolt heads and manufacturing tolerances are outside these checks. No numerical clamp strength or whole-assembly stiffness rating is claimed.

Physical open/closed limit switches and the existing jam/time-protection requirements remain necessary. Neither friction slip nor counting motor turns is an end-stop system. The Home Assistant temperature automation remains a later control-layer option, with the same 75°F open / 70°F close intent.

Before fabrication: measure the housing and endpoint poses, measure required pulley torque, confirm clamp suitability, complete the pin/joint/guard/stop details, select a rated spring and commission the hard limits and motor protection. No revision is an installation release.

## Reproduce

Use FreeCAD 1.1.3's Python for `cad/build_motion.py` and then `cad/verify_native.py`; run `build_review.py` using Python with NumPy/Pillow. [pose_in_freecad.FCMacro](cad/pose_in_freecad.FCMacro) opens the saved model with colors and both sliders. Earlier FreeCAD GUI sessions encountered a macOS accessibility crash; native API checks are independent of that GUI issue. Previous CAD files and Git tags remain preserved.
