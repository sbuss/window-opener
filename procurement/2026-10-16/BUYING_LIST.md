# Rev S2 buying list — 16 October 2026

**Delivery ZIP: 94131. Stock mechanical parts: $154.98 before shipping/tax.** Add four sheet-metal quotes, printing and the separately listed control/harness costs. This is a complete reconciliation of the existing 82-row design BOM, not a claim that the whole system is purchase-ready.

All priced lines total **$603.06**, including deferred controls, cable-length budgets, unavailable items and one whole ASA spool. **That is not an all-in project price**: unpriced rows, controller completion, fabrication, print labor, shipping, tax and possible tariffs are excluded. Unknowns are shown as “Unquoted”, never $0.

The pricing audit found unresolved design/procurement work in the previous package. The exact conduit cut-length listing is discontinued; three matching harness items lack verified small-quantity US offers. The controller is architecture plus software-core work, not a finished board. Those are explicit holds below. The stock mechanical list can be used for price comparison and bench procurement; the mechanism remains physically unproven.

## Recommended order grouping

|Order / fulfillment source|Stock mechanical subtotal|What to combine|
|---|---:|---|
|RobotShop / E-S Motor|$15.58|Motor is fulfilled by E-S Motor separately; storefront free-shipping thresholds may not apply.|
|AndyMark|$9.20|Wheel + exact single-boss 6mm D Nub in the same order.|
|goBILDA|$47.21|Both clamps, bearing cartridge, coupler, stock shaft and all four spacer packs. No separate ServoCity order.|
|McMaster-Carr|$44.01|Spring pack + 316 wheel screw pack + small Loctite222 bottle.|
|BelMetric|$5.92|All 14 metric fastener SKUs, individually counted. Avoid additional Bolt Depot/Olander orders for pennies of unit savings.|
|Mouser|$2.42|Exact RAF stop sleeve; combine later glands if their delivery is resolved.|
|JW Winco|$21.65|One exact AL50×50 hinge; generic selector starting prices are not this hinge.|
|Ace Hardware|$8.99|U-bolt/nuts; local pickup if available. ZIP-specific store stock was not verified.|

For electronics, hold one **Adafruit** order and one **DigiKey** order until the schematic/BOM is complete. Recheck authorized-distributor stock for the same Adafruit modules before splitting orders; no lower delivered total is claimed without cart quotes. The Newark locknut pack is a price benchmark, not a recommendation for a stand-alone shipment.

## Shipping to 94131

