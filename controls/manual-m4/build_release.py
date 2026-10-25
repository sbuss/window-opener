"""Reproducible M4 controls/purchasing overlay; never regenerates mechanical CAD."""
from pathlib import Path
import copy,csv,hashlib,html,json,re,shutil,zipfile,runpy
R=Path(__file__).resolve().parent;ROOT=R.parents[1];Q=ROOT/'procurement/2026-10-24';P=Q/'manual-m4';P.mkdir(exist_ok=True);M=ROOT/'revisions/rev-t9-value-drive';O=M/'output'
runpy.run_path(str(R/'build_drawings.py'),run_name='__main__')
base=json.loads((R/'research/baseline_ve2.json').read_text());d=copy.deepcopy(base);rows=d['items'];by={r['id']:r for r in rows};selection=json.loads((R/'research/selection.json').read_text())
for s in selection['items']:
 r=by.get(s['id'])
 if r is None:
  r=dict(id=s['id'],category='electronics',vendor='DigiKey',unit='each');rows.append(r);by[s['id']]=r
 r.update(sku=s['sku'],item=s['item'],need=s['quantity'],buy=s['quantity'],unit_price=s['unit_price'],line_total=round(s['quantity']*s['unit_price'],2),url=s['url'],dk_part=s['dk_part'],checked='2026-10-24 supplier catalog; stock observed',note=s.get('note','M4 control addition. See manual-m4 netlist and commissioning; not a replacement for mechanical position/heat checks.'))
by['SW1']['note']='Maintained gold A103SYZB04, ON–OFF–ON, 6.35mm panel hole. Replaces momentary 3-1825137-8. Existing DigiKey direct shipment, observed500stock; no marketplace order.'
by['U1']['note']='L7805CV TO-220; marked face/leads down:IN,GND,OUT. Different from M3 TO-92.330nFinput/100nFoutput;parallel1.5k+2.2k minimum load.60mA5Vload budget,shadedwallbox. Do not install old L78L05ACZ.'
by['C1'].update(need=6,buy=6,line_total=4.74,note='Six100nF: motor,U1output,HCTsupply,CSADCfilter,NTCADCfilter,bufferbypass. Separate330nFinput capacitor added. Polarity-free; no motor current through logic board.')
by['R1,R2,R3']['note']='Reassign the three3.9k resistors to HARD_PERMIT,RUN,PH pulldowns. Do not wire M3 OPEN/CLOSE diode logic directly to driver EN.'
by['D1,D2']['note']='Anodes to returned OPEN_NC/CLOSE_NC loops;banded cathodes join HARD_PERMIT,HCTpin1. HCTpin3,not this diode node,drivesEN.'
by['DRV1']['note']='M4:hardground PMODE AND IMODE;SLEEP5V;VREF factorynetwork;CS highimpedance1M/1M sensing divider. HCT AND drivesEN;QTPy drivesPH. Fixed-off-time supports continuous EN; old defaultcyclemode is superseded. Direct motor-power pad soldering.'
by['PCB1']['note']='Stock1609 half-size81.28x50.8mm board; exact13 trace cuts,102 terminations and42 insulated jumpers in M4.1 assembly map. Replaces1608 quarter board. Motor power uses direct carrier pigtails.'
by['L_M3_NUT'].update(need=10,buy=10,line_total=.70,note='Four nuts for field limits; six for two board fixings, including four nuts as4.8mm standoff stacks.')
by['BOX1']['note']='Existing stock1591DBK retained. M4 placement uses same130x60x40mmcentral envelope and originaljack/toggle/conduit holes. Fielddryfit anddrillafteractualcomponentplacement;not a manufacturingdrilltemplate.'
by['W22']['note']='ONE100ftspool plus W22_RESERVE25ft. Four20ftNCloopconductors retained; commandout/NCreturn for eachdirection. Spare covers wall-board signalwiring. Labelbothends; no motorcurrent.'
rows.sort(key=lambda r:(['ServoCity','AndyMark','McMaster-Carr','BelMetric','DigiKey','Pololu','JW Winco'].index(r['vendor']),r['category'],r['id']))
subtotal=round(sum(r['line_total'] for r in rows),2);delta=round(subtotal-base['stock_subtotal_usd'],2)
for b in d['baskets']:
 b['subtotal_usd']=round(sum(r['line_total'] for r in rows if r['vendor']==b['vendor']),2);b['lines']=sum(r['vendor']==b['vendor'] for r in rows)
 if b['vendor']=='DigiKey':b['shipping_status']='Previous8.49direct rate retained as an allowance; M4 basket not requoted'
