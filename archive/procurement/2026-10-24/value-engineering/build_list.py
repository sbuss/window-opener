"""Reproduce procurement VE1 without regenerating or changing any CAD."""
from pathlib import Path
from decimal import Decimal
import copy, csv, hashlib, html, json, shutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
Q = HERE.parent
MODEL = ROOT / 'revisions/rev-t8-compact-drive'
CONTROLS = ROOT / 'controls/manual-m2'
BASE = json.loads((HERE / 'baseline_ledger.json').read_text())
rows = copy.deepcopy(BASE['items'])
by = {r['id']: r for r in rows}

def change(ref, **values):
    by[ref].update(values, checked='2026-10-24 live cart')

change('D05', url='https://www.servocity.com/dual-bearing-pillow-block-6mm-bore-/')
change('C_TUBE', need=25, buy=25, unit='foot', unit_price=1.02, line_total=25.50,
       note='Order quantity25 FEET of6959T252, not1 foot. Same25ft nylon conduit as the baseline:20ft route/service loop plus5ft reserve,9.906mm nominal ID. Retain current M16 fittings. Supplier order units are feet even when the catalog describes a25ft length.')
change('W16', vendor='McMaster-Carr', sku='8054T16 — Black, 50 ft',
       item='16 AWG stranded tinned-copper lead wire, 50 ft black spool',
       need=1, buy=1, unit='50 ft spool', unit_price=16.41, line_total=16.41,
       url='https://www.mcmaster.com/8054T16/', required_length_ft=50,
       note='Select BLACK and 50 FT, quantity ONE spool. 26/30 stranded tinned copper; nominal OD 0.09 in / 2.286 mm; UL 1007/1569, VW-1, -40 to 220 F (104.4 C). Same 16 AWG power conductors and 50 conductor-ft allowance. Cut two 20 ft runs, leaving 10 ft for pigtails/slack; label both ends A/B. Retain the 10 A fuse and protected conduit/service loop. Catalog 24 A at 86 F is not the installed hot/bundled ampacity.')
change('W22', vendor='McMaster-Carr', sku='8054T13 — Black, 100 ft',
       item='22 AWG stranded tinned-copper signal wire, 100 ft black spool',
       need=1, buy=1, unit='100 ft spool', unit_price=12.91, line_total=12.91,
       url='https://www.mcmaster.com/8054T13/', required_length_ft=100,
       note='Select BLACK and 100 FT, quantity ONE spool. 7/30 stranded tinned copper; nominal OD 0.06 in / 1.524 mm; UL 1007/1569, VW-1, -40 to 220 F (104.4 C). Four 20 ft signal runs use 80 ft; add W22_RESERVE for the original 125 conductor-ft total. Labels OPEN_OUT, OPEN_RETURN, CLOSE_OUT, CLOSE_RETURN at both ends. No motor current in this wire.')
reserve = copy.deepcopy(by['W22'])
reserve.update(id='W22_RESERVE', sku='8054T13 — White, 25 ft',
               item='22 AWG stranded tinned-copper signal wire, 25 ft white spool',
               unit='25 ft spool', unit_price=3.91, line_total=3.91, required_length_ft=25,
               note='Select WHITE and 25 FT, quantity ONE spool. Same 22 AWG / 7-strand / 104.4 C rating as W22. Reserve for local limit branches, controller wiring and slack. Two spools together provide 125 conductor-ft. Received branch routing still determines final cut lengths.')
rows.append(reserve)
change('HS1', sku='Q2-F-RK1-1/8-01-6IN-28 / Q2F5-KIT-ND',
       item='Qualtek 1/8 in heat shrink, 28 pieces x 6 in', unit='refill pack',
       unit_price=1.51, line_total=1.51,
       url='https://www.digikey.com/en/products/detail/qualtek/Q2-F-RK1-1-8-01-6IN-28/1692269',
       note='One 28-piece refill pack, 14 ft total. Q2-F 2:1 flexible flame-retardant polyolefin; operating -55 to 135 C, approvals at 125 C. Supplied ID >=3.2 mm, recovered ID <=1.6 mm. Choose by actual splice diameter; slide on before soldering. This short pack shares the main DigiKey shipment in the verified checkout.')
