# Rev Q6 — enclosure-integrated wheel bearings

Two sealed flanged bearings now seat directly in one integral boss in the enclosure. Both are on the motor side of the wheel. The axle projects beyond them; there is no outer bearing post. Short shoulder screws seat in the fixed bridge, removing the former external pivot spacer/nut stacks.

[Interactive Q4/Q6 comparison](http://127.0.0.1:8775/output/comparison.html) · [Q6 only](output/motion_review.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [Assembly STEP](cad/transom_machined_rev_q.step) · [Parts list](PARTS_LIST.md) · [Dated purchase budget](PRICING.md) · [Machining notes](MANUFACTURING.md) · [Research](audit/FIT_AUDIT.md)

| Metric | Preserved Q4 | Q6 |
|---|---:|---:|
| Nominal housing length × width | 215.5 × 71 mm | 192.5 × 71 mm |
| Custom finished aluminum mass | 868.1 g | 823.6 g |
| Pivot shoulder length | 20 mm | 10 mm |
| Stock axle length | 80 mm | 60 mm |
| Modeled component groups | 105 | 93 |
| Custom machined pieces | 3 | 3 |

The housing is 23 mm shorter and uses 44.6 g (5.1%) less custom aluminum. These are CAD values, not measured weight or a CNC price quote. The motor moves 12.35 mm rearward from Q4 to accommodate the bearing pair; the shorter nose more than offsets this in overall housing length. The rear enclosure boundary stays fixed. Width, floor/side wall thickness and stock pipe-clamp positions are retained.

## Q6 fit corrections

The stock cable gland now screws into an M12x1.5 tapped rear entry, eliminating its inaccessible internal nut. The entry moved to X=-12.5,Y=-104.5; its conservative envelope clears the motor by6.59mm. Both contact-side stop slots gain2degrees of inward travel to accommodate the inferred pulley diameter range. See [fit audit](audit/FIT_AUDIT.md), [machine-readable checks](output/fit_audit.json), and [Rev B electronics work](../../controls/rev-b/BOARD_DESIGN.md). Q5 is preserved at tag `rev-q5-integral-bearings`; PRICING.md remains a historical Q5 budget, not a Q6/control-board quote.

## Actual support and retention

Wheel load passes through the shaft, two bearings, integral saddle, enclosure floor/walls and two sidewall pivots/springs into the fixed bridge and pipe clamps. The flexible coupling transmits motor torque and supplies one light axial stop; it is not a radial wheel support. Bearing flanges face outward and seat against opposite saddle faces. The wheel hub and coupling capture the shaft/bearing stack through 2 mm inner-ring spacers. Set 0.10–0.20 mm measured endplay; do not preload the bearing pair or coupling.

The 19H7 through-bore is accessible from a 25.4 mm nose port with drivetrain removed. A stock Heyco plug closes the port. Its snap fingers are represented by a conservative envelope, not exact manufacturer CAD. The two integral pivot bosses have M5 taps and shoulder registers. The screw heads remain accessible from the wheel side; 17 mm withdrawal frees each screw. Their shoulders bottom against the stationary bridge, leaving 0.30 mm nominal freedom at the moving bushings.

## Validation and limits

[Assembly/export/motion checks](output/verification.json), [support checks](output/support_checks.json), [drivetrain checks](output/drivetrain_checks.json), [mass/service checks](output/comparison_metrics.json), and [delivery integrity](output/delivery_checks.json) are tied to the saved native SHA. Geometry checks do not establish physical strength.

The overhung wheel is the key tradeoff. The conservative 5 mm circular-core shaft screen gives about 302 MPa bending and 0.192 mm wheel-centre deflection at an assumed 150 N radial load; including 1.35 Nm torque gives about 317 MPa equivalent stress. At 50 N, those become about 101 MPa bending and 0.064 mm deflection (138 MPa equivalent with the same torque). The actual 6 mm D section is larger, but stainless alloy/yield/fatigue strength is unspecified. **No load capacity or fatigue life is established. Before fabrication release, qualify the shaft at the measured spring/contact load or revise its material/diameter.** The 150 N case is a sensitivity screen, not an operating rating.

The benchmark bearings have a published static rating; the load split is checked, but bearing flange strength, installed fits, temperature-dependent clearance, boss/root fatigue and axial clamp grip remain unqualified. C01 is still an obsolete stock-clamp placeholder and must be replaced by a dimensioned purchasable clamp. Existing control/jam/runtime/end-limit, spring-calibration, cable-gland and surrounding-site measurement gates remain. This revision is a complete comparative CAD/BOM package, **not a fabrication release**.

## Purchasing and cost

Every BOM row has a supplier or service link. Selected SMB bearings are quote-only; the US AMPEC alternative is listed in the research notes with its remaining flange-fit confirmation. The plug was listed at $0.16 each before shipping/tax. There is no new delivered total and no claimed CNC savings: precise bearing boring and additional setups may offset material savings. The matching STEP archive is for supplier review, not checkout.
