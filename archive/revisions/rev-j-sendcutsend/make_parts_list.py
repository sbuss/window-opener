"""Derive current mechanical requirements without rewriting the stock revision."""
from pathlib import Path
import csv,math,json
R=Path(__file__).resolve().parent;OLD=R.parent/'rev-i-load-path';rows=[]
changes={'H07':(8,'Four bearing bolts plus four pivot-mount bolts; all M4x12.'),'H08':(4,'Only the four retained limit-station M4x16 bolts remain.'),'H09':(3,'Two motor feet plus one moving spring anchor, M4x18.'),'H10':(6,'Two moving spring-eye washers and four retained limit-station washers.'),'H11':(6,'Two spring-anchor locknuts and four retained limit-station locknuts.'),'I09':(3,'One fixed spring-anchor M4x25 plus two hinge-side captured-nut M4x25 bolts.'),'I10':(7,'Three fixed spring-anchor washers plus four plate-joint washers; 12mm OD.')}
for r in csv.DictReader((OLD/'parts_list.csv').open()):
 if r['id'] in ('M05','I01'):continue
 if r['id'] in changes:r['quantity_needed'],r['fit_note']=changes[r['id']]
 r['packs_to_buy']=math.ceil(int(r['quantity_needed'])/int(r['quantity_per_pack']))
 if r['price_per_pack_usd']:r['line_total_usd']=round(float(r['price_per_pack_usd'])*r['packs_to_buy'],2)
 r['price_basis']='Historical September quote only; not refreshed for this October revision. '+r['price_basis']
 rows.append(r)
fields=list(rows[0])
def add(id,part,sku,qty,pack,url,note):
 d={k:'' for k in fields};d.update(id=id,group='Drive',part=part,sku=sku,quantity_needed=qty,quantity_per_pack=pack,packs_to_buy=math.ceil(qty/pack),url=url,fit_note=note,price_basis='Unquoted');rows.append(d)
for m in json.loads((R/'cut-files/manifest.json').read_text())['parts']:add(m['id'],'Custom flat '+m['id'],m['id'],m['quantity'],1,'https://app.sendcutsend.com/','Upload this revision’s matching DXF, 6061-T6 aluminum .125 inch; no bends. Prototype quote only.')
add('J04','M4x20 socket-head screw','2800-0004-0020',2,25,'https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-20mm-length-25-pack/','Two spring-side captured-nut joints.')
add('J05','M4x0.7 plain hex nut, AF7 x3.2mm','McMaster 90592A090',4,100,'https://www.mcmaster.com/90592A090/','Catalog DIN934 plain steel envelope; 7.5x3.6mm cut pockets. Local matching small packs may be cheaper. Removable threadlocker needed; finish/fit to confirm.')
with (R/'parts_list.csv').open('w',newline='') as f:w=csv.DictWriter(f,fields);w.writeheader();w.writerows(rows)
lines=['# Rev J mechanical parts and cut list','','The motor, tire, bearings, shaft, coupling, spacers and housing attachment carry over from [Rev I](../rev-i-load-path/PARTS_LIST.md). This list removes its stock channel and two square blocks, and updates the fastener quantities for the four custom plates. September prices remain only in the CSV as historical quotes; **there is no current complete cost or SendCutSend quote**. Add removable threadlocker as an assembly consumable; a product is not selected here.','','| Item / purchase or quote link | SKU | Needed | Pack size | Buy packs | Fit / use |','|---|---|---:|---:|---:|---|']
for r in rows:lines.append(f"| {r['id']} · [{r['part']}]({r['url']}) | {r['sku']} | {r['quantity_needed']} | {r['quantity_per_pack']} | {r['packs_to_buy']} | {r['fit_note']} |")
lines+=['','For the three custom rows, the link is the vendor quote portal, not an existing product. Use the [cut files and order instructions](cut-files/README.md). The nut dimensions are supported by [McMaster’s catalog table](https://www.mcmaster.com/products/uncoated-steel-hex-nuts/); exact part-page price/stock is unverified.','','The spring is still provisional and the pipe-clamp interfaces are unqualified. This update does not finalize the retained controls, electrical supplies, guard/catch or endpoint mounting. See [design notes](README.md).','']
(R/'PARTS_LIST.md').write_text('\n'.join(lines));print('Wrote',len(rows),'BOM rows')
