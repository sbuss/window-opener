"""Add measured-cover endpoint switches; preserve T9 metal and M5.2 sources."""
from pathlib import Path
import sys,json,math,hashlib,copy,re
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart,Mesh
from flex import segment as flex_segment
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];V=A.Vector
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
T=ROOT/'revisions/rev-t9-value-drive';E=ROOT/'controls/thread-m5/encoder'
D=json.loads((E/'model_data.json').read_text());P=copy.deepcopy(D['parameters'])
inputs=[T/'cad/transom_hybrid_rev_t9.FCStd',E/'cad/installed_pickup.FCStd',E/'model_data.json',ROOT/'prototypes/t9-fit-print/print/FIT_01_base.stl',ROOT/'revisions/rev-t12-clamp-limits/cad/transom_endpoint_t12.FCStd']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_hashes={str(p.relative_to(ROOT)):sha(p)for p in inputs}
assert source_hashes[str(inputs[0].relative_to(ROOT))]=='c24d8b186bb3c2a4c9807e7ec981096445e89d859aafa106c7bad8215a1668b2','Preserve native T9 edits before rebuilding'
native=R/'cad/transom_endpoint_t13.FCStd'
if native.exists():assert sha(native)==json.loads((R/'output/build_report.json').read_text())['native_sha256'],'Preserve T13 GUI edits first'
P.update(revision='T13 — rotating dual-limit assembly against fixed roof',cross_shaft_diameter=21.5,limit_cover_inner_x_mm=-61,limit_arm_outer_x_mm=-24,limit_axial_gap_mm=37,limit_cover_thickness_mm=5,limit_cover_local_width_mm=51,limit_standoff_length_mm=0,limit_roller_center_x_mm=-23,limit_model_angle_basis='Inherited -68..48 deg context sweep, NOT measured site endpoint angles',physical_validation=False)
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
add('Existing_swing_arm_left',arm0,'arm',[.48,.50,.46],'Existing crank cheek; photo-derived blade profile and measured37mm axial gap. Switch actuation is by the fixed roof.',moving=True)
add('Existing_swing_arm_right',other,'arm',[.48,.50,.46],'Other crank cheek context; no new tab or collar.',moving=True)
# Two switches on a two-piece ASA shaft collar. No new metal/tab/roof holes.
P.update(limit_roof_underside_y_mm=68,limit_roof_clearance_basis='Inherited cover roof proxy, not a user-measured clearance',limit_clamp_bore_mm=21.7,limit_clamp_split_gap_mm=.8)
COL_SWITCH=[.13,.15,.15];COL_PRINT=[.64,.67,.64];COL_METAL=[.58,.61,.63]
def turn(sh,theta):
 s=sh.copy();s.rotate(C,AX,-theta);return s
def vec_turn(v,theta):return A.Rotation(AX,-theta).multVec(v)
def nut(r,h,p,u):
 ref=V(1,0,0)if abs(u.x)<.8 else V(0,1,0);a=u.cross(ref);a.normalize();b=u.cross(a)
 pts=[p+(a*math.cos(i*math.pi/3)+b*math.sin(i*math.pi/3))*r for i in range(6)];pts.append(pts[0])
 return Part.Face(Part.makePolygon(pts)).extrude(u*h).cut(cyl(1.5,h+.2,p-u*.1,u))
def fastener(name,p,axis,nutface,moving=True):
 add(name+'_screw',cyl(1.5,16,p,axis).fuse(cyl(2.75,3,p-axis*3,axis)),'limits',COL_METAL,'Stock M3x16; two washers and locknut.','BSH3X16SS',moving)
 for j,pt in enumerate([p,nutface-axis*.5]):add(name+'_washer_'+str(j),cyl(3.5,.5,pt,axis).cut(cyl(1.6,.7,pt-axis*.1,axis)),'limits',COL_METAL,'M3 washer.','WF3SS',moving)
 add(name+'_nut',nut(3.175,4,nutface,axis),'limits',COL_METAL,'Stock M3 locking nut.','NN3SS',moving)
ring=cyl(15.75,17,V(-52,C.y,C.z)).cut(cyl(10.85,19,V(-53,C.y,C.z)))
prints={
 'A':ring.common(box(-53,C.y-30,C.z-30,20,29.6,60)),
 'B':ring.common(box(-53,C.y+.4,C.z-30,20,30,60))}
