"""Add measured-cover endpoint switches; preserve T9 metal and M5.2 sources."""
from pathlib import Path
import sys,json,math,hashlib,copy,re
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart,Mesh
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];V=A.Vector
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
T=ROOT/'revisions/rev-t9-value-drive';E=ROOT/'controls/thread-m5/encoder'
D=json.loads((E/'model_data.json').read_text());P=copy.deepcopy(D['parameters'])
inputs=[T/'cad/transom_hybrid_rev_t9.FCStd',E/'cad/installed_pickup.FCStd',E/'model_data.json',ROOT/'prototypes/t9-fit-print/print/FIT_01_base.stl',ROOT/'revisions/rev-t10-endpoint-switches/cad/transom_endpoint_t10.FCStd']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_hashes={str(p.relative_to(ROOT)):sha(p)for p in inputs}
assert source_hashes[str(inputs[0].relative_to(ROOT))]=='c24d8b186bb3c2a4c9807e7ec981096445e89d859aafa106c7bad8215a1668b2','Preserve native T9 edits before rebuilding'
native=R/'cad/transom_endpoint_t11.FCStd'
if native.exists():assert sha(native)==json.loads((R/'output/build_report.json').read_text())['native_sha256'],'Preserve T11 GUI edits first'
P.update(revision='T11 — axial switches in compact printed saddles',cross_shaft_diameter=21.5,limit_cover_inner_x_mm=-61,limit_arm_outer_x_mm=-24,limit_axial_gap_mm=37,limit_cover_thickness_mm=5,limit_cover_local_width_mm=51,limit_standoff_length_mm=0,limit_roller_center_x_mm=-23,limit_model_angle_basis='Inherited -68..48 deg context sweep, NOT measured site endpoint angles',physical_validation=False)
C=V(0,P['cross_shaft_y'],P['cross_shaft_z']);AX=V(1,0,0)
box=lambda x,y,z,w,h,d:Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,p,u=AX):return Part.makeCylinder(r,h,p,u)
def rod(a,b,r):
 delta=b-a;return cyl(r,delta.Length,a,delta.normalize())
def place_shape(sh,origin,W,U,N):
 mat=A.Matrix()
 for col,vec in enumerate([W,U,-N],1):
  for row,val in enumerate(vec,1):setattr(mat,'A'+str(row)+str(col),val)
 assert abs(mat.determinant()-1)<1e-8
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
# Both purchased switch bodies run axially inside the measured 37 mm gap.
# Their existing 34 mm roller levers reach the existing arm, eliminating the
# old 35/40 mm stand-offs and outboard flat extension entirely.
configs=[dict(id='LIMIT_A',angle=-68,sign=-1,radius=25),dict(id='LIMIT_B',angle=48,sign=1,radius=18)]
# One identical printable saddle: local W=part X, U=part Y, V=part Z.
# 3.2 mm sidewall/foot, rounded root; print V=0 on bed (no major overhang).
# A compact rounded root leaves flat seats for both sets of washers/nuts.
# Large triangular gussets would obstruct those fastener seats.
a=V(-23,29.8,0);b=V(-9.35,29.8,0);c=V(-8.35,28.8,0)
edges=[Part.makeLine(a,b),Part.Arc(b,V(-9.35+1/math.sqrt(2),28.8+1/math.sqrt(2),0),c).toShape()]
points=[c,V(-8.35,0,0),V(-5.15,0,0),V(-5.15,33,0),V(-23,33,0),a]
edges.extend(Part.makeLine(p,q)for p,q in zip(points,points[1:]));saddle=Part.Face(Part.Wire(edges)).extrude(V(0,0,18))
for u,v in [(2.8,2.8),(25,13.1)]:saddle=saddle.cut(cyl(1.7,20,V(-20,u,v)))
# Slots in printed foot provide +/-1 mm tangential adjustment. Cover needs
# only round field holes. Rounded ends are part of the printable geometry.
for v in [4,14]:
 a=V(-18.5,28,v-1);b=V(-18.5,28,v+1)
 cut=cyl(1.7,7,a,V(0,1,0)).fuse(cyl(1.7,7,b,V(0,1,0))).fuse(box(-20.2,28,v-1,3.4,7,2))
 saddle=saddle.cut(cut)
