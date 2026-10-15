# Model milestones

## Rev Q4 compact drivetrain / lighter enclosure — 2026-10-14

Branch: `codex/compact-drivetrain-q4`; milestone tag: `rev-q4-compact-drivetrain`. Q3 remains at `rev-q3-compact-rear-spring`, with a byte-identical native and mesh snapshot in `revisions/rev-q-machined/reference/`. Git was clean before regeneration; native GUI/recovery files were not deleted.

The motor, coupling and motor mounting pedestals move14.5mm toward the wheel. A purchased80mm shaft replaces100mm. The retained25mm flexible coupling's wheel-side hub provides rear axial location through the existing2mm spacer; the rear clamping collar and its included screw are removed. Rotating the front bearing block180° about vertical exposes its inner ring directly to the remaining front collar, permitting the spacer relocation. Both radial wheel bearings retain48mm spacing. The modeled shaft insertions stay12.5/11mm, shaft-end gap1.5mm, and front collar has2.5mm shaft-tip reserve. This geometry does not establish axial grip or torque capacity.

The rear pivot/spring station moves forward14.5mm; the two housing clamps stay in place to avoid the original swivel bosses. Bridge socket relief and an R2 moving-ear relief clear the rear clamp bolt. Nominal body length230→215.5mm and width77→71mm; floor and side walls8→5mm, with8mm nominal end walls. Mounting supports, bushing lands and local load paths remain. Cover apertures, screw locations, withdrawal openings and all matching exports follow the new geometry. Motor screws change from M4×20 to M4×18; bearing screws retain4mm nominal engagement. Custom finished aluminum1.267→0.868kg:398.7g /31.5% less. Smaller stock envelope and finished volume are not a supplier quote. Verified shaft/collar subset saving is$4.99 before tax/freight; screw-pack difference and CNC cost remain excluded.

Saved native FreeCAD, matching assembly STEP, six single-part STEP files, machining manifest/review ZIP,62-row linked BOM/CSV, selection evidence, source parameters/generators and synchronized Q3/Q4 comparison. Native Q4 SHA256: `73dc5547af520a4f023b3f56154b7c57c2b5973f4e1a00ceeb6e9591b88242fb`.

Validation:105 native components /762 assembly STEP solids,2,881 changed-interface checks, nine release/spring poses,27 combined site poses and1,001 linkage samples pass. Six drivetrain mounting seats, two schematic clamp faces, four pivot lands and sidewall continuity probes pass. New checks confirm three bearing-inner-ring contact interfaces, coupling insertions/end gap and floor thickness. A conditional150N floor-strip screen gives27.45MPa /0.049mm under its stated assumptions; it is not FEA or a mechanism load rating. The shaft-strength screen is also conditional and does not qualify its unknown alloy, fatigue or combined load. Six part STEP round trips, pilot stock, bench cover lift, pin withdrawal, repository export integrity, BOM/archive/mesh consistency pass. Both shipped viewer spring transforms are tested at nine release angles; this caught and fixed a legacy station-ID mismatch. Browser assembled, cutaway, housing-only and motion views inspected.

Remaining physical/release gates: stock clamp selection/dimensions/grip, site geometry/travel and estimated5lbf effort; coupling torque/slip and new axial-stop grip/endplay; pivot retention, bushing fits, spring calibration, thin-wall/ear strength and fatigue, CNC supplier tooling/tolerance/workholding approval, cable-gland/nut/wire/tool access, heat/dust/humidity and protected controls. No manufacturing release, supplier upload, purchase or remote push.

## Rev Q3 shorter housing / forward rear spring — 2026-10-14

Branch: `codex/compact-rear-spring-q3`; milestone tag: `rev-q3-compact-rear-spring`. Q2 remains at `rev-q2-sidewall-pivots`; its byte-identical native file and mesh are also retained in `revisions/rev-q-machined/reference/`. The working tree was clean before regeneration.

Moves the rear spring eye plane 25.175 mm toward the wheel, using the same stock anchor layout as the front station. Both fixed pins are now M4×30 with 11 mm spacers; both moving pins are M4×20 with 5 mm spacers. Removes the former M4×25 and 6 mm spacer from the BOM. A shallow bridge relief clears the relocated upper washers. The rear body and cover move forward 12 mm: nominal housing length 242→230 mm, with width/height, pivot stations and drivetrain mounts unchanged. The rear wall keeps its nominal 8 mm thickness, gland opening and pin-withdrawal access. Custom aluminum mass falls 62.6 g to approximately 1.267 kg. This does not establish a machining-price saving or structural rating.

Regenerated native FreeCAD, assembly STEP, all six part STEP files, manufacturing manifest/review ZIP, 62-row linked BOM, documents, mesh and synchronized Q2/Q3 comparison. Native Q3 SHA256: `f686c68624b42d858dbb75fcf719abcbc80c67e46c8560e7a8b5333c673d4718`.

Validation: 106 valid native components / 764 matching assembly STEP solids; 1,918 changed-interface checks; nine release/spring poses, 27 combined site poses and 1,001 linkage samples pass. The rear spring envelope has at least 4.54 mm nominal motor clearance across the sampled release poses. Six drivetrain seats, two schematic clamp faces, four pivot lands and sidewall material-continuity checks pass. Six part STEP round trips, pilot-stock volume, sampled bench cover lifting/pivot withdrawal, root export integrity, linked BOM/archive and embedded mesh checks pass. Comparison, cutaway, housing-only and motion controls inspected in the browser. These are digital checks, not measured tolerances or a physical load test.

Physical/release inputs remain unresolved: stock clamp replacement/dimensions/grip, site dimensions/travel, estimated 5 lbf operating effort, short pivot retention, bushing fits, spring curve/preload, local ear/sidewall strength and fatigue, supplier machining acceptance, actual cable-gland/nut/wire/tool access, environmental behavior and protected controls. No supplier upload, purchase, manufacturing release or remote push.

## Rev Q2 integral side-wall pivots — 2026-10-14

Branch: `codex/sidewall-pivots-q2`; milestone tag: `rev-q2-sidewall-pivots`. Preserves Q1 at `rev-q1-softened-edges`; the working tree was clean before regeneration. A byte-identical Q1 native file and physical mesh snapshot are also retained in `revisions/rev-q-machined/reference/` for direct comparison.

