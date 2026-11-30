"""Rev T7 matching cut files and consolidated mechanical shopping list."""
from pathlib import Path
import csv,hashlib,html,json,math,shutil,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
M=json.loads((R/'machining/manifest.json').read_text());P=json.loads((R/'cad/parameters.json').read_text())
# Same independently checked DXF encoding as S2, now fed the new flat manifest.
src=(ROOT/'revisions/rev-s2-rear-entry/build_delivery.py').read_text();a=src.index('def dxf(');b=src.index('by={',a);code=src[a:b].replace("  rows.extend([0,'LWPOLYLINE',8,'CUT',90,4,70,1])","  if ss.get('axis')=='x':pts2=[(x-(v-y),y+(u-x)) for u,v in pts2]\n  rows.extend([0,'LWPOLYLINE',8,'CUT',90,4,70,1])")
exec(code)
for row in M['parts'][:2]:row.update(dxf(row['flat_dxf'],row['flat_outline_mm'],row['flat_holes_mm'],bulges=row.get('flat_outline_bulges'),slots=row.get('flat_slots',[])))
M['parts'][2].update(dxf('S03_front_plate_0p125_6061.dxf',rr(66,45,3),[(16,29,2.4),(60,29,2.4)],[0,math.tan(math.pi/8)]*4,[dict(center_mm=[20,9],width_mm=5.5,travel_mm=6)]))
M['parts'][3].update(dxf('S04_keeper_0p125_6061.dxf',rr(56,22,2),[(6,6,2.4),(50,6,2.4)],[0,math.tan(math.pi/8)]*4))
M['manufacturing_release']=False;M['supplier_bending_rules_checked']='2026-10-16';(R/'machining/manifest.json').write_text(json.dumps(M,indent=2)+'\n')
old=json.loads((ROOT/'procurement/2026-10-16/purchase_ledger.json').read_text())['items'];by={r['id']:r for r in old}
rows=[]
def keep(id,quantity=None):
 r=by[id].copy();r['quantity']=quantity if quantity is not None else r['model_quantity'];r['note']=r['model_notes'];rows.append(r);return r
