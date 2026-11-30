from pathlib import Path
import csv,json
R=Path(__file__).resolve().parent;OLD=R.parent/'rev-j-sendcutsend';rows=[]
for q in csv.DictReader((OLD/'parts_list.csv').open()):
 if q['id'] in ['M01','M02','M03','M08','M09','M10','M11','M12','M13','H01','H02','H05','H12','I04']:
  rows.append(dict(id=q['id'],part=q['part'],sku=q['sku'],quantity=5 if q['id']=='H02' else 2 if q['id']=='I04' else q['quantity_needed'],url=q['url'],status='Retained catalog part; earlier fit notes apply. Spring force still unqualified.' if q['id']=='M13' else 'Retained catalog part; earlier fit notes apply.'))
def add(id,part,sku,qty,url,status):rows.append(dict(id=id,part=part,sku=sku,quantity=qty,url=url,status=status))
for m in json.loads((R/'cut-files/manifest.json').read_text())['parts']:
 add(m['id'],f"Custom flat {m['id']}, {m['thickness_mm']}mm 6061",m['id'],m['quantity'],'https://app.sendcutsend.com/','Prototype profile only; no supplier preflight or price. Do not order yet.')
add('L06','3/8-inch bore face-mount hub','1310-0016-0375',2,'https://www.gobilda.com/1310-series-hyper-hub-3-8-bore/','Manufacturer CAD; internal thread detail suppressed only. Listed $7.99 each on2026-10-14.')
add('L08','3/8-inch x6-inch stainless shaft','634212',1,'https://www.servocity.com/0-375-3-8-x-6-00-stainless-steel-precision-shafting/','Catalog dimensions; listed $5.29 on2026-10-14.')
add('L07','Stock EPDM-lined split pipe clamp','nVent CADDY 454005',3,'https://www.grainger.com/product/NVENT-CADDY-Pipe-Clamp-Swivel-Loop-1RVC2','Two pivot supports and one independent spring anchor. Manufacturer OD range covers tube. Manufacturer page says no longer available; distributor listing $5.06 each observed2026-10-14, quantity/stock unconfirmed. Boss geometry/depth and torsional grip not verified.')
add('L09','Short solid stainless rod-end bolt, 3/8-16 x2 inch eye-center length','2434K556',3,'https://www.mcmaster.com/2434K556/','Two pivot eyes plus one spring eye. Primary catalog dimensions refreshed2026-10-14. Thread insertion10.33mm pivot/13.33mm spring assumes35mm boss radius; check bottoming. 3/8 shaft running fit unqualified.')
add('L10','3/8-16 jam nut, 9/16 inch AF x7/32 thick','94846A031',3,'https://www.mcmaster.com/94846A031/','Locks eye orientation against clamp boss; catalog envelope. Price not refreshed.')
for length,qty in [(10,8),(12,4),(18,2),(20,3),(25,3)]:
 add('L11_'+str(length),f'M4x{length} socket screw',f'2800-0004-{length:04d}',qty,f'https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-{length}mm-length-25-pack/','Catalog family link; counts from modeled joints. Pack availability and final thread engagement need purchase audit.')
add('L12','M4 plain hex nut','90592A090',4,'https://www.mcmaster.com/90592A090/','7mm AF x3.2mm envelope; nut pockets must pass fit test.')
add('L13','M4 nyloc nut','2812-0004-0007',2,'https://www.servocity.com/m4-x-0-7mm-zinc-plated-steel-nylon-insert-locknut-25-pack/','Nominal5.2mm thickness. Simplified nut envelopes in CAD.')
add('L14','M4 fender washer12mm OD','91116A130',10,'https://www.mcmaster.com/91116A130/','Nominal1mm thickness; supplier tolerance affects spring-hook/plate joint stack.')
with (R/'parts_list.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
text='# Rev L mechanical parts list — hybrid prototype\n\nFour custom carriage pieces; all clamps, pivot eyes, hubs, shaft, bearings and drive hardware are catalog parts. **Not an order-ready kit:** clamp stock, detailed boss dimensions/grip, eye running fit, spring and plate joints remain unqualified. Controls and limit stations remain the separate earlier design; this list covers the mechanical drive only.\n\nRemoved from K: all eight clamp laminations, four clamp bolts/nuts, six lamination bolts/nuts, nylon bushings and unresolved shim stack. Replaced with three purchased clamps, three short eyes and three jam nuts.\n\n| Part | Qty | Link / status |\n|---|---:|---|\n'
for q in rows:text+=f"| {q['part']} ({q['sku']}) | {q['quantity']} | [Source]({q['url']}). {q['status']} |\n"
text+='\nFour pieces from three cut profiles. No complete delivered cost is quoted; prices and shipping need a fresh purchasing check. No purchases or supplier uploads made.\n'
(R/'PARTS_LIST.md').write_text(text)
print(len(rows),'mechanical BOM rows')
