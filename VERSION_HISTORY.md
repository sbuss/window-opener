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
