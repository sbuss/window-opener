"""Q10 simple-jaw and independent-mount geometry, fitting allowance and conditional hot clearance."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());V=A.Vector
pose=solve(P,18);a=V(*pose['A']);rot=A.Rotation(V(1,0,0),pose['housing_angle_deg'])
nom=A.Placement(a-rot.multVec(a),rot)
def read(path):
 d=A.openDocument(str(path));out={}
 for o in d.Objects:
  if 'Role' not in o.PropertiesList:continue
  s=o.Shape.copy()
  if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
  out[o.Label.replace(' ','_')]=s
 A.closeDocument(d.Name);return out
native=R/'cad/transom_machined_rev_q.FCStd';q=read(native);old=read(R/'reference/q8.FCStd')
front=q['Machined_front_drop'];rear=q['Machined_rear_drop']
assert 'Machined_fixed_bridge' not in q and len(front.Solids)==len(rear.Solids)==1
gap=front.distToShape(rear)[0];assert gap>70
unchanged={}
for name in ('Machined_body','Machined_cover','Stock_6mm_D_shaft'):
 error=q[name].cut(old[name]).Volume+old[name].cut(q[name]).Volume
 assert error<.002,(name,error)
 unchanged[name]=error
def plane_area(shape,y,seat):
 return sum(f.common(seat).Area for f in shape.Faces if type(f.Surface).__name__=='Plane' and abs(f.normalAt(0,0).y)>.999 and abs(f.CenterOfMass.y-y)<.002)
contacts=[]
for dx in (-1,0,1):
 shifted=rear.copy();shifted.translate(V(dx,0,0))
 head=Part.Face(Part.Wire(Part.makeCircle(7.1,V(0,-30.45,-155),V(0,1,0))))
 head_area=plane_area(shifted,-30.45,head);assert head_area>45
 seat=Part.Face(Part.Wire(Part.makeCircle(8,V(0,-25.9,-155),V(0,1,0))))
 shim_area=plane_area(shifted,-25.9,seat);assert shim_area>87
 # Local socket fits from above the roof. This is not a full driver/hand access proof.
 tool=Part.makeCylinder(11,19.55,V(0,-50,-155),V(0,1,0)).cut(Part.makeCylinder(8.6,19.55,V(0,-50,-155),V(0,1,0)))
 assert shifted.common(tool).Volume<.002
 assert all(q[n].common(tool).Volume<.002 for n in ('Machined_body','Machined_cover'))
 contacts.append(dict(lateral_adjustment_mm=dx,minimum_hex_head_contact_mm2=head_area,shim_to_drop_contact_mm2=shim_area,local_socket_clear=True))
# Q10:the moving assembly and spring/pivot datums remain exactly Q9.
q9=read(R/'reference/q9.FCStd');q10_unchanged={}
for name in ('Machined_body','Machined_cover','Stock_6mm_D_shaft','Internal_pivot_pin_-166','Internal_pivot_pin_-54'):
 error=q[name].cut(q9[name]).Volume+q9[name].cut(q[name]).Volume
 assert error<.002,(name,error)
 q10_unchanged[name]=error
for name in q9:
 if name.startswith('Extension_anchor_'):
  assert q[name].cut(q9[name]).Volume+q9[name].cut(q[name]).Volume<.002,name
# The front has a continuous37x6 stem under the old strip, not upper bypass posts.
stem=Part.makeBox(30,5,6,V(-8,-35.5,-48))
assert abs(front.common(stem).Volume-stem.Volume)<.002
assert front.BoundBox.YMax<-29.999
# Both plain webs retain full9mm washer seats at the spring and stop holes.
web_seats=[]
for name,z in [('Machined_front_drop',-54),('Machined_rear_drop',-151.5)]:
 for x,y,kind in [(-26,-47,'spring'),(22,-71,'stop')]:
  probe=Part.makeCylinder(4.5,3.175,V(x,y,z)).cut(Part.makeCylinder(2.26,3.175,V(x,y,z)))
  v=q[name].common(probe).Volume
  assert abs(v-probe.Volume)<.002,(name,kind,v,probe.Volume)
  web_seats.append(dict(part=name,seat=kind,continuous_material_mm3=v))
# Positive neck area immediately below the rear foot, including its socket relief.
plane=Part.Face(Part.makePolygon([V(-50,-30.6,-180),V(50,-30.6,-180),V(50,-30.6,-130),V(-50,-30.6,-130),V(-50,-30.6,-180)]))
neck=rear.common(plane).Area
assert neck>30,neck
# Local7mm open-ended spanner envelope,15mm head width,5mm thickness.
# A long axial socket approach would hit the collar;hold nuts from the side.
nut_tools=[]
for x in (-22,22):
 tool=Part.makeCylinder(7.5,5,V(x,-22,-31),V(0,1,0)).cut(Part.makeCylinder(4.1,5,V(x,-22,-31),V(0,1,0)))
 tool=tool.fuse(Part.makeBox(22,5,6,V(x+6 if x>0 else x-28,-22,-34)))
 for name in ['Existing_worm_head_casting','Existing_cover_flange_-1','Existing_yoke_front_return','Machined_front_drop','Front_capture_keeper']:
  assert q[name].common(tool).Volume<.002,(x,name)
 nut_tools.append(dict(x_mm=x,local_spanner_head_width_mm=15,local_spanner_thickness_mm=5,side_approach_clear=True,axial_socket_approach=False))
# Exact XY fitting with selectable inspected shims, lateral seat adjustment and clamp clocking.
# The +/-0.5mm initial mount-height error is a drawing acceptance sensitivity, not a measured site bound.
target=(18.,-54.);rr=sum(c*c for c in target);maxdx=maxclock=maxres=0
for t1 in (.45,.5,.55):
 for t2 in (.45,.5,.55):
  options=(0,t1,t1+t2)
  for i in range(1001):
   error=-.5+i/1000
   chosen=min(options,key=lambda t:abs(error-(t-.5)))
   residual=error-(chosen-.5);yy=-54+residual
   xx=math.sqrt(rr-yy*yy);dx=xx-18
   clock=math.atan2(-54,18)-math.atan2(yy,xx)
   corrected=(math.cos(clock)*xx-math.sin(clock)*yy,math.sin(clock)*xx+math.cos(clock)*yy)
   assert math.dist(corrected,target)<1e-10 and abs(dx)<1 and abs(math.degrees(clock))<1
   maxdx=max(maxdx,abs(dx));maxclock=max(maxclock,abs(math.degrees(clock)));maxres=max(maxres,abs(residual))
hot_axis_error=.020+.025
hot_mismatch=2*hot_axis_error*math.sin(math.radians(5))+hot_axis_error*2/97.5
assert hot_mismatch<.010
radial_gradient=math.hypot(18,28.6)*23.6e-6*30+.001
assert radial_gradient<.025
span_growth=97.5*23.6e-6*50
local_growth=3*50e-6*50-10*12e-6*50
hot_end_margin=.200-span_growth-local_growth-.030
assert hot_end_margin>.05
out=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=True,physical_validation=False,
 scope='Nominal solid contacts and conditional adjustment/heat arithmetic; not supplier inspection, preload/slip, strength or installed thermal proof.',
 q10_vs_q9_unchanged_geometry_mm3=q10_unchanged,plain_web_seats=web_seats,rear_foot_neck_area_mm2=neck,front_lower_stem_continuous=True,nut_tool_checks=nut_tools,independent_solids=True,no_longitudinal_bridge=True,drop_separation_mm=gap,unchanged_geometry_symmetric_difference_mm3=unchanged,
 rear_clamp_band_z_mm=[-165,-145],nominal_margin_to_photo_swivel_zone_mm=5,seat_adjustment=contacts,
 fitting_sensitivity=dict(initial_mount_height_error_mm=[-.5,.5],two_stock_shim_thickness_bands_mm=[.45,.55],maximum_residual_after_shim_selection_mm=maxres,maximum_required_lateral_mm=maxdx,maximum_required_clock_deg=maxclock,actual_hardware_must_be_inspected=True),
 hot_pivots=dict(cold_axis_requirement_mm=.020,additional_radial_shift_allowance_mm=.025,differential_drop_temperature_screen_K=30,computed_radial_shift_screen_mm=radial_gradient,combined_release_mismatch_mm=hot_mismatch,minimum_radial_clearance_mm=.010,minimum_cold_axial_freedom_mm=.200,body70C_tube20C_span_growth_mm=span_growth,remaining_axial_margin_mm=hot_end_margin,actual_temperature_distribution_unverified=True),
 ideal_support_reactions=dict(span_mm=124,front_per_N=155/124,rear_opposing_per_N=31/124))
(R/'output/direct_drop_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
