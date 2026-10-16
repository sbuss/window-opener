"""Reproducible purchasing ledger for the preserved S2 CAD release.

Prices are public USD observations, not orders or checkout quotations.
Never interpret an unknown value as zero. Original BOM IDs stay traceable.
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict
import json, csv, hashlib, html

R=Path(__file__).resolve().parent
ROOT=R.parents[1]
MODEL=ROOT/'revisions/rev-s2-rear-entry'
EXPECTED='11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41'
assert hashlib.sha256((MODEL/'cad/transom_hybrid_rev_s2.FCStd').read_bytes()).hexdigest()==EXPECTED
base=json.loads((MODEL/'output/bom.json').read_text())
rows={b['id']:dict(id=b['id'],item=b['item'],model_sku=b['sku'],model_quantity=b['quantity'],model_notes=b['notes'],vendor='',sku=b['sku'],url=b['url'],order_quantity=None,order_unit='each',price_per_order_unit_usd=None,line_total_usd=None,price_status='unpriced',availability='Not verified at checkout',stage='mechanical' if (b['id'].startswith(('D','P','F','H')) or b['id'] in ['S'+str(n) for n in range(31,39)]) else 'controls — defer',purchase_note='',evidence='',checked='2026-10-16') for b in base}
def cents(v): return Decimal(str(v)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
def setrow(id,vendor,price,url=None,sku=None,qty=None,unit='each',note='',evidence='Public supplier listing / indexed supplier page',availability='Listed; recheck stock at checkout',status='listed price'):
 r=rows[id];r.update(vendor=vendor,price_per_order_unit_usd=price,url=url or r['url'],sku=sku or r['sku'],order_quantity=qty if qty is not None else r['model_quantity'],order_unit=unit,purchase_note=note,evidence=evidence,availability=availability,price_status=status)
 r['line_total_usd']=float(cents(Decimal(str(price))*Decimal(str(r['order_quantity'])))) if price is not None and r['order_quantity'] is not None else None

# Same exact goBILDA SKUs, purchased in one cart instead of splitting ServoCity/goBILDA.
for id in ['D04','D05','D10','D11','P02','P03','S31','S32']:
 d=json.loads((R/'evidence'/('gobilda_'+id+'.json')).read_text())
 products=[json.loads(s) for s in d['jsonld'] if json.loads(s).get('@type')=='Product']
 p=products[0];offer=p['offers'];pack=4 if id in ['P02','P03','S31','S32'] else 1
 setrow(id,'goBILDA',float(offer['price']),d['url'],qty=1,unit=f'pack of {pack}' if pack>1 else 'each',evidence=f'evidence/gobilda_{id}.json — exact Product SKU/Offer',availability=offer.get('availability','Not verified'))
 rows[id]['purchase_note']=f'Need {rows[id]["model_quantity"]}; order 1 '+(f'pack of {pack}.' if pack>1 else 'item.')
rows['P03']['purchase_note']+=' Correct 4 mm SKU 1521-0008-0040. The HTML page title misleadingly says 2 mm; Product metadata and SKU specify 4 mm.'
setrow('D07','goBILDA',6.99,'https://www.gobilda.com/4002-series-flexible-clamping-shaft-coupler-6mm-round-bore-to-6mm-round-bore/',note='Exact 4002-0006-0006. This current product URL replaces the obsolete ServoCity slug.')
for id,sku in [('D02','am-3156_blk'),('D03','am-4308')]:
 d=json.loads((R/'evidence'/(id+'.json')).read_text());v=next(v for v in d['product']['variants'] if v['sku']==sku)
 setrow(id,'AndyMark',float(v['price']),f'https://andymark.com/products/'+('stealth-and-sushi-wheels' if id=='D02' else 'hd-nubs')+f'?variant={v["id"]}',sku=sku,evidence=f'evidence/{id}.json — exact live variant price',availability='Price verified; inventory not exposed in this metadata',note='Select '+v['title']+'. Order the two AndyMark items together; Nub sale price may change.')
setrow('D01','RobotShop / E-S Motor',15.58,sku='37SG-3530-270K-EN12V / RM-ESMO-04A',note='Sold and fulfilled by E-S Motor. Treat as a separate shipment; do not assume RobotShop free-shipping promotions apply.',availability='Supplier page lists in stock')
setrow('H01','JW Winco',21.65,sku='237-AL-50-50-A-EL',note='Select AL / 50 × 50 mm / A countersunk / EL anodized. Generic selector prices $9.88 or $14.72 are DIFFERENT variants.',evidence='Browser: exact configured part number and $21.65; 72 listed in stock',availability='72 listed in stock')
setrow('H02','Ace Hardware',8.99,'https://www.acehardware.com/departments/hardware/nuts-and-bolts/u-bolts/5006080',note='National N222-422; nuts included. Prefer local pickup if a store serving 94131 has it. Local stock/pickup not confirmed.')
setrow('H08','McMaster-Carr',21.86,qty=1,unit='pack of 5',note='Need one spring; four spares. Do not multiply the pack price by five.',evidence='Browser: 2006N318, $21.86 per pack of 5')
setrow('F35','McMaster-Carr',18.47,'https://www.mcmaster.com/1810A27/','1810A27 / Loctite 222',qty=1,unit='10 mL bottle',note='Reuse existing genuine 222 if owned. Low strength; keep off tire and printed cover.',evidence='Browser: exact 1810A27, 0.34 fl oz bottle, $18.47')
setrow('F01','McMaster-Carr',3.68,'https://www.mcmaster.com/92185A155/','92185A155',qty=1,unit='pack of 10',note='Need four. 316 SS, 6-32 × 1¼ in, head .226 in diameter × .138 in high, minimum threaded length ¾ in. Unthreaded portion stays in wheel clearance holes. Same nominal head/length; replaces zinc pack and avoids a separate ServoCity order.',evidence='Browser: exact part, specifications and $3.68/10')
setrow('H11','Mouser',2.42,'https://www.mouser.com/ProductDetail/RAF-Electronic-Hardware/M0609-5-SS?qs=mCt10qYgA4hJpy3dsHxVag%3D%3D','761-M0609-5-SS',note='20 mm long, 8 mm OD, 5.3 mm ID stainless. Combine with later Mouser items if possible; a separate shipping charge can exceed the part price.',availability='Indexed USD price; live stock/checkout not confirmed')

# Small-quantity metric hardware. These prices are exact variants, NOT family starting prices.
bmmap={'AML5SS':'H10','SF6X16SS':'H03','BSH4X14SS':'F45','BSH4X20SS':'F18','NJAM6SS':'H05','NJAM5SS':'S38','NJAM4SS':'S34','WF4SS':'S33','WF5SS':'S37','WFE5X15SS':'H09','SB3X10SS':'S35','NR4SS':'F30','NR3SS':'S36','BR5X70FSS':'H07'}
for f in (R/'evidence').glob('belmetric_*.json'):
 for v in json.loads(f.read_text()):
  if v['sku'] not in bmmap:continue
  fs=v['fields'];id=bmmap[v['sku']]
  setrow(id,'BelMetric',float(fs['Single Active Price']),v['url'],v['sku'],note='Order individual pieces; select the exact SKU shown. '+('; '.join(f'{k}: {val}' for k,val in fs.items() if k not in ['Single Active Price','SKU Description','SKU Name'])),evidence='evidence/'+f.name+' — exact variant catalog data',availability='SKU/price verified; family-level in-stock indication only')
rows['H03']['purchase_note']+=' DIN 7991 head; do not substitute larger-head ISO 10642 without checking hinge seating. Supplier drawing/receipt must establish flush seating.'
rows['H10']['purchase_note']+=' 8 mm wrench, 4 mm overall height, within modeled ≤6 mm nut envelope. All metal, no nylon insert.'
rows['H07']['purchase_note']+=' Select FULL thread BR5X70FSS, not a partially threaded 70 mm bolt.'
rows['F18']['purchase_note']+=' A2-50 DIN 912 stainless alternative to modeled zinc screw. Same nominal head/length; no increase in load rating claimed.'
rows['F45']['purchase_note']+=' A2-50 DIN 912 stainless alternative. Need two bearing screws and two shell screws.'

# Selected control hardware is priced for planning; this is not a released board BOM.
for id,price,pid in [('E01',7.50,3190),('E02',6.95,4739),('E04',.95,1505),('E09',2,368),('E11',1.95,753),('E14',10.95,1606),('E19',1.55,2137),('E21',1.50,5248),('S02',9.95,904),('S03',5.95,5776)]:
 setrow(id,'Adafruit',price,f'https://www.adafruit.com/product/{pid}',qty=1 if id=='E11' else None,unit='pack of 10' if id=='E11' else ('kit of 4 sets' if id=='E21' else 'each'),evidence=f'evidence/{id}.json — public Product metadata',note='Defer until controller schematic, supporting parts and physical layout are released.')
dk={
 'E03':(4.72,'aratas-formerly-omron-components/SS-01GL2/369849'),
 'E05':(19.40,'mean-well-usa-inc/GST60A12-P1J/7703712'),
 'E06':(7.37,'littelfuse-commercial-vehicle-products/FHAC0001ZXJ/2004062'),
 'E07':(.47,'littelfuse-inc/0287002-U/3996893'),
 'E08':(11.07,'c-k/SWITCH-7101SYZQE/25966'),
 'E10':(.10,'stackpole-electronics-inc/CF14JT1K00/1830350'),
 'E12':(1.00,'panasonic-industry/EEU-FR1E471/2433553'),
 'E13':(52.00,'hammond-manufacturing/1554V2GY/804775'),
 'E35':(15.01,'hammond-manufacturing/1554B2GY/2359980'),
 'E36':(.76,'wago-corporation/221-413/13549610'),
 'E37':(.62,'wago-corporation/221-412/13175703'),
 'S01':(5.25,'seeed-technology-co-ltd/113991054/16652880'),
 'S04':(.59,'diodes-incorporated/1N5819-T/190960'),
 'S05':(.10,'stackpole-electronics-inc/CF14JT10K0/1741265'),
 'S10':(7.35,'analog-devices-inc-maxim-integrated/DS18B20/956983'),
 'S11':(3.57,'analog-devices-inc-maxim-integrated/DS2482S-100/1197435'),
 'S20':(.21,'texas-instruments/SN74LVC2G17DCKR/479736'),
 'S21':(.47,'texas-instruments/SN74LV21APWR/374696'),
 'S22':(.22,'texas-instruments/SN74LVC2G04DCKR/484839'),
 'S23':(2.08,'texas-instruments/TPS3431SDRBR/9597847'),
 'S24':(.60,'texas-instruments/SN74LVC1G74DCUR/2195376'),
 'S25':(1.84,'texas-instruments/TPS3808G33DBVR/666727'),
 'S26':(1.37,'microchip-technology/MCP23008-E-SO/735952'),
}
for id,(p,path) in dk.items():
 setrow(id,'DigiKey',p,'https://www.digikey.com/en/products/detail/'+path,note='Defer controls order. Use DigiKey fulfillment; avoid marketplace split shipments. Order cut tape where offered, never a reel/Digi-Reel.',evidence='Primary DigiKey USD quantity-one / cut-tape table; archived web research')
rows['E10']['purchase_note']+=' Manufacturer is Stackpole, not Yageo as mistakenly named in old notes.'
rows['S05']['purchase_note']+=' Manufacturer is Stackpole.'
rows['S04']['sku']='Diodes Inc. 1N5819-T / 1N5819DICT-ND'
rows['S23'].update(availability='Out of stock; supplier indicated expected receipt 2026-10-26, not a delivery commitment',price_status='priced — unavailable')
rows['E05']['purchase_note']+=' IEC-C13 AC cord sold separately (A01 below). Keep supply in a cool indoor location.'
setrow('E15','Mouser',2.54,'https://www.mouser.com/ProductDetail/LAPP/53111200?qs=tlsG%2FOw5FFh%2FWD8mQCOOPw%3D%3D',note='Order only two; DigiKey listed MOQ100 ($207.64), so do not order that pack. This Mouser offer is NON-STOCKED; resolve delivery before buying.',availability='Non-stocked; indexed factory lead time 12 weeks',status='priced — unavailable')
setrow('E22','Newark',2.79,'https://www.newark.com/lapp-kabel/53119100/locknut-nylon-m12-black/dp/98K9844',sku='LAPP 53119100 / Newark 98K9844',qty=1,unit='pack of 10',note='Need two. $0.279 each, MOQ10; $2.79 cash outlay. Benchmark only: do not create a separate order just for these nuts if Mouser can supply alongside the glands.',availability='Supplier lists UK stock; separate fulfillment charges possible')
setrow('E16','DigiKey',.46860,'https://www.digikey.com/en/products/detail/alpha-wire/3051-SL013/21412315','216-3051SL013-DS-ND / Alpha 3051 SL013',qty=120,unit='foot, continuous cut',note='120 ft =36.576 m total budget for ten marked conductors, a ≤3 m main route, service loop and short local runs. Buy Digi-Spool CUT LENGTH, not the 5000 ft manufacturer spool. Same Alpha3051 construction, slate color; label both ends by wiring.csv. Measure actual route before cutting.',evidence='Primary DigiKey Digi-Spool table: 100+ ft $0.46860/ft')
rows['E16']['stage']='harness — length allowance'
setrow('E23','DigiKey',12.627,'https://www.digikey.com/en/products/detail/alpha-wire/5103C-SL199/5287565','Alpha 5103C SL199',qty=10,unit='foot, continuous cut',note='10 ft TOTAL budget; cut into two field-measured branches, provisionally 5 ft each. At 10 ft tier $12.627/ft. This exact industrial cable is expensive; 100 ft minimum at the other researched vendor costs $429. Do not buy before endpoint locations and cable lengths are known.',evidence='Primary DigiKey continuous-cut USD table',availability='Listed cut-length stock; non-cancelable/non-returnable')
rows['E23']['stage']='harness — length allowance'
setrow('E17','Reuse E16 offcuts',0,qty=0,unit='additional spools',note='No separate 80°C Adafruit black spool. Use marked Alpha3051 offcuts already budgeted in E16. Original 2976 listed out of stock.',status='reuse — no additional order')
setrow('E18','Adafruit',4.95,'https://www.adafruit.com/product/1649',qty=1,unit='assortment',note='Original selection is OUT OF STOCK. Price is a reference, not a current buying recommendation. Use suitably sized heat-rated insulation already owned, or resolve an in-stock equivalent with the final electronics order.',availability='Out of stock',status='priced — unavailable')

setrow('E31','TME',2.55,'https://www.tme.eu/en/details/hg13-s-m16-pa66-bk/conduits-accessories/hellermanntyton/166-21001/',qty=5,note='Need four. Five at $2.55 = $12.75, less than four at $3.40 = $13.60. Conditional USD listing; do not buy until the matching conduit, nuts, seals and US shipping are resolved.',availability='Indexed stock30; US fulfillment/checkout not confirmed',status='conditional listing')
rows['E31']['stage']='harness — sourcing hold'
for id,reason in {
 'E32':'Rapid 49-7420 cut-length listing is DISCONTINUED. Manufacturer package is 50 m. No economical US cut-length offer verified; do not buy a reel by accident.',
 'E33':'Exact 166-50126 SS316 nut is 20 mm AF ×3.5 mm thick, factory pack10. TME lists no stock. No verified US small-quantity USD offer.',
 'E34':'Exact 166-50501 chloroprene seal is 24 OD ×15.5 ID ×1.5 mm, factory pack100. No verified US small-quantity USD offer.',
}.items():
 rows[id].update(vendor='HellermannTyton distributor — quote',price_status='quote / sourcing required',stage='harness — sourcing hold',purchase_note=reason,evidence='Manufacturer dimensions and researched distributor pages; see SOURCING_NOTES.md')
rows['E32']['url']='https://www.hellermanntyton.com/products/non-metallic-conduit-systems/hg-hi13/166-11501'
rows['E34']['url']='https://www.hellermanntyton.com/products/conduit-system-accessories/aws-m16/166-50501'
rows['E20'].update(vendor='Field selection',stage='field fit — hold',price_status='field selection required',purchase_note='Two limit-switch brackets/flags cannot be selected or priced from the available endpoint geometry. Catalog category is a starting point, not a buyable selected bracket.')

for id in ['S01_base','S02_rear_hanger','S03_front_plate','S04_keeper']:
 rows[id].update(vendor='SendCutSend',stage='fabrication — quote',price_status='supplier quote required',url='../../revisions/rev-s2-rear-entry/'+rows[id]['url'],purchase_note='One piece. Upload individual sheet-metal STEP using the S2 upload guide. Laser cutting/bending as specified; not billet CNC. No new quote was obtained or fabricated here.')
for id in ['S05_shell','S06_lid']:
 rows[id].update(vendor='Friend / ASA printing',stage='printing — service quote',price_status='filament shared in A02; labor unquoted',url='../../revisions/rev-s2-rear-entry/'+rows[id]['url'],purchase_note='Print one. A02 is ONE shared spool for both pieces; do not buy twice. Printed cover carries no motor/spring load. Printer capability, support waste, fit and hot-life test remain physical checks.')

def extra(id,item,sku,url,qty,price,vendor,stage,note,unit='each'):
 rows[id]=dict(id=id,item=item,model_sku='Added purchasing accessory',model_quantity=qty,model_notes='',vendor='',sku=sku,url=url,order_quantity=None,order_unit=unit,price_per_order_unit_usd=None,line_total_usd=None,price_status='unpriced',availability='Not checked at checkout',stage=stage,purchase_note='',evidence='',checked='2026-10-16')
 setrow(id,vendor,price,url,sku,qty,unit,note)
extra('A01','Grounded AC power cord, NEMA5-15P to IEC-C13,6ft','GlobTek 3021061M8701(R)','https://www.digikey.com/en/products/detail/globtek-inc/3021061M8701-R/20526317',1,6.34,'DigiKey','controls — defer','Reuse a suitable listed grounded computer cord if owned; otherwise one required. 18AWG,10A125V,60°C: keep with supply outside the hot sunroom. Counted once in listed subtotal.')
extra('A02','White ASA filament,1.75mm,1kg','Polymaker PF01002','https://shop.polymaker.com/products/asa?variant=39574343221305',1,25.99,'Polymaker','printing — material','ONE spool shared by shell/lid. Approx160 g solid CAD material is $4.16 of resin at this price, before supports/waste; $25.99 is the actual whole-spool outlay. Reuse friend’s appropriate ASA if available. Printing labor not included.',unit='1kg spool')
rows['A02'].update(evidence='evidence/asa_variants.json — live white/1kg variant',availability='Live public variant available=true')
extra('A03','Controller completion: support passives, IC adapters/PCB, terminations and mounting','NOT YET RELEASED','../../controls/rev-c/SYSTEM_DESIGN.md',None,None,'Controller engineering','controls — incomplete','Required design work, not an orderable part. Current RevB/RevC files do not deliver a completed schematic/PCB or final supporting-parts BOM. No zero-dollar assumption; do not order S20–S26 as though the ICs alone make the controller.')
rows['A03']['price_status']='not designed / unpriced'

def total(rs):
 values=[Decimal(str(r['line_total_usd'])) for r in rs if r['line_total_usd'] is not None]
 return float(sum(values,Decimal('0'))) if values else None
allrows=list(rows.values());mechanical=[r for r in allrows if r['stage']=='mechanical']
summary=dict(date='2026-10-16',delivery_zip='94131',cad_release='rev-s2-rear-entry',native_sha256=EXPECTED,base_bom_rows=len(base),ledger_rows=len(allrows),mechanical_stock_parts_usd=total(mechanical),listed_lines_subtotal_usd=total(allrows),unknown_price_ids=[r['id'] for r in allrows if r['line_total_usd'] is None],not_a_complete_project_total=True,shipping_tax_tariffs_included=False)
vendors=defaultdict(list)
for r in allrows:vendors[r['vendor']].append(r)
summary['vendor_listed_subtotals_usd']={v:total(rs) for v,rs in vendors.items()}
summary['mechanical_vendor_subtotals_usd']={v:total([r for r in rs if r['stage']=='mechanical']) for v,rs in vendors.items() if any(r['stage']=='mechanical' for r in rs)}
(R/'purchase_ledger.json').write_text(json.dumps(dict(summary=summary,items=allrows),indent=2)+'\n')
with (R/'purchase_ledger.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)

money=lambda n:'Unquoted' if n is None else f'${n:,.2f}'
md=['# Rev S2 buying list — 16 October 2026','',
 '**Delivery ZIP: 94131. Stock mechanical parts: '+money(summary['mechanical_stock_parts_usd'])+' before shipping/tax.** Add four sheet-metal quotes, printing and the separately listed control/harness costs. This is a complete reconciliation of the existing 82-row design BOM, not a claim that the whole system is purchase-ready.',
 '',f'All priced lines total **{money(summary["listed_lines_subtotal_usd"])}**, including deferred controls, cable-length budgets, unavailable items and one whole ASA spool. **That is not an all-in project price**: unpriced rows, controller completion, fabrication, print labor, shipping, tax and possible tariffs are excluded. Unknowns are shown as “Unquoted”, never $0.',
 '', 'The pricing audit found unresolved design/procurement work in the previous package. The exact conduit cut-length listing is discontinued; three matching harness items lack verified small-quantity US offers. The controller is architecture plus software-core work, not a finished board. Those are explicit holds below. The stock mechanical list can be used for price comparison and bench procurement; the mechanism remains physically unproven.',
 '', '## Recommended order grouping','', '|Order / fulfillment source|Stock mechanical subtotal|What to combine|','|---|---:|---|']
descs={'goBILDA':'Both clamps, bearing cartridge, coupler, stock shaft and all four spacer packs. No separate ServoCity order.','AndyMark':'Wheel + exact single-boss 6mm D Nub in the same order.','RobotShop / E-S Motor':'Motor is fulfilled by E-S Motor separately; storefront free-shipping thresholds may not apply.','JW Winco':'One exact AL50×50 hinge; generic selector starting prices are not this hinge.','McMaster-Carr':'Spring pack + 316 wheel screw pack + small Loctite222 bottle.','BelMetric':'All 14 metric fastener SKUs, individually counted. Avoid additional Bolt Depot/Olander orders for pennies of unit savings.','Mouser':'Exact RAF stop sleeve; combine later glands if their delivery is resolved.','Ace Hardware':'U-bolt/nuts; local pickup if available. ZIP-specific store stock was not verified.'}
for v,n in summary['mechanical_vendor_subtotals_usd'].items():md.append(f'|{v}|{money(n)}|{descs[v]}|')
md += ['', 'For electronics, hold one **Adafruit** order and one **DigiKey** order until the schematic/BOM is complete. Recheck authorized-distributor stock for the same Adafruit modules before splitting orders; no lower delivered total is claimed without cart quotes. The Newark locknut pack is a price benchmark, not a recommendation for a stand-alone shipment.',
 '', '## Shipping to 94131','',
 '- [DigiKey published US shipping](https://www.digikey.com/en/help-support/delivery-information/delivery-time-and-cost): USPS Ground Advantage $4.99; UPS/FedEx Ground $8.49. Eligibility, selected warehouse fulfillment and tariffs must be checked in the actual cart; marketplace shipments may be charged separately. These are published service rates, not a prepared-cart quote.',
 '- [goBILDA shipping](https://www.gobilda.com/shipping-information/) uses order size/weight/address for non-flat-rate options. [BelMetric](https://belmetric.com/shipping/) advertises domestic free shipping over $99; this small hardware order is far below it. Do not add unnecessary parts to reach a threshold.',
 '- Other vendors require cart/address quotes. No full address, cart submission or purchase was made. Shipping is **unknown**, not free. Consolidation above reduces duplicated shipments but is not proof of the globally cheapest delivered basket.',
 '', '## Every part, with order quantities and purchase links','', 'Prices are USD, checked 2026-10-16 using public live metadata, configured supplier pages or indexed primary supplier listings. Recheck before payment. A family link requires selecting the exact SKU shown; never use a family starting price. Required quantities in the original CAD BOM and actual order quantities are both retained in the CSV/JSON.','']
for v,rs in vendors.items():
 md += [f'### {v}', '',f'Listed subtotal: **{money(total(rs))}**; only rows with prices included.','', '|ID|Item / exact selected SKU|Order quantity|Price per order unit|Line cost|Stage / availability|','|---|---|---:|---:|---:|---|']
 for r in rs:
  qty='Field/quote' if r['order_quantity'] is None else f'{r["order_quantity"]} {r["order_unit"]}'
  url=r['url'];item=r['item'].replace('|','/')
  md.append(f'|{r["id"]}|[{item}]({url})<br>{r["sku"]}|{qty}|'+(f'${r["price_per_order_unit_usd"]:.5f}'.rstrip('0').rstrip('.') if r['price_per_order_unit_usd'] is not None else 'Unquoted')+f'|{money(r["line_total_usd"])}|{r["stage"]}; {r["price_status"]}|')
 md += ['']
 for r in rs:md.append(f'- **{r["id"]}:** {r["purchase_note"]} Availability: {r["availability"]}.')
 md += ['']
md += ['## Fabrication and printing','',
 '[S2 SendCutSend upload guide](../../revisions/rev-s2-rear-entry/sendcutsend/UPLOAD_GUIDE.md): order one each S01 base (.187in5052, four bends), S02 rear hanger (.125in304, one93° bend), S03 and S04 front jaws (.125in6061, flat). Quote all four together; this is the replacement for the $760 machined housing. The old CNC quote is not the price of these sheet parts. Supplier bend/preflight approval remains required.',
 '', '[S2 printing instructions](../../revisions/rev-s2-rear-entry/PRINTING.md): one shell and one lid. One shared white ASA spool is priced above; check with the friend before buying filament. The cover is protective, with structural loads on metal. A valid STL/material heat-deflection number does not establish real 150°F hot-life performance.',
 '', '## Google Home and ownership','',
 'Reuse the Home Assistant kit already owned. Google voice control and scheduled/temperature commands remain the intended architecture. The optional [Nabu Casa service](https://www.nabucasa.com/pricing/) is $6.50/month or $65/year in the USA, before local tax; the subscription is excluded from hardware totals. It is convenient for Google integration, not a required mechanical part. Do not purchase another HA hub.',
 '', '## Release and verification','',
 f'Preserved model: `rev-s2-rear-entry`, native SHA256 `{EXPECTED}`. No geometry, native FreeCAD files, sheet exports or printing meshes changed. This document adds exact shopping selections and records procurement/engineering holds; it does not supersede the S2 physical acceptance checks. Fastener alternatives are identified explicitly; no strength upgrade or physical-fit certification is inferred.',
 '', 'The ledger checker verifies every original ID appears exactly once, decimal money/pack arithmetic, local file links, source presence, nonzero required purchases, outstanding-cost visibility and unchanged native model. See [SOURCING_NOTES.md](SOURCING_NOTES.md) for the remaining purchase blockers.']
(R/'BUYING_LIST.md').write_text('\n'.join(md)+'\n')

# A self-contained, searchable browser copy; no remote fonts/scripts or tracking.
safe=lambda x:html.escape(str(x))
cards=[]
for v,rs in vendors.items():
 trs=[]
 for r in rs:
  q='Quote / field fit' if r['order_quantity'] is None else f'{r["order_quantity"]} {r["order_unit"]}'
  trs.append(f'<tr data-search="{safe(v+" "+r["id"]+" "+r["item"]+" "+r["sku"]+" "+r["stage"])}"><td>{safe(r["id"])}</td><td><a href="{safe(r["url"])}">{safe(r["item"])}</a><br><code>{safe(r["sku"])}</code><details><summary>Selection notes</summary><p>{safe(r["purchase_note"])}</p><p>{safe(r["availability"])}</p></details></td><td>{safe(q)}</td><td>{money(r["line_total_usd"])}</td><td>{safe(r["stage"])}<br><small>{safe(r["price_status"])}</small></td></tr>')
 cards.append(f'<section><h2>{safe(v)} <span>{money(total(rs))}</span></h2><table><thead><tr><th>ID</th><th>Exact part / buy link</th><th>Order</th><th>Line cost</th><th>Status</th></tr></thead><tbody>{"".join(trs)}</tbody></table></section>')
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>S2 purchasing list — 94131</title><style>body{margin:0;background:#f6f5f0;color:#20363f;font:16px/1.5 system-ui,sans-serif}main{max-width:1180px;margin:auto;padding:36px 24px}h1{font-size:34px;margin-bottom:8px}h2{font-size:21px}h2 span{float:right;font-variant-numeric:tabular-nums}.summary{display:flex;gap:18px;flex-wrap:wrap}.summary article{padding:18px;background:white;border:1px solid #d5dddb;flex:1;min-width:220px}.value{font-size:32px;font-weight:700}.hold{border-left:5px solid #b4751e;background:#fff4dd;padding:16px;margin:20px 0}section{margin:28px 0;padding:18px;background:white;border:1px solid #d5dddb}table{width:100%;border-collapse:collapse}td,th{text-align:left;vertical-align:top;padding:12px 8px;border-bottom:1px solid #dce2e0}td:nth-child(2){width:43%}a{color:#006b72}code,small{font-size:12px}details{font-size:13px;margin-top:8px}input{padding:12px;width:min(95%,600px);font:inherit}footer{font-size:13px} @media(max-width:700px){main{padding:18px 10px}section{overflow-x:auto}table{min-width:720px}}@media print{input{display:none}section{break-inside:avoid}}</style><main>'''
page+=f'<p>REV S2 · CHECKED 16 OCT 2026 · DELIVERY 94131</p><h1>Transom opener buying list</h1><p>Exact SKUs, real pack quantities and vendor grouping. <a href="BUYING_LIST.md">Full notes</a> · <a href="purchase_ledger.csv">Download CSV</a> · <a href="SOURCING_NOTES.md">Sourcing holds</a></p><div class="summary"><article>Stock mechanical hardware<div class="value">{money(summary["mechanical_stock_parts_usd"])}</div>Before shipping/tax and fabricated parts</article><article>All priced lines, including deferred items<div class="value">{money(summary["listed_lines_subtotal_usd"])}</div>Includes cable budgets and one ASA spool; incomplete project total</article></div>'
page+='<div class="hold"><strong>Purchase holds:</strong> Four sheet-metal quotes, printing labor, final endpoint brackets and controller completion are unpriced. The selected conduit cut-length listing is discontinued; matching small-quantity conduit/nuts/seals remain unsourced in the US. Electronics are priced selections, not a finished board BOM. Shipping, tax and possible tariffs are excluded; unknown costs are never $0.</div><p>Combine goBILDA drivetrain/spacers; AndyMark wheel/Nub; McMaster spring/screws/threadlocker; BelMetric metric hardware. E-S Motor fulfills its motor shipment separately. Defer electronics until the circuit is released.</p><label for="search">Find a part, SKU, vendor or stage</label><br><input id="search" type="search" placeholder="e.g. spring, mechanical, M5, DigiKey">'
page+=''.join(cards)+f'<footer>Preserved CAD SHA256: {EXPECTED}. Local purchasing document only; no orders, supplier uploads or checkout quotes were made. See the full notes for published shipping rates, evidence and physical acceptance limits.</footer></main><script>document.querySelector("#search").addEventListener("input",e=>{{let q=e.target.value.toLowerCase();document.querySelectorAll("tr[data-search]").forEach(r=>r.hidden=!r.dataset.search.toLowerCase().includes(q));document.querySelectorAll("section").forEach(s=>s.hidden=![...s.querySelectorAll("tr[data-search]")].some(r=>!r.hidden));}});</script></html>'
(R/'buying_list.html').write_text(page)
print(json.dumps(summary,indent=2))
