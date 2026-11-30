"""R2 dimensional prototype: one external stock hinge,one spring draw-bolt.
Read-only Q17 native baseline. No independent internal pivot/drop components.
"""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
from geometry import V,cyl,rod,poly,rounded,xzface,nut,washer,spring_parts
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];Q=ROOT/'revisions/rev-q-machined'
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
baseline=Q/'cad/transom_machined_rev_q.FCStd';sha=hashlib.sha256(baseline.read_bytes()).hexdigest()
assert sha=='489b6992067eeeb82872c6e004d7a3962fc7863dad5090d45edee0a495b0513d'
D=json.loads((Q/'output/model_data.json').read_text());P=D['parameters'].copy();CY=P['roller_center_y_mm'];F=CY-27
# Keep site/drivetrain provenance, but do not publish obsolete Q17 mount
# settings as active R2 spring, clamp or pivot specifications.
def obsolete_mount_key(k):
 return (k.startswith(('spring_','hinge_','pivot_','rear_root_','rear_web_','rear_foot_','rear_drop_','front_root_','front_web_','lower_gap_','clamp_'))
         or k in ('target_preload_total_Nmm','preload_note','rear_spring_forward_shift_mm','baseline_P_preload_reference_Nmm','contact_overtravel_deg','module_service_angle_deg','sidewall_relief','longitudinal_fixed_bridge_removed'))
for k in list(P):
 if obsolete_mount_key(k):P.pop(k)
P.update(revision='R2 — external stock hanger and spring draw-bolt',status='Dimensional prototype; not a fabrication release',
 rear_hinge_axis_mm=[0,-48.5,-165],rear_hinge_sku='GN237-AL-50-50-A-EL',rear_hinge_fixed_tilt_deg=-3,
 drawbolt_xz_mm=[-25,-56],drawbolt_length_mm=70,drawbolt_head_seat_y_mm=-30,
 spring_ledge_under_y_mm=-58,spring_washer_thickness_mm=1.2,spring_bottom_y_mm=-81.7,
 compression_spring_sku='2006N318',compression_spring_free_mm=33,compression_spring_od_mm=14.5,
 compression_spring_id_mm=10.5,compression_spring_wire_mm=2,compression_spring_rate_N_per_mm=2.9*4.4482216153,
 compression_spring_min_working_length_mm=16.4,compression_spring_max_load_N=47*4.4482216153,
 spring_stop_sleeve_length_mm=20,spring_stop_sku='RAF M0609-5-SS',
 drawbolt_ledge_hole_mm=8.5,drawbolt_cover_hole_mm=8.5,release_range_deg=[-.2,1.1],
 body_rear_z_mm=-165.5,body_length_mm=194.5,body_width_mm=71,hinge_nominal_open_deg=177,
 rear_clamp_sku='National N222-422',rear_clamp_station_z_mm=-148.5,sheet_thickness_mm=3.175,
 rear_hanger_width_mm=66,
 shaft_sku='2101-0006-0060',shaft_material='Stainless steel;vendor grade and heat treatment unpublished',
 shaft_journal_diameter_mm=6,shaft_profile='Constant full-length stock D profile;no custom round journals or runouts',
 shaft_retention='Front Nub and stock spacer;rear coupling and spacer;0.10-0.30mm cold axial clearance;no bearing adhesive',
 pivot_architecture='One stock external transverse hinge; no internal ears,drops,pins,shims or arc stops',
 spring_architecture='Compression coil on fixed vertical draw-bolt lifts cover between two local rim screws;stock sleeve limits travel')
for k in list(P):
 if k.startswith(('spring_fixed_','spring_moving_','spring_lug_','spring_seat_','spring_eye_','hinge_stations_','pivot_shim_','pivot_clearance_')):P.pop(k)
p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
src=A.openDocument(str(baseline));doc=A.newDocument('TransomHangerRevR');items=[];removed=[];meta={q['name']:q for q in D['parts']}
def add(name,shape,role='follower',moving=True,sku='',note='',color=(.72,.75,.76)):
 assert shape.isValid() and shape.Volume>0,(name,shape.isValid(),shape.Volume)
 ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=shape
 for k,v in [('Role',role),('CatalogSKU',sku),('DesignNote',note)]:ob.addProperty('App::PropertyString',k);setattr(ob,k,v)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=moving
 items.append(dict(name=name,base=shape,group=role,spring_moving=moving,sku=sku,note=note,color=color,opacity=1,ob=ob));return shape
