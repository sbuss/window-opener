"""Render the manual purchasing table and electrical review from released data."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import csv, html, json

R=Path(__file__).resolve().parent
data=json.loads((R/'bom.json').read_text())
money=lambda n: Decimal(str(n)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
total=Decimal(0)
rows=[]
for item in data['items']:
    row=dict(item)
    row['line_total']=str(money(Decimal(item['unit_price'])*item['quantity']))
    total+=Decimal(row['line_total'])
    rows.append(row)
with (R/'bom.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
md=['# Manual M1 electrical buying list','',
    f'Checked {data["checked"]}; delivery ZIP **94131**. All listed purchase links are DigiKey; select DigiKey fulfillment and cut tape/bulk/cut-length quantities, not reels or marketplace sellers. Prices are public USD listings, subject to cart confirmation.','',
    '| Ref | Item / exact manufacturer part | Buy quantity | Unit price | Line total |',
    '|---|---|---:|---:|---:|']
for r in rows:
    md.append(f'| {r["id"]} | [{r["part"]} — {r["sku"]}]({r["url"]}) | {r["quantity"]} {r["unit"]} | ${r["unit_price"]} | ${r["line_total"]} |')
md += ['',f'**Starter kit subtotal: ${total:.2f} before shipping/tax.**',
       f'Without the optional purchased wall box: **${total-Decimal("21.95"):.2f}**. Reuse an already-owned suitable 12 V adapter to subtract another $14.30; the prior GST60A12-P1J supply remains usable with its proper AC cord in a cool location.',
       '', 'Circuit parts excluding box, hookup wire and heat shrink: **$62.28**. Do not add this manual kit on top of all the deferred electronics in the older $603.06 list. Mechanical purchases remain in the [current consolidated buying list](../../procurement/2026-10-23/BUYING_LIST.md).',
       '', 'The existing motor is **D01, E-S 37SG-3530-270K-EN12V**, separately listed at $15.58 through [RobotShop / E-S Motor](https://www.robotshop.com/products/e-s-motor-gm37-geared-motor-w-encoder-12v-185rpm). Do not buy a second motor if already ordered. Its encoder is unused in M1.',
       '', 'Shipping: consolidate this entire electrical basket into one DigiKey order. Published US small-order options include $4.99 USPS Ground Advantage when eligible and $8.49 ground service; this is not a prepared cart quote to 94131. Actual cut-wire/package eligibility, tax and delivery date are confirmed at checkout. Avoid a separate vendor order to save pennies on a diode. [DigiKey delivery information](https://www.digikey.com/en/help-support/delivery-information/shipping-rates).',
       '', 'The total includes one spare fuse, 75 ft **total conductor** and two 4 ft pieces of shrink. The current consolidated list adds the matching conduit/fittings and stock M3 limit fixings. Wall anchors,installation tools and the actual limit mounting positions depend on the site. No custom logic board is required. No purchases have been made.',
       '', '## Selection notes','']
for r in rows:md.append(f'- **{r["id"]}:** {r["note"]}')
md += ['', '## Buy later','',
       'ESP/Google Home interface, buck regulator, DRV8871 board, current sensor, logic ICs, temperature probes, PCB/passives and the former four logic pushbuttons are **not required for M1**. The old SS-01GL2 signal limits are replaced by the two power limits above. Retain the prior smart design in Git rather than buying its incomplete controller BOM.',
       '', '[Build and test instructions](README.md) · [Sources](SOURCES.md) · [Machine-readable BOM](bom.csv)','']
(R/'PARTS.md').write_text('\n'.join(md))

svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 760" role="img" aria-labelledby="title desc">
<title id="title">Manual M1 reversing motor circuit</title>
<desc id="desc">A center-off reversing switch feeds the motor through two normally closed directional limits. Both bypass diode cathode bands face the wall switch. A ceramic capacitor and bidirectional TVS are across motor terminals.</desc>
<style>text{font-family:Arial,sans-serif;fill:#18323e;font-size:19px}.wire{fill:none;stroke:#314e5b;stroke-width:4;stroke-linejoin:round}.part{fill:#fff;stroke:#314e5b;stroke-width:3}.small{font-size:16px}.heading{font-size:29px;font-weight:bold}.note{fill:#8c4b18}.node{fill:#314e5b}.diode{fill:#c88136;stroke:#8c4b18;stroke-width:3}</style>
<rect width="1400" height="760" fill="#f7f5ef"/>
<text x="38" y="48" class="heading">M1 / Hold to move · release to stop</text>
<text x="38" y="79">12 V DC only • electrical schematic, not physical lug orientation</text>
<rect x="35" y="210" width="350" height="335" rx="12" class="part"/>
<text x="57" y="242" font-weight="bold">Wall box / SW1 reversing DPDT</text>
<text x="57" y="281">J1 center + → F1 2 A → PLUS</text>
<text x="57" y="314">J1 sleeve → ZERO</text>
<text x="57" y="360">Lugs 3 + 4 = PLUS</text>
<text x="57" y="391">Lugs 1 + 6 = ZERO</text>
<text x="57" y="431">Open: 2–3 and 5–6 closed</text>
<text x="57" y="462">Off: both poles open</text>
<text x="57" y="493">Close: 2–1 and 5–4 closed</text>
<path d="M385 250H680 M800 250H1050V325 M385 510H680 M800 510H1050V435" class="wire"/>
<text x="398" y="280">X / lug 2</text><text x="398" y="490">Y / lug 5</text>
<path d="M680 250H710L770 250H800 M680 510H710L770 510H800" class="wire"/>
<circle cx="710" cy="250" r="5" class="node"/><circle cx="770" cy="250" r="5" class="node"/>
<circle cx="710" cy="510" r="5" class="node"/><circle cx="770" cy="510" r="5" class="node"/>
<text x="610" y="285">LO / OPEN limit, NC</text><text x="604" y="490">LC / CLOSE limit, NC</text>
<path d="M465 250V155H690 M720 155H960V250 M465 510V605H690 M720 605H960V510" class="wire"/>
<path d="M720 139L690 155L720 171Z M720 589L690 605L720 621Z" class="diode"/>
<path d="M686 134V176 M686 584V626" stroke="#8c4b18" stroke-width="5"/>
<text x="570" y="122">DO / band ← X</text><text x="570" y="655">DC / band ← Y</text>
<text x="752" y="139" class="small">anode P</text><text x="752" y="640" class="small">anode Q</text>
<g class="node"><circle cx="465" cy="250" r="6"/><circle cx="960" cy="250" r="6"/><circle cx="465" cy="510" r="6"/><circle cx="960" cy="510" r="6"/></g>
<circle cx="1050" cy="380" r="55" class="part"/><text x="1033" y="390" class="heading">M</text>
<text x="998" y="231">P</text><text x="999" y="542">Q</text>
<path d="M1050 250H1310V355 M1310 405V510H1050 M1190 250V366 M1190 391V510" class="wire"/>
<path d="M1173 366H1207 M1173 391H1207" class="wire"/>
<rect x="1293" y="355" width="34" height="50" class="part"/>
<path d="M1298 368L1322 392M1322 368L1298 392" class="wire"/>
<text x="1137" y="332" class="small">C1</text><text x="1119" y="428" class="small">100 nF</text>
<text x="1255" y="332" class="small">TVS1</text><text x="1227" y="437" class="small">bidirectional CA</text>
<text x="988" y="576" class="small">Suppression at motor, short leads.</text>
<text x="38" y="632" class="note">Both diode bands face the switch.</text>
<text x="38" y="662" class="small">Limits: black COM / red NC.</text>
<text x="38" y="686" class="small">Blue NO leads unused and insulated.</text>
<text x="38" y="730" class="note">Attended operation: release on stall/slip. Fuse protects wiring; it does not detect a 1.6 A motor stall.</text>
</svg>'''
(R/'wiring.svg').write_text(svg+'\n')
table=''.join('<tr>'+''.join(f'<td>{html.escape(str(r[k]))}</td>' for k in ('id','sku','quantity','unit','line_total'))+f'<td><a href="{html.escape(r["url"])}">Buy</a></td></tr>' for r in rows)
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Transom manual M1 circuit</title>
<style>body{margin:0;background:#f7f5ef;color:#18323e;font:18px/1.5 system-ui,sans-serif}main{max-width:1350px;margin:30px auto;padding:0 24px}h1{font-size:32px}fieldset{max-width:100%;min-inline-size:0;box-sizing:border-box;display:inline-block;border:1px solid #aab6b7;border-radius:8px;margin:8px 12px 8px 0}label{margin-right:16px}button{font:inherit;padding:8px 18px;margin-right:8px;background:white;color:#18323e;border:1px solid #8b9b9f;border-radius:6px;cursor:pointer}button[aria-pressed=true]{background:#18323e;color:white}#result{padding:16px;border-left:6px solid #c88136;background:white;font-weight:600}svg{width:100%;height:auto}table{border-collapse:collapse;font-size:16px;width:100%}th,td{text-align:left;padding:9px;border-bottom:1px solid #cdd4d3}a{color:#176473}.warning{background:#fff3de;padding:14px;border-radius:7px}.foot{font-size:16px}.table-wrap{overflow-x:auto;max-width:100%}</style>
<main><h1>Transom opener / Manual M1</h1><p>Hold Open or Close to move. Release to stop. No ESP, firmware or custom board.</p>
<p><a href="README.md">Build and commissioning guide</a> · <a href="PARTS.md">Buying list</a> · <a href="wiring.csv">Wire-by-wire list</a> · <a href="verification.json">Verification</a></p>
<fieldset><legend>Simulated wall switch</legend><button data-command="OPEN" aria-pressed="false">Hold Open</button><button data-command="OFF" aria-pressed="true">Off / released</button><button data-command="CLOSE" aria-pressed="false">Hold Close</button></fieldset>
<fieldset><legend>Simulated end switches</legend><label><input type="checkbox" id="lo"> OPEN end actuated</label><label><input type="checkbox" id="lc"> CLOSE end actuated</label></fieldset>
<p id="result" role="status" aria-live="polite"></p>
<p class="foot">These controls illustrate DC connectivity only; they are not connected to hardware. A selected “Hold” represents a held physical switch.</p>
'''+svg+f'''<h2>One DigiKey basket / ${total:.2f} before shipping and tax</h2><p>Includes box, power supply, short bench wire allowance and insulation. Excludes motor/mechanics and installation-specific cable protection/limit brackets. Box already owned: ${total-Decimal('21.95'):.2f}.</p><div class="table-wrap"><table><thead><tr><th>Ref</th><th>Manufacturer part</th><th>Qty</th><th>Unit</th><th>USD total</th><th>Link</th></tr></thead><tbody>{table}</tbody></table></div>
<p class="warning">Normal endpoints stop automatically. Mid-travel jams do not: release immediately on stall or tire slip. The 2 A fuse does not protect a 1.6 A stalled motor. Hot-operation qualification of the motor/tire is still required.</p><p class="foot">DigiKey public USD prices checked 16 October 2026; delivery ZIP 94131. No checkout quote, purchase or CAD change. Local history preserves the smart-control design.</p></main>
<script>
let command='OFF';
function update(){{
 const lo=document.querySelector('#lo').checked,lc=document.querySelector('#lc').checked;
 let result='STOPPED — switch released; both motor power legs disconnected.';
 if(command==='OPEN')result=lo?'STOPPED — OPEN limit interrupts further opening.':lc?'OPENING — backing away through CLOSE bypass diode DC.':'OPENING — both NC limit contacts conduct.';
 if(command==='CLOSE')result=lc?'STOPPED — CLOSE limit interrupts further closing.':lo?'CLOSING — backing away through OPEN bypass diode DO.':'CLOSING — both NC limit contacts conduct.';
 document.querySelector('#result').textContent=result;
 document.querySelectorAll('[data-command]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.command===command)));
}}
document.querySelectorAll('[data-command]').forEach(b=>b.addEventListener('click',()=>{{command=b.dataset.command;update();}}));
document.querySelectorAll('input').forEach(i=>i.addEventListener('change',update));update();
</script></html>'''
(R/'review.html').write_text(page+'\n')
print(f'Generated {len(rows)} BOM rows, ${total:.2f}, schematic and interactive review.')
