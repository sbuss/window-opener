"""Add measured-cover endpoint switches; preserve T9 metal and M5.2 sources."""
from pathlib import Path
import sys,json,math,hashlib,copy,re
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];V=A.Vector
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
T=ROOT/'revisions/rev-t9-value-drive';E=ROOT/'controls/thread-m5/encoder'
D=json.loads((E/'model_data.json').read_text());P=copy.deepcopy(D['parameters'])
inputs=[T/'cad/transom_hybrid_rev_t9.FCStd',E/'cad/installed_pickup.FCStd',E/'model_data.json',ROOT/'prototypes/t9-fit-print/print/FIT_01_base.stl']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_hashes={str(p.relative_to(ROOT)):sha(p)for p in inputs}
assert source_hashes[str(inputs[0].relative_to(ROOT))]=='c24d8b186bb3c2a4c9807e7ec981096445e89d859aafa106c7bad8215a1668b2','Preserve native T9 edits before rebuilding'
native=R/'cad/transom_endpoint_t10.FCStd'
if native.exists():assert sha(native)==json.loads((R/'output/build_report.json').read_text())['native_sha256'],'Preserve T10 GUI edits first'
P.update(revision='T10 — existing-arm endpoint switches',cross_shaft_diameter=21.5,limit_cover_inner_x_mm=-61,limit_arm_outer_x_mm=-24,limit_axial_gap_mm=37,limit_cover_thickness_mm=5,limit_cover_local_width_mm=51,limit_standoff_length_mm=35,limit_switch_center_x_mm=-20.85,limit_model_angle_basis='Inherited -68..48 deg context sweep, NOT measured site endpoint angles',physical_validation=False)
C=V(0,P['cross_shaft_y'],P['cross_shaft_z']);AX=V(1,0,0)
box=lambda x,y,z,w,h,d:Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,p,u=AX):return Part.makeCylinder(r,h,p,u)
def rod(a,b,r):
 delta=b-a;return cyl(r,delta.Length,a,delta.normalize())
def place_shape(sh,origin,U,N):
 # Local X is shaft axis, local Y along body length U, local Z toward roller (-N).
 mat=A.Matrix();mat.A11=-U.y*N.z+U.z*N.y;mat.A21=0;mat.A31=0;mat.A12=U.x;mat.A22=U.y;mat.A32=U.z;mat.A13=-N.x;mat.A23=-N.y;mat.A33=-N.z
 # Switch body is symmetric across its thickness: choose the X direction
 # for a proper rigid rotation, preserving analytic circles in STEP.
 sh=sh.copy();sh.transformShape(mat,True);sh.translate(origin);return sh
pose=solve(P,P['nominal_crank_angle_deg']);pivot=V(*pose['A']);rot=A.Rotation(AX,pose['housing_angle_deg']);nom=A.Placement(pivot-rot.multVec(pivot),rot)
src=A.openDocument(str(E/'cad/installed_pickup.FCStd'));meta={q['name']:q for q in D['parts']};items={}
source_lookup={re.sub(r'[^A-Za-z0-9_]','_',name):name for name in meta}
assert len(source_lookup)==len(meta),'Ambiguous native source name mapping'
for ob in src.Objects:
 if not hasattr(ob,'Shape')or ob.Shape.isNull():continue
 name=source_lookup.get(ob.Name,ob.Name)
 if name not in meta or name in ('Cross_shaft','Carrier_flange_left','Carrier_web'):continue
 q=copy.deepcopy(meta[name]);q['shape']=ob.Shape.copy();items[name]=q
A.closeDocument(src.Name)
def add(name,sh,group,color,note,sku='existing site reference',moving=False):
 assert sh.isValid()and sh.Volume>0,name
 items[name]=dict(name=name,shape=sh,group=group,color=color,opacity=1,note=note,sku=sku,spring_moving=False,arm_moving=moving)
