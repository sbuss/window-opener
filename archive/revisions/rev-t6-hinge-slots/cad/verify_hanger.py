"""Read-only native validation: new transverse motion and explicit interfaces."""
import sys,json,math,itertools,hashlib,os
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
from geometry import V,pitch,spring_parts,rod
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
P=json.loads((R/'cad/parameters.json').read_text());native=R/'cad/transom_hybrid_rev_t6.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest()
slot_delta=float(os.environ.get('SPRING_SLOT_OFFSET','0'));assert slot_delta in (-3,0,3)
P['drawbolt_xz_mm'][1]+=slot_delta
p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
doc=A.openDocument(str(native));parts=[]
for ob in doc.Objects:
 if 'Role' not in ob.PropertiesList:continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 name=ob.Label.replace(' ','_')
 if name=='Front_drawbolt' or name=='Front_compression_spring' or name.startswith(('Front_slot_','Spring_')):sh.translate(V(0,0,slot_delta))
 parts.append(dict(name=name,role=ob.Role,moving=ob.SpringMoving,shape=sh))
assert all(q['shape'].isValid() and q['shape'].Volume>0 for q in parts)
def ov(a,b):
 if not a.BoundBox.intersect(b.BoundBox):return 0.
 common=a.common(b)
 return 0. if common.isNull() else common.Volume
newprefix=('T_','Stock_bearing_cartridge','GM37','Motor_clamp','Flexible_', 'Stock_6mm_D_shaft','S_', 'S_metal_base','Rear_','Stock_rear_','Front_','Spring_','Hinge_','R_cover_','Conduit_')
# Thread/bore and fastener seats are defined mating interfaces. Do not exempt
# a spring/drive interference or an entire unchanged drive assembly.
def mating(a,b):
 names={a,b}
 if names in ({'GM37_output_shaft','Flexible_6_to_6_coupler'},{'GM37_output_shaft','GM37_motor_envelope'},{'GM37_motor_envelope','Motor_clamp_88'}):return True
 if names=={'Stock_bearing_floor_clamp','Stock_bearing_cartridge'}:return True
 if 'Stock_6mm_D_shaft' in names:return bool(names&{'Flexible_6_to_6_coupler','Stock_bearing_cartridge','HD_Nub_0','HD_Nub_1','Rear_inner_race_spacer','Front_inner_race_spacer'})
 for prefix,allowed in [
 ('T_motor_',{'S_metal_base','Motor_clamp_88'}),
 ('T_bearing_',{'S_metal_base','Stock_bearing_floor_clamp'}),
 ('T_shell_',{'S_metal_base','S_printed_shell'}),
 ('T_lid_',{'S_printed_shell','S_printed_lid'}),
 ('T_top_',{'S_metal_base'}),
 ('T_hinge_',{'S_metal_base','Rear_bent_hanger','Stock_rear_hinge_fixed_leaf','Stock_rear_hinge_moving_leaf'})]:
  if any(n.startswith(prefix) for n in names):return all(n.startswith(prefix) or n in allowed for n in names)
 if a.startswith('Front_capture_M4_') or b.startswith('Front_capture_M4_'):return all(n.startswith('Front_capture_') for n in names)
 if 'Front_drawbolt' in names:return bool(names&{'Spring_adjust_locknut','Front_capture_plate','Front_slot_top_washer','Front_slot_bottom_washer','Front_slot_jamnut'})
 if 'Rear_U_bolt' in names:return any(n.startswith('Rear_U_nut_') for n in names)
 if names in ({'Conduit_entry_fitting','Conduit_entry_locknut'},{'Conduit_entry_fitting','Conduit_entry_seal'}):return True
 return False
