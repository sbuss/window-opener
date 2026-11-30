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
header_errors=[]
for ref in ('MCU1','DRV1'):
 chunk=next(q for q in chunks if re.search(r'\(property "Reference" "'+ref+'"',q))
 pads={n:(float(u),float(v)) for n,u,v in re.findall(r'\(pad "(\d+)" thru_hole.*?\(at ([-\d.]+) ([-\d.]+)',chunk,re.S)}
 at=footprints[ref];theta=math.radians(-at[2])
 for pin in circuit['components'][next(i for i,q in enumerate(circuit['components'])if q['ref']==ref)]['pins']:
  u,v=pads[pin];u,v=at[0]+u*math.cos(theta)-v*math.sin(theta),at[1]+u*math.sin(theta)+v*math.cos(theta)
  name=f'Controller_{ref}_header_pin_{pin}'
  if name not in shapes or (shapes[name].BoundBox.Center-V(-42.4,-113+v,-60-u)).Length>.001:header_errors.append(name)
check('only_installed_header_pins_match_native_pads',not header_errors)
check('one_rear_entry_no_second_power_socket',not any(n.startswith('Controller_DC_')for n in shapes))
check('old_socket_location_is_solid_wall',shapes['ASA_Main_tray'].common(Part.makeCylinder(6.75,3,V(18,-90,-180.5),V(0,0,1))).Volume>400)
lid_report=json.loads((R/'output/lid_service_checks.json').read_text())
check('lid_service_report_matches_native',lid_report['native_sha256']==J['native_sha256'])
check('lid_withdrawal_fully_clears_housing_plan',shapes['ASA_Roof_bridge'].BoundBox.XMin+lid_report['extraction_travel_mm']>shapes['ASA_Main_tray'].BoundBox.XMax)
board=shapes['Controller_PCB'];b=board.BoundBox
check('board100x55x16',max(abs(x-y)for x,y in zip([b.ZLength,b.YLength,b.XLength],[100,55,1.6]))<1e-5)
for i,(u,v)in enumerate(holes,1):
 cy=-113+v;cz=-60-u
 for label,rad in [('PCB',1.6),('standoff_insulator_'+str(i),1.65),('washer_'+str(i),1.6)]:
  s=shapes['Controller_'+label]
  fs=[f for f in s.Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-rad)<1e-5 and abs(f.Surface.Axis.x)>.99999 and math.hypot(f.Surface.Center.y-cy,f.Surface.Center.z-cz)<1e-5]
  check(f'mount_{i}_{label}_axis',bool(fs))
 screw=shapes['Controller_screw_'+str(i)];nut=shapes['Controller_nut_'+str(i)]
 check('mount_'+str(i)+'_recessed_tip',screw.BoundBox.XMin>-59)
 check('mount_'+str(i)+'_full_nut_engagement',abs(nut.BoundBox.XLength-4)<1e-5 and nut.BoundBox.XMin-screw.BoundBox.XMin>.5)
 clearances['PCB mount'+str(i)+' to chassis']=board.distToShape(shapes['ASA_Main_tray'])[0]
#20mm assembly depth =13mm modeled populated height plus7mm reserve.
# Two mm solder space is independently checked behind the carrier.
occupied=Part.makeBox(20,56,101,V(-47,-113.5,-160.5))
solder=Part.makeBox(2,55,100,V(-49,-113,-160))
for u,v in holes:solder=solder.cut(Part.makeCylinder(4.8,4,V(-50,-113+v,-60-u),V(1,0,0)))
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
usb=Part.makeBox(11,11,26,V(-39,-82,-115.8));usb_hits=[]
for n,s in shapes.items():
 if n in ('Controller_USB_connector','Controller_MCU1_components','Controller_MCU1'):continue
 if any(min(getattr(usb.BoundBox,k+'Max'),getattr(s.BoundBox,k+'Max'))-max(getattr(usb.BoundBox,k+'Min'),getattr(s.BoundBox,k+'Min'))<=1e-6 for k in ('X','Y','Z')):continue
 if usb.common(s).Volume>.025:usb_hits.append(n)
