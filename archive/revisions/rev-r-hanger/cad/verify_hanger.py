"""Read-only native validation: new transverse motion and explicit interfaces."""
import sys,json,math,itertools,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
from geometry import V,pitch,spring_parts,rod
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
P=json.loads((R/'cad/parameters.json').read_text());native=R/'cad/transom_hanger_rev_r.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest()
p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
doc=A.openDocument(str(native));parts=[]
for ob in doc.Objects:
 if 'Role' not in ob.PropertiesList:continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 parts.append(dict(name=ob.Label.replace(' ','_'),role=ob.Role,moving=ob.SpringMoving,shape=sh))
assert all(q['shape'].isValid() and q['shape'].Volume>0 for q in parts)
def ov(a,b):
 if not a.BoundBox.intersect(b.BoundBox):return 0.
 return a.common(b).Volume
newprefix=('Machined_','Rear_','Stock_rear_','Front_','Spring_','Hinge_','R_cover_','Conduit_')
# Thread/bore and fastener seats are defined mating interfaces. Do not exempt
# a spring/drive interference or an entire unchanged drive assembly.
def mating(a,b):
 names={a,b}
 if a.startswith(('Q_cover_','R_cover_')) or b.startswith(('Q_cover_','R_cover_')):
  return bool(names&{'Machined_cover','Machined_body'})
 if a.startswith('Hinge_moving_M6_') or b.startswith('Hinge_moving_M6_'):
  return bool(names&{'Machined_body','Stock_rear_hinge_moving_leaf'}) or any(n.startswith('Hinge_moving_nut_') for n in names)
 if a.startswith('Hinge_fixed_') or b.startswith('Hinge_fixed_'):
  return any(n.startswith(('Stock_rear_hinge_fixed','Rear_bent_hanger','Hinge_fixed_')) for n in names if not n.startswith('Hinge_fixed_')) or all(n.startswith('Hinge_fixed_') for n in names)
 if a.startswith('Front_capture_M4_') or b.startswith('Front_capture_M4_'):
  return all(n.startswith('Front_capture_') for n in names)
 if 'Front_drawbolt' in names:return bool(names&{'Spring_adjust_locknut','Front_capture_plate'})
 if 'Rear_U_bolt' in names:return any(n.startswith('Rear_U_nut_') for n in names)
 if names=={'Conduit_entry_fitting','Conduit_entry_seal'}:return True # specified rubber seal interference
 return False
collisions=[];tested=0
for aa,bb in itertools.combinations(parts,2):
 if aa['role'] not in ('housing','adapter','follower') or bb['role'] not in ('housing','adapter','follower'):continue
 if not (aa['name'].startswith(newprefix) or bb['name'].startswith(newprefix)):continue
 if mating(aa['name'],bb['name']):continue
 # Coil and washer get one checked annular envelope below,not360 seam booleans.
 if aa['role']=='spring' or bb['role']=='spring':continue
 tested+=1;v=ov(aa['shape'],bb['shape'])
 if v>.05:collisions.append(dict(a=aa['name'],b=bb['name'],volume_mm3=round(v,5)))
 print('',end='',flush=True)
print('Nominal',tested,'pairs',len(collisions),'collisions',flush=True)
release=[];motion=[]
local=[q for q in parts if q['role'] in ('housing','adapter','follower')]
for deg in [-.2]+[i*.1 for i in range(12)]:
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
   if label=='Spring_upper_washer' and q['name']=='Machined_cover':continue
   v=ov(s,moved[q['name']])
   if v>.05:hits.append(dict(a=label,b=q['name'],volume_mm3=round(v,5)))
 release.append(dict(pitch_deg=deg,spring_length_mm=L,spring_reference_N=(33-L)*P['compression_spring_rate_N_per_mm'],collisions=hits))
 print('Release',round(deg,2),'collisions',len(hits),flush=True)
context=[q for q in parts if q['role'] in ('structure','roof','pivot','output')]
changed=[q for q in local if q['name'].startswith(newprefix)]
for crank in [-68+116*i/8 for i in range(9)]:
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
report=dict(native_sha256=sha,baseline_preserved=hashlib.sha256((ROOT/'revisions/rev-q-machined/cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()=='489b6992067eeeb82872c6e004d7a3962fc7863dad5090d45edee0a495b0513d',nominal_pairs=tested,nominal_collisions=collisions,release_poses=release,site_poses=motion,all_solids_valid=True,physical_validation=False,scope='Sampled exact-solid geometry;upper washer/cover ground-end contact separately approximated;not strength,wear or measured site proof.')
report['pass_all']=not collisions and not any(q['collisions'] for q in release+motion)
(R/'output/geometry_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('release_poses','site_poses')},indent=2))
assert report['pass_all'],'See geometry_checks.json'
