# McMaster consolidation comparison

24 October 2026 · ZIP 94131 · fixed T8.1 mechanism and M2 circuit · no orders or cart changes.

**Recommendation: keep the current VE1 orders.** Ten standard hardware lines have nominally interchangeable McMaster candidates, but their minimum packs cost **$85.11 versus $6.86**. The two unmatched finishing-washer lines remain at BelMetric, so this move removes no supplier. McMaster can supply more of the hardware, but this particular order becomes more expensive.

## Total including the shipping information actually available

Let **S₀** be current McMaster freight, **S₁** the enlarged McMaster basket's freight, and **B₁** the reduced BelMetric basket's freight. Both McMaster rates remain unconfirmed at the user's prior instruction. Do not call either comparison a final delivered total. Tax, custom fabrication and printing are additional throughout.

| Scenario | Comparable total | Supplier shipments | Status |
|---|---:|---:|---|
| Current VE1 orders | **$521.77 + S₀** | **7** | Includes $62.55 previously quoted freight and $31.09 estimated tariff |
| Move the ten matched hardware lines to McMaster | **$590.82 + B₁ + S₁** | **7** | Parts packs priced; two finishing washers stay at BelMetric |
| Same move, using BelMetric's previous $9.20 rate | **$600.02 + S₁** | **7** | Shipping sensitivity, not a fresh reduced-basket quote |
| Optimistically eliminate BelMetric entirely | **At least $589.12 + S₁**, plus the two finishing-washer purchases | 6 only if suitable washers are qualified | Cost lower bound, not an approved replacement basket; assumes zero extra cost for those washers |

At equal McMaster freight, the ten-line move adds **$78.25** if BelMetric keeps its old rate. Even free BelMetric shipping leaves it **$69.05 more expensive**. Even the optimistic six-supplier lower bound is **$67.35 more expensive before paying for the two missing washers**. Enlarged McMaster merchandise is $219.96 instead of $134.85. No freight reduction has been invented to make consolidation appear cheaper.

## Exact pack comparison

The required piece count is unchanged. The candidate basket buys 585 pieces to supply 54 required pieces; existing BelMetric purchases supply those 54 individually. More corrosion-resistant 316 options are used where their smaller packs cost less than the 18-8 alternative. These are sourcing candidates based on catalog dimensions/standards, not received-part inspections or released BOM substitutions.

