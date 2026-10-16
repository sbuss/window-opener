"""Rev T1 matching cut files and consolidated mechanical shopping list."""
from pathlib import Path
import csv,hashlib,html,json,math,shutil,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
M=json.loads((R/'machining/manifest.json').read_text());P=json.loads((R/'cad/parameters.json').read_text())
# Same independently checked DXF encoding as S2, now fed the new flat manifest.
src=(ROOT/'revisions/rev-s2-rear-entry/build_delivery.py').read_text();a=src.index('def dxf(');b=src.index('by={',a);exec(src[a:b])
for row in M['parts'][:2]:row.update(dxf(row['flat_dxf'],row['flat_outline_mm'],row['flat_holes_mm'],slots=row.get('flat_slots',[])))
M['parts'][2].update(dxf('S03_front_plate_0p125_6061.dxf',rr(66,45,3),[(16,29,2.4),(60,29,2.4)],[0,math.tan(math.pi/8)]*4,[dict(center_mm=[20,9],width_mm=5.5,travel_mm=6)]))
M['parts'][3].update(dxf('S04_keeper_0p125_6061.dxf',rr(56,22,2),[(6,6,2.4),(50,6,2.4)],[0,math.tan(math.pi/8)]*4))
M['manufacturing_release']=False;M['supplier_bending_rules_checked']='2026-10-16';(R/'machining/manifest.json').write_text(json.dumps(M,indent=2)+'\n')
old=json.loads((ROOT/'procurement/2026-10-16/purchase_ledger.json').read_text())['items'];by={r['id']:r for r in old}
rows=[]
def keep(id,quantity=None):
 r=by[id].copy();r['quantity']=quantity if quantity is not None else r['model_quantity'];r['note']=r['model_notes'];rows.append(r);return r