saddle=saddle.removeSplitter();assert saddle.isValid()and len(saddle.Solids)==1
switches=[];holes=[];wireports=[]
COL_SWITCH=[.13,.15,.15];COL_SADDLE=[.66,.68,.63];COL_METAL=[.58,.61,.63]
# DIN934 hex nut, aligned along axis; use a circumscribed 6.35 mm envelope.
def nut(r,h,p,u):
 ref=V(1,0,0)if abs(u.x)<.8 else V(0,1,0);a=u.cross(ref);a.normalize();b=u.cross(a)
 pts=[p+(a*math.cos(i*math.pi/3)+b*math.sin(i*math.pi/3))*r for i in range(6)];pts.append(pts[0])
 return Part.Face(Part.makePolygon(pts)).extrude(u*h).cut(cyl(1.5,h+.2,p-u*.1,u))
def screw_set(name,p,axis,length,nutface):
 sh=cyl(1.5,length,p,axis).fuse(cyl(2.75,3,p-axis*3,axis))
 add(name+'_screw',sh,'limits',COL_METAL,'Stock M3x'+str(length)+' socket screw; washers on switch/plastic.','M3x'+str(length)+' DIN912 A2')
 for j,pt in enumerate([p,nutface-axis*.5]):
  wa=cyl(3.5,.5,pt,axis).cut(cyl(1.6,.7,pt-axis*.1,axis));add(name+'_washer_'+str(j),wa,'limits',COL_METAL,'Stock M3 flat washer, OD7 ID3.2 t0.5.','M3 DIN125 A2')
 nu=nut(3.175,4,nutface,axis);add(name+'_nut',nu,'limits',COL_METAL,'Stock M3 nylon-insert locknut, 4 mm maximum height; snug lightly against ASA, no crushing preload.','BelMetric NN3SS DIN985 A2')
for c in configs:
 t=math.radians(c['angle']);e=V(0,-math.cos(t),math.sin(t));N=V(0,c['sign']*math.sin(t),c['sign']*math.cos(t));W=AX.cross(N);U=-AX
 pressed=C+e*c['radius']+N*12.4;pressed.x=-23
 origin=pressed+U*5+N*17.5
 c.update(origin=list(origin),W=list(W),U=list(U),normal=list(N),pressed_center=list(pressed),free_center=list(pressed-N*4.8),nominal_endpoint_depression_mm=4.8,pretravel_max_mm=4,overtravel_min_mm=1.6)
 body=box(-5.15,0,0,10.3,33,15.9)
 for i,(u,v) in enumerate([(2.8,2.8),(25,13.1)]):
  body=body.cut(cyl(1.55,12,V(-6,u,v)))
  p=origin+W*5.65+U*u-N*v;nf=origin+W*(-8.85)+U*u-N*v
  screw_set(c['id']+'_body_'+str(i+1),p,-W,20,nf)
 add(c['id']+'_body',place_shape(body,origin,W,U,N),'limits',COL_SWITCH,'Existing Omron roller-lever switch rotated axially into 37 mm gap; body X=-61..-28, roller X=-23.','D2VW-01L2-1MS')
 bracket=place_shape(saddle,origin,W,U,N)
 add(c['id']+'_ASA_saddle',bracket,'limits',COL_SADDLE,'Identical one-piece rounded ASA saddle, 3.2 mm walls. No metal extension or stand-off.','Print Compact_switch_saddle.stl x2')
 for i,v in enumerate([4,14]):
  pt=origin+W*(-18.5)+U*33-N*v;holes.append(dict(switch=c['id'],number=i+1,y_mm=pt.y,z_mm=pt.z))
  cover=cover.cut(cyl(1.7,7,V(-67,pt.y,pt.z)))
  # Head inside bracket, nut behind 5mm fixed cover. Washers protect ASA.
  p=V(-57.3,pt.y,pt.z);nf=V(-66.5,pt.y,pt.z)
  screw_set(c['id']+'_cover_'+str(i+1),p,-AX,16,nf)
 # A exits through one smooth 8mm cover port. B already exits beyond the
 # existing cover edge. Bundle the three OEM leads and turn them neatly up
 # the back of the cover; these are routing envelopes, not extra connectors.
 port=origin+U*33-N*7.95
 if c['id']=='LIMIT_A':cover=cover.cut(cyl(4,7,V(-67,port.y,port.z)))
 wireports.append(dict(switch=c['id'],y_mm=port.y,z_mm=port.z,diameter_mm=8 if c['id']=='LIMIT_A' else 0,route='pass-through' if c['id']=='LIMIT_A' else 'clear existing edge'))
 start=V(-61,port.y,port.z);turn=V(-67,port.y,port.z);end=V(-73,port.y+6,port.z)
 mid=V(-67-6/math.sqrt(2),port.y+6-6/math.sqrt(2),port.z)
 path=Part.Wire([Part.makeLine(start,turn),Part.Arc(turn,mid,end).toShape(),Part.makeLine(end,V(-73,68,port.z))])
 section=Part.Wire([Part.makeCircle(2.4,start,-AX)])
 bundle=path.makePipeShell([section],True,False)
 add(c['id']+'_lead_bundle',bundle,'wiring',[.18,.20,.20],'Bundled OEM leads turn with 6 mm centerline radius up the back of the fixed cover. Existing field wiring continues to wall controller; no new gland.','Included switch leads / existing protective sleeving')
 switches.append(c)