change('HS2', sku='Q2-F-RK1-1/4-01-6IN-20 / Q2F7-KIT-ND',
       item='Qualtek 1/4 in heat shrink, 20 pieces x 6 in', unit='refill pack',
       unit_price=1.61, line_total=1.61,
       url='https://www.digikey.com/en/products/detail/qualtek/Q2-F-RK1-1-4-01-6IN-20/1692271',
       note='One 20-piece refill pack, 10 ft total. Q2-F 2:1 flexible flame-retardant polyolefin; operating -55 to 135 C, approvals at 125 C. Supplied ID >=6.4 mm, recovered ID <=3.2 mm. Use for bulky joints >=3.2 mm, not a loose sleeve on a single small conductor; use HS1 where it fits. Shares the main DigiKey shipment in the verified checkout.')
change('DRV1', url='https://www.pololu.com/product/2991',
       note='Same Pololu 2991 driver, purchased DIRECT from Pololu. Verified residential 94131 shipping $6.45, versus $9.95 via DigiKey. One board only; removed from DigiKey cart. Retain the M2 18k VREF resistor, signal logic, terminal-block power connections and commissioning procedure. No circuit substitution.')
by['TVS1']['sku'] = '1.5KE18CA-E3/54GICT-ND'

order = ['ServoCity', 'AndyMark', 'McMaster-Carr', 'BelMetric', 'DigiKey', 'Pololu', 'JW Winco']
rows.sort(key=lambda r: (order.index(r['vendor']), r['category'], r['id']))
subtotal = round(sum(r['line_total'] for r in rows), 2)
shipping = dict(ServoCity=11.99, AndyMark=9.52, BelMetric=9.20,
                DigiKey=8.49, Pololu=6.45, **{'JW Winco':16.90})
baskets = [dict(vendor=v, subtotal_usd=round(sum(r['line_total'] for r in rows if r['vendor']==v),2),
                lines=sum(r['vendor']==v for r in rows), shipping_usd=shipping.get(v)) for v in order]