- [DigiKey published US shipping](https://www.digikey.com/en/help-support/delivery-information/delivery-time-and-cost): USPS Ground Advantage $4.99; UPS/FedEx Ground $8.49. Eligibility, selected warehouse fulfillment and tariffs must be checked in the actual cart; marketplace shipments may be charged separately. These are published service rates, not a prepared-cart quote.
- [goBILDA shipping](https://www.gobilda.com/shipping-information/) uses order size/weight/address for non-flat-rate options. [BelMetric](https://belmetric.com/shipping/) advertises domestic free shipping over $99; this small hardware order is far below it. Do not add unnecessary parts to reach a threshold.
- Other vendors require cart/address quotes. No full address, cart submission or purchase was made. Shipping is **unknown**, not free. Consolidation above reduces duplicated shipments but is not proof of the globally cheapest delivered basket.

## Every part, with order quantities and purchase links

Prices are USD, checked 2026-10-16 using public live metadata, configured supplier pages or indexed primary supplier listings. Recheck before payment. A family link requires selecting the exact SKU shown; never use a family starting price. Required quantities in the original CAD BOM and actual order quantities are both retained in the CSV/JSON.

### RobotShop / E-S Motor

Listed subtotal: **$15.58**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|D01|[12V GM37 18.5 rpm gearmotor](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm)<br>37SG-3530-270K-EN12V / RM-ESMO-04A|1 each|$15.58|$15.58|mechanical; listed price|

- **D01:** Sold and fulfilled by E-S Motor. Treat as a separate shipment; do not assume RobotShop free-shipping promotions apply. Availability: Supplier page lists in stock.

### AndyMark

Listed subtotal: **$9.20**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|D02|[2 inch Stealth wheel, BLACK 60A](https://andymark.com/products/stealth-and-sushi-wheels?variant=44493373898924)<br>am-3156_blk|1 each|$7.2|$7.20|mechanical; listed price|
|D03|[6mm D-bore HD Nub, single boss](https://andymark.com/products/hd-nubs?variant=44493442973868)<br>am-4308|1 each|$2|$2.00|mechanical; listed price|

- **D02:** Select Nub Bore / 2 inch / 60A. Order the two AndyMark items together; Nub sale price may change. Availability: Price verified; inventory not exposed in this metadata.
- **D03:** Select 6 mm D / Single Boss. Order the two AndyMark items together; Nub sale price may change. Availability: Price verified; inventory not exposed in this metadata.

### goBILDA

Listed subtotal: **$47.21**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|D04|[37mm motor clamp](https://www.gobilda.com/1400-series-1-side-2-post-clamping-mount-37mm-bore/)<br>1400-0032-0037|1 each|$8.99|$8.99|mechanical; listed price|
|D05|[Stock dual-bearing6mm cartridge](https://www.gobilda.com/dual-bearing-pillow-block-6mm-bore/)<br>1614-0016-0006|1 each|$9.99|$9.99|mechanical; listed price|
|D07|[6mm to 6mm flexible clamp coupling](https://www.gobilda.com/4002-series-flexible-clamping-shaft-coupler-6mm-round-bore-to-6mm-round-bore/)<br>4002-0006-0006|1 each|$6.99|$6.99|mechanical; listed price|
|P02|[6mm ID / 8mm OD / 2mm spacer](https://www.gobilda.com/1521-series-6mm-id-spacer-8mm-od-2mm-length-4-pack/)<br>1521-0008-0020|1 pack of 4|$2.29|$2.29|mechanical; listed price|
|D10|[Stock32mm bearing-cartridge clamp](https://www.gobilda.com/1400-series-1-side-2-post-clamping-mount-32mm-bore/)<br>1400-0032-0032|1 each|$8.99|$8.99|mechanical; listed price|
|P03|[Rear6IDx8ODx4mm inner-ring spacer](https://www.gobilda.com/1521-series-6mm-id-spacer-8mm-od-4mm-length-4-pack/)<br>1521-0008-0040|1 pack of 4|$2.49|$2.49|mechanical; listed price|
|D11|[Stock stainless6mmD shaft,60mm long](https://www.gobilda.com/2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/)<br>2101-0006-0060|1 each|$3.39|$3.39|mechanical; listed price|
|S31|[10mm motor spacer,4mm ID /6mm OD](https://www.gobilda.com/1502-series-4mm-id-spacer-6mm-od-10mm-length-4-pack/)<br>1502-0006-0100|1 pack of 4|$2.29|$2.29|mechanical; listed price|
|S32|[3mm spacer,4mm ID /6mm OD](https://www.gobilda.com/1502-series-4mm-id-spacer-6mm-od-3mm-length-4-pack/)<br>1502-0006-0030|1 pack of 4|$1.79|$1.79|mechanical; listed price|

- **D04:** Need 1; order 1 item. Availability: https://schema.org/InStock.
- **D05:** Need 1; order 1 item. Availability: https://schema.org/InStock.
- **D07:** Exact 4002-0006-0006. This current product URL replaces the obsolete ServoCity slug. Availability: Listed; recheck stock at checkout.
- **P02:** Need 1; order 1 pack of 4. Availability: https://schema.org/InStock.
- **D10:** Need 1; order 1 item. Availability: https://schema.org/InStock.
- **P03:** Need 1; order 1 pack of 4. Correct 4 mm SKU 1521-0008-0040. The HTML page title misleadingly says 2 mm; Product metadata and SKU specify 4 mm. Availability: https://schema.org/InStock.
- **D11:** Need 1; order 1 item. Availability: https://schema.org/InStock.
- **S31:** Need 2; order 1 pack of 4. Availability: https://schema.org/InStock.
- **S32:** Need 4; order 1 pack of 4. Availability: https://schema.org/InStock.

### McMaster-Carr

Listed subtotal: **$44.01**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|F01|[6-32 x1-1/4 inch socket screw](https://www.mcmaster.com/92185A155/)<br>92185A155|1 pack of 10|$3.68|$3.68|mechanical; listed price|
|F35|[Removable low-strength threadlocker](https://www.mcmaster.com/1810A27/)<br>1810A27 / Loctite 222|1 10 mL bottle|$18.47|$18.47|mechanical; listed price|
|H08|[Single stainless compression spring](https://www.mcmaster.com/2006N318/)<br>McMaster2006N318|1 pack of 5|$21.86|$21.86|mechanical; listed price|

- **F01:** Need four. 316 SS, 6-32 × 1¼ in, head .226 in diameter × .138 in high, minimum threaded length ¾ in. Unthreaded portion stays in wheel clearance holes. Same nominal head/length; replaces zinc pack and avoids a separate ServoCity order. Availability: Listed; recheck stock at checkout.
- **F35:** Reuse existing genuine 222 if owned. Low strength; keep off tire and printed cover. Availability: Listed; recheck stock at checkout.
- **H08:** Need one spring; four spares. Do not multiply the pack price by five. Availability: Listed; recheck stock at checkout.

### BelMetric

Listed subtotal: **$5.92**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|F18|[M4x20socket-head screw](https://belmetric.com/m4x0-7-a2-stainless-din-912-allen-socket-head-cap-screw/)<br>BSH4X20SS|4 each|$0.18|$0.72|mechanical; listed price|
|F30|[M4 plain hex nut, 7mm AF x3.2mm](https://belmetric.com/hex-nut-a2-stainless-din-934/)<br>NR4SS|2 each|$0.1|$0.20|mechanical; listed price|
|F45|[M4x14 socket-head screw](https://belmetric.com/m4x0-7-a2-stainless-din-912-allen-socket-head-cap-screw/)<br>BSH4X14SS|4 each|$0.17|$0.68|mechanical; listed price|
|H03|[Fixed-hinge countersunk screws](https://belmetric.com/m6x1-0-flat-head-cap-screw-a2-stainless-iso-10642/)<br>SF6X16SS|4 each|$0.24|$0.96|mechanical; listed price|
|H05|[Fixed-hinge thin nuts](https://belmetric.com/jam-nut-a2-stainless-din-439/)<br>NJAM6SS|4 each|$0.12|$0.48|mechanical; listed price|
|H07|[Front fully threaded draw-bolt](https://belmetric.com/m5x0-8-hex-head-cap-screw-a2-70-stainless-steel-din-931-933/)<br>BR5X70FSS|1 each|$0.83|$0.83|mechanical; listed price|
|H09|[Wide spring-seat washers](https://belmetric.com/fender-washer-a2-stainless-din-9021/)<br>WFE5X15SS|2 each|$0.12|$0.24|mechanical; listed price|
|H10|[Adjusting all-metal locknut](https://belmetric.com/hex-lock-nut-3-punch-all-metal-a2-stainless-din-980/)<br>AML5SS|1 each|$0.32|$0.32|mechanical; listed price|
|S33|[M4 plain stainless washer,4.3x9x0.8mm](https://belmetric.com/flat-washer-a2-stainless-din-125a/)<br>WF4SS|6 each|$0.07|$0.42|mechanical; listed price|
|S34|[M4 stainless thin hex nut,2.2mm](https://belmetric.com/jam-nut-a2-stainless-din-439/)<br>NJAM4SS|2 each|$0.08|$0.16|mechanical; listed price|
|S35|[M3x10 stainless button-head screw](https://belmetric.com/m3x0-5-button-head-cap-screw-a2-stainless-iso-7380-1/)<br>SB3X10SS|4 each|$0.1|$0.40|mechanical; listed price|
|S36|[M3 stainless hex nut,5.5AFx2.4mm](https://belmetric.com/hex-nut-a2-stainless-din-934/)<br>NR3SS|4 each|$0.07|$0.28|mechanical; listed price|
|S37|[M5 stainless plain washer,5.3x10x1mm](https://belmetric.com/flat-washer-a2-stainless-din-125a/)<br>WF5SS|2 each|$0.07|$0.14|mechanical; listed price|
|S38|[M5 stainless thin jam nut,2.7mm](https://belmetric.com/jam-nut-a2-stainless-din-439/)<br>NJAM5SS|1 each|$0.09|$0.09|mechanical; listed price|

- **F18:** Order individual pieces; select the exact SKU shown. Thread Amount: Full Thread A2-50 DIN 912 stainless alternative to modeled zinc screw. Same nominal head/length; no increase in load rating claimed. Availability: SKU/price verified; family-level in-stock indication only.
- **F30:** Order individual pieces; select the exact SKU shown. Drive Size: 7mm Wrench; Overall Height: 3.2mm Availability: SKU/price verified; family-level in-stock indication only.
- **F45:** Order individual pieces; select the exact SKU shown. Thread Amount: Full Thread A2-50 DIN 912 stainless alternative. Need two bearing screws and two shell screws. Availability: SKU/price verified; family-level in-stock indication only.
- **H03:** Order individual pieces; select the exact SKU shown. Thread Amount: Full Thread; Overall Length: 16mm DIN 7991 head; do not substitute larger-head ISO 10642 without checking hinge seating. Supplier drawing/receipt must establish flush seating. Availability: SKU/price verified; family-level in-stock indication only.
- **H05:** Order individual pieces; select the exact SKU shown. Drive Size: 10mm Wrench; Overall Height: 3.2mm Availability: SKU/price verified; family-level in-stock indication only.
- **H07:** Order individual pieces; select the exact SKU shown. Thread Amount: Full Thread Select FULL thread BR5X70FSS, not a partially threaded 70 mm bolt. Availability: SKU/price verified; family-level in-stock indication only.
- **H09:** Order individual pieces; select the exact SKU shown. Thickness: 1.2mm Availability: SKU/price verified; family-level in-stock indication only.
- **H10:** Order individual pieces; select the exact SKU shown. Drive Size: 8mm Wrench; Overall Height: 4mm 8 mm wrench, 4 mm overall height, within modeled ≤6 mm nut envelope. All metal, no nylon insert. Availability: SKU/price verified; family-level in-stock indication only.
- **S33:** Order individual pieces; select the exact SKU shown. Thickness: 0.8mm Availability: SKU/price verified; family-level in-stock indication only.
- **S34:** Order individual pieces; select the exact SKU shown. Drive Size: 7mm Wrench; Overall Height: 2.2mm Availability: SKU/price verified; family-level in-stock indication only.
- **S35:** Order individual pieces; select the exact SKU shown. Thread Amount: Full Thread Availability: SKU/price verified; family-level in-stock indication only.
- **S36:** Order individual pieces; select the exact SKU shown. Drive Size: 5.5mm Wrench; Overall Height: 2.4mm Availability: SKU/price verified; family-level in-stock indication only.
- **S37:** Order individual pieces; select the exact SKU shown. Thickness: 1mm Availability: SKU/price verified; family-level in-stock indication only.
- **S38:** Order individual pieces; select the exact SKU shown. Drive Size: 8mm Wrench; Overall Height: 2.7mm Availability: SKU/price verified; family-level in-stock indication only.

### Adafruit

Listed subtotal: **$61.65**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E01|[DRV8871 motor-driver breakout](https://www.adafruit.com/product/3190)<br>Adafruit 3190|1 each|$7.5|$7.50|controls — defer; listed price|
|E02|[MPM3610 5V buck](https://www.adafruit.com/product/4739)<br>Adafruit 4739|1 each|$6.95|$6.95|controls — defer; listed price|
|E04|[16mm momentary NO panel button](https://www.adafruit.com/product/1505)<br>Adafruit 1505|4 each|$0.95|$3.80|controls — defer; listed price|
|E09|[2.1mm female DC jack to terminal block](https://www.adafruit.com/product/368)<br>Adafruit368|1 each|$2|$2.00|controls — defer; listed price|
|E11|[100nF ceramic capacitor](https://www.adafruit.com/product/753)<br>Adafruit753|1 pack of 10|$1.95|$1.95|controls — defer; listed price|
|E14|[Full-size solder prototype carrier](https://www.adafruit.com/product/1606)<br>Adafruit1606|1 each|$10.95|$10.95|controls — defer; listed price|
|E18|[Heat-shrink assortment](https://www.adafruit.com/product/1649)<br>Adafruit1649|1 assortment|$4.95|$4.95|controls — defer; priced — unavailable|
|E19|[4-position screw terminal block,2.54mm pitch](https://www.adafruit.com/product/2137)<br>Adafruit2137|3 each|$1.55|$4.65|controls — defer; listed price|
|E21|[M2.5 nylon PCB mounting kit,4sets](https://www.adafruit.com/product/5248)<br>Adafruit5248|2 kit of 4 sets|$1.5|$3.00|controls — defer; listed price|
|S02|[INA219 current monitor](https://www.adafruit.com/product/904)<br>Adafruit904|1 each|$9.95|$9.95|controls — defer; listed price|
|S03|[SHT41 room temperature sensor](https://www.adafruit.com/product/5776)<br>Adafruit5776|1 each|$5.95|$5.95|controls — defer; listed price|

- **E01:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **E02:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **E04:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **E09:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **E11:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **E14:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **E18:** Original selection is OUT OF STOCK. Price is a reference, not a current buying recommendation. Use suitably sized heat-rated insulation already owned, or resolve an in-stock equivalent with the final electronics order. Availability: Out of stock.
- **E19:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **E21:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **S02:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.
- **S03:** Defer until controller schematic, supporting parts and physical layout are released. Availability: Listed; recheck stock at checkout.

### DigiKey

Listed subtotal: **$339.82**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E03|[Gold-contact roller-lever limit switch](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/SS-01GL2/369849)<br>SS-01GL2|2 each|$4.72|$9.44|controls — defer; listed price|
|E05|[MeanWell12V5A external supply](https://www.digikey.com/en/products/detail/mean-well-usa-inc/GST60A12-P1J/7703712)<br>GST60A12-P1J|1 each|$19.4|$19.40|controls — defer; listed price|
|E06|[ATO/ATC inline fuse holder](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0001ZXJ/2004062)<br>FHAC0001ZXJ|1 each|$7.37|$7.37|controls — defer; listed price|
|E07|[2A32V ATO/ATC fuse](https://www.digikey.com/en/products/detail/littelfuse-inc/0287002-U/3996893)<br>0287002.U|2 each|$0.47|$0.94|controls — defer; listed price|
|E08|[Master disconnect toggle,5A28VDC](https://www.digikey.com/en/products/detail/c-k/SWITCH-7101SYZQE/25966)<br>C&K7101SYZQE|1 each|$11.07|$11.07|controls — defer; listed price|
|E10|[1k ohm1/4W input pull-down](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/CF14JT1K00/1830350)<br>CF14JT1K00|2 each|$0.1|$0.20|controls — defer; listed price|
|E12|[470uF25V105C electrolytic capacitor](https://www.digikey.com/en/products/detail/panasonic-industry/EEU-FR1E471/2433553)<br>Panasonic EEU-FR1E471|1 each|$1|$1.00|controls — defer; listed price|
|E13|[Hammond gray polycarbonate stock control box](https://www.digikey.com/en/products/detail/hammond-manufacturing/1554V2GY/804775)<br>1554V2GY|1 each|$52|$52.00|controls — defer; listed price|
|E16|[105C stranded22AWG individuallyinsulated harness wire](https://www.digikey.com/en/products/detail/alpha-wire/3051-SL013/21412315)<br>216-3051SL013-DS-ND / Alpha 3051 SL013|120 foot, continuous cut|$0.4686|$56.23|harness — length allowance; listed price|
|S01|[XIAO ESP32-C3](https://www.digikey.com/en/products/detail/seeed-technology-co-ltd/113991054/16652880)<br>113991054|1 each|$5.25|$5.25|controls — defer; listed price|
|S04|[Schottky diode1A40V](https://www.digikey.com/en/products/detail/diodes-incorporated/1N5819-T/190960)<br>Diodes Inc. 1N5819-T / 1N5819DICT-ND|1 each|$0.59|$0.59|controls — defer; listed price|
|S05|[10k ohm1/4W pull-down](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/CF14JT10K0/1741265)<br>CF14JT10K0|2 each|$0.1|$0.20|controls — defer; listed price|
|E23|[105C sunlight-resistant sensor cable,3x22AWG](https://www.digikey.com/en/products/detail/alpha-wire/5103C-SL199/5287565)<br>Alpha 5103C SL199|10 foot, continuous cut|$12.627|$126.27|harness — length allowance; listed price|
|S10|[Genuine equipment temperature sensors](https://www.digikey.com/en/products/detail/analog-devices-inc-maxim-integrated/DS18B20/956983)<br>DS18B20+|2 each|$7.35|$14.70|controls — defer; listed price|
|S11|[I2C-to-1-Wire sensor bridge](https://www.digikey.com/en/products/detail/analog-devices-inc-maxim-integrated/DS2482S-100/1197435)<br>DS2482S-100+|1 each|$3.57|$3.57|controls — defer; listed price|
|E35|[Stockfixedpassivebranchjunction](https://www.digikey.com/en/products/detail/hammond-manufacturing/1554B2GY/2359980)<br>1554B2GY|1 each|$15.01|$15.01|controls — defer; listed price|
|E36|[Three-waylimitcommonterminal](https://www.digikey.com/en/products/detail/wago-corporation/221-413/13549610)<br>221-413|1 each|$0.76|$0.76|controls — defer; listed price|
|E37|[Two-waylimitreturnterminals](https://www.digikey.com/en/products/detail/wago-corporation/221-412/13175703)<br>221-412|4 each|$0.62|$2.48|controls — defer; listed price|
|S20|[Hardwarelimit/interlock/watchdogcircuitIC](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC2G17DCKR/479736)<br>SN74LVC2G17DCKR|2 each|$0.21|$0.42|controls — defer; listed price|
|S21|[Hardwarelimit/interlock/watchdogcircuitIC](https://www.digikey.com/en/products/detail/texas-instruments/SN74LV21APWR/374696)<br>SN74LV21APWR|1 each|$0.47|$0.47|controls — defer; listed price|
|S22|[Hardwarelimit/interlock/watchdogcircuitIC](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC2G04DCKR/484839)<br>SN74LVC2G04DCKR|1 each|$0.22|$0.22|controls — defer; listed price|
|S23|[Hardwarelimit/interlock/watchdogcircuitIC](https://www.digikey.com/en/products/detail/texas-instruments/TPS3431SDRBR/9597847)<br>TPS3431SDRBR|1 each|$2.08|$2.08|controls — defer; priced — unavailable|
|S24|[Hardwarelimit/interlock/watchdogcircuitIC](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC1G74DCUR/2195376)<br>SN74LVC1G74DCUR|1 each|$0.6|$0.60|controls — defer; listed price|
|S25|[Hardwarelimit/interlock/watchdogcircuitIC](https://www.digikey.com/en/products/detail/texas-instruments/TPS3808G33DBVR/666727)<br>TPS3808G33DBVR|1 each|$1.84|$1.84|controls — defer; listed price|
|S26|[Hardwarelimit/interlock/watchdogcircuitIC](https://www.digikey.com/en/products/detail/microchip-technology/MCP23008-E-SO/735952)<br>MCP23008-E/SO|1 each|$1.37|$1.37|controls — defer; listed price|
|A01|[Grounded AC power cord, NEMA5-15P to IEC-C13,6ft](https://www.digikey.com/en/products/detail/globtek-inc/3021061M8701-R/20526317)<br>GlobTek 3021061M8701(R)|1 each|$6.34|$6.34|controls — defer; listed price|

- **E03:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E05:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. IEC-C13 AC cord sold separately (A01 below). Keep supply in a cool indoor location. Availability: Listed; recheck stock at checkout.
- **E06:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E07:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E08:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E10:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Manufacturer is Stackpole, not Yageo as mistakenly named in old notes. Availability: Listed; recheck stock at checkout.
- **E12:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E13:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E16:** 120 ft =36.576 m total budget for ten marked conductors, a ≤3 m main route, service loop and short local runs. Buy Digi-Spool CUT LENGTH, not the 5000 ft manufacturer spool. Same Alpha3051 construction, slate color; label both ends by wiring.csv. Measure actual route before cutting. Availability: Listed; recheck stock at checkout.
- **S01:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S04:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S05:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Manufacturer is Stackpole. Availability: Listed; recheck stock at checkout.
- **E23:** 10 ft TOTAL budget; cut into two field-measured branches, provisionally 5 ft each. At 10 ft tier $12.627/ft. This exact industrial cable is expensive; 100 ft minimum at the other researched vendor costs $429. Do not buy before endpoint locations and cable lengths are known. Availability: Listed cut-length stock; non-cancelable/non-returnable.
- **S10:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S11:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E35:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E36:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **E37:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S20:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S21:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S22:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S23:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Out of stock; supplier indicated expected receipt 2026-10-26, not a delivery commitment.
- **S24:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S25:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **S26:** Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel. Availability: Listed; recheck stock at checkout.
- **A01:** Reuse a suitable listed grounded computer cord if owned; otherwise one required. 18AWG,10A125V,60°C: keep with supply outside the hot sunroom. Counted once in listed subtotal. Availability: Listed; recheck stock at checkout.

### Mouser

Listed subtotal: **$7.50**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E15|[M12x1.5cable gland,8mm mounting thread](https://www.mouser.com/ProductDetail/LAPP/53111200?qs=tlsG%2FOw5FFh%2FWD8mQCOOPw%3D%3D)<br>LAPP53111200|2 each|$2.54|$5.08|controls — defer; priced — unavailable|
|H11|[Stock internal travel-stop sleeve](https://www.mouser.com/ProductDetail/RAF-Electronic-Hardware/M0609-5-SS?qs=mCt10qYgA4hJpy3dsHxVag%3D%3D)<br>761-M0609-5-SS|1 each|$2.42|$2.42|mechanical; listed price|

- **E15:** Order only two; DigiKey listed MOQ100 ($207.64), so do not order that pack. This Mouser offer is NON-STOCKED; resolve delivery before buying. Availability: Non-stocked; indexed factory lead time 12 weeks.
- **H11:** 20 mm long, 8 mm OD, 5.3 mm ID stainless. Combine with later Mouser items if possible; a separate shipping charge can exceed the part price. Availability: Indexed USD price; live stock/checkout not confirmed.

### Newark

Listed subtotal: **$2.79**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E22|[M12x1.5 gland locknut,black](https://www.newark.com/lapp-kabel/53119100/locknut-nylon-m12-black/dp/98K9844)<br>LAPP 53119100 / Newark 98K9844|1 pack of 10|$2.79|$2.79|controls — defer; listed price|

- **E22:** Need two. $0.279 each, MOQ10; $2.79 cash outlay. Benchmark only: do not create a separate order just for these nuts if Mouser can supply alongside the glands. Availability: Supplier lists UK stock; separate fulfillment charges possible.

### Reuse E16 offcuts

Listed subtotal: **$0.00**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E17|[22AWG stranded black wire,25ft spool](https://www.adafruit.com/product/2976)<br>Adafruit2976|0 additional spools|$0|$0.00|controls — defer; reuse — no additional order|

- **E17:** No separate 80°C Adafruit black spool. Use marked Alpha3051 offcuts already budgeted in E16. Original 2976 listed out of stock. Availability: Listed; recheck stock at checkout.

### Field selection

Listed subtotal: **Unquoted**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E20|[Limit brackets/flags and fasteners](https://www.mcmaster.com/slotted-angle-brackets/)<br>FIELD-FIT|Field/quote|Unquoted|Unquoted|field fit — hold; field selection required|

- **E20:** Two limit-switch brackets/flags cannot be selected or priced from the available endpoint geometry. Catalog category is a starting point, not a buyable selected bracket. Availability: Not verified at checkout.

### TME

Listed subtotal: **$12.75**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E31|[Stock13mmconduitM16fitting](https://www.tme.eu/en/details/hg13-s-m16-pa66-bk/conduits-accessories/hellermanntyton/166-21001/)<br>166-21001|5 each|$2.55|$12.75|harness — sourcing hold; conditional listing|

- **E31:** Need four. Five at $2.55 = $12.75, less than four at $3.40 = $13.60. Conditional USD listing; do not buy until the matching conduit, nuts, seals and US shipping are resolved. Availability: Indexed stock30; US fulfillment/checkout not confirmed.

### HellermannTyton distributor — quote

Listed subtotal: **Unquoted**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|E32|[StockPA12flexibleconduit,cutlength](https://www.hellermanntyton.com/products/non-metallic-conduit-systems/hg-hi13/166-11501)<br>166-11501|Field/quote|Unquoted|Unquoted|harness — sourcing hold; quote / sourcing required|
|E33|[Defined3.5mmM16locknut](https://www.hellermanntyton.com/products/conduit-system-accessories/alss-m16/166-50126)<br>166-50126|Field/quote|Unquoted|Unquoted|harness — sourcing hold; quote / sourcing required|
|E34|[M16chloropreneseal](https://www.hellermanntyton.com/products/conduit-system-accessories/aws-m16/166-50501)<br>166-50501|Field/quote|Unquoted|Unquoted|harness — sourcing hold; quote / sourcing required|

- **E32:** Rapid 49-7420 cut-length listing is DISCONTINUED. Manufacturer package is 50 m. No economical US cut-length offer verified; do not buy a reel by accident. Availability: Not verified at checkout.
- **E33:** Exact 166-50126 SS316 nut is 20 mm AF ×3.5 mm thick, factory pack10. TME lists no stock. No verified US small-quantity USD offer. Availability: Not verified at checkout.
- **E34:** Exact 166-50501 chloroprene seal is 24 OD ×15.5 ID ×1.5 mm, factory pack100. No verified US small-quantity USD offer. Availability: Not verified at checkout.

### JW Winco

Listed subtotal: **$21.65**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|H01|[Single external stock hinge](https://www.jwwinco.com/en-us/products/3.3-Hinging-latching-locking-of-doors-and-covers/Hinges/GN-237-Zinc-Die-Cast-or-Aluminum-Hinges-Countersunk-Thru-Holes-or-Threaded-Stud-Type)<br>237-AL-50-50-A-EL|1 each|$21.65|$21.65|mechanical; listed price|

- **H01:** Select AL / 50 × 50 mm / A countersunk / EL anodized. Generic selector prices $9.88 or $14.72 are DIFFERENT variants. Availability: 72 listed in stock.

### Ace Hardware

Listed subtotal: **$8.99**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|H02|[Rear stainless U-bolt with included nuts](https://www.acehardware.com/departments/hardware/nuts-and-bolts/u-bolts/5006080)<br>National N222-422|1 each|$8.99|$8.99|mechanical; listed price|

- **H02:** National N222-422; nuts included. Prefer local pickup if a store serving 94131 has it. Local stock/pickup not confirmed. Availability: Listed; recheck stock at checkout.

### SendCutSend

Listed subtotal: **Unquoted**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|S01_base|[S metal base](../../revisions/rev-s2-rear-entry/sendcutsend/S01_base.step)<br>S01_base|Field/quote|Unquoted|Unquoted|fabrication — quote; supplier quote required|
|S02_rear_hanger|[Rear bent hanger](../../revisions/rev-s2-rear-entry/sendcutsend/S02_rear_hanger.step)<br>S02_rear_hanger|Field/quote|Unquoted|Unquoted|fabrication — quote; supplier quote required|
|S03_front_plate|[Front capture plate](../../revisions/rev-s2-rear-entry/sendcutsend/S03_front_plate.step)<br>S03_front_plate|Field/quote|Unquoted|Unquoted|fabrication — quote; supplier quote required|
|S04_keeper|[Front capture keeper](../../revisions/rev-s2-rear-entry/sendcutsend/S04_keeper.step)<br>S04_keeper|Field/quote|Unquoted|Unquoted|fabrication — quote; supplier quote required|

- **S01_base:** One piece. Upload individual sheet-metal STEP using the S2 upload guide. Laser cutting/bending as specified; not billet CNC. No new quote was obtained or fabricated here. Availability: Not verified at checkout.
- **S02_rear_hanger:** One piece. Upload individual sheet-metal STEP using the S2 upload guide. Laser cutting/bending as specified; not billet CNC. No new quote was obtained or fabricated here. Availability: Not verified at checkout.
- **S03_front_plate:** One piece. Upload individual sheet-metal STEP using the S2 upload guide. Laser cutting/bending as specified; not billet CNC. No new quote was obtained or fabricated here. Availability: Not verified at checkout.
- **S04_keeper:** One piece. Upload individual sheet-metal STEP using the S2 upload guide. Laser cutting/bending as specified; not billet CNC. No new quote was obtained or fabricated here. Availability: Not verified at checkout.

### Friend / ASA printing

Listed subtotal: **Unquoted**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|S05_shell|[Printed ASA shell](../../revisions/rev-s2-rear-entry/print/S05_shell_print_oriented.stl)<br>ASA|Field/quote|Unquoted|Unquoted|printing — service quote; filament shared in A02; labor unquoted|
|S06_lid|[Printed ASA lid](../../revisions/rev-s2-rear-entry/print/S06_lid_print_oriented.stl)<br>ASA|Field/quote|Unquoted|Unquoted|printing — service quote; filament shared in A02; labor unquoted|

- **S05_shell:** Print one. A02 is ONE shared spool for both pieces; do not buy twice. Printed cover carries no motor/spring load. Printer capability, support waste, fit and hot-life test remain physical checks. Availability: Not verified at checkout.
- **S06_lid:** Print one. A02 is ONE shared spool for both pieces; do not buy twice. Printed cover carries no motor/spring load. Printer capability, support waste, fit and hot-life test remain physical checks. Availability: Not verified at checkout.

### Polymaker

Listed subtotal: **$25.99**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|A02|[White ASA filament,1.75mm,1kg](https://shop.polymaker.com/products/asa?variant=39574343221305)<br>Polymaker PF01002|1 1kg spool|$25.99|$25.99|printing — material; listed price|

- **A02:** ONE spool shared by shell/lid. Approx160 g solid CAD material is $4.16 of resin at this price, before supports/waste; $25.99 is the actual whole-spool outlay. Reuse friend’s appropriate ASA if available. Printing labor not included. Availability: Live public variant available=true.

### Controller engineering

Listed subtotal: **Unquoted**; only rows with prices included.

|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|
|---|---|---:|---:|---:|---|
|A03|[Controller completion: support passives, IC adapters/PCB, terminations and mounting](../../controls/rev-c/SYSTEM_DESIGN.md)<br>NOT YET RELEASED|Field/quote|Unquoted|Unquoted|controls — incomplete; not designed / unpriced|

- **A03:** Required design work, not an orderable part. Current RevB/RevC files do not deliver a completed schematic/PCB or final supporting-parts BOM. No zero-dollar assumption; do not order S20–S26 as though the ICs alone make the controller. Availability: Listed; recheck stock at checkout.

## Fabrication and printing

[S2 SendCutSend upload guide](../../revisions/rev-s2-rear-entry/sendcutsend/UPLOAD_GUIDE.md): order one each S01 base (.187in5052, four bends), S02 rear hanger (.125in304, one93° bend), S03 and S04 front jaws (.125in6061, flat). Quote all four together; this is the replacement for the $760 machined housing. The old CNC quote is not the price of these sheet parts. Supplier bend/preflight approval remains required.

[S2 printing instructions](../../revisions/rev-s2-rear-entry/PRINTING.md): one shell and one lid. One shared white ASA spool is priced above; check with the friend before buying filament. The cover is protective, with structural loads on metal. A valid STL/material heat-deflection number does not establish real 150°F hot-life performance.

## Google Home and ownership

Reuse the Home Assistant kit already owned. Google voice control and scheduled/temperature commands remain the intended architecture. The optional [Nabu Casa service](https://www.nabucasa.com/pricing/) is $6.50/month or $65/year in the USA, before local tax; the subscription is excluded from hardware totals. It is convenient for Google integration, not a required mechanical part. Do not purchase another HA hub.

## Release and verification

Preserved model: `rev-s2-rear-entry`, native SHA256 `11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41`. No geometry, native FreeCAD files, sheet exports or printing meshes changed. This document adds exact shopping selections and records procurement/engineering holds; it does not supersede the S2 physical acceptance checks. Fastener alternatives are identified explicitly; no strength upgrade or physical-fit certification is inferred.

The ledger checker verifies every original ID appears exactly once, decimal money/pack arithmetic, local file links, source presence, nonzero required purchases, outstanding-cost visibility and unchanged native model. See [SOURCING_NOTES.md](SOURCING_NOTES.md) for the remaining purchase blockers.