skip=('Machined_','Front_capture_','Direct_pipe_','Internal_','Pivot_end_','Rear_drop_','Extension_spring_','Q_clamp_','Q_body_cutaway')
for ob in src.Objects:
 if 'Role' not in ob.PropertiesList:continue
 n=ob.Label.replace(' ','_')
 if ob.Role=='dynamic':
  add(n,ob.Shape.copy(),'dynamic',False,'existing linkage','Preserved nominal existing screw/crank linkage;viewer regenerates its poses.',(.57,.59,.55));continue
 if n.startswith(skip):removed.append(n);continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 # The one conduit moves with the new rear wall by2mm.
 if n.startswith('Conduit_'):sh.translate(V(0,0,-2))
 q=meta[n];add(n,sh,ob.Role,ob.SpringMoving,q['sku'],q['note'],q['color'])
 if n=='Stock_6mm_D_shaft':
  # Use the unchanged supplier STEP, not a hand-drawn stock substitute.
  stock=Part.read(str(R/'research/vendor/2101-0006-0060.STEP'))
  stock.rotate(V(0,0,0),V(1,0,0),90);stock.rotate(V(0,0,0),V(0,0,1),45)
  stock.translate(V(0,CY,-52.85))
  items[-1]['base']=stock;items[-1]['sku']='2101-0006-0060'
  items[-1]['note']='Purchased6x60mm stainless D shaft. Full-length flat;manufacturer explicitly matches this shaft family to1614 bearing cartridge. Alloy/yield/fatigue not published;do not inherit17-4 capacity. No641 bearing bond.'
  items[-1]['ob'].CatalogSKU=items[-1]['sku'];items[-1]['ob'].DesignNote=items[-1]['note']
A.closeDocument(src.Name)
# Enclosure: same drivetrain datums,closed walls,plain rear hinge holes.
outer=rounded(-38,-165.5,71,194.5,12);inner=rounded(-33,-157.5,61,178.5,12)
blank=xzface(outer,F-5).extrude(V(0,-58-(F-5),0))
edges=[e for e in blank.Edges if e.BoundBox.YLength<1e-6 and abs(e.BoundBox.YMin-(F-5))<1e-6]
body=blank.makeFillet(2,edges).cut(xzface(inner,F).extrude(V(0,90,0)))
# Local top-open R3 pockets give the two stock rear nuts flat seats. They
# retain at least5mm outer wall;no rear-corner nut is left floating on a radius.
for xx in (-27,5):
 body=body.cut(xzface(rounded(xx,-157.5,22,18.5,3),-74).extrude(V(0,17,0)))
side_rot=A.Rotation(V(0,0,1),V(0,1,0),V(-1,0,0),'ZXY')
cap=poly([(-38,-58),(-18,-75),(60,-75),(60,10),(-38,10)]).extrude(V(0,0,100));cap.Placement=A.Placement(V(50,0,0),side_rot);body=body.cut(cap)
for z,h in [(-85.85,10),(-29.7,3)]:
 for x in (-16,16):
  body=body.fuse(cyl(5,h+1,(x,F-1,z),(0,1,0)))
  body=body.cut(cyl(2.5 if h==3 else 2.4,40,(x,F-9,z),(0,1,0)))
  body=body.cut(cyl(4,1,(x,F-5,z),(0,1,0)))