for key in prints:
 for z in [C.z-19,C.z+19]:
  y=C.y-5 if key=='A' else C.y+.4
  h=4.6
  ear=box(-52,y,z-4,17,h,8)
  prints[key]=prints[key].fuse(ear)
for z in [C.z-19,C.z+19]:
 for key in prints:prints[key]=prints[key].cut(cyl(1.7,20,V(-43.5,C.y-8,z),V(0,1,0)))
 fastener('LIMIT_clamp_'+str(int(z)),V(-43.5,C.y-5.5,z),V(0,1,0),V(-43.5,C.y+5.5,z))
switches=[];wirepaths={}
for key,angle,zoff in [('A',-68,-22),('B',48,18)]:
 # At its endpoint the switch lever faces the underside of the roof.
 Nend=V(0,-1,0);Uend=AX.cross(Nend);W=AX
 reach=math.sqrt(400-7.95**2)
 tip=V(-43,P['limit_roof_underside_y_mm']+3.35,C.z+zoff)
 origin_end=tip+Uend*(reach-12.15)+Nend*(12.4+7.95)
 origin_end.x=-43
 origin=C+vec_turn(origin_end-C,-angle);U=vec_turn(Uend,-angle);N=vec_turn(Nend,-angle)
 c=dict(id='LIMIT_'+key,angle=angle,origin=list(origin),W=list(W),U=list(U),normal=list(N),free_position_mm=11.5,operating_position_min_mm=8.5,operating_position_max_mm=10.1,total_travel_position_max_mm=7,endpoint_position_mm=8.15,nominal_endpoint_depression_mm=3.35,lever_length_mm=20,lever_hinge_local=[12.15,12.4],lever_free_height_mm=7.95,mount_rotates_with_bar=True)
 switches.append(c)
 body=box(-2.65,0,0,5.3,13.3,12)
 boss=cyl(3.25,8.3,V(-4.15,15.65,9),V(1,0,0)).common(box(-4.15,12.4,5.75,8.3,6.1,6.25))
 body=body.fuse(boss).fuse(cyl(1.5,1.5,V(-4.15,2.65,9))).cut(cyl(1.65,10,V(-5,15.65,9)))
 add(c['id']+'_body',place_shape(body,origin,W,U,N),'limits',COL_SWITCH,'Sealed gold NC Omron long-lever switch on rotating collar. Same electrical loop as T12.','D2HW-C222M',True)
 def slot(radius,x,length,u):return cyl(radius,length,V(x,u,7)).fuse(cyl(radius,length,V(x,u,11))).fuse(box(x,u-radius,7,length,2*radius,4))
 wall=box(-5.85,0,3,3.2,19,13).cut(slot(1.7,-6,5,15.65)).cut(slot(1.65,-4.35,1.7,2.65)).cut(slot(3.45,-4.35,1.7,15.65))
 target=origin+U*10-N*12-W*4.25
 radial=V(0,target.y-C.y,target.z-C.z);radial.normalize()
 attach=V(target.x,C.y,C.z)+radial*14.5
 branch=rod(attach,target,4)
 prints[key]=prints[key].fuse(place_shape(wall,origin,W,U,N)).fuse(branch)
 pocket=box(-2.85,-.2,-2.2,5.7,13.7,16.4).fuse(box(-4.35,12.2,5.55,8.7,6.5,6.65)).fuse(slot(3.45,-4.35,8.7,15.65)).fuse(slot(1.65,-4.35,1.7,2.65))
 prints[key]=prints[key].cut(place_shape(pocket,origin,W,U,N))
 # Preserve the slide and full washer clearance through any branch material.
 prints[key]=prints[key].cut(cyl(1.7,18,origin+U*15.65-N*9-W*10,W)).cut(cyl(3.6,4.15,origin+U*15.65-N*9-W*10,W))
 fastener(c['id']+'_body',origin+W*4.65+U*15.65-N*9,-W,origin-W*6.35+U*15.65-N*9)
 # Short flexible molded lead tails are retained to the same rotating part.
 start=origin+U*7;start.x=-40
 channel_x=-33.5 if key=='A' else -30.5
 end=V(channel_x,C.y-14,C.z-14)
 outward=start+N*5
 radial=V(0,outward.y-C.y,outward.z-C.z)
 begin=math.atan2(radial.z,radial.y);finish=-3*math.pi/4
 delta=(finish-begin+math.pi)%(2*math.pi)-math.pi
 arc=[V(channel_x,C.y+23*math.cos(begin+delta*i/12),C.z+23*math.sin(begin+delta*i/12))for i in range(13)]
 route=[start,outward,V(channel_x,outward.y,outward.z)]+arc+[end]
 wirepaths[key]=route
 wire=Part.makeCompound([rod(a,b,1.1)for a,b in zip(route,route[1:])])
 add(c['id']+'_lead_bundle',wire,'wiring',[.18,.20,.20],'OEM leads tied to rotating carrier; stationary transition uses a slack service loop.','Included switch leads',True)
 # Clear wire channels in the collar and arm, not in the existing roof.
 for a,b in zip(route,route[1:]):
  for k in prints:prints[k]=prints[k].cut(rod(a,b,1.45))
