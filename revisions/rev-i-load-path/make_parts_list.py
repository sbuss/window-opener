"""Current mechanical bill of materials. Keep incomplete prices/ratings explicit."""
from pathlib import Path
import csv,json,math,hashlib
ROOT=Path(__file__).resolve().parent;PROJECT=ROOT.parents[1]
old={r['id']:r for r in csv.DictReader((PROJECT/'revisions/rev-g-catalog/parts_list.csv').open())}
rows=[]
def retain(id,qty=None,note=None):
 r=old[id].copy()
 if qty is not None:r['quantity_needed']=qty
 if note is not None:r['fit_note']=note
 r['packs_to_buy']=math.ceil(int(r['quantity_needed'])/int(r['quantity_per_pack']))
 r['line_total_usd']=round(float(r['price_per_pack_usd'])*r['packs_to_buy'],2)
 rows.append(r)
for id in ('M01','M02','M03','M05'):retain(id)
retain('M08',1,'ONE gearbox clamp on two 10 mm stock spacers. Separate bearings support tire load. Clamp grip and foot screw seating need a physical check.')
for id in ('M09','M10','M11','M12'):retain(id)
retain('M13',1,'TRIAL PLACEHOLDER: 65.39–76.79 mm span. 78.45 N published maximum; doubled-pull/friction-0.4 screen needs about 93 N. Not qualified or approved to order as final spring.')
retain('H01',2,'Two motor-clamp risers; one pack of four leaves two spare.')
retain('H02',5,'Four bearing risers + one moving spring-anchor spacer; two packs of four.')
retain('H05')
retain('H07',6,'Four bearing feet + two upper pivot-mount feet. 12 mm stock screws; no cutting.')
retain('H08',11,'Seven in drive: four block/channel, two lower pivot-mount, one spring anchor. Four more reserved for retained separate limit stations.')
retain('H09',2,'Two motor-clamp foot screws: 2.5 mm channel +10 mm spacer +5.5 mm engagement.')
retain('H10',10,'Six in drive: four block nuts + two moving spring-eye washers. Four more for limit stations.')
retain('H11',10,'Six in drive: four block nuts + two spring anchors. Four more for limit stations.')
retain('H12')
def new(id,part,sku,qty,pack,price,url,note):
 rows.append(dict(id=id,group='Drive',part=part,sku=sku,quantity_needed=qty,quantity_per_pack=pack,
   packs_to_buy=math.ceil(qty/pack),price_per_pack_usd='' if price is None else price,
   line_total_usd='' if price is None else round(math.ceil(qty/pack)*price,2),url=url,
   fit_note=note,price_basis='Catalog checked 2026-09-13; unpriced means price unavailable, not zero'))
new('I01','40 x 40 x 6 mm flat mounting block','1222-0001-0001',2,1,6.99,
 'https://www.servocity.com/1222-series-flat-pattern-mount-1-1/',
 'Original supplier STEP. Existing lower holes attach to channel; middle-column holes carry shaft clamp. No drilling. Replaces both 2.5 mm plates.')
new('I02','3/8-inch clamping pivot mount','1400-0032-0375',2,1,7.99,
 'https://www.servocity.com/1400-series-1-side-2-post-clamping-mount-3-8-bore/',
 'Original vendor STEP; 24 mm foot-to-axis and 32 mm M4 mounting pitch. Both grip common shaft.')
new('I03','3/8-inch round shaft, 4 inches long','634208',1,1,4.19,
 'https://www.servocity.com/0-375-3-8-x-4-00-stainless-steel-precision-shafting/',
 '101.6 mm stock length, uncut. Front eye retained axially; rear eye floats. Running fit in rod-end bores unverified.')
new('I04','3/8-inch shaft clamping collar','2910-0001-0375',1,1,4.99,
 'https://www.servocity.com/aluminum-clamping-collar-3-8-bore/',
 'ONE front retaining collar; original supplier STEP includes screw. Two shaft clamps already grip shaft. Set collar clearance after checking free pivot motion.')
new('I05','Split pipe clamp with 3/8-inch mounting nut','nVent CADDY 454005',3,1,4.40,
 'https://www.suppliesdepot.com/product/caddy-454005-1-inch-cts-split-ring-21',
 'Published 1.024–1.102 inch diameter range includes 27.375 mm housing. Body/boss/thread depth and torsional grip UNVERIFIED. $4.40 each is an indexed seller quote; page refresh and quantity-three stock were not confirmed. See alternate seller below.')
new('I06','3/8-16 rod-end bolt, 3-inch eye-center length','McMaster 6066K14',2,1,None,
 'https://www.mcmaster.com/6066K14/',
 'Catalog envelope: 3/8-inch bore, 11.1125 mm eye thickness, 38.1 mm male thread length. About 9.92 mm modeled insertion into assumed clamp boss; female depth and running clearance pending.')
