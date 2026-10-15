"""Q16 purchased bearing cartridge, floor clamp, plain pivots and service checks.
Nominal geometry plus explicit worst-case clearance budgets;not physical qualification.
"""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 sh=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 q[o.Label.replace(' ','_')]=sh
body=q['Machined_body'];cover=q['Machined_cover'];CY=P['roller_center_y_mm'];F=CY-27
assert not any(n.startswith(('Integral_bearing','Internal_moving_bush_','Bearing_post_')) for n in q)
def seat(x,y,z,ri,ro,axis=(0,1,0)):
 return Part.Face(Part.Wire(Part.makeCircle(ro,V(x,y,z),V(*axis)))).cut(Part.Face(Part.Wire(Part.makeCircle(ri,V(x,y,z),V(*axis)))))
def area(sh,face,axis,coord):
 result=0
 for f in sh.Faces:
  n=f.normalAt(0,0);c=f.CenterOfMass
  if type(f.Surface).__name__=='Plane' and abs(getattr(n,axis))>.999 and abs(getattr(c,axis)-coord)<.003:
   ss=f.copy();delta=V();setattr(delta,axis,coord-getattr(c,axis));ss.translate(delta);result+=ss.common(face).Area
 return result
mounts=[]
for z,h,name,eng in [(-85.85,10,'Motor_clamp_88',6),(-29.7,3,'Stock_bearing_floor_clamp',5)]:
 for x in (-16,16):
  f=seat(x,F+h,z,2.55 if h==3 else 2.4,3)
  aa=area(q[name],f,'y',F+h);bb=area(body,f,'y',F+h)
  print('Foot',name,x,aa,bb,flush=True);assert min(aa,bb)>5,(name,x,aa,bb)
  screw=q[f'Q_drive_M4_{z}_{x}'];assert abs(screw.BoundBox.YMax-(F+h)-eng)<.003
  mounts.append(dict(part=name,x_mm=x,z_mm=z,seat_y_mm=F+h,contact_area_mm2=[aa,bb],nominal_engagement_mm=eng))
# Exact supplier face contacts at the two inner races;rear is intentionally separated.
contacts=[]
for name,z in [('Front_inner_race_spacer',-21.7),('Rear_inner_race_spacer',-37.7)]:
 f=seat(0,CY,z,3.4,3.9,(0,0,1));contact_area=area(q['Stock_bearing_cartridge'],f,'z',z)
 assert contact_area>.95*f.Area,(name,z,contact_area,f.Area)
 contacts.append(dict(part=name,bearing_face_z_mm=z,inner_ring_face_area_mm2=contact_area))
assert abs(q['Front_inner_race_spacer'].BoundBox.ZMin+21.7)<.003
assert abs(q['Front_inner_race_spacer'].BoundBox.ZMax+19.7)<.003
assert abs(q['Rear_inner_race_spacer'].BoundBox.ZMax+37.85)<.003
rear_gap=-37.7-q['Rear_inner_race_spacer'].BoundBox.ZMax;assert abs(rear_gap-.15)<.003
assert body.common(q['Stock_bearing_cartridge']).Volume<.01
# Clamping contact is zero-clearance nominal shell support (vendor32bore /31.95body).
clamp_gap=q['Stock_bearing_cartridge'].distToShape(q['Stock_bearing_floor_clamp'])[0]
print('Cartridge/clamp nominal gap',clamp_gap,flush=True);assert .020<clamp_gap<.030
pin_seats=[]
for ident,z in [(-166,-151.5),(-54,-54)]:
 fixed=q['Machined_rear_drop' if ident==-166 else 'Machined_front_drop'];pin=q['Internal_pivot_pin_'+str(ident)]
 f=seat(18,-54,z+.475,3.1,3.9,(0,0,1));a1=area(fixed,f,'z',z+.475);a2=area(pin,f,'z',z+.475)
 assert min(a1,a2)>16,(ident,a1,a2)
 hole=Part.makeCylinder(4.55,3.175,V(18,-54,z+6));assert body.common(hole).Volume<.003
 pin_seats.append(dict(station_z_mm=z,shoulder_annular_seat_mm2=[a1,a2],moving_plain_hole_mm=9.2,nominal_axial_freedom_mm=.8))
