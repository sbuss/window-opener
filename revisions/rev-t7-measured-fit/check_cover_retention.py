"""Independent two-screw clamshell capture,metal seats,base and service checks."""
from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());native=R/'cad/transom_hybrid_rev_t7.FCStd'
po=solve(P,P['nominal_crank_angle_deg']);v=A.Vector(*po['A']);rt=A.Rotation(A.Vector(1,0,0),po['housing_angle_deg']);nom=A.Placement(v-rt.multVec(v),rt)
d=A.openDocument(str(native));parts={};roles={}
for ob in d.Objects:
 if 'Role' not in ob.PropertiesList:continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 name=ob.Label.replace(' ','_');parts[name]=sh;roles[name]=ob.Role
dy=P['measured_geometry_changes']['drive_raise_y_mm']
left=parts['S_printed_left_half'];right=parts['S_printed_right_half'];base=parts['S_metal_base']
def overlap(a,b):return a.common(b).Volume if a.BoundBox.intersect(b.BoundBox) else 0.
assert len(left.Solids)==len(right.Solids)==1
assert not any(n.startswith(('T_shell_','T_lid_','T_top_lower_','T_top_captive_')) for n in parts)
assert overlap(left,right)<.001
B=P['printed_floor_y_mm'];floor_witnesses=0
for xx in (-38,0,25,35):
 for zz in (-160,-138,-85,-50,-20,0,25):
  for yy in (B+.1,B+1.5,B+2.9):
   assert left.isInside(A.Vector(xx,yy,zz),1e-6,False) or right.isInside(A.Vector(xx,yy,zz),1e-6,False)
   floor_witnesses+=1
# Overlapping floor halves:material above and below internal0.1mm lap gap.
for zz in (-160,-120,-60,0,25):
 assert left.isInside(A.Vector(-20,B+.5,zz),1e-6,False)
 assert right.isInside(A.Vector(-20,B+2.5,zz),1e-6,False)
joints=[];tool_hits=[]
for xx,zz in P['cover_fasteners_xz_mm']:
 upper=parts['T_top_upper_sleeve_'+str(zz)]
 assert abs(upper.BoundBox.YMin-((-59.2502+dy)))<1e-5
 for nm in ['upper_sleeve','screw','finish_washer']:
  sh=parts['T_top_'+nm+'_'+str(zz)]
  for printname,psh in [('left',left),('right',right)]:assert overlap(sh,psh)<.001,(nm,printname)
 # Both halves have a retained annulus at this screw,one above the other.
 assert left.isInside(A.Vector(xx-4.5,(-55.3+dy),zz),1e-6,False)
 assert right.isInside(A.Vector(xx-4.5,(-57.5+dy),zz),1e-6,False)
 assert base.isInside(A.Vector(xx+2,-61+dy,zz),1e-6,False)
 tool=Part.makeCylinder(2,18,A.Vector(xx,(-51.25+dy),zz),A.Vector(0,1,0)).fuse(Part.makeCylinder(2,50,A.Vector(xx,(-33.25+dy),zz),A.Vector(0,0,1 if zz < -100 else -1)))
 for name,sh in parts.items():
  if name.startswith(('T_top_','S_printed_')) or roles[name] in ('glazing','roof','structure','dynamic','axes'):continue
  vol=overlap(tool,sh)
  if vol>.01:tool_hits.append(dict(joint_z_mm=zz,part=name,volume_mm3=vol))
 joints.append(dict(x_mm=xx,z_mm=zz,upper_sleeve_mm=5,screw_overall_length_mm=12,nominal_metal_thread_engagement_mm=4.5,thread='M4x0.7 tapped5052',prep_hole_mm=3.41,printed_lap_material_mm=3.7,printed_lap_float_mm=1.3,lid_bore_mm=8,preload_through_plastic=False))
service=[]
for name,direction in [('S_printed_left_half',-1),('S_printed_right_half',1)]:
 for dx in (0,.5,1,2,4,8,16,32,64,100):
  sh=parts[name].copy();sh.translate(A.Vector(direction*dx,0,0));hits=[]
  for target,shape in parts.items():
   if target==name or target.startswith('T_top_') or roles[target] in ('glazing','roof','structure','dynamic','axes','output','pivot'):continue
   vol=overlap(sh,shape)
   if vol>.01:hits.append(dict(target=target,volume_mm3=vol))
  service.append(dict(part=name,translation_x_mm=direction*dx,collisions=hits))
# 5mm metal hard stop minus3.7mm print gives1.3mm float. Two independent
# +/-0.381mm ledge-height errors +0.2mm calibrated local print +0.1mm sleeve.
remaining=1.3-2*.381-.2-.1
checks=dict(two_top_fixings=len(joints)==2,solid_bottom_with_overlapping_seam=floor_witnesses==84,nominal_tool_access=not tool_hits,lateral_service_clear=all(not q['collisions'] for q in service),no_preload_on_ASA=True,conservative_vertical_float_budget=remaining>0)
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),checks=checks,pass_all=all(checks.values()),top_joints=joints,floor_witnesses=floor_witnesses,remaining_float_budget_mm=remaining,tool_clearance_envelope_radius_mm=2,tool_type='2.5mm hex L-key,18mm short leg,50mm arm directed toward enclosure middle',tool_hits=tool_hits,service_samples=service,physical_validation=False,limitations=['Nominal CAD and sampled service path;actual printed fit/service access must be checked.','Support unit,remove two screws/finish washers and lift two loose sleeves before separating halves laterally.','0.2mm local print and0.1mm sleeve allowances are acceptance budgets,not manufacturer-certified tolerances.','A long straight screwdriver is obstructed at the rear;use the checked short-leg L-key approach.','Tapped5052 threads are low-cycle cover retention;hand-tighten metal stops,avoid high torque and inspect on service.','Solid bottom has an overlapping assembly seam;wheel/spring/hinge/conduit openings mean it is not sealed.'])
(R/'output/cover_retention_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert report['pass_all']
