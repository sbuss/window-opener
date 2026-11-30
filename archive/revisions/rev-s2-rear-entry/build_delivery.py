"""Rev S: individual fabrication/print packages, linked BOM and assembly notes."""
from pathlib import Path
import json,math,csv,html,hashlib,zipfile,shutil
R=Path(__file__).resolve().parent;ROOT=R.parents[1];OLD=ROOT/'revisions/rev-r2-stock-shaft'
P=json.loads((R/'cad/parameters.json').read_text());M=json.loads((R/'machining/manifest.json').read_text())
sha=hashlib.sha256((R/M['native_file']).read_bytes()).hexdigest()
def dxf(name,pts,holes,bulges=None,slots=None):
 rows=[0,'SECTION',2,'HEADER',9,'$INSUNITS',70,4,0,'ENDSEC',0,'SECTION',2,'ENTITIES',0,'LWPOLYLINE',8,'CUT',90,len(pts),70,1]
 for (x,y),b in zip(pts,bulges or [0]*len(pts)):rows.extend([10,round(x,8),20,round(y,8),42,round(b,12)])
 for ss in slots or []:
  x,y=ss['center_mm'];w=ss['width_mm'];a=ss['travel_mm']/2
  pts2=[(x-w/2,y-a),(x+w/2,y-a),(x+w/2,y+a),(x-w/2,y+a)]
  rows.extend([0,'LWPOLYLINE',8,'CUT',90,4,70,1])
  for (u,v),b in zip(pts2,[1,0,1,0]):rows.extend([10,round(u,8),20,round(v,8),42,b])
 for x,y,r in holes:rows.extend([0,'CIRCLE',8,'CUT',10,round(x,8),20,round(y,8),30,0,40,round(r,8)])
 rows.extend([0,'ENDSEC',0,'EOF']);(R/'machining'/name).write_text('\n'.join(map(str,rows))+'\n')
 return dict(flat_dxf=name,flat_hole_count=len(holes),flat_slot_count=len(slots or []),flat_bounds_mm=[max(x for x,y in pts)-min(x for x,y in pts),max(y for x,y in pts)-min(y for x,y in pts)])
def rr(w,h,r):return[(r,0),(w-r,0),(w,r),(w,h-r),(w-r,h),(r,h),(0,h-r),(0,r)]
by={q['id']:q for q in M['parts']}
for q in M['parts'][:2]:q.update(dxf(q['flat_dxf'],q['flat_outline_mm'],q['flat_holes_mm'],slots=q.get('flat_slots',[])))
bulges=[0,math.tan(math.pi/8)]*4
by['S03_front_plate'].update(dxf('S03_front_plate_0p125_6061.dxf',rr(66,45,3),[(16,29,2.4),(60,29,2.4)],bulges,slots=[dict(center_mm=[20,9],width_mm=5.5,travel_mm=6)]))
by['S04_keeper'].update(dxf('S04_keeper_0p125_6061.dxf',rr(56,22,2),[(6,6,2.4),(50,6,2.4)],bulges))
M['supplier_bending_rules_checked']='2026-10-15';M['manufacturing_release']=False
(R/'machining/manifest.json').write_text(json.dumps(M,indent=2)+'\n')

