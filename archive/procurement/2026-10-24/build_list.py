# Current M4 controls overlay. Older VE2/T8 implementations below are retained as history.
from pathlib import Path as _M4Path
import runpy as _M4Run
_m4=_M4Path(__file__).resolve().parents[2]/'controls/manual-m4/build_release.py'
if _m4.exists():
    _M4Run.run_path(str(_m4),run_name='__main__')
    raise SystemExit(0)

# Current release dispatch;historical T8/VE1 implementation remains below for history.
from pathlib import Path as _CurrentPath
import runpy as _CurrentRun
_current_builder=_CurrentPath(__file__).resolve().parent/'value-optimization/build_list.py'
if _current_builder.exists():
    _CurrentRun.run_path(str(_current_builder),run_name='__main__')
    raise SystemExit(0)

from pathlib import Path
import json,csv,copy,hashlib,html,zipfile,shutil,math
ROOT=Path(__file__).resolve().parents[2];R=ROOT/'revisions/rev-t8-compact-drive';C=ROOT/'controls/manual-m2';Q=ROOT/'procurement/2026-10-24';C.mkdir(exist_ok=True);Q.mkdir(exist_ok=True)
old=json.loads((ROOT/'revisions/rev-t7-measured-fit/output/bom.json').read_text());rows=[copy.deepcopy(r) for r in old if r['id'] not in ('D04','S31')];by={r['id']:r for r in rows}
def change(id,**kw):by[id].update(kw)
change('D01',sku='638282',item='437 RPM HD Premium planetary gearmotor, 12 V',vendor='ServoCity',unit_price_usd=39.99,url='https://www.servocity.com/437-rpm-hd-premium-planetary-gear-motor/',note='32 mm gearbox,38 mm can,85.6 mm body plus rear solder lugs. Rated0.314 Nm at389 RPM/2 A; measured starting load0.747 Nm is brief,not a continuous duty point. Published ambient -10 to60 C. See T8 drive audit;old14RPM motor is superseded.',checked='2026-10-24',evidence='research/fast-drive-2026-10-23/sources/638282_437rpm.pdf')
change('D10',quantity=2,order_quantity=2,note='Identical32 mm stock clamps for motor gearbox and bearing cartridge. Four common3 mm spacers and four M4x12 floor screws. No37 mm clamp or10 mm spacer.')
change('S32',quantity=4,note='One4-pack: all four drive feet use identical3 mm spacers; no spares from this pack.')
change('T2_M4_CS12',quantity=6,order_quantity=6,note='Four motor/bearing floor screws plus two top cover screws. Nominal4.2507 mm engagement in stock clamps;4.5 mm in cover returns.')
change('T2_M4_CS20',quantity=6,order_quantity=6,note='Two front jaw screws and four stock hinge screws. Hinge slots use plain washers under nuts; do not tap slots.')
change('H07',note='M5x70 countersunk spring adjuster. Spring nominal length21 mm,stop20 mm. Set minimum preload that passes clear-travel slip test; do not crush spring below its stop.')
change('H08',note='Stock compression spring,33 mm free length,12.8998 N/mm. Nominal21 mm installed length gives154.8 N spring force. This is not the same as tire normal force; rear hinge reaction and gravity share it.')
change('H02',note='McMaster stock U-bolt including two nuts; rear stationZ=-163.5 mm,61.69 mm into measured clear27 mm tube. Existing pivot/hardware envelope remains unobstructed in checked CAD.')
# All former goBILDA lines can share ServoCity motor shipment; exact part numbers retained.
urls={'D05':'1614-series-dual-pillow-block-16mm-length-6mm-bore/','D07':'6mm-to-6mm-flexible-clamping-shaft-coupler/','D10':'1400-series-1-side-2-post-clamping-mount-32mm-bore/','D11':'2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/','P02':'1521-series-6mm-id-spacer-8mm-od-2mm-length-4-pack/','P03':'1521-series-6mm-id-spacer-8mm-od-4mm-length-4-pack/','S32':'1502-series-4mm-id-spacer-6mm-od-3mm-length-4-pack/','T7_UPPER5':'1502-series-4mm-id-spacer-6mm-od-5mm-length-4-pack/'}
for id,slug in urls.items():
 change(id,vendor='ServoCity',url='https://www.servocity.com/'+slug,checked='2026-10-24',evidence='ServoCity exact SKU/catalog listing; inherited dimensional sources retained in research')
