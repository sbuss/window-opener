# Existing structure and cap-side clamp stations — photo audit, 2026-10-15

**Historical two-rear-clamp investigation.** The current Q8 model uses a local clip on the lower leg of the vertical gear-tube C-yoke and one rear stock clamp. See [Q8 site correction](../../revisions/rev-q-machined/audit/Q8_SITE_CORRECTION.md), [Q8 interface specification](../../revisions/rev-q-machined/Q8_INTERFACE_CONTROL.md) and `lower_clip_loads.json`. The full-wrap Q7 capture and `front_capture_loads.json` are historical. The two-rear-clamp alternative below is retained as photo provenance and a rejected load-path investigation.

**The old clamp at Z=-40 is incompatible with the visible housing flanges and fasteners. Two clamps on the cap side are plausible, but their fit and the resulting cantilever loads are not established by these photographs.** A defensible provisional model uses centers **Z=-155 and -185 mm**, with a 30 mm spacing; release requires measuring the short bare section and testing the load path.

Coordinates follow the existing model: pulley center plane Z=0; cap side is negative; lead-screw/output side is positive. The project inputs are housing circumference 86 mm (inferred OD27.375 mm), approximately 200 mm metal-tube length, swivel near Z=-115, and cap around Z=-210. They are not new measurements from this audit. The metal-to-cap transition is approximately Z=-200; exact endpoints and datums remain unmeasured.

## Evidence and limits

Reviewed the newly attached [reverse view](/tmp/codex-remote-attachments/01a096de-cb83-7612-b97e-3791e3604c6e/9c02e7d0-ec69-4836-9fbe-52b6229c8cab/1-7408.jpg) and all nine original photos in [/Users/sbuss/Downloads/transom window opener](</Users/sbuss/Downloads/transom window opener>). Most useful are:

- [182007742](</Users/sbuss/Downloads/transom window opener/PXL_20260912_182007742.jpg>): cap, tube, swivel/pad, opposing bolt strips and ruler in one view.
- [182017214](</Users/sbuss/Downloads/transom window opener/PXL_20260912_182017214.jpg>) and [182022421](</Users/sbuss/Downloads/transom window opener/PXL_20260912_182022421.jpg>): near-pulley housing, broad flange wraps and projecting fastener heads.
- [182029985](</Users/sbuss/Downloads/transom window opener/PXL_20260912_182029985.jpg>) and [182125630](</Users/sbuss/Downloads/transom window opener/PXL_20260912_182125630.jpg>): opposite side, screw, jam nuts and output crossbar clamp.
- [182236640](</Users/sbuss/Downloads/transom window opener/PXL_20260912_182236640.jpg>) and [182253099](</Users/sbuss/Downloads/transom window opener/PXL_20260912_182253099.jpg>): carrier, its fasteners and surrounding frame/operating-link geometry.

The oblique views, separate depths of the ruler and housing, uncertain pulley center plane, paint and hidden surfaces prevent a calibrated dimensional reconstruction. Axial feature limits below are rough estimates with uncertainty on the order of **10–15 mm or more**, not statistical confidence intervals. Photograph-based allowances cannot prove clearance of only 5 mm. No source photo was modified; the new 7410–7412 originals are archived unchanged in `photos/`. file paths and SHA256 values are recorded in `photo_sources.json`.

## Visible geometry that must be retained

| Feature | What the photos establish | Fit / motion consequence |
|---|---|---|
| Painted cylindrical tube and brown end cap | Tube continues toward the closed cap; cap is a separate sleeve/plug with a raised outside edge | Clamp only on an inspected circular metal portion, clear of the cap and transition; do not assume cap supports load |
| Near-pulley dark housing/collar | A bulky dark annular/head portion surrounds the tube close to the pulley | This region is not the nominal bare27.375 mm cylinder |
| Paired longitudinal flange/bolt strips | Opposing strips run from the head toward the cap, with broad bends/wraps around the head | Full-circumference stock clamps cannot close over these strips, even when one view hides the far strip |
| Housing fasteners | Two axial fastener stations are visible on the near strip; corresponding heads/ends or raised features appear on the opposite strip | Include head/nut projections and tool space. Do not infer that there are four independent fasteners; through-fastener arrangement is not visible |
| Cap-side swivel/pivot support | A round post joins the carrier and a small foot/pad on the tube, near the project Z=-115 station | Preserve the pad, post, its fastener/bearing projections and articulation. A clamp cannot bridge across the pad or trap the post |
| Existing carrier | A broad formed channel/plate with folded lips spans behind/above the mechanism; the tube is not isolated in free space | A long new bridge or motor body passing the carrier must clear its plate, return lips, end features and fasteners through the complete motion |
| Carrier-to-tube/post interfaces | Round posts at the carrier ends, holes/seat regions and visible nut/head features; exact joint construction is partly hidden | Do not replace these with featureless pins or assume they are rigidly fixed; preserve swing/rotation and retention access |
| Retaining/guard strip over pulley | A bent strip is screwed to the carrier flange and projects over the pulley/cord region; unused holes are also visible | Preserve this positive obstruction and screw head; do not assume it is removable or a structural attachment point |
| Carrier/frame attachment plate | The new photo shows a separate bent/flat attachment tab with two visible hexagonal fasteners and an open hole, tied to a roof/frame member | Include its plate and fastener heads in the site model; its dimensions, material and load rating are unknown |
| Pulley, rims and cord | Two rims with cord between them; hub/collar on tube side; cord drops in two runs | Preserve rim-side access and cord sweep. Tire placement must not press on the housing strip or guard. Existing manual cord remains a moving obstruction unless explicitly removed |
| Output lead screw and nuts | A long exposed screw extends on positiveZ; double/jam-nut region is visible and moves relative to the output linkage | Preserve full stroke, nut envelope and maintenance access; the screw is not a clean mounting rail |
| Output rod/bar clamp | Two rectangular jaw/bar pieces surround a transverse round operating rod; visible hex heads/nuts and a screw connection lie near their ends | Include both bars, bolt projections and rod; exact thread/through-hole function is not established from images |
| Transom linkage and building | Long operating rod, paired/triangular arms, their bolts/pivots, roof/window members and screens are visible in the wider views | Recheck full-open/full-closed sweep with the complete new drive and extended bridge; one static pose cannot prove clearance |
| Other nearby objects | Manual cord knot, light cord/lanterns, hanging wooden rod and loose thin wires appear in wide views | These affect installation/operation clearance; they are not candidate structural supports |

