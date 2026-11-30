"""Add measured-cover endpoint switches; preserve T9 metal and M5.2 sources."""
from pathlib import Path
import sys,json,math,hashlib,copy,re
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart,Mesh
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];V=A.Vector
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
T=ROOT/'revisions/rev-t9-value-drive';E=ROOT/'controls/thread-m5/encoder'
D=json.loads((E/'model_data.json').read_text());P=copy.deepcopy(D['parameters'])
inputs=[T/'cad/transom_hybrid_rev_t9.FCStd',E/'cad/installed_pickup.FCStd',E/'model_data.json',ROOT/'prototypes/t9-fit-print/print/FIT_01_base.stl',ROOT/'revisions/rev-t11-compact-limits/cad/transom_endpoint_t11.FCStd']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_hashes={str(p.relative_to(ROOT)):sha(p)for p in inputs}
assert source_hashes[str(inputs[0].relative_to(ROOT))]=='c24d8b186bb3c2a4c9807e7ec981096445e89d859aafa106c7bad8215a1668b2','Preserve native T9 edits before rebuilding'
native=R/'cad/transom_endpoint_t12.FCStd'
if native.exists():assert sha(native)==json.loads((R/'output/build_report.json').read_text())['native_sha256'],'Preserve T12 GUI edits first'
P.update(revision='T12 — one stock flange clamp, shared ASA limit carrier',cross_shaft_diameter=21.5,limit_cover_inner_x_mm=-61,limit_arm_outer_x_mm=-24,limit_axial_gap_mm=37,limit_cover_thickness_mm=5,limit_cover_local_width_mm=51,limit_standoff_length_mm=0,limit_roller_center_x_mm=-23,limit_model_angle_basis='Inherited -68..48 deg context sweep, NOT measured site endpoint angles',physical_validation=False)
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
# Smaller sealed NC switches avoid the old lead exit against the cover.
# Omron D2HW-C222M: gold contacts, long straight lever, molded downward leads.
configs=[dict(id='LIMIT_A',angle=-68,sign=-1,radius=25),dict(id='LIMIT_B',angle=48,sign=1,radius=18)]
COL_SWITCH=[.13,.15,.15];COL_SADDLE=[.66,.68,.63];COL_METAL=[.58,.61,.63]
def nut(r,h,p,u):
 ref=V(1,0,0)if abs(u.x)<.8 else V(0,1,0);a=u.cross(ref);a.normalize();b=u.cross(a)
 pts=[p+(a*math.cos(i*math.pi/3)+b*math.sin(i*math.pi/3))*r for i in range(6)];pts.append(pts[0])
 return Part.Face(Part.makePolygon(pts)).extrude(u*h).cut(cyl(1.5,h+.2,p-u*.1,u))
def screw_set(name,p,axis,length,nutface):
 sh=cyl(1.5,length,p,axis).fuse(cyl(2.75,3,p-axis*3,axis))
 add(name+'_screw',sh,'limits',COL_METAL,'Stock M3x16 screw through factory mounting ear; washer each side.','BSH3X16SS')
 for j,pt in enumerate([p,nutface-axis*.5]):
  wa=cyl(3.5,.5,pt,axis).cut(cyl(1.6,.7,pt-axis*.1,axis));add(name+'_washer_'+str(j),wa,'limits',COL_METAL,'M3 flat washer OD7 ID3.2 t0.5.','WF3SS')
 add(name+'_nut',nut(3.175,4,nutface,axis),'limits',COL_METAL,'M3 nylon-insert locknut.','NN3SS')
# Exact supplier STEP. Rotate the included screw onto the measured 5mm plate.
raw=Part.read(str(R/'research/McMaster-88715T713.step'));cb=raw.Solids[0].copy();cs=raw.Solids[1].copy()
axis=V(0,.9961946980917462,.0871557427476516)
# Seat the actual cast jaw's outer ridges, not its recessed center plane.
lo=-12;hi=-6
for _ in range(18):
 mid=(lo+hi)/2;plate=box(-20,mid,-5,40,5,40)
 if cb.common(plate).Volume>1e-6:lo=mid
 else:hi=mid
seat_y=hi+1e-4
cs.translate(axis*((seat_y+5-cs.BoundBox.YMin)/axis.y))
# Supplier X -> site -Z, Y -> -X, Z -> +Y (proper rotation).
mat=A.Matrix();mat.A11=0;mat.A21=0;mat.A31=-1;mat.A12=-1;mat.A22=0;mat.A32=0;mat.A13=0;mat.A23=1;mat.A33=0
clamporigin=V(-61+seat_y,5.5,110)
def clamped(sh):
 sh=sh.copy();sh.transformShape(mat,True);sh.translate(clamporigin);return sh