Both broad internal moving uprights are removed. Short pivot/stop ears attach to the right side wall through radiused roots; separate low left-side tabs retain the spring-anchor adjustment slots, now with closed upper ends. The wall provides the load path to the floor. Pivot axis, fixed bridge, spring endpoint positions, bushings, motor and bearing mounts and purchased-part quantities remain unchanged. Q1's exterior edge radii are retained. Body mass drops54.5g (1086.0→1031.5g); total custom aluminum is1.329kg. No stiffness, fatigue, CNC-cost reduction or load rating is inferred from the mass reduction.

Regenerated native FreeCAD, assembly STEP and six part STEP files, manufacturing manifest/review ZIP, BOM/documents, meshes and synchronized Q1/Q2 viewer. The viewer adds a Housing only control and starts in virtual section. Both versions' virtual cuts remove the near-wall skin while keeping their real spring tabs visible. This display operation does not modify either native model. Native Q2 SHA256: `801d5f53a84b8a3ea1005f0142dae6000614ddbdca39abe4e92f430637175e64`.

Validation:105 valid components,763 assembly STEP solids,1,129 changed-interface checks, nine release/spring poses,27 combined site poses and1,001 straight-linkage samples pass. Six motor/bearing seats, two schematic clamp faces and four pivot lands remain supported. Added material-continuity probes verify each pivot-to-wall, wall-to-floor and spring-tab-to-floor path, plus removal of the central web. All six part exports return valid single solids; export matching, pilot-stock volume, bench cover lift, pivot withdrawal, root export integrity, linked BOM/archive and embedded mesh checks pass. Browser cutaway, housing-only and motion controls inspected. Digital continuity is not a structural calculation or physical test.

Unresolved physical inputs and release gates remain: stock clamp replacement/dimensions/grip, old housing/site measurements and travel, estimated5lbf operating effort, pivot retention, bushing fits, spring curve/preload, local side-wall and ear bending/fatigue, supplier cutter reach/workholding/finishing acceptance, cable/tool access, environmental performance and protected controls. No purchase, supplier upload, manufacturing release or remote push.

## Rev Q1 softened exterior edges — 2026-10-14

Branch: `codex/softened-edges-q1`; milestone tag: `rev-q1-softened-edges`. Prior Q is preserved at `rev-q-machined-study`; the working tree was clean before regeneration. Adds R2 mm to the moving body's outside bottom perimeter, R0.5 mm to the cover's exposed upper perimeter, and R1 mm to the fixed bridge slab's upper/lower perimeter. Internal wall-to-floor junctions, cover underside and mounting seats remain flat. Purchased parts and quantities are unchanged. Custom-part mass is now1.384kg.

Native FreeCAD, assembly STEP, all six individual STEP variants, meshes, machining manifest/review ZIP, documents, comparison viewer and screenshots are regenerated together. Verification passes for105 native components,763 assembly STEP solids,1,129 interface checks, nine release poses,27 combined site poses,1,001 linkage samples, six drivetrain seats, two clamp seats and four continuous pivot lands. Individual STEP round trips, bench service paths, root export integrity and delivery consistency pass. Browser comparison and cutaway inspected. Native SHA256: `a23ee38a0fb1a76d14e03ea9593a9b92d4979034faa6e2232dff64cf958a7c22`.

Validation remains digital only. Q's unresolved clamp dimensions/availability/grip, pivot retention, CNC supplier preflight, actual fit/load/travel, spring calibration, cable/tool access, environmental performance and protected controls remain open. No manufacturing release, supplier upload, purchase or remote push.

## Rev Q machined housing comparison — 2026-10-14

Branch: `codex/machined-housing-q`; milestone tag: `rev-q-machined-study`. Preserves the corrected Rev P3 native model and every earlier milestone. The user's deferred machining comparison is implemented as a separate study under `revisions/rev-q-machined/`.

One 6061 moving tub integrates the floor, walls, motor/bearing pedestals and pivot webs. A separate machined fixed bridge retains two stock pipe-clamp interfaces; a stepped four-screw service cover completes the enclosure. Stock motor clamp, bearing blocks, shaft, coupling and wheel remain. Eleven installed flat custom pieces become three machined parts; net assembly reduction is14 screws,18 nuts,eight washers and six loose spacers. Calculated custom-part mass rises from0.514 to1.386kg. The custom-part envelope changes67.6×92×248 to77×89.4×242mm: wider, slightly shallower/shorter. No delivered-cost saving is claimed; no CNC quote was obtained.

Saved:105-component native FreeCAD model and matching763-solid assembly STEP; three individual single-solid machining STEP files with7.8mm pivot pilots, three finished-bore references, machining/material/tapping manifest and review ZIP, source parameters/generators,64-row linked BOM/CSV/browser table, manufacturing/service/load notes, synchronized P3/Q viewer with virtual section, screenshots and verification reports. The native/finished references retain8mm nominal pivot bores requiring8H7 finishing for the selected bushings. The bridge provides22mm clamp-bolt recesses around a conservative17×7mm head envelope. The rear pin-access relief stops before the moving bushing land; all four lands are explicitly checked for continuous surrounding metal.

Verified:1,129 changed-interface pairs, nine release poses including spring envelopes,27 combined site/release poses and1,001 straight-screw axis samples. No checked unintended interference. Six drivetrain feet and both schematic clamp faces seat on the new supports; all four pivot lands retain support. Bench cover lifting after detachment and pivot withdrawal pass sampled paths. Native/STEP centroid error0.00001529mm, aggregate relative volume error3.16e-07, maximum individual relative volume error4.4e-06. All six part STEP files return valid single solids; manufacturing-pilot volume differences match the intended stock. Source/browser syntax, embedded meshes,64 linked BOM rows, archive contents and prior-model preservation pass delivery checks. Root export-integrity verifier also passes. Browser comparison, virtual section, surrounding structure and shared motion controls were inspected.

Unresolved: replace discontinued stock housing clamp and establish its mounting connection; inherited pivot-thread/nyloc retention; supplier CNC preflight/tool reach/workholding and tolerance acceptance; actual bushing fits, cover fastener finish and gland/cable/tool access; housing strength/grip, site measurements/travel, estimated5lbf load, true mass/CG, spring force curve, traction, thermal/humidity/dust performance and end-limit/jam/runtime control implementation. Q bearing screws now have4mm nominal engagement rather than P3's marginal bottoming reserve. Conditional spring target is21.18N each; this is a calculation using inherited assumptions, not calibrated hardware. This completes a comparison study, not a fabrication release or physical proof. No vendor upload/order, remote repository or push.