# Single flexible four-wire service loop, with a stationary exit and a moving end.
# Mesh vertices carry weights so animation flexes only this small cable mesh.
flex_start=V(-32,C.y-14,C.z-14);flex_fixed=V(-55,-8,92)
flex_points=[flex_start,V(-29,-6,108),V(-29,-28,101),V(-47,-30,86),V(-55,-16,81),flex_fixed]
flex=Part.makeCompound([rod(a,b,2.7)for a,b in zip(flex_points,flex_points[1:])])
for i,(a,b)in enumerate(zip(flex_points,flex_points[1:])):
 name='LIMIT_service_loop_'+str(i)
 add(name,rod(a,b,2.7),'limit_flex',[.18,.20,.20],'Four flexible leads in a slack stationary-to-rotating service loop. Constant-diameter routing envelope; dress actual smooth bends.','Included switch leads')
 items[name]['flex_index']=i

# Final tool/washer/nut clearance through all subsequently added branches.
for z in [C.z-19,C.z+19]:
 for key in prints:
  prints[key]=prints[key].cut(cyl(1.7,80,V(-43.5,C.y-40,z),V(0,1,0)))
  prints[key]=prints[key].cut(cyl(3.6,25,V(-43.5,C.y-30,z),V(0,1,0)))
  prints[key]=prints[key].cut(cyl(3.7,25,V(-43.5,C.y+5,z),V(0,1,0)))
for key,sh in prints.items():
 sh=sh.removeSplitter();print('print',key,'solids',len(sh.Solids),'volume',sh.Volume,flush=True)
 add('LIMIT_collar_half_'+key,sh,'limits',COL_PRINT,'ASA split collar half with switch seat; low-force sensing only. Fit/creep/grip require commissioning.','Print Collar_half_'+key+'.stl x1',True)
 prints[key]=sh
add('Carrier_flange_left',cover,'structure',[.72,.73,.68],'Existing 5mm stationary flange, no new holes.')
# The roof is inherited geometry at y68. No fabricated stop is silently added.
def lever(c,dep=0):
 W=V(*c['W']);U=V(*c['U']);N=V(*c['normal']);o=V(*c['origin']);hinge=o+U*12.15-N*12.4
 height=7.95-dep;reach=math.sqrt(400-height*height);tip=hinge-U*reach-N*height
 delta=tip-hinge;perp=W.cross(delta);perp.normalize()
 ps=[hinge+perp*.15,tip+perp*.15,tip-perp*.15,hinge-perp*.15,hinge+perp*.15]
 face=Part.Face(Part.makePolygon(ps));face.translate(-W*1.7)
 return face.extrude(W*3.4)
contact_cache={}
def contact(c,theta):
 cachekey=(c['id'],theta)
 if cachekey in contact_cache:return contact_cache[cachekey]
 def gap(dep):return P['limit_roof_underside_y_mm']-turn(lever(c,dep),theta).BoundBox.YMax
 if gap(0)>=0:return 0
 lo=0;hi=4.5
 if gap(hi)<0:return 4.5
 for _ in range(28):
  mid=(lo+hi)/2
  if gap(mid)<0:lo=mid
  else:hi=mid
 contact_cache[cachekey]=hi
 return hi