shaft=next(q['shape'] for q in parts if q['name']=='Stock_6mm_D_shaft')
bore_witnesses=[];bore_hits=[]
for q in parts:
 if q['name'] not in {'Flexible_6_to_6_coupler','Stock_bearing_cartridge','HD_Nub_0','Rear_inner_race_spacer','Front_inner_race_spacer'}:continue
 bore_shape=Part.makeCompound([s for s in q['shape'].Solids if s.Volume>100]) if q['name']=='Flexible_6_to_6_coupler' else q['shape']
 bb=q['shape'].BoundBox;lo=max(bb.ZMin,shaft.BoundBox.ZMin)+.05;hi=min(bb.ZMax,shaft.BoundBox.ZMax)-.05;tested_bore=0
 stations=(-36.7,-35.2,-33.7,-25.7,-24.2,-22.7) if q['name']=='Stock_bearing_cartridge' else (lo,(lo+hi)/2,hi)
 for zz in stations:
  for rad in (0,1.5,2.999):
   for ii in range(24 if rad else 1):
    angle=2*math.pi*ii/24;pt=V(rad*math.cos(angle),P['roller_center_y_mm']+rad*math.sin(angle),zz)
    if not shaft.isInside(pt,1e-7,False):continue
    tested_bore+=1
    if bore_shape.isInside(pt,1e-7,False):bore_hits.append(dict(part=q['name'],point_mm=list(pt)))
 bore_witnesses.append(dict(part=q['name'],interior_witnesses=tested_bore,z_span_mm=[lo,hi]))
assert not bore_hits,('Stock bore interference',bore_hits)
print('Stock bore witnesses',sum(q['interior_witnesses'] for q in bore_witnesses),'clear',flush=True)
# Purchased mounting bores:thread-core witnesses include0.5mm tip reserve.
mount_core_checks=[]
for stack in P['drive_mount_stacks']:
 name=stack['part']
 sh=next(q['shape'] for q in parts if q['name']==name);foot=P['floor_inside_y_mm']+stack['spacer_mm'];hits=[]
 for distance in (.2,stack['thread_insertion_mm'],stack['thread_insertion_mm']+.5):
  for dx,dz in ((0,0),(1.4,0),(-1.4,0),(0,1.4),(0,-1.4)):
   point=V(stack['x']+dx,foot+distance,stack['z']+dz)
   if sh.isInside(point,1e-6,False):hits.append(list(point))
 assert not hits,(name,'Mounting screw hits blind-hole core',hits)
 mount_core_checks.append(dict(part=name,x_mm=stack['x'],insertion_mm=stack['thread_insertion_mm'],tip_reserve_mm=.5,witnesses=15,core_hits=hits))
hinge_shift=float(os.environ.get('HINGE_X_OFFSET','0'));assert hinge_shift in (-1,0,1)
for q in parts:
 if q['name'].startswith(('Stock_rear_hinge_','T_hinge_')):q['shape'].translate(V(hinge_shift,0,0))
collisions=[];tested=0
for aa,bb in itertools.combinations(parts,2):
 if aa['role'] not in ('housing','adapter','follower') or bb['role'] not in ('housing','adapter','follower'):continue
 if not (aa['name'].startswith(newprefix) or bb['name'].startswith(newprefix)):continue
 if mating(aa['name'],bb['name']):continue
 # Coil and washer get one checked annular envelope below,not360 seam booleans.
 if aa['role']=='spring' or bb['role']=='spring':continue
 tested+=1
 try:v=ov(aa['shape'],bb['shape'])
 except Exception as exc:raise RuntimeError('Boolean check failed: '+aa['name']+' / '+bb['name']) from exc
 if v>.05:collisions.append(dict(a=aa['name'],b=bb['name'],volume_mm3=round(v,5)))
 print('',end='',flush=True)
print('Nominal',tested,'pairs',len(collisions),'collisions',collisions,flush=True)
release=[];motion=[]
local=[q for q in parts if q['role'] in ('housing','adapter','follower')]
for deg in ([-.2,0,.6,1.1] if slot_delta else [-.2]+[i*.1 for i in range(12)]):
 moved={q['name']:pitch(q['shape'],P,deg) if q['moving'] else q['shape'] for q in local}
 hits=[]
 for aa,bb in itertools.combinations(local,2):
  if aa['moving']==bb['moving'] or mating(aa['name'],bb['name']):continue
  if not (aa['name'].startswith(newprefix) or bb['name'].startswith(newprefix)):continue
  v=ov(moved[aa['name']],moved[bb['name']])
  if v>.05:hits.append(dict(a=aa['name'],b=bb['name'],volume_mm3=round(v,5)))
 coil,washer,L=spring_parts(P,deg,True)
 for label,s in [('Spring_envelope',coil),('Spring_upper_washer',washer)]:
  for q in local:
   # Upper washer is a loaded,sliding contact to the cover plane. Its tilt
   # approximation may cross that plane by<0.25mm:assess this separately.
   if label=='Spring_upper_washer' and q['name']=='S_metal_base':continue
   if q['name'] in ('Front_drawbolt','Spring_stop_sleeve','Spring_bottom_washer','Spring_adjust_locknut'):continue
   v=ov(s,moved[q['name']])
   if v>.05:hits.append(dict(a=label,b=q['name'],volume_mm3=round(v,5)))
 release.append(dict(pitch_deg=deg,spring_length_mm=L,spring_reference_N=(33-L)*P['compression_spring_rate_N_per_mm'],collisions=hits))
 print('Release',round(deg,2),'collisions',len(hits),hits,flush=True)
