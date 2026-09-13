# Rev H — smaller mount on split pipe clamps

This follows the request to remove the large structure attached to the old housing. The **96 × 48 × 48 mm fixed U-channel, its two wrapping bands, two leaf hinges and hinge spacer stacks are removed**. Two small split pipe rings carry threaded pivot eyes; a third ring holds the tension spring. The lower motor tray, two roller bearings, wheel, motor and the real housing swivel remain.

**Status: packaging study, not a replacement shopping release.** Stock parts are the design constraint; no custom metal profiles, machining, cutting or drilling are proposed. The pivot clamps and shaft-retaining collars use original supplier STEP geometry. The pipe rings, threaded eyes and spring-anchor hardware are dimensioned candidate envelopes. In particular, the clamp's mounting-boss depth/outline and the running-fit tolerances and spring-anchor stack are not yet verified against purchased parts. Amber identifies those new candidate parts in the review; it is not a specified finish.

- [FreeCAD model](cad/transom_clamp_rev_h.FCStd)
- [STEP model](cad/transom_clamp_rev_h.step)
- [Interactive comparison model](output/motion_review.html)
- [Before and after](output/comparison.png)
- [Parts changes and fit limits](PARTS_CHANGES.md)
- [Geometry report](output/verification.json)
- [Preserved Rev G catalog model](../rev-g-catalog/output/motion_review.html)

## How the smaller connection works

The two rod-end eyes are the fixed half of the hinge. Two stock 3/8-inch clamping mounts on the moving plates grip one uncut 3-inch shaft that passes through those eyes, parallel to the pulley shaft. Two stock clamping collars retain it. The front eye has approximately 0.6 mm side clearance; the rear eye is free to float along the shaft. Each split ring can slide and turn on the old tube for initial alignment, then is tightened; the threaded eyes are positioned and locked. Exact jam nuts, available female thread depth and shaft-to-eye running fit still need confirmation. This offers adjustment without fabricating metal.

The rings attach only to the moving operator tube. They do not bridge either of the old pivot joints. The complete assembly continues to follow housing swivel A while the motor tray independently swings against the pulley.

Keeping a little distance between the pipe and spring pivot is useful. A pivot placed against the pipe would give the tire's tangential force more opportunity to change contact pressure when drive direction reverses. This study removes the box around that space, using short steel connections. It does not claim that direction-dependent contact force is eliminated.

The 192 mm motor tray is retained. This revision targets the upper mounting bulk; it does not claim a shorter motor or smaller tire. The 5 lbf pull remains an estimate and the 18.5 rpm gearmotor remains selected.

## Remaining fit work

The CADDY 454005 published diameter range includes the approximately 27.375 mm housing. Its 3/8-inch mounting nut is a useful catalog interface. However, the 35 mm nut-face distance used here is an assumption, so the calculated rod thread engagement is also provisional. Confirm the actual body, opening/closing hardware and usable female thread before ordering the complete revised mount. Do not shorten rod ends to rescue a mismatch; choose another stock length or adjust the layout.

The trial spring remains 48–80 mm eye spacing. The CAD shows the approximate spring path and anchor envelope, not a selected preload or finished capture stack. Ring torsional grip, old tube strength, pin bearing/wear, spring pressure, traction, end limits, jam-protection firmware and commissioning remain unresolved.

## Validation of this saved study

All 102 native component shapes and the STEP export reopen as valid. The 249 exported solids match native solids, with maximum centroid change below 0.000009 mm. Seventeen hole probes, 18 M4 heads, nine carriage-release samples and 90 combined housing/release poses have no checked unintended interference. Only the intended tire compression overlaps the pulley. Spring eye spacing is 64.37–75.49 mm over the sampled release range. These checks use the modeled candidate envelopes and estimated site; they do not establish real clamp fit or a load rating. FreeCAD GUI review was unavailable while the Mac was locked; CAD-generated renders were inspected.

## Reproduce

Run `cad/build_clamp.py` with FreeCAD Python, followed by `cad/check_fastener_heads.py` and `cad/verify_clamp.py`. Run `build_review.py` and `build_comparison.py` with the bundled Python that has numpy and Pillow. Rev G vendor files are read in place and preserved; the additional pivot-mount and retaining-collar STEP files is archived in this revision. Source changes, native model, STEP, review and reports are committed together.