# The coil bears on the cover beside the continuous left rim. Two local
# cover screws give a27mm span. No internal ledge or undercut is machined.
x,z=P['drawbolt_xz_mm']
for xx in (-15,15):body=body.cut(cyl(4,10,(xx,-63.5,-166.5)))
# Existing motor clearance,one conduit and front service opening remain.
body=body.cut(cyl(20,83,(0,CY+7,-151)))
body=body.cut(cyl(8.25,20,(0,-100,-166.5))).cut(cyl(15,5.1,(0,-100,-162.5)))
body=body.cut(cyl(12.7,12,(0,CY,20))).cut(cyl(15.5,7,(0,CY,20)))
cover_xy=[(-33,-118.5),(28,-118.5),(-27,22),(22,22),(-33,-70),(-33,-43)];taps=[]
def top(zz):return -58 if zz<=-38 else (-75 if zz>=-18 else -58-(zz+38)*17/20)
for xx,zz in cover_xy:
 yy=top(zz);body=body.fuse(cyl(5,12,(xx,yy-12,zz),(0,1,0))).cut(cyl(2,11,(xx,yy-11,zz),(0,1,0)))
 taps.append(dict(part='R01_body',x=xx,y=yy,z=zz,axis=[0,-1,0],thread='M4x0.7',usable_depth_mm=9.5))
body=body.removeSplitter()
section=poly([(-165.5,-58),(-38,-58),(-18,-75),(29,-75),(29,-72),(-18,-72),(-38,-55),(-165.5,-55)]).extrude(V(0,0,71));section.Placement=A.Placement(V(33,0,0),side_rot)
cover=section.common(xzface(outer,-130).extrude(V(0,100,0)))
cover=cover.cut(xzface(rounded(-28,-17,56,34,6),-135).extrude(V(0,120,0)))
cover=cover.cut(cyl(4.25,20,(x,-70,z),(0,1,0)))
for xx,zz in cover_xy:
 yy=top(zz);cover=cover.cut(cyl(2.4,12,(xx,yy-2,zz),(0,1,0))).cut(Part.makeCone(2.4,4.55,2.15,V(xx,yy+.85,zz),V(0,1,0)))
cover=cover.removeSplitter()
for xx,zz in cover_xy[-2:]:
 yy=top(zz);sh=cyl(2,10,(xx,yy-7,zz),(0,1,0)).fuse(Part.makeCone(2,4.48,2.48,V(xx,yy+.52,zz),V(0,1,0)))
 add('R_cover_local_M4_'+str(zz),sh,sku='M4x10 ISO10642 A2',note='Local spring-cover fastener;3mm cover and9.5mm usable body thread. Cover is load-bearing here.')
# Stock GN237:h3=6.5 from outer/front face to pin axis,h2=6 leaf.
# Therefore the axis is0.5mm beyond the mounting/back face,not6.5mm.
# h1=11.5 from front face to far barrel envelope. Cast fillets simplified.
H=V(*P['rear_hinge_axis_mm']);leaf_back=H.z-6.5;leaf_front=H.z-.5
upper=Part.makeBox(50,20,6,V(-25,H.y+5,leaf_back));lower=Part.makeBox(50,20,6,V(-25,H.y-25,leaf_back))
for i in range(5):
 sh=cyl(5,9.8,(-25+i*10+.1,H.y,H.z),(1,0,0)).cut(cyl(3.05,10,(-25+i*10,H.y,H.z),(1,0,0)))
 # Tangent straps overlap the rolled part,keeping each supplier leaf one solid.
 strap=Part.makeBox(9.8,5,6,V(-25+i*10+.1,H.y if i%2==0 else H.y-5,leaf_back))
 if i%2==0:upper=upper.fuse(sh).fuse(strap)
 else:lower=lower.fuse(sh).fuse(strap)
for xx in (-15,15):
 upper=upper.cut(cyl(3.2,8,(xx,H.y+15,leaf_back-1))).cut(Part.makeCone(6,3.2,2.8,V(xx,H.y+15,leaf_back)))
 lower=lower.cut(cyl(3.2,8,(xx,H.y-15,leaf_back-1))).cut(Part.makeCone(6,3.2,2.8,V(xx,H.y-15,leaf_back)))
