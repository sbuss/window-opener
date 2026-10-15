"""Rebuild current Q10 purchasing/review documents from preserved Q4 records plus explicit changes."""
from pathlib import Path
import json,csv,html,zipfile,math
R=Path(__file__).resolve().parent
M=json.loads((R/'output/comparison_metrics.json').read_text())
manifest=json.loads((R/'machining/manifest.json').read_text())
rows=[r for r in json.loads((R/'reference/q4_bom.json').read_text()) if r['id'] not in {'D06','D08','F12','P01','P06','F33','F34'} and r['group']!='CNC study']
by={r['id']:r for r in rows}
def update(k,**kw):by[k].update(kw)
def add(k,item,sku,url,qty=1,group='Thermal/retention',notes='',pack_size=1):
 rows.append(dict(id=k,group=group,item=item,quantity=qty,sku=sku,pack_size=pack_size,packs=math.ceil(qty/pack_size),pack_price_usd='',url=url,link_type='Exact SKU / purchase or manufacturer routing',notes=notes))
update('D05',item='SMB sealed flanged bearing,6x19x6mm',sku='SMB F626-2RS',url='https://www.smbbearings.com/products/flanged-miniature-bearings.html',pack_price_usd='',notes='Two bearings,front locating/rear outer ring axially floating. Order dimensional acceptance and grease/seal data per Q10_INTERFACE_CONTROL.md;do not substitute another brand by nominal size alone. Front outer and both inner journals use641;rear outer remains unbonded. Rear centreZ=-36.85/front=-24.7.')
update('D07',notes='25mm flexible6-to-6clamp coupling retained;11mm axle insertion,12.5mm motor insertion,1.5mm shaft-end gap. Rear spacer now meets coupling;0.10-0.20mm float is at REAR OUTER FLANGE, not coupling. Axle5.985mm fit and torque require incoming/bench acceptance.')
update('P02',quantity=2,packs=1,notes='Two stock2mm inner-ring spacers. Rear moves0.15mm rearward with its bearing;front remains atZ=-21.7..-19.7. No separate shaft collars.')
update('P07',sku='90323A335',url='https://www.mcmaster.com/90323A335/',item='6x10mm precision shoulder screw,M5 thread',pack_price_usd=5.78,notes='Exact item checked2026-10-15:diameter5.975-6.000,shoulder10.000-10.050,threadM5x0.8x6,head10x3. Meets igus h9shaftbasis;worst installed bush clearance0.020-0.093mm. Match registers and common-axis inspection per Q10_INTERFACE_CONTROL.md.')
update('P08',quantity=2,packs=2,notes='Two igusQFM-0608-03 moving-side bushes;8H7housing,installedE10bore6.020-6.068. Positive axial capture required above50C;flange/head/localdrops provide it with controlled0.20-0.50mm freedom. Q10coldaxiserror<=0.020mm;independent-mount hotspan growth and30Kdropgradient are checked. Common-axis requirement in Q10_INTERFACE_CONTROL.md.')
update('C01',item='Walraven BISMAT Flash25-28mm pipe clamp',sku='CR3379028',url='https://www.thegranitegroup.com/product/WALCR3379028',quantity=1,pack_size=1,packs=1,pack_price_usd='',link_type='Exact US buy page:Ships Direct;price/delivery not verified',notes='Current replacement for discontinued nVent. Female3/8-16UNC;pipe-axis to mount face25.4mm,band20x1.25,B58.42/H43.18. Q06rear-drop seatY=-25.9 plus nominal0.5mm shim to stock faceY=-25.4. Clamp centreZ=-155. Manufacturer omits boss/thread-depth tolerances;incoming depth/footprint and installed anti-slip acceptance remain required. Render is simplified;catalog-derived broad envelope checked separately.')
update('C02',item='316stainless3/8-16x1/2hex bolt',sku='Bolt Depot16121',url='https://boltdepot.com/Product-Details?product=16121',quantity=1,pack_size=1,packs=1,pack_price_usd=.51,notes='Exact purchased length tolerance+0.02/-0.03inch,head9/16AF,height0.226-0.243inch. Q06pad grip4.50-4.60 plus selected actualshim0-1.10 gives6.238-8.708mm penetration across adjustment;nominal5.05grip/7.65penetration. Inspect >=5.8mm full engagement and no bottoming/tip contact in actual clamp;seeinterfacecontrol. Replaces excessively long5/8bolt.')
update('F18',quantity=4,packs=1,item='M4x20socket-head screw',sku='2800-0004-0020',url='https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-20mm-length-25-pack/',notes='Two motor mount bolts and two lower-jaw screws use this one SKU. Clip uses standard nuts,not tapped wings. Motor length changed18to20mm. Controlled14mm total grip gives5.6-6.4mm insertion;require>=6.8mm usable purchased mount thread. ManufacturerSTEPthread7.4mm/tapdrill9.5mm is nominal evidence,not a lot tolerance.')
update('V03',quantity=2,packs=1,notes='Two existing5mm spring-anchor spacers. The former full-wrap keeper spacers are removed;one4pack covers this quantity.')
update('F40',item='A2stainlessM4x10ISO10642countersunk screw',sku='SSK-M4-10-A2',url='https://www.accu.co.uk/countersunk-socket-head-screws/5447-SSK-M4-10-A2',pack_size=1,packs=4,pack_price_usd='',notes='Head7.53-8.96mm,90-92degrees. Q10covercountersink9.10+/-0.05,usablebodytap>=9.5mm,drill11mm. Maximum calculated insertion8.16mm includes small-head settlement;1.34mm thread reserve. A2stainless replaces unqualified black-oxide steel finish.')
update('E01',notes='DRV8871breakout retained in controllerRevB;hardwarelimits,watchdog/latch,current/time and thermal protection required. Carrier thermal resistance must be measured;0.7A continuous fails old-box screening. Stock2A limit exceeds1.6A motorstall;not a motorjam setting. See controls/rev-b/BOARD_DESIGN.md.')
update('E05',item='MeanWell12V5A external supply',sku='GST60A12-P1J',url='https://www.digikey.com/en/products?keywords=GST60A12-P1J',pack_price_usd='',notes='Published5Athrough50C,2.5Aat70C,horizontalfreeair. Calculatedstall+logic1.731A. Preferoutsidehotroom;IEC C14inputneedslistedgroundedC13cord;5.5/2.1centrepositiveDC. Supply connector/wiringrating still reviewed with board.')
update('E13',item='Hammond gray polycarbonate stock control box',sku='1554V2GY',url='https://www.hammfg.com/part/1554V2GY',pack_price_usd='',notes='240x160x91mm,documented-40..110C materialservice. Replaces1591XXEGY;mountinshade. Board/layout/drilledentriesremainseparateboarddeliverable. Conservative50Cambientmodel65Cinternalairat0.48A fullrun;not a measured wholeboxrating.')
update('E15',item='M12x1.5cable gland,8mm mounting thread',sku='LAPP53111200',url='https://www.digikey.com/en/products?keywords=53111200',quantity=4,packs=4,notes='Fourstockglands:two threaded into8mm motor rearwall atX=+/-12.5,Y=-104.5;two throughplasticcontrolboxwithnuts. OD3.5-7mm,catalog8mm mountingthread/30mmoverall. Separatemotorandsensorcables. Bothmechanicalentries/toolaccesschecked.')
update('E22',quantity=2,packs=2,notes='TwocontrolboxM12glandnuts;nomotor-side nuts. Separate motor and sensor entries.')
update('E16',item='105C sunlight-resistant motor cable,2x22AWG',sku='Alpha5102C',url='https://www.digikey.com/en/products?keywords=Alpha%205102C',pack_price_usd='',notes='Buycutlengthifavailable;comparewhole-rollcostbeforeordering. MaxOD5.232mm fitsgland;minimumexternalbendradius52.3mm. Shieldtermination,fieldlengthandservice loop inboard/installationdesign. Replaces80C1172C.')
update('E03',notes='SS-01GL2goldmicroloadcontacts:RevB usesCOM5V+NC/NOreturns,notoldmanualcircuitalone. Fieldflag/endmountsneedrealwindowtravel;normalendpointcutsindependentdirectiongate.')
update('T01',notes='Finish8H7pivotbores asanassembledcommon-axisfunctionalset;shopoperationpreferredtohandreaming. Commonbearingbore19.010-19.021isaseparateoperation.')
update('P09',notes=f"Two48-80mmcandidate springs;calculated reference{M['conditional_spring_force_each_N']:.2f}N each. Adjust against measured actualload/traction;catalogmaxloadisnotforce/extensioncurve. Noverifiedpreloadorfatiguelifeclaimed.")
add('F44','Rear-drop alignment shims,10x16x0.5mm A2','HSHN-10-16-0.5-A2','https://www.accu.co.uk/shim-washers/62786-HSHN-10-16-0-5-A2',qty=2,group='Alignment',notes='One nominally installed,one spare for fitting. Select none/one/two for0/0.5/1mm coarse height adjustment;catalog thickness tolerance +/-0.05mm is not residual pivot alignment. Finish adjustment by clamp clocking and +/-1mm lateral seat;verify actual insertion and free motion.')
update('F30',quantity=12,notes=by['F30']['notes']+';Q10 adds two7AFx3.2M4 nuts on the plain upperjaw. Incoming nut height2.9-3.2mm;full engagement and tip projection checked.')
add('E30','1inchnylon snap-in machining-port plug','Heyco2713 /DP1000','https://www.digikey.com/en/products/detail/heyco-products-corporation/2713/15906727',notes='25.4mmhole,30.6head,11.5overall,panel<=3.2;Q01land2mm. Nylon85C,15Kmarginat70Cmaterialscreen;noUV/ingresslifeclaim.')
add('E23','105C sunlight-resistant sensor cable,3x22AWG','Alpha5103C','https://www.digikey.com/en/products?keywords=Alpha%205103C',notes='Separatemotor-sensorrun;maxOD5.436fitsgland,bendradius54.4mm. Provisional<=3m1-Wirebuslength,standardmode;verifyactualcablecapacitance/noise. Buycutlengthifavailable.')
add('S10','Genuine equipment temperature sensors','DS18B20+','https://www.digikey.com/en/products?keywords=DS18B20%2B',qty=2,notes='Externallypowered3.3V,TO92;oneboardhotspot/onemotorcase.11bit375msconversion,500msschedule,1000msfreshness. Attachmentandhotspotcorrelationrequired;nostandardwaterproofprobeassumed.')
add('S11','I2C-to-1-Wire sensor bridge','DS2482S-100+','https://www.digikey.com/en/products?keywords=DS2482S-100%2B',notes='SO8,3.3V,address0x18;bothaddresspinslow. Standard1-Wire<=1nFbus. Boardstagecomponent,notafinishedwiredmodule;100nFbypassandESD/filterpartswithschematic.')
add('F41','Bearing retaining compound','LOCTITE641 IDH231121','https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-641/BP000000153498.html',notes='MeteredbondonbothinnerjournalsandfrontouterringONLY;leave rearouterunbondedforaxialfloat. Maskgrease/seals,activateinactive stainless,fulldry/cure/witnessacceptance. Treatbearingsassacrificialifheateddisassemblyneeded.')
add('F42','Retaining-compound activator','LOCTITESF7649','https://www.mcmaster.com/products/loctite-7649/',notes='Forinactive stainless per641TDS;maskpolymersealsandgrease. Use manufacturercompatiblecleaning/activationmethod;do not wick into assembled bearing.')
for p in manifest['parts']:
 add(p['id'],p['id'],p['id'],('https://sendcutsend.com/services/laser-cutting/' if p['id']=='Q05_keeper' else 'https://sendcutsend.com/services/cnc-machining/'),group='CNC study',notes=f"{p['material']};machining/{p['quote_step']}. {p['secondary_operation']}. ReadMANUFACTURING.md and Q10_INTERFACE_CONTROL.md;machiningquote/supplieracceptance required.")