## Rev P3 supplier-interface audit — 2026-10-14

Branch: `codex/catalog-interface-audit`; milestone tag: `rev-p3-supplier-audit`. Preserves P2 and every earlier model milestone. Archives supplier-page evidence, motor/driver/enclosure drawings and a75-row evidence ledger. Successful retrieval is explicitly distinguished from dimensional proof; blocked distributor refreshes and selector-only links remain identified. This is an audit/correction milestone, **not completion of the fabrication design**.

The E-S motor manufacturer drawing was recovered through the browser. Corrected the modeled front boss from2 to6mm projection and shaft D-flat from9.5 to12mm; confirmed7mm eccentricity,26.5mm gearbox,47mm rear envelope and21.5±0.5mm output projection. Updated source, native, assembly STEP, mesh and viewers together. Existing flat DXF contours and purchased SKUs/quantities remain unchanged. Repaired F25/F35 links, corrected Hammond assembled height to61mm, recorded unavailable supply/prototype-board stock and the16AWG fuse-lead versus26–20AWG terminal mismatch. The cutting ZIP and review documents now explicitly hold full fabrication.

Verification:159 valid native shapes,817 STEP solids;8,967 nominal changed-part interference checks; nine release and45 site poses; nine DXF/STEP round trips. Separate corrected-boss test against every modeled component passes, with3mm coupling gap; shaft profile matches the drawing-based construction. Six drivetrain-foot seating checks and root export checks pass. Delivery verification checks embedded mesh, archive hashes, quantities, unchanged flat contours and preserved Rev O/I/N. Native P3 SHA256: `e42d1260f7235c0a838b2009cd3e2ab19b78f5dee59620e74336fc9a88fea416`.

Open design issues: replace discontinued CADDY clamp with a purchasable stock fitting and adapt its bracket/bolt connection; pivot6mm thread has zero protrusion beyond1mm washer plus5mm nyloc; bearing bolts have negligible reserve to the modeled full-thread span; PCB mounting height/layout and endpoint brackets remain incomplete. Manual2A driver regulation/fuse cannot provide a latched cutoff for the1.6A-stall motor; protected current/time control is not implemented. Physical grip, tire tracking/traction, spring force, measured load/travel, temperature and cable motion remain unproven. User preference is stock pipe clamps, with SendCutSend CNC6061 adapters permitted as a fallback; no custom clamp or CNC part has been selected/quoted. No supplier contact, upload, purchase or remote push occurred.

## Rev P2 housing-clamp connectivity representation — 2026-10-14

Branch: `codex/housing-clamp-connectivity`; milestone tag: `rev-p2-clamp-envelope`. Preserves the prior P1 milestone. The user identified another disconnected connection: the simplified housing-clamp band was1.312675mm away from its mounting-boss envelope at both stations. The fixed19mm root had not followed the band radius. The stock product has a factory-welded cap nut, confirmed in the nVent454005 product page; the model had omitted that attachment. P2 derives the boss root from the band radius and connects the schematic closure lugs with webs. The assembly envelope is one connected solid per clamp, but is explicitly NOT supplier CAD, a weld fabrication drawing or verified purchased-part geometry.

Native/STEP, mesh, review render, viewer labels and procurement/assembly notes are updated together. No purchased SKU/quantity or DXF contour changes. The new connectivity check covers both assembled clamp envelopes, band/liner contact and mounting-face seating on the backbone (~75.398mm² nominal contact each). It checks connections inside a named component, which prior pairwise collision checks omitted. Validation passed:159 native shapes /817 matching STEP solids,8,967 nominal interference pairs, nine release and45 site poses,22,824 spring-adjustment checks, all nine DXF round trips, root export checks and inventory/cut-file preservation. No unclassified collisions in that scope. The old motor-clamp seating correction remains intact.

This is a representation correction, not completion of the housing-mount design. Unresolved physical/manufacturer dimensions include the assumed35mm seating offset, nut/boss shape, usable thread depth, hinge/closure geometry and grip/load capacity. Confirm a dimensioned actual stock clamp before committing the dependent plate geometry. Other physical load, traction, spring calibration, endpoint mounting and controls commissioning requirements remain. Manufacturing release and physical validation remain false. No custom welding, supplier upload/order or remote push is requested or performed.

## Rev P1 motor-clamp seating correction — 2026-10-14

Branch: `codex/motor-mount-contact`; milestone tag: `rev-p1-motor-mount-contact`. Previous Rev P remains at `rev-p-value-prototype`. Corrects an inherited 180° inversion of the stock37mm motor clamp. Its mounting feet now point down and seat on both10mm spacers. Uses exact supplier STEP bore datums; motor and output shaft remain in place. No new purchased parts, quantity changes or cutting contours. Updated native FreeCAD, assembly STEP, tessellation, viewers, CAD render and assembly/BOM orientation notes together.

The old collision-only checks did not establish support continuity. A new saved-CAD check measures six drivetrain support contacts, full annular seating area (~15.708mm² each), motor bore and M4 mounting-hole alignment, and nominal screw engagement (4.825mm motor /5.825mm bearings). It explicitly rejects the former inverted clamp, whose nearest spacer-to-clamp gaps were about5.795mm. Geometric contact is not a bolt-preload, torque capacity or stiffness rating.

Validation passed:159 native shapes /823 matching STEP solids and nine DXF round trips;8,967 expanded interference pairs; nine release and45 combined site poses;22,824 spring-adjustment pair checks; repository export checks and delivery consistency checks. No unclassified interference in that checked scope. Browser cutaway visually inspected. Prior milestone and historical Rev I/O geometry are retained. Physical load, clamp fit/grip, spring calibration, tolerance, endpoint mounts and controls commissioning remain unresolved; manufacturing release and physical validation remain false. No supplier order, upload or remote push.

## Rev P implemented value engineering — 2026-10-14

Branch: `codex/value-engineering-p`; milestone tag: `rev-p-value-prototype`. Preserves Rev O unchanged. Replaces torsion springs/mandrel sleeves with two catalog extension springs beside the drivetrain, changes fixed ears and moving ribs, shortens the pivot shoulders40→20mm and simplifies their spacer stacks. Retains the bushings, two support stations, actual drive and flat enclosure. The hardware-store hinge and unquoted bent tray from study P were deliberately rejected after integration review. Smaller PCB mounting kits replace the bulk assortment; their installation remains a dry-fit step in the separate controller box.

