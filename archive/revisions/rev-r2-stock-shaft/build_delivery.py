"""Matching R2 fabrication references,purchase list and honest status notes."""
from pathlib import Path
import json,math,csv,html,hashlib,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1];Q=ROOT/'revisions/rev-q-machined'
P=json.loads((R/'cad/parameters.json').read_text());mp=R/'machining/manifest.json';M=json.loads(mp.read_text())
native=R/M['native_file'];sha=hashlib.sha256(native.read_bytes()).hexdigest()
def dxf(name,points,bulges,holes):
 rows=[0,'SECTION',2,'HEADER',9,'$INSUNITS',70,4,0,'ENDSEC',0,'SECTION',2,'ENTITIES',0,'LWPOLYLINE',8,'CUT',90,len(points),70,1]
 for (x,y),b in zip(points,bulges):rows += [10,round(x,8),20,round(y,8),42,round(b,12)]
 for x,y,r in holes:rows += [0,'CIRCLE',8,'CUT',10,round(x,8),20,round(y,8),30,0,40,round(r,8)]
 rows += [0,'ENDSEC',0,'EOF'];(R/'machining'/name).write_text('\n'.join(map(str,rows))+'\n')
 return dict(flat_dxf=name,flat_hole_count=len(holes),flat_bounds_mm=[max(x for x,y in points)-min(x for x,y in points),max(y for x,y in points)-min(y for x,y in points)])
