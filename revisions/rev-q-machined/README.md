# Rev Q2 — machined housing comparison

The moving body combines the tray, side walls, compact pivot supports and motor/bearing pedestals into one 6061 part. A separate fixed bridge attaches to stock pipe clamps; a stepped cover closes the top with four screws. The purchased motor clamp and bearing posts remain. Rev P3 is preserved unchanged. Q2 retains Q1’s 2 mm radius around the body’s outside bottom perimeter, the 0.5 mm radius on the cover’s exposed upper perimeter, and 1 mm radii on the bridge perimeter. Internal floor junctions and functional seating faces remain flat; the original Q milestone is preserved as `rev-q-machined-study`.

[Interactive Q1/Q2 comparison](http://127.0.0.1:8775/output/comparison.html) · [new model only](http://127.0.0.1:8775/output/motion_review.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [assembly STEP](cad/transom_machined_rev_q.step) · [parts list](PARTS_LIST.md) · [machining notes](MANUFACTURING.md)

| Comparison | P3 flat panels | Q machined |
|---|---:|---:|
| Custom installed pieces | 11 | 3 |
| Calculated custom-part mass | 0.514 kg | 1.329 kg |
| Custom-part envelope, X × Y × Z | 67.6 × 92.0 × 248.0 mm | 80.3 × 89.4 × 245.3 mm |
| Modeled component groups | 159 | 105 |

Q eliminates 14 net assembly screws, 18 nuts, eight washers and six loose spacers. The reported CAD bounds are 12.7 mm wider, 2.6 mm shallower and 2.7 mm shorter than P3; it is not uniformly smaller. Curved-face bounding boxes can be conservative. These dimensions exclude retained projecting hardware and are not an installed swept envelope.

## Side-wall revision

Q2 removes both broad internal moving uprights. Compact pivot/stop ears grow from the right wall with radiused roots; separate low left-wall tabs retain the spring-anchor adjustment slots. The hinge axis, bushings, fixed bridge, spring endpoints, motor and axle mounts remain in the same positions. The spring slots now have closed upper ends. The virtual section is a viewing aid; the actual left wall and spring tabs are present in the machined body.

Compared with Q1, the body loses 54.5 g of aluminum. The load path now uses the enclosure side wall between each pivot ear and the floor. Saved checks confirm continuous CAD material there and clear central openings; they do not establish wall stiffness, stress concentration, fatigue life or a load rating. The thin local bushing lands remain a supplier/structural review item. Preserve Q1 at `rev-q1-softened-edges`; the comparison's left model uses its unchanged physical geometry and native file, with a matching virtual wall section to keep spring anchors visible.

## Recommendation and cost

The machined version is useful if fewer joints, a unified appearance and easier bench assembly justify its mass and machining cost. Keep P3 as the lighter baseline. This first machined version is **not a demonstrated value-engineering saving**: roughly 0.82 kg more custom aluminum remains in the mechanism, and a large fraction of each bounding billet must be removed. Deep pockets, several machining directions, bore finishing and thin-cover workholding are likely price drivers. That is a manufacturing inference, not a vendor quote. There is no defensible delivered total yet, and no supplier upload or order was performed.

The one newly linked fastener candidate is a $6/100-pack M4×10 DIN7991 screw; this does not establish net fastener-pack savings. Retained stock prices/availability come from the prior audit. Compare actual three-part CNC quotes including finishing and freight against the retained flat-part package before choosing fabrication. A machined body with a formed sheet cover could reduce machining effort, but is not the design delivered here.

## Loads and service

The tire reaction reaches the floor through two stock bearing posts; motor torque reaches it through the stock motor clamp. Integral side-wall pivot supports transfer these loads through the pivots and springs to the fixed bridge, two stock pipe clamps and original swiveling housing. The cover is not the primary support.

Added moving mass is approximately 0.665 kg relative to P3, using modeled materials. Adding that change to the prior assumed 1.2 kg moving mass gives 1.865 kg; this is not measured. The conditional spring target rises to 21.12 N each (1.858 Nm combined). Spring force at the actual extension, traction, housing grip and overload behavior remain untested.

The cover lifts off on the bench after detaching the moving module. Hinge-pin access slots allow the sampled withdrawal path. In the viewer, **Cover OFF** creates a virtual near-wall section; it is not a physical removable wall or proof of in-situ lid removal.

## Validation and limits

Saved reports: [CAD/STEP and motion](output/verification.json), [mounting-seat continuity](output/support_checks.json), [mass and sampled service paths](output/comparison_metrics.json), and [delivery consistency](output/delivery_checks.json). They record their own scope; CAD validity does not establish machinability, load capacity or physical operation.

Open release conditions include the discontinued/undimensioned pipe-clamp connection, inherited short pivot-thread retention stack, CNC supplier/tooling approval, finished bushing fits, cover screw corrosion finish, cable-gland and wire access, actual site/load/travel, spring calibration, heat/dust performance and protected end-limit/jam/runtime controls. Q resolves the former marginal bearing-bolt insertion by changing the floor grip to give 4 mm nominal engagement; it does not resolve those unrelated issues. No FEA, environmental test, working controls or physical proof is claimed.

See [MANUFACTURING.md](MANUFACTURING.md) before using the individual STEP files. The three-part archive is a **machining review package**, not an approved production order. Previous CAD milestones are retained in Git; this comparison is on `codex/sidewall-pivots-q2`.