native = hashlib.sha256((MODEL/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest()
assert native == BASE['native_sha256'], 'Native CAD changed: audit before publishing this procurement revision'
report = dict(revision='T8.1 + manual M2 / procurement VE1', date='2026-10-24', delivery_zip='94131',
              stock_subtotal_usd=subtotal, shipping_tax_custom_printing_excluded=True,
              known_shipping_usd=round(sum(shipping.values()),2), tariff_estimate_usd=31.09,
              quoted_subtotal_before_tax_and_mcmaster_shipping_usd=round(subtotal+sum(shipping.values())+31.09,2),
              previous_comparable_subtotal_usd=624.11,
              comparable_reduction_usd=round(624.11-subtotal-sum(shipping.values())-31.09,2),
              final_delivered_total_usd=None, fulfillment_groups=7, items=rows, baskets=baskets,
              purchase_release='Procurement substitutions checked; existing physical commissioning and supplier preflight remain',
              mcmaster_shipping='Unconfirmed at user request; revised basket has 11 lines, freight may differ from old basket',
              orders_placed=False, native_sha256=native)
(Q/'purchase_ledger.json').write_text(json.dumps(report,indent=2)+'\n')
# Repair the obsolete bearing purchase link in mechanical purchasing exports too.
mechanical=json.loads((MODEL/'output/bom.json').read_text())
for item in mechanical:
    if item['id']=='D05': item['url']=by['D05']['url']
(MODEL/'output/bom.json').write_text(json.dumps(mechanical,indent=2)+'\n')
with (MODEL/'output/bom.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(mechanical[0]));w.writeheader();w.writerows(mechanical)
fields = ['id','category','vendor','sku','item','need','buy','unit','unit_price','line_total','url','note','checked','required_length_ft']
with (Q/'purchase_ledger.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)

# Keep the electrical purchasing BOM synchronized; circuit and schematic are unchanged.
m2 = json.loads((HERE/'baseline_m2_bom.json').read_text())
for item in m2['items']:
    replacement = next(r for r in rows if r['id']==item['id'])
    for dest, source in [('part','item'),('sku','sku'),('quantity','buy'),('unit','unit'),
                         ('unit_price','unit_price'),('url','url'),('note','note'),('vendor','vendor'),('checked','checked')]:
        item[dest] = replacement[source]
    if item['id'] in ('W16','W22','DRV1'): item.pop('dk_part',None)
    if item['id']=='HS1': item['dk_part']='Q2F5-KIT-ND'
    if item['id']=='HS2': item['dk_part']='Q2F7-KIT-ND'
    if item['id']=='TVS1': item['dk_part']='1.5KE18CA-E3/54GICT-ND'
m2['items'].append(dict(id='W22_RESERVE',part=reserve['item'],sku=reserve['sku'],quantity=1,
                        unit=reserve['unit'],unit_price=3.91,url=reserve['url'],note=reserve['note'],
                        vendor='McMaster-Carr',checked='2026-10-24 live cart'))
m2.update(procurement_revision='VE1', stock_electrical_subtotal_usd=round(sum(float(i['unit_price'])*i['quantity'] for i in m2['items']),2))
(CONTROLS/'bom.json').write_text(json.dumps(m2,indent=2)+'\n')
with (Q/'digikey_import.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['Part Number','Quantity','Customer Reference'])
    for r in m2['items']:
        if r['vendor']=='DigiKey':w.writerow([r.get('dk_part',r['sku']),r['quantity'],r['id']])
    w.writerow(['237-AL-30-30-A-EL',1,'H01'])

notes = [
 'A further exact-part deal check found no meaningful additional confirmed delivered saving. Newark adds a supplier for only $0.36 supply-only savings. TME is accessible again, but its live US supply price is $61.46 before freight, exceeding DigiKey supply plus tariff at $60.13. No user security verification is pending and no combined TME saving is claimed. Current VE1 quantities and prices are retained; see the linked deal comparison.',
 'Same motor, drivetrain, spring, hinge, power supply, driver, fuse and end switches. Hold-to-run logic and electrical braking are unchanged. No CAD or SendCutSend file changes are needed for these wire/package/vendor substitutions.',
 'Wire is ordered by spool quantity: ONE 50 ft black 16 AWG spool, ONE 100 ft black 22 AWG spool and ONE 25 ft white 22 AWG spool. Do not order 50/100/25 spools. Label the separately cut conductors at both ends.',
 'Retain the existing flexible conduit and M16 fittings. Six replacement conductors occupy approximately 20.1% nominal conduit area; the jackets are rated 220 F / 104.4 C. This does not raise the motor or complete assembly temperature limit.',
 'DigiKey has 18 direct lines plus one separately fulfilled Winco hinge. Pololu 2991 is ordered directly; do not order it again through DigiKey. Short Qualtek refill packs replace both long heat-shrink tubes and eliminate their independent package charges.',
 'Quoted shipping is $62.55 plus unconfirmed McMaster freight. DigiKey estimated tariff is $31.09. Taxes, custom metal and printing are additional. McMaster shipping remains intentionally unconfirmed and the added wire spools may change it; $102.34 is the reduction before that unknown freight difference.',
 'DigiKey checkout for its 19 lines displays $143.72 merchandise + $25.39 shipping (including Winco) + $31.09 estimated tariff + $15.08 estimated tax = $215.28. McMaster revised merchandise is $134.85.',
 'Existing 49-turn travel, traction, endpoint overrun, shaft alignment and hot-soak commissioning remain required. No physical installation or operating-temperature qualification is inferred from a purchasing check.',
 'Use the T8.1 custom metal/ASA files already released. Keep the existing factory/OEM fasteners, M3 electrical fixing allowances and M4/M5 standardized hardware.',
]
md=['# Current buying list — T8.1 / manual M2 / procurement VE1','',
    '**$428.13 stock parts. $521.77 including confirmed shipping and estimated tariffs, before tax, McMaster shipping, fabrication and printing.**',
    '', '24 October 2026 · delivery ZIP 94131 · no purchases made.', '',
    'This supersedes the earlier $494.41 live stock basket / $624.11 comparable subtotal. The confirmed reduction is **$102.34 before any McMaster freight difference**. See [substitution and fit audit](value-engineering/README.md).','',
    '|Vendor|Lines|Parts|Quoted shipping|','|---|---:|---:|---:|']
for b in baskets:md.append(f'|{b["vendor"]}|{b["lines"]}|${b["subtotal_usd"]:.2f}|'+('Unconfirmed' if b['shipping_usd'] is None else f'${b["shipping_usd"]:.2f}')+'|')
for v in order:
    md += ['',f'## {v}','','|Ref|Exact item / purchase link|Buy|Line|','|---|---|---:|---:|']
    for r in rows:
        if r['vendor']==v:md.append(f'|{r["id"]}|[{r["item"]} — {r["sku"]}]({r["url"]})|{r["buy"]} {r["unit"]}|${r["line_total"]:.2f}|')
md += ['','## Ordering and commissioning','']+['- '+n for n in notes]
md += ['','[Buying CSV](purchase_ledger.csv) · [DigiKey import](digikey_import.csv) · [M2 wiring](../../controls/manual-m2/README.md) · [Current model](../../revisions/rev-t8-compact-drive/output/comparison.html)']
(Q/'BUYING_LIST.md').write_text('\n'.join(md)+'\n')
page=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Current transom buying list — VE1</title><style>body{font:16px/1.5 system-ui;background:#f5f4ee;color:#263c43;margin:0}main{max-width:1100px;margin:auto;padding:25px}section{background:#fff;padding:18px;margin:20px 0;border:1px solid #ccd5d0;border-radius:6px}table{border-collapse:collapse;width:100%}td,th{padding:9px;text-align:left;border-bottom:1px solid #ddd}a{color:#167383}small,details{font-size:13px}.scroll{overflow:auto}.note{border-left:4px solid #627c68;padding:12px;background:#e9eee5}@media(max-width:650px){table{min-width:600px}}</style><main>',
      '<h1>Transom opener / current buying list</h1><p><strong>$428.13 parts · $521.77 with known shipping and estimated tariffs</strong><br>Additional: tax, McMaster shipping, fabrication and printing.<br>Procurement VE1 · 24 October 2026 · ZIP 94131</p>',
      '<p class="note">$102.34 lower than the previous comparable subtotal, before any change in McMaster freight. Same motor, controls and mechanical design. No orders placed.</p>',
      '<p><a href="comparison.html">Current model</a> · <a href="current_purchase_ledger.csv">Buying CSV</a> · <a href="current_digikey_import.csv">DigiKey import</a> · <a href="manual_wiring.html">Wiring</a> · <a href="sendcutsend_rev_t8.zip">SendCutSend ZIP</a> · <a href="#savings">Savings / fit audit</a> · <a href="deal_check.html">Further deal comparison</a> · <a href="mcmaster_comparison.html">McMaster consolidation</a></p>',
      '<section id="savings"><h2>Where the $102.34 reduction comes from</h2><table><tr><th>Change</th><th>Reduction</th></tr><tr><td>Same gauges and lengths of wire, from McMaster</td><td>$61.75</td></tr><tr><td>Short heat-shrink refill packs and combined shipping</td><td>$38.49</td></tr><tr><td>Same driver, direct from Pololu</td><td>$3.50</td></tr><tr><td>Increase in quoted tariff</td><td>−$1.40</td></tr></table><p>Same motor, circuit and metal/printed parts. New wire nominal diameters fit the existing conduit at20.1% area fill; wire rating104.4°C. Existing hot-operation limits and physical commissioning remain. McMaster freight is unconfirmed and could change with the added spools; this reduction excludes that difference.</p></section>']
for b in baskets:
    freight='Freight unconfirmed at your request.' if b['shipping_usd'] is None else f'Quoted freight ${b["shipping_usd"]:.2f}.'
    page += [f'<section><h2>{b["vendor"]} / ${b["subtotal_usd"]:.2f}</h2><p>{freight}</p><div class="scroll"><table><tr><th>Ref</th><th>Item / exact configuration</th><th>Buy</th><th>Line</th></tr>']
    for r in rows:
        if r['vendor']==b['vendor']:page.append(f'<tr><td>{r["id"]}</td><td><a href="{html.escape(r["url"])}">{html.escape(r["item"])}</a><br><small>{html.escape(r["sku"])}</small><details><summary>Selection notes</summary>{html.escape(r["note"])}</details></td><td>{r["buy"]} {html.escape(r["unit"])}</td><td>${r["line_total"]:.2f}</td></tr>')
    page += ['</table></div></section>']
page += ['<h2>Ordering notes</h2>']+['<p>'+html.escape(n)+'</p>' for n in notes]+['</main></html>']
(MODEL/'output/parts_list.html').write_text('\n'.join(page)+'\n')
deal_readme=Q/'deal-check/README.md'
if deal_readme.exists():
    # Preserve readable sourcing evidence beside the buying page without new dependencies.
    import re
    text=html.escape(deal_readme.read_text())
    text=re.sub(r'\[([^\]]+)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',text)
    (MODEL/'output/deal_check.html').write_text('<!doctype html><meta charset="utf-8"><title>Exact-part deal comparison</title><style>body{font:16px/1.6 system-ui;max-width:1100px;margin:40px auto;padding:20px;color:#203943;background:#f7f6f1}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}a{color:#176780}</style><p><a href="parts_list.html">Back to current buying list</a></p><pre>'+text+'</pre>')
for name in ['purchase_ledger.csv','digikey_import.csv']:shutil.copyfile(Q/name,MODEL/'output'/('current_'+name))
(ROOT/'PARTS_TO_BUY.md').write_text('# Current transom buying list\n\n[Current VE1 list](procurement/2026-10-24/BUYING_LIST.md): **$428.13 stock parts; $521.77 including quoted shipping and estimated tariffs**, before tax, McMaster shipping, custom metal and printing. $102.34 lower than the prior comparable subtotal, before unknown McMaster freight differences.\n\n[Shopping page](revisions/rev-t8-compact-drive/output/parts_list.html) · [Savings and substitution audit](procurement/2026-10-24/value-engineering/README.md) · [Manual wiring](controls/manual-m2/README.md).\n\nSame T8.1 native CAD and manufacturing files. Wire gauges/total lengths, motor, driver and circuit remain unchanged. Supplier preflight and physical commissioning remain required. No orders placed.\n')
assert subtotal==428.13
assert report['known_shipping_usd']==62.55
assert report['quoted_subtotal_before_tax_and_mcmaster_shipping_usd']==521.77
assert report['comparable_reduction_usd']==102.34
consolidation_builder=Q/'mcmaster-consolidation/build_comparison.py'
if consolidation_builder.exists():
    import runpy
    runpy.run_path(str(consolidation_builder),run_name='__main__')
    with (ROOT/'PARTS_TO_BUY.md').open('a') as f:
        f.write('\n[McMaster consolidation comparison](procurement/2026-10-24/mcmaster-consolidation/README.md): comparison only; current orders retained.\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['items','baskets']},indent=2))
