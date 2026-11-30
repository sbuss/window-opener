"""Independent native checks of the stock pickup mount; supplier limits remain explicit."""
from pathlib import Path
import json,sys,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parent;P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text());V=A.Vector
sys.path.insert(0,str(R/'cad'));from kinematics import solve
q=solve(P,18);a=V(*q['A']);rot=A.Rotation(V(1,0,0),q['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(R/'cad/assembly.FCStd'));sh={}
for o in d.Objects:
 if not hasattr(o,'Role'):continue
 s=o.Shape.copy()
 if o.Role in('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 sh[o.Label.replace(' ','_')]=s
hx,hz=P['pickup_mount_hole_xz_mm'];checks={};holes={}
for n,rad in [('Hall_PCB',1),('Hall_mount_spacer',1.65),('Hall_mount_washer_bottom',1.1),('Stock_spring_crossbar',2),('Stock_spring_crossbar_upper',2)]:
 fs=[f for f in sh[n].Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-rad)<1e-5 and abs(f.Surface.Axis.y)>.99999 and math.hypot(f.Surface.Center.x-hx,f.Surface.Center.z-hz)<1e-5]
 checks[n+'_coaxial_hole']=bool(fs);holes[n]=dict(radius_mm=rad,x_mm=hx,z_mm=hz,wall_length_mm=max((f.BoundBox.YLength for f in fs),default=0))
clearances={}
for x,y,lim in [('Hall_PCB','Stock_spring_crossbar_upper',1.99),('Hall_mount_screw','Stock_bearing_cartridge',1),('Hall_sensor_body','N801_magnet_2',4),('Hall_components_keepout','ASA_Roof_bridge',.5),('Hall_PCB','Anchor_screw_-16',.1),('Hall_PCB','Anchor_screw_16',.1)]:
 dist=sh[x].distToShape(sh[y])[0];clearances[x+' / '+y]=dist;checks['clear_'+x+'_'+y]=dist>lim
checks['four_prints_only']=len(J['print_parts'])==4
checks['supplier_uncertainties_not_hidden']=P['pickup_board_hole_drawing_verified']is False and P['pickup_physical_pulse_test_required']is True
checks['no_glue_support']='Hall_RTV_bond'not in sh
face=sh['Hall_sensor_body'].BoundBox
# Sweep the entire sensitive package face to the passing magnet plane, with
#0.5mm lateral allowance. This is a geometric exclusion, not an RF/field model.
gap=Part.makeBox(face.XLength+1,face.YLength+1,-14.01-face.ZMax,V(face.XMin-.5,face.YMin-.5,face.ZMax))
obstructions=[]
for name in ('Spring_bolt','Spring_guide_sleeve','Spring_base_washer','Spring_head_washer','Spring_anchor_washer','Spring_anchor_nut','Front_compression_spring'):
 if name in sh and gap.common(sh[name]).Volume>.001:obstructions.append(name)
checks['spring_steel_outside_full_sensor_to_magnet_corridor']=not obstructions
out=dict(passed=all(checks.values()),native_sha256=J['native_sha256'],checks=checks,holes=holes,clearances_mm=clearances,board_positions_supplier_certified=False,module_hot_performance_verified=False,physical_pulse_tested=False,scope='Native nominal mount/sensor envelope and actual stock steel factory-hole axes;PCB outline/hole-to-element positions are conservative layout estimates,not manufacturer CAD.')
out.update(sensor_to_magnet_corridor_obstructions=obstructions,sensor_corridor_side_allowance_mm=.5)
(R/'output/sensor_mount_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));assert out['passed']
