"""Independent integration audit of actual CAD, native PCB positions and service space."""
from pathlib import Path
import sys, json, hashlib, re, math
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A, Part
R = Path(__file__).resolve().parent; ROOT = R.parent; V = A.Vector
P = json.loads((R/'cad/parameters.json').read_text()); cfg = P.get('controller_packaging', {})
J = json.loads((R/'output/build_report.json').read_text())
sys.path.insert(0,str(R/'cad')); from kinematics import solve
pose=solve(P,18);a=V(*pose['A']);rot=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
doc = A.openDocument(str(R/'cad/assembly.FCStd')); shapes={}
for o in doc.Objects:
 if not hasattr(o,'Role'):continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 shapes[o.Label.replace(' ','_')]=s
assert 'Controller_PCB' in shapes, 'Controller is still absent from the housing'
checks={};clearances={}
def check(n,v):checks[n]=bool(v)
# Read native KiCad mounting-hole and module poses independently of circuit.json.
text=(ROOT/'electronics/hardware/M5.kicad_pcb').read_text()
chunks=re.split(r'\n\s*\(footprint ',text)[1:]; footprints={}
for chunk in chunks:
 ref=re.search(r'\(property "Reference" "([^"]+)"',chunk)
 at=re.search(r'\n\s*\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)',chunk)
 if ref and at:footprints[ref[1]]=[float(at[1]),float(at[2]),float(at[3]or 0)]
holes=[footprints['H1'][:2],footprints['H2'][:2]]
check('two_existing_native_PCB_holes',holes==cfg['mounting_holes_uv_mm'])
circuit=json.loads((ROOT/'electronics/circuit.json').read_text())
check('native_module_and_terminal_positions',all(max(abs(footprints[q['ref']][0]-q['x']),abs(footprints[q['ref']][1]-q['y']),abs((footprints[q['ref']][2]-q.get('rotation',0)+180)%360-180))<.001 for q in circuit['components'] if q['assembly']=='hand'))
check('unchanged_routed_PCB_hash',hashlib.sha256((ROOT/'electronics/hardware/M5.kicad_pcb').read_bytes()).hexdigest()==P['controller_pcb_sha256'])
check('all_49_SMT_components_in_model',sum('Controller_'+q['ref']in shapes for q in circuit['components']if q['assembly']=='factory')==49)
board=shapes['Controller_PCB'];b=board.BoundBox
check('board100x55x16',max(abs(x-y)for x,y in zip([b.ZLength,b.YLength,b.XLength],[100,55,1.6]))<1e-5)
for i,(u,v)in enumerate(holes,1):
 cy=-113+v;cz=-60-u
 for label,rad in [('PCB',1.6),('standoff_insulator_'+str(i),1.65),('washer_'+str(i),1.6)]:
  s=shapes['Controller_'+label]
  fs=[f for f in s.Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-rad)<1e-5 and abs(f.Surface.Axis.x)>.99999 and math.hypot(f.Surface.Center.y-cy,f.Surface.Center.z-cz)<1e-5]
  check(f'mount_{i}_{label}_axis',bool(fs))
 screw=shapes['Controller_screw_'+str(i)];nut=shapes['Controller_nut_'+str(i)]
 check('mount_'+str(i)+'_recessed_tip',screw.BoundBox.XMin>-67)
 check('mount_'+str(i)+'_full_nut_engagement',abs(nut.BoundBox.XLength-4)<1e-5 and nut.BoundBox.XMin-screw.BoundBox.XMin>.5)
 clearances['PCB mount'+str(i)+' to chassis']=board.distToShape(shapes['ASA_Main_tray'])[0]
# Conservative25mm assembly depth includes all stock modules/terminal heights.
# Two mm solder space is independently checked behind the carrier.
occupied=Part.makeBox(25,56,101,V(-55,-113.5,-160.5))
solder=Part.makeBox(2,55,100,V(-57,-113,-160))
for u,v in holes:solder=solder.cut(Part.makeCylinder(4.8,4,V(-58,-113+v,-60-u),V(1,0,0)))
mech=[n for n in shapes if not n.startswith('Controller_')and n!='ASA_Main_tray_cutaway']
interferences=[]
for n in mech:
 s=shapes[n]
 # Broad bounds skip before exact Boolean, and use the independent common helper.
 for label,space in [('populated_board',occupied),('underside_solder',solder)]:
  if any(min(getattr(space.BoundBox,k+'Max'),getattr(s.BoundBox,k+'Max'))-max(getattr(space.BoundBox,k+'Min'),getattr(s.BoundBox,k+'Min'))<=1e-6 for k in ('X','Y','Z')):continue
  vol=space.common(s).Volume
  if vol>.025:interferences.append(dict(space=label,part=n,volume_mm3=vol))
