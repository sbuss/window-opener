# Shipping quotes to 94131 — 24 October 2026

Historical baseline carts. Superseded for purchasing by [procurement VE1](../value-engineering/README.md); the original observations below remain preserved for the cost comparison.

Status: **destination-specific quotes obtained for every stock-parts supplier except McMaster.** No orders placed. CAD, component selections and manufacturing files unchanged. Initially inspected carts were empty. Recipient/address/contact details supplied by the user were used only for quotes and are excluded from these records.

| Vendor / fulfillment route | Parts subtotal | Selected quoted shipping | Service | Evidence |
|---|---:|---:|---|---|
| ServoCity, 9 lines / 10 units | $86.85 | $11.99 | Flat Rate, tracked/insured, 3–5 days | [Cart observation](servocity-quote.txt) |
| AndyMark, wheel and hub | $9.20 | $9.52 | USPS Ground Advantage | [Cart observation](andymark-quote.txt) |
| BelMetric, 12 lines / 59 pieces | $8.56 | $9.20 | Flat Rate, USPS 1st Class by weight | [Cart observation](belmetric-quote.txt) |
| DigiKey direct, 20 lines / three packages | $228.51 | $42.45 | FedEx Ground: $8.49 main + $16.98 for each of two heat-shrink tubes | [Shipping checkout](digikey-shipping-quote.txt) |
| Pololu via DigiKey, one 2991 driver | $44.95 | $9.95 | Standard, separately fulfilled | [Shipping checkout](digikey-shipping-quote.txt) |
| Winco via DigiKey, one hinge | $14.72 | $16.90 | Standard, separately fulfilled | [Shipping checkout](digikey-shipping-quote.txt) |
| McMaster, 8 lines | $101.62 | **Unconfirmed** | Checkout requires payment information before review | [Observed barrier](mcmaster-quote-barrier.txt) |

**Confirmed stock-parts shipping subtotal: $100.01, plus McMaster shipping.** DigiKey's three fulfillment groups total $69.30 shipping. This includes $33.96 freight for only $7.65 of heat-shrink tubing. Buying several items through the same storefront does not necessarily combine their packages or shipping charges.

DigiKey also displays **$29.69 estimated tariff surcharge**, separately from shipping. Live stock merchandise totals **$494.41**. Consequently, stock merchandise + currently confirmed freight + tariff is **$624.11 before tax, McMaster freight, custom fabrication and printing**. This is not a final delivered project total.

## Identical-part alternative and shipping limits

- **Pololu direct:** the same driver is $44.95 with **$6.45 USPS Ground Advantage** to residential 94131, saving **$3.50** versus its DigiKey marketplace shipping. This route has not been substituted into the main basket. With this alternative, known shipping would be $96.51 plus McMaster. [Quote](pololu-quote.txt), [screenshot](pololu-quote.jpg).
- DigiKey lists **$4.99 USPS Ground Advantage** for the main package, but explicitly limits this to shipments under 15 oz and says overweight orders will automatically change service and charges. The combined main basket includes the power supply, box, wire and other parts; its eligibility has not been established. The $8.49 FedEx Ground quote is selected and counted; do not promise $4.99 delivery.
- Both independent heat-shrink packages were expanded to show all services; $16.98 ground is the cheapest displayed service for each.
- AndyMark's calculator header says “starting at $25.40” but its actual USPS Ground Advantage row is $9.52; the service row is used.
- These are vendor checkout/carrier quotes, subject to changes before ordering. No payment was entered and no binding terms checkbox was accepted.

## Taxes displayed

DigiKey checkout: $288.18 merchandise + $69.30 shipping + $29.69 tariff + $27.42 estimated sales tax = **$414.59**. ServoCity cart displays $7.49 tax and $106.33 total. BelMetric displays $0.72 tax and $18.48 total. Tax for every other order is not yet confirmed; do not extrapolate a final all-vendor tax from these figures.

## McMaster remaining step

All 8 lines are populated and quantity-checked. The conduit line is **25 feet** of 6959T252 at $1.02/ft, not quantity 1. Correct merchandise subtotal is **$101.62**. Entering the full delivery details still leaves “Applicable shipping and tax will be added.” Clicking Review Order without payment data returns validation requests for card number and expiration. Terms remain unchecked and no order was submitted.

The alternate Get a Quote interface requires an email and says delivery information requires login. It has not been submitted. The user instructed us to leave McMaster shipping unconfirmed. No quote request was sent and no McMaster freight estimate has been invented. This is the intentional remaining omission, not a pending contact-data request.

## Basket verification and source corrections

DigiKey's complete basket contains all 20 direct lines plus the Pololu driver and Winco hinge. The TVS import was resolved to exact cut-tape SKU `1.5KE18CA-E3/54GICT-ND`, quantity 1. Heat-shrink quantities are each one 4 ft piece, not 100 ft spools. W16 is 50 single-conductor feet and W22 is 125 feet. W16 now costs $36.40 (previous $35.00), W22 $58.58 (previous $61.53), net merchandise $1.55 lower than the previous $495.96 ledger.

ServoCity's old bearing URL names discontinued 1614-1616-0006. Its visible replacement link was followed to current **1614-0016-0006**, the selected 16 mm / 6 mm-bore bearing block already specified in the BOM. The $9.99 cart line is the current part.

## Cart links

[ServoCity](https://www.servocity.com/cart.php) · [AndyMark](https://andymark.com/cart) · [BelMetric](https://belmetric.com/cart.php) · [DigiKey](https://www.digikey.com/ordering/shoppingcart?lang=en) · [McMaster](https://www.mcmaster.com/orders/) · [Pololu direct alternative](https://www.pololu.com/cart)

These are guest-session carts in Chrome; links may not reproduce the baskets in another browser. No checkout quote is a purchase authorization.
