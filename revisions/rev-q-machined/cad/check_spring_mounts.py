"""Q13 direct-hole roots, hook insertion gauge and conditional strength screen."""
from pathlib import Path
import json,math,hashlib,sys
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
from spring_geometry import spring_shape,SEAT,LIP_T,PROFILE_R,EDGE_R,bore_radius,CAD_SEAT_CLEARANCE
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
assert not any(n.startswith(('Extension_anchor_','Clevis_anchor_')) for n in q)
checks=[]
for station,off,part in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm'],('Machined_rear_drop','Machined_front_drop')):
 E=station+off
 for j,(xy,parent) in enumerate(((P['spring_fixed_xy_mm'],part),(P['spring_moving_xy_mm'],'Machined_body'))):
  x,y=xy
  # Probe the full bearing land away from the intentional0.2 edge radius.
  ring=Part.makeCylinder(3.7,.4,V(x,y,E-.2)).cut(Part.makeCylinder(2.26,.4,V(x,y,E-.2)))
  assert abs(q[parent].common(ring).Volume-ring.Volume)<.002,(parent,j)
  bore=Part.makeCylinder(2.24,2,V(x,y,E-1))
  assert q[parent].common(bore).Volume<.002
  yr=y+3.8 if j==0 else y-4.0
  probe=Part.makeBox(8,.3,.5,V(x-4,yr,E-.25));assert abs(q[parent].common(probe).Volume-probe.Volume)<.002
  # Metal at both new outer faces proves the bearing depth really doubled.
  for zz in (-.92,.82):
   probe=Part.makeBox(.2,.2,.1,V(x+3.4,y-.1,E+zz))
   assert abs(q[parent].common(probe).Volume-probe.Volume)<1e-5,(parent,'depth')
  # At +/-0.6mm the bore is relieved as an R3.4 profile,not straight.
  for zz in (-.6,.6):
   rr=bore_radius(zz)
   inside=Part.makeCylinder(rr-.015,.02,V(x,y,E+zz-.01))
   assert q[parent].common(inside).Volume<.002,(parent,'profile clearance')
   ring2=Part.makeCylinder(rr+.08,.02,V(x,y,E+zz-.01)).cut(Part.makeCylinder(rr+.03,.02,V(x,y,E+zz-.01)))
   assert abs(q[parent].common(ring2).Volume-ring2.Volume)<.002,(parent,'profile metal')
  checks.append(dict(station=station,end=j,parent=parent,hole_center_mm=[x,y,E],hole_diameter_mm=4.5,local_plate_thickness_mm=LIP_T,seat_profile_radius_mm=PROFILE_R,edge_blend_radius_mm=EDGE_R,edge_ligament_nominal_mm=2.25,root_continuous=True))
# Purchased hooks must admit the actual finished plate through their open throats.
# A specification/incoming gauge is not a made-up vendor manufacturing tolerance.
plate_max=2.05;throat_min=2.30;assert throat_min-plate_max>=.19
# 7.4mm minimum eye bore encloses the2.25mm ligament+halfplate diagonal with margin.
lig_max=2.35;diag=math.hypot(lig_max,plate_max/2);assert diag<3.7
lengths=[];forces=[];levers=[];S=V(18,-54,0)
for t in range(-2,9):
 aa=V(*P['spring_fixed_xy_mm'],0);bb=V(*P['spring_moving_xy_mm'],0);bb=S+A.Rotation(V(0,0,1),t).multVec(bb-S)
 L=(bb-aa).Length-2*SEAT+10
 lengths.append(L);forces.append(5.49+.98*(L-50))
 levers.append(abs((bb.x-18)*(aa.y-bb.y)-(bb.y+54)*(aa.x-bb.x))/(bb-aa).Length)
assert min(lengths)>50 and max(lengths)<73.8 and max(forces)<30.99
# Conservative at the full catalog maximum81.703N,not merely nominal23N.
# Thicker contoured lip carries force in-plane;root thickens to3mm within3.2mm of hole.
Fs=81.703 # retain prior larger spring maximum as a conservative mount screen
# Actual AUS10-50 catalog maximum is30.99N.
Fs=81.703;t=1.95;net=11-4.6;lig=2.15
net_stress=Fs/(net*t);shear=Fs/(2*lig*t);bearing=Fs/(1.15*t)
# Bound10degree eye-plane mismatch and2degree out-of-plane pull over6mm.
E=193000;I=math.pi*1.2**4/64;coil_bend=E*I/(math.pi*8.8*26.5);twist=coil_bend*math.radians(10)
weak=(Fs*math.sin(math.radians(2))*6+twist)/(11*t*t/6)
combined=2*(net_stress+weak)
assert combined<100 and bearing<80
out=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_geometry=True,physical_validation=False,holes=checks,removed_spring_fasteners=16,added_spring_fasteners=0,
 insertion_gauge=dict(finished_plate_band_mm=[1.95,2.05],required_hook_throat_min_mm=throat_min,minimum_insertion_clearance_mm=throat_min-plate_max,required_eye_ID_min_mm=7.4,ligament_diagonal_max_mm=diag,relative_loop_plane_error_max_deg=10,catalog_loop_position='180deg coplanar hooks specified by AUS series',scope='Geometric throat/ligament fit. Bench assembly inspection remains required;final dimensional/assembly inspection still required.'),
 spring_overall_length_range_mm=[min(lengths),max(lengths)],spring_force_reference_range_N=[min(forces),max(forces)],spring_lever_range_mm=[min(levers),max(levers)],
 contact_profile=dict(cad_contact_separation_mm=CAD_SEAT_CLEARANCE,reference_hook_inner_radius_mm=3.8,bore_profile_radius_mm=PROFILE_R,half_span_evaluated_mm=.7,maximum_unloaded_profile_gap_mm=max(bore_radius(z)-(SEAT+CAD_SEAT_CLEARANCE-math.sqrt(3.8**2-z*z)) for z in [i*.7/100 for i in range(101)]),scope='Rigid geometric conformity only;does not establish elastic contact area,peak pressure,wear or fatigue.'),
 strength_screen=dict(load_N=Fs,net_tension_MPa=net_stress,edge_shear_MPa=shear,bearing_MPa=bearing,weak_bending_MPa=weak,K2_combined_MPa=combined,scope='Gross-section static screen;not FEA,fatigue,wear or old-clamp grip qualification.'),
 scope='Direct hook holes front/rear and floor. All spring pins,washers,nuts removed. Require2mm lips,R3.4 contoured bore and R0.2 edge blends,free rocking,positive spring tension and purchased-spring acceptance.')
(R/'output/spring_mount_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