check('assembled_envelope_clear_of_mechanics',not interferences)
# USB plug lies above low SMT parts and beside the motor, with lid removed.
usb=Part.makeBox(11,11,26,V(-47,-82,-115.8));usb_hits=[]
for n,s in shapes.items():
 if n in ('Controller_USB_connector','Controller_MCU1_components','Controller_MCU1'):continue
 if any(min(getattr(usb.BoundBox,k+'Max'),getattr(s.BoundBox,k+'Max'))-max(getattr(usb.BoundBox,k+'Min'),getattr(s.BoundBox,k+'Min'))<=1e-6 for k in ('X','Y','Z')):continue
 if usb.common(s).Volume>.025:usb_hits.append(n)
check('USB_plug_service_space',not usb_hits)
antenna=shapes['Controller_FPC_antenna'];a=antenna.BoundBox
check('antenna_outside_carrier_copper_footprint',a.ZMin-board.BoundBox.ZMax>13.9)
for n in ['PM37_motor_envelope','Stock_bearing_floor_clamp','Stock_spring_crossbar']:
 clearances['antenna / '+n]=antenna.distToShape(shapes[n])[0]
check('antenna_mechanical_separation_over20mm',min(v for k,v in clearances.items()if k.startswith('antenna /'))>20)
# Manufacturer65±2mm lead versus a conservative polyline route; layout must not
# rely on stretching the shortest supplied lead. RF response still needs a test.
route=[V(*q)for q in [[-42,-77,-77],[-38,-77,-58],[-50,-86,-44],[-58.2,-89,-37]]]
length=sum((b-a).Length for a,b in zip(route,route[1:]))
check('antenna_stock_cable_has_slack',length+5<95)
check('no_mains_in_ASA',cfg['supply']=='GST160A12-R7B'and cfg['ac_cord']=='Eaton P006-025')
check('wired_hardware_STOP_retained',cfg['wireless_wall_control'] is False)
check('DC_polarity_matches_supply',cfg['dc_input_contact_assignment']=={'1':'+12V','2':'GND','3':'GND','4':'+12V'})
check('four_ASA_prints',len(J['print_parts'])==4)
float_hits=[]
for shift in(-.7,0,.7):
 for suffix in ['screw_2','nut_2','washer_2','standoff_insulator_2']:
  q=shapes['Controller_'+suffix].copy();q.translate(V(0,shift*41/math.hypot(63,41),-shift*63/math.hypot(63,41)))
  volume=q.common(shapes['ASA_Main_tray']).Volume
  if volume>.025:float_hits.append(dict(shift_mm=shift,part=suffix,volume_mm3=volume))
check('floating_hardware_clears_actual_ASA_for07mm_each_way',not float_hits)

hole_span=math.hypot(63,41)
thermal_shift=hole_span*cfg['mount_ASA_CTE_per_K']*cfg['mount_CTE_screen_K']
check('floating_mount_covers_ASA_hot_PCB_cold_plus02mm_setup_error',cfg['floating_mount_total_slide_mm']/2>thermal_shift+.2)
check('floating_mount_axial_gap_covers12mm_ASA_stack_growth',cfg['floating_mount_axial_play_mm']>12*cfg['mount_ASA_CTE_per_K']*cfg['mount_CTE_screen_K']+.02)
report=dict(passed=all(checks.values()),native_sha256=J['native_sha256'],pcb_sha256=P['controller_pcb_sha256'],checks=checks,clearances_mm=clearances,interferences=interferences,floating_mount_collisions=float_hits,USB_collisions=usb_hits,floating_mount_heat_shift_bound_mm=thermal_shift,antenna_route_mm=length,antenna_minimum_cable_mm=95,physical_validation=False,RF_validated=False,thermal_qualified=False)
(R/'output/controller_fit_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print('CONTROLLER_FIT',report['passed'],[k for k,v in checks.items()if not v]);print('INTERFERENCE',interferences,'USB',usb_hits)
assert report['passed']