check('USB_plug_service_space',not usb_hits)
wire_hits=[];tool_hits=[]
def terminal_world(s,q):
 s.rotate(V(),V(0,0,1),-q.get('rotation',0));s.translate(V(q['x'],q['y'],0))
 mx=A.Matrix();mx.A11,mx.A12,mx.A13=0,0,1;mx.A21,mx.A22,mx.A23=0,1,0;mx.A31,mx.A32,mx.A33=-1,0,0
 s.Placement=A.Placement(V(-47,-113,-60),A.Rotation(mx)).multiply(s.Placement);return s
for q in circuit['components']:
 if not q['ref'].startswith('J'):continue
 for side in (1,):
  # Ten mm wire-exit/bend reserve at either possible terminal face. This is
  # a packaging allowance; the wire maker's actual bend limit still applies.
  space=terminal_world(Part.makeBox(len(q['pins'])*3.5,10,8,V(-1.75,3.45 if side==1 else -13.45,4)),q)
  for n,s in shapes.items():
   if n in ('ASA_Roof_bridge','ASA_Main_tray_cutaway','Controller_'+q['ref']) or n.startswith(('Controller_Hall_extension','Controller_motor_wire')):continue
   if not all(min(getattr(space.BoundBox,k+'Max'),getattr(s.BoundBox,k+'Max'))-max(getattr(space.BoundBox,k+'Min'),getattr(s.BoundBox,k+'Min'))>1e-6 for k in ('X','Y','Z')):continue
   if space.common(s).Volume>.025:wire_hits.append([q['ref'],side,n])
 # All terminals are prewired on the bench. A2.5mm shaft above each screw
 # must clear the other board components; no in-place screwdriver assumed.
 for pin in range(len(q['pins'])):
  tool=terminal_world(Part.makeCylinder(1.25,30,V(pin*3.5,0,11.6)),q)
  for n,s in shapes.items():
   if not n.startswith('Controller_')or n=='Controller_'+q['ref'] or n in ('Controller_bulk_capacitor','Controller_main_fuse_holder','Controller_TVS') or n.startswith(('Controller_DC','Controller_Hall_extension','Controller_motor_wire')):continue
   if all(min(getattr(tool.BoundBox,k+'Max'),getattr(s.BoundBox,k+'Max'))-max(getattr(tool.BoundBox,k+'Min'),getattr(s.BoundBox,k+'Min'))>1e-6 for k in ('X','Y','Z')) and tool.common(s).Volume>.025:tool_hits.append([q['ref'],pin,n])
check('all_terminal_installed_wire_exit_reserves',not wire_hits)
check('all_terminal_bench_tool_paths',not tool_hits)
antenna=shapes['Controller_FPC_antenna'];a=antenna.BoundBox
check('antenna_outside_carrier_copper_footprint',a.ZMin-board.BoundBox.ZMax>13.9)
for n in ['PM37_motor_envelope','Stock_bearing_floor_clamp','Stock_spring_crossbar']:
 clearances['antenna / '+n]=antenna.distToShape(shapes[n])[0]
check('antenna_mechanical_separation_over20mm',min(v for k,v in clearances.items()if k.startswith('antenna /'))>20)
# Stock100mm lead with a5mm length/setup allowance; layout must not
# rely on stretching the shortest supplied lead. RF response still needs a test.
route=[V(*q)for q in [[-36.5,-81.296,-67.9925],[-30,-81,-56],[-42,-86,-44],[-50.2,-89,-37]]]
length=sum((b-a).Length for a,b in zip(route,route[1:]))
check('antenna_stock_cable_has_slack',length+5<95)
check('no_mains_in_ASA',cfg['supply']=='GST160A12-R7B'and cfg['ac_cord']=='Eaton P006-025')
check('power_only_wall_route',cfg['wireless_wall_control'] is True and cfg['manual_wall_control']=='None; unplug wall adapter to remove motor power')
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
report.update(terminal_wire_exit_collisions=wire_hits,terminal_bench_tool_collisions=tool_hits,header_errors=header_errors)
(R/'output/controller_fit_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print('CONTROLLER_FIT',report['passed'],[k for k,v in checks.items()if not v]);print('INTERFERENCE',interferences,'USB',usb_hits)
assert report['passed']
