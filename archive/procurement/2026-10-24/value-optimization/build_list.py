"""Reproducible VE2 functional substitutions from frozen VE1 ledger; no CAD regeneration."""
from pathlib import Path
from decimal import Decimal
import copy,csv,hashlib,html,json,shutil,zipfile
R=Path(__file__).resolve().parent;Q=R.parent;ROOT=R.parents[2];MODEL=ROOT/'revisions/rev-t9-value-drive';CONTROL=ROOT/'controls/manual-m3'
base=json.loads((R/'baseline_ledger.json').read_text());rows=copy.deepcopy(base['items']);by={r['id']:r for r in rows}
def change(i,**kw):by[i].update(kw,checked='2026-10-24 supplier page/cart')
change('D01',vendor='Pololu',sku='4742',item='30:1 helical-pinion37D12V gearmotor,330RPM no-load',unit_price=38.95,line_total=38.95,url='https://www.pololu.com/product/4742',note='User accepted30–35s goal.16mm exposed6mm D shaft,7mm eccentric output;stock37mm clamp and10mm risers,M4x20 floor screws. Estimated.747Nm breakaway at3.09A,1L running reference1.16A. No published ambient rating;M3 current/hot-soak commissioning applies. Not interchangeable with old14RPM or437RPM motor without these mount/control changes.')
change('D10',need=1,buy=1,line_total=8.99,item='Stock32mm bearing-cartridge clamp',note='One retained32mm clamp carries independent axle cartridge on two3mm spacers andM4x12 screws. The motor uses a separate37mm clamp;do not ordertwo32mm clamps.')
motor=copy.deepcopy(by['D10']);motor.update(id='D10_MOTOR',sku='1400-0032-0037',item='Stock37mm motor clamp',url='https://www.servocity.com/1400-series-1-side-2-post-clamping-mount-37mm-bore/',note='One37mm clamp for36.8mm nominal Pololu gearbox.24mm foot-to-body-axis plus10mm risers minus7mm eccentricity gives27mm output height.32mm foot pitch;clamp screws supplied.')
rows.append(motor)
spacer=copy.deepcopy(by['S32']);spacer.update(id='S37',sku='1502-0006-0100',item='Motor10mm metal spacers,4mmID/6mmOD',need=2,buy=1,unit_price=2.29,line_total=2.29,url='https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-10mm-length-4-pack/',note='One4-pack supplies two10mm motor risers,two spares. Do not substitute plastic spacers. Same32mm baseholepair;M4x20 screws with5.2507mm nominal threaded engagement.')
rows.append(spacer)
change('S32',need=2,note='One4-pack supplies two3mm axle-cartridge risers,two spares. Motor risers are10mm,listed separately.')
change('T2_M4_CS12',need=4,buy=4,line_total=.56,note='Two axle-floor screws andtwo top-cover screws. Nominal4.2507mm engagement in axle clamp and4.5mm in cover returns.')
change('T2_M4_CS20',need=8,buy=8,line_total=1.44,note='Two motor-floor screws,two front-jaw screws andfour stock-hinge screws. Motor nominal5.2507mm thread engagement plus.5mm checked tip reserve;M4 sizes remain standardized.')
change('F35',sku='91458A130 / Loctite222MS',item='Removable low-strength threadlocker,small single-usecapsules',need=2,buy=2,unit='0.02fl.oz capsule',unit_price=3.41,line_total=6.82,url='https://www.mcmaster.com/91458A130/',note='Two~0.59mL capsules:assembly plusrework reserve. Lowstrengthsmallmetalfasteners;not medium/highstrength substitute. Clean/degrease,applysmallamount andallowfullcure. Stainless/aluminum cure can be slower;followHenkel instructions and verify curedjoint. Keep off plastic/tire;do not use bearing adhesive.')
change('DRV1',sku='4035',item='DRV8874 current-limited brushed motor-driver carrier',unit_price=11.94,line_total=11.94,url='https://www.pololu.com/product/4035',note='Orderwith4742motor fromPololu. Hard-groundPMODE,SLEEP5V,VREF/CS factorynetwork (~4.4Alimit),noM2 external18k. RetainPH/EN diodeOR so releasebrakes.2.1Aroom/open-aircontinuous;brief3.1Astart only. Solderpowerdirectlytopads,strain-relief;no powerthroughproto buses. SeeM3.')
change('PS1',sku='GST60A12-P1J',item='12V5A60W grounded external desktop supply',unit_price=19.40,line_total=19.40,url='https://www.digikey.com/en/products/detail/mean-well-usa-inc/GST60A12-P1J/7703712',note='LiveDigiKey19.40plus7.48estimatedtariff. Center-positive5.5x2.1mmP1J plug;groundedC14inletusesretainedC13cord. Onlyfornewlower-currentmotor/4035bundle. Keepventilatedatshadedwall,below40Cforfulloutputstartupallowance;not insidehothead.')
change('J1',sku='721A',item='5A2.1mm panel-mount DC jack',unit_price=5.06,line_total=5.06,url='https://www.digikey.com/en/products/detail/switchcraft-inc/721A/8571716',note='Switchcraft721A,5A24Vmanufacturer rating,8mm panel hole,nut/washerincluded. Center+12V,sleeve0V,switchedsleeveunused. Identify terminals bydiagram/continuity. OrdinaryP1J plug isfrictionretained;noold4pinDINpinout. NoM3jackmountsneeded.')
change('BOX1',sku='1591DBK',item='150x80x50mm flame-retardantABS wall controlbox',unit_price=13.35,line_total=13.35,url='https://www.digikey.com/en/products/detail/hammond-manufacturing/1591DBK/130910',note='StockHammondUL94V0box,suppliedlidscrews/brassinserts. Shadedindoorwallonly;fielddrill8mmjack,6.35mmtoggle,16.5mmconduit andboard/wallfixingsafterdry-fit. Layoutreserves130x60x40mmcentralvolume;noIPclaimafterdrilling.3.52morethanCboxbutbetterwiring/serviceclearance.')
change('F1+spare',sku='0287005.U',item='5A32V ATO/ATC fuse,one plus spare',unit_price=.47,line_total=.94,url='https://www.digikey.com/en/products/detail/littelfuse-inc/0287005-U/3996899',note='Two5Afuses,onefittedonespare. Replaces10AinM2 for5Asupply/connector. Wireprotection,not reliablejamshutdown;sourcecanhiccupwithfuseintact. Retain16AWGroute.')
change('FH1',note='Existingcovered16AWGinlineATOholder;fit5A0287005.Ufuse nearpositiveinput. Its20Aholderratingdoesnotchangeproject5Asource/connectorlimit.')
change('CB1',note='470uF35V105ClowESR acrossVIN/GND at4035within20mm;stripeground. No inherited2991onboard150uF claim.35Vadequatefor12Vbus andselectedTVS.')
change('W16',note=by['W16']['note'].replace('Retain the 10 A fuse','Use the M3 5 A fuse'))
for i,qty in [('L_M3_20',6),('L_M3_NUT',8)]:
 if i not in by:continue
 change(i,need=qty,buy=qty,line_total=round(by[i]['unit_price']*qty,2),note='M3 electrical hardware:four limit-switch screws,two PCB screws;two extra nuts provideboard standoff. Jacknowusesitsownpanelnut. Keep ordinaryheads forplasticlimits;fieldcheckstacksbeforetrimming.')
