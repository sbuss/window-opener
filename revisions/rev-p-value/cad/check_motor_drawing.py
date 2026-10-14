"""Check the saved motor correction against the archived E-S dimension drawing."""
import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_value_rev_p.FCStd';d=A.openDocument(str(native));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
cy=P['roller_center_y_mm']
boss=Part.makeCylinder(6,6,V(0,cy,-78),V(0,0,1)).cut(Part.makeCylinder(3,6,V(0,cy,-78),V(0,0,1)))
shaft=Part.makeCylinder(3,21.5,V(0,cy,-78),V(0,0,1)).cut(Part.makeBox(8,2,12.1,V(-4,cy+2.5,-68.5)))
missing=boss.cut(q['GM37_motor_envelope']).Volume
delta=shaft.cut(q['GM37_output_shaft']).Volume+q['GM37_output_shaft'].cut(shaft).Volume
assert missing<1e-5 and delta<1e-5,(missing,delta)
collisions=[]
for name,s in q.items():
 if name=='GM37_motor_envelope':continue
 # The newly added boss alone is tested against EVERY other modeled part.
 if not boss.BoundBox.intersect(s.BoundBox):continue
 volume=boss.common(s).Volume
 if volume>1e-5:collisions.append(dict(part=name,volume_mm3=volume))
assert not collisions,collisions
gap=boss.distToShape(q['Flexible_6_to_6_coupler'])[0];assert abs(gap-3)<1e-5,gap
out=dict(pass_all=True,native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),motor_drawing_sha256=hashlib.sha256((PR/'research/interface-audit-2026-10-14/motor_drawing.pdf').read_bytes()).hexdigest(),boss_diameter_mm=12,boss_projection_mm=6,boss_missing_volume_mm3=missing,shaft_profile_difference_mm3=delta,shaft_projection_nominal_mm=21.5,shaft_projection_tolerance_mm=.5,flat_length_mm=12,boss_to_coupler_gap_mm=gap,motor_insertion_range_mm=[12,13],shaft_end_gap_range_mm=[1,2],added_boss_collisions=collisions,scope='Drawing-based nominal geometry and corrected boss interference only. Coupler torque, rear connector/cable routing, tolerances and physical fit are not qualified.')
(R/'output/motor_drawing_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