# Bound feature locations at +/-0.127 in both transverse coordinates on all4members.
# No0.020mm assembled-axis callout. Error-induced travel is relative to the assembled pose.
tol=.127;pin_max=7.990;pin_min=7.928;hole_min=9.2-tol;hole_max=9.2+tol
rmin=(hole_min-pin_max)/2;e=4*tol*math.sqrt(2);span=97.5-4*tol
cold_mismatch=2*e*math.sin(math.radians(10)/2)+e*(3.175+2*tol)/span
thermal_shift=.025;hot_mismatch=cold_mismatch+2*thermal_shift*math.sin(math.radians(10)/2)+thermal_shift*(3.175+2*tol)/span
axis_tilt_bound=2*tol*math.sqrt(2)*(1/(3.175-tol)+1/(8-2*tol))
angular_edge_budget=axis_tilt_bound*(3.175+2*tol)/2
hot_mismatch+=angular_edge_budget
assert hot_mismatch<rmin
# Allow for equal heating and an independent50K body/tube span difference.
hot_axial=97.5*23.6e-6*50+.030+.006;assert .5-hot_axial>.34
Pmax=242.04;root=6-1.226869;lever=7.1125
nominal_thread_bending=32*Pmax*lever/(math.pi*root**3);K2_thread=2*math.sqrt(nominal_thread_bending**2+3*(4*Pmax/(math.pi*root**2))**2)
plain_pressure=Pmax/(pin_min*(3.175-tol));assert K2_thread<400 and plain_pressure<11
# Service:after unloading springs and removing shims,withdraw each21mm.
withdraw=[]
for ident in (-166,-54):
 for distance in (0,2,5,10,16,17,20,21):
  sh=q['Internal_pivot_pin_'+str(ident)].copy();sh.translate(V(0,0,distance))
  for name in ('Machined_body','Machined_cover','Machined_front_drop','Machined_rear_drop'):
   overlap=sh.common(q[name]).Volume if sh.BoundBox.intersect(q[name].BoundBox) else 0
   if overlap>.05:withdraw.append(dict(pin=ident,travel_mm=distance,part=name,overlap_mm3=overlap))
assert not withdraw,withdraw
cover_collisions=[]
for lift in (0,1,2,5,10,20,30,60):
 sh=cover.copy();sh.translate(V(0,lift,0))
 for name in ['Stock_bearing_cartridge','Stock_bearing_floor_clamp','Motor_clamp_88','GM37_motor_envelope']:
  overlap=sh.common(q[name]).Volume if sh.BoundBox.intersect(q[name].BoundBox) else 0
  if overlap>.05:cover_collisions.append(dict(lift_mm=lift,part=name,overlap_mm3=overlap))
assert not cover_collisions,cover_collisions
# Independent bearing/shaft elastic screen. No transplanted SMB rating.
span_b=11.;overhang=24.2;force=150.;front=force*(1+overhang/span_b);rear=force*overhang/span_b
report=dict(revision='Q16',native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),nominal_geometry_pass=True,physical_validation=False,manufacturing_release=False,mounts=mounts,inner_ring_contacts=contacts,rear_inner_ring_cold_gap_mm=rear_gap,stock_clamp_radial_closure_needed_mm=clamp_gap,pivot_seats=pin_seats,
 pivot_budget=dict(machined_tolerance_mm=tol,hole_mm=[hole_min,hole_max],stock_pin_shoulder_mm=[pin_min,pin_max],minimum_radial_clearance_mm=rmin,conservative_combined_transverse_error_mm=e,cold_sweep_mismatch_bound_mm=cold_mismatch,hot_sweep_mismatch_bound_mm=hot_mismatch,angular_edge_budget_mm=angular_edge_budget,remaining_radial_margin_mm=rmin-hot_mismatch,selected_cold_axial_freedom_mm=[.5,.8],hot_min_axial_freedom_mm=.5-hot_axial,method='4independent+/-0.127 feature positions pertransversecoordinate,10degree sweep,3.429maximumwebdepth,plus entry/exit axis tilt from independent+/-0.127 errors in movingweb and M6thread boss. Short plain hinge;not a rigid close-fit bearing pair.'),
 pivot_load_screen=dict(max_force_N=Pmax,minimum_projected_depth_mm=3.175-tol,projected_pressure_MPa=plain_pressure,M6_root_assumed_mm=root,unsupported_lever_mm=lever,K2_thread_von_MPa=K2_thread,supplier_minimum_tensile_MPa=140000*.006894757,scope='Nominal static screen;no support credit to loose fixed shoulder relief. Tensile is not yield/fatigue or allowable;thread/preload/corrosion/wear qualification required.'),
 wheel_support_screen=dict(bearing_span_mm=span_b,overhang_mm=overhang,static_radial_N=force,front_bearing_N=front,rear_bearing_N=rear,rating_qualified=False,notes='Supplier does not state load/grease/temperature ratings. Do not inherit SMB F626 capacity. Current stronger Q04 shaft retained;round-journal bending moment decreases24.7to24.2mm.'),
 service=dict(pin_withdrawal_mm=21,pin_collisions=withdraw,bench_cover_lift_collisions=cover_collisions),
 remaining_process_constraints=['Q04 certified17-4shaft andjournalfit remain separateprecisionpart','2mm contoured spring seats andtwo-faceaccess','M12x1.5 glands absentfrom SCSmenu','Tall5mm walls andthin steppedcover processacceptance'],scope='Stock-part nominal interfaces and conservative pivot clearance arithmetic,not lifetime,thermal qualification or as-finished SCS acceptance.')
(R/'output/stock_interface_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
