# Rev Q1 — machined housing comparison

The moving body combines the tray, side walls, pivot webs and motor/bearing pedestals into one 6061 part. A separate fixed bridge attaches to stock pipe clamps; a stepped cover closes the top with four screws. The purchased motor clamp and bearing posts remain. Rev P3 is preserved unchanged. Q1 adds a 2 mm radius around the body’s outside bottom perimeter, a 0.5 mm radius on the cover’s exposed upper perimeter, and 1 mm radii on the bridge perimeter. Internal floor junctions and functional seating faces remain flat; the original Q milestone is preserved as `rev-q-machined-study`.

[Interactive P3/Q1 comparison](http://127.0.0.1:8775/output/comparison.html) · [new model only](http://127.0.0.1:8775/output/motion_review.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [assembly STEP](cad/transom_machined_rev_q.step) · [parts list](PARTS_LIST.md) · [machining notes](MANUFACTURING.md)

| Comparison | P3 flat panels | Q machined |
|---|---:|---:|
| Custom installed pieces | 11 | 3 |
| Calculated custom-part mass | 0.514 kg | 1.384 kg |
| Custom-part envelope, X × Y × Z | 67.6 × 92.0 × 248.0 mm | 80.3 × 89.4 × 245.3 mm |
| Modeled component groups | 159 | 105 |

Q eliminates 14 net assembly screws, 18 nuts, eight washers and six loose spacers. It is 9.4 mm wider, about 2.6 mm shallower and 6 mm shorter in this custom-part envelope; it is not uniformly smaller. These dimensions exclude retained projecting hardware and are not an installed swept envelope.

## Recommendation and cost

The machined version is useful if fewer joints, a unified appearance and easier bench assembly justify its mass and machining cost. Keep P3 as the lighter baseline. This first machined version is **not a demonstrated value-engineering saving**: roughly 0.88 kg more custom aluminum remains in the mechanism, and a large fraction of each bounding billet must be removed. Deep pockets, several machining directions, bore finishing and thin-cover workholding are likely price drivers. That is a manufacturing inference, not a vendor quote. There is no defensible delivered total yet, and no supplier upload or order was performed.

The one newly linked fastener candidate is a $6/100-pack M4×10 DIN7991 screw; this does not establish net fastener-pack savings. Retained stock prices/availability come from the prior audit. Compare actual three-part CNC quotes including finishing and freight against the retained flat-part package before choosing fabrication. A machined body with a formed sheet cover could reduce machining effort, but is not the design delivered here.

## Loads and service

The tire reaction reaches the floor through two stock bearing posts; motor torque reaches it through the stock motor clamp. Integrated webs transfer these loads through the pivots and springs to the fixed bridge, two stock pipe clamps and original swiveling housing. The cover is not the primary support.

Added moving mass is approximately 0.720 kg relative to P3, using modeled materials. Adding that change to the prior assumed 1.2 kg moving mass gives 1.920 kg; this is not measured. The conditional spring target rises to 21.18 N each (1.864 Nm combined). Spring force at the actual extension, traction, housing grip and overload behavior remain untested.

The cover lifts off on the bench after detaching the moving module. Hinge-pin access slots allow the sampled withdrawal path. In the viewer, **Cover OFF** creates a virtual near-wall section; it is not a physical removable wall or proof of in-situ lid removal.

## Validation and limits

Saved reports: [CAD/STEP and motion](output/verification.json), [mounting-seat continuity](output/support_checks.json), [mass and sampled service paths](output/comparison_metrics.json), and [delivery consistency](output/delivery_checks.json). They record their own scope; CAD validity does not establish machinability, load capacity or physical operation.

Open release conditions include the discontinued/undimensioned pipe-clamp connection, inherited short pivot-thread retention stack, CNC supplier/tooling approval, finished bushing fits, cover screw corrosion finish, cable-gland and wire access, actual site/load/travel, spring calibration, heat/dust performance and protected end-limit/jam/runtime controls. Q resolves the former marginal bearing-bolt insertion by changing the floor grip to give 4 mm nominal engagement; it does not resolve those unrelated issues. No FEA, environmental test, working controls or physical proof is claimed.

See [MANUFACTURING.md](MANUFACTURING.md) before using the individual STEP files. The three-part archive is a **machining review package**, not an approved production order. Previous CAD milestones are retained in Git; this comparison is on `codex/softened-edges-q1`.