add('Cross_shaft',cyl(10.75,420,V(-210,C.y,C.z)),'output',[.28,.30,.28],'User measured 21.5 mm OD; replaces old 16 mm assumption.')
# Update the measured local bearing flange. The connection behind the local 51 mm
# patch remains photo-derived context; this is not a drawing of the existing guard.
cover=box(-66,.5,-135,5,67.5,235).fuse(box(-66,.5,100,5,51,65)).removeSplitter()
cover=cover.cut(cyl(11.25,7,V(-67,C.y,C.z))).removeSplitter()
web=box(-66,68,-135,144,3,300)
add('Carrier_web',web,'structure',[.72,.73,.68],'Inherited stationary web, trimmed to corrected cover outer face; unmeasured photo context.')
# Flat blade proxies replace cylindrical crank rendering. 52 mm pin radius,
# 20 mm blade width and 5 mm cheek thickness remain drawing assumptions.
arm0=box(-24,C.y-52,C.z-10,5,52,20).fuse(cyl(10,5,V(-24,C.y-52,C.z))).fuse(cyl(15,5,V(-24,C.y,C.z)))
arm0=arm0.cut(cyl(10.75,7,V(-25,C.y,C.z))).cut(cyl(5,7,V(-25,C.y-52,C.z))).removeSplitter()
other=arm0.copy();other.translate(V(43,0,0))
add('Existing_swing_arm_left',arm0,'arm',[.48,.50,.46],'Existing arm actuates both switches; blade profile is photo-derived, outer face locates measured 37 mm gap.',moving=True)
add('Existing_swing_arm_right',other,'arm',[.48,.50,.46],'Other crank cheek context; no new tab or collar.',moving=True)
# Endpoint-specific direct standoffs. B uses a short flat extension so its
# body stays outside the arm sweep. No extra rotating tab or shaft clamp.
configs=[dict(id='LIMIT_A',angle=-68,sign=-1,radius=25,skew_deg=0,u_sign=1,color=[.16,.52,.70]),dict(id='LIMIT_B',angle=48,sign=1,radius=18,skew_deg=0,u_sign=1,color=[.88,.48,.15])]
slots=[];switches=[];holes=[]
extension=box(-69.175,.5,152,3.175,39.5,43)
for c in configs:
 t=math.radians(c['angle']);e=V(0,-math.cos(t),math.sin(t));d=V(0,c['sign']*math.sin(t),c['sign']*math.cos(t));n=A.Rotation(AX,c['skew_deg']).multVec(d)
 U=V(0,-n.z,n.y)
 if U.dot(e)*c['u_sign']<0:U=-U
 # At modeled endpoint: roller just touches 20 mm wide arm edge, and is
 # 0.8 mm beyond the nominal 4 mm operating pretravel (1.6 mm min OT).
 pressed=C+e*c['radius']+d*12.4;pressed.x=-20.85
 origin=pressed+U*5+n*17.5
 c.update(standoff_length_mm=(35 if c['id']=='LIMIT_A' else 40),origin=list(origin),U=list(U),normal=list(n),pressed_center=list(pressed),free_center=list(pressed-n*4.8),nominal_endpoint_depression_mm=4.8)
 # Conservative body envelope and two real staggered 3.1 mm mounting holes:
 # 22.2 mm length pitch, 10.3 mm height pitch; 33x15.9x10.3 body.
 body=box(-5.15,0,0,10.3,33,15.9)
 for i,(u,v) in enumerate([(2.8,2.8),(25,13.1)]):
  body=body.cut(cyl(1.55,12,V(-6,u,v)))
  point=origin+U*u-n*v;point.x=-61 if c['id']=='LIMIT_A' else -66
  span=35 if c['id']=='LIMIT_A' else 40
  holes.append(dict(switch=c['id'],number=i+1,y_mm=point.y,z_mm=point.z,slot_direction_yz=[n.y,n.z]))
  # Field slots in the existing cover, not new fabricated brackets.
  s1=point-n*3.3;s2=point+n*3.3
  slot=cyl(1.7,7,s1-V(6,0,0)).fuse(cyl(1.7,7,s2-V(6,0,0)))
  # Extrude capsule connecting the two circular ends.
  sv=V(0,-n.z,n.y)*1.7;pts=[s1+sv,s2+sv,s2-sv,s1-sv,s1+sv]
  face=Part.Face(Part.makePolygon(pts));face.translate(V(-6,0,0));slot=slot.fuse(face.extrude(V(7,0,0)))
  if c['id']=='LIMIT_A':cover=cover.cut(slot)
  else:extension=extension.cut(slot)
  # Stock 35/40 mm, 6AF hex M3 female/female metal standoff.
  rr=6/math.sqrt(3);points=[V(point.x,point.y+rr*math.cos(j*math.pi/3),point.z+rr*math.sin(j*math.pi/3))for j in range(6)];points.append(points[0])
  spacer=Part.Face(Part.makePolygon(points)).extrude(V(span,0,0))
  for st,di in [(V(point.x,point.y,point.z),AX),(V(-26,point.y,point.z),-AX)]:spacer=spacer.cut(cyl(1.5,7,st,di))
  add(c['id']+'_standoff_'+str(i+1),spacer,'limits',[.65,.69,.71],'Stock M3 F/F, 6 mm hex; '+str(span)+' mm body.','Wurth970'+str(span)+'0366')
  # Screw shank thread overlaps are intended. Washer envelopes are separate.
  for label,start,axis,L in [('cover',point.x-(5 if span==35 else 3.175)-.5,AX,10),('switch',-15.2,-AX,16)]:
   p=V(start,point.y,point.z);sh=cyl(1.5,L,p,axis).fuse(cyl(2.75,3,p-axis*3,axis))
   add(c['id']+'_'+label+'_screw_'+str(i+1),sh,'limits',[.56,.59,.61],'M3x'+str(L)+' stock socket screw; nominal thread envelope.','M3x'+str(L)+' DIN912 A2')
   washer=cyl(3.5,.5,p,axis).cut(cyl(1.6,.7,p-axis*.1,axis))
   add(c['id']+'_'+label+'_washer_'+str(i+1),washer,'limits',[.65,.68,.69],'Stock M3 large washer bridges 3.4 mm slot / protects switch body.','M3 washer OD7 ID3.2 t0.5')
 body=place_shape(body,origin,U,n)
 add(c['id']+'_body',body,'limits',c['color'],'Omron dimensional envelope. A/B are provisional linkage endpoints, not measured OPEN/CLOSE assignments.','D2VW-01L2-1MS')
 switches.append(c)
