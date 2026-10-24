"""Publish one current, vendor-grouped T7 + M1 buying list."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import csv, hashlib, html, json

R=Path(__file__).resolve().parent; ROOT=R.parents[1]
T7=ROOT/'revisions/rev-t7-measured-fit'
hold_note='Purchasing revision required: the user now aims for a 10–15 second stroke (15 seconds is a goal, not a hard limit), reports 49 pulley turns to a high-friction opening position, and may need up to 10 lbf net rope pull. The open limit must stop before the observed metal contact, allowing for stopping motion. A bucket test gives about 8.8 lbf to back away from that contact; this is not a normal operating-load reading. A clear near-open closing-start test is about 6 lbf, interpreting 2.7 L as extra water under the same protocol. Opening starts at about 6.6 lbf (3 L extra) and then runs with slightly over 2.2 lbf (just over 1 L extra). These are approximate added-water readings; full-stroke maxima remain unverified. T7/M1 below describes the previous slow drive. Do not order the motor/control kit or fabricate these files for the faster version until its coordinated revision is checked. The $326.57 subtotal is historical, not the revised project price.'
money=lambda x:Decimal(str(x)).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)
core=json.loads((T7/'output/bom.json').read_text())
rows=[]
for r in core:
    vendor='E-S Motor (via RobotShop)' if r['id']=='D01' else r['vendor']
    rows.append(dict(id=r['id'], category='mechanism', vendor=vendor, sku=r['sku'], item=r['item'],
        need=r['quantity'], buy=r['order_quantity'], unit=r['order_unit'], unit_price=str(r['unit_price_usd']),
        line_total=f"{r['line_total_usd']:.2f}", url=r['url'], note=r['note'], checked=r['checked'], evidence=r['evidence']))

electrical=json.loads((ROOT/'controls/manual-m1/bom.json').read_text())
for r in electrical['items']:
    rows.append(dict(id=r['id'], category='manual controls', vendor='DigiKey', sku=r['sku'], item=r['part'],
        need=r['quantity'], buy=r['quantity'], unit=r['unit'], unit_price=r['unit_price'],
        line_total=str(money(Decimal(r['unit_price'])*r['quantity'])), url=r['url'], note=r['note'],
        checked=electrical['checked'], evidence='evidence/electronics_web.json'))

extra=[
    ('C_FIT','6963T93','M16 straight fitting for 5/16 trade MPT conduit',2,'each','9.49',
     'One at opener, one at wall box. Fits existing16.5mm base entry and27mm cover clearance;M16 threaded length11.43mm. No extra gasket in the checked stack;no enclosure IP claim.'),
    ('C_NUT','7877N128','M16 conduit fitting locknut',2,'each','2.52',
     'Matching stock nylon nut,22mm AF,5mm thick. One per fitting. At opener,1.6802mm nominal thread remains beyond fully engaged nut.'),
    ('C_TUBE','6959T252','UV-resistant flexible nylon MPT conduit, 5/16 trade',1,'25 ft length','25.50',
     'Select25ft from parent6959T25;price$1.02/ft. For the 20 ft main route (including its moving loop), plus 5 ft reserve for local protection. Two 4 ft limit branches would exceed that reserve; use protected factory leads or measure extra branch conduit before ordering. OD12.954, ID9.906mm, min bend radius25.4mm. Rated -10 to 245°F. Leave the moving loop free;support the fixed run with site-appropriate clips.'),
]
for ident, sku, item, buy, unit, price, note in extra:
    parent='6959T25' if ident=='C_TUBE' else sku
    rows.append(dict(id=ident, category='installation', vendor='McMaster-Carr', sku=sku, item=item,
        need=buy, buy=buy, unit=unit, unit_price=price, line_total=str(money(Decimal(price)*buy)),
        url=f'https://www.mcmaster.com/{parent}/', note=note, checked='2026-10-23',
        evidence=f'evidence/McMaster_{parent}.txt'))

for ident, item in [('L_M3_20','M3x20 stock socket screw for factory limit holes'),('L_M3_NUT','M3 stock hex nut'),('L_M3_WASHER','M3 stock flat washer')]:
    data=json.loads((R/'evidence'/(ident+'.json')).read_text());r=data['items'][0]
    rows.append(dict(id=ident, category='installation', vendor='BelMetric', sku=r['sku'], item=item,
        need=4, buy=4, unit='each', unit_price=str(r['price']), line_total=str(money(Decimal(str(r['price']))*4)),
        url=data['url'], checked='2026-10-23', evidence=f'evidence/{ident}.json',
        note='Allowance for two screws per limit, directly on an accessible existing frame face. Do not countersink the plastic switch body. Confirm screw length against actual frame thickness and locate limits during installation;these field positions are not modeled. If a separate bracket is required, select it after this dry fit rather than buying a generic bracket blindly.'))

order=['goBILDA','AndyMark','McMaster-Carr','BelMetric','DigiKey','E-S Motor (via RobotShop)','JW Winco']
rows.sort(key=lambda r:(order.index(r['vendor']), r['category'], r['id']))
baskets=[]
for vendor in order:
    items=[r for r in rows if r['vendor']==vendor]
    baskets.append(dict(vendor=vendor, lines=len(items), subtotal_usd=str(sum((Decimal(r['line_total']) for r in items), Decimal(0))),
        known_shipping_usd='16.90' if vendor=='JW Winco' else None,
        shipping_note='Separate marketplace shipment;listed flat freight $16.90.' if vendor=='JW Winco' else
          'Marketplace fulfillment by E-S Motor;does not combine with RobotShop-stocked goods.' if vendor.startswith('E-S') else
          'Group all these lines into one order;freight and tax require cart confirmation for 94131.'))
total=sum((Decimal(r['line_total']) for r in rows), Decimal(0))
report=dict(date='2026-10-23', revision='T7 purchasing P1 + manual M1', delivery_zip='94131',
    purchasing_release_status='superseded_for_new_speed_requirement', purchasing_release_note=hold_note,
    route_ft=20, conductor_ft=75, conduit_ft=25, purchase_lines=len(rows), fulfillment_groups=len(baskets),
    prior_fulfillment_groups=8, stock_subtotal_usd=str(total), known_marketplace_shipping_usd='16.90',
    delivered_total_usd=None, tax_not_quoted=True, other_shipping_not_quoted=True,
    custom_fabrication_not_quoted=True, custom_metal_parts=4, printed_cover_halves=2,
    stock_except_approved_housing_base_and_attachment_plates=True,
    native_sha256=hashlib.sha256((T7/'cad/transom_hybrid_rev_t7.FCStd').read_bytes()).hexdigest(),
    native_geometry_changed=False, sendcutsend_geometry_changed=False,
    purchasing_interface_check='purchase_fit_checks.json', baskets=baskets, items=rows)
(R/'purchase_ledger.json').write_text(json.dumps(report, indent=2)+'\n')
with (R/'purchase_ledger.csv').open('w', newline='') as f:
    writer=csv.DictWriter(f, fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
with (R/'digikey_import.csv').open('w', newline='') as f:
    writer=csv.writer(f);writer.writerow(['Part Number','Quantity','Customer Reference'])
    dk_skus={'SW1':'EG2419-ND','LO,LC':'SW438-ND','DO,DC':'SB560-TDICT-ND','TVS1':'1.5KE18CA-E3/54GICT-ND','C1':'399-C315C104K5R5TA-ND','J1':'SC3511-ND','W1':'216-3051SL013-DS-ND','HS1':'A018B-4-ND','HS2':'A014B-4-ND','JX,JP,JQ,JY':'2946-221-413-ND','BOX1':'HM1792-ND'}
    for r in electrical['items']:
        writer.writerow([dk_skus.get(r['id'], r['sku'].replace(', Digi-Spool cut length','')), r['quantity'], r['id']])

notes=[hold_note,
 'The 28 mm usable front flat accepts the 22 mm keeper: 6 mm total spare length. Native placement has 1 mm and 5 mm end margins. Keep the approved jaw plates; no filing of the existing yoke is specified.',
 'The user approved keeping the simple attachment plates. Custom pieces are S01 metal base, S02 rear hanger, S03 front plate, S04 keeper and two printed ASA cover halves. All other mechanism components and hardware are stock.',
 'McMaster 8896T104 replaces Ace National N222-422 with matching mounting interfaces. The catalogs use different height conventions: 2 inch inside height corresponds to approximately 2.25 inch overall. This saves $4.74 and removes the Ace shipment. Use its two included nuts.',
 'Keep all ten goBILDA lines together. RobotShop lists some matching items on demand, and its coupler dimensions conflict with the current manufacturer listing. Moving only some parts would not remove the goBILDA order. AndyMark direct has the exact 60A wheel and $2 hub; its hub at RobotShop was $6.40 and on demand.',
 'BelMetric supplies individual metric hardware. Mechanism screws remain M4/M5. Factory microswitch holes use the separate M3 fixing allowance; do not countersink plastic.',
 'Choose DigiKey fulfillment for the 14 manual electrical lines. The Winco hinge is a separate marketplace shipment with $16.90 listed freight. E-S Motor fulfills the motor separately through RobotShop. The plan has seven fulfillment groups across six storefronts; remaining freight needs cart confirmation for 94131.',
 'The 20 ft main route uses 40 ft of conductor. Buy 75 ft total 22 AWG, 105°C wire: this allows up to 4 ft per limit branch, about 1 m internal wiring and 20% cutting/slack margin. Label both ends of every conductor.',
 'The 25 ft flexible conduit purchase covers the 20 ft main route, including its moving loop, plus 5 ft reserve. It does not cover two additional 4 ft conduit branches. Use protected factory leads/local sleeving or measure extra branch conduit if needed. Rigid wall conduit can be a Home Depot pickup, but this matched continuous flexible run avoids transition fittings. Support the fixed run and leave the moving loop free.',
 'Manual M1 is attended hold-to-run. Endpoint limits inhibit their respective direction; releasing the switch stops motion. No ESP or smart-home parts are included. The 2 A fuse protects wiring and does not reliably trip at the published 1.6 A motor stall.',
 'Historical motor audit: E-S rated torque 1.353 Nm at 14 RPM gives 2.40x the former 0.565 Nm demand from a 5 lbf estimate. This selection is superseded for the new 10–15 second stroke. User estimates about 140F peak; 150F is not a hard requirement. Selected motor ambient/duty limits and actual traction remain unproven. See research/fast-drive-2026-10-23 for the revised requirements.',
 'Wall anchors, conduit supports, tools and actual limit positions depend on the installation. The M3 allowance permits direct frame mounting if accessible; dry-fit limits against actual travel before drilling. No separate bracket is silently included.',
 'Prices were refreshed on 23 October from exact supplier variants and public pages. Shipping and tax can change at checkout. No orders or carts were changed.',
 'All 13 targeted purchase-interface checks pass. Native CAD and SendCutSend/print geometry remain unchanged: the confirmed 28 mm land already matches the model. The older larger conduit display proxy is retained; the replacement body, nut and thread envelopes were checked independently with no nominal solid interference. Actual centering, wobble, grip, travel and hot operation still need commissioning.',
]

md=['# Current buying list — T7 / manual M1','',
    '**'+hold_note+'**','',
    f'Updated 23 October 2026. Delivery ZIP **94131**. **${total:.2f} stock parts before fabrication, printing, tax and shipping.** Seven fulfillment groups, down from eight. Known Winco marketplace freight adds $16.90; all other freight is unquoted. This is not a delivered project quote.','',
    '**Front clamp measurement resolved:** 28 mm usable flat; 22 mm keeper; 6 mm total spare. Keep the simple attachment plates as approved.','',
    '## One order per fulfillment group','', '|Fulfillment|Lines|Parts subtotal|Shipping status|','|---|---:|---:|---|']
for b in baskets:md.append(f'|{b["vendor"]}|{b["lines"]}|${Decimal(b["subtotal_usd"]):.2f}|{b["shipping_note"]}|')
for vendor in order:
    md+=['', f'## {vendor}','','|Ref|Item / exact SKU|Need|Buy|Price per buy unit|Line|','|---|---|---:|---|---:|---:|']
    for r in rows:
        if r['vendor']==vendor:md.append(f'|{r["id"]}|[{r["item"]} — {r["sku"]}]({r["url"]})|{r["need"]}|{r["buy"]} {r["unit"]}|${Decimal(r["unit_price"]):.5f}|${r["line_total"]}|')
md+=['','## Fit, scope and ordering notes','']+[f'- {s}' for s in notes]
md+=['','[DigiKey upload CSV](digikey_import.csv) · [Full CSV](purchase_ledger.csv) · [Interface checks](purchase_fit_checks.json) · [Wiring instructions](../../controls/manual-m1/README.md) · [Current SendCutSend files](../../revisions/rev-t7-measured-fit/output/sendcutsend_rev_t7.zip) · [Print files](../../revisions/rev-t7-measured-fit/output/asa_print_rev_t7.zip)','']
(R/'BUYING_LIST.md').write_text('\n'.join(md))

esc=html.escape
head='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Current transom buying list</title><style>body{font:16px/1.5 system-ui;margin:0;background:#f5f4ee;color:#263c43}main{max-width:1180px;margin:auto;padding:30px 22px}h1{font-size:32px;line-height:1.1}h2{font-size:22px}h2 span{float:right}section{background:white;padding:20px;margin:22px 0;border:1px solid #d8dfda;border-radius:7px}.summary{font-size:25px}.note{background:#e8efe8;padding:16px;border-left:4px solid #52786b}.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse}th, td{text-align:left;padding:10px 8px;vertical-align:top;border-bottom:1px solid #dce1dc}a{color:#166d78}small, details{font-size:13px}details p{max-width:920px}footer{font-size:14px}button, input{font:inherit;padding:10px}input{width:min(90%,500px)}@media(max-width:700px){main{padding:20px 12px}section{padding:12px}table{min-width:680px}h2 span{float:none;display:block}}@media print{input{display:none}section{break-inside:avoid}}</style><main>'''
page=[head,'<h1>Transom opener / current buying list</h1>', '<p class="note"><strong>'+esc(hold_note)+'</strong></p>', f'<p class="summary">${total:.2f} previous parts · 7 fulfillment groups</p>',
 '<p>23 October 2026 · Delivery 94131 · Manual hold Open / Close; release to stop</p>',
 '<p class="note">Front clamp confirmed: <strong>28 mm flat land / 22 mm keeper</strong>. All hardware is off the shelf; the housing, base and approved attachment plates remain custom. Prices exclude fabrication, printing, tax and shipping. Winco separately lists $16.90 freight.</p>',
 '<p><a href="comparison.html">Current model</a> · <a href="current_purchase_ledger.csv">Full buying CSV</a> · <a href="current_digikey_import.csv">DigiKey upload CSV</a> · <a href="sendcutsend_rev_t7.zip">SendCutSend files</a></p>',
 '<input id="filter" type="search" placeholder="Find a part, vendor or SKU" aria-label="Find a part">']
for vendor in order:
    b=next(b for b in baskets if b['vendor']==vendor)
    page += [f'<section><h2>{esc(vendor)} <span>${Decimal(b["subtotal_usd"]):.2f}</span></h2><p>{esc(b["shipping_note"])}</p><div class="scroll"><table><thead><tr><th>Ref</th><th>Item / exact SKU</th><th>Buy</th><th>Line</th></tr></thead><tbody>']
    for r in rows:
        if r['vendor']!=vendor:continue
        page.append(f'<tr class="part"><td>{esc(r["id"])}</td><td><a href="{esc(r["url"])}">{esc(r["item"])}</a><br><small>{esc(r["sku"])}</small><details><summary>Fit / selection notes</summary>{esc(r["note"])}</details></td><td>{r["buy"]} {esc(r["unit"])}</td><td>${r["line_total"]}</td></tr>')
    page.append('</tbody></table></div></section>')
page+=['<section><h2>Fit and ordering notes</h2>']+[f'<p>{esc(n)}</p>' for n in notes]+['</section>',
 '<footer>No purchase or cart changes made. This list replaces older shopping pages; earlier CAD milestones remain in Git.</footer>',
 '''<script>document.querySelector('#filter').addEventListener('input', e=>{let q=e.target.value.toLowerCase();document.querySelectorAll('.part').forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q));});</script></main></html>''']
web='\n'.join(page)
(T7/'output/parts_list.html').write_text(web)
# Procurement copy uses real relative output paths;the CAD server copy uses its own output directory.
local=web.replace('href="comparison.html"','href="../../revisions/rev-t7-measured-fit/output/comparison.html"')
local=local.replace('href="current_purchase_ledger.csv"','href="purchase_ledger.csv"').replace('href="current_digikey_import.csv"','href="digikey_import.csv"')
local=local.replace('href="sendcutsend_rev_t7.zip"','href="../../revisions/rev-t7-measured-fit/output/sendcutsend_rev_t7.zip"')
(R/'buying_list.html').write_text(local)
for source, dest in [('purchase_ledger.csv','current_purchase_ledger.csv'),('digikey_import.csv','current_digikey_import.csv')]:
    (T7/'output'/dest).write_bytes((R/source).read_bytes())
(ROOT/'PARTS_TO_BUY.md').write_text(f'''# Transom opener purchasing list

**{hold_note}**

Use the [current vendor-grouped buying list](procurement/2026-10-23/BUYING_LIST.md), refreshed 23 October for ZIP 94131 and the 20 ft wall-switch route.

**${total:.2f} stock parts; seven fulfillment groups, down from eight.** Includes manual M1 electrical parts, 75 ft total conductor, 25 ft UV-resistant flexible conduit and matching fittings. Excludes fabrication/printing, tax and shipping; the separate Winco shipment lists $16.90 freight. Other shipping is not quoted.

The front flat land is confirmed 28 mm and fits the 22 mm keeper. The user approved retaining the simple front/rear attachment plates as part of the housing assembly. All other mechanism parts are stock. The McMaster U-bolt removes the Ace order; its mounting dimensions match the checked model.

[Current shopping page](revisions/rev-t7-measured-fit/output/parts_list.html) · [Full CSV](procurement/2026-10-23/purchase_ledger.csv) · [DigiKey upload CSV](procurement/2026-10-23/digikey_import.csv) · [Purchase-interface checks](procurement/2026-10-23/purchase_fit_checks.json).

The preserved [T7 SendCutSend ZIP](revisions/rev-t7-measured-fit/output/sendcutsend_rev_t7.zip),[upload guide](revisions/rev-t7-measured-fit/sendcutsend/UPLOAD_GUIDE.md) and[ASA print ZIP](revisions/rev-t7-measured-fit/output/asa_print_rev_t7.zip) belong to the previous slow version. They are not a fabrication release for the new speed/load requirements. Native CAD and supplier geometry remain unchanged. T6 cartCM08B333/$99.44 remains historical and does not match T7.

[Current model](http://127.0.0.1:8787/output/comparison.html) · [Manual wiring](controls/manual-m1/README.md). Actual limit placement, wall fixings, centering/wobble, slip, full site travel and hot commissioning require installation checks. No order placed.
''')
print(json.dumps({k:report[k] for k in ('purchase_lines','fulfillment_groups','stock_subtotal_usd','known_marketplace_shipping_usd')}, indent=2))