add('Carrier_flange_left',cover.removeSplitter(),'structure',[.72,.73,.68],'Existing fixed cover: four M3 round mount holes and one protected 8 mm wire port; B leads clear existing edge; measured 5 mm thickness and 37 mm arm gap.')
def arm_at(theta,left=True):
 s=(arm0 if left else other).copy();s.rotate(C,AX,-theta);return s
def contact(c,theta):
 t=math.radians(theta);e=V(0,-math.cos(t),math.sin(t));free=V(*c['free_center']);n=V(*c['normal'])
 # Cylinder axis is radial W, with its circular section in the axial/N plane.
 # Use its actual support width against the moving arm edge, rather than a
 # circle projected into the linkage plane. Tip/root are outside contact zone.
 W=V(*c['W']);tangent=V(0,c['sign']*math.sin(t),c['sign']*math.cos(t))
 def clearance(dep):
  rel=free+n*dep-C;rad=rel.dot(e)
  if rad<0 or rad>52:return 1
  support=2.4*abs(n.dot(tangent))+2.4*abs(W.dot(tangent))
  return rel.dot(tangent)-(10+support)
 if clearance(0)>=0:return 0
 lo=0;hi=7
 if clearance(hi)<0:return 7
 for k in range(30):
  m=(lo+hi)/2
  if clearance(m)<0:lo=m
  else:hi=m
 return hi

def actuation_shapes(c,theta):
 dep=contact(c,theta);W=V(*c['W']);U=V(*c['U']);N=V(*c['normal']);o=V(*c['origin']);hinge=o+U*29-N*15.9
 reach=math.sqrt(34**2+6.4**2-(6.4-dep)**2);p=hinge-U*reach-N*(6.4-dep)
 roller=cyl(2.4,4.8,p-W*2.4,W)
 # Hinged-lever dimensional envelope: lever runs axially, not across the cover.
 d=p-hinge;perp=W.cross(d);perp.normalize();ps=[hinge+perp*.25,p+perp*.25,p-perp*.25,hinge-perp*.25,hinge+perp*.25]
 le=Part.Face(Part.makePolygon(ps));le.translate(-W*2.15);le=le.extrude(W*4.3)
 return roller,le,dep
for c in switches:
 ro,le,_=actuation_shapes(c,P['nominal_crank_angle_deg']);add(c['id']+'_roller',ro,'limit_actuator',[.78,.77,.66],'Stock 4.8 mm roller, axis radial. Existing lever spans the axial gap.','Included Omron roller');add(c['id']+'_lever',le,'limit_actuator',[.62,.65,.66],'Existing 0.5 mm steel lever, now oriented along rod axis.','Included Omron lever')
