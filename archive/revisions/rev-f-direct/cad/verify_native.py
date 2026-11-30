"""Reopen native/STEP; test actual CAD shaft axes through both independent motions."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
from kinematics import solve,alignment_error,body_point
from pose_controller import attach,CY
root=Path(__file__).resolve().parent.parent
p=json.loads((root/'cad/parameters.json').read_text());report=json.loads((root/'output/verification.json').read_text())
doc=App.openDocument(str(root/'cad/transom_direct_rev_f.FCStd'))
parts=[o for o in doc.Objects if o.isDerivedFrom('Part::Feature')]
assert len(parts)==report['native_component_shapes']
assert all(o.Shape.isValid() and o.Shape.Volume>0 for o in parts)
for key in ('site_collisions','local_release_interferences','combined_motion_interferences','moving_internal_interferences'):assert not report[key],key
physical=[o for o in parts if o.Role not in ('axes','glazing','rejected')]
step=Part.read(str(root/'cad/transom_direct_rev_f.step'))
volume=sum(o.Shape.Volume for o in physical)
assert abs(step.Volume-volume)<volume*1e-7
def center(s):return sum((x.CenterOfMass*x.Volume for x in s.Solids),App.Vector())/sum(x.Volume for x in s.Solids)
initial=center(doc.GM37_motor.Shape);update=attach(doc);checked=[]
for angle,release in [(-68,0),(-68,8),(0,4),(48,0),(48,8),(18,0)]:
 state=update(angle,release);axis=App.Vector(*state['axis_unit']);assert alignment_error(p,state)<1e-8
 for name in ('Operator_tube','Straight_exposed_screw','Motor_shaft','Shaft_8x70','Carriage_hinge_pin'):
  axes=[f.Surface.Axis for f in doc.getObject(name).Shape.Faces if isinstance(f.Surface,Part.Cylinder)]
  assert axes and all(abs(a.dot(axis))>1-1e-8 for a in axes),(name,angle,release)
 # Expected roller axis moves about S first, then the entire housing rotates about A.
 pivot=App.Vector(p['hinge_x'],CY,0);r=App.Rotation(App.Vector(0,0,1),release)
 local=pivot+r.multVec(App.Vector(0,CY,0)-pivot);expected=App.Vector(*body_point(p,state,(local.x,local.y,local.z)))
 actual=center(doc.Shaft_8x70.Shape);error=actual-expected
 assert (error-axis*error.dot(axis)).Length<1e-7
 checked.append([angle,release])
update(0,8);reopened_callback=attach(doc);reopened_callback(18,0)
assert (center(doc.GM37_motor.Shape)-initial).Length<1e-7
assert abs(doc.MotionParameters.ReleaseAngleDegrees)<1e-9
report['native_file_reopened']={'valid_shapes':len(parts),'step_volume_agrees':True,'combined_pose_axis_checks':checked,'reattach_nonzero_release_checked':True,'saved_pose_deg':18,'saved_release_deg':0}
(root/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report['native_file_reopened'],indent=2))
# Do not save the test poses over the presentation document.