assert len({r['id'] for r in rows})==len(rows)
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
intro='Q10 dimensioned prototype package. Catalog interfaces,controlled tolerance budgets and thermal calculations are now explicit. Physical acceptance is still required;motor/tire service-temperature evidence is missing,so this is not a hot-operation or fabrication release. Prices not specifically rechecked remain historical. PRICING.md is Q5 history,not a Q10total.'
md=['# Q10 parts list','',intro,'','| ID | Qty | Part / purchase link | SKU | Fit / purchase notes |','|---|---:|---|---|---|']
for r in rows:md.append(f"| {r['id']} | {r['quantity']} | [{r['item']}]({r['url']}) | {r['sku']} | {r['notes'].replace('|','/')} |")
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
table=''.join('<tr>'+''.join('<td>'+x+'</td>' for x in [html.escape(r['id']),str(r['quantity']),f'<a href="{html.escape(r["url"])}">{html.escape(r["item"])}</a>',html.escape(r['sku']),html.escape(r['notes'])])+'</tr>' for r in rows)
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>Q10 parts</title><style>body{font:16px system-ui;max-width:1400px;margin:40px auto;background:#f7f6f0;color:#21343e}td,th{padding:12px;text-align:left;border-bottom:1px solid #ccc;vertical-align:top}a{color:#266173}</style><h1>Q10 parts list</h1><p>'+intro+'</p><p><a href="comparison.html">Comparison</a> · <a href="bom.csv">CSV</a></p><table>'+table+'</table>')
(R/'PARTS_CHANGES.md').write_text("""# Q10 changes from Q9

- Front:plain4mm upper plate,6mm load-bearing lowerjaw,short flat stem and plain transverse web. Delete upper posts and wraparound roots. Two standard M4nuts replace the machined clip threads.
- Reuse the motor's M4x20 screw SKU for the two jaw screws;delete the separate M4x16SKU. Installed screwcount is unchanged;add two existing-SKU nuts.
- Rear:one small rounded34x29mm foot and plain web replace the box ribs,widepad and unused lowtail. Adjustment/shim retained.
- Spring/pivot/stop coordinates and housing/drivetrain are unchanged. No stronger spring or new preload setting is required.
- Preserve Q9 native,mesh,BOM,interface document and machining package inreference/ and its Git tag.
""")
(R/'README.md').write_text(f"""# Q10 — simple jaws and local drops

[Interactive Q9/Q10 comparison](http://127.0.0.1:8775/output/comparison.html) · [Mount detail](http://127.0.0.1:8775/output/lower_clip_detail.html) · [FreeCAD](cad/transom_machined_rev_q.FCStd) · [STEP](cad/transom_machined_rev_q.step) · [Parts](PARTS_LIST.md) · [Fit specification](Q10_INTERFACE_CONTROL.md)

A plain upper plate closes against a lowerjaw that carries the front pivot directly through a short flat stem and web. No upper posts or wraparound roots remain. Rear support is a small rounded foot and one web. Small wings retain the existing spring and release-stop holes;all spring and pivot datums are unchanged.

Mount aluminum including both jaws changes from{M['q9_to_q10']['fixed_mount_mass_before_g']:.1f}to{M['q9_to_q10']['fixed_mount_mass_after_g']:.1f}g. Six custom pieces remain. Two added standard nuts replace tapped clip wings;the M4x16 screwSKU is removed by sharing the motor's M4x20SKU. Reduced aluminum and simpler features are not a delivered CNCquote.

Native,matching assembly/custom STEP,plain-upper-jaw DXF,manifest/ZIP,BOM,source and review are synchronized. Q9 remains inreference/ and at tagrev-q9-direct-drops. Prior milestones are retained.

[Motion/export checks](output/verification.json) · [Mount contacts](output/support_checks.json) · [Independent-drop and jaw checks](output/direct_drop_checks.json) · [Tolerances](output/tolerance_checks.json) · [Mass/service paths](output/comparison_metrics.json) · [Delivery](output/delivery_checks.json).

Checked digital prototype;not fabrication or hot-operation approval. Local old-yoke gap/thickness and site positions remain photo assumptions. Actual alignment,grip,preload,strength and heat/duty need physical acceptance;motor/tire temperature evidence gaps remain in [thermal audit](../../controls/rev-b/THERMAL_AUDIT.md). No vendor upload,order or remote push.
""")
with zipfile.ZipFile(R/'machining/rev-q-machining-review.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in manifest['parts']:z.write(R/'machining'/p['quote_step'],p['quote_step'])
 z.write(R/'machining/Q05_keeper_4mm_6061.dxf','Q05_keeper_4mm_6061.dxf')
 for src,dst in [(R/'machining/manifest.json','manifest.json'),(R/'MANUFACTURING.md','READ_BEFORE_QUOTING.md'),(R/'audit/FIT_AUDIT.md','FIT_AUDIT.md'),(R/'Q10_INTERFACE_CONTROL.md','Q10_INTERFACE_CONTROL.md')]:z.write(src,dst)
print('Q10BOM',len(rows),'rows;archive',len(manifest['parts']),'machinedparts')
