# Rev G — measured pulley, purchased hardware

This revision turns the housing-mounted friction drive into a catalog assembly. The whole motor, roller and tension hinge follow the existing housing swivel at A. The original output shaft rotates at C; the straight screw joins its crank at B. No fixed bracket crosses those moving joints. The existing roof/carrier geometry remains in the model as a clearance constraint.

**Status: bench-fit candidate.** The new module is composed of off-the-shelf parts. The old pulley/tube, motor body, clamp-band routing, deformed spring and some fasteners use dimensional envelopes. The model does not certify old-housing strength, traction, spring force, clamp grip or installed endpoint operation. The new GUI review could not be exercised while the Mac was locked; FreeCAD native API checks and CAD-derived renders were used. The optional `cad/present_in_freecad.FCMacro` applies review colors without saving over user edits. Read the current [verification report](output/verification.json) and [parts list](PARTS_LIST.md) together.

## Files

- [Native FreeCAD assembly](cad/transom_catalog_rev_g.FCStd), [STEP assembly](cad/transom_catalog_rev_g.step), [interactive motion review](output/motion_review.html), [CAD overview](output/catalog_overview.png).
- [Separate limit-station FreeCAD](cad/limit_mount_fit.FCStd) and [STEP](cad/limit_mount_fit.step). Build two. They are deliberately unpositioned because the actual open/closed sash poses are not yet measured.
- [Parts and pack prices](PARTS_LIST.md), [CSV](parts_list.csv), [measured dimensions](cad/field_measurements.json).
- `cad/build_catalog.py` assembles unmodified vendor STEP geometry; `cad/verify_catalog.py` reopens exports and checks sampled motion. `cad/build_limit_fit.py` checks the separate switch-mount interface. `cad/check_fastener_heads.py` checks exposed screw heads and fasteners through release. `make_parts_list.py` reproduces prices/pack arithmetic; `build_review.py` creates the local review.

## Confirmed geometry and remaining estimates

| Item | Value / evidence |
|---|---|
| Housing circumference | User: 86 mm; circular outside diameter = 27.375 mm |
| Pulley overall width | User corrected and confirmed **7/8 inch = 22.225 mm** |
| Clear rope groove | User: between 1/4 and 3/8 inch = 6.35–9.525 mm |
| Groove depth | User: a little less than 1/2 inch; model uses 11.5 mm as an unverified envelope |
| Circumference | User: 395 mm, measured about 1–2 mm inside outer lip |
| Outer pulley diameter | **127.73–129.73 mm if “inside” means radial depth**. Midpoint 128.73 mm modeled; this is inferred, not a directly measured OD |
| Tire | AndyMark am-3156_blk: 50.8 mm diameter, 25.4 mm wide, 60A tread |
| Contact | Across both outer lips, not within the groove; nominal width overhang 1.5875 mm each side |
| Housing/output pivot positions, carrier dimensions, travel | Photo estimates inherited from corrected Rev D–F topology; user identified the pivots, not their exact axes/spacing |

The old 47.625 mm pulley width was a ruler-offset error and is superseded here. The 395 mm measurement is not the groove-root circumference. The real lip rounding, unequal lip diameters, tire shoulder and lateral runout may use up the small width allowance. A light hand-held tire fit test should establish whether both rims contact without side drift before applying motor force. Remove the manual rope for this configuration.

## Assembly map

Use the pulley middle plane as Z=0; positive Z points along the screw toward the crank. All positions below are in the housing frame before its swivel, and before the moving tray swings into contact. The generator and native model retain exact coordinates.

