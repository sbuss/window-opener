"""Compare sourcing only. Never modify released BOMs, carts or CAD."""
from pathlib import Path
import csv, hashlib, html, json
from decimal import Decimal as D

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
MODEL=ROOT/'revisions/rev-t8-compact-drive'
ledger=json.loads((HERE.parent/'purchase_ledger.json').read_text())
by={r['id']:r for r in ledger['items']}
specs=[
 ('L_M3_20','91292A123',100,'9.69','M3x0.5 x20 socket head, DIN912,18-8;5.5mm head x3mm high','m3-socket-screws.txt'),
 ('L_M3_NUT','94150A325',50,'3.79','M3x0.5 DIN934;5.5mm AF x2.4mm high;316 stainless','hex-nuts.txt'),
 ('L_M3_WASHER','93475A210',100,'2.89','M3 DIN125;3.2ID x7OD x0.4–0.6mm;18-8','din125-washers.txt'),
 ('H07','92125A219',10,'6.70','M5x0.8 x70 flat socket head DIN7991;10mm head x2.8mm,90deg;18-8','m5x70.txt'),
 ('T2_M4_CS12','93395A257',50,'11.87','M4x0.7 x12 flat socket head;8mm head x2.3mm,90deg;316','m4-flat-screw-catalog.txt'),
 ('T2_M4_CS20','93395A263',50,'13.36','M4x0.7 x20 flat socket head;8mm head x2.3mm,90deg;316','m4-flat-screw-catalog.txt'),
 ('T7_HINGE_WASHER','93475A230',100,'3.93','M4 DIN125;4.3ID x9OD x0.7–0.9mm;18-8','din125-washers.txt'),
 ('T_N4','94150A335',50,'5.61','M4x0.7 DIN934;7mm AF x3.2mm high;316','hex-nuts.txt'),
 ('T_N5','90045A112',25,'17.27','M5x0.8 DIN980 top-lock all-metal;8mm AF x4mm high;18-8','m5-locknuts.txt'),
 ('T_W5','95211A150',50,'10.00','M5 DIN9021;5.3ID x15OD x1.0–1.4mm;316','m5-wide-washers.txt'),
]
rows=[]
for ref,sku,size,price,fit,evidence in specs:
    original=by[ref]
    assert original['need']<=size
    text=(HERE/'evidence'/evidence).read_text()
    assert sku in text and price in text,(sku,price)
    rows.append(dict(ref=ref,item=original['item'],need=original['need'],
        existing_cost=D(str(original['line_total'])),mcmaster_sku=sku,
        pack_size=size,packs=1,received=size,mcmaster_cost=D(price),
        url='https://www.mcmaster.com/'+sku+'/',nominal_match=fit,evidence=evidence))

