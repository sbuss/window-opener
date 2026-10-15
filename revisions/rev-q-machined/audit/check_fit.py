"""Q11 nominal and bounded sensitivity audit. Unknown procurement tolerances are not passes."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());v=A.Vector
pose=solve(P,18);a=v(*pose['A']);rot=A.Rotation(v(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
body=q['Machined_body'];g=q['Cable_gland_threaded_entry']
x,y=P['gland_center_xy_mm']
# External 24mm wrench/socket envelope stays behind the rear face.
tool=Part.makeCylinder(12,20,v(x,y,-185.5)).cut(Part.makeCylinder(8.5,20,v(x,y,-185.5)))
tool_overlap=tool.common(body).Volume
motor_gap=g.distToShape(q['GM37_motor_envelope'])[0]
assert g.common(body).Volume<.01
assert tool_overlap<.01,tool_overlap
assert motor_gap>5,motor_gap
# 8mm wall minus two proposed 0.5mm thread-end allowances, minus0.1mm wall tolerance.
usable_thread_min=7.9-1.0
assert usable_thread_min>=6
# Circle contact distance in XY; pulley uncertainty is user measurement, tire radius nominal.
S=v(18,-54,0);C=v(0,P['roller_center_y_mm'],0)
def compression(angle,diameter):
 c=S+A.Rotation(v(0,0,1),angle).multVec(C-S)
 return diameter/2+25.4-math.hypot(c.x,c.y)
diameters=[395/math.pi+2,395/math.pi+4]
contact=[]
for od in diameters:
 lo,hi=-2.,8.
 for _ in range(60):
  m=(lo+hi)/2
  if compression(m,od)>.35:lo=m
  else:hi=m
 angle=(lo+hi)/2
 assert -2<angle<8
 contact.append(dict(pulley_od_mm=od,angle_for_nominal_035mm_indent_deg=angle,indent_at_zero_mm=compression(0,od)))
# Check inward stop travel by exact solids; no new crossing of pin and body.
for t in (-2,-1,0,8):
 s=body.copy();s.rotate(S,v(0,0,1),t)
 for n in ('Internal_stop_sleeve_-166','Internal_stop_sleeve_-54'):
  assert s.common(q[n]).Volume<.01,(t,n)
# Thermal sensitivity only: assumed CTEs, not supplier certificates.
thermal=dict(reference_C=20,hot_C=70,aluminum_CTE_per_K=23.6e-6,steel_CTE_per_K=12e-6,
 purchased_cartridge_internal_fit_and_grease_ratings_unpublished=True,
 rear_inner_ring_differential_growth_mm=11*(23.6e-6-12e-6)*50)
report=dict(revision='Q16',native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),
 nominal_checks_pass=True,manufacturing_release=False,all_fits_qualified=False,
 gland=dict(sku='53111200',thread='M12x1.5',thread_mm=8,wall_mm=8,internal_nut=False,
 proposed_usable_thread_min_mm=usable_thread_min,thread_note='Wall tolerance +/-0.1 and <=0.5 end allowances each; shop to verify usable thread and gland seating. No strength or sealing certification.',
 center_xy_mm=[x,y],motor_clearance_mm=motor_gap,
 external_tool_od_mm=24,tool_body_overlap_mm3=tool_overlap,assembly_order='Gland installed and tightened from exterior'),
 pulley_contact=contact,thermal_sensitivity=thermal,
 wheel_each_side_nominal_overlap_mm=(25.4-22.225)/2,
 open_fit_gates=['Specified Q04 axle material certificate and dimensional inspection; selected bearing class/actual acceptance' ,
 'Plain8.8mm pivots accept standard machining tolerance;selected0.5-0.8mm endplay,hot free movement,wear andM6seating still require assembly acceptance',
 'Incoming purchased fastener checks against Q16_INTERFACE_CONTROL.md acceptance bands',
 'Local lower-leg gap and strip thickness;30mm transverse width confirmed;rear absolute clamp station remains provisional',
 'Walraven CR3379028 catalog interface selected;clamp thread depth and installed grip acceptance',
 'Measured site travel, operating load, actual tire contact/preload and shaft fatigue',
 'Cable OD/bend radius and connector access; supplier machining capability and inspection'])
(R/'output/fit_audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