Saved: native FreeCAD, matching assembly STEP, nine DXF/flat STEP profiles, fabrication ZIP/material manifest/drawings,75-row linked BOM, assembly/calibration instructions, source generators, comparison render and synchronized O/P viewers. Only P02/P04 cutting contours differ from O. Seven fewer modeled components:159 versus166; outer shell retained. Priced purchase substitutions subtotal$39.90 lower, before unquoted shoulder-screw/fastener-pack/cutting/freight/tax differences; no net delivered saving claimed.

Verified:159 valid native components /823 matching STEP solids;8,939 changed-part checks; nine release samples;45 combined site/release poses;1,001 axis-closure samples; nine DXF closed-contour/STEP round trips. Separate adjustment screen:12 poses,24 conservative spring envelopes and22,824 pair checks, no interference. Spring lengths48–66.683mm within catalog48–80mm; nominal stop contact8.8203°. BOM inventory,75 linked rows, five browser scripts,30 local links, embedded-viewer/model agreement, archive hashes and unchanged O native SHA checked. Root CAD export validation passes. Browser nominal cutaway and48° window /8° release with surroundings inspected without console errors.

Digital revision complete; **physical validation/manufacturing release remain false**. Calibrate the unpublished spring force curve to roughly19.47N each; instructions include an approximate2L-water method. Inherited unresolved items: clamp boss35mm assumption/thread depth, discontinued-clamp supply/grip, housing condition, measured load/traction/endpoints, actual limit brackets/flags, cable/tool sweep, tolerance/fatigue/environmental performance and controls commissioning. Four bushing seats still require8H7 reaming. No automatic-control firmware is supplied. No supplier upload/order or remote push.

## Value-engineering study P — 2026-10-14

Branch: `codex/value-engineering-p`. [Cost and force review](research/value-engineering-p/README.md) evaluates stock hinges with enclosed extension springs, folded tray consolidation and smaller electronics hardware purchases. No new model or cutting files released; Rev O is unchanged. Reproducible planar spring travel/lever calculation and priced gross purchase differences saved. Catalog price/arithmetic checks do not establish hinge strength, full CAD clearance, spring force, fit or net delivered savings. Actual load/travel, clamp grip and endpoint mounting remain unresolved. Native Rev O SHA retained and checked; no CAD regeneration performed.

## Rev O fabrication and purchasing prototype — 2026-10-14

Git tag: `rev-o-fabrication-prototype`; branch: `codex/fabrication-rev-o`.

Details Rev N with two catalog Lee torsion springs and full untrimmed legs, retained shoulder-screw pivots with igus bushings and stock spacer stacks, adjustable spring anchors, mechanical release stops, captive nuts and bolted flat enclosure panels. Earlier models remain unchanged. Full added-hardware bounds are approximately 75.2 ×144.7 ×250.4mm, including fastener heads. This is larger than N's concept envelope because real spring legs, anchors and retained joints now have space.

Saved: native FreeCAD and matching assembly STEP; nine closed DXF/flat STEP profiles (11 installed pieces plus an optional fit coupon); printable drawings; SendCutSend ZIP with material/quantity manifest; 72-row linked BOM in HTML/Markdown/CSV; assembly and procurement notes; parameters/generators; load and stop checks; CAD renders and synchronized N/O interactive comparison. No assembly STEP is included in the cutting ZIP. All cutting files are flat; four 7.8mm pilot holes require post-cut reaming to 8 H7.

Verified: 166 valid native component shapes and 542 matching STEP solids; 9,519 changed-part nominal pair checks; spring-leg envelopes at three release poses; nine release samples and 45 combined site/release poses; 1,001 axis-closure samples. No collisions within the checked scope. Nine DXFs independently rebuild into closed faces matching their flat STEP geometry. Nominal stop contact occurs at 8.82° release, within the spring's catalog angular travel at the specified preload. Root export checks pass. Delivery checks cover Python and five browser scripts, 30 local HTML links, all 72 linked BOM rows, selected catalog inventory quantities, ZIP/master equality and preservation of revisions I through N. Comparison render, cut layout and browser nominal/cutaway/combined-motion views inspected.

Unresolved physical inputs: actual clamp boss radius/thread depth, clamp availability and torsional grip, housing condition, actual load/traction, travel/endpoints and endpoint bracket geometry, spring preload/tolerances, strength/fatigue, tool access and cable sweep, thermal/UV/humidity/dust performance and control commissioning. The nominal clamp boss radius is assumed to be 35mm. Buy/check clamps and the coupon before the complete plate set. The enclosure is not dust-tight; the controller is separate. Some BOM links are dimension selectors or field-fit procurement references, not confirmed in-stock exact products. Prices and pack counts require checkout confirmation; no delivered-cost quote or lowest-cost claim. Smart firmware remains unimplemented. **Prototype quote/fit package only; physical validation and manufacturing release are false.** No purchases, supplier uploads or remote push.

## Rev N integrated mounting prototype — 2026-10-14

Git tag: `rev-n-integrated-study`; branch: `codex/integrated-rev-n`.

Reconsiders the mounting load path: two stock pipe-clamp envelopes bolt directly to a structural roof/backbone. Two short internal pivots and paired torsion-spring envelopes replace Rev M's three long support eyes, third clamp, long hinge shaft and external extension spring. A narrow moving cradle sits inside tapered metal skins. Rev M and earlier models are preserved. Nominal added-hardware bounds are approximately 68 ×145 ×221 mm versus Rev M's 125 ×149 ×228 mm: 46% narrower, approximately 49% smaller bounding-box volume, not a material-volume comparison.

Saved: native FreeCAD and matching assembly STEP, five flat DXF/STEP profiles, concept wrap STEP, source parameters/generators, parts-change register, load screen, synchronized interactive comparison, CAD comparison render and cut-file layout. The roof-off view is a cutaway, not a demonstrated service sequence.

Verified: 108 valid native component shapes and 436 matching exported STEP solids; 3,336 changed-part nominal pair checks, nine release samples and 45 combined site/release poses pass the checked interference scope. Five DXFs rebuild as closed faces matching flat STEP geometry. Axis closure retains 1,001 samples. Existing repository export checks pass. Delivery checks cover source syntax, four embedded browser scripts, 24 local links, architecture counts and preservation of revisions I through M. Browser nominal, cutaway and 48° window / 8° release poses with surroundings were inspected, then restored to nominal.

