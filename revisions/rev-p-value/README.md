# Rev P3 — supplier audit of the value-engineered design

This is the revised CAD and fabrication package, with Rev O preserved. [Interactive comparison](output/comparison.html) · [FreeCAD](cad/transom_value_rev_p.FCStd) · [assembly STEP](cad/transom_value_rev_p.step) · [linked BOM](PARTS_LIST.html) · [cutting ZIP](sendcutsend/Rev_P_SendCutSend.zip) · [drawings](DRAWINGS.html) · [assembly](ASSEMBLY.md).

## Supplier audit (P3)

[Audit and evidence](../../research/interface-audit-2026-10-14/README.md) · [Every BOM row](../../research/interface-audit-2026-10-14/parts_audit.csv) · [Motor drawing check](output/motor_drawing_checks.json). The manufacturer motor drawing is now archived: the front boss is corrected from2 to6mm projection and the output D-flat from9.5 to12mm. The corrected boss has3mm nominal coupling clearance. Earlier models and cut contours are preserved. Two broken supplier links are repaired; electrical enclosure height, terminal wire range and stock warnings are corrected.

**This audit is not a fabrication release.** The discontinued CADDY clamp needs a stock replacement with a compatible mounting connection. No custom precision clamp is required; adapt the bracket to the chosen standard fitting. The pivot has no nominal thread protrusion beyond its washer/nyloc stack. Bearing bolts have negligible reserve to the modeled full-thread span. These are design/supplier issues, not a request for the user to buy a caliper. Manual controls lack a motor-jam cutoff and timeout. The audit records these separately from physical grip/traction and endpoint commissioning.

SendCutSend now offers [CNC machining in6061 aluminum](https://sendcutsend.com/services/cnc-machining/). A small adapter is an available fallback, not a selected or quoted part. Their standard±0.005in tolerance alone does not establish an8H7 bearing seat.

## Housing-clamp representation correction (P2)

The former simplified housing clamp contained a1.313mm air gap between its ring and mounting boss. Both clamps now show a continuous attachment and closure webs. This represents the purchased clamp’s factory-welded mounting nut; it is **not vendor CAD, a custom weldment drawing or verified fit**. The35mm seating offset, nut shape/depth and closure geometry remain assumed. Connectivity checks catch disconnected solids inside this part; collision checks alone did not. Exact stock-part geometry remains a fabrication dependency. Prior P1 is preserved at `rev-p1-motor-mount-contact`.

## Motor-mount correction (P1)

The inherited motor clamp was inverted, leaving its feet above the motor rather than seated on the spacers. The current model restores the supplier orientation. Both feet now contact their10mm spacers; motor/shaft alignment, BOM quantities and all cutting contours are unchanged. [Contact checks](output/motor_mount_checks.json) verify seating at all six drivetrain feet, hole alignment and screw engagement, and reject the former inverted orientation. The earlier model is preserved at Git tag `rev-p-value-prototype`.

## Implemented

- Two internal extension springs replace the Lee torsion springs and their mandrels/long reaction sleeves. They run beside the drivetrain instead of crossing its shaft. Moving-eye slots provide independent preload adjustment.
- 20mm stock shoulder screws replace40mm screws; only one8mm spacer and one0.5mm shim remain at each pivot. Existing igus bushings, separated pivots and release stops stay.
- Fixed ears and moving ribs are recut to match the new pins, spring path and clearance. The other flat panels, drive and overall outer shell stay the same.
- Two small PCB mounting kits replace the380-piece assortment. The BOM includes every changed pin, spacer, washer and nut quantity.

The hardware-store hinge proposal was rejected: its mounting geometry/capacity was not documented. A dimensioned industrial hinge costs more and requires additional mounting surfaces, so it is not adopted merely to claim a hinge conversion. A folded tray remains unattractive without an actual cheaper quote; this release uses the already developed flat joints. These are deliberate decisions, not unimplemented substitutions in the shopping list.

## Cost

The priced purchase substitutions reduce their subtotal by **$39.90**: $25.95 in spring/spacer purchases plus $13.95 in PCB mounts. This is NOT a net delivered saving: shoulder-screw prices, changed fastener packs, cutting, tax and freight remain unquoted. See [exact arithmetic](output/cost_changes.json). Springs alone fall from$27.60 to$10.98 for the pair. No new total is invented from the earlier$400–600 allowance.

## Engineering / fabrication status

The generator, native model, assembly export, nine individual DXF/STEP masters, quantities, drawings, cutting ZIP, BOM and comparison viewers describe the same Rev P design. Checks cover native/STEP agreement, closed DXF contours, changed hardware interference, spring envelopes, release motion, site sweep, stop contact, adjustment range and BOM inventory. See [geometry checks](output/verification.json), [adjustment checks](output/adjustment_checks.json), [load screen](output/load_screen.json) and [delivery checks](output/delivery_checks.json).

The prior digital prototype is preserved, but the P3 supplier audit found additional release blockers listed above. **Do not order the full cut set or the discontinued C01 based on this package.** The inherited clamp boss offset35mm and thread depth remain assumptions. Actual load/traction, endpoint brackets/flags, cable sweep and controls must be commissioned. New springs require force calibration because the supplier publishes travel/max load but not a force curve. The assembly guide gives an approximate2L-water method that does not require a scale. No cutting order should precede these fit gates.

The shaded metal enclosure is for sun/coarse dust exposure; it is not sealed or IP-rated. Spring steel and bearings need inspection in humidity. Manual electrical controls remain in the separate stock box; the control specification now explicitly identifies the missing stalled-motor protection. Smart firmware is still a separate, unimplemented stretch goal.

## Rebuild

Run FreeCAD's bundled Python for `cad/build_fabrication.py`, `cad/verify_fabrication.py`, `cad/check_stops.py`, `cad/check_motor_mount.py`, `cad/check_clamp_connectivity.py`, `cad/check_motor_drawing.py` and `cad/check_adjustment.py`. Run the bundled general Python for `research/analyze_value.py`, `research/build_bom.py`, `build_review.py`, `research/package_delivery.py` and `research/verify_delivery.py`. Run root `research/verify_exports.py` with FreeCAD Python. The generator is the editable source; `parameters.json` records the generated settings. Preserve native GUI edits before regenerating. `serve_review.py` serves the comparison on127.0.0.1:8774.

No purchases, supplier uploads or remote push were made. Source, outputs and validation are kept in local Git.