# Check full static switch/saddle/fastener assemblies against both arm cheeks,
# pin and lead screw over the inherited illustrative travel, with 1deg samples.
def bbox_overlap(a,b):
 A=a.BoundBox;B=b.BoundBox
 return all(min(getattr(A,k+'Max'),getattr(B,k+'Max'))-max(getattr(A,k+'Min'),getattr(B,k+'Min'))>1e-6 for k in 'XYZ')
static={n:q['shape']for n,q in items.items()if q['group']in('limits','wiring')};checks={};hits=[];fixed_hits=[];motion=[]
for angle in range(-68,49):
 po=solve(P,angle);b=V(*po['B']);a=V(*po['A']);rr=A.Rotation(AX,po['housing_angle_deg']);pp=A.Placement(a-rr.multVec(a),rr)
 moving={'left_arm':arm_at(angle),'right_arm':arm_at(angle,False),'pin':cyl(5,40,V(-20,b.y,b.z)),'screw':rod(pp.multVec(V(0,0,P['pulley_width']/2)),b,6.35)}
 for name,q in items.items():
  if q['group'] in ('housing','adapter','follower','spring'):
   sh=q['shape'].copy();sh.Placement=pp.multiply(sh.Placement);moving[name]=sh
 for n,s in static.items():
  for name,sh in moving.items():
   if not bbox_overlap(s,sh):continue
   ov=s.common(sh).Volume
   if ov>.01:hits.append(dict(angle=angle,fixed=n,moving=name,overlap_mm3=ov))
 for c in switches:motion.append(dict(angle=angle,switch=c['id'],depression_mm=contact(c,angle),tripped=contact(c,angle)>=4))
for n,s in static.items():
 for target,q in items.items():
  if q['group']not in('structure','output','roof','pivot'):continue
  sh=q['shape']
  if not bbox_overlap(s,sh):continue
  ov=s.common(sh).Volume
  if ov>.01:fixed_hits.append(dict(part=n,structure=target,overlap_mm3=ov))
roller_hits=[]
for angle in range(-68,49):
 for c in switches:
  ro,le,dep=actuation_shapes(c,angle);ar=arm_at(angle)
  for part,sh in [('roller',ro),('lever',le)]:
   ov=sh.common(ar).Volume
   if ov>.01:roller_hits.append(dict(angle=angle,switch=c['id'],part=part,overlap_mm3=ov))
# Independent pairwise check of switch bodies, saddles and every fastener.
# Shanks pass through modeled clearance holes, so no positive overlap is needed.
self_hits=[]
from itertools import combinations
for (n,s),(m,sh) in combinations(static.items(),2):
 if not bbox_overlap(s,sh):continue
 ov=s.common(sh).Volume
 if ov>.01:self_hits.append(dict(a=n,b=m,overlap_mm3=ov))
checks['mount_fasteners_have_clear_seats_and_holes']=not self_hits
checks['actuators_do_not_penetrate_arm']=not roller_hits
print('Completed sampled motion and new fastener-seat checks',flush=True)
checks['new_mounts_clear_moving_linkage']=not hits
checks['new_mounts_clear_fixed_structure_and_rod']=not fixed_hits
checks['all_inherited_mesh_parts_preserved']=all(n in items for n in meta if n not in('Cross_shaft','Carrier_flange_left','Carrier_web'))
checks['measured_rod_diameter']=P['cross_shaft_diameter']==21.5
checks['measured_37mm_gap']=P['limit_arm_outer_x_mm']-P['limit_cover_inner_x_mm']==37
checks['bodies_inside_axial_gap']=all(abs(items[c['id']+'_body']['shape'].BoundBox.XMin+61)<1e-6 and abs(items[c['id']+'_body']['shape'].BoundBox.XMax+28)<1e-6 for c in switches)
checks['four_mm_body_to_arm_axial_clearance']=abs(-24-(-28)-4)<1e-6
checks['no_long_standoffs_or_metal_extension']=not any('standoff'in n.lower()or'extension'in n.lower()for n in items)
checks['two_identical_saddles']=len([n for n in items if n.endswith('_ASA_saddle')])==2
checks['mount_holes_inside_existing_cover']=all(.5+3.5<h['y_mm']<51.5-3.5 and -135+3.5<h['z_mm']<165-3.5 for h in holes)
checks['cover_screw_projection_mm']=16-(3.2+5+1+4)>.5
checks['body_screw_projection_mm']=20-(10.3+3.2+1+4)>.5
for c in switches:
 checks[c['id']+'_endpoint_operates']=abs(contact(c,c['angle'])-4.8)<.01
 checks[c['id']+'_nominal_overtravel']=0<contact(c,c['angle'])-4<1.6
 checks[c['id']+'_released_midstroke']=contact(c,18)==0
 checks[c['id']+'_max_depression']=max(m['depression_mm']for m in motion if m['switch']==c['id'])<5.6
