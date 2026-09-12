# Rev E — offset belt drive and braced mount

The motor is moved beside the housing, with a short toothed belt transferring torque to the friction roller on a parallel shaft. Its center is 51.5 mm from the housing centerline instead of 85.8 mm. The motor also extends 29 mm farther toward the tube cap because a separately supported input shaft carries the belt load. This is a packaging and motion study, not a fabrication release.

[Interactive CAD review](output/motion_review.html) · [Before / after](output/offset_comparison.png) · [Native FreeCAD](cad/transom_offset_rev_e.FCStd) · [STEP](cad/transom_offset_rev_e.step) · [Parts changes](PARTS_CHANGES.md)

## Two related improvements

The two long bent supports were a reasonable concern. In a simplified calculation, a 67 mm long aluminum strap with a 12 × 3 mm section bends about 0.81 mm under a 15 N sideways tip load. This assumes half of a hypothetical 30 N total load on each strap. The actual overhung mount will not share load equally. This calculation screens the weak direction of one strap; it is not a measured displacement or a simulation of the assembled mechanism. See [calculation and tradeoffs](DESIGN_CHECKS.md).

Rev E uses two triangular webs at each housing clamp and a 19.05 mm square tube along the housing. A braced front flange connects to the roller's existing spring spine. These webs carry load in their plane; the closed rail resists bending and twist. Detailed bolted or welded joints, tube crush sleeves, clamp preload and allowable load remain unresolved. No numerical stiffness or strength rating is claimed for the new assembly.

The offset transmission uses two equal 20-tooth HTD 3M pulleys with a 150 mm pitch-length belt, giving 45 mm shaft spacing and a 1:1 ratio. The motor connects through the retained flexible 6-to-8 mm coupling to an 8 mm shaft in two additional 608 bearings. The belt therefore loads the supported shaft instead of the unverified motor output bearing. Both pulley axes and the motor ride on the same spring cradle, so release does not change belt center distance. Moving the motor alone onto the housing while leaving the roller on its spring arm would change belt length during release.

This puts the motor closer to the housing, but does **not** reduce the lowest point of the assembly: the roller and spring floor still set that dimension. It adds a belt, two pulleys, a shaft, bearings and fabricated plates. It is not yet proven cheaper than the direct drive.

## Alternatives considered

| Transfer | Fit to this mechanism | Tradeoff |
|---|---|---|
| Short toothed belt, modeled here | Separates parallel axes while retaining speed ratio and reversible operation | Added shaft supports, belt tension adjustment and guard |
| Spur gears, with idler if needed | Also separates parallel shafts | Tooth-center accuracy and a stiff enclosed gear carrier; idler adds parts |
| Right-angle gearbox | Appropriate if the motor shaft must turn through 90 degrees | Changes axis direction; does not by itself provide the desired parallel offset |

## Motion and limitations

The user's identified pivots remain A (short tube-side housing pin) and C (long output shaft). B is the screw-to-crank pin. Housing, pulley, new mount and drive swivel together about A; the screw remains straight and coaxial. No mount is attached across the moving joint. Dimensions and the -68° to +48° crank range still come from the earlier assumed site model, not measured endpoints.

The browser and FreeCAD macro now include 0–8° roller release. Both timing pulleys move together. The undeformed compression-spring coil is hidden during release rather than displayed as an accurate deformed spring. Pulley spin is omitted. The model does not claim real window endpoint limits or continuous collision proof.

The CAD generator checks 1,001 analytic axis-closure samples, 30 housing poses, five release positions against the housing/mount, and 60 combined housing/release positions against the fixed carrier, roof, output shaft and A stubs. New transmission components are checked for unintended overlap. The native model and STEP are reopened independently; the native pose callback is exercised for shaft alignment and constant belt spacing. Results are in [verification.json](output/verification.json).

Before fabrication: measure the housing and actual open/closed poses; measure rope pull or pulley torque; confirm the old tube and pivots can take the extra clamp/load; select belt width and torque rating; obtain actual pulley hub/flange drawings; detail belt tension adjustment, bearing retainers, shaft locking and all metal joints; fit guards and the physical limit switches. A six-millimeter belt width is a dimensional candidate only. Neither belt slip nor motor timing substitutes for end limits or a jam cutoff. Earlier electrical/control requirements remain in effect.

The native file is generated with FreeCAD 1.1.3. Use [pose_in_freecad.FCMacro](cad/pose_in_freecad.FCMacro) for colors and motion controls. Prior FreeCAD GUI inspection encountered a macOS accessibility crash; this revision is verified through the native Python API and browser, not a stable GUI session.

## Reproduce

Run with FreeCAD's Python:

```text
/Applications/FreeCAD.app/Contents/Resources/bin/python revisions/rev-e-offset/cad/build_motion.py
/Applications/FreeCAD.app/Contents/Resources/bin/python revisions/rev-e-offset/cad/verify_native.py
```

Then run `revisions/rev-e-offset/build_review.py` with Python containing NumPy and Pillow. Source data reused from Rev B/C/D is preserved in the repository. All prior native models and tags remain intact.