d.update(revision='T9 mechanical + M4.1 maintained controls / VE3',items=rows,stock_subtotal_usd=subtotal,previous_stock_subtotal_usd=base['stock_subtotal_usd'],control_change_usd=delta,tariff_estimate_usd=None,previous_tariff_allowance_usd=base['tariff_estimate_usd'],planning_subtotal_with_previous_freight_and_tariff_allowances_usd=round(subtotal+base['known_shipping_usd']+base['tariff_estimate_usd'],2),quoted_subtotal_before_tax_and_mcmaster_shipping_usd=None,final_delivered_total_usd=None,orders_placed=False,purchase_release='M4 firmware, electrical/placement and release checks. Physical bench and installed commissioning remain.',shipping_note='Existing supplier groups retained; M4 DigiKey freight/tariffs not requoted. Prior22.64tariffs are only a planning allowance,not a current quote.')
for k in ('previous_comparable_subtotal_usd','comparable_reduction_usd'):d.pop(k,None)
for p in (P/'purchase_ledger.json',Q/'purchase_ledger.json'):
 p.write_text(json.dumps(d,indent=2)+'\n')
fields=['id','category','vendor','sku','item','need','buy','unit','unit_price','line_total','url','note','checked','required_length_ft','dk_part']
for p in (P/'purchase_ledger.csv',Q/'purchase_ledger.csv'):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
with (R/'research/baseline_digikey_import.csv').open() as f:keys={r['Customer Reference']:r['Part Number'] for r in csv.DictReader(f)}
for p in (P/'digikey_import.csv',Q/'digikey_import.csv'):
 with p.open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['Part Number','Quantity','Customer Reference'])
  for r in rows:
   if r['vendor'] in ('DigiKey','JW Winco'):w.writerow([r.get('dk_part',keys.get(r['id'],r['sku'])),r['buy'],r['id']])
control=[dict(id=r['id'],part=r['item'],sku=r['sku'],quantity=r['buy'],unit=r['unit'],unit_price=r['unit_price'],url=r['url'],note=r['note'],vendor=r['vendor'],checked=r['checked']) for r in rows if r['id'] in {i['id'] for i in json.loads((R.parent/'manual-m3/bom.json').read_text())['items']} or r['id'] in {i['id'] for i in selection['items']}]
(R/'bom.json').write_text(json.dumps(dict(revision='M4.1',items=control,stock_electrical_subtotal_usd=round(sum(r['quantity']*r['unit_price'] for r in control),2)),indent=2)+'\n')
md=['# Current buying list — T9 mechanics / M4.1 maintained controls','',f'**${subtotal:.2f} stock parts**, ${delta:.2f} above the M3 list. No new vendor.','',f'Planning figure **${d["planning_subtotal_with_previous_freight_and_tariff_allowances_usd"]:.2f}** carries forward ${base["known_shipping_usd"]:.2f} freight and $22.64 tariff allowances. M4 DigiKey freight/tariffs have not been requoted. Tax, intentionally unconfirmed McMaster freight, fabrication and printing are additional. This is not a delivered quote. No order placed.','', '[M4 wiring and firmware](../../controls/manual-m4/README.md) · [Current model](../../revisions/rev-t9-value-drive/output/comparison.html) · [Original ranked value study](value-optimization/README.md)','', 'M4 replaces the momentary switch and small regulator, adds the QT Py, HCT gate, analog buffer, sensing/passive parts and firmware. PMODE and IMODE must both be hard-grounded. The mechanical CAD and all SendCutSend/print geometry remain unchanged.','', '|Vendor|Merchandise|Freight allowance|','|---|---:|---:|']
for b in d['baskets']:md.append(f'|{b["vendor"]}|${b["subtotal_usd"]:.2f}|'+('Unknown at user request' if b['shipping_usd'] is None else f'${b["shipping_usd"]:.2f}')+'|')
for b in d['baskets']:
 md+=['','## '+b['vendor'],'','|Ref|Exact item / buying link|Buy|Line|','|---|---|---:|---:|']
 for r in rows:
  if r['vendor']==b['vendor']:md.append(f'|{r["id"]}|[{r["item"]} — {r["sku"]}]({r["url"]})|{r["buy"]} {r["unit"]}|${r["line_total"]:.2f}|')