Existing corrosion, flaking coatings and surface irregularities are visible. They matter to local seating/grip but do not establish wall thickness, alloy, remaining strength or attachment capacity. Internal worm, tube wall and hidden brackets are not reconstructed here.

## Axial reservations and proposed stations

| Zone / feature | Photo estimate | Provisional model treatment |
|---|---|---|
| Pulley/head and flange/bolt strips | Flange tails approximately Z=-80 to -105; head continues to pulley | No clamp from aboutZ=-110 through the pulley region; include the paired strips and heads as real obstructions |
| Swivel post, foot/pad and fasteners | Roughly Z=-105 to -135 around nominal postZ=-115 | Reserve approximately Z=-95 to -140; do not clamp this joint |
| Combined pulley-side obstruction | Above features overlap | For a preliminary layout, exclude **all clamp bands at Z≥-140**; this allowance is estimated, not a certified bound |
| Bare cap-side tube | Appears to begin nearZ=-135/-140 and continue to aboutZ=-195/-200 | Inspect the whole circumference. Use **[-200,-140]** as an estimated design window, not measured usable material |
| Cap and its transition | Raised cap nearZ=-200 to -215 | Reserve Z≤-200 until exact metal/cap boundary is measured |

With20 mm nominal bands, suggested centers **-155/-185** occupy **[-165,-145] and [-195,-175]**, leaving a10 mm band gap and nominal5 mm margins at each end of the estimated window. The user's example **-150/-180** occupies **[-160,-140] and [-190,-170]**; its pulley-side band reaches the provisional blocked boundary and has less allowance for the pivot pad. Prefer the shifted pair for provisional modeling, but do not interpret either pair as an as-built acceptance result.

For30 mm center spacing and20 mm effective axial envelopes, the complete pair spans50 mm. A measured unobstructed annular length of **at least60 mm** is required to retain5 mm end clearances. The selected clamp's20 mm is band width; confirm that liner edges, hinge, nut, closure and installation tools do not need a larger axial envelope. If the true bare region is shorter, reducing spacing raises reactions further; do not assume this fixes the problem. Use a different support/load path or measured clamp geometry if the pair cannot clear the pad, cap and adjacent hardware.

Measure these endpoints directly from the pulley center datum: (1) furthest capward projection of the swivel/pad/fasteners, (2) first cap or noncircular/unsupported tube material, and (3) clearance behind the tube around both complete clamp rings. Confirm orientation and tool access before finalizing holes.

## Cantilever and load-path consequences

Both clamps move onto one side of the existing swivel. The bridge must reach back toward the pulley over the swivel and flange region. It needs stiffness and space for that span; moving holes alone does not resolve the structure. Loads pass from the drive/bridge through two closely spaced clamp bosses and friction interfaces into the old tube, then through its existing swivel/carrier and building attachments. The tube, swivel pad, carrier fasteners and roof connection are now material structural interfaces and must be represented or explicitly reserved.

As a geometric sensitivity, idealize a transverse forceF atZ=0 and two simple reactions at the clamp centers. These are not qualified loads for the actual mechanism; body weight, preload, contact-force direction, motor torque, stiffness and additional force paths are omitted.

| Centers (mm) | Spacing | Group centroid distance toZ0 | Ideal front / rear reactions |
|---|---:|---:|---:|
| Old -40/-145 |105 mm|92.5 mm|+1.381F / -0.381F|
| Example -150/-180 |30 mm|165 mm|+6.000F / -5.000F|
| Suggested -155/-185 |30 mm|170 mm|+6.167F / -5.167F|

The suggested group sees nominal moment0.170F N·m (F in newtons), versus0.0925F before: approximately1.84 times as much moment about its centroid. Front clamp reaction is approximately4.47 times the old ideal front reaction, and the rear reaction reverses sign and is much larger. For illustration only, F=100 N would give roughly617 N and517 N opposing reactions. This is why the 30 mm clamp spacing needs an actual stiffness/grip/strength assessment; the clamp's catalog pipe-hanger rating does not certify this motor support or its resistance to twisting/slip.

Pure drive torque about the tube axis still requires frictional restraint or a separate qualified antirotation path; greater cantilever length does not create that restraint. Avoid treating the existing swivel post as a third rigid new-drive support: bridging to both the rotating tube and a fixed carrier can overconstrain the intended articulation. A separate carrier attachment may be an alternative only after identifying its motion and load capacity.

Saved numerical sensitivity: `station_sensitivity.json`. No CAD, BOM, source generator or Git history was edited.
