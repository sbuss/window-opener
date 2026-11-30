"""One-time Q15->Q16 source migration; snapshots are copied before regeneration."""
from pathlib import Path
import shutil
R=Path(__file__).resolve().parents[2]
for src,dst in [('cad/transom_machined_rev_q.FCStd','reference/q15.FCStd'),('output/model_data.json','reference/q15_model_data.json'),('output/bom.json','reference/q15_bom.json'),('machining/rev-q-machining-review.zip','reference/q15_machining_review.zip')]:
 if not (R/dst).exists():shutil.copy2(R/src,R/dst)
p=R/'cad/build_machined.py';t=p.read_text()
def replace(a,b):
 global t
 assert a in t,a[:80]
 t=t.replace(a,b)
replace('Units mm. Precision pivot bores require secondary finishing, not standard SCS tolerance.','Units mm. Q16 uses stock wheel bearing posts and deliberately loose plain pivots.')
replace("revision='Q15 — closed cover channel and full load-path audit'","revision='Q16 — stock bearing posts and clearance pivots'")
replace("P['bearing_model']='F626-2RS'","P['bearing_model']='ServoCity1602-0032-0006'\nP['stock_bearing_post_centres_z_mm']=[-36.2,-25.2]\nP['stock_bearing_centres_z_mm']=[-37.2,-24.2]\nP['pivot_clearance_bore_mm']=8.8\nP['pivot_pin_sku']='90833A121'\nP['pivot_shim_nominal_mm']=.5\nP['bearing_floor_pad_height_mm']=3")
replace("P['integral_bearing_centres_z_mm']=[-36.85,-24.7]","P.pop('integral_bearing_centres_z_mm',None)")
replace("if n.startswith(('Bearing_post_','Internal_pivot_pin_','Internal_fixed_bush_','Internal_shaft_spacer_','Internal_M5_'))", "if n.startswith(('Bearing_post_','Internal_pivot_pin_','Internal_moving_bush_','Internal_fixed_bush_','Internal_shaft_spacer_','Internal_M5_'))")
a=t.index('# Catalog boundary envelopes;');b=t.index('# Reverse insertion:',a)
t=t[:a]+'''# Reuse the original supplier-derived stock assemblies;two posts remain behind tire.
source=A.openDocument(str(path))
for name,center,reverse in [('Stock_bearing_rear',-36.2,False),('Stock_bearing_front',-25.2,True)]:
 original=next(o for o in source.Objects if o.Label.replace(' ','_')=='Bearing_post_m24')
 sh=original.Shape.copy();sh.Placement=nom.inverse().multiply(sh.Placement)
 if reverse:sh.rotate(V(0,CY,-24),V(0,1,0),180)
 sh.translate(V(0,0,center+24))
 add(name,sh,color=(.66,.69,.70),sku='1602-0032-0006',note='Stock aluminum pillow block with6mm high-carbon steel bearing;24mm shaft height. Bolts to3mm floor pads through adjustable clearance slots. Front block reversed;stock ring geometry retained. Supplier STEP is nominal geometry,not a manufactured tolerance/capacity certificate.')
A.closeDocument(source.Name)
''' +t[b:]
replace("sh=cyl(3,10,(18,-54,shoulder_end)).fuse(cyl(5,3,(18,-54,headseat))).fuse(cyl(2.5,6,(18,-54,shoulder_end-6)))", "sh=cyl(4,10,(18,-54,shoulder_end)).fuse(cyl(6.5,3.5,(18,-54,headseat))).fuse(cyl(3,11,(18,-54,shoulder_end-11)))")
replace("sku='90323A335',note='6x10 low-head shoulder screw, M5x6 thread, reversed insertion into fixed bridge. 0.30 mm nominal moving-bushing endplay; no spacer, fixed bushing, nut or washer.'", "sku='90833A121',note='Stock8x10mm low-head alloy shoulder screw,M6x11 thread,13x3.5mm head.8.8mm plain clearance pivots;no press bush or matched register. Selected stock shims set0.5-0.8mm axial freedom;inspect corrosion and wear.'")
needle="# Complete existing operator casing/cover flanges"
replace(needle,"for ident,z in [(-166,-151.5),(-54,-54)]:\n add('Pivot_end_shim_'+str(ident),cyl(5.5,.5,(18,-54,z+9.975)).cut(cyl(4,.5,(18,-54,z+9.975))),'follower',True,sku='2807-0811-0500',note='Stock8IDx11ODx0.5mm stainless shim;nominal stack only. Select0.25/0.5/1mm purchased shims to establish0.5-0.8mm cold endplay with screw seated. No fine machining.')\n"+needle)
a=t.index('# Two opposed flanged bearings in a single integral saddle');b=t.index('# Compact side-wall supports',a)
t=t[:a]+'''# Low floor pads and clearance slots accept stock bearing posts.
# Slots provide planar adjustment;stock shim stock corrects unequal foot height.
for z in P['stock_bearing_post_centres_z_mm']:
 for x in (-16,16):
  pad=xzface(rounded(x-4.5,z-4.5,9,9,2),F-1).extrude(V(0,4,0));body=body.fuse(pad)
  hole=xzface(rounded(x-2.6,z-3.1,5.2,6.2,2.6),F-10).extrude(V(0,20,0));body=body.cut(hole)
  body=body.cut(cyl(4,1,(x,F-5,z),(0,1,0)))
''' +t[b:]
# Clearance pivots replace pressed bushes;cover/head service openings grow1mm radially.
replace("sh=sh.cut(cyl(4,9,(18,-54,z-1)))", "sh=sh.cut(cyl(4.4,9,(18,-54,z-1)))")
replace("body=body.cut(cyl(4,T+26,(18,-54,z-13)))", "body=body.cut(cyl(4.4,T+26,(18,-54,z-13)))")
replace("body=body.cut(cyl(6.5,13,(18,-54,zz)))", "body=body.cut(cyl(8,13,(18,-54,zz)))")
replace("for z in (-151.5,-54):body=body.cut(cyl(7,12,(18,-54,z-8)))", "for z in (-151.5,-54):body=body.cut(cyl(8,12,(18,-54,z-8)))")
replace("body=body.cut(cyl(7,22,(18,-54,-171.5)))", "body=body.cut(cyl(8,22,(18,-54,-171.5)))")
replace("for z in (-151.5,-54):cover=cover.cut(cyl(7,12,(18,-54,z-8)))", "for z in (-151.5,-54):cover=cover.cut(cyl(8,12,(18,-54,z-8)))")
replace("sh=sh.cut(cyl(3,3.175-.475+.1,(18,-54,stop))).cut(cyl(2.5,7,(18,-54,stop-7)))", "sh=sh.cut(cyl(4.4,3.175-.475+.1,(18,-54,stop))).cut(cyl(3,8.2,(18,-54,stop-8.1)))")
replace("thread='M5x0.8',thread_depth_mm=7,modeled_depth_mm=7,note='6mm engagement; matched shoulder register and runout relief per Q15_INTERFACE_CONTROL.md.'", "thread='M6x1',thread_depth_mm=8,modeled_depth_mm=8.2,note='Through M6thread in8mm boss below open8.8mm shoulder relief.11mm threaded tip projects behind boss;check service sweep. No matched register.'")
# Do not leave an undersize pilot on any Q16 pivot.
a=t.index(' stations=(-145.5,-48) if sku');b=t.index(' assert quote.isValid()',a)
t=t[:a]+" stations=() # Q16 clearance holes are supplied at final nominal8.8mm;no reaming\n"+t[b:]
replace("'M5x0.8 pivot taps with stepped matched shoulder registers; see tapping table'", "'M6x1 through pivot taps and8.8mm clearance reliefs;no matched registers'")
replace("for z,h,L in [(-85.85,10,20)]:", "for z,h,L in [(-85.85,10,20),(-36.2,3,12),(-25.2,3,12)]:")
replace("floor_grip=4 if z==-85.85 else 5", "floor_grip=4")
replace("Q15_INTERFACE_CONTROL.md", "Q16_INTERFACE_CONTROL.md")
replace("Q15 circular root fillets reinforce front/rear clamp-to-web junctions. RearR6/frontR3;thicker webs and original hardware datums retained. Spring seats and hardware unchanged.", "Q16 stock bearing floor mounts and8.8mm clearance pivots;R6/R3roots and spring seats retained.")
replace("Front bearing locates", "Front bearing locates") if False else None
p.write_text(t)
