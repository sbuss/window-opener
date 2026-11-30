"""Check exposed M4 screw-head envelopes, separately from intended thread engagement."""
import sys,json
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent.parent;d=A.openDocument(str(R/'cad/transom_catalog_rev_g.FCStd'))
parts=[o for o in d.Objects if o.isDerivedFrom('Part::Feature')];hits=[];heads=0
for o in parts:
 if '_M4_' not in o.Name:continue
 f=next(f for f in o.Shape.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-3.5)<.01)
 u=f.Surface.Axis;c=f.CenterOfMass;s=Part.makeCylinder(3.5,4,c-u*2,u);heads+=1
 for b in parts:
  if b==o or not s.BoundBox.intersect(b.Shape.BoundBox):continue
  q=s.common(b.Shape);ov=0 if q.isNull() else q.Volume
  if ov>.1:hits.append({'head':o.Name,'part':b.Name,'overlap_mm3':ov})
# Also check whole fasteners against the opposite side of the spring hinge at nine releases.
P=json.loads((R/'cad/parameters.json').read_text());sys.path.insert(0,str(R.parents[1]/'revisions/rev-f-direct/cad'))
from kinematics import solve
pose=solve(P,P['nominal_crank_angle_deg']);axis=A.Vector(*pose['A']);rot=A.Rotation(A.Vector(1,0,0),pose['housing_angle_deg'])
S=axis+rot.multVec(A.Vector(P['hinge_x'],P['hinge_y'],0)-axis);direction=rot.multVec(A.Vector(0,0,1))
core=[o for o in parts if o.Role in ('housing','adapter','follower')]
release_hits=[]
for release in range(9):
 posed={}
 for o in core:
  t=o.Shape.copy()
  if o.SpringMoving:t.rotate(S,direction,release)
  posed[o.Name]=t
 for o in core:
  if '_M4_' not in o.Name:continue
  for b in core:
   if o.SpringMoving==b.SpringMoving:continue
   a,t=posed[o.Name],posed[b.Name]
   if not a.BoundBox.intersect(t.BoundBox):continue
   z=a.common(t);ov=0 if z.isNull() else z.Volume
   if ov>.1:release_hits.append(dict(release_deg=release,fastener=o.Name,part=b.Name,overlap_mm3=ov))
p=R/'output/fastener_head_verification.json';p.write_text(json.dumps({'heads_checked':heads,'collisions':hits,'release_samples':9,'release_fastener_collisions':release_hits},indent=2)+'\n');print(p.read_text())