for r in rows:r['line_total_usd']=round(r['order_quantity']*r['unit_price_usd'],2)
rows.sort(key=lambda r:(r['vendor'],r['id']));(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
summary=dict(procurement_revision='T8',mechanical_purchase_SKUs=len(rows),required_pieces_excluding_threadlocker=sum(float(r['quantity']) for r in rows if r['id']!='F35'),stock_purchase_subtotal_usd=round(sum(r['line_total_usd'] for r in rows),2),shipping_tax_excluded=True,custom_fabrication_not_quoted=True)
(R/'output/parts_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
with (R/'output/bom.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Purchase inputs for M2. Exact whole-system list deliberately does not inherit the M1 power circuit.
e=[]
def add(id,part,sku,n,unit,price,url,note,vendor='DigiKey',dk=None):e.append(dict(id=id,part=part,sku=sku,quantity=n,unit=unit,unit_price=str(price),url=url,note=note,vendor=vendor,dk_part=dk or sku,checked='2026-10-24'))
add('PS1','12 V8.5 A102 W external desktop supply','GST120A12-R7B',1,'each',44.70,'https://www.digikey.com/en/products/detail/mean-well-usa-inc/GST120A12-R7B/7703591','Power DIN4-pin locking output. Keep supply shaded outside opener; full rated power at100VAC only to40 C,derating thereafter. Do not substitute P1M for12 V.')
add('AC1','Grounded NEMA5-15P to C13 cord,7.5 ft','312003-01',1,'each',6.98,'https://www.digikey.com/en/products/detail/qualtek/312003-01/245574','10 A125VAC molded cord. Omit purchase if suitable PC power cord already owned. No mains wiring in custom wall box.',dk='Q125-ND')
add('DRV1','G2High-Power Motor Driver18v17','2991',1,'each',44.95,'https://www.digikey.com/en/products/detail/pololu/2991/10450472','DigiKey marketplace: separately fulfilled by Pololu. Included terminal blocks/headers/capacitor. Use terminal blocks for power,not6 A header pairs.18k VREF resistor required; default40 A limit is inappropriate.',vendor='Pololu',dk='2183-2991-ND')
add('SW1','Gold SPDT momentary(Open)-OFF-(Close) toggle','3-1825137-8',1,'each',6.95,'https://www.digikey.com/en/products/detail/te-connectivity-alcoswitch-switches/3-1825137-8/1021797','A105SYZB04. Low-current5 V control only; release removes PWM command and brakes.6.35 mm panel hole.',dk='450-1530-ND')
add('LO,LC','Sealed gold-contact roller-lever limits','D2VW-01L2-1MS',2,'each',12.31,'https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/D2VW-01L2-1MS/277823','Microload version,not old5 A silver switch. COM/NC in separate direction loops.300 mm leads,IP67,-40..85 C. Mount on existing frame to sense actual linkage position,not wheel rotations.',dk='SW432-ND')
add('J1','Panel4-pin power-DIN socket','KPJX-PM-4S-S',1,'each',2.70,'https://www.digikey.com/en/products/detail/kycon-inc/KPJX-PM-4S-S/9990082','7.5 A/contact. R7B pins1+4 positive;2+3 negative. Parallel both contacts of each polarity.13 mm main hole plus two3.2 mm holes19 mm apart. Buy two M3 mounting screws in installation basket.',dk='2092-KPJX-PM-4S-S-ND')
add('U1','5 V100 mA TO-92 regulator','L78L05ACZ',1,'each',.27,'https://www.digikey.com/en/products/detail/stmicroelectronics/L78L05ACZ/634716','No external capacitors required for stability per ST; use nearby470uF input bulk plus100nF local input and output. Pin1OUT,2GND,3IN per bottom-view manufacturer diagram.',dk='497-2952-ND')
add('D1,D2','Small-signal OR diodes','1N4148',2,'each',.10,'https://www.digikey.com/en/products/detail/onsemi/1N4148/458603','Both banded cathodes join PWM; separate anodes to OPEN and CLOSE command nodes. These are not motor flyback diodes.',dk='1N4148FS-ND')
add('R1,R2,R3','3.9kOhm1%1/4 W pulldown','MFR-25FBF52-3K9',3,'each',.10,'https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-3K9/9138150','One from each OPEN,CLOSE,PWM node to GND. Approx2 mA through selected limit at5 V; no motor current.',dk='MFR-25FBF52-3K9-ND')
add('R4','18kOhm1%1/4 W current-limit resistor','MFR-25FBF52-18K',1,'each',.10,'https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-18K/9138059','VREF to adjacent GND. Graph indicates roughly8 A; dashed low-setting curve is imprecise. Measure actual startup/chopping limit during bench commissioning; this is not a precision jam detector.',dk='MFR-25FBF52-18K-ND')
add('CB1','470uF35 V105 C low-ESR bulk capacitor','EEU-FM1V471',1,'each',1.07,'https://www.digikey.com/en/products/detail/panasonic-industry/EEU-FM1V471/613776','Across driver VM/GND within2 cm; stripe negative toGND. Additional to supplied150uF. Selected stocked FM variant replaces unavailable FR.',dk='P12415-ND')
m1=json.loads((ROOT/'controls/manual-m1/bom.json').read_text())['items'];mb={r['id']:r for r in m1}
for id,n,note in [('C1',3,'100nF at motor terminals,regulatorIN/GND andOUT/GND; nonpolarized.'),('FH1',1,'16AWG inline holder near positive wall-box power entry.10 A fuse below; retain16AWG throughout motor power path.'),('TVS1',1,'Across driver VM/GND at wall controller;bidirectional18 V standoff,25.2 V published maximum clamp at specified pulse. Not a substitute for short leads/bulk capacitor.'),('HS1',1,'Insulate individual logic/signal joints.'),('HS2',1,'Insulate16AWG splices; label all conductors.'),('BOX1',1,'90x90x60 mm insulating wall box. Single55x44 mm quarter-proto board carries driver and small signal circuit. Locate toggle away from driver/capacitor stack. Field drill only after dry fit; keep supply outside.')]:
 r=mb[id];add(id,r['part'],r['sku'],n,r['unit'],r['unit_price'],r['url'],note)
add('F1+spare','10 A32 V ATO fuse','0287010.U',2,'each',.47,'https://www.digikey.com/en/products/detail/littelfuse-inc/0287010-U/3996901','One fitted,one spare. Protects16AWG wiring;does not reliably protect stalled motor or trip before supply current limiting.')
add('PCB1','Quarter Perma-Proto board55x44 mm','1608',1,'each',3.95,'https://www.digikey.com/en/products/detail/adafruit-industries-llc/1608/5154676','Solder driver control header onto board;keep motor power out of proto traces. Use supplied power terminal block. Two M3 fixings on board mounting holes with nuts as stand-offs;leave copper clear.',dk='1528-1101-ND')
add('W16','16AWG stranded80 C wire,Digi-Spool cut length','1007-16-1-2000-002-1-TS',50,'foot,single conductor',.70000,'https://www.digikey.com/en/products/detail/cnc-tech/1007-16-1-2000-002-1-TS/28220632','Buy50 feet continuous cut length,not2000ft spool.40ft for two20ft motor conductors;10ft internal/slack. Label A/B at both ends. TS stranded;do not substitute solid TD.',dk='1175-1007-16-1-2000-002-1-TS-DS-ND')
add('W22','22AWG stranded105 C wire,Digi-Spool cut length','3051 SL013',125,'foot,single conductor',.49220,mb['W1']['url'],'Four20ft limit conductors=80ft;allow16ft local branching/internal/slack and cutting reserve. No motor current in22AWG.105 C wire price retained23October,not repriced for125ft tier.',dk='216-3051SL013-DS-ND')
for r in e:
 if r['id'] in ('C1','FH1','TVS1','HS1','HS2','BOX1','W22'):r['checked']='2026-10-23 retained price;quantity/scope updated24Oct'
(C/'bom.json').write_text(json.dumps(dict(revision='M2 with T8 compact drive',date='2026-10-24',delivery_zip='94131',items=e),indent=2)+'\n')
whole=[]
for r in rows:whole.append(dict(id=r['id'],category='mechanism',vendor=r['vendor'],sku=r['sku'],item=r['item'],need=r['quantity'],buy=r['order_quantity'],unit=r['order_unit'],unit_price=r['unit_price_usd'],line_total=r['line_total_usd'],url=r['url'],note=r['note'],checked=r['checked']))
for r in e:whole.append(dict(id=r['id'],category='manual controls',vendor=r['vendor'],sku=r['sku'],item=r['part'],need=r['quantity'],buy=r['quantity'],unit=r['unit'],unit_price=float(r['unit_price']),line_total=round(r['quantity']*float(r['unit_price']),2),url=r['url'],note=r['note'],checked=r['checked']))
oldledger=json.loads((ROOT/'procurement/2026-10-23/purchase_ledger.json').read_text())['items']
for r in oldledger:
 if r['category']!='installation':continue
 q=copy.deepcopy(r);q['unit_price']=float(q['unit_price']);q['line_total']=float(q['line_total']);q.pop('evidence',None)
 if q['id'].startswith('L_M3'):
  # 4 switch screws,2 board mounting screws,2 jack screws; board has two nuts per screw for standoff.
  q['need']=q['buy']=10 if q['id']=='L_M3_NUT' else 8
  q['line_total']=round(q['buy']*q['unit_price'],2);q['note']='M3 stock allowance for two limits(4),controller board(2) and power-DIN jack(2). Two extra nuts stand board off wall-box floor; four washers per board pair. Check field panel stacks before trimming/installing. Plastic limit bodies retain ordinary heads.'
 if q['id']=='C_TUBE':q['note']='25ft for20ft main route including free movement loop and5ft reserve. ID9.906mm. Six conductors(two16AWG+four22AWG) fit nominal24% area. Extra conduit for long separate limit branches is site-dependent. Rigid wall conduit may instead be picked up locally; retain flexible moving loop.'
 whole.append(q)
order=['ServoCity','AndyMark','McMaster-Carr','BelMetric','DigiKey','Pololu','JW Winco'];whole.sort(key=lambda r:(order.index(r['vendor']),r['category'],r['id']))
baskets=[dict(vendor=v,subtotal_usd=round(sum(r['line_total'] for r in whole if r['vendor']==v),2),lines=sum(r['vendor']==v for r in whole),shipping_usd=16.90 if v=='JW Winco' else None) for v in order]
total=round(sum(r['line_total'] for r in whole),2)
report=dict(revision='T8 + manual M2',date='2026-10-24',delivery_zip='94131',stock_subtotal_usd=total,shipping_tax_custom_printing_excluded=True,known_winco_shipping_usd=16.90,fulfillment_groups=len(baskets),items=whole,baskets=baskets,purchase_release='Integrated prototype selection; supplier preflight and installed commissioning required',native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest())
(Q/'purchase_ledger.json').write_text(json.dumps(report,indent=2)+'\n')
with (Q/'purchase_ledger.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(whole[0]),extrasaction='ignore');w.writeheader();w.writerows(whole)
with (Q/'digikey_import.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Part Number','Quantity','Customer Reference'])
 for r in e:
  if r['vendor']=='DigiKey':w.writerow([r['dk_part'],r['quantity'],r['id']])
notes=['437 RPM replaces the old14 RPM drive.49 pulley turns imply roughly19-25 seconds across explicit load/voltage sensitivities,not a guaranteed time.15 seconds is a goal.', '3L extra water gives29.42 N opening breakaway;just-over1L running is above9.81 N,not a whole-stroke maximum.4L to release metal contact is excluded from normal operation. Set open limit before that contact.', 'One ServoCity shipment combines motor and all stock drive/clamp/spacer parts. DigiKey supplies electrical items;Pololu and Winco remain separately fulfilled marketplace shipments. Do not assume checkout combines their freight.', '26 mechanical stock purchase lines replace28;two identical32mm clamps and one3mm spacer4-pack remove two SKUs. SixM4x12,sixM4x20,oneM5x70;OEMwheel/factory hardware andM3 electrical fixings remain exceptions.', 'T8 base and covers are15mm longer thanT7 to clear the rear motor terminals and wire bend. Use onlyT8 custom files;the oldT6/T7 cart is superseded. Four custom metal parts remain approved;all drive parts are stock.', 'Prices are public unit observations,not delivered quotes. Retained commodity prices carry their original date.125ft22AWG uses the retained23Oct per-foot rate as a conservative allowance;checkout may offer a lower tier. No orders placed.', 'Manufacturing preflight is not completed by a valid STEP. Confirm five bend operations/four countersinks/two taps onS01 in supplier preview before ordering. No taps/countersinks on three smaller parts.', 'Controller and supply stay shaded at wall;no MCU/Wi-Fi purchase yet. Hold-to-runM2 uses limits as low-current direction interlocks and brakes on release. Current chopping is not automatic jam shutdown.', 'Motor published ambient maximum60C/140F leaves no margin at a140F room peak. WhiteASA and brief strokes help but do not establish enclosure temperature. Commission at motor-case below55C and internal air below55C;stop if exceeded. No140F whole-unit operating rating claimed.', 'Limit mounting holes useM3 hardware directly on accessible existing frame;actual positions,wall anchors/conduit clips and branch protection depend on site. Tools,solder,labels and printing/fabrication are not priced as stock items.']
md=['# T8 + manual M2 buying list','',f'24 October2026 · ZIP94131 · **${total:.2f} stock parts before shipping,tax,metal fabrication and printing.** Known Winco freight adds$16.90;other freight unquoted.','', '|Order|Lines|Stock subtotal|','|---|---:|---:|']+[f'|{b["vendor"]}|{b["lines"]}|${b["subtotal_usd"]:.2f}|' for b in baskets]
for v in order:
 md+=['',f'## {v}','','|Ref|Exact item / buy link|Buy|Line|','|---|---|---:|---:|']
 for r in whole:
  if r['vendor']==v:md.append(f'|{r["id"]}|[{r["item"]} / {r["sku"]}]({r["url"]})|{r["buy"]} {r["unit"]}|${r["line_total"]:.2f}|')
md+=['','## Selection and ordering notes','']+['- '+n for n in notes]+['','[Buying CSV](purchase_ledger.csv) · [DigiKey CSV](digikey_import.csv) · [Manual wiring](../../controls/manual-m2/README.md) · [T8 CAD](../../revisions/rev-t8-compact-drive/output/comparison.html)']
(Q/'BUYING_LIST.md').write_text('\n'.join(md)+'\n')
(R/'PARTS_LIST.md').write_text('# T8 stock mechanical parts\n\n'+f'{len(rows)} mechanical purchase lines;${summary["stock_purchase_subtotal_usd"]:.2f} before freight/tax/fabrication.\n\nSee [complete vendor-grouped T8/M2 list](../../procurement/2026-10-24/BUYING_LIST.md) and [mechanical CSV](output/bom.csv).\n\nBoth drive mounts are stock32mm clamps on3mm spacers;all added mechanism screws are sixM4x12,sixM4x20 and oneM5x70 countersunk heads. Front jaw/top cover heads use solid finishing washers;factory/OEMhardware retains its specified style.\n')
page=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>T8 parts and orders</title><style>body{font:16px/1.5 system-ui;background:#f5f4ee;color:#263c43;margin:0}main{max-width:1100px;margin:auto;padding:25px}section{background:white;padding:18px;margin:20px 0;border:1px solid #ccd5d0;border-radius:6px}h1{font-size:30px}table{border-collapse:collapse;width:100%}td,th{padding:9px;text-align:left;border-bottom:1px solid #ddd}a{color:#167383}small,details{font-size:13px}.scroll{overflow:auto}.note{border-left:4px solid #627c68;padding:12px;background:#e9eee5}@media(max-width:650px){table{min-width:600px}}</style><main><h1>T8 / Faster manual drive</h1>',f'<p><strong>${total:.2f} stock parts ·7 fulfillment groups</strong><br>24October2026 ·ZIP94131 ·Shipping,tax,fabrication and prints excluded.</p>','<p><a href="comparison.html">Interactive model</a> · <a href="current_purchase_ledger.csv">Buying CSV</a> · <a href="current_digikey_import.csv">DigiKey CSV</a> · <a href="sendcutsend_rev_t8.zip">SendCutSend ZIP</a> · <a href="manual_wiring.html">Manual wiring</a></p>','<p class="note">437RPM motor;approximately19–25second travel across stated sensitivity cases. Limits stop before metal contact. Bench and installed testing remain necessary. Old slow-drive supply/switch circuit is superseded.</p>']
for b in baskets:
 page += [f'<section><h2>{b["vendor"]} / ${b["subtotal_usd"]:.2f}</h2><p>'+('Separate Winco marketplace shipment:listed$16.90 freight.' if b['vendor']=='JW Winco' else 'Separate Pololu marketplace shipment;freight needs checkout confirmation.' if b['vendor']=='Pololu' else 'Group these items in one order;shipping to94131 needs cart confirmation.')+'</p><div class="scroll"><table><tr><th>Ref</th><th>Item / SKU</th><th>Buy</th><th>Line</th></tr>']
 for r in whole:
  if r['vendor']==b['vendor']:page +=[f'<tr><td>{r["id"]}</td><td><a href="{html.escape(r["url"])}">{html.escape(r["item"])}</a><br><small>{html.escape(r["sku"])}</small><details><summary>Selection notes</summary>{html.escape(r["note"])}</details></td><td>{r["buy"]} {html.escape(r["unit"])}</td><td>${r["line_total"]:.2f}</td></tr>']
 page+=['</table></div></section>']
page+=['<h2>Ordering and commissioning</h2>']+['<p>'+html.escape(n)+'</p>' for n in notes]+['</main></html>']
(R/'output/parts_list.html').write_text('\n'.join(page));shutil.copyfile(Q/'purchase_ledger.csv',R/'output/current_purchase_ledger.csv');shutil.copyfile(Q/'digikey_import.csv',R/'output/current_digikey_import.csv')
(ROOT/'PARTS_TO_BUY.md').write_text(f'# Current transom buying list\n\nUse [T8 + manual M2](procurement/2026-10-24/BUYING_LIST.md):**${total:.2f} stock parts**,seven fulfillment groups,excluding freight,tax,custom metal and prints. Winco separately lists$16.90 shipping.\n\n[Interactive model](http://127.0.0.1:8788/output/comparison.html) · [Shopping page](revisions/rev-t8-compact-drive/output/parts_list.html) · [SendCutSend ZIP](revisions/rev-t8-compact-drive/output/sendcutsend_rev_t8.zip) · [Manual wiring](controls/manual-m2/README.md).\n\nT8 integrates the437RPM motor and measured site interfaces. PreviousT7/M1 motor,electrics andfabrication package are superseded. Supplier preflight and installed traction,limit/overrun and heat commissioning are still required. No orders placed.\n')
print(json.dumps(dict(summary=summary,total=total,baskets=baskets),indent=2))
# Apply the current procurement overlay after reproducing the T8 mechanical baseline.
# Native CAD and supplier exports are not regenerated by either purchasing builder.
import runpy
runpy.run_path(str(Q/'value-engineering/build_list.py'), run_name='__main__')