add('LIMIT_steel_edge_clamp',clamped(cb),'limits',COL_METAL,'Stock McMaster88715T713, unmodified supplier geometry. Fixed jaw seats on cover; included set screw closes onto opposite face.','88715T713')
add('LIMIT_edge_clamp_screw',clamped(cs),'limits',COL_METAL,'Included stock set screw repositioned along supplier axis for measured5mm flange. No plastic in flange-grip force loop.','Included88715T713 screw')
# One common printed carrier. Deep flange-edge spine stays clear of the rod.
carrier=box(-81,-17.026,93,40,5,34).fuse(box(-47,-12.026,102,6,17.026,82))
# Two shallow shoulders key against the stock clamp so the connection cannot
# rotate freely about its single mounting bolt. 0.25mm side clearance.
for z in [92.5,124.22]:carrier=carrier.fuse(box(-79,-12.026,z,20,4,3.28))
# Stock1/4-20x5/8 button screw, steel washer. This only retains the carrier;
# it is separate from the all-metal clamp-to-flange closure screw.
BP=V(clamporigin.x,-18.626,110);BA=V(0,1,0)
carrier=carrier.cut(cyl(3.4,9,BP-BA,BA))
add('LIMIT_carrier_bolt',cyl(3.175,15.875,BP,BA).fuse(cyl(5.55,3.35,BP-BA*3.35,BA)),'limits',COL_METAL,'Stock1/4-20x5/8 button screw. Light retention preload only; keyed shoulders carry rotation.','Everbilt866788 1/4-20x5/8 button' )
add('LIMIT_carrier_washer',cyl(6,1.6,BP,BA).cut(cyl(3.2,1.8,BP-BA*.1,BA)),'limits',COL_METAL,'Stock M6 washer, OD12 ID6.4 t1.6; clears1/4in shank.','WF6SS')
switches=[];holes=[];wireports=[];body_cuts=[];wire_cuts=[]
for c in configs:
 t=math.radians(c['angle']);e=V(0,-math.cos(t),math.sin(t));N=V(0,c['sign']*math.sin(t),c['sign']*math.cos(t));W=AX.cross(N);U=-AX
 origin=C+e*c['radius']+N*27;origin.x=-29
 # Reference is factory mounting-post axis: local V9. Free tip11.5 above
 # reference, OP9.3+/-0.8, TTP7. Target8.0 leaves1mm above TTPmax.
 c.update(origin=list(origin),W=list(W),U=list(U),normal=list(N),free_position_mm=11.5,operating_position_min_mm=8.5,operating_position_max_mm=10.1,total_travel_position_max_mm=7,endpoint_position_mm=8,nominal_endpoint_depression_mm=3.5,lever_length_mm=20,lever_hinge_local=[12.15,12.4],lever_free_height_mm=7.95)
 body=box(-2.65,0,0,5.3,13.3,12)
 boss=cyl(3.25,8.3,V(-4.15,15.65,9),V(1,0,0)).common(box(-4.15,12.4,5.75,8.3,6.1,6.25))
 body=body.fuse(boss).fuse(cyl(1.5,1.5,V(-4.15,2.65,9)))
 body=body.cut(cyl(1.65,10,V(-5,15.65,9)))
 add(c['id']+'_body',place_shape(body,origin,W,U,N),'limits',COL_SWITCH,'Stock Omron sealed gold-contact NC long-lever switch; downward leads, smaller case. Manufacturer dimensional envelope, not internal mechanism.','D2HW-C222M')
 # Sidewall: factory3mm locating post + one factoryM3 ear; no switch drilling.
 wall=box(-5.85,0,3,3.2,19,13)
 def slot(radius,x,length,u):
  return cyl(radius,length,V(x,u,7)).fuse(cyl(radius,length,V(x,u,11))).fuse(box(x,u-radius,7,length,2*radius,4))
 wall=wall.cut(slot(1.7,-6,5,15.65)).cut(slot(1.65,-4.35,1.7,2.65))
 wall=wall.cut(slot(3.45,-4.35,1.7,15.65))
 installed=place_shape(wall,origin,W,U,N)
 target=origin+U*17+W*(-4.25)-N*9
 branch=rod(V(-44,-1,target.z),target,4)
 carrier=carrier.fuse(installed).fuse(branch)
 pocket=box(-2.85,-.2,-2.2,5.7,13.7,16.4).fuse(slot(3.45,-4.35,8.7,15.65))
 body_cuts.append(place_shape(pocket,origin,W,U,N))
 p=origin+W*4.65+U*15.65-N*9;nf=origin+W*(-6.35)+U*15.65-N*9
 screw_set(c['id']+'_body',p,-W,16,nf)
 # Downward OEM wires leave away from the lever. Bundle routing is kept in
 # front of the cover, then goes around the free edge. No cover penetration.
 start=origin+U*7;start.x=-39
 outward=start+N*3
 if c['id']=='LIMIT_A':
  route=[start,outward,V(-52,outward.y,92),V(-52,-6,92),V(-64,-6,92),V(-64,-6,90)]
 else:
  route=[start,outward,V(-52,outward.y,187),V(-52,-2,187),V(-52,-2,128),V(clamporigin.x,-2,128),V(clamporigin.x,2,128),V(clamporigin.x,2,90)]
 wire=Part.makeCompound([rod(a,b,1.6)for a,b in zip(route,route[1:])])
 wire_cuts.extend(rod(a,b,1.9)for a,b in zip(route,route[1:]))
 add(c['id']+'_lead_bundle',wire,'wiring',[.18,.20,.20],'Two flexible OEM NC leads follow open printed grooves and route around the free edge; no cover hole, rigid elbow or new gland. Routing envelope; dress bend radii during assembly.','Included switch leads')
 wireports.append(dict(switch=c['id'],route='open carrier groove, around free edge',cover_hole_diameter_mm=0))
 switches.append(c)