| Ref | Required | McMaster candidate | Minimum purchase | Current line | McMaster line |
|---|---:|---|---:|---:|---:|
|L_M3_20|8|[91292A123](https://www.mcmaster.com/91292A123/) — M3x0.5 x20 socket head, DIN912,18-8;5.5mm head x3mm high|100|$0.88|$9.69|
|L_M3_NUT|10|[94150A325](https://www.mcmaster.com/94150A325/) — M3x0.5 DIN934;5.5mm AF x2.4mm high;316 stainless|50|$0.70|$3.79|
|L_M3_WASHER|8|[93475A210](https://www.mcmaster.com/93475A210/) — M3 DIN125;3.2ID x7OD x0.4–0.6mm;18-8|100|$0.56|$2.89|
|H07|1|[92125A219](https://www.mcmaster.com/92125A219/) — M5x0.8 x70 flat socket head DIN7991;10mm head x2.8mm,90deg;18-8|10|$0.92|$6.70|
|T2_M4_CS12|6|[93395A257](https://www.mcmaster.com/93395A257/) — M4x0.7 x12 flat socket head;8mm head x2.3mm,90deg;316|50|$0.84|$11.87|
|T2_M4_CS20|6|[93395A263](https://www.mcmaster.com/93395A263/) — M4x0.7 x20 flat socket head;8mm head x2.3mm,90deg;316|50|$1.08|$13.36|
|T7_HINGE_WASHER|4|[93475A230](https://www.mcmaster.com/93475A230/) — M4 DIN125;4.3ID x9OD x0.7–0.9mm;18-8|100|$0.28|$3.93|
|T_N4|6|[94150A335](https://www.mcmaster.com/94150A335/) — M4x0.7 DIN934;7mm AF x3.2mm high;316|50|$0.60|$5.61|
|T_N5|2|[90045A112](https://www.mcmaster.com/90045A112/) — M5x0.8 DIN980 top-lock all-metal;8mm AF x4mm high;18-8|25|$0.64|$17.27|
|T_W5|3|[95211A150](https://www.mcmaster.com/95211A150/) — M5 DIN9021;5.3ID x15OD x1.0–1.4mm;316|50|$0.36|$10.00|

## Why the remaining supplier groups stay

| Group | Finding under the fixed-design constraint |
|---|---|
| ServoCity | Retain the matched motor,32mm clamps,bearing cartridge,coupling,60mm D-shaft and spacers. No identical set with the current mounting and shaft interfaces was established at McMaster. Moving just spacers would not eliminate this shipment. |
| AndyMark | Retain the specified 2in/60A Stealth wheel and6mm D-bore hub. No same-interface replacement pair was established; changing roller/hub geometry is outside this comparison. |
| McMaster | Existing eleven lines already total $134.85. No existing McMaster purchase is moved elsewhere. |
| BelMetric | Ten nominal dimensional matches priced above. M4/M5 finishing-washer matches have not been qualified, and the minimum packs already lose on price even assuming those two washers were free. |
| DigiKey | Retain the M2 electronic components and associated package. No complete unchanged circuit/component basket was established at McMaster; buying a cord or fuse there alone would not remove DigiKey freight. |
| Pololu direct | Retain exact2991, whose adjustable current limiting,signal inputs and braking are part of M2. McMaster's exact-part search returned general drives/motors,not that board. An industrial controller substitution would require electrical design work. |
| Winco via DigiKey | Retain30x30mm237-AL-30-30-A-EL,18x18mm holes and3mm pivot pin. Surface-mount and T-slot hinge catalogs did not establish a drop-in match. For example,5537T847 is advertised for30mm framing but its body is2-5/16x1-7/8in,not30x30mm. Rail size is not hinge size. |

This is a comparison of verified candidates, not an assertion that McMaster could never source an unlisted product. **No supplier-removing substitution has been qualified here without changing the current interfaces or circuit.** There is no benefit in moving incidental items while their original supplier still has to ship the specialty parts.

## Important near-matches rejected or not counted

- **Finishing washers:** current BelMetric M4 is11OD/4.5ID/2.5mm high and M5 is14OD/5.5ID/3mm high. McMaster's stainless98472A250 is14OD/4.3ID/2.3mm;98472A300 is16OD/5.3ID/2.8mm. They are different seat/stack geometries. No new clearance/seat design or altered screw stack was adopted just to remove BelMetric. The higher-cost result is already established without resolving those differences. [McMaster catalog](https://www.mcmaster.com/products/countersunk-washers/).
- **Limit switches:** McMaster does offer microload0.1A/IP67 roller switches.8085T114 costs$7.35, but its body is0.78x0.42x0.25in and it uses solder pins; existing D2VW-01L2-1MS has a33x15.9x10.3mm body and molded leads. This is not the same mounting/actuation interface, and a general5A switch is not automatically suitable for the low-current logic. No limit-switch substitution is counted.
- **Power supply:** McMaster3824N142 is12V/12.5A with a4-pin output andC14 input at$89.97. That is already$29.84 above the existing GST120A12-R7B's$44.70+$15.43 tariff, before any freight change. Connector outline,pin polarity and thermal behavior have not been qualified as an exact substitute; the generic label “4-pin DIN” alone is insufficient. No extra power or faster travel is claimed. A cheaper open-frame supply would add mains enclosure/wiring work and is outside the fixed-design comparison.

## Sources and checks

Live McMaster catalog prices and pack sizes are preserved in [evidence](evidence/): M3 socket screws,M4 flat screws,M5x70,hex nuts,DIN125 washers,M5 locknuts,DIN9021 washers,4-pin adapters,snap switches,surface hinges,framing hinges and exact-part searches. Existing [purchase ledger](../purchase_ledger.json) supplies the unchanged vendor costs and quantities; [shipping quote evidence](../value-engineering/README.md) supplies the existing freight and tariffs. No private recipient/address/contact details are saved.

The arithmetic is reproduced by `build_comparison.py`; JSON/CSV and the linked buying-page comparison come from the same inputs. Native CAD hash is checked against the released ledger. No native CAD,manufacturing source,export,circuit,BOM or shopping cart has been changed by this comparison. Existing physical commissioning and supplier preflight remain required.