new('I07','3/8-16 rod-end bolt, 2-inch eye-center length','McMaster 2434K556',1,1,None,
 'https://www.mcmaster.com/2434K556/',
 'Fixed spring anchor. Catalog envelope; modeled insertion 13.33 mm into assumed boss. Actual male/female thread engagement and capture need checking.')
new('I08','3/8-16 jam nut, 9/16 inch AF x 7/32 inch thick','McMaster 94846A031',3,100,None,
 'https://www.mcmaster.com/94846A031/',
 'Stock zinc-plated steel catalog envelope. Locks each threaded eye against boss without reducing modeled insertion. Local small packs may be cheaper; match thread and dimensions. Price not retrieved.')
new('I09','M4 socket-head screw, 25 mm','2800-0004-0025',1,25,4.19,
 'https://www.servocity.com/2800-series-zinc-plated-steel-socket-head-screw-m4-x-0-7mm-25mm-length-25-pack/',
 'Fixed spring-anchor pin. Catalog M4 x25, not a precision shoulder pivot. Captured with washers and M4 locknut; physical capture remains provisional.')
new('I10','M4 large washer, 4.3 mm ID x12 mm OD','McMaster 91116A130',3,100,None,
 'https://www.mcmaster.com/91116A130/',
 'Catalog thickness 0.9–1.1 mm, nominal1 mm modeled. Replaces unspecified16 mm OD envelopes. Need three; no custom washers. Spring eye must move freely in the retained stack.')

# Purchase-link corrections belong to this revision; preserve the Rev G release.
by_id={r['id']:r for r in rows}
by_id['M03']['url']='https://andymark.com/products/hd-nubs?variant=44493442973868'
by_id['M03']['fit_note']+=' Select 6 mm D / Single Boss, am-4308; the link targets that archived supplier variant.'
by_id['H12']['url']='https://www.servocity.com/6-32-x-1-25-1-1-4-zinc-plated-socket-head-machine-screw/'
by_id['H12']['price_basis']='Exact SKU 632128 listing checked 2026-09-13: $4.79 per 25 pack'
by_id['I05']['price_basis']='Indexed Supplies Depot listing retrieved 2026-09-13, crawler age six months; $4.40 each. Live price and quantity-three availability unconfirmed.'