Load screen uses estimated 5 lbf pull, assumed friction and mass; it predicts up to about 163 N front-pivot reaction and 1.4 N·m clamp-pair torsion. These are design loads, not verified capacities. Unresolved: measured running/breakaway force, real travel and site clearances, clamp grip/condition, exact stock pins/bushings and axial retention, stock torsion springs with legs/free angles/preload/end restraint, joint strength, formed-wrap bend development and skin attachments, complete tool/service access, thermal/UV/humidity/dust performance, wiring and protection commissioning. Coil envelopes are not dynamically validated springs. This is an architecture prototype, not manufacturing release or an order-ready parts list. No purchases, supplier uploads or remote push.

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

## Rev E offset transmission and braced supports — 2026-09-12

Git tag: `rev-e-offset-study`; branch: `codex/offset-belt-rev-e`.

Responds to concerns about the two long bent supports and the suggestion to move the motor closer to the housing with a sideways transfer. Introduces a 1:1 HTD belt layout at 45 mm shaft spacing, supported 8 mm input shaft with two additional 608 bearings, common spring cradle for both shafts, paired triangular mount webs, a square tube rail and braced front flange. Retains Rev D's user-identified A/C pivot topology and coaxial screw. Motor center moves from 85.8 to 51.5 mm from the housing axis; rearward motor extent increases 29 mm. Lowest assembly point remains unchanged.

Saved: native FreeCAD, assembly and separate profile STEP exports, generators and parameters, native motion macro with release control, browser review, before/after and site illustrations, stiffness screen, parts-change list and verification report. Previous revision files are unchanged.

Verified: 98 valid native component shapes; assembly STEP volume agrees with native geometry; 1,001 analytic axis samples, 30 crank poses, five spring-release positions against the housing/mount, and 60 combined crank/release poses against fixed site elements; no checked interference. New transmission solids checked for unintended internal overlaps. Native pose callback validates parallel pulley axes and 45 mm centers at combined poses, including reattachment at nonzero release. CAD comparison image inspected. Browser review loaded and its accessible controls read; subsequent interactive UI checking was unavailable when the Mac locked. Native API checks and generated CAD renders completed independently.

Unresolved: real dimensions/travel/torque, belt width and torque rating, pulley supplier dimensions, tension-adjustable cartridge, shaft/bearing retention, fabricated joints/fastener stacks, old housing/clamp capacity, pivot loads, guards and end-limit installation. The old-strap 0.81 mm calculation is an illustrative isolated cantilever screen, not whole-assembly deflection or a rating for the new mount. Only selected stock items have current prices; no complete new delivered-cost total is asserted.

## Rev F direct motor on a housing spring hinge — 2026-09-12

Git tag: `rev-f-direct-spring`; branch: `codex/direct-spring-rev-f`.

Follows the user's simplification: tension-mount the whole direct motor/roller assembly to the worm-gear housing. One wide split collar carries paired braced hinge webs; a 6 mm pin defines spring hinge S parallel to the pulley shaft. The entire direct-drive carriage swings around S, while the housing and new mount still swivel around A. S is placed at roller center height to avoid a nominal tangential-force moment about the spring pivot. Retains the direct coupling and two roller bearings; removes Rev E's belt, extra input shaft/bearings, lower rail and compression-spring floor. Trims unused old pivot tabs from the roller cheeks.

The drive's modeled lowest extent rises 36.24 mm in housing coordinates. Spring eye spacing is 47.89–55.98 mm over 0–8° release; an illustrative 25 N tension gives 31.56 N normal force before gravity. These are assumed layout values, not a selected spring or load rating.

Saved: 61 native component shapes, assembly and five separate metal profile STEP exports, source/parameters, native two-motion macro, browser review with A/B/C/S labels, CAD comparison/site views, parts-change list and validation report. Prior model files are unchanged.

Verified: native/STEP validity and matching volume; 1,001 axis-closure samples; 30 crank poses; nine release positions against housing/clamp; 90 combined crank/release checks against site, trunnion stubs and moving crank/screw; no checked unintended overlap. Selected interfaces touch, with the intentional 0.4 mm clamp split. Native actual shaft axes and expected roller-axis location checked at six combined poses, including callback reattachment after nonzero release. Browser overview, side/released pose, endpoint sliders and animate/pause inspected; restored to nominal 18° crank and 0° release. Root export integrity check also retained.

Unresolved: measured site dimensions/travel/torque, old tube condition and clamp grip, custom collar/carriage fabrication, spring selection and adjuster, travel stop/service catch, pin and fastener retention, guards, physical end-limit placement and motor-protection commissioning. The spring is only a reference shape and is hidden during release; deformation is not modeled. No whole-assembly stiffness rating or complete delivered-price total is claimed.

## Rev G catalog hardware and measured pulley — 2026-09-12

Geometry milestone: `rev-g-catalog-fit`; byte-preserved vendor archive: `rev-g-catalog-fit-exact`; branch: `codex/catalog-hardware-rev-g`. The archive follow-up disables line-ending normalization for original supplier CAD so its stored SHA-256 hashes survive checkout.

Applies the user's confirmed 86 mm housing circumference, corrected 7/8-inch (22.225 mm) pulley width, 1/4–3/8-inch groove opening, and 395 mm circumference measured about 1–2 mm inside the lip. Assuming that offset is radial, the outer diameter is 127.73–129.73 mm; midpoint modeled. The 1-inch Stealth tire spans the outer rims instead of entering the groove.

Replaces custom metalwork with original catalog channels, two steel hinges, two small aluminum grid plates, clamp mounts, bearing posts, spacers/shims, uncut 6 mm D-shaft, collars and a matched AndyMark Nub/wheel. Corrects the 7 mm eccentric motor shaft and the difference between a 16 mm bolt circle and 16 mm square pattern. Two stock worm bands wrap the tube and fixed channel, so the entire motor mount follows housing swivel A. Low-side moving channel clears the tire. Rear plate screws use existing outer holes to clear motor clamps and risers.

Saved: 113-shape native assembly, STEP, source/vendor CAD and measurement provenance, interactive review, CAD rendering, exact linked mechanical parts and pack arithmetic, separate stock plastic limit-switch station/native/STEP, and verification reports. Module purchase packs total $165.59; two endpoint mounting stations $9.57; basic electrical parts/allowances $66.74; controller/current/temperature add-on $23.80. Freight, taxes, possible tariffs and installation extras excluded. No purchase was made.

