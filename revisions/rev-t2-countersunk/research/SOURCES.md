# Rev T2 supplier sources — 16 October 2026

Retained stock parts/prices:[T1 sources](../../rev-t1-floor-bearing/research/SOURCES.md)
and preserved [procurement ledger](../../../procurement/2026-10-16/purchase_ledger.json).
New exact-variant fields are saved in [countersunk_hardware.json](countersunk_hardware.json).

- [BelMetric M4 flat heads](https://belmetric.com/m4x0-7-flat-head-cap-screw-a2-stainless-iso-10642/):
  SF4X20SS DIN7991,$0.18;SF4X12SS DIN7991,$0.14. The family URL says ISO10642,
  but saved exact-variant fields say DIN7991;select these exact SKUs.
- [BelMetric M5 flat heads](https://belmetric.com/m5x0-8-flat-head-cap-screw-a2-stainless-iso-10642/):
  SF5X70SS DIN7991,$0.92,70mm overall length including head.
- [Solid finishing washers](https://belmetric.com/finish-washer-stainless/):
  WFNSH4SS11OD/4.5ID/8cup/2.5high,$0.32;WFNSH5SS14OD/5.5ID/10cup/3high,$0.42.
  Supplier describes90°seat,solid stainless303. Exact manufacturer STEP files
  are archived here and used in the native assembly. Their modeled cup angles
  differ from the textual90°seat claim;checks establish nominal support/head
  clearance and rim seating,not contact-area/preload certification. Verify
  actual selected DIN7991 head seating on receipt;no invented tolerance rating.
- [SendCutSend countersinking](https://sendcutsend.com/services/countersinking/):
  0.125inch minimum material,max depth60%of thickness,90°metric,±0.015inch
  process accuracy. Requests minor holes only in upload files and selection
  of countersinking separately;default holes may be resized. T2 quote STEP
  follows that rule;finished-reference STEP/native retain the four countersinks.
  Confirm4.8mm minor/8.2mm major,depth/direction in actual configuration.
- [Countersink/bend guidance](https://sendcutsend.com/blog/countersink-design-best-practices/):
  countersinking precedes bending;major circle must clear die zone. New check
  uses all four actual8.2mm majors. Actual sequence/tool access remains preflight.

All new hardware joins the existing BelMetric order.26 stock purchase lines and
61 required pieces remain. Listed stock subtotal$149.39,$1.65 aboveT1,excluding
shipping,tax and custom fabrication. Four countersinking operations add unquoted
supplier work. No order,account access,cart mutation or shipping guarantee.
