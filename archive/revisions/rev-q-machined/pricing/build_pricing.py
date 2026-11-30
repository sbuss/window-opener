"""Rebuild dated Q5 budget; no CAD mutations, quotes or purchases."""
from pathlib import Path
from decimal import Decimal as D
import json, csv, hashlib, subprocess
R = Path(__file__).resolve().parents[1]
a = json.loads((R/'pricing/price_inputs.json').read_text())
rows = a['rows']
bom = {r['id']:r for r in json.loads((R/'pricing/bom_q5.json').read_text())}
assert len(rows)==len(bom)==57 and {r['id'] for r in rows}==bom.keys()
assert hashlib.sha256(subprocess.check_output(['git','show','rev-q5-integral-bearings:revisions/rev-q-machined/cad/transom_machined_rev_q.FCStd'],cwd=R)).hexdigest()==a['native_sha256']
for r in rows:
    assert r['quantity']==bom[r['id']]['quantity'] and r['sku']==bom[r['id']]['sku']
    assert r['url'].startswith('https://')
    if r['unit_or_pack_usd'] is not None:
        assert r['buy_packs']==bom[r['id']]['packs']
        assert D(str(r['unit_or_pack_usd']))*r['buy_packs']==D(str(r['low_usd']))==D(str(r['high_usd']))
def totals(rs):
    return [sum((D(str(r[k])) for r in rs if r[k] is not None),D(0)) for k in ('low_usd','high_usd')]
def dollars(x): return f'${x:,.2f}'
def span(v): return dollars(v[0]) if v[0]==v[1] else f'{dollars(v[0])}–{dollars(v[1])}'
categories = ['Mechanical','Controls and wiring','Protection controller','Optional room sensor']
ct = {c:totals([r for r in rows if r['category']==c]) for c in categories}
base = totals([r for r in rows if r['category'] in categories[:3]])
shipping = [D(str(v)) for v in a['shipping_allowance_usd']]
delivered = [base[i]+shipping[i] for i in range(2)]
summary = dict(date=a['date'],model_commit=a['model_commit'],currency='USD',categories=ct,
    stock_base=base,shipping_allowance=shipping,stock_plus_shipping=delivered,
    optional_room_sensor=ct['Optional room sensor'],cnc_quote=None,
    cnc_scenarios=[dict(hypothetical_cnc_usd=q,total_before_tax=[v+D(q) for v in delivered]) for q in a['cnc_scenarios_usd']],
    manufacturing_release=False,native_sha256=a['native_sha256'])
summary['price_status_totals']={s:dict(rows=len([r for r in rows if r['status']==s]),amount=totals([r for r in rows if r['status']==s])) for s in dict.fromkeys(r['status'] for r in rows)}
for status in ('Quote required','Included in machining scope instead'):
    summary['price_status_totals'][status]['amount'] = None