md+=['','## Assembly and buying notes','','Use the M4.1 netlist, firmware and current import together. The old M3 driver wiring is superseded; its files remain archived. Bench current calibration, real endpoint overtravel/stopping distance, received-part dry fit, hot-duty logging and supplier fabrication preflight remain necessary. Neither desktop checks nor firmware qualify a 140°F room. A current-only jam detector cannot detect every obstruction or slipping tire; the timeout remains a separate stop.','', 'Solder, short mounting/insulating tape, tools, meter/temperature instruments, wall-specific anchors and a USB-C data cable are installation supplies. Existing heat-shrink and spare wire cover the local signal wiring. The QT Py includes loose header pins. No custom PCB, extra fabricated metal part or extra conduit conductor is needed. The stock1609 replaces1608; two additional identical M3 nuts complete the board mounting.']
text='\n'.join(md)+'\n'
(Q/'BUYING_LIST.md').write_text(text)
(P/'BUYING_LIST.md').write_text(text.replace('../../controls/','../../../controls/').replace('../../revisions/','../../../revisions/').replace('(value-optimization/','(../value-optimization/'))
style='body{font:17px/1.6 system-ui;background:#f5f4ee;color:#263c43;margin:0}main{max-width:1100px;margin:auto;padding:28px}table{border-collapse:collapse;width:100%;background:white}td,th{padding:9px;border-bottom:1px solid #ddd;text-align:left;vertical-align:top}a{color:#176977}.note{padding:15px;background:#e6eee4;border-left:5px solid #617e6b}img{max-width:100%}pre{overflow:auto;font:14px monospace}details{margin:10px 0}'
def render(t):
 out=[]
 for b in t.split('\n\n'):
  esc=html.escape(b);esc=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<a href="'+m[2]+'">'+m[1]+'</a>',esc);esc=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',esc)
  if b.startswith('# '):out.append('<h1>'+esc[2:]+'</h1>')
  elif b.startswith('## '):out.append('<h2>'+esc[3:]+'</h2>')
  elif b.startswith('|'):
   out.append('<table>')
   for i,line in enumerate(esc.splitlines()):
    if i==1:continue
    tag='th' if i==0 else 'td';out.append('<tr>'+''.join('<'+tag+'>'+c+'</'+tag+'>' for c in line.strip('|').split('|'))+'</tr>')
   out.append('</table>')
  else:out.append('<p>'+esc.replace('\n','<br>')+'</p>')
 return ''.join(out)