for id in ['D01','D02','D03','D04','D05','D10','D07','D11','P02','S31','H01','H02','H07','H08','H11','F01','F35']:keep(id)
r=keep('S33',4);r.update(id='T7_HINGE_WASHER',order_quantity=4,note='Four stock DIN125 M4 A2 washers,4.3IDx9ODx0.8mm,one below each hinge nut to bridge the4.8x6.8mm setup slot.',evidence='../../procurement/2026-10-16/evidence/belmetric_washer.json')
# Changed exact purchases and quantities; old nine redundant SKU rows are not carried forward.
r=next(r for r in rows if r['id']=='H01');r.update(sku='237-AL-30-30-A-EL',item='30 x30 aluminum stock hinge',price_per_order_unit_usd=14.08,url='https://www.digikey.com/en/products/detail/j-w-winco/237-AL-30-30-A-EL/16023593',vendor='JW Winco',note='18x18 mounting pattern;M4 countersunk screws. Public exact-SKU marketplace price;ships separately from Winco,not combined DigiKey fulfillment. Compare direct Winco cart before ordering.',evidence='Primary exact supplier product listing,2026-10-16')
r=keep('P03');r.update(note='Stock4mm rear spacer;motor/coupler return2mm forward fromT.11mm axle insertion,12.5mm motor insertion,1.5mm shaft-end gap;0.15mm bearing gap.')
r=keep('S32',2);r.update(note='Two purchased3mm spacers under stock bearing clamp;two remaining pack spares.')
r=keep('F45',4);r.update(id='T2_M4_CS12',order_quantity=4,sku='SF4X12SS',item='M4x12 countersunk socket screw',price_per_order_unit_usd=.14,url='https://belmetric.com/m4x0-7-flat-head-cap-screw-a2-stainless-iso-10642/',note='Two bearing-floor and two top cover screws;length includes head. Replaces M4x14 socket screws and their flat washers. Nominal insertion4.2507mm at bearing mount;top cover nominal4.5mm metal engagement.',evidence='research/countersunk_hardware.json')
r=keep('H03',8);r.update(id='T2_M4_CS20',order_quantity=8,sku='SF4X20SS',item='M4x20 countersunk socket screw',price_per_order_unit_usd=.18,url='https://belmetric.com/m4x0-7-flat-head-cap-screw-a2-stainless-iso-10642/',note='Eight DIN7991 screws:2 motor,2 front jaw,4 stock hinge with stock plain washers under the nuts. Metal-base motor heads nominally flush;other added joints use finishing washers or factory hinge seats.',evidence='research/countersunk_hardware.json')
r=keep('F30',6);r.update(id='T_N4',order_quantity=6,item='Standard M4 DIN934 hex nut',note='6 identical NR4SS:2 front jaws,4 hinge.7mm AF,3.2mm high.')
r=keep('H10',2);r.update(id='T_N5',order_quantity=2,item='M5 all-metal locking nut',note='Two identical AML5SS,4mm catalog height:one locks spring bolt to front jaw,one adjusts spring preload. No separate thin-jam nut SKU.')
r=keep('S33',4);r.update(id='T2_FIN4',sku='WFNSH4SS',item='M4 solid stainless countersunk finishing washer',order_quantity=4,price_per_order_unit_usd=.32,url='https://belmetric.com/finish-washer-stainless/',note='Four stock11OD/4.5ID/2.5high washers:2 front jaw,2 top enclosure screws. Top washers seat on stock metal sleeves through loose printed cover lap clearances.',evidence='research/countersunk_hardware.json')
r=keep('H09',3);r.update(id='T_W5',order_quantity=3,note='Three identical15OD/5.3ID/1.2mm M5 flat washers:front-slot underside and two spring seats. Top-slot washer changes to WFNSH5SS.')
r=keep('H09',1);r.update(id='T2_FIN5',order_quantity=1,sku='WFNSH5SS',item='M5 solid stainless countersunk finishing washer',price_per_order_unit_usd=.42,url='https://belmetric.com/finish-washer-stainless/',note='One14OD/5.5ID/3high finishing washer atop spring-adjuster slot. Allows slotted positioning with M5 flat head;no countersinking the slot.',evidence='research/countersunk_hardware.json')
# One new spacer size joins the existing goBILDA basket.
rows.append(dict(id='T7_UPPER5',sku='1502-0006-0050',item='4ID6OD5mm metal spacer',vendor='goBILDA',quantity=2,order_quantity=1,order_unit='4-pack',price_per_order_unit_usd=1.94,url='https://www.gobilda.com/1502-series-4mm-id-spacer-6mm-od-5mm-length-4-pack/',note='Two top cover hard-stop sleeves;two pack spares. M4x12 screws pass through finish washer/sleeve and thread directly into metal return.',evidence='research/SOURCES.md'))
# T7 purchasing-only substitution;frozen CAD envelope remains unchanged.
replacement=json.loads((R/'research/sleeve_purchase_override.json').read_text())
r=next(r for r in rows if r['id']=='H11')
r.update(sku=replacement['sku'],vendor=replacement['vendor'],price_per_order_unit_usd=replacement['price_each_usd'],url=replacement['url'],item='20mm stainless spring-stop sleeve',order_quantity=1,order_unit='each',note='T7 substitution:20mm length,+/-0.13;8mmOD,+/-0.13;5.3mmID,+0.3/-0. Same nominal dimensions;T7 native now identifies McMaster92871A063. Adds to existing McMaster order;no separate Mouser mechanical order. See sleeve_substitution_checks.json.',evidence='research/sleeve_purchase_override.json')
# Current purchasing observations are an explicit overlay; geometry remains T7.
updates_path=ROOT/"procurement/2026-10-23/price_updates.json"
updates={q["id"]:q for q in json.loads(updates_path.read_text())["items"]} if updates_path.exists() else {}
# Replace stale notes on retained changed components.
for r in rows:
 if r['id']=='D02':r['note']='Black60A,2inch,Nub-bore am-3156_blk.25.4mm tire bridges measured23.62mm pulley rims;0.89mm centered overhang each side. Do not substitute a different bore or durometer.'
 if r['id']=='D01':r['note']='Exact 270:1 motor: 1.353 Nm rated at 14 RPM, versus 0.565 Nm required for the estimated 5 lbf pull (2.40x rated torque reserve). 37 mm case/6 mm D-shaft match T7; motor returns 2 mm forward to S2 station. Wheel retains independent stock bearings. User estimates about 140F peak; 150F is not mandatory. Motor ambient/duty rating remains unpublished; see research/motor-sizing-2026-10-23/AUDIT.md.'
 if r['id']=='D04':r['note']='Existing37mm clamp on two stock10mm spacers;M4x20 countersunk with nominally flush head gives5.2507mm nominal insertion. No flat washer under these four drive heads.'
 if r['id']=='D05':r['note']='Existing cartridge in stock32mm floor clamp. Clamp axis24mm above its foot plus3mm spacer matches motor axis27mm above common floor;no bent bearing flange.'
 if r['id']=='D10':r['note']='Stock1400-0032-0032 clamp;two3mm stock spacers,M4x12 countersunk screws attach to the flat base. No custom bearing seats or front flange.'
 if r['id']=='D07':r['note']='Stock25mm coupling returns2mm forward;12.5mm motor insertion,11mm axle insertion,1.5mm end gap. Verify purchased clamp contact/grip before operation.'
 if r['id']=='H07':r.update(sku='SF5X70SS',item='M5x70 countersunk socket spring adjuster',price_per_order_unit_usd=.92,url='https://belmetric.com/m5x0-8-flat-head-cap-screw-a2-stainless-iso-10642/',note='Full overall length70mm includes head. Head atY=-28.33 atop stock WFNSH5SS washer;tipY=-98.33. Same two M5 all-metal locknuts retained.',evidence='research/countersunk_hardware.json')
 u=updates.get(r['id'])
 if u:
  r.update(price_per_order_unit_usd=u['price'],sku=u['sku'],url=u['url'],checked=u['checked'],evidence=u['evidence'])
  for k in ('vendor','note'):
   if k in u:r[k]=u[k]
  if r['id']=='H02':r['item']='304 stainless U-bolt,1/4-20,1-1/8 ID,2 inch inside height;two nuts included'
  if r['id']=='H01':r['note']='Exact30x30 aluminum hinge,18x18mm mounting pattern. DigiKey marketplace ships separately from Winco;listed shipping$16.90. Not combined with DigiKey electronics.'
 else:r['checked']='2026-10-16 (retained price evidence;not refreshed)'
 r['line_total_usd']=round(r['order_quantity']*r['price_per_order_unit_usd'],2)
 r['unit_price_usd']=r['price_per_order_unit_usd']
