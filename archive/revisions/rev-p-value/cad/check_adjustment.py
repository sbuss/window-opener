"""Independently check full eye-adjustment extremes and spring/tool retention geometry."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
from spring_geometry import spring_shape
R=Path(__file__).resolve().parents[1];PR=R.parents[1];sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
V=A.Vector;P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);r=A.Rotation(V(1,0,0),p['housing_angle_deg']);inv=A.Placement(a-r.multVec(a),r).inverse();S=V(P['hinge_x'],P['hinge_y'],0)
doc=A.openDocument(str(R/'cad/transom_value_rev_p.FCStd'));qs=[]
for o in doc.Objects:
 if 'Role' not in o.PropertiesList or o.Role not in ('housing','adapter','follower'):continue
 sh=o.Shape.copy();sh.Placement=inv.multiply(sh.Placement);qs.append(dict(name=o.Label.replace(' ','_'),shape=sh,moving=o.SpringMoving))
def transformed(q,y,deg):
 sh=q['shape'].copy()
 if q['name'].startswith('Extension_anchor_') and '_1_' in q['name']:sh.translate(V(0,y+102,0))
 if q['moving']:sh.rotate(S,V(0,0,1),deg)
 return sh

def ov(a,b):
 if not a.BoundBox.intersect(b.BoundBox):return 0
 s=a.common(b);return 0 if s.isNull() else s.Volume
coll=[];lengths=[];checks=0
for y in (-107,-102,-95):
 for deg in (0,4,8,8.82):
  pool=[(q,transformed(q,y,deg)) for q in qs]
  for q,sh in pool:
   if not (q['name'].startswith('Extension_anchor_') and '_1_' in q['name']):continue
   for b,s in pool:
    if q['name']==b['name']:continue
    pair=q['name']+' '+b['name']
    if 'Extension_anchor_' in b['name'] and ('_screw' in pair and ('_clampnut' in pair or '_retainer' in pair)):continue
    checks+=1;x=ov(sh,s)
    if x>.05:coll.append(dict(y=y,release=deg,a=q['name'],b=b['name'],volume_mm3=x))
  for z,off in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
   aa=V(-26,-47,z+off);bb=S+A.Rotation(V(0,0,1),deg).multVec(V(-26,y,z+off)-S);L=(bb-aa).Length
   lengths.append(L);sh=spring_shape(tuple(aa),tuple(bb),True)
   for b,s in pool:
    checks+=1;x=ov(sh,s)
    if x>.05:coll.append(dict(y=y,release=deg,a='Spring_'+str(z),b=b['name'],volume_mm3=x))
# CAD nominal pin stacks: require fully engaged3.2mm outer plain nuts and positive tip projection.
stack=[dict(station='rear fixed',length=20,required_mm=3.175+11),dict(station='rear moving',length=25,required_mm=9.175+11),dict(station='front fixed',length=30,required_mm=21.975+3.2),dict(station='front moving',length=20,required_mm=21.975+3.2-6)]
for q in stack:q['tip_projection_mm']=q['length']-q['required_mm'];assert q['tip_projection_mm']>=.8
out=dict(poses=12,spring_shapes_checked=24,pair_checks=checks,collisions=coll,pass_all=not coll,length_range_mm=[min(lengths),max(lengths)],catalog_range_mm=[48,80],eye_pin_stacks=stack,eye_wire_mm=1.2,washer_face_gap_mm=2.6,scope='Rigid clearances across three anchor settings and four release poses. 8mm spring body clearance envelope; hook transitions simplified. No measured spring-force curve or tolerance proof.',physical_validation=False)
(R/'output/adjustment_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));assert out['pass_all']