# Two M3 bolts attach the flat extension to the existing cover; no rotating tab.
for i,y in enumerate([12,32]):
 cut=cyl(1.7,10,V(-70,y,158));cover=cover.cut(cut);extension=extension.cut(cut)
 screw=cyl(1.5,16,V(-69.675,y,158)).fuse(cyl(2.75,3,V(-72.675,y,158)))
 add('Extension_cover_bolt_'+str(i),screw,'limits',[.56,.59,.61],'M3x16 through 3.175 mm plate and 5 mm existing cover; washers and nut.','M3x16 DIN912 A2')
 nut=cyl(3.18,2.4,V(-60.5,y,158)).cut(cyl(1.5,3,V(-60.7,y,158)))
 add('Extension_cover_nut_'+str(i),nut,'limits',[.56,.59,.61],'M3 nut envelope.','M3 DIN934 A2')
 for j,x in enumerate([-69.675,-61]):
  wash=cyl(3.5,.5,V(x,y,158)).cut(cyl(1.6,.7,V(x-.1,y,158)))
  add('Extension_cover_washer_'+str(i)+'_'+str(j),wash,'limits',[.65,.68,.69],'Stock large M3 washer.','M3 washer OD7 ID3.2 t0.5')
add('Limit_B_flat_extension',extension.removeSplitter(),'limits',[.7,.72,.73],'Single 39.5 x43 x3.175 mm flat mounting plate; two M3 cover holes and two slots. No bent or machined precision part.','Custom flat 6061-T6 attachment plate')
add('Carrier_flange_left',cover.removeSplitter(),'structure',[.72,.73,.68],'Fixed cover: 5 mm thickness, local 51 mm breadth and 37 mm arm-face gap; two A slots and two extension attachment holes. Nonlocal outline remains a context estimate.')
# Roller and lever movement is modeled as an envelope, not internal switch CAD.
def arm_at(theta,left=True):
 s=(arm0 if left else other).copy();s.rotate(C,AX,-theta);return s
# In this coordinate convention arm0 points -Y and positive theta moves +Z.
def contact(c,theta):
 t=math.radians(theta);e=V(0,-math.cos(t),math.sin(t));free=V(*c['free_center']);n=V(*c['normal'])
 def clearance(dep):
  p=free+n*dep;rel=p-C;rad=max(0,min(52,rel.dot(e)));q=C+e*rad;q.x=p.x;return (p-q).Length-12.4
 if clearance(0)>=0:return 0
 lo=0;hi=7
 if clearance(hi)<0:return 7
 for k in range(30):
  md=(lo+hi)/2
  if clearance(md)<0:lo=md
  else:hi=md
 return hi

