import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
r=Path(__file__).resolve().parents[1];sys.path.insert(0,str(r/'cad'))
import FreeCAD as A,Part,spring_geometry as sg
sys.path.insert(0,str(r.parents[1]/'revisions/rev-f-direct/cad'));from kinematics import solve
V=A.Vector;p=json.loads((r/'cad/parameters.json').read_text());pose=solve(p,18);a=V(*pose['A']);rot=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(r/'cad/transom_machined_rev_q.FCStd'));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
original=sg.seat_offset;S=V(18,-54,0)
for t,tilt,name in [(8,-10,'Machined_front_drop'),(8.9,10,'Machined_body')]:
 a=V(*p['spring_fixed_xy_mm'],-26.5);b=V(*p['spring_moving_xy_mm'],-26.5);b=S+A.Rotation(V(0,0,1),t).multVec(b-S)
 other=q[name].copy()
 if name=='Machined_body':other.rotate(S,V(0,0,1),t)
 for eps in [0,.001,.005,.01,.02]:
  sg.seat_offset=lambda shift:original(shift)+sg.CAD_SEAT_CLEARANCE-eps
  sh=sg.spring_shape(tuple(a),tuple(b),True,hook_tilt_deg=tilt)
  values=[(i,s.common(other).Volume,s.Volume) for i,s in enumerate(sh.Solids) if s.BoundBox.intersect(other.BoundBox)]
  print(t,tilt,eps,values,flush=True)