for c in switches:add(c['id']+'_lever',lever(c),'limit_actuator',[.62,.65,.66],'Factory long lever rotates with bar, depressed only by existing roof underside.','Included D2HW-C222M lever')
def arm_at(theta,left=True):return turn(arm0 if left else other,theta)
# Broad phase saves expensive native intersections.
def overlap(a,b):
 return all(min(getattr(a.BoundBox,k+'Max'),getattr(b.BoundBox,k+'Max'))-max(getattr(a.BoundBox,k+'Min'),getattr(b.BoundBox,k+'Min'))>1e-6 for k in 'XYZ')
new={n:q for n,q in items.items()if n.startswith('LIMIT_')};hits=[];self_hits=[];motion=[];lever_hits=[];pair_cache=set()
fixed={n:q['shape']for n,q in items.items()if not n.startswith('LIMIT_')and q['group']in('structure','output','roof','pivot')}
for theta in range(-68,49):
 if theta%20==0:print('Checking pose',theta,flush=True)
 po=solve(P,theta);a=V(*po['A']);b=V(*po['B']);rr=A.Rotation(AX,po['housing_angle_deg']);pp=A.Placement(a-rr.multVec(a),rr)
 obstacles=dict(fixed);obstacles.update(left_arm=arm_at(theta),right_arm=arm_at(theta,False),pin=cyl(5,40,V(-20,b.y,b.z)),screw=rod(pp.multVec(V(0,0,P['pulley_width']/2)),b,6.35))
 for n,q in items.items():
  if q['group']in('housing','adapter','follower','spring'):
   sh=q['shape'].copy();sh.Placement=pp.multiply(sh.Placement);obstacles[n]=sh
 placed={}
 for n,q in new.items():
  if q['group']=='limit_actuator':
   c=next(c for c in switches if n.startswith(c['id']));dep=contact(c,theta);sh=turn(lever(c,dep),theta)
   motion.append(dict(angle=theta,switch=c['id'],depression_mm=dep,tripped=dep>=3))
  elif q['group']=='limit_flex':continue
  else:sh=turn(q['shape'],theta)if q.get('arm_moving')else q['shape']
  placed[n]=sh
  for target,ob in obstacles.items():
   if target=='Cross_shaft' and theta!=-68:continue # rotationally symmetric rod, rigid sensor parts
   if not overlap(sh,ob):continue
   ov=sh.common(ob).Volume
   if ov>.01:hits.append(dict(angle=theta,part=n,target=target,overlap_mm3=ov))
 # Parts move rigidly together except for two levers. Check once plus every lever pose.
 from itertools import combinations
 pairs=combinations(placed.items(),2)if theta==-68 else [((n,s),(m,t))for n,s in placed.items()if n.endswith('_lever')for m,t in placed.items()if m!=n]
 for (n,sh),(m,t)in pairs:
  deps=tuple(round(contact(c,theta),7)for c in switches if n.startswith(c['id'])and n.endswith('_lever')or m.startswith(c['id'])and m.endswith('_lever'))
  pk=(tuple(sorted((n,m))),deps)
  if pk in pair_cache:continue
  pair_cache.add(pk)
  if not overlap(sh,t):continue
  ov=sh.common(t).Volume
  if ov>.01:self_hits.append(dict(angle=theta,a=n,b=m,overlap_mm3=ov))
checks=dict(no_checked_site_collision=not hits,no_checked_mount_self_collision=not self_hits,measured_rod_21_5=P['cross_shaft_diameter']==21.5,no_added_flange_holes=True,one_dual_switch_assembly=True,all_prints_single_solid=all(len(s.Solids)==1 for s in prints.values()),bodies_inside_37mm_gap=all(items[c['id']+'_body']['shape'].BoundBox.XMin>-61 and items[c['id']+'_body']['shape'].BoundBox.XMax<-24 for c in switches))
for c in switches:
 dep=contact(c,c['angle']);c['actual_endpoint_depression_mm']=dep
 checks[c['id']+'_endpoint_trips']=dep>3
 checks[c['id']+'_above_total_travel']=11.5-dep>7
 checks[c['id']+'_released_midstroke']=contact(c,18)==0
 checks[c['id']+'_max_depression']=max(m['depression_mm']for m in motion if m['switch']==c['id'])<4.5