# Publish only current T7 selections;the unchanged S2 ledger retains provenance.
rows=[{k:r[k] for k in ['id','quantity','item','sku','vendor','order_quantity','order_unit','unit_price_usd','line_total_usd','url','note','checked','evidence']} for r in rows]
rows.sort(key=lambda r:(r['vendor'],r['id']))
summary=dict(procurement_revision='T7',previous_T5_stock_subtotal_usd=151.07,mechanical_purchase_SKUs=len(rows),old_mechanical_purchase_SKUs=26,required_pieces_excluding_threadlocker=sum(float(r['quantity']) for r in rows if r['id']!='F35'),old_required_pieces_excluding_threadlocker=61,stock_purchase_subtotal_usd=round(sum(r['line_total_usd'] for r in rows),2),old_stock_purchase_subtotal_usd=149.39,not_delivered_quote=True,shipping_tax_excluded=True)
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n');(R/'output/parts_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
keys=['id','quantity','item','sku','vendor','order_quantity','order_unit','unit_price_usd','line_total_usd','url','note']
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore');w.writeheader();w.writerows(rows)
md=['# Rev T7 — consolidated mechanical buying list','',f'**{len(rows)} stock mechanical purchase lines, versus26 inT2;four extra plain washers bridge the new hinge slots.** Required piece count excludes factory internals and spare pieces forced by pack sizes; see comparison below. Includes consumable threadlocker.','',f'Listed purchases **${summary["stock_purchase_subtotal_usd"]:.2f} before shipping/tax**, versus T2 $149.39. New T7 metal geometry needs a new supplier quote. The saved T6 cartCM08B333/$99.44 is historical and does not match T7;ASA printing is unquoted. Base has five bends and four underside drive countersinks;Four stock M4 washers bridge the hinge setup slots;no total-project savings guarantee.','', '|Vendor|Part / exact SKU|Need|Buy|USD line|','|---|---|---:|---|---:|']
for r in rows:md.append(f'|{r["vendor"]}|[{r["item"]} — {r["sku"]}]({r["url"]})|{r["quantity"]}|{r["order_quantity"]} {r["order_unit"]}|${r["line_total_usd"]:.2f}|')
md+=['','## Standard hardware','', '**Added metric screws all use countersunk socket heads:**8 × M4×20,4 × M4×12 and1 × M5×70 spring adjuster. Four OEM6-32 wheel screws and factory clamp/set screws remain their specified styles. Heads at the motor/bearing mounts recess into metal;other added joints use stock finishing washers or factory hinge seats. Finishing washers sit proud of the surface;these are countersunk heads,not a claim that every surface is flush.','',f'Required mechanical pieces: **{summary["required_pieces_excluding_threadlocker"]:g} versus {summary["old_required_pieces_excluding_threadlocker"]:g}**, excluding threadlocker,custom sheets,prints,electrical parts,factory internals and pack spares.','', '## Order grouping','', 'Prices refreshed23 October. McMaster8896T104 replaces the Ace U-bolt with matching mounting dimensions, saving$4.74 and removing one fulfillment group. Current core has six mechanical fulfillment groups;DigiKey electronics makes seven. All goBILDA drive parts stay together rather than splitting them across special-order RobotShop listings. BelMetric retains inexpensive individual fasteners. The four custom T7 metal parts require a fresh quote;the old T6 cartCM08B333 is superseded for these files. Hinge marketplace fulfillment remains a separate Winco shipment even when bought through DigiKey. No order placed;delivery ZIP94131.','', 'The [complete current buying list](../../procurement/2026-10-23/BUYING_LIST.md) includes manual M1 electronics and the sourced McMaster M16 conduit system for the20ft wall route. Purchase-only interface checks cover the U-bolt and conduit replacement;T7 native and fabricated files are unchanged. The28mm front flat land is confirmed and accepts the22mm keeper. User approved retaining all three simple attachment plates as part of the housing assembly.','', '## Receipt/assembly notes','']
for r in rows:md.append(f'- **{r["id"]}:** {r["note"]}')
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
trs=''.join(f'<tr><td>{r["id"]}</td><td>{r["quantity"]}</td><td><a href="{html.escape(r["url"])}">{html.escape(r["item"])} / {r["sku"]}</a></td><td>{r["vendor"]}</td><td>${r["line_total_usd"]:.2f}</td></tr>' for r in rows)
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>Rev T7 parts</title><style>body{font:16px system-ui;background:#f5f4ee;margin:30px;color:#263c43}td{padding:10px;border-bottom:1px solid #ccc}a{color:#277184}</style><h1>T7 / Consolidated mechanical orders</h1><p>'+str(len(rows))+' purchase lines. Prices exclude shipping/tax/custom fabrication. <a href="../PARTS_LIST.md">Full selection notes</a> · <a href="comparison.html">CAD</a> · <a href="bom.csv">CSV</a></p><table>'+trs+'</table>')
for row in M['parts']:
 for field in ('quote_step','flat_dxf'):shutil.copyfile(R/'machining'/row[field],R/'sendcutsend'/row[field])
for ident in ('S01_base','S02_rear_hanger'):shutil.copyfile(R/'sendcutsend'/(ident+'.step'),R/'output'/(ident+'_T7.step'))
shutil.copyfile(R/'PRINTING.md',R/'print/PRINTING.md')
# Byte hashes identify the exact eight supplier geometry files in this package.
files=sorted(p for p in (R/'sendcutsend').iterdir() if p.suffix in ('.step','.dxf'))
(R/'sendcutsend/FILES_SHA256.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
for folder in ('sendcutsend','print'):
 with zipfile.ZipFile(R/'output'/('sendcutsend_rev_t7.zip' if folder=='sendcutsend' else 'asa_print_rev_t7.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted((R/folder).iterdir()):
   if f.is_file():z.write(f,f.name)
print(json.dumps(summary,indent=2))

# Publish the whole-system vendor baskets after the core files are complete.
import runpy
runpy.run_path(str(ROOT/"procurement/2026-10-23/build_list.py"),run_name="__main__")
