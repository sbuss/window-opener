"""CAD-derived virtual section of one of the four Q13 spring bearing seats."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
D=json.loads((R/'output/model_data.json').read_text());P=D['parameters'];pose=solve(P,P['nominal_crank_angle_deg']);a=V(*pose['A']);rot=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';doc=A.openDocument(str(native));q={}
for o in doc.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
c=V(*P['spring_fixed_xy_mm'],-26.5);b=V(*P['spring_moving_xy_mm'],-26.5);u=b-c;u.normalize();v=V(-u.y,u.x,0)
crop=Part.makeBox(18,18,13,c-V(9,9,6.5))
half=Part.makeBox(25,50,30,V(-25,-25,-15));half.rotate(V(),V(0,0,1),math.degrees(math.atan2(v.y,v.x)));half.translate(c)
plate=q['Machined_front_drop'].common(crop).common(half)
name=next(n for n in q if n.startswith('Extension_spring_') and n.endswith('-54'))
spring=Part.makeCompound([s.common(crop) for s in q[name].Solids if s.BoundBox.intersect(crop.BoundBox)])
parts=[]
for name,sh,group,col in [('Spring_seat_virtual_section',plate,'adapter',[.67,.73,.75]),(name,spring,'spring',[.35,.38,.37])]:
 assert sh.isValid() and sh.Volume>0
 mesh=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.015,AngularDeflection=.08,Relative=False)
 points,facets=mesh.Topology
 parts.append(dict(name=name,group=group,spring_moving=False,color=col,opacity=1,vertices=[[p.x,p.y,p.z] for p in points],faces=[list(t) for t in facets]))
D['parts']=parts;D['native_sha256']=hashlib.sha256(native.read_bytes()).hexdigest();D['detail_scope']='Virtual half-section of actual front seat and cropped spring envelope. Hook transitions illustrative;not a manufactured section.'
(R/'output/seat_detail_data.json').write_text(json.dumps(D,separators=(',',':')))
print('Saved CAD-derived Q13 seat section',len(parts),'parts')
