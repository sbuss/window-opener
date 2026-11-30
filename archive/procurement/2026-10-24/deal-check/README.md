# Delivered-price deal check — 24 October 2026

ZIP 94131. No purchases. Exact-part sourcing comparison; no CAD, circuit or manufacturing changes.

**Keep the current VE1 orders for now: $428.13 stock merchandise, $62.55 confirmed freight and $31.09 estimated tariffs = $521.77.** Tax, McMaster freight, custom metal and printing remain additional. This is the lowest established comparable subtotal among the routes checked, not a claim that every possible seller has been exhausted. McMaster freight remains unconfirmed at the user's instruction.

## Power supply: compare the same GST120A12-R7B

All rows below refer to the existing 12 V / 8.5 A supply with the four-pin locking output. A different connector or a 6 A supply is not an equivalent purchase.

| Seller | Part plus stated tariff | Shipping | Assessment |
|---|---:|---:|---|
| DigiKey, existing order | $44.70 + $15.43 = $60.13 | Shares the existing $8.49 electronics shipment | Retain; removing it does not remove the rest of that shipment. |
| [Newark 44AC5108](https://www.newark.com/mean-well/gst120a12-r7b/adaptor-ac-dc-12v-8-5a/dp/44AC5108) | $49.78, duties included | Cart shows $9.99; total $59.77 before tax | Only $0.36 less, adds a supplier; UK stock. Cart quote is not a destination-specific final checkout. |
| [TME](https://www.tme.com/us/en-us/details/gst120a12-r7b/desktop-power-supplies/mean-well/) | **Live US page $61.46**, duties included | [Published US rate](https://www.tme.com/us/en-us/how-to-buy/7227/means-and-cost-of-transport/) $14.90 up to 3 kg, subject to actual/dimensional weight | $76.36 indicative before tax, not a verified 94131 quote. Already $1.33 above DigiKey before adding any freight. Reject supply-only route. |
| [Jameco 2223582](https://www.jameco.com/z/GST120A12-R7B-Mean-Well-12-Volt-8-5-Amp-102-Watt-Regulated-Switching-Table-Top-Power-Supply_2223582.html) | $44.70 plus listed 21% = $54.09 | Not quoted | Must ship for less than $6.04 to beat DigiKey's incremental supply cost. No pickup trip assumed. |
| [Mouser](https://www.mouser.com/en/ProductDetail/MEAN-WELL/GST120A12-R7B?qs=V113mesSgrh933VDppKE3w%3D%3D) | $44.70 plus possible 30% = $58.11 | Not quoted | Only $2.02 freight allowance before it costs more than DigiKey. |
| [TRC](https://www.trcelectronics.com/collections/product-with-china-tariff/products/mean-well-gst120a12-r7b) | $57.27, tariff included | Not quoted | Only $2.86 freight allowance. |

The original $9.90 TME shipping search result was stale: the current US policy says $14.90. It is not used as a saving. Newark's basket visibly confirms one supply, $49.78 subtotal, $9.99 shipping, $59.77 total before tax. No address/contact details were transmitted to either new merchant.

**Live-price correction:** the TME page subsequently passed security verification without interaction. Its quantity-one US price is $61.46 with duties included, with 1,445 units displayed in stock. This supersedes the cached $44.71 listing and the former $59.61 indicative delivered calculation. See [live price evidence](evidence/tme-live-price.txt) and [screenshot](evidence/tme-live-price.jpg). No user verification or checkout action is needed to reject this supply-only route.

## Combined orders and other large items

- **Newark limit switches do not help consolidation:** [exact D2VW-01L2-1MS / 35K4490](https://www.newark.com/omron-electronic-components/d2vw-01l2-1ms/micro-sw-roller-lever-spdt-100ma/dp/35K4490) is $22.32 each including duties, versus the current DigiKey $12.31 each before its tariff. [RS](https://us.rs-online.com/product/omron-electronic-components/d2vw-01l2-1ms/70175527/) is $27.55 each. Retain the two sealed, gold-contact, microload switches; do not silently substitute the silver-contact motor-current variant.
- **TME combined electronics order has no established saving.** Its supply-only route is now rejected using the live price above. Exact limit-switch price breaks and the Hammond box's stock previously differed across cached pages, so those cached listings are not sufficient to release a combined order. No combined cart quote or saving is claimed.
- [Newark's exact FHAC0001ZXJ fuse holder](https://www.newark.com/littelfuse/fhac0001zxj/fuse-holder-in-line/dp/56P4171) is $7.74 including duties. A combined supply/holder order could improve the small Newark difference, but still adds a supplier; a revised destination-specific checkout and updated DigiKey tariff would be needed before release. It is not included in a claimed new total.
- **Pololu driver:** retain the same [2991 direct](https://www.pololu.com/product/2991), $44.95 + $6.45 quoted shipping. DigiKey marketplace is $44.95 + $9.95; the $3.50 direct saving is already applied in VE1. A cheap H-bridge without the M2 current-limit/braking behavior is not a drop-in deal.
- **Hinge:** [Winco's own shipping policy](https://www.jwwinco.com/en-us/service/shipping-info/shipping-information) also charges $16.90 for small parcels. Buying direct does not eliminate the current marketplace freight. EU prices and German delivery promises are not US delivered quotes. Retain exact 30 x 30 mm hinge / 18 x 18 mm hole pattern.
- **Motor and drive hardware:** retain the current ServoCity group ($86.85 + $11.99 freight), preserving the validated motor envelope and shaft/mount interfaces. The wheel/hub remain AndyMark ($9.20 + $9.52 freight). No verified identical-part route combines these shipments more cheaply.
- **Wire and fasteners:** retain McMaster's three configured spools ($33.23 total, same gauges/lengths and heat ratings) within its existing $134.85 merchandise basket, and the BelMetric order ($8.56 + $9.20 freight). Pack quantities and existing purchases matter more than a low per-screw search price. No additional McMaster quote request was sent.

## Decision and remaining quote limitation

VE1 already removes $102.34 from the prior comparable basket, before any change in McMaster freight. This pass has **not established another meaningful delivered saving**. Retain its exact BOM and imports; do not replace a verified quote with a cheaper-looking search price. TME is accessible again, but the live supply price removes its apparent supply-only advantage. No further user security-verification action is pending, and no new total or combined-order saving is claimed.

Original 94131 quotes and VE1 evidence remain preserved in [shipping-94131](../shipping-94131/QUOTES.md) and [value-engineering](../value-engineering/README.md). New Newark basket evidence is in [evidence](evidence/). Native and manufacturing hashes remain unchanged. Physical commissioning and supplier preflight remain as previously documented.