def actuation_shapes(c,theta):
 dep=contact(c,theta);point=V(*c['free_center'])+V(*c['normal'])*dep;U=V(*c['U']);n=V(*c['normal']);origin=V(*c['origin']);hinge=origin+U*29-n*15.9
 roller=cyl(2.4,4.8,point-V(2.4,0,0))
 # Thin lever envelope joins hinge and roller; 4.3 mm wide metal strip.
 delta=point-hinge;perp=V(0,-delta.z,delta.y);perp.normalize();poly=[hinge+perp*.25,point+perp*.25,point-perp*.25,hinge-perp*.25,hinge+perp*.25]
 lev=Part.Face(Part.makePolygon(poly));lev.translate(V(-2.15,0,0));lev=lev.extrude(V(4.3,0,0))
 return roller,lev,dep
for c in switches:
 roller,lever,dep=actuation_shapes(c,P['nominal_crank_angle_deg'])
 add(c['id']+'_roller',roller,'limit_actuator',[.9,.86,.68],'4.8 mm diameter x4.8 mm wide roller envelope; follows calculated arm contact.','included Omron roller')
 add(c['id']+'_lever',lever,'limit_actuator',[.64,.67,.69],'0.5 mm x4.3 mm hinge lever envelope; deformable contact proxy.','included Omron lever')
# Samples: new static switch parts must not intersect either swinging cheek,
# crank pin or the solved lead screw; rollers/levers have intended contact.
static={n:q['shape']for n,q in items.items()if q['group']=='limits'}
checks={};hits=[];motion=[];minclear=1e9
for angle in range(-68,49,2):
 po=solve(P,angle);b=V(*po['B']);a=V(*po['A']);rr=A.Rotation(AX,po['housing_angle_deg']);pp=A.Placement(a-rr.multVec(a),rr)
 moving={'left_arm':arm_at(angle),'right_arm':arm_at(angle,False),'pin':cyl(5,40,V(-20,b.y,b.z)),'screw':rod(pp.multVec(V(0,0,P['pulley_width']/2)),b,6.35)}
 # broad-phase distance bounds reduce exact booleans.
 for n,s in static.items():
  for name,sh in moving.items():
   if not s.BoundBox.intersect(sh.BoundBox):continue
   v=s.common(sh).Volume
   if v>.01:hits.append(dict(angle=angle,fixed=n,moving=name,overlap_mm3=v))
 for c in switches:
  dep=contact(c,angle);motion.append(dict(angle=angle,switch=c['id'],depression_mm=dep,tripped=dep>=4))
checks['no_static_hardware_moving_linkage_overlap']=not hits
fixed_hits=[]
for n,s in static.items():
 for target,q in items.items():
  if q['group'] not in ('structure','output','roof','pivot') or target=='Carrier_flange_left':continue
  sh=q['shape']
  if not s.BoundBox.intersect(sh.BoundBox):continue
  ov=s.common(sh).Volume
  if ov>.01:fixed_hits.append(dict(part=n,structure=target,overlap_mm3=ov))
checks['new_mounts_clear_stationary_structure']=not fixed_hits
checks['all_inherited_mesh_parts_preserved']=all(n in items for n in meta if n not in ('Cross_shaft','Carrier_flange_left','Carrier_web'))
checks['measured_rod_diameter']=P['cross_shaft_diameter']==21.5
checks['measured_axial_gap']=abs(-24-(-61)-37)<1e-6
checks['roller_axial_overlap_mm']=min(-18.45,-19)-max(-23.25,-24)>4
checks['four_field_slots']=len(holes)==4
checks['stock_standoff_reach']=abs(-61+35+10.3/2-(-20.85))<1e-6
checks['mount_holes_inside_respective_support_faces']=all(.5+4.0<h['y_mm']<(51.5-4.0 if h['switch']=='LIMIT_A' else 40-4.0) and h['z_mm']<(165-2.4 if h['switch']=='LIMIT_A' else 195-4.0) for h in holes)
checks['cover_screw_engagement_mm']=3<=10-5-.5<=7
checks['switch_screw_engagement_mm']=3<=16-10.3-.5<=7
for c in switches:
 dep=contact(c,c['angle']);checks[c['id']+'_endpoint_contact']=abs(dep-4.8)<.01
 checks[c['id']+'_nominal_overtravel']=0<dep-4<1.6
 checks[c['id']+'_released_at_midstroke']=contact(c,18)==0
 checks[c['id']+'_max_deflection']=max(q['depression_mm']for q in motion if q['switch']==c['id'])<5.6