Verified: all 113 native component shapes valid; 457 exported solids match native solids by centroid, with maximum centroid difference below 0.000006 mm. Aggregate STEP/native volume differs by less than one part per million; maximum individual matched-solid volume difference is below 0.00035 mm3. All 22 mounting-hole probes clear. All 22 exposed M4 heads clear at nominal position; complete M4 fasteners clear opposite hinge-side parts at nine release samples. Nine carriage-release samples and 90 combined crank/release poses clear checked estimated site, crank and screw geometry. 1,001 analytic screw-axis closure samples pass. Only intended 0.35 mm tire compression overlaps the pulley. Stock limit mount fits a dimensioned SS-01GL2 switch envelope, including 9.5 mm switch-hole and 32 mm mounting-slot pitches. BOM arithmetic and review-source syntax checked; CAD-derived rendering inspected. The Mac was locked, so interactive GUI inspection of this revision was unavailable.

Unresolved: actual rim profile/runout/traction, peak rope pull and motor reserve, spring preload, noncircular band-clamp grip/edge bending and old-tube/pivot condition, actual endpoint positions/structure fasteners/strike surfaces, service catch/overextension stop/guard, motor-protection firmware and physical commissioning. The limit station is delivered separately and is not shown installed at invented endpoints. No final installation load rating or lowest delivered-cost claim is made.

Rev G also corrects Rev F's force explanation: the whole carriage receives external traction at tire contact; motor torque is internal. Roller-center hinge height alone does not eliminate direction-dependent traction moments. Earlier CAD files and milestone tags remain unchanged.

## Rev G motor selection from estimated pull — 2026-09-12

Records the user's subjective 5 lbf rope-pull estimate; the peak remains unmeasured. Changes the selected motor from 37SG-3530-168.75K-EN 12V (30 rpm no-load) to 37SG-3530-270K-EN 12V (18.5 rpm no-load). The supplier lists the same external case/shaft dimensions, $15.58 price and 1.6 A stall current, with rated torque increased from 0.847 to 1.353 N·m. Assumed 90% transmission efficiency and tape-path rope radius give approximately 0.61 N·m at 5 lbf and 1.23 N·m at a chosen 2× allowance. Twelve pulley turns at rated speed take about 130 seconds.

BOM, source/native/mesh catalog metadata, selection provenance and sizing report updated. This is a catalog-metadata change; geometric shapes and STEP remain unchanged. Native per-component shape hashes are compared before/after saving, and pack arithmetic is rechecked. Existing geometric validation remains applicable. Total listed costs remain $165.59 drive / $241.90 basic / $265.70 with controller hardware. Actual traction, spring force, clamp/old-mechanism strength, endpoint installation, thermal behavior and implemented jam protection remain unproven.


## Rev H smaller clamp-mounted pivot study — 2026-09-13

Git tag: `rev-h-clamp-study`; branch: `codex/clamp-pivot-rev-h`. Rev G remains the priced catalog baseline.

Removes the 96 × 48 × 48 mm fixed U-channel, wrapping bands, two leaf hinges and their spacer stacks. Two split pipe rings with threaded eyes support one common 3/8-inch pivot shaft; two original-CAD stock clamping mounts and retaining collars connect it to the retained moving tray. A third ring carries the spring. Housing swivel A and the straight screw linkage are preserved. The 192 mm tray, motor, tire and roller-bearing arrangement retain their stock dimensions. No cutting, drilling or fabricated metal parts are proposed.

Saved: 102-feature native FreeCAD assembly, 249-solid STEP, generator/parameters, original new vendor CAD with hashes, catalog candidate links, CAD overview, same-scale before/after rendering and browser motion review. Amber distinguishes the unverified pipe clamp and rod-end envelopes from vendor CAD; it does not specify an amber finish.

Verified: all native shapes and STEP valid; 249 solids matched with maximum centroid difference below 0.000009 mm and aggregate volume relative difference 2.68e-7. All 17 hole probes and 18 M4 heads clear. Full M4 fasteners clear opposite pivot-side parts at nine release samples. Nine spring-release positions and 90 combined housing/release poses have no checked unintended collision against the estimated structure, crank and straight screw. 1,001 analytic axis samples pass. Trial spring span is 64.37–75.49 mm. Root export-integrity check also passes. CAD renders visually inspected; browser source syntax and local links checked. The Mac was locked, so live GUI inspection was unavailable.

Unresolved: pipe-clamp body and mounting-boss dimensions (35 mm assumed nut-face radius), usable female thread and jam nuts, rod-end outlines/tolerances and shaft running fit, spring-anchor capture/preload, clamp torsional grip and old-tube/pivot strength, real rim geometry/traction, actual endpoint geometry, release stop/service catch/guards, jam-protection implementation and commissioning. The 5 lbf pull remains a subjective estimate. This is a packaging study, not a completed stock-parts fit release or physical validation. New hardware is only partly priced; no Rev H total or lowest delivered-cost claim is made.

## Rev I stock load-path revision — 2026-09-13

Git tag: `rev-i-load-path-study`; branch: `codex/stock-load-paths-rev-i`. Rev H geometry and tags remain preserved; the working tree was clean before this revision and no existing native file was overwritten.

Responds to the request to analyze twisting/rocking and remove unnecessary bulk using only purchased hardware. Doubles hinge-support spacing from 32 to 64 mm, replaces two 40×40×2.5 mm plates with original-CAD 1222-0001-0001 stock 6 mm blocks, removes one motor clamp/two risers/two bolts and one redundant hinge collar. Uses an uncut 4-inch common shaft. Retains the third pipe clamp for spring leverage; the checked two-clamp arrangements require extra offset hardware or more spring force. Adds three explicitly specified stock jam nuts and replaces unspecified spring-anchor washers with catalog M4×12 mm OD washers. No custom metal fabrication, new drill holes or cut shafts are specified. Overall motor/tire/tray dimensions are retained.

Saved: 99-shape native FreeCAD, 244-solid STEP, generator/parameters, supplier CAD with hashes, 29-line mechanical parts audit/CSV, motion review, CAD comparison, load-path figure/report and reproducible static calculations. Priced subset $158.02; clamps, eyes, jam nuts and large washers remain additional/unpriced. No complete new total or lowest-delivered-cost claim.