upper=upper.cut(cyl(3.05,52,(-26,H.y,H.z),(1,0,0)))
lower=lower.cut(cyl(3.05,52,(-26,H.y,H.z),(1,0,0)))
upper=upper.removeSplitter();lower=lower.removeSplitter();upper.rotate(H,V(1,0,0),-3)
add('Stock_rear_hinge_fixed_leaf',upper,'adapter',False,'GN237-AL-50-50-A-EL','Purchased50x50 natural-anodized aluminum hinge;6mm leaf,6mmSS pin,6.4holes30x30. Fixed leaf tilted3deg so normal/release stays within180deg.',(.63,.66,.68))
add('Stock_rear_hinge_moving_leaf',lower,'follower',True,'included hinge','Moving stock leaf bolts directly to8mm rear wall;two8mm clearance holes and stock M6nuts. No enclosure bearing fit.',(.63,.66,.68))
add('Stock_rear_hinge_pin',cyl(3,51,(-25.5,H.y,H.z),(1,0,0)),'adapter',False,'included riveted hinge pin','Stock riveted retention;not a custom pin. End rivet shape simplified.')
# One bent steel rear plate supports the fixed hinge leaf. Exact circular bend.
t=P['sheet_thickness_mm'];tilt=math.radians(3);normal=(math.cos(tilt),math.sin(tilt));direction=(math.sin(tilt),-math.cos(tilt))
ym=-P['tube_od']/2-t/2;corner_z=H.z+(-.5+t/2-(ym-H.y)*math.sin(tilt))/math.cos(tilt)
turn=math.radians(93);rm=1.5*t;run=rm*math.tan(turn/2);cc=(corner_z+run,ym-rm)
def arcpt(rad,theta):return (cc[0]+rad*math.cos(theta),cc[1]+rad*math.sin(theta))
def pv(p):return V(-P['rear_hanger_width_mm']/2,p[1],p[0])
a0=math.pi/2;a1=a0+turn
ro=2*t;ri=t
co=(corner_z+(ym+41.5)*math.tan(tilt),-41.5)
ends=[(co[0]-t/2*normal[0],co[1]-t/2*normal[1]),(co[0]+t/2*normal[0],co[1]+t/2*normal[1])]
front=-137
seq=[Part.makeLine(pv((front,ym+t/2)),pv(arcpt(ro,a0))),Part.Arc(pv(arcpt(ro,a0)),pv(arcpt(ro,(a0+a1)/2)),pv(arcpt(ro,a1))).toShape(),Part.makeLine(pv(arcpt(ro,a1)),pv(ends[0])),Part.makeLine(pv(ends[0]),pv(ends[1])),Part.makeLine(pv(ends[1]),pv(arcpt(ri,a1))),Part.Arc(pv(arcpt(ri,a1)),pv(arcpt(ri,(a0+a1)/2)),pv(arcpt(ri,a0))).toShape(),Part.makeLine(pv(arcpt(ri,a0)),pv((front,ym-t/2))),Part.makeLine(pv((front,ym-t/2)),pv((front,ym+t/2)))]
hanger=Part.Face(Part.Wire(seq)).extrude(V(P['rear_hanger_width_mm'],0,0))
for xx in (-17.4625,17.4625):hanger=hanger.cut(cyl(3.75,15,(xx,-24,-148.5),(0,1,0)))
# Clip the front central edge away from the existing swivel pad.
hanger=hanger.cut(Part.makeBox(40,15,5,V(-20,-22,-142)))
hn=A.Rotation(V(1,0,0),-3).multVec(V(0,0,1))
for xx in (-15,15):
 pt=H+A.Rotation(V(1,0,0),-3).multVec(V(xx,15,-.5))
 hanger=hanger.cut(cyl(4,12,tuple(pt-hn*2),tuple(hn)))
hanger=hanger.removeSplitter()
# Stock U-bolt contacts the tube crown and clamps the bent plate underneath.
r=17.4625;cy=-.6;cz=-148.5
path=Part.Wire([Part.Arc(V(-r,cy,cz),V(0,cy+r,cz),V(r,cy,cz)).toShape()]);prof=Part.Wire([Part.makeCircle(3.175,V(-r,cy,cz),V(0,1,0))]);ub=path.makePipeShell([prof],True,False)
# C is measured from outside crown to thread ends in the manufacturer drawing.
end=cy+r+3.175-57.15
for xx in (-r,r):ub=ub.fuse(cyl(3.175,cy-end,(xx,end,cz),(0,1,0)))
add('Rear_U_bolt',ub.removeSplitter(),'adapter',False,'National N222-422','Stock1/4x1-1/8x2-1/4 stainless U-bolt;included nuts. No clamp-boss thread depth assumption.')
for xx in (-r,r):
 add('Rear_U_nut_'+str(xx),nut(xx,ym-t/2,cz,11.1125,5.56,(0,-1,0),3.175),'adapter',False,'included1/4-20 nut','Nut bears directly on3.175mm steel;no extra spacer/washer. U-bolt grip/torque needs installed acceptance.')
