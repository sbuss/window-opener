"""One independent batch of exact-solid site checks; three batches cover 27 poses."""
import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point
from spring_geometry import spring_shape
batch=int(sys.argv[1]);assert batch in (0,1,2)
P=json.loads((R/'cad/parameters.json').read_text());S=V(18,-54,0)
def bp(t):
 p=solve(P,t);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-rot.multVec(a),rot)
_,nom=bp(P['nominal_crank_angle_deg']);native=R/'cad/transom_machined_rev_q.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest();d=A.openDocument(str(native));Q=[]
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 sh=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 Q.append(dict(name=o.Label.replace(' ','_'),role=o.Role,moving=o.SpringMoving,shape=sh))
def at(q,t):
 s=q['shape'].copy()
 if q['moving']:s.rotate(S,V(0,0,1),t)
 return s
def ov(a,b):
 if not a.BoundBox.intersect(b.BoundBox):return 0
 return a.common(b).Volume
def rod(a,b,r):
 a,b=V(*a),V(*b);u=b-a;return Part.makeCylinder(r,u.Length,a,u.normalize())
context=[q for q in Q if q['role'] in ('structure','roof','pivot','output')]
changed=[q for q in Q if q['role'] in ('housing','adapter','follower') and q['name'].startswith(('Clevis_anchor_','Rear_drop_','Front_capture_','Direct_pipe_','Existing_yoke_','Existing_worm_','Existing_cover_','Existing_swivel_','Machined_','Q_','Extension_anchor_-166_','Internal_','GM37','Motor_clamp','Flexible_','Stock_6mm','Stock_bearing','Pivot_end_shim','Bearing_post_24','Rear_inner','Integral_bearing','Access_hole','Cable_gland','Conduit_'))]
collisions=[];poses=[]
for i in range(batch,9,3):
 t=-68+116*i/8;p,place=bp(t);b,c=p['B'],p['C'];dynamic=[('Crank'+str(x),rod((x,c[1],c[2]),(x,b[1],b[2]),8)) for x in (-16,16)]+[('screw',rod(body_point(P,p,(0,0,P['pulley_width']/2)),b,6.35))]
 for rel in (-2,0,4,8):
  for q in changed:
   sh=at(q,rel);sh.Placement=place.multiply(sh.Placement)
   for n,s in [(q['name'],q['shape']) for q in context]+dynamic:
    v=ov(sh,s)
    if v>.05:collisions.append(dict(crank=t,release=rel,a=q['name'],b=n,volume_mm3=round(v,5)))
  # Rebuilt spring envelopes against surrounding structure and output linkage.
  for station,off in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
   E=station+off;aa=V(*P['spring_fixed_xy_mm'],E);bb=V(*P['spring_moving_xy_mm'],E)
   bb=S+A.Rotation(V(0,0,1),rel).multVec(bb-S)
   sh=spring_shape(tuple(aa),tuple(bb),True);sh.Placement=place.multiply(sh.Placement)
   for n,other in [(q['name'],q['shape']) for q in context]+dynamic:
    v=sum(ov(sol,other) for sol in sh.Solids)
    if v>.05:collisions.append(dict(crank=t,release=rel,a='Spring_envelope_'+str(E),b=n,volume_mm3=round(v,5)))
  poses.append([t,rel]);print('Site batch',batch,'pose',t,rel,'collisions',len(collisions),flush=True)
assert hashlib.sha256(native.read_bytes()).hexdigest()==sha
out=dict(batch=batch,poses=poses,collisions=collisions,native_sha256=sha,scope='Changed parts against existing modeled structure and dynamic crank/screw, sampled exact-solid intersections.')
(R/'output'/f'site_batch_{batch}.json').write_text(json.dumps(out,indent=2)+'\n')
assert not collisions,collisions