def rr(w,h,r):return[(r,0),(w-r,0),(w,r),(w,h-r),(w-r,h),(r,h),(0,h-r),(0,r)]
bs=[0,math.tan(math.pi/8)]*4
by={p['id']:p for p in M['parts']}
by['R04_front_plate'].update(dxf('R04_front_plate_0p125_6061.dxf',rr(66,45,3),bs,[(16,29,2.4),(60,29,2.4),(13,9,2.75)]))
by['R05_keeper'].update(dxf('R05_keeper_0p125_6061.dxf',rr(56,22,2),bs,[(6,6,2.4),(50,6,2.4)]))
# Reference development with an explicit,provisional K factor. Finished STEP
# dimensions govern;the bend supplier must apply its own tooling/allowance.
t=3.175;ang=math.radians(93);tilt=math.radians(3);H=P['rear_hinge_axis_mm'];ym=-P['tube_od']/2-t/2
corner_z=H[2]+(-.5+t/2-(ym-H[1])*math.sin(tilt))/math.cos(tilt)
rm=1.5*t;run=rm*math.tan(ang/2);cz=corner_z+run;cy=ym-rm
end_y=-41.5;end_z=corner_z+(ym-end_y)*math.tan(tilt)
tangent=(cz+rm*math.cos(math.pi/2+ang),cy+rm*math.sin(math.pi/2+ang))
straight_a=-137-cz;straight_b=math.hypot(end_z-tangent[0],end_y-tangent[1]);BA=ang*(t+.42*t);L=straight_a+BA+straight_b
fixed_y=H[1]+15*math.cos(tilt)+(-.5+t/2)*math.sin(tilt)
# Centerline at the same along-leaf station as the stock hinge mounting row.
dot=((fixed_y-tangent[1])*(-math.cos(tilt)))
hole_b=dot/math.cos(tilt)**2
u_hinge=straight_a+BA+hole_b
width=P['rear_hanger_width_mm'];mid=width/2
pts=[(0,0),(mid-20,0),(mid-20,5),(mid+20,5),(mid+20,0),(width,0),(width,L),(0,L)]
holes=[(mid-17.4625,-137-P['rear_clamp_station_z_mm'],3.75),(mid+17.4625,-137-P['rear_clamp_station_z_mm'],3.75),(mid-15,u_hinge,4),(mid+15,u_hinge,4)]
by['R03_rear_hanger'].update(dxf('R03_hanger_REFERENCE_blank_0p125_304.dxf',pts,[0]*8,holes))
by['R03_rear_hanger']['bend']=dict(stock_thickness_mm=t,inside_radius_mm=t,bend_rotation_from_flat_deg=93,included_finished_angle_deg=87,provisional_K=.42,reference_bend_center_from_front_mm=straight_a+BA/2,reference_flat_length_mm=L,supplier_development_required=True)
M['manufacturing_release']=False;mp.write_text(json.dumps(M,indent=2)+'\n')
old=json.loads((Q/'machining/manifest.json').read_text())
alu=lambda parts:sum(q['mass_g'] for q in parts if q['material']=='6061-T6')
metrics=dict(native_sha256=sha,baseline_native_sha256=hashlib.sha256((Q/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest(),
 old_custom_parts=6,new_custom_parts=5,old_CNC_parts=5,new_CNC_parts=2,new_sheet_parts=3,
 old_aluminum_g=alu(old['parts']),new_aluminum_g=alu(M['parts']),new_bent_steel_g=by['R03_rear_hanger']['mass_g'],
 old_total_custom_g=sum(q['mass_g'] for q in old['parts']),new_total_custom_g=sum(q['mass_g'] for q in M['parts']),old_body_length_mm=192.5,new_body_length_mm=194.5,body_width_mm=71,
 machining_price_quoted=False,total_cost_usd=None,physical_validation=False)
(R/'output/comparison_metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
rows=json.loads((Q/'output/bom.json').read_text())
remove={'P05','P06','P07','P09','P10','C01','C02','B16','F44','F41','F42'}|{q['id'] for q in old['parts']}
rows=[r for r in rows if r['id'] not in remove];rby={r['id']:r for r in rows}
rby['D05']['notes']='Factory1614-0016-0006 cartridge explicitly supports6mm round and D shafts. Use stock2101-0006-0060;no641 or activator. Retain0.10-0.30mm cold axial clearance;inspect free rotation/creep hot. Load,grease and temperature ratings remain unpublished.'
rby['F30'].update(quantity=2,notes='Only two front-jaw M4nuts remain;all old internal stop nuts removed.')
rby['F40'].update(quantity=6,notes='Four cover screws retained plus two local spring-load screws27mm apart. Same M4x10stock SKU;unload spring before removal.')
def add(id,item,sku,url,qty=1,notes='',group='R2 suspension',pack=1,link_type='Exact product'):
 rows.append(dict(id=id,group=group,item=item,quantity=qty,sku=sku,pack_size=pack,packs=math.ceil(qty/pack),pack_price_usd='',url=url,link_type=link_type,notes=notes))
add('D11','Stock stainless6mmD shaft,60mm long','2101-0006-0060','https://www.gobilda.com/2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/',notes='Finished catalog shaft,$3.39 before shipping/tax,checked2026-10-15. No cutting,turning,grinding or custom flat. SupplierSTEP used in CAD. Nominal bearing/coupling/Nub fit checked. Stainless alloy,strength and tolerance not published;do not inherit17-4 qualification.',group='Drive')
rows[-1]['pack_price_usd']=3.39
hinge_url='https://www.jwwinco.com/en-us/products/3.3-Hinging-latching-locking-of-doors-and-covers/Hinges/GN-237-Zinc-Die-Cast-or-Aluminum-Hinges-Countersunk-Thru-Holes-or-Threaded-Stud-Type'
add('H01','Single external stock hinge','237-AL-50-50-A-EL',hinge_url,notes='Select exact50x50AL/anodized/typeA.6mm leaf and6mmSS pin,30x30M6pattern. One purchased assembly shown as separate moving/fixed leaves in CAD. Manufacturer radial/axial test values exist;installed moment/heat qualification is separate.',link_type='Manufacturer selector;exact SKU specified')
add('H02','Rear stainless U-bolt with included nuts','National N222-422','https://www.tractorsupply.com/tsc/product/national-hardware-n222-4222193-u-bolts-stainless-steel',notes='1/4x1-1/8x2-1/4;two nuts included,no duplicate purchase. Imperial sizes govern study:manufacturerPDF has inconsistent metric conversions. Accept actualinsidewidth>=27.9,legdiameter<=6.5,center spacingwithin1mm of34.925 and length<=60.5mm;nut/plate fit and grip require bench acceptance.')
add('H03','Fixed-hinge countersunk screws','M6x16 DIN7991 A2','https://www.mcmaster.com/products/screws/thread-size~m6/length~16-mm/head-type~flat/',2,notes='M6x16overall,90deghead<=12mm;shorter than moving screws to clear U-bolt. Use only specified thin nuts.',link_type='Filtered catalog;select DIN7991/A2')
add('H04','Moving-hinge countersunk screws','M6x25 DIN7991 A2','https://www.mcmaster.com/products/screws/thread-size~m6/length~25-mm/head-type~flat/',2,notes='M6x25overall through stock hinge6mm plus8mm body;stock nut inside top-open cavity. No enclosure hinge bore.',link_type='Filtered catalog;select DIN7991/A2')
add('H05','Fixed-hinge thin nuts','M6 DIN439 A2 3.2mm','https://www.mcmaster.com/products/nuts/thread-size~m6/nut-type~jam/',2,notes='3.2mm nominal,accept<=3.35mm;removable threadlocker. Full-height nuts/long screws would hit U-bolt.',link_type='Filtered catalog;select A2/DIN439')
add('H06','Moving-hinge nuts','M6 DIN934 A2 5mm','https://www.mcmaster.com/products/nuts/thread-size~m6/nut-type~hex/',2,notes='Nominal10AFx5mm;accept<=5.2high. R3 top-open body pockets provide flat seats.',link_type='Filtered catalog;select A2/DIN934')
add('H07','Front fully threaded draw-bolt','M5x70 DIN933 A2-70','https://3fparts.com/shop/m5-70mm-hex-bolt-din-933-stainless-steel-304-a2-70',notes='Full70mm thread,8AFx3.5head. DIN933dimensions cross-checked with Aspen drawing;ordinary partially threaded socket screw is not equivalent. Confirm merchant shipping before purchase.')
add('H08','Single stainless compression spring','McMaster2006N318','https://www.mcmaster.com/2006N318/',notes='33free,14.5OD,10.5ID,2wire,2.9lbf/mmreference,16.4compressed at47lbfmax. Closed/ground.22.5mm nominal setup;do not substitute extension springs. Catalog table verified;unit/pack quote not established.',pack=5)
add('H09','Wide spring-seat washers','M5 DIN9021 A2,5.3IDx15ODx1.2','https://www.mcmaster.com/products/washers/for-screw-size~m5/washer-type~oversized/',2,notes='Stainless metal only,not nylon/PVC. Accept1.0–1.4mm thickness;adjust nut to actual spring length.',link_type='Filtered catalog;select stainless/DIN9021')
add('H10','Adjusting all-metal locknut','M5 DIN980 A2','https://www.accu.co.uk/shop/precision-components/nuts/locking-nuts/metal-locking-nuts',notes='SelectM5A2,8AF,height<=6mm. CAD shows6mm acceptance envelope. No nylon insert;use actual nut height in setup.',link_type='Manufacturer selector;M5A2')
add('H11','Stock internal travel-stop sleeve','RAF M0609-5-SS','https://www.mwcomponents.com/shop/m0609-5-ss',notes='20length,8OD,5.3IDstainless. Prevents excessive spring compression;not a precision pivot bushing.')
for q in M['parts']:
 add(q['id'],q['name'].replace('_',' '),q['id'],'machining/'+q['quote_step'],notes=q['material']+';'+q['process']+'. Manufacturing review only;seeMANUFACTURING.md.',group='Custom parts',link_type='Local fabrication STEP')
assert len({r['id'] for r in rows})==len(rows)
for r in rows:
 if isinstance(r['pack_size'],int) and r['pack_size']>0:r['packs']=math.ceil(r['quantity']/r['pack_size'])
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
intro='R2 uses a finished catalog axle and the R1 external rear hinge. Five custom pieces remain;only the body and cover require machining. The other three are sheet parts. The stock shaft costs $3.39 before shipping and tax. There is no quoted complete price or claimed reduction in ordinary hardware count. Controls/drivetrain rows carry forward Q17;new rows identify exact parts or selectors explicitly.'
md=['# R2 purchase and fabrication list','',intro,'','|ID|Qty|Part / link|SKU|Fit / purchase notes|','|---|---:|---|---|---|']
for r in rows:md.append(f"|{r['id']}|{r['quantity']}|[{r['item']}]({r['url']})|{r['sku']}|{r['notes'].replace('|','/')}|")
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
trs=[]
for r in rows:
 url='../'+r['url'] if r['url'].startswith('machining/') else r['url']
 trs.append('<tr>'+''.join('<td>'+s+'</td>' for s in [r['id'],str(r['quantity']),'<a href="'+html.escape(url)+'">'+html.escape(r['item'])+'</a>',html.escape(r['sku']),html.escape(r['link_type']+'; '+r['notes'])])+'</tr>')
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>R2 parts</title><style>body{font:15px system-ui;margin:30px;background:#f5f4ee;color:#263c43}td,th{padding:12px;border-bottom:1px solid #ccd2ce;vertical-align:top;text-align:left}a{color:#277184}</style><h1>R2 · Parts and fabrication</h1><p>'+intro+'</p><p><a href="comparison.html">CAD comparison</a> · <a href="bom.csv">CSV</a></p><table>'+''.join(trs)+'</table>')
notes=f'''# R2 external rear suspension

One purchased rear hinge outside the enclosure replaces two internal pivot
stations. A front compression draw-bolt loads the cover beside its sidewall.
The current model is a checked digital prototype,not a manufacturing release.
Q17 is retained unchanged in../rev-q-machined and its Git milestone.

|Item|Q17|R2|
|---|---:|---:|
|Custom pieces|6|5|
|CNC/precision-machined pieces|5|2|
|Sheet pieces|1|3|
|Internal machined pivot assemblies|2|0|
|Body length / width|192.5/71mm|194.5/71mm|
|Custom aluminum|{metrics['old_aluminum_g']:.1f}g|{metrics['new_aluminum_g']:.1f}g|
|All custom metal,including steel|{metrics['old_total_custom_g']:.1f}g|{metrics['new_total_custom_g']:.1f}g|

This removes one custom shaft from R1 and both machined drops from Q17.
It does not reduce ordinary-fastener count. The bent steel hanger adds mass. No machining-price
saving or complete project price has been quoted.

Only the body and cover are machined. The finished stock axle needs no
cutting or alterations. Two front jaw plates are simple0.125inch6061 flats. The rear bracket is one bent
0.125inch304sheet. Stock hinge knuckles are not custom machined.

## Assembly and service

1. Inspect the old vertical C-yoke,bottom leg and tube. User-confirmed tube
   circumference86mm gives27.375mm OD;the old strip is30mm wide. Accept
   strip thickness3–5mm and clear jaw insertion without forcing the casting.
   Other site positions and profile details remain photo-derived.
2. Install the rear U-bolt and bent plate loose. Its central front notch
   clears the swivel pad. Install the stock hinge with twoM6x16DIN7991screws
   and DIN439thin nuts. Full-height nuts and longer screws are not equivalent.
   The fixed leaf is tilted3deg so177deg nominal opening has release reserve.
3. Bolt the moving hinge leaf directly to the body with twoM6x25screws and
   ordinaryM6nuts. The top-open R3 pockets provide flat nut seats. Tighten
   these before installing the motor if socket access is obstructed.
4. Install the motor,stock2101-0006-0060shaft,bearing cartridge,spacers and
   wheel. The full-length flat aligns with the D-bore Nub. Tighten the Nub
   set screw on the supplied flat and the coupling's clamp/set screw as
   specified by their suppliers. The Nub/front2mm spacer and rear coupling/
   4mm spacer capture the shaft assembly with0.10-0.30mm cold axial freedom.
   Do not squeeze both inner races together. Check free hot/cold rotation.
   No bearing retaining compound or activator is used. Q17's custom journal
   tolerances,17-4strength and adhesive instructions are superseded here.
5. Capture only the lower C-yoke leg between R04 and R05 with twoM4x20screws
   and nuts. TheM5x70full-thread draw-bolt hangs from R04 atX=-25,Z=-56.
6. Before installing the cover,place the lower adjusting locknut,lower wide
   washer,20mmstop sleeve,coil and upper wide washer on the draw-bolt. Hold
   the enclosure. Fit the cover over the rod and fit all sixM4cover screws.
7. At nominal aligned tire contact,set the spring's actual installed length
   to22.5mm initially. The20mmsleeve leaves2.5mm of spring compression travel.
   Check actual preload,traction and free movement in both motor directions.
   Adjust/slide/clock the rear clamp to center the tire;its full-width axial
   allowance is only1.5875mm per side before float and manufacturing errors.
8. Use removable threadlocker on ordinary nuts as specified in the inherited
   BOM;keep it away from spring sliding surfaces and bearings. No guessed
   tightening torque is a demonstrated clamp-grip rating. Check tube ovality,
   coating damage and grip before powered use.

**Unload the spring while supporting the enclosure BEFORE removing the
cover.** The cover now carries the spring load. Its two local screws are
27mm apart. Do not treat it as a freely removable cosmetic lid. One flexible
conduit and the shaded wall controller fromcontrols/rev-c are unchanged.

## Fabrication

- R01/R02:6061-T6,ordinary±0.127mm unless the drawing says otherwise. Main
  pocket and local R3 nut reliefs are top-open. No matched pivot axes,pressed
  pivot bushes,transverse spring-seat undercuts or arc stops. Rear hinge holes
  are8mm clearance;the stock hinge supplies its own precision pin fit.
- R01:5mm walls/floor,8mm end wall,9.5mm usableM4cover taps. Existing motor and
  stock bearing-clamp floor interfaces retain Q17 datums. Front axle access
  plug and one16.5mmconduit entry with stockM16nut are preserved.
- R02:3mm stepped cover. Wheel mouth plus one8.5mm draw-bolt hole;all old
  pivot/spring channels are removed. SixM4x10ISO10642 screws,9.1mmcounter-
  sinks;two local rim bosses take the spring reaction.
- R03:laser-cut0.125inch304 plus ONE bend. Finished insideR3.175;93deg rotation
  from flat (87deg included). FormedSTEP governs. The REFERENCE flatDXF uses
  K=.42;the supplier MUST redevelop it for actual tooling/springback before
  fabrication. Its cut-only DXF contains no bend lines to cut accidentally.
  Bend center in the reference blank is{straight_a+BA/2:.3f}mm from the
  front edge. No machining of hinge knuckles or clamp-boss threads.
- R04/R05:laser-cut0.125inch6061;flatSTEP andDXF agree. Deburr all edges and
  holes;do not use the old4mmkeeper or6mmfront-drop drawings for this model.
- D11:goBILDA2101-0006-0060,finished6x60mm stainless D-shaft. Purchase as-is;
  it is absent from the custom machining package. SupplierSTEP is archived
  in research/vendor. Factory shaft/bearing compatibility is published;the
  supplier does not state alloy,yield,fatigue or a numerical shaft tolerance.
  The previous17-4capacity and±.002mm journal claim do not apply. See
  STOCK_SHAFT.md for nominal interfaces,load demands and proof limits.

## Load and heat evidence

The1,920 correlated static cases solve all six equilibrium equations.
Nominal spring length22.5mm gives135.45N reference;calculated operating normal
force65.01–87.88N includes a15percent spring-rate reduction. The5lbf pull
estimate needs a worst coefficient0.342 in this sensitivity. That is a
requirement,not a measured tire/paint traction coefficient.

The sleeve stops spring compression at20mm:167.70N reference,below209.07N
catalog maximum. Receipt bands for free length32.5–33.5mm,rate±10percent and
stop19.9–20.1mm are design acceptance requirements,not manufacturer-promised
tolerances. The20/50/70C dimensional screen stays below196N at the stop and
keeps more than3.3mm above the catalog compressed-length limit. This does
not rate the motor,bearing grease,whole hinge or installed system for70C.

The cover's conservative15mmstrip/27mmspan calculation at209.1N gives
0.037mm linear deflection and125.5MPa K2 gross bending comparison. Rear pin,
6mmhinge leaves and front plate gross comparisons are recorded separately.
The rear sheet is66mm wide. A13-section combined bending/torsion screen
rejected the initial56mm width against the stated200MPa K2 comparison;
widening the same sheet gives194.5MPa in the extreme sensitivity case.
This checks the complete hinge wrench through the bend,not just vertical
weight. The bend remains inside the body's nominal transverse width.
No FEA,fillet peak stress,fatigue,ground-end contact or supplier hot allowables
are implied. Positive sideways/axial retention comes from the stock hinge,
not friction against a freely swivelling point hook.

The [manufacturer's room-temperature tests](https://www.jwwinco.com/fileadmin/user_upload_jwwinco/downloads/technical_section/scharniere_metall.pdf)
publish GN237-AL-50-50 force values of3000/4300N radial
and2300N axial. They are separate test directions/configurations,not an
installed combined10.2Nm moment or hot-service rating. Rear U-bolt grip and
old tube wall capacity remain physical acceptance items;catalog dimensions
alone cannot establish their installed torque resistance.

Existing operator envelopes remain estimates. Incoming part dimensions,
real spring force,tire compression/runout,clamp grip,pinch protection,actual
travel/endpoints,conduit restoring force and whole-system hot commissioning
must be checked before unattended operation. Stock-shaft material/load capacity is not certified by nominal fit.
Electronics retain Q17's wall
location and protection design;this revision does not claim a fabricated PCB.

## Evidence files

[Native](cad/transom_hanger_rev_r2.FCStd),[STEP](cad/transom_hanger_rev_r2.step),
[parts](PARTS_LIST.md),[geometry](output/geometry_checks.json),
[loads/heat](output/load_checks.json),[exports](output/export_verification.json).
NativeSHA256:{sha}.
'''
(R/'MANUFACTURING.md').write_text(notes)
(R/'README.md').write_text('# R2 external hanger\n\n'+intro+'\n\n[Interactive comparison](http://127.0.0.1:8777/output/comparison.html) · [Native](cad/transom_hanger_rev_r2.FCStd) · [Parts](PARTS_LIST.md) · [Assembly and machining](MANUFACTURING.md)\n\n'+f'Custom aluminum{metrics["old_aluminum_g"]:.1f}→{metrics["new_aluminum_g"]:.1f}g;all custom metal{metrics["old_total_custom_g"]:.1f}→{metrics["new_total_custom_g"]:.1f}g. The steel rear hanger adds mass;no total weight or quoted-price reduction is claimed.\n')
sources=dict(checked='2026-10-15',hinge=hinge_url,hinge_drawing='https://live-catalog.jwwinco.com/pdf/winco/us/237.pdf?dispositiontype=attachment',hinge_load_table='https://www.jwwinco.com/fileadmin/user_upload_jwwinco/downloads/technical_section/scharniere_metall.pdf',u_bolt='https://www.national-hardware.com/p/2193-u-bolts?model=N222-422',u_bolt_drawing='https://nationalhardwarestorage.blob.core.windows.net/documents/nh_td_2193.pdf',spring_catalog_table='https://www.mcmaster.com/products/springs/length~33-mm/',spring_buy='https://www.mcmaster.com/2006N318/',spring_table_capture='Primary catalog row:33free,14.5OD,10.5ID,2wire,16.4compressed,47lbf,2.9lbf/mm,302SS,closed/ground,DIN2095,pack5. Direct part URL inaccessible to extractor;no price/inventory assertion.',stop='https://www.mwcomponents.com/shop/m0609-5-ss',bolt='https://www.aspenfasteners.com/content/2D_PDF/product76/ME501-508X70.PDF',supplier_acceptance=False)
sources.update(stock_shaft='https://www.gobilda.com/2101-series-stainless-steel-d-shaft-6mm-diameter-60mm-length/',stock_shaft_cad='https://www.gobilda.com/content/step_files/2101-0006-0060.zip',stock_bearing_compatibility='https://www.gobilda.com/dual-bearing-pillow-block-6mm-bore/',stock_shaft_price_usd=3.39,stock_shaft_price_checked='2026-10-15',user_stock_shaft_choice='Accepted2026-10-15;certifiedhighstrengthnotrequired')
(R/'research/sources.json').write_text(json.dumps(sources,indent=2)+'\n')
with zipfile.ZipFile(R/'machining/rev-r2-review.zip','w',zipfile.ZIP_DEFLATED) as zf:
 for q in M['parts']:
  zf.write(R/'machining'/q['quote_step'],q['quote_step'])
  if q.get('flat_dxf'):zf.write(R/'machining'/q['flat_dxf'],q['flat_dxf'])
 for name in ('MANUFACTURING.md','PARTS_LIST.md','STOCK_SHAFT.md','machining/manifest.json'):zf.write(R/name,Path(name).name)
print(json.dumps(dict(native_sha256=sha,bom_rows=len(rows),metrics=metrics),indent=2))
