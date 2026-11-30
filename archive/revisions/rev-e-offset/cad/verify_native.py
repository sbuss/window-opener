import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
from kinematics import solve,alignment_error
root=Path(__file__).resolve().parent.parent
p=json.loads((root/'cad/parameters.json').read_text());r=json.loads((root/'output/verification.json').read_text())
doc=App.openDocument(str(root/'cad/transom_offset_rev_e.FCStd'))
parts=[o for o in doc.Objects if o.isDerivedFrom('Part::Feature')]
assert len(parts)==r['native_component_shapes']
assert all(o.Shape.isValid() and o.Shape.Volume>0 for o in parts)
assert not r['site_collisions']
assert not r['spring_motion_internal_interferences'] and not r['combined_site_interferences'] and not r['new_transmission_internal_overlaps']
assert abs(doc.MotionParameters.CrankAngleDegrees-p['nominal_crank_angle_deg'])<1e-7
# The line through the tube's centers and the exposed screw must have parallel axes.
tube=doc.Operator_tube.Shape;straight=doc.Straight_exposed_screw.Shape
pose=solve(p,p['nominal_crank_angle_deg']);assert alignment_error(p,pose)<1e-8
# Validate the nonzero trunnion-offset branch too, so future measurements remain meaningful.
for offset in (-12,7,16):
 q=dict(p,housing_pivot_y=offset)
 for angle in (-68,0,18,48):assert alignment_error(q,solve(q,angle))<1e-8
step=Part.read(str(root/'cad/transom_offset_rev_e.step'))
physical=[o for o in parts if o.Role not in ('axes','glazing','rejected')]
native_volume=sum(o.Shape.Volume for o in physical)
assert abs(step.Volume-native_volume)<max(1,native_volume)*1e-7
# Exercise the same geometry update callback used by the FreeCAD slider, in memory.
from pose_controller import attach
update=attach(doc)
for angle in (-68,0,48,18):
 state=update(angle);axis=App.Vector(*state['axis_unit'])
 for name in ('Operator_tube','Straight_exposed_screw'):
  axes=[f.Surface.Axis for f in doc.getObject(name).Shape.Faces if isinstance(f.Surface,Part.Cylinder)]
  assert axes and all(abs(a.dot(axis))>1-1e-8 for a in axes),(name,angle,axes,axis)
def center(shape):
 return sum((s.CenterOfMass*s.Volume for s in shape.Solids),App.Vector())/sum(s.Volume for s in shape.Solids)
nominal_input=center(doc.Timing_pulley_20T_input.Shape)
# Verify actual pulley cylinder axes and center spacing under combined motions.
for angle,release in [(-68,8),(0,4),(48,8),(18,0)]:
 state=update(angle,release);axis=App.Vector(*state['axis_unit']);centers=[]
 for name in ('Timing_pulley_20T_input','Timing_pulley_20T_roller'):
  shape=doc.getObject(name).Shape
  axes=[f.Surface.Axis for f in shape.Faces if isinstance(f.Surface,Part.Cylinder)]
  assert axes and all(abs(a.dot(axis))>1-1e-8 for a in axes)
  centers.append(center(shape))
 assert abs((centers[0]-centers[1]).Length-45)<1e-7
# Reattaching to a saved nonzero release must not double the release rotation.
update(0,8);again=attach(doc);again(18,0)
assert (center(doc.Timing_pulley_20T_input.Shape)-nominal_input).Length<1e-7
# No document save: keep the saved nominal pose/presentation intact.
r['native_file_reopened']={'pose_callback_axis_checks':True,'combined_release_belt_axis_checks':True,'valid_shapes':len(parts),'nominal_pose_deg':doc.MotionParameters.CrankAngleDegrees,'step_volume_agrees':True,'offset_solver_checked':True}
(root/'output/verification.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r['native_file_reopened'],indent=2))