Analysis: same 5 lbf subjective pull, assumed friction 0.4 and moving mass 1.2 kg give peak hinge-eye load 155.6→96.1 N (38.3% reduction). Chosen 10 lbf case gives 317.0→192.3 N. Evaluates both directions, three friction scenarios, moving masses 0.8–1.5 kg, three modeled poses and contact bias ±11 mm. Force/moment balances and equal/opposite spring reactions pass. Isolated member flex is an idealized screening calculation, not whole-assembly displacement/FEA. The doubled-pull/friction 0.4 sensitivity needs about 93 N spring preload, exceeding the trial spring's 78.45 N published maximum. That spring remains a placeholder and is explicitly not qualified.

Validation: 99 valid native shapes/244 matching STEP solids, centroid shift<0.00001 mm, aggregate volume difference<1 ppm; 15 hole probes, 16 M4 heads, 8 full mounting screws through thick blocks/channel, 9 release samples, 90 combined estimated site/linkage poses, 1,001 screw-axis closure samples. No checked unintended interference. Trial spring span 65.39–76.79 mm. Root export check passes. CAD-derived imagery, force plot, review JavaScript and links checked. Native generation/export checks are independent of interactive GUI inspection.

Unresolved: actual pipe-clamp geometry/boss/female thread and grip, rod-eye tolerances/retention/capture, spring rate/preload and final selection, clamp weld/old housing/pivot strength, open-channel torsion and joint compliance, tire/rim runout and axial walking margin, peak pull, measured site endpoints, release stop/catch/guard, motor-protection firmware and commissioning. All proposed new metal parts have stock identities; that does not establish connection suitability or a physical load rating.

## Rev I in-situ illustrations — 2026-09-13

Adds a deterministic in-situ CAD rendering with the existing modeled carrier, roof rail, true housing swivel and solved straight screw/output linkage. Uses the committed Rev I mesh; no native CAD, STEP, dimensions or BOM changed. Presentation crops the long roof-rail envelope and omits distant frame/glazing. Source mesh hash and rendering scope recorded. Image visually inspected; source syntax and asset references checked.

Also saves a built-in image-generation appearance mockup composited into the user's actual sunroom photo, with both prompts. The generative image changes some rod-end brackets and does not faithfully reproduce the separate hinge shaft, so it is explicitly labeled an appearance concept, not mechanical geometry or fit validation. The in-situ CAD image remains the layout reference. Previous milestone tags remain unchanged.

## Rev I purchase-link audit — 2026-09-13

Replaces five generic/manufacturer links with exact product, variant or McMaster part links; all 29 mechanical rows include SKUs and quantities, with buy-pack counts now displayed in Markdown. Adds Supplies Depot clamp purchase page and Voomi alternate. Listed mechanical subtotal becomes $171.22 including a provisional $13.20 for three clamps from an indexed $4.40-each quote. The seller page could not be refreshed; quantity-three availability and delivered cost are unconfirmed. Four McMaster lines remain unpriced. Exact screw listing and archived Nub variant mapping checked; McMaster direct-page retrieval remains unavailable.

Validation: generator/CSV/Markdown agreement, all 29 URLs and SKUs present, pack arithmetic and local links checked by the delivery verifier. Sources and matching outputs saved together. Native CAD, STEP and geometry unchanged. This is a purchasing-document update, not a fit release. Spring selection, actual clamp interfaces/grip, endpoint attachment hardware, guard/catch, itemized electrical consumables/enclosure and physical commissioning remain unresolved.

## Rev J custom-cut carriage comparison — 2026-10-13

Branch: `codex/sendcutsend-rev-j`; source baseline `b52a0c1`; milestone tag `rev-j-custom-cut-study`. The user now permits custom SendCutSend shapes, superseding the prior stock-metal-only requirement for this revision. Rev I and all earlier native models, source, exports and milestone tags remain unchanged.

Replaces the perforated 192 mm channel and two stock mounting blocks with a shaped 189 mm base, two identical laminated hinge cheeks and a low spring-side rail. Three unique flat-cut profiles / four plates, all 3.175 mm 6061-T6 aluminum; no bends, welds or tapped holes. Wide tabs and four captured M4-nut joints locate/clamp the panels. Retains the 64 mm hinge spacing, motor/tire/bearings, housing clamps, spring anchor coordinates and real housing-following kinematics. This is a cleaner support; its local base width increases for the joints, and no overall-envelope, cost or stiffness improvement is asserted. Nominal custom plate mass is about 173 g, excluding hardware and retained components.

Saved: native FreeCAD with flat profile sketches, 245-solid assembly STEP, individual flat STEP and millimeter DXF profiles, cut manifest/instructions/ZIP, generators, revised mechanical BOM, static comparison and cut-layout images, synchronized old/new browser viewers and verification reports. No supplier upload, quote or purchase performed.

Verified: 100 valid native component shapes; STEP centroid error below 0.00001 mm and aggregate volume error below one ppm. Three DXFs rebuild as closed, nonduplicate profiles matching individual STEP volumes. 1,766 changed-part pair checks, nine release samples and 45 combined site/linkage samples show no checked unintended interference. Existing axis solver passes 1,001 samples. Root export-integrity checks, source/JavaScript syntax, local references and BOM arithmetic pass. Interactive perspective/end views and shared crank/release controls visually checked. Native Rev I hash remains unchanged.

Unresolved: actual sheet thickness and tab/slot/washer seating, supplier preflight, captured-nut and laminate stiffness/strength, real moving mass/CG and torsion, old housing clamp fit/grip and load condition, final spring selection, endpoint positions, guard/catch and motor-protection commissioning. This is a comparison prototype with quote files, not an approved production or installation release.

## Rev K compact integrated-saddle study — 2026-10-14

Branch: `codex/compact-custom-rev-k`; milestone tag: `rev-k-compact-study`.

Preserves Rev I and Rev J unchanged. New native model, source generator/parameters, assembly STEP, five individual flat DXF/STEP profiles, mechanical BOM, load comparison and synchronized J/K viewer live under `revisions/rev-k-compact/`.

Two laminated custom split saddles replace three stock pipe clamps and the long threaded eyes. The saddle integrates the pivot support; the rear one also carries the spring. Face-mount stock hubs connect custom carriage cheeks to a common shaft; nylon bushings support it. Motor, tire, roller bearings and housing swivel topology are retained. The nominal added-hardware envelope changes from121.8×149.7×200mm to89.6×154.6×196.5mm in housing coordinates:26% narrower,5mm taller, little change in length. Hinge radius drops101.3→71.7mm. These are nominal bounding boxes, not a physical swept-volume guarantee.

