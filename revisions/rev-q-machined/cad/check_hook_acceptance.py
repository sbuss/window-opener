"""Independent Q13 hook-angle and hot-lip dimensional sensitivities."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
from spring_geometry import spring_shape,hook_centres,seat_offset
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));rigid=[]
for o in d.Objects:
 if 'Role' not in o.PropertiesList or o.Role not in ('housing','adapter','follower'):continue
 s=o.Shape.copy();s.Placement=nom.inverse().multiply(s.Placement)
 rigid.append((o.Label.replace(' ','_'),s,o.SpringMoving))
S=V(18,-54,0);coll=[];motor=[];poses=0;working=[]
for t in (-2,0,4,8,8.9):
 for E in (-143.5,-26.5):
  aa=V(*P['spring_fixed_xy_mm'],E);bb=V(*P['spring_moving_xy_mm'],E);bb=S+A.Rotation(V(0,0,1),t).multVec(bb-S)
  for tilt in (-10,10):
   for shift in (-.6,0,.6):
    sh=spring_shape(tuple(aa),tuple(bb),True,side_shift=shift,hook_tilt_deg=tilt);poses+=1
    ca,cb,_=hook_centres(tuple(aa),tuple(bb),shift);working.append((cb-ca).Length+10)
    for n,other,moving in rigid:
     other=other.copy()
     if moving:other.rotate(S,V(0,0,1),t)
     if n=='GM37_motor_envelope' and E==-143.5:motor.append(sh.distToShape(other)[0])
     if not sh.BoundBox.intersect(other.BoundBox):continue
     overlap=sum(s.common(other).Volume for s in sh.Solids if s.BoundBox.intersect(other.BoundBox))
     if overlap>.05:coll.append(dict(release=t,station=E,tilt=tilt,shift=shift,part=n,volume_mm3=overlap))
# Both metals at70C;differential expansion of incoming maximum lip/minimum throat.
# These are explicit coefficient assumptions/sensitivities,not spring hot-rating evidence.
al=23.6e-6;ss=17.2e-6;DT=50
lip=2.05*(1+al*DT);throat=2.30*(1+ss*DT)
clear=throat-lip;assert clear>.19
# Conservative max link-span thermal extension:entire69.24mm span grows as aluminum,
# ignoring opposing spring free-length growth. One-millimetre low free-length tolerance retained.
M=json.loads((R/'output/spring_mount_checks.json').read_text());coldmax=max(working)
hot_growth=math.dist(P['spring_fixed_xy_mm'],P['spring_moving_xy_mm'])*al*DT
reserve=49+24.8-coldmax-hot_growth
# Recompute the seat at actual bounded dimensions. HookID minimum7.4 and
# maximum wire1.25 enter the overall hook outside length together.
profile_delta=max((-2*seat_offset(s,inner_r=3.7,hole_r=2.225,thickness=2.05,profile_r=3.5)+2*(3.7+1.25))-(-2*seat_offset(s)+10) for s in (-.6,0,.6))
position_budget=2*math.hypot(.1,.1)
stack=position_budget+profile_delta+.01
worst_reserve=reserve-stack
assert worst_reserve>.35,(worst_reserve,coll)
out=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=not coll,poses=poses,hook_plane_tilt_deg=[-10,10],axial_seat_shift_mm=[-.6,0,.6],collisions=coll,rear_spring_motor_gap_mm=min(motor),thermal_sensitivity=dict(reference_C=20,screen_C=70,aluminum_alpha_per_K=al,stainless_alpha_per_K=ss,max_hot_lip_mm=lip,min_hot_throat_mm=throat,hot_admission_clearance_mm=clear,span_growth_bound_mm=hot_growth,maximum_sampled_overall_length_mm=coldmax,minimum_hot_extension_reserve_mm=reserve,additional_hole_position_diameter_wire_budget_mm=stack,profile_thickness_hook_dimension_delta_mm=profile_delta,hole_position_budget_mm=position_budget,minimum_hot_extension_reserve_after_stack_mm=worst_reserve,scope='Dimensional screen only. Spring hot force/relaxation,whole mechanism temperature and physical hook retention/wear remain commissioning requirements.'))
(R/'output/spring_acceptance_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));assert not coll