for id in ['D01','D02','D03','D04','D05','D10','D07','D11','P02','S31','H01','H02','H07','H08','H11','F01','F35']:keep(id)
# Changed exact purchases and quantities; old nine redundant SKU rows are not carried forward.
r=next(r for r in rows if r['id']=='H01');r.update(sku='237-AL-30-30-A-EL',item='30 x30 aluminum stock hinge',price_per_order_unit_usd=14.08,url='https://www.digikey.com/en/products/detail/j-w-winco/237-AL-30-30-A-EL/16023593',vendor='JW Winco',note='18x18 mounting pattern;M4 countersunk screws. Public exact-SKU marketplace price;ships separately from Winco,not combined DigiKey fulfillment. Compare direct Winco cart before ordering.',evidence='Primary exact supplier product listing,2026-10-16')
r=keep('P03');r.update(note='Stock4mm rear spacer;motor/coupler return2mm forward fromT.11mm axle insertion,12.5mm motor insertion,1.5mm shaft-end gap;0.15mm bearing gap.')
r=keep('S32',2);r.update(note='Two purchased3mm spacers under stock bearing clamp;two remaining pack spares. Shell retains its T metal nut limiters.')
r=keep('F45',2);r.update(order_quantity=2,note='Two M4x14 socket screws for stock bearing floor clamp,through4.7498mm base,1mm washer and3mm spacer.5.2502mm nominal thread insertion;do not substitute20mm screws.')
r=keep('F18',8);r.update(id='T_M4',item='Standard assembly screw M4x20 socket head',order_quantity=8,note='8 identical screws:2 motor,2 front jaw,2 shell,2 lid. BSH4X20SS full thread. Two M4x14 bearing screws are a necessary length exception;no M3 lid screws.')
r=keep('H03',4);r.update(id='T_M4_CS',order_quantity=4,sku='SF4X20SS',item='M4x20 countersunk hinge screw',price_per_order_unit_usd=.18,url='https://belmetric.com/m4x0-7-flat-head-cap-screw-a2-stainless-iso-10642/',note='Four DIN7991 M4x20 in stock hinge;no bearing flange/countersinks. Same M4 thread/20mm overall nominal length, different head from assembly screws.',evidence='research/belmetric_flat.json')
r=keep('F30',12);r.update(id='T_N4',order_quantity=12,item='Standard M4 DIN934 hex nut',note='12 identical NR4SS:2 front jaws,4 hinge,2 captive lid,2 shell retainers and2 shell metal limiters.7mm AF,3.2mm high.')
r=keep('H10',2);r.update(id='T_N5',order_quantity=2,item='M5 all-metal locking nut',note='Two identical AML5SS,4mm catalog height:one locks spring bolt to front jaw,one adjusts spring preload. No separate thin-jam nut SKU.')
r=keep('S33',6);r.update(id='T_W4',sku='WFE4X12SS',item='Standard M4 wide washer',order_quantity=6,price_per_order_unit_usd=.10,url='https://belmetric.com/fender-washer-a2-stainless-din-9021/',note='4.3IDx12ODx1mm DIN9021.2 motor,2 bearing,2 shell. Nominal1mm;verify purchased thickness/thread stacks.',evidence='research/belmetric_wide.json')
r=keep('H09',4);r.update(id='T_W5',order_quantity=4,note='Four identical WFE5X15SS,5.3IDx15ODx1.2mm:two front slot washers andtwo spring seats. No10mm-OD M5 washer SKU.')
# Replace stale notes on retained changed components.
for r in rows:
 if r['id']=='D01':r['note']='Motor returns2mm forward to S2 drive station. No manufacturer radial-load rating found;wheel retains independent stock bearings.'
 if r['id']=='D04':r['note']='Existing37mm clamp on two stock10mm spacers;M4x20 with1mm washer gives4.2502mm nominal thread insertion.'
 if r['id']=='D05':r['note']='Existing cartridge in stock32mm floor clamp. Clamp axis24mm above its foot plus3mm spacer matches motor axis27mm above common floor;no bent bearing flange.'
 if r['id']=='D10':r['note']='Stock1400-0032-0032 clamp;two3mm stock spacers,M4x14 screws and1mm washers attach to the flat base. No custom bearing seats or front flange.'
 if r['id']=='D07':r['note']='Stock25mm coupling returns2mm forward;12.5mm motor insertion,11mm axle insertion,1.5mm end gap. Verify purchased clamp contact/grip before operation.'
 if r['id']=='H07':r['note']='Only long assembly fastener:M5x70 full-thread draw-bolt,head atY=-28.8. Both M5 washers15OD;front locknut and spring adjusting nut are same AML5SS.'
 r['line_total_usd']=round(r['order_quantity']*r['price_per_order_unit_usd'],2)
 r['unit_price_usd']=r['price_per_order_unit_usd'];r['checked']='2026-10-16'