money=lambda x:float(round(x,2))
stock=D(str(ledger['stock_subtotal_usd']))
shipping=D(str(ledger['known_shipping_usd']))
tariff=D(str(ledger['tariff_estimate_usd']))
bel_total=sum(D(str(r['line_total'])) for r in by.values() if r['vendor']=='BelMetric')
bel_freight=D('9.20')
replaced=sum(r['existing_cost'] for r in rows)
replacement=sum(r['mcmaster_cost'] for r in rows)
unchanged_shipping=shipping-bel_freight
alternative_stock=stock-replaced+replacement
remaining_bel=bel_total-replaced
current=stock+shipping+tariff
alternative_without_bel_freight=alternative_stock+unchanged_shipping+tariff
alternative_using_previous_bel_rate=alternative_without_bel_freight+bel_freight
full_hardware_lower_bound=stock-bel_total+replacement+unchanged_shipping+tariff
report=dict(date='2026-10-24',delivery_zip='94131',scope='Fixed T8.1 geometry and M2 circuit; comparison only',
    recommendation='Retain current VE1 purchasing route; no substitution applied',
    current_subtotal_excluding_tax_mcmaster_freight_custom_printing=money(current),
    current_known_shipping=money(shipping),current_tariff_estimate=money(tariff),
    current_mcmaster_merchandise=134.85,current_fulfillment_groups=7,
    ten_line_move=dict(existing_merchandise=money(replaced),replacement_merchandise=money(replacement),
        required_pieces=sum(r['need'] for r in rows),received_pieces=sum(r['received'] for r in rows),
        new_mcmaster_merchandise=money(D('134.85')+replacement),
        remaining_belmetric_merchandise=money(remaining_bel),
        total_stock=money(alternative_stock),unchanged_vendors_quoted_shipping=money(unchanged_shipping),
        subtotal_before_belmetric_and_mcmaster_freight=money(alternative_without_bel_freight),
        subtotal_with_prior_belmetric_shipping=money(alternative_using_previous_bel_rate),
        increase_before_mcmaster_freight_difference=money(replacement-replaced),
        increase_even_if_belmetric_freight_free=money(alternative_without_bel_freight-current),
        fulfillment_groups=7,new_belmetric_shipping_quote_obtained=False),
    optimistic_full_belmetric_removal=dict(subtotal_lower_bound=money(full_hardware_lower_bound),
        increase_lower_bound_before_mcmaster_freight_difference=money(full_hardware_lower_bound-current),
        missing_two_finish_washer_costs=True,qualified_fixed_design_basket=False,
        hypothetical_fulfillment_groups=6),
    shipping_limit='McMaster shipping intentionally unconfirmed per prior user instruction; no payment information or quote email used. A changed BelMetric basket was not quoted. Its previous rate is a sensitivity only.',
    native_sha256=hashlib.sha256((MODEL/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest(),
    design_changed=False,carts_changed=False,orders_placed=False,
    replacements=[{k:money(v) if isinstance(v,D) else v for k,v in r.items()} for r in rows])
assert report['native_sha256']==ledger['native_sha256']
assert (current,replaced,replacement,remaining_bel)==(D('521.77'),D('6.86'),D('85.11'),D('1.70'))
assert (alternative_without_bel_freight,alternative_using_previous_bel_rate,full_hardware_lower_bound)==(D('590.82'),D('600.02'),D('589.12'))
(HERE/'comparison.json').write_text(json.dumps(report,indent=2)+'\n')
with (HERE/'comparison.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(report['replacements'][0]));writer.writeheader();writer.writerows(report['replacements'])

intro='''# McMaster consolidation comparison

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
'''
assert sum(r['need'] for r in rows)==54
assert sum(r['received'] for r in rows)==585
for r in rows:
    intro+=f"|{r['ref']}|{r['need']}|[{r['mcmaster_sku']}]({r['url']}) — {r['nominal_match']}|{r['pack_size']}|${r['existing_cost']:.2f}|${r['mcmaster_cost']:.2f}|\n"
intro+='''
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
'''
(HERE/'README.md').write_text(intro)
# Render a compact user-facing comparison; full row notes remain in the CSV/report.
tr=''.join(f'<tr><td>{html.escape(r["ref"])}</td><td>{r["need"]}</td><td><a href="{r["url"]}">{r["mcmaster_sku"]}</a></td><td>{r["pack_size"]}</td><td>${r["existing_cost"]:.2f}</td><td>${r["mcmaster_cost"]:.2f}</td></tr>' for r in rows)
page='''<!doctype html><html><meta charset="utf-8"><title>McMaster consolidation comparison</title><style>body{font:16px/1.6 system-ui;color:#203943;background:#f7f6f1;max-width:1050px;margin:36px auto;padding:20px}table{border-collapse:collapse;width:100%;background:white;margin:20px 0}td,th{text-align:left;padding:10px;border-bottom:1px solid #d9dfdc}a{color:#176780}.note{padding:16px;background:#e4ede9}</style><p><a href="parts_list.html">Back to buying list</a></p><h1>McMaster consolidation</h1><p class="note"><strong>Keep the current orders.</strong> Moving ten dimension-matched hardware lines to McMaster costs $85.11 instead of $6.86 and removes no supplier. No design,circuit or cart changes.</p><table><tr><th>Route</th><th>Total before tax,custom metal and printing</th><th>Shipments</th></tr><tr><td>Current orders</td><td><strong>$521.77 + current McMaster freight</strong></td><td>7</td></tr><tr><td>Move ten hardware lines</td><td>$590.82 + revised BelMetric and McMaster freight</td><td>7</td></tr><tr><td>Use previous $9.20 BelMetric freight</td><td>$600.02 + revised McMaster freight</td><td>7</td></tr><tr><td>Optimistic full BelMetric removal</td><td>At least $589.12 + finishing washers + revised McMaster freight</td><td>6 only if washers qualify</td></tr></table><p>McMaster freight remains unconfirmed at your earlier request. The changed BelMetric basket was not quoted; $9.20 is its previous quote,not a new one. Even free BelMetric shipping leaves the ten-line move $69.05 more expensive before any McMaster freight difference.</p><h2>Minimum packs versus small quantities</h2><p>Same54 required pieces;McMaster packs deliver585 pieces.316 stainless is used where its smaller packs cost less. These are catalog dimensional comparisons;no substitutions have been applied.</p><table><tr><th>Ref</th><th>Need</th><th>McMaster</th><th>Pack</th><th>Current line</th><th>McMaster line</th></tr>'''+tr+'''<tr><th colspan="4">Ten lines</th><th>$6.86</th><th>$85.11</th></tr></table><h2>What prevents a simpler order</h2><p>The current finishing-washer seats and30x30mm hinge were not matched at McMaster. A hinge advertised for30mm framing is physically much larger. The motor,wheel/hub and2991 driver retain their current interfaces and control behavior.</p><p>McMaster's0.1A roller microswitch is a different mounting size and terminal style. Its nearest four-pin12V supply candidate costs$89.97 before freight,versus$60.13 for the selected supply including tariff;connector and polarity compatibility are not assumed. Buying generic electrical items there would leave DigiKey's circuit-parts shipment in place.</p><p><a href="mcmaster_comparison.csv">Download exact candidate CSV</a></p></html>'''
(MODEL/'output/mcmaster_comparison.html').write_text(page)
(MODEL/'output/mcmaster_comparison.csv').write_bytes((HERE/'comparison.csv').read_bytes())
(HERE/'verification.json').write_text(json.dumps(dict(pass_all=True,source_prices_matched=True,arithmetic_checked=True,required_pieces=54,purchased_pieces=585,native_preserved=True,ledger_preserved=True,physical_validation=False),indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='replacements'},indent=2))