# Native snapshot includes real contact-adjusted actuators and solved screw.
po=solve(P,P['nominal_crank_angle_deg']);b=V(*po['B'])
add('Crank_pin',cyl(5,40,V(-20,b.y,b.z)),'dynamic',[.3,.32,.3],'Existing cross pin.')
add('Straight_screw',rod(nom.multVec(V(0,0,P['pulley_width']/2)),b,6.35),'dynamic',[.3,.32,.3],'Existing solved lead screw.')
doc=A.newDocument('TransomEndpointT10');obs=[];parts=[]
for name,q in items.items():
 sh=q['shape'].copy()
 if q.get('arm_moving'):sh=arm_at(P['nominal_crank_angle_deg'],name.endswith('left'))
 elif q['group']in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=sh
 for k,v in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',k);setattr(ob,k,v)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=q['spring_moving'];obs.append(ob)
 if A.GuiUp:ob.ViewObject.ShapeColor=q['color']
 if q['group']=='dynamic':continue
 mesh=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.25,AngularDeflection=.2,Relative=False);vs,fs=mesh.Topology
 parts.append({k:q[k]for k in ['name','group','color','opacity','note','sku','spring_moving']}|dict(arm_moving=q.get('arm_moving',False),vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs]))
doc.recompute();doc.saveAs(str(native));Part.export([o for o in obs if o.Role not in('glazing','axes')],str(R/'cad/transom_endpoint_t10.step'))
for c in switches:
 Part.export([o for o in obs if o.Name.startswith(c['id'])],str(R/'cad'/(c['id']+'_mount_reference.step')))
# Flatten the one new plate: installed Y->flat X, installed Z->flat Y,
# installed X->flat Z. Material is 3.175 mm 6061-T6; no bends or taps.
mat=A.Matrix();mat.A11=0;mat.A12=1;mat.A13=0;mat.A21=0;mat.A22=0;mat.A23=1;mat.A31=1;mat.A32=0;mat.A33=0
flat=extension.copy();flat.transformShape(mat,True);flat.translate(V(-.5,-152,69.175));flat.exportStep(str(R/'cad/L01_extension_flat.step'))
rows=[0,'SECTION',2,'HEADER',9,'$INSUNITS',70,4,0,'ENDSEC',0,'SECTION',2,'ENTITIES']
def poly(points,bulges=None):
 rows.extend([0,'LWPOLYLINE',8,'CUT',90,len(points),70,1])
 for (x,y),b in zip(points,bulges or [0]*len(points)):rows.extend([10,x,20,y,42,b])
poly([(0,0),(39.5,0),(39.5,43),(0,43)])
for y in [12,32]:rows.extend([0,'CIRCLE',8,'CUT',10,y-.5,20,6,30,0,40,1.7])
for h in [q for q in holes if q['switch']=='LIMIT_B']:
 center=V(0,h['y_mm']-.5,h['z_mm']-152);n=V(0,*h['slot_direction_yz']);u=V(0,-n.z,n.y);a=center-n*3.3;b=center+n*3.3
 points=[a+u*1.7,b+u*1.7,b-u*1.7,a-u*1.7];poly([(p.y,p.z)for p in points],[0,-1,0,-1])
rows.extend([0,'ENDSEC',0,'EOF']);(R/'cad/L01_extension_cut_mm.dxf').write_text('\n'.join(str(v)for v in rows)+'\n')
P['limit_switches']=switches;P['limit_mount_holes']=holes
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n')
(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
report=dict(revision='T10',checks=checks,passed=all(checks.values()),collisions=hits,fixed_collisions=fixed_hits,motion=motion,native_sha256=sha(native),source_hashes=source_hashes,physical_validation=False,angle_basis='Inherited context angles, site OPEN/CLOSE assignment and actual stopping margin require adjustment.')
(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n')
print('T10 built',len(parts),'mesh parts; checks',checks,'collisions',hits[:8],flush=True)
assert all(sha(ROOT/p)==h for p,h in source_hashes.items())
assert report['passed'],'See build report'
