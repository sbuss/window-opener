"""Q4 shaft retention/contact and a conditional floor bending screen, not a load rating."""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=V(*p['A']);r=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-r.multVec(a),r)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
CY=P['roller_center_y_mm'];contacts=[]
def contact(a,b,z):
 seat=Part.Face(Part.Wire(Part.makeCircle(4,V(0,CY,z)))).cut(Part.Face(Part.Wire(Part.makeCircle(3.05,V(0,CY,z)))))
 def face_area(s):
  total=0
  for f in s.Faces:
   if type(f.Surface).__name__=='Plane' and abs(f.normalAt(0,0).z)>.999 and abs(f.CenterOfMass.z-z)<.002:
    f=f.copy();f.translate(V(0,0,z-f.CenterOfMass.z));total+=f.common(seat).Area
  return total
 areas=[face_area(q[n]) for n in (a,b)]
 assert min(areas)>15,(a,b,areas)
 contacts.append(dict(a=a,b=b,z_mm=z,annular_contact_area_mm2=areas))
contact('Flexible_6_to_6_coupler','Rear_inner_race_spacer',-29.5)
contact('Rear_inner_race_spacer','Bearing_post_m24',-27.5)
contact('Bearing_post_24','Shaft_collar_front',27.5)
shaft=q['Stock_6mm_D_shaft'].BoundBox;motor=q['GM37_output_shaft'].BoundBox;coupler=q['Flexible_6_to_6_coupler'].BoundBox
assert abs(shaft.ZLength-80)<.002 and abs(shaft.ZMin+40.5)<.002
eng_motor=motor.ZMax-coupler.ZMin;eng_wheel=coupler.ZMax-shaft.ZMin;gap=shaft.ZMin-motor.ZMax
assert abs(eng_motor-12.5)<.002 and abs(eng_wheel-11)<.002 and abs(gap-1.5)<.002
assert shaft.ZMax-q['Shaft_collar_front'].BoundBox.ZMax>2.4
assert 'Shaft_collar_rear' not in q and 'Front_inner_race_spacer' not in q
# Body floor: same mount-top datums, broad5mm floor, no unmodeled feet.
F=CY-27;probe=Part.makeBox(8,5,20,V(-4,F-5,-115));assert abs(q['Machined_body'].common(probe).Volume-probe.Volume)<.002
# Simplified simply supported20mm-wide strip spanning the61mm pocket.
#150N is an assumed screening load, not a measured window force or certified capacity.
load=150.;span=61.;width=20.;thick=5.;E=69000.;I=width*thick**3/12
stress=(load*span/4)/(width*thick**2/6);deflection=load*span**3/(48*E*I)
# Keep48mm wheel-bearing span. This shaft screen is unchanged in concept by Q4.
# Use a5mm circle wholly inside the6mm D profile as a conservative section approximation.
shaft_span=48.;steel_E=190000.;ds=5.;shaft_I=math.pi*ds**4/64
shaft_stress=32*(load*shaft_span/4)/(math.pi*ds**3);shaft_deflection=load*shaft_span**3/(48*steel_E*shaft_I)
q3=A.openDocument(str(R/'reference/q3.FCStd'));prev={o.Label.replace(' ','_'):o.Shape for o in q3.Objects if 'Role' in o.PropertiesList}
old_count=sum(len(s.Solids) for s in prev.values());new_count=sum(len(s.Solids) for s in q.values())
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_geometry=True,contacts=contacts,motor_shaft_insertion_mm=eng_motor,wheel_shaft_insertion_mm=eng_wheel,shaft_end_gap_mm=gap,front_shaft_tip_reserve_mm=shaft.ZMax-q['Shaft_collar_front'].BoundBox.ZMax,modeled_solid_reduction=old_count-new_count,retention='Coupling wheel-side hub -> rear2mm spacer -> rear inner race, opposed by front collar -> reversed front inner race. Light axial location only. Assemble without bearing/flexure preload; allow free rotation and measured endplay. No axial holding-force rating established.',floor_screen=dict(load_N=load,span_mm=span,effective_strip_width_mm=width,thickness_mm=thick,E_MPa_assumed=E,bending_stress_MPa=stress,deflection_mm=deflection,scope='Simple elastic strip approximation, ignores holes/roots/local contact and does not qualify fatigue or mounting-ear strength.'),shaft_screen=dict(bearing_span_mm=shaft_span,load_N=load,conservative_diameter_mm=ds,E_MPa_assumed=steel_E,bending_stress_MPa=shaft_stress,deflection_mm=shaft_deflection,scope='Conditional bending only; alloy/strength, torsion, fatigue, bearing capacities and real load are unverified. Not a150N load rating.'),physical_validation=False)
(R/'output/drivetrain_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
