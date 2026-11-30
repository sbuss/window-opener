# Rev C — mount-constrained installation study

This revision adds the missing surroundings: the broad operator carrier and its flanges, the existing roof-attachment bridge, nearby roof extrusion, capped tube and supports, pulley guide, screw, crank, cross-shaft, and screen/glazing plane. Their topology comes from the photos. Their dimensions are explicitly provisional.

The motorized module now sits on the **capped-tube side**. A saddle spans **both flanges of the operator carrier**, with proposed clamp shoes and pressure plates. This preserves the seized screws and avoids treating the rotating cross-shaft or glazing trim as an anchor. The saddle and clamp pressure must be evaluated against the actual carrier's thickness, condition and connection to the roof. The carrier's motion relative to the roof also needs confirmation: the drive must stay aligned with the pulley, while the whole assembly must clear the building through all movement.

The user's R4 image is a useful construction direction: exposed stock metal, separate bearing support, a spring-loaded moving module and minimal printing. This revision adopts the exposed-metal appearance and carrier-mounted layout. It does **not** claim to reproduce the R4 manufacturer geometry from a screenshot. The imported Rev B drive is a retained packaging model while the mounting interface is resolved; stock-channel substitutions require a separate hole-pattern and bearing-support check.

## Open the review

- [Interactive site model](output/site_review.html): carrier, wider roof frame, linkage reserve and proposed mount can be toggled independently; orbit, orthographic views, part notes and an illustrative roller-release slider.
- [FreeCAD assembly](cad/transom_site_rev_c.FCStd) and [STEP assembly](cad/transom_site_rev_c.step).
- [Existing site envelopes alone](cad/existing_site_envelopes.step).
- [Overview](output/site_overview.png), [end/side views](output/site_views.png), and [field measurements](MEASUREMENTS.md).
- [CAD checks](output/verification.json).

The CAD contains solid geometry for the structure, not merely a background picture. `SiteDimensions` stores assumed values; edit [site_parameters.json](cad/site_parameters.json) and regenerate to change them. FreeCAD properties are a source snapshot, not a live constrained assembly. The native file is not an Assembly-workbench kinematic model.

## What the checks establish

Native solids are validated; exported STEP files are reopened. New hardware is checked against the modeled existing structure and an assumed screw/crank movement reservation at nominal and 8-degree roller-release positions. The moving drive is also checked against the new saddle. The clamp/saddle/spine load-path surfaces are checked for contact without solid overlap. The intentional tire compression against the pulley is classified separately.

The approximately -68° to +48° crank range and 10 mm clearance expansion are **design assumptions**, not measured closed/open limits. The reservation bounds that assumed range; it is not a solved model of the original screw mechanism. Roof/carrier movement, spring deformation and the actual window linkage are not kinematically verified. The release illustration does not animate the spring.

## Construction status and cost

This is a mounting study, not a drill template or load-rated assembly. The clamp bodies and saddle are nominal stock/formed-metal envelopes. Corner cleats, jaw/leg joints, thread engagement, clamp screw preload, anti-slip capacity, flange bending and a secondary retention point need final detail after measuring. Contact between solids establishes a proposed path for load, not joint strength. Existing supports and roof extrusion are simplified envelopes. Small nip/coupling guards, cable routing and final limit brackets remain to be fitted after the structure is measured.

The drive retains the Rev A motor, rubber-ring roller, independent shaft bearings and direction-specific physical limits. Rev B's cosmetic cover is omitted. The printed roller remains the only required printed drive component in this study. The previous compact-module size comparison cannot be used as an installed size claim: the new mount must span the real carrier.

Do not treat earlier BOM totals as a price for this new mounting interface. The [mounting procurement notes](PARTS_DELTA.md) identify what changes and what cannot yet be ordered confidently. Rev A controls and Home Assistant notes remain concept references, without implemented motor-controller firmware or a validated unattended installation.

## Regenerate

Run FreeCAD's bundled Python on `cad/build_site.py`, then the bundled general Python on `build_review.py`. The generator reads the committed Rev B native model. Use `cad/open_in_freecad.FCMacro` for grouped/color presentation in the GUI. Preserve any hand edits before regenerating, because generated native and export files are overwritten.