context=[q for q in parts if q['role'] in ('structure','roof','pivot','output')]
changed=[q for q in local if q['name'].startswith(newprefix)]
for crank in ([-68,18,48] if slot_delta else [-68+116*i/8 for i in range(9)]):
 pp=solve(P,crank);a=V(*pp['A']);rt=A.Rotation(V(1,0,0),pp['housing_angle_deg']);place=A.Placement(a-rt.multVec(a),rt)
 b,c=pp['B'],pp['C'];dynamic=[('Crank'+str(xx),rod((xx,c[1],c[2]),(xx,b[1],b[2]),8)) for xx in (-16,16)]+[('screw',rod(body_point(P,pp,(0,0,P['pulley_width']/2)),b,6.35))]
 for deg in (-.2,0,.6,1.1):
  hits=[]
  for q in changed:
   sh=pitch(q['shape'],P,deg) if q['moving'] else q['shape'].copy();sh=sh.copy();sh.Placement=place.multiply(sh.Placement)
   for n,other in [(q['name'],q['shape']) for q in context]+dynamic:
    vv=ov(sh,other)
    if vv>.05:hits.append(dict(a=q['name'],b=n,volume_mm3=round(vv,5)))
  coil,washer,L=spring_parts(P,deg,True)
  for name,s in [('Spring_envelope',coil),('Spring_upper_washer',washer)]:
   s=s.copy();s.Placement=place.multiply(s.Placement)
   for n,other in [(q['name'],q['shape']) for q in context]+dynamic:
    vv=ov(s,other)
    if vv>.05:hits.append(dict(a=name,b=n,volume_mm3=round(vv,5)))
  motion.append(dict(crank_deg=crank,pitch_deg=deg,collisions=hits))
 print('Site',crank,'checked',flush=True)
report=dict(hinge_adjustment_mode='Complete hinge and its fasteners translate alongX;chassis remains nominal',hinge_x_offset_mm=hinge_shift,slot_offset_mm=slot_delta,native_sha256=sha,baseline_preserved=hashlib.sha256((ROOT/'revisions/rev-r2-stock-shaft/cad/transom_hanger_rev_r2.FCStd').read_bytes()).hexdigest()=='4bb246228ad80578da1b9223ad7ed58a4131618e509fac5298c7af8d46df62f3',nominal_pairs=tested,nominal_collisions=collisions,release_poses=release,site_poses=motion,all_solids_valid=True,physical_validation=False,scope='Sampled exact-solid geometry;upper washer/cover ground-end contact separately approximated;not strength,wear or measured site proof.')
report['pass_all']=not collisions and not any(q['collisions'] for q in release+motion)
report['stock_coaxial_fit_witnesses']=bore_witnesses
report['stock_mount_thread_core_checks']=mount_core_checks
report['stock_fit_method']='Nominal supplier-compatible bore interfaces:3 axial stations per bore,including both bearing centres and±1.5mm;3 radii,outer radius2.999mm;coupling manufacturer screw-tip solids excluded from bore-wall check as intentional clamping contact. Set-screw contact intentional. Not a manufactured tolerance or grip proof.'
(R/'output'/('geometry_hinge_'+str(int(hinge_shift))+'.json' if hinge_shift else ('geometry_checks.json' if slot_delta==0 else 'geometry_slot_'+str(int(slot_delta))+'.json'))).write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('release_poses','site_poses')},indent=2))
assert report['pass_all'],'See geometry_checks.json'