rows=json.loads((OLD/'output/bom.json').read_text());remove={q['id'] for q in json.loads((OLD/'machining/manifest.json').read_text())['parts']}|{'F40','E30','H04','H06'}
rows=[q for q in rows if q['id'] not in remove];rb={q['id']:q for q in rows}
rb['D10']['notes']='Stock clamp remains base-mounted at original shaft datum. Two purchased3mm spacers,0.8mm washers and M4x14 screws replace machined pads. Neither mount attaches to the lid.'
rb['F18']['notes']='Two motor and two jaw M4x20 screws. Motor grip:4.7498mm base+10mm spacer+0.8mm washer;4.4502mm nominal insertion.'
rb['F45'].update(item='M4x14 socket-head screw',sku='2800-0004-0014',quantity=4,pack_size=25,packs=1,pack_price_usd=3.69,url='https://www.servocity.com/m4-x-0-7mm-zinc-plated-socket-head-screw-14mm-length/',notes='Two bearing-clamp screws and two shell-capture screws. Bearing insertion5.4502mm nominal;accept actual usable purchased thread>=6.5mm or add a stock shim under head if needed. Price checked2026-10-15.')
rb['H03'].update(quantity=4,notes='All four hinge screws are M6x16 DIN7991 A2:two through stock fixed leaf/bent hanger,and two through moving leaf/4.7498mm metal base. No M6x25 screws remain.')
rb['H05'].update(quantity=4,notes='Four DIN439 M6 A2 thin nuts,3.2mm nominal. Same stock nut for both fixed and moving hinge leaves;metal-to-metal seats and removable threadlocker.')
rb['H07']['notes']='Stock M5x70 full-thread draw-bolt at X=-18,Z=-59 to -53. Lock selected position with S37 washers and S38 jam nut;head bearing Y=-29. Upper spring washer bears directly on the base shelf at Y=-64. Set coil length22.5mm;lower nut/washer moved down6mm.'
rb['H08']['notes']='Existing single302SS compression spring;22.5mm initial length,20mm stop. Lid and shell are not spring seats.'
rb['E31']['notes']='Four system fittings retained;only one at actuator,now rear-facing at X=-16,Y=-94. Metal4.7498mm flange+1.5mm seal+3.5mm nut;11mm thread leaves1.2502mm nominal projection.27mm ASA clearance around24mm fitting. No entry at wheel end.'
rb['E33']['notes']='Four system M16nuts;actuator nut bears on4.7498mm metal rear flange. Defined3.5mm nut. Single rear entry;check usable engagement and keep ASA free of fitting load.'
def add(id,item,sku,url,qty,pack=1,price='',notes='',group='S mechanical'):
 rows.append(dict(id=id,group=group,item=item,quantity=qty,sku=sku,pack_size=pack,packs=math.ceil(qty/pack),pack_price_usd=price,url=url,link_type='Exact product' if url.startswith('https://') else 'Local file',notes=notes))
add('S31','10mm motor spacer,4mm ID /6mm OD','1502-0006-0100','https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-10mm-length-4-pack/',2,4,notes='Purchased metal spacer;mounting foot seats on it. No custom turned riser.')
add('S32','3mm spacer,4mm ID /6mm OD','1502-0006-0030','https://www.servocity.com/1502-series-4mm-id-spacer-6mm-od-3mm-length-4-pack/',4,4,notes='Two under bearing mount;two shell compression limiters. Shell flange2.5mm thick floats inside3mm metal stack.')
add('S33','M4 plain stainless washer,4.3x9x0.8mm','DIN125 M4 A2','https://www.mcmaster.com/products/washers/for-screw-size~m4/',6,notes='Four drivetrain mounting washers and two shell capture washers. Select0.8mm nominal;receipt0.7–0.9mm used in tolerance screen.')
add('S34','M4 stainless thin hex nut,2.2mm','DIN439 M4 A2','https://www.mcmaster.com/products/nuts/thread-size~m4/nut-type~jam/',2,notes='Shell capture only. Tighten against metal limiter;low-strength removable threadlocker. Plastic is not clamped in the bolt stack.')
add('S35','M3x10 stainless button-head screw','ISO7380 M3x10 A2','https://www.mcmaster.com/products/screws/thread-size~m3/length~10-mm/head-type~button/',4,notes='Removable printed lid only;light hand tightening. No drive or spring load.')
add('S36','M3 stainless hex nut,5.5AFx2.4mm','DIN934 M3 A2','https://www.mcmaster.com/products/nuts/thread-size~m3/nut-type~hex/',4,notes='Slide into the four inward-opening printed pockets before assembly. No tapped plastic or heat-set inserts.')
add('S37','M5 stainless plain washer,5.3x10x1mm','DIN125 M5 A2','https://www.mcmaster.com/products/washers/for-screw-size~m5/',2,notes='One above and one below S03;10mm OD covers slot at all settings. Select1mm thickness.')
add('S38','M5 stainless thin jam nut,2.7mm','DIN439 M5 A2','https://www.mcmaster.com/products/nuts/thread-size~m5/nut-type~jam/',1,notes='Locks draw-bolt to S03 below lower10OD washer. Hold bolt head while tightening;spring adjusting nut remains separate.')
for q in M['parts']:add(q['id'],q['name'].replace('_',' '),q['id'],'sendcutsend/'+q['quote_step'],1,notes=q['material']+';'+q['process']+';quote/preflight,not an approved order.',group='Custom sheet metal')
for id,item in [('S05_shell','Printed ASA shell'),('S06_lid','Printed ASA lid')]:add(id,item,'ASA','print/'+id+'_print_oriented.stl',1,notes='Print in light-colored ASA;see PRINTING.md. Protective cover only.',group='Printed parts')
for q in rows:
 if isinstance(q['pack_size'],int) and q['pack_size']>0:q['packs']=math.ceil(q['quantity']/q['pack_size'])