change('L_M3_WASHER',note='EightM3flatwashers:fourforlimits,fourforPCBmountingpair. Jackhasitsownsuppliedwasher. Keep copperclearofPCBmounts.')
rows=[r for r in rows if r['id']!='R4']
order=['ServoCity','AndyMark','McMaster-Carr','BelMetric','DigiKey','Pololu','JW Winco'];rows.sort(key=lambda r:(order.index(r['vendor']),r['category'],r['id']))
money=lambda a:float(sum(Decimal(str(v)) for v in a).quantize(Decimal('.01')))
subtotal=money(r['line_total'] for r in rows)
shipping={'ServoCity':8.91,'AndyMark':9.52,'BelMetric':9.20,'DigiKey':8.49,'Pololu':7.45,'JW Winco':16.90}
known=money(shipping.values());tariff=22.64;comparable=money([subtotal,known,tariff])
baskets=[dict(vendor=v,subtotal_usd=money(r['line_total'] for r in rows if r['vendor']==v),lines=sum(r['vendor']==v for r in rows),shipping_usd=shipping.get(v),shipping_status='Unconfirmed at user request' if v=='McMaster-Carr' else 'Live 94131 residential USPS Ground Advantage quote' if v in ('Pololu','ServoCity') else 'Current cart rate;18-lineall-incheckoutnotreverified' if v=='DigiKey' else 'Prior confirmed94131rate;unchangedbasket' if v in ('AndyMark','JW Winco') else 'Previous94131rate retained as comparison allowance;revisedbasketneedsrateconfirmation') for v in order]
native=hashlib.sha256((MODEL/'cad/transom_hybrid_rev_t9.FCStd').read_bytes()).hexdigest()
report=dict(revision='T9 + manualM3 / procurementVE2',date='2026-10-24',delivery_zip='94131',stock_subtotal_usd=subtotal,known_shipping_usd=known,shipping_allowances_include_unrequoted_baskets=True,tariff_estimate_usd=tariff,quoted_subtotal_before_tax_and_mcmaster_shipping_usd=comparable,previous_comparable_subtotal_usd=521.77,comparable_reduction_usd=round(521.77-comparable,2),final_delivered_total_usd=None,fulfillment_groups=7,items=rows,baskets=baskets,orders_placed=False,native_sha256=native,purchase_release='Digital fit/calculation/logic checks;physicalhot-duty/traction/endpointcommissioningandsupplierpreflightremain',mcmaster_shipping='Intentionally unconfirmed;do not inventdeliveredtotal',shipping_note='Pololu and ServoCity requoted; DigiKey cart current rate; BelMetric prior rate retained as an allowance. Tax/custommetal/printingnotincluded.')
(Q/'purchase_ledger.json').write_text(json.dumps(report,indent=2)+'\n');(R/'selected_set.json').write_text(json.dumps(report,indent=2)+'\n')
fields=['id','category','vendor','sku','item','need','buy','unit','unit_price','line_total','url','note','checked','required_length_ft']
with (Q/'purchase_ledger.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
oldcontrol=json.loads((R/'baseline_m2_bom.json').read_text());ids={i['id'] for i in oldcontrol['items']}-{'R4'};m3=[]
for r in rows:
 if r['id'] not in ids:continue
 d=dict(id=r['id'],part=r['item'],sku=r['sku'],quantity=r['buy'],unit=r['unit'],unit_price=r['unit_price'],url=r['url'],note=r['note'],vendor=r['vendor'],checked=r['checked']);m3.append(d)
(CONTROL/'bom.json').write_text(json.dumps(dict(revision='M3/T9/VE2',items=m3,stock_electrical_subtotal_usd=money(i['quantity']*i['unit_price'] for i in m3)),indent=2)+'\n')
# Store exact distributor order keys independently of readable SKUs.
dk={'J1':'SC3508-ND','BOX1':'HM117-ND','PS1':'1866-2149-ND','F1+spare':'0287005.U-ND','HS1':'Q2F5-KIT-ND','HS2':'Q2F7-KIT-ND','TVS1':'1.5KE18CA-E3/54GICT-ND'}
oldkeys={i['id']:i.get('dk_part',i['sku']) for i in oldcontrol['items']}
with (Q/'digikey_import.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Part Number','Quantity','Customer Reference'])
 for r in rows:
  if r['vendor']=='DigiKey':w.writerow([dk.get(r['id'],oldkeys.get(r['id'],r['sku'])),r['buy'],r['id']])
 w.writerow(['2419-237-AL-30-30-A-EL-ND',1,'H01'])
