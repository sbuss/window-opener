from pathlib import Path
import csv,json
R=Path(__file__).resolve().parent;OLD=R.parent/'rev-j-sendcutsend';rows=[]
for q in csv.DictReader((OLD/'parts_list.csv').open()):
 if q['id'] in ['M01','M02','M03','M08','M09','M10','M11','M12','M13','H01','H02','H05','H12','I04']:
  rows.append(dict(id=q['id'],part=q['part'],sku=q['sku'],quantity=6 if q['id']=='H02' else q['quantity_needed'],url=q['url'],status='Retained catalog part; earlier fit notes apply. Spring force still unqualified.' if q['id']=='M13' else 'Retained catalog part; earlier fit notes apply.'))
def add(id,part,sku,qty,url,status):rows.append(dict(id=id,part=part,sku=sku,quantity=qty,url=url,status=status))
for m in json.loads((R/'cut-files/manifest.json').read_text())['parts']:
 add(m['id'],f"Custom flat {m['id']}, {m['thickness_mm']}mm 6061",m['id'],m['quantity'],'https://app.sendcutsend.com/','Prototype profile only; no supplier preflight or price. Do not order yet.')
add('K06','3/8-inch bore face-mount hub','1310-0016-0375',2,'https://www.gobilda.com/1310-series-hyper-hub-3-8-bore/','Manufacturer CAD; internal thread detail suppressed only. Listed $7.99 each on2026-10-14.')
add('K07','Flanged nylon pivot bushing','6389K445',2,'https://www.mcmaster.com/product/6389K445/','Catalog dimensions; laser hole fit NOT qualified. Price unverified.')
add('K08','3/8-inch x6-inch stainless shaft','634212',1,'https://www.servocity.com/0-375-3-8-x-6-00-stainless-steel-precision-shafting/','Catalog dimensions; listed $5.29 on2026-10-14.')
add('K09','Pivot thrust shims, total4mm','9.7 ID x14 OD x1mm target',4,'https://www.mcmaster.com/products/shims/','Supplier category only. Exact SKU/material and final stack unresolved; CAD target envelope, not a confirmed part.')
add('K10','M4x40 hex-head clamp bolt','DIN933 envelope',4,'https://www.mcmaster.com/products/hex-head-screws/','Supplier category only. Exact head dimensions and 7mm wrench access must be verified; no approved SKU.')
for length,qty in [(10,8),(12,4),(18,2),(20,9),(25,2),(30,1)]:
 add('K11_'+str(length),f'M4x{length} socket screw',f'2800-0004-{length:04d}',qty,f'https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-{length}mm-length-25-pack/','Catalog family link; counts from modeled joints. Pack availability and final thread engagement need purchase audit.')
add('K12','M4 plain hex nut','90592A090',8,'https://www.mcmaster.com/90592A090/','7mm AF x3.2mm envelope; nut pockets must pass fit test.')
add('K13','M4 nyloc nut','2812-0004-0007',8,'https://www.servocity.com/m4-x-0-7mm-zinc-plated-steel-nylon-insert-locknut-25-pack/','Nominal5.2mm thickness. Simplified nut envelopes in CAD.')
add('K14','M4 fender washer12mm OD','91116A130',10,'https://www.mcmaster.com/91116A130/','Nominal1mm thickness; supplier tolerance affects spring-hook/plate joint stack.')
with (R/'parts_list.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
text='# Rev K mechanical parts list — prototype\n\nThis updates the mechanical model only. It is **not an order-ready kit**: the shims, hex-bolt head/tool fit, custom clamps, bushings and spring require resolution. Category links are explicitly labeled; they do not certify a purchasable fit. Controls, limits and wiring remain the earlier separate design and still need commissioning.\n\nRemoved from Rev J: three CADDY pipe clamps and liners, threaded eyes/jam nuts, two pedestal pivot mounts, the old4-inch pivot shaft, and the J carriage plates.\n\n| Part | Qty | Link / status |\n|---|---:|---|\n'
for q in rows:text+=f"| {q['part']} ({q['sku']}) | {q['quantity']} | [Source]({q['url']}). {q['status']} |\n"
text+='\nNew cut parts total12 pieces from5 profiles. Their nominal mass is recorded in the build report; it is not the full assembly mass. No complete delivered cost is quoted. Historical Rev J prices are not carried forward as a new total.\n'
(R/'PARTS_LIST.md').write_text(text)
print(len(rows),'mechanical BOM rows')