1. Open the two SAE 44 worm bands and wrap them around the tube and the **96 mm full-height channel**, open side down. Channel spans Z=-112 to -16 mm. Nominal band center planes are -60 and -22.4 mm; relocate slightly for actual screw-case clearance while keeping bands seated on channel. Do not loop through the old swivel or attach to a fixed carrier. The channel's top web is tangent to the 27.4 mm tube. This noncircular band mounting needs a grip test; clamp torque is not a proof load for the old tube.
2. Bolt two 40 mm square grid plates outside the right wall of the **192 mm low-side moving channel**, with plate centers at Z=-88 and -40 mm. Bottom plate holes use the channel's 8 mm grid row and M4×12 screws, washers and locknuts. On the rear plate use Z=-104 and -72 mm for both the bottom screws and moving hinge screws; these positions clear the motor clamp and its risers. The front plate uses Z=-48 and -32 mm. No drilling or bending of these purchased parts is intended.
3. Mount the two 38 mm hinges on one straight Z axis. Fixed leaves use four 6 mm spacers and M4×12 screws. Moving leaves use four 3 mm spacers, four 0.5 mm shims and M4×9 screws through the upper grid-plate row. The spring hinge is beside the motor tray; it is distinct from the old housing swivel.
4. Install two 37 mm motor clamps at Z=-96 and -88 mm on four 10 mm spacers with M4×18 screws. Point clamp pinch bolts toward the spring side. Orient the motor's 7 mm eccentric output shaft toward the tray so its axis sits 27 mm above the tray's inner floor. Do not assume the output shaft is concentric with the round gearbox.
5. Install two 6 mm bearing posts at Z=-24 and +24 mm using four 3 mm spacers and M4×12 screws. Their axes also sit 27 mm above the tray. The low-side channel and raised axis give the 2-inch tire room to rotate.
6. Assemble the 100 mm D-shaft, two collars, 6→6 coupling, Nub and tire **before fixing the front bearing in place**, so collars/hub can slide on from a free shaft end. Shaft spans Z=-55 to +45 mm. Keep motor/roller shaft ends separated by 1.5 mm inside the coupling. Clock the shaft flat to the Nub; the Nub bolt pattern is a 16 mm circle. Tighten the four 6-32×1-1/4 wheel screws into its tapped aluminum holes. Keep incompatible threadlockers away from the polycarbonate wheel hub, as the wheel manufacturer cautions. Use the collar standoffs toward the inner bearing rings, and the 2 mm spacer at the front. Do not preload the bearings axially with the collars.
7. Capture the spring eyes on two M4×16 screws, with 3 mm spacers, washers on both sides of each eye and locknuts. Nominal anchor Z=-72 mm. Check free articulation. Nominal eye spacing is about 67.4 mm; the illustrated 8° release increases it to about 74.9 mm. Spring preload is unknown until measured: the catalog's 8 kg maximum is not the force at this installed length. The holes permit coarse repositioning; preload is not yet tuned.
8. With power disconnected, confirm the tire can be swung clear without metal contact and the complete mount follows the old housing swivel. There is no modeled hands-free service catch or spring overextension stop. For service, support the tray and disconnect the spring anchor; the 8° slider is a clearance study, not a travel-limiting feature.

The catalog swap preserves the simple direct-drive arrangement, but a 192 mm stock tray is longer than a fitted custom carriage. Its larger size is the cost of avoiding fabricated metal with this particular parts family. No printer is required.

## Motor and spring sizing

The user estimates **5 lbf (22 N) rope pull**, without a scale. This is a working estimate, not a measured worst case. The selected motor is now the [12 V, 270:1 GM37, 18.5 rpm version](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm): supplier-rated 14 rpm, 13.8 kgf·cm (1.353 N·m), 0.48 A rated current and 1.6 A stall current. Its $15.58 price and published 37 × 26.5 mm gearbox, 35 × 33 mm motor and 6 × 21.5 mm shaft dimensions match the previous motor. The same-family 7 mm shaft offset and conservative encoder envelope are retained; actual wire exit remains a fit check. The linked family PDF could not be fetched; dimensions and ratings above come from the specific product listing. See [selection provenance](cad/motor_selection.json) and [calculated sizing](output/motor_sizing.json).

Using the tape-path radius as a conservative proxy for rope radius, required motor torque is approximately `F_newtons × (R_tape/R_outer) × 0.0254 / 0.90` N·m. The 90% mechanical transmission efficiency is an assumption; it does not establish tire grip. Estimated 5 lbf requires about **0.61 N·m**, giving **2.2× rated torque reserve**, versus 1.4× for the earlier 30 rpm motor. An explicitly chosen 2× allowance (10 lbf) requires about **1.23 N·m**, below the new 1.353 N·m rating but with little additional reserve. This checks motor torque only; it is not a 10 lbf rating for the spring, clamps, hinge or old mechanism. Startup peaks, weather changes, stall protection and temperature still need commissioning; no force scale is required to continue the prototype.