with (ROOT/'parts_list.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(old['M01']));w.writeheader();w.writerows(rows)
subtotal=round(sum(float(r['line_total_usd']) for r in rows if r['line_total_usd']!=''),2)
lines=['# Rev I — stock mechanical parts audit','',
 '**No custom metal fabrication is specified. This is a conditional parts list, not a complete order-ready assembly.** Purchased stock sizes replace every new profile, shaft, spacer, nut and washer. Housing clamps/eyes still need actual interface and grip confirmation, and the trial spring does not satisfy all analyzed load cases.','',
 f'**Listed mechanical subtotal: ${subtotal:.2f}**, including full packs for priced lines and a provisional $13.20 for three clamps. Four McMaster lines (rod ends, jam nuts and large washers) remain unpriced. This is not a complete build total. Prices retained from Rev G are dated Sep 12; link corrections were checked Sep 13. The clamp quote is from an indexed listing that could not be refreshed. No freight, tax or lowest-delivered-price claim.','',
 '**Purchase-link coverage: 29 of 29 mechanical rows have a product or exact-part link, an SKU, and order quantities.** McMaster direct-part pages could not be retrieved for price/stock verification. The spring is still a trial item, and electrical consumables/enclosure, final endpoint attachments and the guard/catch are not a fully itemized shopping list. Links do not mean the complete mechanism is qualified to buy/build.','',
 'Relative to Rev H, the two thicker blocks add $9.40, the longer shaft adds $0.60, deleting one motor clamp saves $8.99 and deleting one collar saves $4.99: **$3.98 less for those major components**. Spare-pack effects and the now-explicit jam nuts are separate. Most frame/drive items share one ServoCity shipment; wheel/Nub share AndyMark. Avoid paying for 100-piece McMaster packs if matching small-pack nuts/washers are available locally.','',
 '| Item / link | Needed / pack | Buy packs | SKU | Pack cost | Fit / purchasing status |','|---|---|---:|---|---:|---|']
for r in rows:
 price='Unpriced' if r['price_per_pack_usd']=='' else f"${float(r['price_per_pack_usd']):.2f}"
 lines.append(f"| {r['id']} · [{r['part']}]({r['url']}) | {r['quantity_needed']} / {r['quantity_per_pack']} | {r['packs_to_buy']} | {r['sku']} | {price} | {r['fit_note']} |")
lines+=['','## Assembly interfaces','',
'- Shaft-clamp stations are z = −104 and −40 mm; fixed hinge-eye centers are −93.84375 and −29.84375 mm. Spring clamp center is −62 mm. These are layout coordinates, not drill locations.',
'- Four M4×16 screws attach the thick blocks through existing channel holes; washers and locknuts are included. Two M4×12 upper and two M4×16 lower screws attach the hinge shaft clamps. Lower screws also pass through the channel wall. Actual thread bottoming remains an assembly check.',
'- Motor and wheel retain the matched 6 mm shaft/coupling/Nub interfaces and two bearing posts. Tire width is 25.4 mm; pulley width22.225 mm. This tire spans the lips, not the rope groove.',
'- The nVent housing rings are stock pipe hangers used here as **unqualified mounting candidates**. Their nominal diameter range does not establish weld/boss strength, torsional grip or fit around the existing trunnions.',
'- The fixed spring anchor uses a stock bolt and large washers through the larger rod-end eye. It is not a precision pin/bearing connection. The modeled capture, washer thickness tolerance, hook orientation and nut setting need a physical assembly check. Do not machine a bushing or reshape an eye to rescue a mismatch.',
'- No new custom metal parts appear in the delivered model. Existing window structure is contextual geometry, not a fabrication list. No STL/custom printed metal substitute is needed.','',
'## Retained controls and endpoint hardware','',
'Use the preserved [Rev G control and endpoint list](../rev-g-catalog/PARTS_LIST.md#endpoint-hardware--957) and [control specification](../../controls/CONTROL_SPEC.md). Four additional M4×16 screws, washers and nuts are reserved in this list for those two separate stations. Their actual window mounting locations and strike points remain unmeasured. Firmware/current-trip calibration, release stop/catch and a suitable stock guard are not complete; do not treat this mechanical study as authorization for unattended temperature-controlled operation.','',
'## Catalog evidence','',
'New block, [stock shaft](https://www.servocity.com/0-375-3-8-x-4-00-stainless-steel-precision-shafting/), [jam nut dimensions](https://www.mcmaster.com/products/jam-nuts/thread-size~3-8-16/), and [washer dimensions](https://www.mcmaster.com/products/fender-washers/) were checked against supplier listings. The category links remain dimensional references; the table now uses exact McMaster part URLs. Original supplier CAD is preserved with hashes in [the provenance record](research/stock_audit.json). Supplier CAD is reused from earlier preserved revisions rather than duplicated.','',
'For clamp 454005, [Supplies Depot](https://www.suppliesdepot.com/product/caddy-454005-1-inch-cts-split-ring-21) lists $4.40 each in the retrieved search index, with low-inventory wording; live page refresh failed. [Voomi Supply](https://voomisupply.com/products/nvent-caddy-454005-superfix-454-standard-duty-1-each) is an alternate purchase page displaying $14.99 each and in-stock wording in retrieved content. [Platt](https://www.platt.com/p/0845498/nvent-caddy/superfix-3-4ip-1ct/782856590477/cdy454005) previously showed $6.01 and zero stock. None establishes current quantity-three availability or delivered cost. Keep [nVent’s manufacturer specification](https://www.nvent.com/en-us/caddy/products/efs454005) as the technical reference. Link-review scope and unresolved items are recorded in [purchase-link audit](research/purchase_link_audit.json).','']
(ROOT/'PARTS_LIST.md').write_text('\n'.join(lines))

m=json.loads((ROOT/'output/model_data.json').read_text())
newparts=[q for q in m['parts'] if q['group'] in ('adapter','follower','spring')]
assert all(q['sku'] for q in newparts)
assert len([q for q in newparts if q['name'].startswith('Motor_clamp_')])==1
assert len([q for q in newparts if q['name'].startswith('Hinge_support_plate_')])==2
assert len([q for q in newparts if q['name'].startswith('Eye_jam_nut_')])==3
assert len([q for q in newparts if q['name'].startswith('Pivot_retaining_collar_')])==1
archives=[]
for folder in [PROJECT/'revisions/rev-g-catalog/cad/vendor',PROJECT/'revisions/rev-h-clamp/cad/vendor',ROOT/'cad/vendor']:
 for f in sorted(folder.glob('*')):
  if f.suffix.lower() not in ('.step','.stp'):continue
  archives.append(dict(path=str(f.relative_to(PROJECT)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),
   status='Evaluated, not used' if f.name in ('1202-0001-0003.STEP','1113-0001-0048.STEP') else 'Supplier archive; selected geometry is mapped by generator'))
audit=dict(date='2026-09-13',priced_subset_usd=subtotal,all_new_modeled_components_have_stock_identifiers=True,
 custom_metal_profiles=0,cut_shafts=0,new_drilled_holes=0,catalog_fit_complete=False,load_rating_established=False,
 geometry_sources=archives,components=[dict(name=q['name'],sku=q['sku'],note=q['note']) for q in newparts],
 notes=['Stock identifiers do not establish assembly fit or load capacity.','Small hardware is nominal catalog envelope, not supplier STEP.','Motor/housing/rod eyes are dimensioned envelopes. No per-component mass or strength rating claimed.'])
(ROOT/'research/stock_audit.json').write_text(json.dumps(audit,indent=2)+'\n')
print(f'Wrote {len(rows)} mechanical BOM lines; priced subset ${subtotal:.2f}.')
