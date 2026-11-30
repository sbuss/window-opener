"""FreeCAD GUI pose helper. Edits only the current Rev D document, not prior revisions."""
import json,math
from pathlib import Path
import FreeCAD as App,Part
from kinematics import solve,body_point
ROOT=Path(__file__).resolve().parent.parent
P=json.loads((ROOT/'cad/parameters.json').read_text())
V=App.Vector

def placement(pose):
 a=V(*pose['A']);r=App.Rotation(V(1,0,0),pose['housing_angle_deg'])
 return App.Placement(a-r.multVec(a),r)

def rod(a,b,r):
 a,b=V(*a),V(*b);v=b-a;return Part.makeCylinder(r,v.Length,a,v.normalize())

def attach(doc):
 initial=solve(P,doc.MotionParameters.CrankAngleDegrees);undo=placement(initial).inverse();bases={}
 for ob in doc.Objects:
  if hasattr(ob,'Role') and ob.Role in ('housing','follower','adapter'):
   s=ob.Shape.copy();s.Placement=undo.multiply(s.Placement);bases[ob.Name]=s
 def set_pose(angle):
  pose=solve(P,float(angle));tr=placement(pose)
  for name,base in bases.items():
   s=base.copy();s.Placement=tr.multiply(s.Placement);doc.getObject(name).Shape=s
  b,c=pose['B'],pose['C']
  for x,side in [(-16,'left'),(16,'right')]:doc.getObject('Crank_cheek_'+side).Shape=rod((x,c[1],c[2]),(x,b[1],b[2]),8)
  doc.Crank_pin.Shape=Part.makeCylinder(5,40,V(-20,b[1],b[2]),V(1,0,0))
  doc.Straight_exposed_screw.Shape=rod(body_point(P,pose,(0,0,P['pulley_width']/2)),b,6.35)
  doc.MotionParameters.CrankAngleDegrees=float(angle);doc.MotionParameters.HousingAngleDegrees=pose['housing_angle_deg'];doc.recompute()
  return pose
 return set_pose
