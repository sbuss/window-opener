# Procurement VE1 — lower-cost purchasing, unchanged T8.1 mechanism / M2 circuit

24 October 2026 · delivery ZIP 94131 · no purchases made.

**Current stock parts: $428.13. With confirmed shipping and estimated tariffs: $521.77, before tax, McMaster shipping, metal fabrication and printing.** The comparable previous figure was $624.11. Reduction: **$102.34 / 16.4%, before any change in McMaster freight**. McMaster freight is intentionally unconfirmed at the user's instruction; the added wire spools could increase that vendor's shipping. Do not describe this as a fully delivered price or guaranteed net saving.

[Current complete buying list](../BUYING_LIST.md) · [Buying CSV](../purchase_ledger.csv) · [DigiKey import](../digikey_import.csv) · [Verification](verification.json).

## Changes actually applied

|Change|Previous merchandise / freight|New merchandise / freight|Reduction before tariffs|
|---|---:|---:|---:|
|50 conductor-ft 16 AWG power wire|$36.40|$16.41|$19.99|
|125 conductor-ft 22 AWG signal wire|$58.58|$16.82|$41.76|
|Two heat-shrink purchases with independent packages|$7.65 + $33.96|$3.12, sharing main shipment|$38.49|
|Identical Pololu2991, direct vendor route|$44.95 + $9.95|$44.95 + $6.45|$3.50|
|DigiKey tariff estimate|$29.69|$31.09|-$1.40|

Stock merchandise decreases $66.28; known freight decreases $37.46; tariff estimate increases $1.40. Net comparable reduction $102.34. All seven existing fulfillment groups remain, with no extra vendor added. The new wire travels in the existing McMaster order. The driver has been removed from DigiKey and remains quantity1 in the direct Pololu cart.

## Exact replacement configurations

Two ordering corrections accompany the substitutions: C_TUBE is entered as **quantity25 feet at$1.02/ft**, matching the actual cart; D05 now links to ServoCity's current replacement page for the already-selected1614-0016-0006. Neither changes the quantity of material or mechanical interface.

- **W16:** [McMaster8054T16](https://www.mcmaster.com/8054T16/), choose **Black, 50ft, quantity1**: $16.41. Stranded26/30 tinned copper,16AWG,0.09in/2.286mm nominal OD, UL1007/1569, VW-1; -40to220F (-40to104.4C).
- **W22:** [McMaster8054T13](https://www.mcmaster.com/8054T13/), choose **Black, 100ft, quantity1**: $12.91.
- **W22_RESERVE:** same8054T13 family, choose **White, 25ft, quantity1**: $3.91. Both22AWG variants are7/30 stranded tinned copper,0.06in/1.524mm nominal OD, UL1007/1569, VW-1; -40to220F. McMaster's cart displays the family SKU plus the separate color/length; those selections are part of the purchase specification.
- **HS1:** [QualtekQ2-F-RK1-1/8-01-6IN-28 / DigiKeyQ2F5-KIT-ND](https://www.digikey.com/en/products/detail/qualtek/Q2-F-RK1-1-8-01-6IN-28/1692269), quantity1 refill pack: $1.51;28six-inch pieces/14ft total.
- **HS2:** [QualtekQ2-F-RK1-1/4-01-6IN-20 / DigiKeyQ2F7-KIT-ND](https://www.digikey.com/en/products/detail/qualtek/Q2-F-RK1-1-4-01-6IN-20/1692271), quantity1 refill pack: $1.61;20six-inch pieces/10ft total. [Manufacturer Q2-F sheet](https://www.qualtekusa.com/Catalog/Shrink_Tubing/PRODUCT-PDF/Q2F.pdf) specifies2:1 shrink, -55to135C operation,125C approvals, VW-1 and600V. Original nominal tubing diameters are retained. Size to actual splice, not only wire gauge: recovered maximumIDs1.6/3.2mm.
- **DRV1:** [Pololu2991 direct](https://www.pololu.com/product/2991), quantity1: $44.95; residential94131 USPS Ground Advantage quote$6.45. Same electrical driver, not a substitute board.

## Fit, heat and electrical checks

Wire gauges and total lengths are unchanged, so the M2 current/drop assumptions are retained. Using conservative nominal16AWG copper resistance, the40ft motor loop is about0.186ohm at60C:0.372V drop at2A and1.35V at the prior7.27A startup sensitivity. This substitution does not claim a faster stroke or new motor torque reserve. The10A fuse, current-limit resistor and endpoint logic remain unchanged.

The two2.286mm and four1.524mm insulated conductors occupy about20.1% of the existing9.906mm-ID conduit by nominal cross-sectional area. All three replacement spools are ordinary stranded lead wire. Retain the large protected service loop; no continuous-flex or cable-chain life rating is claimed. The former full-length lamp cord / jacketed alarm cable idea was not adopted: the cheapest lamp cord was out of stock to94131, and thicker jackets would complicate the existing entry/fill.

104.4C wire and125C-approved heat shrink exceed the motor's existing60C ambient maximum, but do not qualify the complete opener for140F sunroom operation. Existing below55C case/air commissioning criterion and shaded controller/supply location remain. Delivered tubing must grip/cover each actual joint; generic nominal sizes do not establish every splice's fit.

No mechanical geometry, native FreeCAD model, DXF, STEP, STL or supplier ZIP is changed. Motor, wheel, clamps, hinge, spring and base-hole interfaces remain the released T8.1 design. Existing physical grip/alignment/limit/overrun/hot-soak checks and supplier bend/tool preflight remain necessary.

## Actual basket evidence

- [Revised DigiKey shipping checkout](evidence/digikey-shipping.txt), [screenshot](evidence/digikey-shipping.jpg):19lines / $143.72 merchandise; $8.49 main shipment plus$16.90 Winco; $31.09 tariff; $15.08 estimated tax; **$215.28 checkout estimate**. No independent heat-shrink packages remain.
- [Revised McMaster cart](evidence/mcmaster-revised-cart.txt):11lines / **$134.85 merchandise**, including the three configured spools. No payment or terms acceptance; no shipping estimate fabricated and no quote email sent.
- [Pololu direct cart](evidence/pololu-direct.txt):one2991 / $44.95 and$6.45 residential94131 shipping.
- [16AWG specifications](evidence/mcmaster-power-wire.txt), [22AWG specifications](evidence/mcmaster-signal-wire.txt), [heat-shrink package](evidence/qualtek-quarter-inch-pack.txt).
- ServoCity$11.99, AndyMark$9.52 andBelMetric$9.20 freight retained from the [same-basket destination quotes](../shipping-94131/QUOTES.md). Those baskets are unchanged.

The prior $494.41 live stock baseline is reconstructed from the preserved original ledger using the two observed wire-price updates, not the old $495.96 printed allowance. Original quote evidence remains unchanged except for a superseded notice. No personal recipient, street address, email or telephone is saved here.

## Reproduction

Run `python3 procurement/2026-10-24/value-engineering/build_list.py` to regenerate current JSON/CSV/Markdown/HTML purchasing artifacts and the M2 purchasing BOM. The older T8 purchasing builder now applies this overlay after its mechanical baseline; it cannot silently restore the costly wire/package purchases. Run `python3 procurement/2026-10-24/value-engineering/verify.py` for targeted arithmetic, import-list, wire and source/output consistency checks. No CAD regeneration is required for this purchasing-only revision.