mechanical=[]
oldmech={r['id']:r for r in json.loads((ROOT/'revisions/rev-t8-compact-drive/output/bom.json').read_text())}
for r in rows:
 if r['category']!='mechanism':continue
 d=copy.deepcopy(oldmech.get(r['id'],next(iter(oldmech.values()))));d.update(id=r['id'],vendor=r['vendor'],sku=r['sku'],item=r['item'],description=r['item'],quantity=r['need'],order_quantity=r['buy'],order_unit=r['unit'],unit=r['unit'],unit_price_usd=r['unit_price'],line_total_usd=r['line_total'],url=r['url'],note=r['note'],checked=r['checked'],evidence='Current VE2 supplier page/cart; see procurement/2026-10-24/value-optimization');mechanical.append(d)
(MODEL/'output/bom.json').write_text(json.dumps(mechanical,indent=2)+'\n')
with (MODEL/'output/bom.csv').open('w',newline='') as f:
 fields2=list(dict.fromkeys(k for r in mechanical for k in r));w=csv.DictWriter(f,fieldnames=fields2);w.writeheader();w.writerows(mechanical)
notes=[
'T9 uses Pololu4742motor and4035driver together. Do not put the cheap4035driver on the old437RPM motor;do not retain the old18kVREFresistor. M3 uses12V5Asupply,721Ajack and5Afuse.',
'One32mmclamp remains on the axle cartridge;the motor uses37mmclamp,two10mmmetalspacers andM4x20screws. Newnative/STEP/reviewgeometry includes eccentricshaft andterminals. The frontbase shelf needs the newR8free-cornerrelief;replaceS01basefilein anyexistingSendCutSendcart. Other metal/ASAgeometry is unchanged.',
'Current custommetal:base5052-H32at0.187in,twofront6061-T6platesat0.125in,rear304stainlesshangerat0.125in. Do notforceallpartstothesamestock;priorjoint/hingeloadpathsretained. Thefilesalreadyincludeholes;configurecurrentcountersinks,tapsandbendspermanifest/uploadguide.',
'Two222MScapsules replace the10mLbottle. This changes purchasequantity,not thelowstrengthmetaljointmethod. Followcureinstructions;noadhesiveonplastic,bearingboresortire.',
'Parts andtariffprices arecurrent supplier-page/cart observations. Pololus new94131shippingis7.45;ServoCity shipping is newly quoted at8.91; BelMetric retains its prior9.20 allowance. McMastershippingisintentionallyunknown. Taxes,custommetal/printing,tools,solderandwall-specificfixingsareadditional.',
'Useracceptedabout30–35secondstravelasagoal;modelreference28.6seconds andhot/low-voltagesensitivity36.5. Not a stopwatchguarantee. Runningloadwasjustover1L,not a measuredwhole-strokeupperbound.',
'Initialattendedcommissioning:breakawayunder0.5s,runningcurrent<=1.375A,motorcaseandheadinternalair<55C,wallboxair<40C,driverboard<70C,atleast60srestafterstroke. Stoponstallor>40stravel. No publishedPololumotorambientratingor140Fwhole-devicequalification isclaimed.',
'EndpointNCswitchesmountonexistingfixedframeandtripfromactuallinkagebeforebinding. Release/selectedlimitbrakes;powerlosscoasts. Driverthermalprotectionautoretries;it isnotlatchedjamshutdown. No unattendedsmart-homeoperationinM3.',
'The six wires fit currentconduit at20.1percentnominalfill. BuyONESPOOLperwireline,not50/100/25spools. Routeandlabelallleads,protectthemovementloop,andconfirmrealbranchlengthsbeforecutting.'
]
md=['# Current buying list — T9 / manual M3 / VE2','',f'**${subtotal:.2f} stock parts; ${comparable:.2f} comparison subtotal with shipping allowances and estimated tariffs.**','',f'${report["comparable_reduction_usd"]:.2f} below the previous $521.77 comparison, before changed/unknown freight differences. Tax, McMaster freight, fabrication and printing are extra. No order placed.','', '[Ranked comparison and selection audit](value-optimization/README.md) · [M3 wiring](../../controls/manual-m3/README.md) · [Current model](../../revisions/rev-t9-value-drive/output/comparison.html)','', '|Vendor|Parts|Shipping|Status|','|---|---:|---:|---|']
for b in baskets:md.append(f'|{b["vendor"]}|${b["subtotal_usd"]:.2f}|'+('Unknown' if b['shipping_usd'] is None else f'${b["shipping_usd"]:.2f}')+'|'+b['shipping_status']+'|')
for v in order:
 md+=['','## '+v,'','|Ref|Exact item / buying link|Buy|Line|','|---|---|---:|---:|']
 for r in rows:
  if r['vendor']==v:md.append(f'|{r["id"]}|[{r["item"]} — {r["sku"]}]({r["url"]})|{r["buy"]} {r["unit"]}|${r["line_total"]:.2f}|')