# Three flat/sheet parts replace both machined drops and the precision spring seats.
front_plate=xzface(rounded(-38,-65,66,45,3),-30-t).extrude(V(0,t,0))
for xx in (-22,22):front_plate=front_plate.cut(cyl(2.4,7,(xx,-36,-36),(0,1,0)))
front_plate=front_plate.cut(cyl(2.75,8,(x,-36,z),(0,1,0)))
keeper=xzface(rounded(-28,-42,56,22,2),-26).extrude(V(0,t,0))
for xx in (-22,22):keeper=keeper.cut(cyl(2.4,7,(xx,-27,-36),(0,1,0)))
for xx in (-22,22):
 bolt=cyl(2,20,(xx,-30-t,-36),(0,1,0)).fuse(cyl(3.5,4,(xx,-34-t,-36),(0,1,0)))
 add('Front_capture_M4_'+str(xx),bolt,'adapter',False,'M4x20 ISO4762 stainless','Same length as motor screws;3-5mm existing strap thickness acceptance and full nut engagement.')
 add('Front_capture_nut_'+str(xx),nut(xx,-26+t,-36,7,3.2,hole=2),'adapter',False,'DIN934 M4 stainless')
# Fully threaded stock screw and adjustable lower nut. No hidden shaft lengths.
add('Front_drawbolt',cyl(2.5,70,(x,-100,z),(0,1,0)).fuse(nut(x,-30,z,8,3.5,hole=0.01)),'adapter',False,'M5x70 DIN933 fully threaded A2','Head bears on lower jaw;adjust lower nut with head held. Stock full-thread hex bolt,not custom-cut rod. Thread helix omitted.')
bottom=P['spring_bottom_y_mm'];wt=P['spring_washer_thickness_mm']
add('Spring_bottom_washer',washer(7.5,2.65,wt,(x,bottom-wt,z)),'adapter',False,'DIN9021 M5 A2 15ODx1.2')
add('Spring_adjust_locknut',nut(x,bottom-wt,z,8,6,(0,-1,0)),'adapter',False,'DIN980 M5 all-metal locknut','Conservative6mm height acceptance envelope;set22.5mm installed spring length initially. Actual preload/traction must be measured.')
add('Spring_stop_sleeve',washer(4,2.65,20,(x,bottom,z)),'adapter',False,'RAF M0609-5-SS','20x8x5.3 purchasedSS spacer inside10.5ID coil. Fixed stop prevents coil over-compression;not a pivot bushing.')
coil,upper_washer,length=spring_parts(P)
add('Front_compression_spring',coil,'spring',False,'McMaster2006N318','302SS33free,14.5OD,10.5ID,2wire,12.9N/mm reference. Helix/ground transitions illustrative;envelope dimensions/catalog limits govern.',(.49,.52,.54))
add('Spring_top_washer',upper_washer,'spring',False,'DIN9021 M5 A2 15ODx1.2','Floating upper washer bears on cover underside beside left rim;slides on clearance draw-bolt as enclosure rocks.')
# All hinge mounting hardware is purchased. Holes in custom parts are deliberately loose.
for xx in (-15,15):
 rf=A.Rotation(V(1,0,0),-3);pt=H+rf.multVec(V(xx,15,-6.5));u=hn
 head=Part.makeCone(5.965,3,2.965,pt,hn);sh=cyl(3,16,tuple(pt),tuple(hn)).fuse(head)
 add('Hinge_fixed_M6_'+str(xx),sh,'adapter',False,'M6x16 DIN7991 A2')
 seat=pt+hn*(6+t)
 add('Hinge_fixed_nut_'+str(xx),nut(*tuple(seat),10,3.2,tuple(u),3),'adapter',False,'DIN439 M6 A2','Thin stock nut and M6x16 screw clear the U-bolt legs;use specified removable threadlocker.')
 pt=V(xx,-63.5,H.z-6.5);sh=cyl(3,25,tuple(pt)).fuse(Part.makeCone(5.965,3,2.965,pt))
 add('Hinge_moving_M6_'+str(xx),sh,'follower',True,'M6x25 DIN7991 A2','Stock countersunk screws seat in stock hinge;8mm body holes and stock nuts avoid paired hole-location fits.')
 add('Hinge_moving_nut_'+str(xx),nut(xx,-63.5,-157.5,10,5,(0,0,1),3),sku='DIN934 M6 A2')
