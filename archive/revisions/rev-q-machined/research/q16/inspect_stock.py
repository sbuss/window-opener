import sys,json
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
for rev,file in [('rev-p-value','transom_value_rev_p'),('rev-q-machined','transom_machined_rev_q')]:
 R=ROOT/'revisions'/rev;P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=A.Vector(*p['A']);rot=A.Rotation(A.Vector(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
 d=A.openDocument(str(R/'cad'/f'{file}.FCStd'))
 for o in d.Objects:
  n=o.Label.replace(' ','_')
  if not (n.startswith('Bearing_post_') or n in ('Flexible_6_to_6_coupler','Stock_6mm_D_shaft','HD_Nub_0','Internal_pivot_pin_-54','Internal_moving_bush_-54')):continue
  sh=o.Shape.copy();sh.Placement=nom.inverse().multiply(sh.Placement);b=sh.BoundBox
  print(rev,n,'bbox',tuple(round(x,4) for x in (b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax)))
  cs=set();ps=set()
  for f in sh.Faces:
   s=f.Surface
   if type(s).__name__=='Cylinder':cs.add((round(s.Radius,4),tuple(round(x,4) for x in s.Center),tuple(round(x,4) for x in s.Axis)))
   if type(s).__name__=='Plane':
    v=f.normalAt(0,0)
    if abs(v.z)>.999 or abs(v.y)>.999:ps.add((round(f.Area,3),tuple(round(x,4) for x in f.CenterOfMass),tuple(round(x,4) for x in v)))
  print('cyl',sorted(cs));print('planes',sorted(ps,reverse=True)[:18])
 A.closeDocument(d.Name)