for z in [145,170]:carrier=carrier.fuse(box(-52.5,-5,z,6.5,6,5))
for cut in body_cuts+wire_cuts:carrier=carrier.cut(cut)
# Clearance holes must also remove any branch material near their paths.
for c in switches:
 W=V(*c['W']);U=V(*c['U']);N=V(*c['normal']);o=V(*c['origin'])
 carrier=carrier.cut(cyl(1.7,18,o+U*15.65-N*9-W*10,W))
 carrier=carrier.cut(cyl(3.45,5,o+U*15.65-N*9-W*10,W))
 # Full washer seat, not a nominal tangent to the round branch.
 carrier=carrier.cut(cyl(3.6,4.15,o+U*15.65-N*9-W*10,W))
carrier=carrier.removeSplitter();assert carrier.isValid()and len(carrier.Solids)==1,('carrier',len(carrier.Solids))
add('LIMIT_shared_ASA_carrier',carrier,'limits',COL_SADDLE,'One keyed ASA carrier for both small switches. Stock metal clamp grips existing unmodified cover; printed part only carries switch loads.','Print Shared_limit_carrier.stl x1')
add('Carrier_flange_left',cover.removeSplitter(),'structure',[.72,.73,.68],'Existing5mm cover restored: no new mounting or wire holes. Existing shaft bore retained.')
def arm_at(theta,left=True):
 s=(arm0 if left else other).copy();s.rotate(C,AX,-theta);return s
def actuation_shapes(c,theta,dep=None):
 if dep is None:dep=contact(c,theta)
 W=V(*c['W']);U=V(*c['U']);N=V(*c['normal']);o=V(*c['origin']);hinge=o+U*12.15-N*12.4
 height=7.95-dep;reach=math.sqrt(20**2-height**2);tip=hinge-U*reach-N*height
 d=tip-hinge;perp=W.cross(d);perp.normalize();ps=[hinge+perp*.15,tip+perp*.15,tip-perp*.15,hinge-perp*.15,hinge+perp*.15]
 sh=Part.Face(Part.makePolygon(ps));sh.translate(-W*1.7);return sh.extrude(W*3.4),dep
# Analytical support of the thin flat lever at the arm's edge; full-solid
# checks below independently reject any penetration during sampled motion.
def contact(c,theta):
 t=math.radians(theta);e=V(0,-math.cos(t),math.sin(t));T=V(0,c['sign']*math.sin(t),c['sign']*math.cos(t));N=V(*c['normal']);W=V(*c['W']);U=V(*c['U']);o=V(*c['origin']);h=o+U*12.15-N*12.4
 def gap(dep):
  height=7.95-dep;reach=math.sqrt(400-height*height);tip=h-U*reach-N*height;rel=tip-C;rad=rel.dot(e)
  if rad<0 or rad>52:return 1
  d=-U*reach-N*height;perp=W.cross(d);perp.normalize();support=1.7*abs(W.dot(T))+.15*abs(perp.dot(T))
  return rel.dot(T)-(10+support)
 if gap(0)>=0:return 0
 lo=0;hi=4.5
 if gap(hi)<0:return 4.5
 for _ in range(30):
  mid=(lo+hi)/2
  if gap(mid)<0:lo=mid
  else:hi=mid
 return hi
