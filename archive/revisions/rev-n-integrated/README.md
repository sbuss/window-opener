# Rev N — integrated saddle and internal spring cradle

Rev N is a new mounting architecture. Two pipe clamps bolt directly to a structural roof/backbone beneath the old housing. Short internal ears carry two local 6 mm pivots. The motor and roller share a cradle suspended from those pivots. Two torsion springs act around the pivot axis, inside the enclosure. The motor, coupling and separately supported wheel remain because they already provide a direct drive with wheel loads carried by bearings.

Removed from M: all three long threaded eyes, the third housing clamp, long 3/8-inch hinge shaft, shaft collars, separate face/clamping hubs, exposed extension spring and external spring fasteners. The large clearance around those parts is no longer required. The casing tapers down toward the wheel and its side skins have no structural role. The fixed backbone forms the upper roof; it is part of the load path, not a lid that can be removed while the drive remains supported.

## Reasoning from the forces

The tire needs controlled normal force and a little compliance. It does not require the whole mechanism to hang from long eye bolts. The tire's contact load passes through its axle/bearings into the cradle, then through two short pivots to the backbone and two tube clamps. Both clamps are retained to resist axial rocking and distribute load on the old housing. Their spacing is 105 mm; the hinge stations are 108 mm apart. No third support is needed to anchor a spring because spring torque closes locally between the backbone and cradle.

The pivot is at X=18, Y=-47 mm in housing coordinates, much closer to the pulley contact line than M's X=57.175, Y=-50 mm. This shortens the moment arm of the normal force. Friction reverses its moment when the motor reverses, so preload must cover the worse direction. See output/load_screen.json for the actual calculation and sensitivity cases.

The target is 1.65 N·m combined spring preload, approximately 0.825 N·m per spring, with an assumed combined rate of 0.022 N·m/degree. Those are **requirements, not verified catalog spring properties**. The nominal screen assumes a 5 lbf pull, friction coefficient 0.4 and 1.2 kg moving mass. Lower friction, higher load or a different mass/CG can invalidate that preload. The 8° release produces only about 2 mm tire separation; actual pulley runout and manual access need checking.

A radial slide was considered but would add sliding friction, guides and dust-sensitive surfaces. A positive belt or gear drive would remove tire preload but needs a verified interface to the old pulley/shaft and changes the manual-release problem. A smaller tire would reduce the required center distance, but its shaft/hub and traction suitability would require a separate selection. None of those constraints is sacred; the internal torsion cradle is the simpler next prototype based on the current measurements.

## What the model proves—and what remains a concept

The geometry shows an integrated architecture with directly attached clamps and short internal pivots. Native/STEP consistency and nominal/release/site checks are reported in output/verification.json. Existing housing swivel and straight-screw kinematics are retained. Sampled clearances use photo-derived site geometry, not measured endpoints.

The torsion coils are packaging envelopes informed by a Lee Spring catalog family. **Spring legs, exact winding/free angle, preload adjustment, end restraint, loaded coil diameter and torque/life rating are not finalized.** Seat screws indicate intended reaction locations; the model is not a complete purchasable spring installation. The short pin and bush envelopes also need exact stock selection, running fit and axial retention details. Those omissions are tracked openly instead of treating smooth-looking geometry as manufacturing proof.

Five flat profile designs are exported for the backbone, ears, cradle, ribs and side skins. The wrapping cover is a formed-shape study only: its bend radii/development, seams, attachments and supplier process are not yet designed for ordering. Side-skin screw holes are layout reservations, not completed joints. The cutaway toggle hides the cover and structural roof for inspection; it is not a service/removal animation.

The same two clamp candidates remain stock parts rather than custom-cut jaws, but the connection and force path are new. CADDY454005 supply is unresolved and boss dimensions are still assumed. Replacing that clamp with an available equivalent is a purchasing/fit task, not a reason to restore the long support arms. Grip against rotation/sliding on the painted 27.375 mm tube remains a physical check.

The metal shell is a vented sun/debris shield. It is not dust-tight and does not protect bearings from ambient humidity. Motor ambient-temperature limits, bearing corrosion, heat soak, duty cycle and dust accumulation still require qualification. Controls and limits remain the earlier separate specification; this architecture does not commission them.

## Review files

- output/comparison.html — M versus N, synchronized rotation, cover/cutaway toggle, window motion and release.
- cad/transom_integrated_rev_n.FCStd and .step — native model and matching assembly export.
- cad/build_integrated.py — source geometry; previous revisions imported read-only.
- cad/verify_integrated.py — file integrity, flat-profile round trips and sampled interference checks.
- research/analyze_integrated.py — first-principles preload sensitivity and envelope comparison.
- PARTS_CHANGES.md — retained, removed and unresolved hardware with source links.
- cut-files/ — prototype flat profiles and concept wrap STEP; not an order package.

Rev M and all earlier models remain preserved in Git. This is an architecture milestone, not a released fabrication kit.

Nominal hardware envelope in housing coordinates: N 67.6 ×144.7 ×221 mm versus M 125.0 ×148.7 ×228 mm. That is approximately46% less width and49% less bounding-box volume, not a claim about material volume or moving clearance envelope.

The load screen also resolves reactions at both internal pivots and the torque the clamp pair must resist about the tube. The front pivot is 54 mm behind the pulley center rather than the first layout's 82 mm; its wider 108 mm support spacing reduces the overhung load. This check is force balance, not a bushing pressure, plate bending, joint slip or fatigue approval.
