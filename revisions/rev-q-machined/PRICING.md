# Rev Q5 purchase budget — 2026-10-15

**Stock parts: $305.07–$434.37. With a planning shipping allowance: $345.07–$514.37, plus the three CNC parts and sales tax.** No CNC quote has been obtained; this is not a complete build quote or a guaranteed price range. Budget assumes one build with new components and whole purchase packs, including surplus screws.

Matches Q5 geometry commit `aa1a9ff` and all 57 BOM rows. Native CAD and machining exports are unchanged. This dated pricing ledger supersedes inherited price observations for budgeting; the design BOM remains the fit/quantity reference.

| Category | Budget, USD |
|---|---:|
| Mechanical | $154.68–$246.68 |
| Controls and wiring | $135.04–$170.84 |
| Protection controller | $15.35–$16.85 |
| **Stock subtotal** | **$305.07–$434.37** |
| Shipping allowance | $40.00–$80.00 |
| CNC body, cover and fixed bridge | **Unquoted; additional** |
| Optional SHT41 room sensor | $5.95 |

The ESP32 and current monitor are included in the base hardware budget for intended jam/runtime protection. They are not a delivered control system: firmware, wiring integration, limit placement and commissioning remain unfinished. The room sensor is optional if Home Assistant already has a suitable room temperature reading. Your existing Home Assistant kit is assumed; no new hub is budgeted.

## What is known versus allowed

| Price status | BOM rows | Line-total sum |
|---|---:|---:|
| Observed listing | 29 | $167.03 |
| Allowance, not a quote | 18 | $99.70–$229.00 |
| Listed, out of stock | 4 | $37.35 |
| Prior observation | 2 | $6.94 |
| Included in machining scope instead | 1 | Unquoted / excluded, not $0 |
| Quote required | 3 | Unquoted / excluded, not $0 |

Status sums include the optional room sensor. Allowances are planning judgments, not supplier quotes or caps. Two prices are retained from 2026-10-14 and explicitly marked. Four Adafruit listings (power supply, perfboard, black wire and heat-shrink) were out of stock; their published prices are included as reference values, and replacements may cost more. The hub price is a $2 sale, formerly $6.70.

Planning allowance for several small US orders; no address/cart quote. UK SMB bearing freight and any international duties may exceed this.

