"""T19 independent packaging/retained-floor screen, using the saved native CAD."""
from pathlib import Path
import json,sys,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
V=A.Vector;po=solve(P,18);a=V(*po['A']);r=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-r.multVec(a),r)
d=A.openDocument(str(R/'cad/assembly.FCStd'));S={}
for o in d.Objects:
 if not hasattr(o,'Role'):continue
 s=o.Shape.copy()
 if o.Role in('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 S[o.Label.replace(' ','_')]=s
tray=S['ASA_Main_tray'];b=tray.BoundBox
actual=[b.XLength,b.ZLength,b.YLength];before=[112,162,75.85]
checks={'chassis_98x158x7585':max(abs(x-y)for x,y in zip(actual,[98,158,75.85]))<1e-5}
# The global populated envelope is deeper than every modeled board-mounted body.
components=[n for n in S if n.startswith('Controller_')and(n[11:]in ('MCU1','DRV1','U1','USB_connector')or n.endswith('_components')or n[11:12]=='J' or n[11:12]in('R','C','D','Q','U')and n[12:13].isdigit())]
origin=S['Controller_PCB'].BoundBox.XMin
height=max(S[n].BoundBox.XMax-origin for n in components)
checks['populated_height_bounded_13mm']=height<=13.00001
checks['extra_7mm_depth_reserved']=P['controller_packaging']['assembled_depth_from_pcb_underside_mm']-height>=6.99999
clearances={
 'capacitor_to_motor':S['Controller_bulk_capacitor'].distToShape(S['PM37_motor_envelope'])[0],
 'capacitor_to_J2':S['Controller_bulk_capacitor'].distToShape(S['Controller_J2'])[0],
 'PCB_to_motor_clamp':S['Controller_PCB'].distToShape(S['Motor_clamp_37'])[0],
}
checks['capacitor_motor_gap_over3mm']=clearances['capacitor_to_motor']>3
checks['capacitor_terminal_gap_over7mm']=clearances['capacitor_to_J2']>7
# Match the deliberately conservative floor section credited by calculate_loads:
# only76mm width and7.9mm depth, ignoring all sidewall stiffness. Test every
# drive row, tie slot and a1mm grid over the whole hinge-to-bearing span.
F=P['floor_inside_y_mm'];BZ=P['spring_crossbar_center_z_mm']
core=tray.common(Part.makeBox(76,7.9,149,V(-38,F-9,-175)))
positions=sorted(set([float(z)for z in range(-174,-26)]+[P['motor_mount_z_mm'],BZ,-154,-136,-119]))
sections=[]
for z in positions:
 wires=core.slice(V(0,0,1),z)
 assert wires and all(w.isClosed()for w in wires),(z,'open section')
 face=Part.makeFace(wires,'Part::FaceMakerBullseye')
 sections.append({'z_mm':z,'net_area_mm2':sum(f.Area for f in face.Faces)})
minimum=min(q['net_area_mm2']for q in sections)
checks['floor_retains_credited_668x79_net_section']=minimum>=(76-2*4.6)*7.9-.001
edge=b.ZMax-(BZ+6.25)
checks['bearing_washer_front_ligament_after04mm_error_over3mm']=edge-.4>3
checks['retained_motor_bearing_floor_rows']=abs(P['motor_mount_z_mm']+85.91)<1e-6 and abs(BZ+32.31)<1e-6
checks['retained_rear_hinge_station']=abs(P['rear_hinge_axis_mm'][2]+180.2)<1e-6
old_volume=387439.80814940913+45132.823001646924
new_volume=sum(J['print_parts'][i]['volume_mm3']for i in(0,1))
report=dict(passed=all(checks.values()),native_sha256=J['native_sha256'],checks=checks,
 previous_chassis_dimensions_WLH_mm=before,chassis_dimensions_WLH_mm=actual,
 envelope_volume_reduction_percent=100*(1-math.prod(actual)/math.prod(before)),
 chassis_and_lid_material_reduction_percent=100*(1-new_volume/old_volume),
 populated_height_from_PCB_underside_mm=height,clearances_mm=clearances,
 front_washer_to_edge_ligament_mm=edge,floor_minimum_screen_area_mm2=minimum,
 floor_section_samples=sections,physical_validation=False,thermal_qualified=False)
(R/'output/compact_housing_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print('COMPACT_HOUSING',report['passed'],actual,[k for k,v in checks.items()if not v]);assert report['passed']