# Publish only current T1 selections;the unchanged S2 ledger retains provenance.
rows=[{k:r[k] for k in ['id','quantity','item','sku','vendor','order_quantity','order_unit','unit_price_usd','line_total_usd','url','note','checked','evidence']} for r in rows]
rows.sort(key=lambda r:(r['vendor'],r['id']))
summary=dict(mechanical_purchase_SKUs=len(rows),old_mechanical_purchase_SKUs=32,required_pieces_excluding_threadlocker=sum(float(r['quantity']) for r in rows if r['id']!='F35'),old_required_pieces_excluding_threadlocker=sum(float(r['model_quantity']) for r in old if r['stage']=='mechanical' and r['id']!='F35'),stock_purchase_subtotal_usd=round(sum(r['line_total_usd'] for r in rows),2),old_stock_purchase_subtotal_usd=154.98,not_delivered_quote=True,shipping_tax_excluded=True)
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n');(R/'output/parts_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
keys=['id','quantity','item','sku','vendor','order_quantity','order_unit','unit_price_usd','line_total_usd','url','note']
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore');w.writeheader();w.writerows(rows)
md=['# Rev T1 — simplified mechanical buying list','',f'**{len(rows)} stock mechanical purchase lines, down from32.** Required piece count excludes factory internals and spare pieces forced by pack sizes; see comparison below. Includes consumable threadlocker.','',f'Listed purchases **${summary["stock_purchase_subtotal_usd"]:.2f} before shipping/tax**, versus S2 $154.98. Custom metal/bends and ASA printing are unquoted. Base has four bends and no countersinks;no total-project savings guarantee.','', '|Vendor|Part / exact SKU|Need|Buy|USD line|','|---|---|---:|---|---:|']
for r in rows:md.append(f'|{r["vendor"]}|[{r["item"]} — {r["sku"]}]({r["url"]})|{r["quantity"]}|{r["order_quantity"]} {r["order_unit"]}|${r["line_total_usd"]:.2f}|')
md+=['','## Standard hardware','', '**Ordinary screws:** 8 × M4×20 socket head. **Bearing clamp:** 2 × M4×14 socket head, a necessary length exception. **Hinge:** 4 × M4×20 countersunk; a required head-style exception. **Spring adjuster:** 1 × M5×70 full thread. **Wheel:** 4 × factory-compatible6-32×1¼, a required thread/length exception. Catalog-included hub/coupling/clamp screws and U-bolt nuts are not separate purchases. M4 is the common assembly thread, with14/20mm lengths;M5×70 is the spring adjuster. These and OEM wheel screws are explicit exceptions.','',f'Required mechanical pieces: **{summary["required_pieces_excluding_threadlocker"]:g} versus {summary["old_required_pieces_excluding_threadlocker"]:g}**, excluding threadlocker, custom sheets, prints, electrical parts, factory-internal parts and pack spares.','', '## Order grouping','', 'One goBILDA basket for drivetrain/spacers; one AndyMark basket for wheel/Nub; one BelMetric hardware bag; McMaster spring/wheel screws/threadlocker together. Reuse owned threadlocker. Sleeve is still Mouser; U-bolt separately. Hinge marketplace fulfillment is a separate Winco shipment with its own fee, even when purchased on DigiKey; compare direct Winco before payment. No orders placed. Delivery ZIP94131.','', 'Manual electronics remain [M1,unchanged](../../controls/manual-m1/PARTS.md),not the deferred smart-controller list. The rear conduit/nut/seal must still be finalized as one obtainable system before ordering its hole. No unsupported replacement is included as though already fitted.','', '## Receipt/assembly notes','']
for r in rows:md.append(f'- **{r["id"]}:** {r["note"]}')
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
trs=''.join(f'<tr><td>{r["id"]}</td><td>{r["quantity"]}</td><td><a href="{html.escape(r["url"])}">{html.escape(r["item"])} / {r["sku"]}</a></td><td>{r["vendor"]}</td><td>${r["line_total_usd"]:.2f}</td></tr>' for r in rows)
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>Rev T1 parts</title><style>body{font:16px system-ui;background:#f5f4ee;margin:30px;color:#263c43}td{padding:10px;border-bottom:1px solid #ccc}a{color:#277184}</style><h1>T1 / Floor bearing and standard hardware</h1><p>'+str(len(rows))+' purchase lines. Prices exclude shipping/tax/custom fabrication. <a href="../PARTS_LIST.md">Full selection notes</a> · <a href="comparison.html">CAD</a> · <a href="bom.csv">CSV</a></p><table>'+trs+'</table>')
for row in M['parts']:
 for field in ('quote_step','flat_dxf'):shutil.copyfile(R/'machining'/row[field],R/'sendcutsend'/row[field])
for folder in ('sendcutsend','print'):
 with zipfile.ZipFile(R/'output'/('sendcutsend_rev_t1.zip' if folder=='sendcutsend' else 'asa_print_rev_t1.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted((R/folder).iterdir()):
   if f.is_file():z.write(f,f.name)
print(json.dumps(summary,indent=2))
