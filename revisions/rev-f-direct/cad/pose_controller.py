"""Analytic FreeCAD pose helper for Rev F; no edits to earlier revisions."""
import json,math
from pathlib import Path
import FreeCAD as App,Part
from kinematics import solve,body_point
ROOT=Path(__file__).resolve().parent.parent
P=json.loads((ROOT/'cad/parameters.json').read_text());V=App.Vector
B=json.loads((ROOT.parents[1]/'revisions/rev-b/cad/parameters.json').read_text())
cs=B['oring_section_mm']*math.sqrt(B['oring_id_mm']/B['groove_root_diameter_mm'])
CY=-(P['pulley_od']/2+B['groove_root_diameter_mm']/2+cs-B['tire_compression_mm'])
def placement(pose):
 a=V(*pose['A']);r=App.Rotation(V(1,0,0),pose['housing_angle_deg']);return App.Placement(a-r.multVec(a),r)
def rod(a,b,r):
 a,b=V(*a),V(*b);v=b-a;return Part.makeCylinder(r,v.Length,a,v.normalize())
def attach(doc):
 undo=placement(solve(P,doc.MotionParameters.CrankAngleDegrees)).inverse();release0=doc.MotionParameters.ReleaseAngleDegrees;bases={}
 for ob in doc.Objects:
  if hasattr(ob,'Role') and (ob.Role in ('housing','follower','adapter','spring') or ob.Name=='Carriage_hinge_axis'):
   s=ob.Shape.copy();s.Placement=undo.multiply(s.Placement)
   if ob.SpringMoving:s.rotate(V(P['hinge_x'],CY,0),V(0,0,1),-release0)
   bases[ob.Name]=s
 def set_pose(angle,release=0):
  pose=solve(P,float(angle));tr=placement(pose)
  for name,base in bases.items():
   s=base.copy();ob=doc.getObject(name)
   if ob.SpringMoving:s.rotate(V(P['hinge_x'],CY,0),V(0,0,1),release)
   s.Placement=tr.multiply(s.Placement);ob.Shape=s
  b,c=pose['B'],pose['C']
  for x,side in [(-16,'left'),(16,'right')]:doc.getObject('Crank_cheek_'+side).Shape=rod((x,c[1],c[2]),(x,b[1],b[2]),8)
  doc.Crank_pin.Shape=Part.makeCylinder(5,40,V(-20,b[1],b[2]),V(1,0,0))
  doc.Straight_exposed_screw.Shape=rod(body_point(P,pose,(0,0,P['pulley_width']/2)),b,6.35)
  doc.MotionParameters.CrankAngleDegrees=float(angle);doc.MotionParameters.HousingAngleDegrees=pose['housing_angle_deg'];doc.MotionParameters.ReleaseAngleDegrees=release
  if App.GuiUp:
   for ob in doc.Objects:
    if hasattr(ob,'Role') and ob.Role=='spring':ob.ViewObject.Visibility=release==0
  doc.recompute();return pose
 return set_pose