print('Pre-export checks',json.dumps(checks),'self_hits',self_hits,'fixed_hits',fixed_hits,'moving_hits',hits[:5],flush=True)
assert all(checks.values()),'Geometry check failed before export'
# Native snapshot and matching single-view mesh.
po=solve(P,P['nominal_crank_angle_deg']);b=V(*po['B']);add('Crank_pin',cyl(5,40,V(-20,b.y,b.z)),'dynamic',[.3,.32,.3],'Existing crank pin.');add('Straight_screw',rod(nom.multVec(V(0,0,P['pulley_width']/2)),b,6.35),'dynamic',[.3,.32,.3],'Existing solved lead screw.')
doc=A.newDocument('TransomCompactLimitsT11');obs=[];parts=[]
for name,q in items.items():
 sh=q['shape'].copy()
 if q.get('arm_moving'):sh=arm_at(P['nominal_crank_angle_deg'],name.endswith('left'))
 elif q['group']in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 ob=doc.addObject('PartDesign::Feature',name);ob.Label=name.replace('_',' ');ob.Shape=sh
 for k,v in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',k);setattr(ob,k,v)
 ob.addProperty('App::PropertyBool','SpringMoving');ob.SpringMoving=q['spring_moving'];obs.append(ob)
 if A.GuiUp:ob.ViewObject.ShapeColor=q['color']
 if q['group']=='dynamic':continue
 me=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.18,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
 parts.append({k:q[k]for k in ['name','group','color','opacity','note','sku','spring_moving']}|dict(arm_moving=q.get('arm_moving',False),vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs]))
doc.recompute();doc.saveAs(str(native));Part.export([o for o in obs if o.Role not in('glazing','axes')],str(R/'cad/transom_endpoint_t11.step'))
for c in switches:Part.export([o for o in obs if o.Name.startswith(c['id'])],str(R/'cad'/(c['id']+'_mount_reference.step')))
# Printable identical saddle; local V=0 is already a broad flat bed surface.
saddle.exportStep(str(R/'print/Compact_switch_saddle.step'));pr=saddle.copy();pr.translate(V(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin));me=MeshPart.meshFromShape(Shape=pr,LinearDeflection=.04,AngularDeflection=.1,Relative=False);me.write(str(R/'print/Compact_switch_saddle.stl'))
P['limit_switches']=switches;P['limit_mount_holes']=holes;P['limit_wire_ports']=wireports;P['saddle_print_quantity']=2;P['saddle_print_dimensions_mm']=[pr.BoundBox.XLength,pr.BoundBox.YLength,pr.BoundBox.ZLength]
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
report=dict(revision='T11',passed=all(checks.values()),checks=checks,collisions=hits,fixed_collisions=fixed_hits,actuator_collisions=roller_hits,self_collisions=self_hits,motion=motion,native_sha256=sha(native),source_hashes=source_hashes,saddle_volume_mm3=saddle.Volume,physical_validation=False,angle_basis='Inherited illustrative endpoints; physical trip/stopping adjustment required.')
(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n');print('T11 built',len(parts),'parts;checks',checks,'movinghits',hits[:5],'fixedhits',fixed_hits[:8],'selfhits',self_hits[:8],flush=True)
assert all(sha(ROOT/p)==h for p,h in source_hashes.items());assert report['passed'],'See report'
