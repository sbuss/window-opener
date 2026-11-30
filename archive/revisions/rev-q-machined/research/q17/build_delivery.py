"""Q17 data-driven BOM, comparison metrics and manufacturing/review documentation."""
from pathlib import Path
import json,csv,html,hashlib,zipfile,math
R=Path(__file__).resolve().parents[2]
sha=hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()
def read(n):return json.loads((R/n).read_text())
manifest=read('machining/manifest.json');model=read('output/model_data.json')
stock=read('output/stock_interface_checks.json');load=read('output/load_path_checks.json')
assert stock['native_sha256']==load['native_sha256']==sha
with zipfile.ZipFile(R/'reference/q16_machining_review.zip') as z:prior=json.loads(z.read('manifest.json'))
al=lambda m:sum(p['mass_g'] for p in m['parts'] if p['material']=='6061-T6')
metrics=dict(revision='Q17',native_sha256=sha,q16_native_sha256=hashlib.sha256((R/'reference/q16.FCStd').read_bytes()).hexdigest(),new_custom_mass_g=al(manifest),old_custom_mass_g=al(prior),aluminum_change_g=al(manifest)-al(prior),custom_piece_count=len(manifest['parts']),component_groups=read('output/build_report.json')['part_count'],enclosure_width_mm=71,enclosure_length_mm=192.5,stock_bearing_and_clamp_subtotal_usd=18.98,complete_price_usd=None,physical_validation=False,selected_spring=dict(sku='MISUMI AUS10-50',nominal_overall_length_mm=65.91,published_force_at_nominal_length_N=21.08))
(R/'output/comparison_metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
rows=read('reference/q15_bom.json');rows=[r for r in rows if r['id'] not in {'P08','T01'}];by={r['id']:r for r in rows}
def update(k,**kw):by[k].update(kw)
def add(k,item,sku,url,quantity,pack_size=1,price='',group='Stock drive',notes=''):
 rows.append(dict(id=k,group=group,item=item,quantity=quantity,sku=sku,pack_size=pack_size,packs=math.ceil(quantity/pack_size),pack_price_usd=price,url=url,link_type='Exact product',notes=notes))
update('D05',item='Stock dual-bearing6mm cartridge',quantity=1,packs=1,sku='1614-0016-0006',pack_price_usd=9.99,url='https://www.gobilda.com/dual-bearing-pillow-block-6mm-bore/',notes='Both bearings installed in one nominal32ODx16 stock body;11mm centre spacing. No enclosure bearing bore. Front inner journal only may use641;rear inner journal floats. Supplier load/grease/temperature ratings unpublished;do not reuse SMB capacity. Price checked2026-10-15.')
add('D10','Stock32mm bearing-cartridge clamp','1400-0032-0032','https://www.gobilda.com/1400-series-1-side-2-post-clamping-mount-32mm-bore/',1,price=8.99,notes='Supplier lists compatibility with1614 block.24mm shaft height,32mm M4feet. Bolts to3mm floor pads with two M4x12 screws. ManufacturerSTEP retained,not a measured lot certificate. Price checked2026-10-15.')
update('D07',notes='25mm6-to-6 coupling;12.5mm motor and11mm axle insertion,1.5mm shaft-end gap. Rear4mm spacer meets coupling,then0.15mm nominal gap before rear INNER bearing ring. No rear outer-flange float instruction remains.')
update('P02',quantity=1,notes='Stock2mm inner-ring spacer between front bearing faceZ=-21.7 andNubZ=-19.7. Rear now uses separate4mm spacer.')
add('P03','Rear6IDx8ODx4mm inner-ring spacer','1521-0008-0040','https://www.servocity.com/1521-series-6mm-id-spacer-8mm-od-4mm-length-4-pack/',1,pack_size=4,notes='Z=-41.85..-37.85;0.15mm nominal gap before rear inner bearing face-37.7. Do not clamp both races axially.')
update('P07',item='8x10mm alloy shoulder screw,M6x11 thread',sku='90833A121',pack_price_usd='',url='https://www.mcmaster.com/90833A121/',notes='Two stock low-head screws;13diameterx3.5head,7.928-7.990shoulder,140000psi tensile.9.2mm plain moving holes and fixed reliefs;no matched register. M6throughthread supports screw;see load/heat/endplay acceptance. Blackoxide limited corrosion resistance;inspect in humidity.')
add('P06','Pivot endplay shim,8IDx11ODx0.5mm','2807-0811-0500','https://www.servocity.com/2807-series-stainless-steel-shim-8mm-id-x-11mm-od-0-50mm-thickness-12-pack/',2,pack_size=12,notes='Two nominally installed. Selectactualstockstack with0.25mm shims to establish0.5-0.8mm cold endplay,screw fully seated. No pressed bushings remain.')
add('P10','Pivot fitting shim,8IDx11ODx0.25mm','2807-0811-0250','https://www.servocity.com/2807-series-stainless-steel-shim-8mm-id-x-11mm-od-0-25mm-thickness-12-pack/',2,pack_size=12,notes='Fitting stock;nominal assembly uses only0.5mm shims. Select0/0.25/0.5/0.75/1/1.25mm total asactualstackrequires. Set0.5-0.8mm endplay with a feeler gauge.')
add('F45','M4x12 socket-head mounting screw','2800-0004-0012','https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-12mm-length-25-pack/',2,pack_size=25,notes='Two bearing-clamp screws through4mm counterbored floor grip+3mm pad. Nominal5mm insertion;ordinary-toleranceband4.446-5.554. Require6.1mm usable purchased thread;inspect seating/clearance.')
update('F18',notes='Two motor and two front-jaw M4x20 screws. At ordinary+/-0.127 floor/pedestal machining,motor insertion5.446-6.554. Require7.1mm usable purchased thread for0.5mm tip reserve. Do not assume nominal supplierCAD is a lot tolerance.')
update('F40',notes='Stock M4x10ISO10642,A2stainless. Nominal9.1 countersink/3mmcover,ordinary+/-0.127 machining. Worst8.276 insertion leaves1.224mm reserve in9.5 usable thread;minimum0.596 countersinkweb. No tighter enclosure tolerance needed for this budget.')
update('F41',notes='Q17:front axle journal/inner ring ONLY,after fit inspection. Rear inner journal remains unbonded for axial slip. No outer-ring or cartridge/clamp bonds. Maskgrease/seals,activate stainless,clean/cure/witness per manufacturer. Grip/creep acceptance remains physical.')
update('F42',notes='641activator on inactive stainless wherefrontinnerjournalbondisused. Maskseals/grease and polymerparts;manufacturerTDS/cureacceptance. Never wick into assembled bearing.')
update('F44',notes='Rear-foot coarse fitting only;0/0.5/1mm selectedstack. No0.020mm assembled-axis inspection. Clock/slide clamp forfree plain-pivot movement;inspect bolt engagement and contact.')
# Unified wall controller / one moving conduit. Quantities include fixed junction.
update('E04',quantity=4,packs=4,notes='WallOPEN/STOP/CLOSE and guardedinternalARM requests;notmotorpower. ExistingNC/NOhardwaregatesremain.')
update('E13',notes='Shadedwallcontrolstation240x160x90mm;controllerdoesnotoccupythemetalactuator. Do not shrink withoutthermalreview.')
update('E14',item='Full-size solder prototype carrier',sku='Adafruit1606',url='https://www.adafruit.com/product/1606',notes='157x51x1.6mm stockcarrierinside160x90allocation. NotaroutedPCB;smallICsneedadaptersandreviewedschematic.')
update('E15',quantity=2,packs=2,notes='ReusetwoLAPPglandsONLYatthefixedpassivelimitjunction,oneforeachAlpha5103C3-corebranch. NoLAPPglandsonmotorhousing.')
update('E22',notes='TwoM12nutsatthefixedjunctiononly;notamotorhousingfeature.')
update('E16',item='105C stranded22AWG individuallyinsulated harness wire',sku='Alpha3051',url='https://www.digikey.com/en/products?keywords=Alpha%203051',quantity=10,packs=10,notes='Tencutlengthsmarkedbywiring.csv;maintoheadroute<=3m. Motorpairanddedicatedsensorreturnseparateelectrically. Nominal0.062+/-0.002inchOD;27.52percentareafillinside9.8IDconduit. Buycutlengthassortment,nottenfullreels.')
update('E23',quantity=2,packs=2,notes='Twofixed3-corelimitswitchbranchcables,max5.436ODfitsreusedLAPPglands. Nolongerseparatemotor-temperaturecable;headsensorusesindividualwiresinoneconduit.')
add('E31','Stock13mmconduitM16fitting','166-21001','https://www.hellermanntyton.com/products/non-metallic-conduit-systems/hg13-s-m16/166-21001',4,group='Controls and harness',notes='HG13-S-M16:37overall/11thread/24OD/11bore. Fourtotal:wall,junctionin,junctionout,head. Oneheadentryonly. BuyexactSKUviaTME/distributorlinkincontrols/rev-c/PARTS.md.')
add('E32','StockPA12flexibleconduit,cutlength','166-11501','https://www.rapidonline.com/hellermanntyton-166-11501-hg-hi13-helaguard-pa12-conduit-13mm-49-7420',1,group='Controls and harness',notes='13OD/9.8ID;moving-50..110C;25minbend,design75mmradiusservice-loop. Atmost3mroute;start400mmfreeflexatoldswivel. Do notbuy50mreelifcutlengthavailable.')
add('E33','Defined3.5mmM16locknut','166-50126','https://www.hellermanntyton.com/products/conduit-system-accessories/alss-m16/166-50126',4,group='Controls and harness',notes='ALSS-M16SS316:20AF/23corners. Replaceunspecifiedincludednuts. Head3mmpanelland/30pocket/16.5clearhole;inspectthreadprojection.')
add('E34','M16chloropreneseal','166-50501','https://www.tme.eu/us/en/details/aws-m16/seals/hellermanntyton/166-50501/',4,group='Controls and harness',notes='AWS-M16:24OD/15.5ID/1.5nominal. Noassemblyingressratingclaimed.')
add('E35','Stockfixedpassivebranchjunction','1554B2GY','https://www.hammfg.com/part/1554B2GY',1,group='Controls and harness',notes='65x65x40polycarbonatebox:twoconduitportsandtwo3-corelimitcablebranches. Fixedframe,notmoving;fielddrillandinspectentry/terminalclearance.')
add('E36','Three-waylimitcommonterminal','221-413','https://www.wago.com/us/wire-splicing-connectors/compact-splicing-connector/p/221-413',1,group='Controls and harness',notes='Splits5Vcommonatthefixedjunction;motor/sensorwirescontinuethroughwithoutjoints.')
add('E37','Two-waylimitreturnterminals','221-412','https://www.wago.com/us/wire-splicing-connectors/compact-splicing-connector/p/221-412',4,group='Controls and harness',notes='FourNC/NOjoins;85Cambientrating;keepfixedjunctionshadedandaccessible.')
for id,sku,qty in [('S20','SN74LVC2G17DCKR',2),('S21','SN74LV21APWR',1),('S22','SN74LVC2G04DCKR',1),('S23','TPS3431SDRBR',1),('S24','SN74LVC1G74DCUR',1),('S25','TPS3808G33DBVR',1),('S26','MCP23008-E/SO',1)]:
 add(id,'Hardwarelimit/interlock/watchdogcircuitIC',sku,'https://www.digikey.com/en/products?keywords='+__import__('urllib.parse',fromlist=['quote']).quote(sku),qty,group='Controls design',notes='RevBprotectioncircuitrequiredinRevC;orderablepackageselection,notacompletePCBassemblyBOM. Passives/layout/ERC/electricaltestsremainbeforefabrication.')
for p in manifest['parts']:
 update(p['id'],notes=f"{p['material']};machining/{p['quote_step']}. {p['secondary_operation']}. Q17_INTERFACE_CONTROL.md governs;remaining spring/process constraints mean NOT RELEASED.")
assert len(set(r['id'] for r in rows))==len(rows)
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
intro='Q17:closedouterwalls,oneconduit,shadedwallESP32controlstation;stock dual-bearing cartridge and clamp,plain clearance pivots. The two bearing-support products total$18.98 before hardware/freight/tax;this is not a complete project quote. Other prices are historical unless individually marked. Custom Q04 axle,spring-seat machining and process/physical acceptance remain.'
md=['# Q17 parts list','',intro,'','| ID | Qty | Part / buy link | SKU | Fit / purchase notes |','|---|---:|---|---|---|']
for r in rows:md.append(f"| {r['id']} | {r['quantity']} | [{r['item']}]({r['url']}) | {r['sku']} | {r['notes'].replace('|','/')} |")
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
body=''.join('<tr>'+''.join('<td>'+c+'</td>' for c in [r['id'],str(r['quantity']),f'<a href="{html.escape(r["url"])}">{html.escape(r["item"])}</a>',r['sku'],html.escape(r['notes'])])+'</tr>' for r in rows)
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>Q17 parts</title><style>body{font:16px system-ui;max-width:1400px;margin:40px auto;background:#f7f6f0;color:#21343e}td,th{padding:12px;text-align:left;border-bottom:1px solid #ccc;vertical-align:top}a{color:#266173}</style><h1>Q17 parts list</h1><p>'+intro+'</p><p><a href="comparison.html">Comparison</a> · <a href="bom.csv">CSV</a></p><table>'+body+'</table>')
from readable_notes import write_notes
write_notes(R,metrics,load)
(R/'output/joint_demand_checks.json').write_text(json.dumps(dict(native_sha256=sha,capacity_qualified=False,joint_demands=load['joint_demands'],scope='CurrentQ17loadpathdemands;notinstalledpreloadcapacityorbolt-torqueinstructions.'),indent=2)+'\n')
(R/'output/sendcutsend_checks.json').write_text(json.dumps(dict(revision='Q17',native_sha256=sha,manufacturing_release=False,custom_parts=manifest['parts'],resolved=['integral bearing bore removed','8H7 bushes/matchedregisters removed','ordinary0.127pivot/fastenerbudgets'],remaining=stock['remaining_process_constraints'],supplier_acceptance=False),indent=2)+'\n')
with zipfile.ZipFile(R/'machining/rev-q-machining-review.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in manifest['parts']:z.write(R/'machining'/p['quote_step'],p['quote_step'])
 z.write(R/'machining/Q05_keeper_4mm_6061.dxf','Q05_keeper_4mm_6061.dxf');z.write(R/'machining/manifest.json','manifest.json')
 for name in ('MANUFACTURING.md','Q17_INTERFACE_CONTROL.md','SENDCUTSEND_FEASIBILITY.md','LOAD_PATH_AUDIT.md'):z.write(R/name,name)
print(json.dumps(dict(native_sha256=sha,bom_rows=len(rows),aluminum_before_g=metrics['old_custom_mass_g'],aluminum_after_g=metrics['new_custom_mass_g'],aluminum_change_g=metrics['aluminum_change_g'],component_groups=metrics['component_groups'])))