# Custom manifest: 3 machined + 2 flat-cut + 1 bent sheet (no machined pivot parts).
custom=[('Machined_body',body,'R01_body','6061-T6','CNC milling',True),('Machined_cover',cover,'R02_cover','6061-T6','CNC milling',True),('Rear_bent_hanger',hanger,'R03_rear_hanger','304 stainless','Laser cutting + one bend',False),('Front_capture_plate',front_plate,'R04_front_plate','6061-T6','Flat laser cutting',False),('Front_capture_keeper',keeper,'R05_keeper','6061-T6','Flat laser cutting',False)]
manifest=[]
for name,sh,id,mat,process,moving in custom:
 assert sh.isValid() and len(sh.Solids)==1,(name,sh.isValid(),len(sh.Solids))
 add(name,sh,'follower' if moving else 'adapter',moving,id,process+';seeMANUFACTURING.md')
 sh.exportStep(str(R/'machining'/f'{id}.step'));sh.exportStep(str(R/'machining'/f'{id}_finished_reference.step'))
 b=sh.BoundBox;manifest.append(dict(id=id,name=name,quantity=1,material=mat,process=process,quote_step=id+'.step',finished_reference=id+'_finished_reference.step',volume_mm3=sh.Volume,mass_g=sh.Volume*(.0079 if mat=='304 stainless' else .0027),dimensions_mm=[b.XLength,b.YLength,b.ZLength]))
for q in items:
 sh=q['base'].copy()
 if q['group'] in ('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 q['ob'].Shape=sh
 if A.GuiUp:q['ob'].ViewObject.ShapeColor=q['color']
for role in set(q['group'] for q in items):
 g=doc.addObject('App::DocumentObjectGroup','Group_'+role)
 for q in items:
  if q['group']==role:g.addObject(q['ob'])
doc.recompute();native=R/'cad/transom_hanger_rev_r2.FCStd';doc.saveAs(str(native));Part.export([q['ob'] for q in items if q['group']!='glazing'],str(R/'cad/transom_hanger_rev_r2.step'))
def mesh(sh):
 m=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.4,AngularDeflection=.3,Relative=False);v,f=m.Topology
 return dict(vertices=[[round(c,4) for c in pp] for pp in v],faces=[list(t) for t in f])
parts=[{k:q[k] for k in ('name','group','spring_moving','sku','note','color','opacity')}|mesh(q['base']) for q in items if q['group']!='dynamic']
parts.append(dict(name='R_body_cutaway',group='follower',spring_moving=True,sku='DISPLAY ONLY',note='Virtual side section;not a cut in the delivered housing.',color=[.72,.75,.76],opacity=1,**mesh(body.cut(Part.makeBox(7,100,230,V(-39,F+1,-180))))))
P['spring_nominal_length_mm']=length
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
(R/'machining/manifest.json').write_text(json.dumps(dict(revision='R2',native_file='cad/transom_hanger_rev_r2.FCStd',assembly_step='cad/transom_hanger_rev_r2.step',parts=manifest,tapping=taps,units='mm',manufacturing_release=False),indent=2)+'\n')
(R/'output/build_report.json').write_text(json.dumps(dict(baseline_sha256=sha,native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),removed_parts=removed,component_groups=len(items),custom_parts=len(manifest),machined_parts=2,sheet_parts=3,custom_mass_g=sum(p['mass_g'] for p in manifest),manufacturing_release=False),indent=2)+'\n')
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==sha
print('Built R2:',len(items),'components;five custom pieces,only two machined;stock shaft;spring length',length,flush=True)