md+=['','## Assembly and ordering notes','']+['- '+n for n in notes]
(Q/'BUYING_LIST.md').write_text('\n'.join(md)+'\n')
style='body{font:16px/1.55 system-ui;background:#f5f4ee;color:#263c43;margin:0}main{max-width:1120px;margin:auto;padding:28px}section{background:#fff;padding:18px;margin:22px 0;border:1px solid #ccd5d0;border-radius:6px}table{border-collapse:collapse;width:100%}td,th{padding:9px;text-align:left;border-bottom:1px solid #ddd}a{color:#176977}small,details{font-size:13px}.scroll{overflow:auto}.note{border-left:4px solid #627c68;padding:12px;background:#e9eee5}pre{white-space:pre-wrap;font:inherit}'
page=[f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>T9 current buying list</title><style>{style}</style><main>', '<h1>Transom opener / current value selection</h1>',f'<p><strong>${subtotal:.2f} stock parts · ${comparable:.2f} with shipping allowances and estimated tariffs</strong><br>Additional: tax, McMaster freight, fabrication and printing.<br>VE2 · 24 October 2026 · ZIP 94131</p>', f'<p class="note">${report["comparable_reduction_usd"]:.2f} below the previous comparison before freight differences. User-approved 30–35 second target. No orders placed.</p>','<p><a href="comparison.html">Current model</a> · <a href="value_comparison.html">Ranked alternatives / validation</a> · <a href="current_purchase_ledger.csv">Buying CSV</a> · <a href="current_digikey_import.csv">DigiKey import</a> · <a href="manual_wiring.html">M3 wiring</a> · <a href="sendcutsend_rev_t9.zip">SendCutSend ZIP</a></p>']
for b in baskets:
 page+=[f'<section><h2>{b["vendor"]} / ${b["subtotal_usd"]:.2f}</h2><p>'+html.escape(b['shipping_status'])+(' · Freight unknown.' if b['shipping_usd'] is None else f' · ${b["shipping_usd"]:.2f}')+'</p><div class="scroll"><table><tr><th>Ref</th><th>Exact item / variant</th><th>Buy</th><th>Line</th></tr>']
 for r in rows:
  if r['vendor']==b['vendor']:page.append(f'<tr><td>{r["id"]}</td><td><a href="{html.escape(r["url"])}">{html.escape(r["item"])}</a><br><small>{html.escape(r["sku"])}</small><details><summary>Selection / fit notes</summary>{html.escape(r["note"])}</details></td><td>{r["buy"]} {html.escape(r["unit"])}</td><td>${r["line_total"]:.2f}</td></tr>')
 page+=['</table></div></section>']
page+=['<h2>Ordering and commissioning</h2>']+['<p>'+html.escape(n)+'</p>' for n in notes]+['</main></html>']
(MODEL/'output/parts_list.html').write_text('\n'.join(page)+'\n')
for name in ['purchase_ledger.csv','digikey_import.csv']:shutil.copyfile(Q/name,MODEL/'output'/('current_'+name))
(ROOT/'PARTS_TO_BUY.md').write_text(f'# Current transom buying list\n\n[T9 / M3 / VE2 buying list](procurement/2026-10-24/BUYING_LIST.md): **${subtotal:.2f} stock parts; ${comparable:.2f} with shipping allowances and estimated tariffs.** Tax, McMaster freight, changed freight differences, custom metal and printing are additional.\n\n[Full ranked comparison](procurement/2026-10-24/value-optimization/README.md) · [Current model](revisions/rev-t9-value-drive/output/comparison.html) · [M3 wiring](controls/manual-m3/README.md) · [SendCutSend files](revisions/rev-t9-value-drive/sendcutsend/UPLOAD_GUIDE.md).\n\nUser approved30–35second goal. New motor,driver,supply,jack and5Afuse must be bought as a matched package. Replace the base file with T9 R8clearance corner;other custom geometry retained. Digital fit/logic/calculation checks do not prove installed traction or hot operation. No orders placed.\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('items','baskets')},indent=2))