Verified:128 valid native component shapes and266 valid STEP solids with matching mass properties; five independent closed DXF reconstructions match their flat STEP volumes.5,376 changed-pair nominal checks, nine release samples and45 combined site/release poses have no unclassified interference. The final motion check includes repositioned stock drive components and the cross-shaft, not only new plates.1,001 linkage closure samples preserve a straight screw axis. Root export verifier passes. Python/browser syntax, local review links and BOM row integrity are checked; synchronized browser controls and surrounding-structure view were inspected.

Conditional load analysis at the same assumed5lbf pull,0.4 friction and1.2kg moving mass gives37.3N spring force versus49.2N for J, and88.1N peak hinge reaction versus96.1N. This is static equilibrium with assumed mass/CG/friction/travel, not FEA or a strength rating. The candidate spring's68.6–77.6mm modeled span fits its published length range; force-at-length is unqualified.

Unresolved: custom clamp fit, grip, paint/out-of-roundness and permissible tube pressure; wrench access to side-loaded hex heads; laser tolerance versus bushing press fit and retention; exact stock thrust-shim SKU/endfloat; tab/joint preload and slip; manufacturing preflight/pricing; true site dimensions, window travel and force; control/limit/current/thermal commissioning. New cut parts total12 pieces and approximately369g, replacing both prior custom plates and several stock mounts; no complete mass or cost improvement is claimed. No vendor upload, purchase, remote repository or push. This remains a design study, not a fabrication-approved or physically proven mechanism.


## Rev L hybrid stock-clamp study — 2026-10-14

Branch: `codex/hybrid-clamp-rev-l`; milestone tag: `rev-l-hybrid-study`.

Preserves I, J and K unchanged. Replaces K’s eight custom clamp laminations, their closure/alignment fasteners, nylon bushings and unresolved shim stack with three stock nVent CADDY 454005 split rings, three McMaster2434K556 short threaded eyes, jam nuts and two stock shaft collars. Two clamps support the pivot64mm apart; the third anchors the spring independently. Custom cutting is limited to four carriage pieces from three profiles, all3.175mm6061-T6. Retains the motor/tire/roller bearings and housing-following motion. The rear clamp moves forward to clear the existing trunnion; moving cheek locations clear pivot-eye bolt heads and the front retention collars.

Nominal added hardware:109.3×145.8×196.5mm versus K89.6×154.6×196.5mm. The hybrid is19.7mm wider,8.8mm shallower and unchanged in length; no universal size reduction claimed. Cut-piece mass115g versus K369g is not total assembly weight. Hinge radius75.5mm remains much shorter than J101.3mm. Conditional5lbf/mu0.4/1.2kg static screening gives36.7N spring and80.5N peak hinge reaction; spring spans59.5–69.6mm. No strength or grip rating inferred.

Verified:106 valid native shapes and254 valid STEP solids; volume relative error1.35e-9 and centroid error5.72e-6mm. Three closed, duplicate-free DXF profiles reconstruct to matching flat STEP geometry.3,264 nominal changed-part checks, nine release samples and45 combined site/release poses have no unclassified collisions. Straight-axis linkage closure checked at1,001 poses. Repository root export verifier passes. Python/JavaScript syntax,24 local review links,30 mechanical BOM rows and key modeled hardware quantities pass. Interactive nominal and48-degree crank/8-degree release views with surroundings were visually checked. Old I/J/K files compare unchanged againstb456900. Native model, source, cut files, assembly STEP, BOM, deterministic comparison renders, viewer and verification reports are committed together.

Unresolved: nVent’s manufacturer page says selected clamp unavailable while distributors list it; quantity/price need confirmation. Catalog OD range and axial band width checked, but boss shape/radius/depth and closure envelope remain assumptions. Actual pipe grip/rotation/sliding, paint and tube pressure limits, pivot running fit/wear, eye bending, shaft and plate stiffness, tab joints/tool access, true5lbf estimate/mass/CG/friction, spring force curve, pulley profile/runout and site travel require physical checks. Limit/current/runtime/thermal controls remain the separate prior design and need commissioning. Prototype quote files are not production approved. No purchases, uploads or remote push.

## Rev M structural enclosure study — 2026-10-14

Git tag: `rev-m-enclosure-study`; branch: `codex/enclosure-rev-m`.

Redesigns the open carriage around an enclosure: five flat 3.175 mm 6061 structural panels plus a 1.6002 mm 5052 stepped roof with two opposite 45° bends. The right side wall replaces separate upright cheeks and carries two stock 3/8-inch clamping mounts. The left wall replaces the spring rail. Stock clamps, pivot eyes, axle, bearing posts, motor and tire remain. End baffles, ventilation slots and roof reliefs address the user's heat/sun/humidity/dust exposure without claiming a sealed enclosure. Previous Rev L and earlier native models are unchanged.

Saved: native FreeCAD and matching assembly STEP, six DXF/flat STEP profiles, formed roof STEP and bend specification, source generator and parameters, mechanical BOM with links, load/envelope screen, CAD comparison image and synchronized interactive old/new review with roof toggle. New sheet mass is approximately 448 g versus Rev L's 115 g; complete added-hardware bounds are approximately 125 ×149 ×228 mm versus 109 ×146 ×197 mm. The extra coverage adds mass and size; this revision is not claimed smaller overall.

Verified: 134 valid native component shapes and 280 matching STEP solids; 5,906 changed-part nominal pair checks, nine release samples and 45 combined site/release poses without checked interference. Six DXFs independently rebuild to closed valid faces and match flat STEP volumes. Straight-screw kinematics retain 1,001 closure samples. Repository export verification passes. Browser nominal comparison, roof visibility toggle and 48° crank/8° release with surroundings were visually inspected, then restored to nominal. Source syntax, local links, selected BOM quantities and preservation of I/J/K/L pass.

Unresolved: supplier approval of the roof's 45° bend development (radius/K use published 90° chart assumptions), tab-joint/plate strength, actual clamp boss/grip and discontinued-part supply, eye running fits, spring force curve, subjective 5 lbf pull, actual travel/site dimensions, motor ambient limits, bearing corrosion, sun/heat/dust performance, complete roof extraction/tool-access path, cable trim/strain relief, endpoint/current/runtime/thermal control commissioning and final delivered pricing. Roof visibility is not a demonstrated assembly sequence. CAD validity and sampled clearance are not a physically proven mechanism. No purchases, supplier uploads or remote push.