for c in switches:
 le,_=actuation_shapes(c,P['nominal_crank_angle_deg']);add(c['id']+'_lever',le,'limit_actuator',[.62,.65,.66],'Stock20mm stainless long hinge lever; no extra rotating tab.','Included D2HW-C222M lever')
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
 for c in switches:motion.append(dict(angle=angle,switch=c['id'],depression_mm=contact(c,angle),tripped=contact(c,angle)>=3))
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
  le,dep=actuation_shapes(c,angle);ar=arm_at(angle)
  for part,sh in [('lever',le)]:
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
checks['bodies_inside_axial_gap']=all(items[c['id']+'_body']['shape'].BoundBox.XMin>-61 and items[c['id']+'_body']['shape'].BoundBox.XMax<-24 for c in switches)
checks['no_new_cover_holes']=len(holes)==0 and all(p['cover_hole_diameter_mm']==0 for p in wireports)
checks['clamp_fixed_jaw_seated']=items['LIMIT_steel_edge_clamp']['shape'].distToShape(cover)[0]<.02
checks['clamp_screw_seated']=items['LIMIT_edge_clamp_screw']['shape'].distToShape(cover)[0]<.02
checks['stock_metal_clamp']=len([n for n in items if n=='LIMIT_steel_edge_clamp'])==1
checks['one_printed_carrier']=len(carrier.Solids)==1
for c in switches:
 dep=contact(c,c['angle']);c['actual_endpoint_depression_mm']=dep
 checks[c['id']+'_endpoint_operates']=11.5-dep<8.5
 checks[c['id']+'_endpoint_above_total_travel']=11.5-dep>7
 checks[c['id']+'_released_midstroke']=contact(c,18)==0
 checks[c['id']+'_max_depression']=max(m['depression_mm']for m in motion if m['switch']==c['id'])<4.5
print('Pre-export',json.dumps(checks),'moving',hits[:8],'fixed',fixed_hits[:8],'self',self_hits[:8],'lever',roller_hits[:8],flush=True)
(R/'output/preflight.json').write_text(json.dumps(dict(checks=checks,moving=hits,fixed=fixed_hits,self=self_hits,lever=roller_hits),indent=2))
assert all(checks.values()),'Clearance preflight failed'
# Native snapshot and matching single-view mesh.
po=solve(P,P['nominal_crank_angle_deg']);b=V(*po['B']);add('Crank_pin',cyl(5,40,V(-20,b.y,b.z)),'dynamic',[.3,.32,.3],'Existing crank pin.');add('Straight_screw',rod(nom.multVec(V(0,0,P['pulley_width']/2)),b,6.35),'dynamic',[.3,.32,.3],'Existing solved lead screw.')
doc=A.newDocument('TransomClampLimitsT12');obs=[];parts=[]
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
doc.recompute();doc.saveAs(str(native));Part.export([o for o in obs if o.Role not in('glazing','axes')],str(R/'cad/transom_endpoint_t12.step'))
for c in switches:Part.export([o for o in obs if o.Name.startswith(c['id'])],str(R/'cad'/(c['id']+'_mount_reference.step')))
# Printable identical saddle; local V=0 is already a broad flat bed surface.
carrier.exportStep(str(R/'print/Shared_limit_carrier.step'));pr=carrier.copy();pr.rotate(V(0,0,0),AX,90);pr.translate(V(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin));me=MeshPart.meshFromShape(Shape=pr,LinearDeflection=.04,AngularDeflection=.1,Relative=False);me.write(str(R/'print/Shared_limit_carrier.stl'))
P['limit_switches']=switches;P['limit_mount_holes']=holes;P['limit_wire_ports']=wireports;P['saddle_print_quantity']=1;P['print_rotation_deg_about_X']=90;P['individual_switch_adjustment_mm']=[-2,2];P['saddle_print_dimensions_mm']=[pr.BoundBox.XLength,pr.BoundBox.YLength,pr.BoundBox.ZLength]
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
report=dict(revision='T12',passed=all(checks.values()),checks=checks,collisions=hits,fixed_collisions=fixed_hits,actuator_collisions=roller_hits,self_collisions=self_hits,motion=motion,native_sha256=sha(native),source_hashes=source_hashes,saddle_volume_mm3=carrier.Volume,physical_validation=False,angle_basis='Inherited illustrative endpoints; physical trip/stopping adjustment required.')
(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n');print('T12 built',len(parts),'parts;checks',checks,'movinghits',hits[:5],'fixedhits',fixed_hits[:8],'selfhits',self_hits[:8],flush=True)
assert all(sha(ROOT/p)==h for p,h in source_hashes.items());assert report['passed'],'See report'
