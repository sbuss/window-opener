# Model milestones

## Rev A prototype — 2026-09-12

Git tag: `rev-a-prototype`

Initial photo-based friction-drive design: spring-loaded aluminum arm, silicone-tired roller, reversible 12 V motor, direction-specific limit-switch circuit, linked bill of materials and Home Assistant automation template.

Saved deliverables include the native FreeCAD model with colors and component groups, STEP assembly and individual solids, roller STL, plate DXF/SVG drawings, source dimensions/generators, wiring and build guide.

Verified: 48 valid native component shapes; STEP files reopen as valid solids; roller STL is a closed solid; BOM arithmetic and YAML parsing pass. The assembly was inspected in FreeCAD and the offline viewer.

Not yet verified: physical fit, mounting structure, rope-pull force, spring preload, actual limit positions, thermal/obstruction behavior and hardware control operation. Motor-controller firmware is not implemented. This milestone preserves a working CAD prototype, not a fabrication-approved or installed mechanism.

To recover a separate copy without overwriting current work:

```sh
git archive --format=zip --output=/tmp/transom-rev-a-snapshot.zip rev-a-prototype
```

## Rev B enclosure exploration — 2026-09-12

Commit: `3a8f369`, on the history leading to `codex/site-constrained-rev-c`.

Preserves the compact 608-bearing module and rounded enclosure study before the user chose exposed metal and emphasized the surrounding structure. Valid isolated geometry and nominal/service module clearances; no building fit validation. Superseded as an installation proposal, retained under `revisions/rev-b/`.

## Rev C site-constrained mounting study — 2026-09-12

Git tag: `rev-c-site-study`; branch: `codex/site-constrained-rev-c`.

Adds photo-derived carrier web/flanges, roof-attachment bridge and neighboring frame, tube supports, pulley guide, cross-shaft, screw/crank and an assumed movement reservation. Reorients the exposed compact drive toward the capped tube and adds two carrier clamp shoes, legs and a lower saddle angle. The old mounting spine was shortened after it collided with the new crank reservation. R4 screenshot is a construction reference, not a source of manufacturer dimensions.

Verified: 78 valid native component shapes; saved native file reopened; seven STEP exports reopen as valid solids. No unclassified overlap with the estimated site or linkage reservation at 0° and 8° roller-release positions. Moving-to-new-mount checks pass; ten modeled load-path interfaces touch without volume overlap. Review images rendered from CAD meshes with depth testing; review script syntax and local links checked.

Unresolved: all site dimensions, carrier motion relative to roof, actual linkage travel, mounting condition/capacity, clamp force and anti-slip capacity, final bolted joint detail, local guards, limit placement and physical torque/thermal commissioning. The native assembly is a packaging model, not a solved mechanism or fabrication release. FreeCAD GUI inspection for this revision was unavailable while the Mac was locked; a presentation macro is included. Geometry and checks are in `revisions/rev-c-site/`.

## Rev D housing-pivot correction — 2026-09-12

Git tag: `rev-d-pivot-correction`; branch: `codex/pivot-kinematics-rev-d`.

User-identified pivots resolve the joint topology: short capped-tube-side pin A supports the swiveling housing/pulley; long output shaft C carries the crank; screw-to-crank pin B connects a straight sliding screw. Corrects Rev C's angled screw meeting a fixed housing and supersedes its fixed-carrier motor mount. Drive and a proposed pair of housing clamps now follow the housing swivel. Exact coordinates, offsets and endpoint angles remain unmeasured.

Saved: 70 native component shapes, nominal STEP and adapter/clamp STEP exports, analytic pose solver, browser motion review, FreeCAD motion-control macro, CAD overview and three-pose pivot diagram. Rejected Rev C geometry appears only as an optional comparison in the browser and is excluded from the new native/STEP assembly.

Verified: 1,001 axis-closure samples, 30 sampled CAD poses without modeled site/drive-to-linkage collisions, retained roller alignment; native file reopens and matches physical STEP volume. FreeCAD slider callback tested in memory at four poses against actual tube/screw cylinder axes. Browser side views, angle slider, animate/pause and labels inspected. FreeCAD GUI encountered a macOS accessibility cleanup crash; the saved file survived and was independently verified. A stable GUI dialog session remains unverified.

Unresolved: actual dimensions and travel, internal screw/gear geometry, continuous/intermediate clearance, spring release combined with swivel, tube-clamp suitability/grip, detailed bolted joints, added pivot load, guards and physical commissioning. Earlier BOM totals do not price the changed mounting arrangement.
