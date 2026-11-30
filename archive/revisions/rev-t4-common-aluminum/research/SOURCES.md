# Rev T3 supplier sources (includes preserved T2 hardware evidence) — 16 October 2026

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
$149.39 and61 pieces were the preserved T2 baseline. That was$1.65 aboveT1. Final T3 replaces cover hardware as specified below. Earlier listed stock subtotal$149.39,$1.65 aboveT1,excluding
shipping,tax and custom fabrication. Four countersinking operations add unquoted
supplier work. No order,account access,cart mutation or shipping guarantee.

## T3 top enclosure hardware — checked2026-10-16

- goBILDA [1502-0006-0050](https://www.gobilda.com/1502-series-4mm-id-spacer-6mm-od-5mm-length-4-pack/):aluminum4ID6OD5mm,$1.94/4pack;need2. One new size in the existing vendor basket.
- Existing BelMetric SF4X12SS DIN7991 screws:$0.14each;T3 needs4total versus2 inT2. Existing WFNSH4SS:$0.32each;need4total versus6. Old M4×20qty12→8;ordinary M4nutqty12→6.
- [SendCutSend sheet-metal tapping](https://sendcutsend.com/services/tapping/):5052/bending supported;M4×0.7 prep hole3.41mm. Tapped holes near bends must clear half-die width. Checkout resizes/configures tapped holes;verify exact preview. New bend/tapping cost not quoted.

Final T3 uses no M4×25 screws,flange nuts or2mm lower sleeves. Earlier
research/top_cover_hardware.json and NFF4SS.step are rejected-candidate
reference evidence,not selected BOM parts. Listed stock is$149.65 versus
T2$149.39 before shipping/tax/fabrication;no order placed.

## T3.1 sleeve order consolidation —2026-10-16

[McMaster92871A063](https://www.mcmaster.com/92871A063/):$3.84each,18-8
stainless,ASTM A582;20mm length and8mmOD,both±0.13mm;5.3mmID,+0.3/-0.
Verified on the live exact product page. Replaces MouserRAF M0609-5-SS
($2.42) with identical nominal geometry. Unit premium$1.42;separate Mouser
mechanical order eliminated. Delivered savings not quoted. Native CAD
geometry/reference identification is frozen;currentH11 overrides purchase
source only. Evidence saved in sleeve_purchase_override.json.