C01 is still an obsolete clamp selection: its $12–$30 line is an allowance for two replacement stock clamps, not a verified orderable fit. The selected SMB bearings and igus bushings are unquoted. A $4.38/each [AMPEC bearing candidate](https://bearingsdirect.com/f626-2rs-miniature-flanged-ball-bearing-6x19x6-sealed/) is not substituted until flange dimensions are confirmed. Motor cable assumes 10 feet bought by length; a full-reel minimum would exceed the allowance.

## CNC cost sensitivity — examples, not quotes

These show arithmetic only. They are **not a predicted machining price range**. All three parts are assumed 6061-T6, as-machined, one each, including specified threads, bearing fits and finished 8H7 pivot bores. Do not buy the separate hand reamer if the shop supplies finished bores. Precision finishing is part of the unquoted machining work, not a free operation.

| Hypothetical CNC quote for all three parts | Project including shipping allowance, before tax |
|---|---:|
| $300.00 | $645.07–$814.37 |
| $600.00 | $945.07–$1,114.37 |
| $1,000.00 | $1,345.07–$1,514.37 |

Q5 removes 44.7 g (5.2%) of finished custom aluminum relative to Q4. That does not establish a machining saving: billet size, setups, deep-pocket cutting and precision bores can dominate. [SendCutSend offers CNC machining](https://sendcutsend.com/services/cnc-machining/), but no files were uploaded and no quote or purchase was requested.

Tax, additional duties/tariffs, assembly labor, general tools, redesign/rework, special surface finishes and replacement parts are excluded. The overhung shaft strength and clamp selection remain unresolved and could change the cost. CAD validity is not a manufacturing release.

## Purchase ledger

Each amount below is the **whole line purchase cost**, not the cost of only the installed fraction of a pack. “Allowance” links can be catalogs or product families and are not confirmed checkout configurations.

| ID | Installed qty | Part / source | SKU | Line budget | Basis / status |
|---|---:|---|---|---:|---|
| D01 | 1 | [12V GM37 18.5 rpm gearmotor](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm) | 37SG-3530-270K-EN12V | $15.58 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| D02 | 1 | [2 inch Stealth wheel, BLACK 60A](https://andymark.com/products/stealth-and-sushi-wheels?variant=44493373898924) | am-3156_blk | $7.20 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack; exact variant UI. Exact Nub Bore / 2 inch / 60A am-3156_blk variant observed in browser at $7.20. Older search result $5.52 was rejected. |
| D03 | 1 | [6mm D-bore HD Nub, single boss](https://andymark.com/products/hd-nubs?variant=44493442973868) | am-4308 | $2.00 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack; exact variant UI. Exact 6mm D / single-boss variant observed in browser: $2 sale, formerly $6.70. Sale may end; not returnable. |
| D04 | 1 | [37mm motor clamp](https://www.servocity.com/1400-series-1-side-2-post-clamping-mount-37mm-bore/) | 1400-0032-0037 | $8.99 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| D05 | 2 | [Sealed flanged bearing, 6 x 19 x 6 mm](https://www.smbbearings.com/products/flanged-miniature-bearings.html) | SMB F626-2RS | $10.00–$30.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Selected SMB pair unquoted. AMPEC alternative is $8.76/pair but flange dimensions still need confirmation; not substituted. |
| D06 | 1 | [6mm D-shaft, 60mm](https://www.servocity.com/2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/) | 2101-0006-0060 | $3.39 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| D07 | 1 | [6mm to 6mm flexible clamp coupling](https://www.servocity.com/6mm-to-6mm-flexible-clamping-shaft-coupler/) | 4002-0006-0006 | $6.99 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| P02 | 2 | [6mm ID / 8mm OD / 2mm spacer](https://www.servocity.com/1521-series-6mm-id-spacer-8mm-od-2mm-length-4-pack/) | 1521-0008-0020 | $2.29 | Observed listing (2026-10-15). 1 purchase pack(s), 4 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| P05 | 2 | [4mm ID / 6mm OD / 8mm spacer](https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-8mm-length-4-pack/) | 1502-0006-0080 | $2.14 | Observed listing (2026-10-15). 1 purchase pack(s), 4 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| P07 | 2 | [6 x 10mm low-head shoulder screw, M5 thread](https://www.mcmaster.com/90323A335/) | 90323A335 | $16.00–$30.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two McMaster screws; exact price/pack unavailable. |
| P08 | 2 | [Dry-running flanged bushing](https://www.igus.com/iglide-ibh/flange-bearings/product-details/iglide-q-m) | QFM-0608-03 | $6.00–$12.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two igus bushings; US unit price unavailable. |
| P09 | 2 | [Extension spring,8mm OD,48–80mm eye centers](https://www.servocity.com/extension-spring-8mm-od-8kg-max-load-48-80mm-length/) | 2915-0001-0002 | $10.98 | Observed listing (2026-10-15). 2 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| C01 | 2 | [EPDM-lined 26–28mm split pipe clamp](https://www.grainger.com/product/NVENT-CADDY-Pipe-Clamp-Swivel-Loop-1RVC2) | nVent CADDY 454005 | $12.00–$30.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two replacement stock clamps; obsolete CAD selection cannot be ordered as a verified fit. This is a category allowance. |
| C02 | 2 | [3/8-16 x5/8 inch hex bolt](https://www.mcmaster.com/hex-head-screws/thread-size~3-8-16/) | ASME B18.2.1; 18-8 stainless | $3.00–$8.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Small pack of clamp bolts after replacement-clamp thread selection. |
| F01 | 4 | [6-32 x1-1/4 inch socket screw](https://www.servocity.com/6-32-x-1-25-1-1-4-zinc-plated-socket-head-machine-screw/) | 632128 | $4.79 | Observed listing (2026-10-15). 1 purchase pack(s), 25 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| F18 | 2 | [M4x0.7 x18 socket-head screw](https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-18mm-length-25-pack/) | 2800-0004-0018 | $3.89 | Observed listing (2026-10-15). 1 purchase pack(s), 25 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| B16 | 2 | [M4x16 button-head screw](https://www.mcmaster.com/button-head-screws/thread-size~m4/) | ISO7380-1 M4x16 | $4.00–$8.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Small pack of M4x16 button screws. |
| F30 | 10 | [M4 plain hex nut, 7mm AF x3.2mm](https://www.mcmaster.com/90592A090/) | 90592A090 | $4.00–$8.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Pack of M4 nuts, at least 10. |
| F32 | 8 | [M4 washer, 9mm OD x0.8mm](https://www.mcmaster.com/washers/for-screw-size~m4/) | DIN125A M4 | $3.00–$6.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Pack of M4 washers, at least 8. |
| F35 | 1 | [Removable low-strength threadlocker](https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-222/BP000340/variation/555339.html) | Loctite 222 | $10.00–$20.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Small Loctite 222 bottle; no unit price verified. |
| E01 | 1 | [DRV8871 motor-driver breakout](https://www.adafruit.com/product/3190) | Adafruit 3190 | $7.50 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E02 | 1 | [MPM3610 5V buck](https://www.adafruit.com/product/4739) | Adafruit 4739 | $6.95 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E03 | 2 | [Gold-contact roller-lever limit switch](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/SS-01GL2/369849) | SS-01GL2 | $9.44 | Observed listing (2026-10-15). 2 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E04 | 2 | [16mm momentary NO panel button](https://www.adafruit.com/product/1505) | Adafruit 1505 | $1.90 | Observed listing (2026-10-15). 2 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E05 | 1 | [12V5A DC supply](https://www.adafruit.com/product/352) | Adafruit 352 | $24.95 | Listed, out of stock (2026-10-15). 1 purchase pack(s), 1 per pack. Listing price only. Replacement source or backorder needed; not currently purchasable at this source. |
| E06 | 1 | [ATO/ATC inline fuse holder](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0001ZXJ/2004062) | FHAC0001ZXJ | $7.37 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E07 | 2 | [2A32V ATO/ATC fuse](https://www.digikey.com/en/products/detail/littelfuse-inc/0287002-U/3996893) | 0287002.U | $0.94 | Prior observation (2026-10-14). 2 purchase pack(s), 1 per pack. Retained from prior BOM observation; not refreshed this turn. |
| E08 | 1 | [Master disconnect toggle,5A28VDC](https://www.digikey.com/en/products/detail/c-k/7101SYZQE/25966) | C&K7101SYZQE | $11.07 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E09 | 1 | [2.1mm female DC jack to terminal block](https://www.adafruit.com/product/368) | Adafruit368 | $2.00 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E10 | 2 | [1k ohm1/4W input pull-down](https://www.digikey.com/en/products?keywords=CF14JT1K00) | CF14JT1K00 | $0.20–$1.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two resistors, minimum purchase allowance. |
| E11 | 1 | [100nF ceramic capacitor](https://www.adafruit.com/product/753) | Adafruit753 | $1.95 | Observed listing (2026-10-15). 1 purchase pack(s), 10 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E12 | 1 | [470uF25V105C electrolytic capacitor](https://www.digikey.com/en/products/detail/panasonic-industry/EEU-FR1E471/2433553) | Panasonic EEU-FR1E471 | $1.00 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E13 | 1 | [Separate controller box, gray](https://www.digikey.com/en/products/detail/hammond-manufacturing/1591XXEGY/2094785) | Hammond1591XXEGY | $16.72 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E14 | 1 | [Half-size solder prototyping board](https://www.adafruit.com/product/1609) | Adafruit1609 | $4.50 | Listed, out of stock (2026-10-15). 1 purchase pack(s), 1 per pack. Listing price only. Replacement source or backorder needed; not currently purchasable at this source. |
| E15 | 2 | [M12x1.5 long-thread cable gland](https://www.digikey.com/en/products?keywords=53010000) | LAPP53010000 | $4.00–$10.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two long-thread LAPP glands; US price not verified. |
| E22 | 2 | [M12x1.5 gland locknut,black](https://www.digikey.com/en/products?keywords=53119100) | LAPP53119100 | $1.00–$3.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two gland nuts. |
| E16 | 1 | [Two-conductor stranded motor cable,22AWG,80C](https://www.alphawire.com/products/cable/alpha-essentials/communication-and-control-cable/1172c/) | Alpha1172C | $10.00–$25.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Assumes 10 ft motor cable bought by length; actual length and supplier minimum not confirmed. A full reel would exceed this allowance. |
| E17 | 1 | [22AWG stranded black wire,25ft spool](https://www.adafruit.com/product/2976) | Adafruit2976 | $2.95 | Listed, out of stock (2026-10-15). 1 purchase pack(s), 1 per pack. Listing price only. Replacement source or backorder needed; not currently purchasable at this source. |
| E18 | 1 | [Heat-shrink assortment](https://www.adafruit.com/product/1649) | Adafruit1649 | $4.95 | Listed, out of stock (2026-10-15). 1 purchase pack(s), 1 per pack. Listing price only. Replacement source or backorder needed; not currently purchasable at this source. |
| E19 | 3 | [4-position screw terminal block,2.54mm pitch](https://www.adafruit.com/product/2137) | Adafruit2137 | $4.65 | Observed listing (2026-10-15). 3 purchase pack(s), 1 per pack. Listed product price; site requests version selection. Three matching 4-position blocks assumed; verify variant at checkout. |
| E21 | 2 | [M2.5 nylon PCB mounting kit,4sets](https://www.adafruit.com/product/5248) | Adafruit5248 | $3.00 | Observed listing (2026-10-15). 2 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| E20 | 2 | [Limit brackets/flags and fasteners](https://www.mcmaster.com/slotted-angle-brackets/) | FIELD-FIT | $8.00–$20.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two field-fitted switch mounts/flags and screws, unresolved design. |
| S01 | 1 | [XIAO ESP32-C3](https://www.seeedstudio.com/Seeed-XIAO-ESP32C3-p-5431.html) | 113991054 | $4.90 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| S02 | 1 | [INA219 current monitor](https://www.adafruit.com/product/904) | Adafruit904 | $9.95 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| S03 | 1 | [SHT41 room temperature sensor](https://www.adafruit.com/product/5776) | Adafruit5776 | $5.95 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| S04 | 1 | [Schottky diode1A40V](https://www.digikey.com/en/products?keywords=1N5819) | 1N5819 | $0.30–$1.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. One diode; exact maker/price unselected. |
| S05 | 2 | [10k ohm1/4W pull-down](https://www.digikey.com/en/products?keywords=CF14JT10K0) | CF14JT10K0 | $0.20–$1.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Two resistors, minimum purchase allowance. |
| T01 | 1 | [8mm H7 hand reamer](https://www.mcmaster.com/hand-reamers/) | 8mm H7 straight hand reamer | Unquoted / excluded | Included in machining scope instead (2026-10-15). Shop to supply finished 8H7 bores; do not buy a reamer for one build. No $0 tool price implied; precision finishing must be included in the CNC quote. |
| V02 | 2 | [4mm ID /6mm OD /11mm spacer](https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-11mm-length-4-pack/) | 1502-0006-0110 | $2.34 | Observed listing (2026-10-15). 1 purchase pack(s), 4 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| V03 | 2 | [4mm ID /6mm OD /5mm spacer](https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-5mm-length-4-pack/) | 1502-0006-0050 | $1.94 | Observed listing (2026-10-15). 1 purchase pack(s), 4 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| B20 | 2 | [M4x20 button-head screw](https://www.mcmaster.com/button-head-screws/thread-size~m4/) | ISO7380-1 M4x20 | $4.00–$8.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Small pack of M4x20 button screws. |
| B30 | 2 | [M4x30 button-head screw](https://www.mcmaster.com/button-head-screws/thread-size~m4/) | ISO7380-1 M4x30 | $4.00–$8.00 | Allowance, not a quote (unpriced). Total allowance for this line, including small packs where applicable. Small pack of M4x30 button screws. |
| F40 | 4 | [M4x0.7 x10 DIN7991 flat-head socket screw](https://www.kljack.com/products/-4c10kfc-10/) | K.L. Jack .4C10KFC/10 | $6.00 | Prior observation (2026-10-14). 1 purchase pack(s), 100 per pack. Retained from prior BOM observation; not refreshed this turn. |
| E30 | 1 | [1 inch snap-in access-hole plug, black nylon](https://www.digikey.com/en/products/detail/heyco-products-corporation/2713/15906727) | Heyco 2713 / DP1000 | $0.16 | Observed listing (2026-10-15). 1 purchase pack(s), 1 per pack. Listed USD price; tax, freight and possible checkout tariffs excluded. Availability not guaranteed. |
| Q01_body | 1 | [Q01_body](https://sendcutsend.com/services/cnc-machining/) | Q01_body | Unquoted / excluded | Quote required (2026-10-15). One piece, 6061-T6, as-machined, all specified finishing/taps. No price or credible upper bound obtained. Not zero; excluded from stock subtotal. |
| Q02_cover | 1 | [Q02_cover](https://sendcutsend.com/services/cnc-machining/) | Q02_cover | Unquoted / excluded | Quote required (2026-10-15). One piece, 6061-T6, as-machined, all specified finishing/taps. No price or credible upper bound obtained. Not zero; excluded from stock subtotal. |
| Q03_bridge | 1 | [Q03_bridge](https://sendcutsend.com/services/cnc-machining/) | Q03_bridge | Unquoted / excluded | Quote required (2026-10-15). One piece, 6061-T6, as-machined, all specified finishing/taps. No price or credible upper bound obtained. Not zero; excluded from stock subtotal. |

[Download CSV](output/pricing.csv) · [Machine-readable totals](output/pricing_summary.json) · [Design BOM](PARTS_LIST.md) · [Machining scope](MANUFACTURING.md)

Rebuild with `python3 revisions/rev-q-machined/pricing/build_pricing.py`. The generator checks every ID, quantity, SKU and priced pack count against the preserved Q5 BOM, and checks the preserved Q5 native CAD SHA256 before writing the report.