def page(title,body):return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+title+'</title><style>'+style+'</style><main>'+body+'</main></html>'
# All public control links stay within the existing review server allowlist.
body=render((R/'README.md').read_text()).replace('href="firmware/"','href="manual_m4_firmware.zip"')
body=body.replace('href="wiring.svg"','href="manual_wiring.svg"').replace('href="NETLIST.md"','href="M4_NETLIST.md"').replace('href="ASSEMBLY.md"','href="assembly.html"').replace('href="COMMISSIONING.md"','href="commissioning.html"')
control_html=page('M4.1 maintained manual controls','<p><a href="parts_list.html">Current buying list</a> · <a href="comparison.html">Model</a> · <a href="manual_m4_firmware.zip">Firmware ZIP</a> · <a href="M4_NETLIST.md">Pin-by-pin wiring</a> · <a href="manual_m4_checks.json">Validation</a></p><img src="manual_wiring.svg" alt="M4 wiring overview"><img src="board_placement.svg" alt="Control board placement">'+body)
(O/'manual_wiring.html').write_text(control_html)
(O/'assembly.html').write_text(page('M4.1 exact board assembly','<p><a href="manual_wiring.html">Control guide</a> · <a href="parts_list.html">Buying list</a> · <a href="manual_m4_firmware.zip">Complete firmware/build package</a></p><img src="assembly_map.svg" alt="Exact stock-board assembly map">'+render((R/'ASSEMBLY.md').read_text())))
(O/'commissioning.html').write_text(page('M4.1 commissioning','<p><a href="manual_wiring.html">Control guide</a> · <a href="assembly.html">Assembly</a></p>'+render((R/'COMMISSIONING.md').read_text())))
(R/'review.html').write_text(control_html.replace('parts_list.html','../../revisions/rev-t9-value-drive/output/parts_list.html').replace('comparison.html','../../revisions/rev-t9-value-drive/output/comparison.html').replace('manual_wiring.svg','wiring.svg').replace('M4_NETLIST.md','NETLIST.md').replace('manual_m4_firmware.zip','firmware.zip').replace('manual_m4_checks.json','verification.json').replace('assembly.html','ASSEMBLY.md').replace('commissioning.html','COMMISSIONING.md'))
current=render(text).replace('href="../../controls/manual-m4/README.md"','href="manual_wiring.html"').replace('href="../../revisions/rev-t9-value-drive/output/comparison.html"','href="comparison.html"').replace('href="value-optimization/README.md"','href="value_comparison.html"')
(O/'parts_list.html').write_text(page('Current parts / M4',current+'<p><a href="current_digikey_import.csv">DigiKey import</a> · <a href="current_purchase_ledger.csv">Buying CSV</a></p>'))
for src,dst in [('wiring.svg','manual_wiring.svg'),('wall_box_layout.svg','wall_box_layout.svg'),('board_placement.svg','board_placement.svg'),('README.md','MANUAL_M4.md'),('NETLIST.md','M4_NETLIST.md'),('ASSEMBLY.md','M4_ASSEMBLY.md'),('assembly_map.svg','assembly_map.svg'),('COMMISSIONING.md','M4_COMMISSIONING.md')]:shutil.copyfile(R/src,O/dst)
for src,dst in [('purchase_ledger.csv','current_purchase_ledger.csv'),('digikey_import.csv','current_digikey_import.csv')]:shutil.copyfile(P/src,O/dst)
shutil.copyfile(P/'purchase_ledger.json',O/'current_purchase_ledger.json')
files=list((R/'firmware').glob('*.py'))+list((R/'firmware').glob('*.uf2'))+[R/'VENDOR_NOTICES.md',R/'research/vendor/driver_pinout.jpg',R/'INSTALL.md',R/'NETLIST.md',R/'RUNTIME_NOTICE.md',R/'wiring.svg',R/'wall_box_layout.svg',R/'board_placement.svg',R/'ASSEMBLY.md',R/'assembly_map.svg',R/'assembly_map.json',R/'COMMISSIONING.md']
meta=dict(revision='M4.1',runtime='CircuitPython10.3.1/QT Py RP2040',files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files},installed_on_hardware=False)
(R/'firmware_manifest.json').write_text(json.dumps(meta,indent=2)+'\n')
with zipfile.ZipFile(R/'firmware.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in files+[R/'firmware_manifest.json']:
  entry=zipfile.ZipInfo(p.name,date_time=(2026,10,24,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED;entry.external_attr=0o100644<<16;z.writestr(entry,p.read_bytes())
shutil.copyfile(R/'firmware.zip',O/'manual_m4_firmware.zip')
vp=O/'value_comparison.html'
if vp.exists():
 s=vp.read_text();s=re.sub(r'<aside id="m4-current-notice"[^>]*>.*?</aside>','',s,flags=re.S)
 notice='<aside id="m4-current-notice" style="padding:18px;background:#e6eee4">Archived VE2/M3 study. Current M4.1 controls add $19.92 versus M3: $372.72 stock parts. <a href="parts_list.html">Current buying list</a> · <a href="manual_wiring.html">M4 wiring and firmware</a>. Previous shipping/tariff allowances have not been requoted.</aside>'
 s=s.replace('<body>','<body>'+notice,1) if '<body>' in s else s.replace('<main>','<main>'+notice,1);vp.write_text(s)
(ROOT/'PARTS_TO_BUY.md').write_text(f'# Current transom buying list — M4\n\n[Buying list](procurement/2026-10-24/BUYING_LIST.md): **${subtotal:.2f} stock parts**, ${delta:.2f} more than M3. Existing supplier groups retained. [M4.1 maintained controls and installation](controls/manual-m4/README.md) · [Firmware ZIP](controls/manual-m4/firmware.zip) · [Current model](revisions/rev-t9-value-drive/output/comparison.html).\n\nPlanning figure ${d["planning_subtotal_with_previous_freight_and_tariff_allowances_usd"]:.2f} includes previous freight and tariff allowances; M4 DigiKey rates/tariffs are unconfirmed. Tax, McMaster freight, fabrication and printing additional. No orders. Mechanical geometry and fabrication/print files unchanged.\n')
print(json.dumps(dict(parts_usd=subtotal,additional_parts_usd=delta,planning_with_old_allowances_usd=d['planning_subtotal_with_previous_freight_and_tariff_allowances_usd'],vendors=len(d['baskets']),buying_lines=len(rows)),indent=2))