assert len(rows)==len({q['id'] for q in rows})
(R/'output/bom.json').write_text(json.dumps(rows,indent=2)+'\n')
with (R/'output/bom.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
intro='S2 returns the single conduit entry to the rear hinge end. The stock fitting seats in the metal flange, while a27mm ASA opening clears the body. S1 spring adjustment is retained. This revision uses a formed aluminum load base and two ASA prints. Zero custom CNC parts. Motor,bearing,hinge and spring reactions stay in metal. Four sheet-metal pieces remain:base,rear hanger,and two front jaws. Existing stock axle/clamps/drivetrain and shaded wall controls are retained. New supplier pricing has not been quoted.'
md=['# S2 parts list','',intro,'','|ID|Qty|Part / link|SKU|Notes|','|---|---:|---|---|---|']
for q in rows:md.append(f"|{q['id']}|{q['quantity']}|[{q['item']}]({q['url']})|{q['sku']}|{q['notes'].replace('|','/')}|")
(R/'PARTS_LIST.md').write_text('\n'.join(md)+'\n')
trs=[]
for q in rows:
 u=q['url'] if q['url'].startswith('https://') else '../'+q['url']
 trs.append('<tr>'+''.join('<td>'+s+'</td>' for s in [q['id'],str(q['quantity']),'<a href="'+html.escape(u)+'">'+html.escape(q['item'])+'</a>',html.escape(q['sku']),html.escape(q['notes'])])+'</tr>')
(R/'output/parts_list.html').write_text('<!doctype html><meta charset="utf-8"><title>S parts</title><style>body{font:15px system-ui;margin:30px;background:#f5f4ee;color:#263c43}td{padding:12px;border-bottom:1px solid #ccd2ce;vertical-align:top}a{color:#277184}</style><h1>S · Metal base + ASA shell</h1><p>'+intro+'</p><p><a href="comparison.html">CAD comparison</a> · <a href="bom.csv">CSV</a></p><table>'+''.join(trs)+'</table>')

manufacturing=f'''# S2 assembly and fabrication

{intro}

The user-reported R2 housing quote is $760. S removes that machining
operation; it does not claim a new supplier price or total project cost.
Native SHA256: {sha}. S1 and R2 are retained unchanged.

## SendCutSend files

Use the four individual STEP files in `sendcutsend/` for a sheet-metal
quote. Select the material/thickness/process in `sendcutsend/UPLOAD_GUIDE.md`.
These are individual fabricated parts,not the full assembly. Do not select
billet CNC machining. DXFs are matching flat references. Confirm the bend
preview before ordering;the platform/supplier has not accepted this model.

S01 is0.187-inch5052-H32,4.7498mm,with FOUR90-degree bends:two low side
flanges,one rear hinge flange and one local inward spring return. Inside
radius6.35mm,K=.43 follows SCS's published0.187-inch5052 table. Ordinary
clearance holes locate purchased mounts;there are no bearing fits,tapped
bosses,undercuts or machined pedestal pads. Nominal outside width76mm.
The local return must be formed before it obstructs access for the side
bend. The supplier's actual tooling/sequence still needs preflight.

S02 is0.125-inch304,3.175mm,with ONE93-degree bend (87-degree included).
Its inside radius is3.81mm,K=.38,updated to SCS's0.125-inch304 table.
The fixed hinge remains tilted3degrees. Do not use R2's provisional blank.
S03/S04 are flat0.125-inch6061-T6 jaws;S03's draw-bolt hole moved fromX=-25
toX=-18. Mixing old and new front jaws would move the spring off its seat.
Deburr all cut edges and holes. Supplier dimensional/bend acceptance is
separate from digital geometry validity.

## Load path and assembly

1. Inspect the old vertical C-yoke and tube. User measurements:86mm tube
   circumference,30mm yoke width,22.225mm pulley width. Accept3–5mm old
   strap thickness at the front jaw. Other site dimensions are photo-derived.
2. With the metal base on the bench and motor absent,fit the ASA shell
   around it. Two M4x14 screws capture it with3mm metal spacers,0.8mm
   washers and2.2mm thin nuts. The2.5mm plastic web floats with0.5mm axial
   allowance;do not remove the limiters or tighten directly onto plastic.
   Slide four ordinary M3nuts into the inward lid pockets;leave lid off.
3. Install the stock M16 conduit fitting through the metal rear flange
   atX=-16,Y=-94,Z=-165.5. Seat the1.5mm seal against metal;use the defined
   3.5mm locknut inside.11mm thread leaves1.2502mm nominal projection
   beyond the nut. The27mm ASA opening clears the24mm fitting body;
   plastic is not a second mounting layer. Feed the wires before installing
   the motor. Route a bundle at most7mm diameter around its left rear
   corner with the checked R21 internal S-bend,then beside it. The exact
   guide points are inoutput/rear_entry_checks.json. This is a wire-bundle
   route,not the external13mm conduit's bend radius.
4. Motor feet use10mm stock spacers,M4x20 screws and0.8mm washers;
   bearing clamp uses3mm spacers,M4x14 and0.8mm washers. Both bolt to
   the metal floor. Keep the purchased coupling,cartridge,stock shaft and
   Nub. Align the relaxed coupling before tightening and check free
   rotation. Accept0.10–0.30mm cold shaft endfloat. Tie wires to the metal
   motor mount using heat-rated ties;keep them out of coupling and tire.
5. Install rear U-bolt/bent hanger and stock GN237 hinge. All four hinge
   screws use M6x16 DIN7991 and DIN439 M6 thin3.2mm nuts:two through
   fixed leaf/hanger,and two through moving leaf/4.7498mm rear flange.
   No printed hinge ears. Maintain the external flexible conduit service
   loop beside this hinge,away from the old screw and window travel.
6. Fit front jaws and stock M5x70 draw-bolt atX=-18,Z=-59 to-53.
   Jaw slot5.5x11.5mm;base shelf8.5x14.5mm;lid9.5x15.5mm. Put one
   5.3x10x1mm washer above and below the jaw,then M5 DIN439 thin jam
   nut below. Support and unload before sliding;hold bolt head while
   locking the jam nut. The lower spring nut independently sets preload.
   Set coil length22.5mm initially with the20mm stop sleeve. Upper15mm
   washer bears on the metal shelf atY=-64. Recheck all release travel.
7. Attach printed lid with four M3x10 screws using light hand tightening.
   Controller stays in the shaded wall box fromcontrols/rev-c. Commission
   actual travel,grip,traction,limits,jam cutoff and hot reversing operation.

The drive/spring load path is metal shelf ->side flange/floor ->stock
bearing/wheel;rear hinge loads go through the metal rear flange. The new
rear port removes metal locally;its two remaining ligaments are included
in the net-section load screen. Plastic carries no drive or suspension load.

For shell service,remove the lid,support the conduit,undo the M16 locknut
and withdraw the fitting outward from the metal flange with wiring slack
before releasing the two shell screws. Do not force the closed rear hole
past the fitted connector. Restore the metal seal/nut seat and wire routing
on reassembly. No disconnection or soldering is intended if sufficient
service slack is installed. This sequence needs physical commissioning;
CAD collision sampling is not a demonstrated maintenance procedure.

The ASA shell is open underneath around the metal base;metal floor and
overlapping skirt provide coverage. Thermal slots in the two shell webs allow expansion along the base.
Two shell fastener tips remain visible
below. This is a dust/sun guard,not a claimed waterproof or IP-rated enclosure.
The lid and shell may be removed without releasing the metal spring seat.
The shell requires withdrawing the rear conduit fitting as described above.

## Heat and physical limits

Design target:150°F /65.56°C. Use a light-colored ASA formulation with
published heat/UV data. HDT is not a continuous-load guarantee;no drive,
spring or bearing alignment relies on printed material. Stock metal
compression limiters keep shell screw preload out of ASA. Captive-nut lid
bosses support only the cover;do not overtighten. Allow shell thermal
expansion and measure real clearances after printing.

The20/50/65.56/70°C screens inload_checks.json are dimensional/static
screens,not a hot-service rating for the motor,grease,stock hinge or printed
part. A printed shell also dissipates heat differently from an aluminum
box. The existing motor-case sensor and thermal cutoff remain necessary;
the earlier enclosure thermal resistance cannot be reused as proven.
Motor case/heating,conduit restoring force,print quality,old clamp grip,
tire traction/runout and real endpoint mounting require commissioning.
The separately documented controls are not a fabricated or commissioned PCB.
'''
(R/'MANUFACTURING.md').write_text(manufacturing)
printing='''# S ASA print package

Two parts:S05_shell and S06_lid. STEP and STL use millimetres. The
`*_print_oriented.stl` files are rigidly rotated/translated for printing;
the unsuffixed STEP/STL retain assembly coordinates. No scaling.

Use light-colored ASA. A credible example is Prusament ASA;Prusa lists
temperature resistance up to93°C and good UV resistance.150°F=65.56°C is
the design target,not a physical qualification. PLA is unsuitable and
ordinary PETG has inadequate margin for this build. A suitable enclosed
ASA-capable printer and ventilation are needed. Confirm the actual printer
and filament before slicing;Prusa suggests260°C nozzle/105–110°C bed for
its ASA,not a universal setting for every printer/material.

Starting settings:0.4mm nozzle,0.2mm layers,5perimeters,5top/bottom layers,
30percent gyroid infill,5–7mm brim on a220mm bed. Use8–12mm only
on a larger bed;204.5mm plus two7mm brims is218.5mm. Confirm the actual
usable bed area and clips. Wall geometry is3mm;
local shell mounting webs are2.5mm. The shell sits on its bottom skirt
and mounting webs. Support only the four small inward nut-loading pocket
roofs if the slicer cannot bridge them cleanly. Also inspect the rear27mm
clearance opening;use local support under its upper arc if the slicer needs
it. Remove support cleanly so the24mm fitting clears. Do not alter drive bores.
The lid stands on its long side edge in the oriented STL;use a brim.
This makes its stepped profile continuous through the build height and
avoids supporting the whole raised front face. Check actual sliced adhesion
and stability;the dimensions/build-volume report is inprint_checks.json.

Four ordinary M3 hex nuts slide into the lid pockets. Test one pocket and
one mounting-hole coupon using the chosen printer's calibration before
printing the whole shell. Do not force nuts and split a boss. Deburr/clean
holes as normal printed-part finishing;do not alter stock drive parts.
Check the2.5mm web fits loosely within its3mm metal compression limiter.

Measure the real print,assemble without force,and check shaft/wheel contact
through full existing housing swivel and rear-hinge travel. Hot-soak the
assembled guard at the intended environment with motor temperature logged,
then operate representative opening/closing cycles. Inspect for distortion,
rubbing,loose fasteners and trapped wiring before unattended operation.
This is a proposed commissioning test,not a test performed by CAD.

Sources:
- https://help.prusa3d.com/article/asa_1809
- https://polymaker.com/product/polylite-asa
- https://sendcutsend.com/bending-calculator/
'''
(R/'PRINTING.md').write_text(printing)
guide='''# Upload these individual parts for sheet-metal quoting

|File|Qty|Material|Service|
|---|---:|---|---|
|S01_base.step|1|5052-H32 aluminum,0.187inch|Laser cutting +4bends,90degrees,R6.35mm,K.43|
|S02_rear_hanger.step|1|304 stainless,0.125inch|Laser cutting +1bend,93degrees,R3.81mm,K.38|
|S03_front_plate.step|1|6061-T6 aluminum,0.125inch|Flat laser cutting|
|S04_keeper.step|1|6061-T6 aluminum,0.125inch|Flat laser cutting|

Select sheet metal. No billet CNC housing is present. One physical part
per file;do not upload the full assembly or purchased shaft/mounts.
Matching cut-only DXFs are supplied for a flat-pattern/manual bend workflow.
They contain no bend lines to be accidentally cut. S01 now includes a rear M16 clearance hole; use the S2 base and shell together. Use STEP to communicate
the formed geometry,and inspect the supplier's bend preview/sequence before
ordering. A valid STEP does not prove that the supplier accepted the folds.
No replacement quote or supplier approval has been obtained.

Base bend order:local spring return first,then its supporting side flange,
opposite side and rear flange as tooling permits. Rear hanger:93degrees
rotation from flat,87degrees included. The supplier must confirm actual
non90-degree development. Use current files together;the front spring-hole
position and rear hanger radius differ from R2. SeeMANUFACTURING.md.
'''
(R/'sendcutsend/UPLOAD_GUIDE.md').write_text(guide)
for q in M['parts']:
 for k in ('quote_step','flat_dxf'):shutil.copyfile(R/'machining'/q[k],R/'sendcutsend'/q[k])
for n in ['PRINTING.md']:shutil.copyfile(R/n,R/'print'/n)
for dirname,zipname in [('sendcutsend','sendcutsend_rev_s2.zip'),('print','asa_print_rev_s2.zip')]:
 with zipfile.ZipFile(R/'output'/zipname,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted((R/dirname).iterdir()):
   if p.is_file():z.write(p,p.name)
(R/'README.md').write_text('# Rev S2 · Rear conduit entry\n\n'+intro+'\n\n[Interactive comparison](http://127.0.0.1:8780/output/comparison.html) · [FreeCAD](cad/transom_hybrid_rev_s2.FCStd) · [SendCutSend files](sendcutsend/UPLOAD_GUIDE.md) · [Printing](PRINTING.md) · [Parts](PARTS_LIST.md) · [Assembly](MANUFACTURING.md)\n')
(R/'research/sources.json').write_text(json.dumps(dict(checked='2026-10-15',bending='https://sendcutsend.com/bending-calculator/',bending_3d='https://sendcutsend.com/blog/designing-for-bending-and-forming/',ASA='https://help.prusa3d.com/article/asa_1809',heat_target_F=150,user_reported_R2_housing_quote_usd=760,new_quote_obtained=False,material_support_is_not_physical_validation=True),indent=2)+'\n')
print('Built S delivery:',len(rows),'BOM rows;four sheet pieces,two ASA prints;no new price claim.')
