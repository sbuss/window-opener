# Rev Q4 — machined housing comparison

The moving body combines the tray, side walls, compact pivot supports and motor/bearing pedestals into one 6061 part. A separate fixed bridge attaches to stock pipe clamps; a stepped cover closes the top with four screws. The purchased motor clamp and bearing posts remain. Rev P3 is preserved unchanged. Q4 retains Q1’s 2 mm radius around the body’s outside bottom perimeter, the 0.5 mm radius on the cover’s exposed upper perimeter, and 1 mm radii on the bridge perimeter. Internal floor junctions and functional seating faces remain flat; the original Q milestone is preserved as `rev-q-machined-study`.

[Interactive Q3/Q4 comparison](http://127.0.0.1:8775/output/comparison.html) · [new model only](http://127.0.0.1:8775/output/motion_review.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [assembly STEP](cad/transom_machined_rev_q.step) · [parts list](PARTS_LIST.md) · [machining notes](MANUFACTURING.md)

| Comparison | P3 flat panels | Q machined |
|---|---:|---:|
| Custom installed pieces | 11 | 3 |
| Calculated custom-part mass | 0.514 kg | 0.868 kg |
| Custom-part envelope, X × Y × Z | 67.6 × 92.0 × 248.0 mm | 73.8 × 86.4 × 218.3 mm |
| Modeled component groups | 159 | 105 |

Q4 eliminates 14 net assembly screws, 18 nuts, eight washers and five net loose spacers versus P3. Six drivetrain spacers remain integrated into the body; the revised rear spring adds one anchor spacer. The reported CAD bounds are 6.2 mm wider, 5.6 mm shallower and 29.7 mm shorter than P3; it is not uniformly smaller. Curved-face bounding boxes can be conservative. These dimensions exclude retained projecting hardware and are not an installed swept envelope.

## Compact drivetrain revision

| Dimension / count | Q3 | Q4 |
|---|---:|---:|
| Nominal body length |230 mm|215.5 mm|
| Nominal body width |77 mm|71 mm|
| Floor / side-wall thickness |8 /8 mm|5 /5 mm|
| Stock wheel shaft length |100 mm|80 mm|
| Shaft collars |2|1|
| Flexible coupling length |25 mm|25 mm|

The motor and coupling move14.5mm toward the wheel. The coupling's wheel-side hub takes over the rear collar's axial-location role through the existing2mm spacer. The front bearing is reversed so its protruding inner ring meets the remaining front collar directly. Both bearings remain48mm apart, and the wheel's load path stays through them rather than the gearbox bearings. No smaller bearings, custom shaft or rigid coupling is introduced. Motor/shaft insertion remains12.5/11mm with1.5mm shaft-end gap; front shaft projection beyond the collar is2.5mm nominal.

The rear hinge/spring station moves forward14.5mm. The pipe clamps remain in their old positions because moving the rear clamp forward hits the modeled housing swivel bosses. A larger open socket recess in the fixed bridge and a simple R2 relief in the moving ear clear the stationary rear bolt. Width drops6mm by bringing in both outside side walls while retaining the61mm internal pocket width. End walls remain8mm nominal. The motor moves with its mounting pedestals; rear cover screw stations move forward and all cover screws move inwards with the walls. This is a complete CAD/BOM change, not merely a shortened display mesh.

Compared with Q3, custom aluminum falls by 398.7g, to 0.868kg. Q3 is preserved at `rev-q3-compact-rear-spring` and in the comparison's left panel. The physical shaft-stop arrangement needs an assembly/endplay check: locate with the coupling's wheel-side hub, then tighten its motor-side clamp at the flexure's free length. Do not squeeze the two bearing inner rings together or stretch the coupling to take up a gap.

## Cost and alternatives

Shortening and narrowing the housing reduces the minimum stock envelope; thinner walls reduce finished mass. Neither implies a proportional price reduction: CNC setup, pocketing, fixturing and finishing still require a quote. The updated three-part machining package includes all geometric changes.

The verified shaft/collar purchase subset falls **$4.99** before freight/tax:100mm shaft$4.29→80mm shaft$3.79, plus one$4.49 collar eliminated. M4×18 motor screws are a$3.89/25pack; their price difference from the old pack is excluded. Those prices were checked2026-10-14; the remaining BOM prices are inherited audit observations. See [selection evidence](research/Q4_SELECTION.md). No total delivered-project saving or CNC quote is asserted.

A shorter rigid coupler would sacrifice alignment compliance. The checked23mm NBK flexible option is rated0.5Nm, below this motor's1.35Nm rated torque, so it was rejected. The retained25mm coupling still needs torque/slip qualification. Replacing the stock bearing posts with machined bearing seats could remove more bolts, but adds precision bores and bearing-retention features; it has no demonstrated cost advantage here. The implemented change reduces the space around the coupling without buying a premium miniature coupling.

## Loads and service

The tire reaction reaches the floor through two stock bearing posts; motor torque reaches it through the stock motor clamp. Integral side-wall pivot supports transfer these loads through the pivots and springs to the fixed bridge, two stock pipe clamps and original swiveling housing. The cover is not the primary support.

Added moving mass is approximately 0.203 kg relative to P3, using modeled materials. Adding that change to the prior assumed 1.2 kg moving mass gives 1.403 kg; this is not measured. The conditional spring target is 20.08 N each (1.767 Nm combined). Spring force at the actual extension, traction, housing grip and overload behavior remain untested.

The cover lifts off on the bench after detaching the moving module. Hinge-pin access slots allow the sampled withdrawal path. In the viewer, **Cover OFF** creates a virtual near-wall section; it is not a physical removable wall or proof of in-situ lid removal.

## Validation and limits

Saved reports: [CAD/STEP and motion](output/verification.json), [mounting-seat continuity](output/support_checks.json), [mass and sampled service paths](output/comparison_metrics.json), [drivetrain contacts and conditional floor screen](output/drivetrain_checks.json), and [delivery consistency](output/delivery_checks.json). They record their own scope; CAD validity does not establish machinability, load capacity or physical operation.

Open release conditions include the discontinued/undimensioned pipe-clamp connection, inherited short pivot-thread retention stack, CNC supplier/tooling approval, finished bushing fits, cover screw corrosion finish, cable-gland and wire access, actual site/load/travel, spring calibration, heat/dust performance and protected end-limit/jam/runtime controls. Q resolves the former marginal bearing-bolt insertion by changing the floor grip to give 4 mm nominal engagement; it does not resolve those unrelated issues. No FEA, environmental test, working controls or physical proof is claimed.

See [MANUFACTURING.md](MANUFACTURING.md) before using the individual STEP files. The three-part archive is a **machining review package**, not an approved production order. Previous CAD milestones are retained in Git; this comparison is on `codex/compact-drivetrain-q4`.