At the rated 14 motor rpm, the pulley turns about 5.5 rpm. **Twelve pulley turns take approximately 130 seconds**, before slip and speed variation; more turns take proportionally longer. This trades speed for torque without enlarging the mount. An exact turn count is not needed to place physical limit switches. Measure full-trip time during supervised commissioning to set the backup timeout, and tune overload detection on the installed mechanism rather than treating the 5 lbf estimate as a trip calibration.

The spring must supply enough normal force for the actual tread/paint/metal friction without making the old housing or hinges deflect. Required normal force is at least tangential force divided by the measured/estimated friction coefficient; grease on the lip can drastically change it. More spring force is not automatically better.

Correction to Rev F reasoning: for the **whole motor-and-roller carriage**, motor torque is internal. The external tangential force acts at the tire/pulley contact, not at the shaft center. Placing the hinge at roller-center height does not by itself eliminate direction-dependent spring moments. Rev G places the hinge nearer contact height, but makes no preload or bidirectional traction guarantee.

## End limits and motor protection

The separate stock limit station uses the 1207-0032-0001 plastic bracket, its included small screws and a 40 mm grid plate. The selected Omron SS-01GL2 has matching nominal 9.5 mm mounting-hole pitch and a 6.4 mm-wide body. The two M4 mounting slots on the bracket match 32 mm grid spacing. These purchased interfaces have a separate CAD fit check.

Install one station so actual window/linkage motion trips OPEN and the other trips CLOSE **before mechanical end load builds**. Their final positions, strike surfaces, frame fasteners and any stock trigger pieces must follow measured full-open/full-closed poses; those are not established by the static photos. Do not use pulley turn counts or motor encoder counts as the sole endpoint indication: this friction drive can slip.

The [existing control specification](../../controls/CONTROL_SPEC.md) retains independent normally-closed limit loops in the driver input commands. A triggered/open loop disables that direction while allowing reversal away. Its earlier recommendation for fabricated switch brackets is replaced by the stock station above. Limit switches carry logic current, not motor current.

The inexpensive hold-to-run circuit has **no jam timeout**. The DRV8871 board's current regulation is not a stall trip for this motor, and a 2 A fuse will not reliably protect a motor stalled at 1.6 A. The priced ESP32/INA219 hardware and the specification's local current-trip, maximum-runtime and fault state machine are needed for the described active protection. Firmware is not yet implemented, calibrated or tested. Unattended operation is not ready merely because these parts are purchased.

The [Home Assistant template](../../controls/home_assistant_automation.yaml) describes opening above 75°F and closing below 70°F, with dwell and lockout conditions. It still needs the local motor controller and correctly named entities. Google Home integration can be planned through Home Assistant once commissioning is complete. Controls belong in a separate enclosure with a flexible wire loop around the housing swivel.

## Reproducing and preserving this revision

Run from the repository root using FreeCAD's Python, then the renderer's Python with Pillow/numpy:

```sh
/Applications/FreeCAD.app/Contents/Resources/bin/python revisions/rev-g-catalog/cad/build_catalog.py
/Applications/FreeCAD.app/Contents/Resources/bin/python revisions/rev-g-catalog/cad/check_fastener_heads.py
/Applications/FreeCAD.app/Contents/Resources/bin/python revisions/rev-g-catalog/cad/verify_catalog.py
/Applications/FreeCAD.app/Contents/Resources/bin/python revisions/rev-g-catalog/cad/build_limit_fit.py
python3 revisions/rev-g-catalog/make_parts_list.py
/Users/sbuss/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 revisions/rev-g-catalog/build_review.py
```

Preserve GUI edits before regenerating. Original vendor solids remain unchanged in `cad/vendor/`; the generator applies rigid placements. Existing site envelopes remain distinguishable from purchased parts by their document group and DesignNote properties. Earlier revisions, including Rev F, remain available in Git.
