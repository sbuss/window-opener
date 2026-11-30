"""Targeted retained-stop and catalog spring travel checks on saved solids."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=A.Vector(*p['A']);rot=A.Rotation(A.Vector(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot);S=A.Vector(P['hinge_x'],P['hinge_y'],0)
d=A.openDocument(str(R/'cad/transom_value_rev_p.FCStd'));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('follower','adapter','spring','housing'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
out=[]
for fixed,moving in [(-166,-160),(-54,-48)]:
 pin=q['Internal_stop_sleeve_'+str(fixed)];rib=q['Custom_moving_rib_'+str(moving)]
 def collision(t):
  s=rib.copy();s.rotate(S,A.Vector(0,0,1),t);c=s.common(pin);return 0 if c.isNull() else c.Volume
 assert collision(8)<.001 and collision(10)>.01
 lo,hi=8.,10.
 for _ in range(20):
  mid=(lo+hi)/2
  if collision(mid)>1e-5:hi=mid
  else:lo=mid
 out.append({'station_z_mm':fixed,'first_nominal_stop_contact_deg':hi,'maximum_catalog_eye_length_mm':80})
 for yy in P['spring_anchor_y_range_mm']:
  fixed=A.Vector(-26,-47,0);moving=A.Vector(-26,yy,0)
  moving=S+A.Rotation(A.Vector(0,0,1),hi).multVec(moving-S)
  assert (moving-fixed).Length<80

(R/'output/stop_checks.json').write_text(json.dumps(dict(stations=out,scope='Nominal solid contact plus catalog extension length. Not a proof-load test; cut/fastener tolerances and spring preload must be checked on hardware.'),indent=2)+'\n');print(json.dumps(out,indent=2))