(R/'output/pricing_summary.json').write_text(json.dumps(summary,indent=2,default=float)+'\n')
with (R/'output/pricing.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
md=['# Rev Q5 purchase budget — 2026-10-15','',
    f'**Stock parts: {span(base)}. With a planning shipping allowance: {span(delivered)}, plus the three CNC parts and sales tax.** No CNC quote has been obtained; this is not a complete build quote or a guaranteed price range. Budget assumes one build with new components and whole purchase packs, including surplus screws.','',
    'Matches Q5 geometry commit `aa1a9ff` and all 57 BOM rows. Native CAD and machining exports are unchanged. This dated pricing ledger supersedes inherited price observations for budgeting; the design BOM remains the fit/quantity reference.','',
    '| Category | Budget, USD |','|---|---:|']
for c in categories[:3]: md.append(f'| {c} | {span(ct[c])} |')
md += [f'| **Stock subtotal** | **{span(base)}** |',f'| Shipping allowance | {span(shipping)} |',
    '| CNC body, cover and fixed bridge | **Unquoted; additional** |',
    f'| Optional SHT41 room sensor | {span(ct["Optional room sensor"])} |','',
    'The ESP32 and current monitor are included in the base hardware budget for intended jam/runtime protection. They are not a delivered control system: firmware, wiring integration, limit placement and commissioning remain unfinished. The room sensor is optional if Home Assistant already has a suitable room temperature reading. Your existing Home Assistant kit is assumed; no new hub is budgeted.','',
    '## What is known versus allowed','',
    '| Price status | BOM rows | Line-total sum |','|---|---:|---:|']
for s,t in summary['price_status_totals'].items():
    value='Unquoted / excluded, not $0' if s in ('Quote required','Included in machining scope instead') else span(t['amount'])
    md.append(f'| {s} | {t["rows"]} | {value} |')
md += ['', 'Status sums include the optional room sensor. Allowances are planning judgments, not supplier quotes or caps. Two prices are retained from 2026-10-14 and explicitly marked. Four Adafruit listings (power supply, perfboard, black wire and heat-shrink) were out of stock; their published prices are included as reference values, and replacements may cost more. The hub price is a $2 sale, formerly $6.70.','',
    a['shipping_note'],'',
    'C01 is still an obsolete clamp selection: its $12–$30 line is an allowance for two replacement stock clamps, not a verified orderable fit. The selected SMB bearings and igus bushings are unquoted. A $4.38/each [AMPEC bearing candidate](https://bearingsdirect.com/f626-2rs-miniature-flanged-ball-bearing-6x19x6-sealed/) is not substituted until flange dimensions are confirmed. Motor cable assumes 10 feet bought by length; a full-reel minimum would exceed the allowance.','',
    '## CNC cost sensitivity — examples, not quotes','',
    'These show arithmetic only. They are **not a predicted machining price range**. All three parts are assumed 6061-T6, as-machined, one each, including specified threads, bearing fits and finished 8H7 pivot bores. Do not buy the separate hand reamer if the shop supplies finished bores. Precision finishing is part of the unquoted machining work, not a free operation.','',
    '| Hypothetical CNC quote for all three parts | Project including shipping allowance, before tax |','|---|---:|']
for s in summary['cnc_scenarios']:md.append(f'| {dollars(s["hypothetical_cnc_usd"])} | {span(s["total_before_tax"])} |')
md += ['',
    'Q5 removes 44.7 g (5.2%) of finished custom aluminum relative to Q4. That does not establish a machining saving: billet size, setups, deep-pocket cutting and precision bores can dominate. [SendCutSend offers CNC machining](https://sendcutsend.com/services/cnc-machining/), but no files were uploaded and no quote or purchase was requested.','',
    'Tax, additional duties/tariffs, assembly labor, general tools, redesign/rework, special surface finishes and replacement parts are excluded. The overhung shaft strength and clamp selection remain unresolved and could change the cost. CAD validity is not a manufacturing release.','',
    '## Purchase ledger','',
    'Each amount below is the **whole line purchase cost**, not the cost of only the installed fraction of a pack. “Allowance” links can be catalogs or product families and are not confirmed checkout configurations.','',
    '| ID | Installed qty | Part / source | SKU | Line budget | Basis / status |','|---|---:|---|---|---:|---|']
for r in rows:
    cost=span([D(str(r['low_usd'])),D(str(r['high_usd']))]) if r['low_usd'] is not None else 'Unquoted / excluded'
    note=f"{r['status']} ({r['price_date'] or 'unpriced'}). {r['price_basis']}. {r['note']}".replace('|','/')
    md.append(f"| {r['id']} | {r['quantity']} | [{r['item']}]({r['url']}) | {r['sku']} | {cost} | {note} |")
md += ['', '[Download CSV](output/pricing.csv) · [Machine-readable totals](output/pricing_summary.json) · [Design BOM](PARTS_LIST.md) · [Machining scope](MANUFACTURING.md)', '',
    'Rebuild with `python3 revisions/rev-q-machined/pricing/build_pricing.py`. The generator checks every ID, quantity, SKU and priced pack count against the preserved Q5 BOM, and checks the preserved Q5 native CAD SHA256 before writing the report.']
(R/'PRICING.md').write_text('\n'.join(md)+'\n')
print(json.dumps(summary,indent=2,default=float))
