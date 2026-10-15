"""Q5 integral bearing seats, shaft engagement, axial stack and conditional loads."""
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
def contact(a,b,z,ri=3.05,ro=4):
 seat=Part.Face(Part.Wire(Part.makeCircle(ro,V(0,CY,z)))).cut(Part.Face(Part.Wire(Part.makeCircle(ri,V(0,CY,z)))))
 areas=[]
 for n in (a,b):
  total=0
  for f in q[n].Faces:
   if type(f.Surface).__name__=='Plane' and abs(f.normalAt(0,0).z)>.999 and abs(f.CenterOfMass.z-z)<.002:
    f=f.copy();f.translate(V(0,0,z-f.CenterOfMass.z));total+=f.common(seat).Area
  areas.append(total)
 assert min(areas)>.95*seat.Area,(a,b,areas,seat.Area)
 contacts.append(dict(a=a,b=b,z_mm=z,annular_area_mm2=areas))
contact('Rear_inner_race_spacer','Integral_bearing_rear',-39.85)
contact('Integral_bearing_front','Front_inner_race_spacer',-21.7)
contact('Front_inner_race_spacer','HD_Nub_0',-19.7)
# Rear outer ring deliberately floats; do not assert flange contact here.
rear_float=(-38.2)-(q['Integral_bearing_rear'].BoundBox.ZMin+1.5)
assert abs(rear_float-.15)<.002
assert q['Machined_body'].common(q['Integral_bearing_rear']).Volume<.01
contact('Machined_body','Integral_bearing_front',-23.2,9.9,10.9)
shaft=q['Stock_6mm_D_shaft'].BoundBox;motor=q['GM37_output_shaft'].BoundBox;coupler=q['Flexible_6_to_6_coupler'].BoundBox
assert abs(shaft.ZLength-60)<.002 and abs(shaft.ZMin+52.85)<.002
eng_motor=motor.ZMax-coupler.ZMin;eng_wheel=coupler.ZMax-shaft.ZMin;gap=shaft.ZMin-motor.ZMax
assert abs(eng_motor-12.5)<.002 and abs(eng_wheel-11)<.002 and abs(gap-1.5)<.002
floatgap=q['Rear_inner_race_spacer'].BoundBox.ZMin-coupler.ZMax;assert abs(floatgap)<.002
assert not any(n.startswith(('Bearing_post_','Shaft_collar_','Internal_shaft_spacer_','Internal_M5_','Internal_fixed_bush_')) for n in q)
# Tool envelope from nose to both seats, with bearings/motor/plug absent.
axis=V(0,CY,-39.2);tool=Part.makeCylinder(9.49,72,axis)
assert q['Machined_body'].common(tool).Volume<.002
# Plug envelope and fasteners remain separated by >=1.5mm.
plug=q['Access_hole_plug'];wheelbolts=[s for n,s in q.items() if n.startswith('Wheel_6_32_screw_')]
plug_gap=min(plug.distToShape(s)[0] for s in wheelbolts);assert plug_gap>1.5
# Two-support overhung beam. F is a hypothetical combined radial load, not measured.
# Conservative 5mm circular core inside retained6mm D section; no material strength assumed.
span=12.15;e=24.7;ds=5.983;E=190000.;I=math.pi*ds**4/64;T=1350.;tau=16*T/(math.pi*ds**3)
loads=[]
for force in (50,100,150):
 front=force*(1+e/span);rear=force*e/span;stress=32*force*e/(math.pi*ds**3)
 loads.append(dict(radial_load_N=force,front_bearing_N=front,rear_bearing_N=rear,bending_MPa=stress,torsion_MPa=tau,von_mises_MPa=math.sqrt(stress**2+3*tau**2),tip_deflection_mm=force*e**2*(span+e)/(3*E*I),SMB_static_rating_to_larger_reaction=89*9.80665/front))
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_geometry=True,contacts=contacts,motor_shaft_insertion_mm=eng_motor,wheel_shaft_insertion_mm=eng_wheel,shaft_end_gap_mm=gap,rear_coupling_spacer_gap_mm=floatgap,rear_outer_flange_float_mm=rear_float,plug_to_wheel_screw_clearance_mm=plug_gap,tool_access_diameter_mm=18.98,shaft_screen=dict(bearing_span_mm=span,overhang_mm=e,conservative_core_diameter_mm=ds,E_MPa_assumed=E,assumed_torque_Nmm=T,cases=loads,scope='Round-journal elastic screen only;specified17-4PH H1025 axle and exact D/runout K=2 static calculation in research/shaft-audit-2026-10-15/shaft_calculations.json. Fatigue and actual load require commissioning. Static bearing ratios are not system safety factors.'),physical_validation=False,manufacturing_release=False)
(R/'output/drivetrain_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
