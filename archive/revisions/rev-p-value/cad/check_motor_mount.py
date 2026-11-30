"""Check seating/load-path continuity, not just absence of collisions, on saved CAD."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(R/'cad/transom_value_rev_p.FCStd'));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('follower','adapter','spring','housing'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
CY=P['roller_center_y_mm'];F=CY-27;T=P['plate_thickness_mm'];checks=[]
def annulus(x,y,z):
 outer=Part.Wire(Part.makeCircle(3,V(x,y,z),V(0,1,0)))
 inner=Part.Wire(Part.makeCircle(2,V(x,y,z),V(0,1,0)))
 return Part.Face(outer).cut(Part.Face(inner))
clamp=q['Motor_clamp_88']
# Support checks at all six drivetrain feet. Manufacturer STEP coordinates for
# bearing posts use rounded datums; allow 0.002 mm, not visible gaps.
for z in (-88,-24,24):
 target=clamp if z==-88 else q['Bearing_post_'+str(z).replace('-','m')]
 height=10 if z==-88 else 3
 for x in (-16,16):
  spacer=q['Spacer_88_'+str(x).replace('-','m')] if z==-88 else q['Bearing_riser_'+str(z).replace('-','m')+'_'+str(x).replace('-','m')]
  planes=[f for f in target.Faces if type(f.Surface).__name__=='Plane' and f.normalAt(0,0).y<-.999 and abs(f.CenterOfMass.y-(F+height))<.002]
  seat=annulus(x,F+height,z);areas=[]
  for face in planes:
   aligned=face.copy();aligned.translate(V(0,F+height-face.CenterOfMass.y,0));areas.append(aligned.common(seat).Area)
  area=sum(areas);gap=spacer.distToShape(target)[0]
  assert gap<.002 and area>14,(z,x,gap,area)
  assert abs(spacer.BoundBox.YMin-F)<.002 and abs(spacer.BoundBox.YMax-(F+height))<.002
  # Native screws are modeled along +Y; use their saved endpoints and centers.
  bolt=q[f'Base_M4_{z}_{x}'];bb=bolt.BoundBox
  assert abs((bb.XMin+bb.XMax)/2-x)<.002 and abs((bb.ZMin+bb.ZMax)/2-z)<.002
  assert abs(bb.YMin-(F-T-4))<.002 # head seats against floor underside
  engagement=bb.YMax-(F+height)
  assert 4<engagement<6,(z,x,engagement)
  checks.append(dict(z_mm=z,x_mm=x,spacer_mm=height,seat_gap_mm=gap,bearing_contact_area_mm2=area,screw_nominal_engagement_mm=engagement))
# Check actual bore axis and foot hole axes from the vendor surfaces after placement.
bores=[f.Surface for f in clamp.Faces if type(f.Surface).__name__=='Cylinder' and abs(f.Surface.Radius-18.5)<1e-6]
assert bores and all(abs(s.Center.x)<.002 and abs(s.Center.y-(CY+7))<.002 and abs(s.Axis.z)>.999 for s in bores)
for x in (-16,16):
 holes=[f.Surface for f in clamp.Faces if type(f.Surface).__name__=='Cylinder' and abs(f.Surface.Radius-2)<1e-5 and abs(f.Surface.Axis.y)>.999 and abs(f.Surface.Center.x-x)<.002 and abs(f.Surface.Center.z+88)<.002]
 assert holes,(x,'missing M4 mounting hole')
# Regression: the previous inverted orientation MUST fail the contact criterion.
inverted=clamp.copy();inverted.rotate(V(0,CY+7,-88),V(0,0,1),180)
oldgaps=[q['Spacer_88_'+str(x).replace('-','m')].distToShape(inverted)[0] for x in (-16,16)]
assert min(oldgaps)>2
out=dict(pass_all=True,foot_checks=checks,motor_bore_center_y_mm=CY+7,shaft_center_y_mm=CY,legacy_inversion_gap_mm=oldgaps,legacy_orientation_rejected=True,scope='Nominal CAD contact, mounting-hole alignment and screw engagement. Six feet checked. Not a clamp torque, pullout, stiffness or physical fit test.')
(R/'output/motor_mount_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
