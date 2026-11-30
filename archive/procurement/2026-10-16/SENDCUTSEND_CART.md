> Superseded by the corrected [T5 cart and supplier review](../../revisions/rev-t5-supplier-fit/SUPPLIER_REVIEW.md). The historical partial cart below is preserved as the original failure record. Final T5 four-part subtotal$99.36,saved cartC9756329;no purchase.

# T3 SendCutSend cart configuration — 2026-10-16

The user requested configuration of their existing uploaded T3 files. No purchase was made. The common-aluminum T4 experiment is on hold, not a released fabrication package.

|Part|Material|Quantity|Configured operations|Displayed price|State|
|---|---|---:|---|---:|---|
|S02_rear_hanger.step|0.125-inch 304 stainless|1|Sheet cutting + one detected 93-degree bend; no coating/finish|$21.39|Added to cart|
|S03_front_plate.step|0.125-inch 6061-T6|1|Flat sheet cutting; no added services/finish|$5.29|Added to cart|
|S04_keeper.step|0.125-inch 6061-T6|1|Flat sheet cutting; no added services/finish|$3.08|Added to cart|
|S01_base.step|0.187-inch 5052-H32|1|Five detected 90-degree bends + two M4x0.7 taps selected; countersinks not applied|$61.50|Configuration draft; not added to cart|

## Base blockers observed in the supplier configurator

Two base bends are marked `Relief Insufficient`. Advancing opens a waiver stating possible cracking/deformation and no refund/remake; declined with `NEVERMIND`. No waiver accepted. The base was not added to the cart, and its in-progress settings may need re-entry after revision.

The countersink menu offers fixed major/minor/angle presets. Intended geometry is 8.2mm major / 4.8mm minor / 90 degrees, depth1.7mm, underside on four floor holes. No matching preset was offered. Closest metric-looking option was 0.315 / 0.164 / 90 degrees (8.001 / 4.1656mm); it was not selected because it changes both diameters. Six4.8mm holes exist in total, so applying a group setting would also affect the two hinge holes incorrectly. A revised supplier-compatible definition and recheck are needed, or a separately accepted custom operation. Do not order the current base by accepting the relief waiver.

## Verified cart

The three saved items total $29.76. The UI currently shows $5 shipping and $34.76 total, before the missing base and without completed shipping/billing fields; this is not a delivered project quote for94131. Sum of displayed individual part prices including the draft base is $91.26, excluding the unresolved countersinks, taxes and final shipping. Supplier pricing may change after corrections/order grouping.

Evidence: [cart](sendcutsend-cart.png), [base service draft](sendcutsend-base-draft.png). Current T3 native and exports were not modified. Cart tab left open for the user. No messages were sent to supplier support.