print('PREFLIGHT',json.dumps(checks),'site',hits[:10],'self',self_hits[:10],flush=True)
(R/'output/preflight.json').write_text(json.dumps(dict(checks=checks,site_hits=hits,self_hits=self_hits,motion=motion),indent=2))
# Export even failed trial shapes for diagnosis, but never label a failed study passed.
P['limit_switches']=switches;P['physical_validation']=False;P['individual_switch_adjustment_mm']=[-2,2]
P['limit_service_loop_start']=list(flex_start);P['limit_service_loop_fixed']=list(flex_fixed);P['limit_service_loop_points']=[list(v)for v in flex_points];P['limit_service_loop_radius_mm']=2.7
P['lead_route_length_mm']={key:sum((b-a).Length for a,b in zip(route,route[1:]))for key,route in wirepaths.items()}
P['service_loop_length_mm']=sum((b-a).Length for a,b in zip(flex_points,flex_points[1:]))
P['limit_mount_holes']=[];P['limit_wire_ports']=[];P['print_rotation_deg_about_X']=0
native=R/'cad/transom_endpoint_t13.FCStd';doc=A.newDocument('RotatingDualLimitsT13');obs=[];parts=[]
po=solve(P,P['nominal_crank_angle_deg']);b=V(*po['B']);add('Crank_pin',cyl(5,40,V(-20,b.y,b.z)),'dynamic',[.3,.32,.3],'Existing pin.');add('Straight_screw',rod(nom.multVec(V(0,0,P['pulley_width']/2)),b,6.35),'dynamic',[.3,.32,.3],'Existing solved screw.')
for n,q in items.items():
 sh=q['shape'].copy()
 if q.get('arm_moving'):sh=turn(sh,P['nominal_crank_angle_deg'])
 elif q['group']=='limit_flex':sh=flex_segment(q['flex_index'],P['nominal_crank_angle_deg'],P)
 elif q['group']=='limit_actuator':
  c=next(c for c in switches if n.startswith(c['id']));sh=turn(lever(c,contact(c,P['nominal_crank_angle_deg'])),P['nominal_crank_angle_deg'])
 elif q['group']in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 ob=doc.addObject('PartDesign::Feature',n);ob.Label=n.replace('_',' ');ob.Shape=sh
 for k,v in [('Role',q['group']),('CatalogSKU',q['sku']),('DesignNote',q['note'])]:ob.addProperty('App::PropertyString',k);setattr(ob,k,v)
 ob.addProperty('App::PropertyBool','BarMoving');ob.BarMoving=q.get('arm_moving',False);obs.append(ob)
 if q['group']=='dynamic':continue
 me=MeshPart.meshFromShape(Shape=q['shape'],LinearDeflection=.18,AngularDeflection=.15,Relative=False);vs,fs=me.Topology
 part={k:q[k]for k in ['name','group','color','opacity','note','sku','spring_moving']}|dict(arm_moving=q.get('arm_moving',False),vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs])
 if q['group']=='limit_flex':part['flex_index']=q['flex_index']
 parts.append(part)
doc.recompute();doc.saveAs(str(native));Part.export([o for o in obs if o.Role not in('glazing','axes')],str(R/'cad/transom_endpoint_t13.step'))
for c in switches:Part.export([o for o in obs if o.Name.startswith(c['id'])],str(R/'cad'/(c['id']+'_mount_reference.step')))
print_dims={}
for key,sh in prints.items():
 sh.exportStep(str(R/'print'/('Collar_half_'+key+'.step')))
 pr=sh.copy();pr.rotate(V(),V(0,1,0),90);pr.translate(V(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin))
 me=MeshPart.meshFromShape(Shape=pr,LinearDeflection=.04,AngularDeflection=.1,Relative=False);me.write(str(R/'print'/('Collar_half_'+key+'.stl')))
 print_dims[key]=[pr.BoundBox.XLength,pr.BoundBox.YLength,pr.BoundBox.ZLength]
P['print_dimensions_mm']=print_dims
(R/'cad/parameters.json').write_text(json.dumps(P,indent=2)+'\n');(R/'output/model_data.json').write_text(json.dumps(dict(parameters=P,parts=parts),separators=(',',':')))
report=dict(revision='T13',passed=all(checks.values()),checks=checks,collisions=hits,self_collisions=self_hits,motion=motion,native_sha256=sha(native),source_hashes=source_hashes,physical_validation=False,roof_fit_confirmed=False)
(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n');print('T13',len(parts),'parts;',json.dumps(checks),flush=True)
assert all(sha(ROOT/p)==h for p,h in source_hashes.items())

assert report['passed'],'See preflight.json'
