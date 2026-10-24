"""T8: immutable T7 input, stock 32 mm motor mount and room for rear terminals."""
from pathlib import Path
import sys,json,math,hashlib,copy
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
from geometry import V,cyl,washer,spring_parts
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];OLD=ROOT/'revisions/rev-t7-measured-fit'
baseline=OLD/'cad/transom_hybrid_rev_t7.FCStd';SHA='bffbfa0f3dc17b951c01d6e1188632b32c4e22438ba3a09703bdef77f56c86fc'
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==SHA
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
D=json.loads((OLD/'output/model_data.json').read_text());P=copy.deepcopy(D['parameters']);M=copy.deepcopy(json.loads((OLD/'machining/manifest.json').read_text()))
po=solve(P,P['nominal_crank_angle_deg']);a=V(*po['A']);rt=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
src=A.openDocument(str(baseline));doc=A.newDocument('TransomCompactT8');items=[];meta={q['name']:q for q in D['parts']}
for ob in src.Objects:
 if 'Role' not in ob.PropertiesList:continue
 name=ob.Label.replace(' ','_');q=copy.deepcopy(meta.get(name,dict(name=name,group=ob.Role,spring_moving=ob.SpringMoving,sku='existing linkage',note='Inherited photo-derived linkage context',color=[.57,.59,.55],opacity=1)));sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 q['shape']=sh;q['name']=name.replace('GM37','HD32').replace('Motor_clamp_88','Motor_clamp_32');items.append(q)
A.closeDocument(src.Name)
by={q['name']:q for q in items};extension=15.;cutz=-130.
def stretch(sh,axis,station,extra):
 # Retain both original sides and extrude the actual section at the split.
 if axis=='z':
  backbox=Part.makeBox(2000,2000,1000+station,V(-1000,-1000,-1000));frontbox=Part.makeBox(2000,2000,1000-station,V(-1000,-1000,station));normal=V(0,0,-extra)
 else:
  backbox=Part.makeBox(2000,1000+station,2000,V(-1000,-1000,-1000));frontbox=Part.makeBox(2000,1000-station,2000,V(-1000,station,-1000));normal=V(0,-extra,0)
 front=sh.common(frontbox);rear=sh.common(backbox);rear.translate(normal)
 faces=[f for f in front.Faces if getattr(f.BoundBox,axis.upper()+'Length')<1e-6 and abs(getattr(f.CenterOfMass,axis)-station)<1e-5]
 assert faces,'No section faces for stretch'
 out=front.fuse(rear)
 for f in faces:out=out.fuse(f.extrude(normal))
 out=out.removeSplitter();assert out.isValid() and len(out.Solids)==1
 return out
for name in ('S_metal_base','S_printed_left_half','S_printed_right_half'):by[name]['shape']=stretch(by[name]['shape'],'z',cutz,extension)
# Move rear mounting/cable hardware and rear top fastener together with the rear shell.
rear_names=[]
for q in items:
 name=q['name']
 if name.startswith(('Rear_bent_hanger','Rear_U_','Stock_rear_hinge_','T_hinge_','Conduit_')) or (name.startswith('T_top_') and q['shape'].BoundBox.ZMax<cutz):
  q['shape'].translate(V(0,0,-extension));rear_names.append(name)
  if name.startswith('T_top_'):q['name']=name.rsplit('_',1)[0]+'_'+str(float(name.rsplit('_',1)[1])-extension)
# The same purchased 32 mm clamp and 3 mm spacers now carry motor and cartridge.
sh=by['Stock_bearing_floor_clamp']['shape'].copy();sh.translate(V(0,0,P['motor_mount_z_mm']-P['stock_bearing_post_centres_z_mm'][0]))
by['Motor_clamp_32'].update(shape=sh,sku='1400-0032-0032',note='Stock 32 mm clamp; same SKU and height as bearing mount. Two stock 3 mm spacers; M4x12 floor screws.')
F=P['floor_inside_y_mm'];CY=P['roller_center_y_mm'];front=-73.55
body=cyl(16,28.5,(0,CY,front-28.5)).fuse(cyl(19,57.1,(0,CY,front-85.6))).fuse(cyl(10,3,(0,CY,front)))
# Rear solder lugs are included in the motor envelope; leave wire bend space behind them.
for xx in (-10,10):body=body.fuse(Part.makeBox(3,.8,5.5,V(xx-1.5,CY-.4,front-91.1)))
body=body.removeSplitter()
by['HD32_motor_envelope'].update(shape=body,sku='ServoCity 638282',note='437 RPM HD motor, 32 mm gearbox, 38 mm can, 85.6 mm body + 5.5 mm terminal envelope. Dimensions from manufacturer drawing; not custom-machined.')
# Drawing: tip19.2mm ahead of gearbox face,3mm boss,12mm flat from tip.
tip=front+19.2;shoulder=front+3
shaft=cyl(3,tip-shoulder,(0,CY,shoulder)).cut(Part.makeBox(8,4,12.1,V(-4,CY+2.5,tip-12)))
by['HD32_output_shaft'].update(shape=shaft,sku='included with 638282',note='16.2 mm exposed6 mm shaft;12 mm D-flat from free tip,5.5 mm across flat. Tip remains19.2 mm ahead of gearbox face;12.5 mm coupling insertion. Independent axle bearings carry wheel load.')
for xx in (-16,16):
 source=by['T_bearing_spacer_'+str(xx)]['shape'].copy();source.translate(V(0,0,P['motor_mount_z_mm']-P['stock_bearing_post_centres_z_mm'][0]))
 by['T_motor_spacer_'+str(xx)].update(shape=source,sku='1502-0006-0030',note='Stock 3 mm spacer, common to all four drive mount feet.')
 source=by['T_bearing_screw_'+str(xx)]['shape'].copy();source.translate(V(0,0,P['motor_mount_z_mm']-P['stock_bearing_post_centres_z_mm'][0]))
 by['T_motor_screw_'+str(xx)].update(shape=source,sku='M4x12 DIN7991 A2',note='Same M4x12 countersunk screw as bearing-floor and cover joints.')
P.update(revision='T8 — compact faster manual drive',motor_sku='638282',motor_vendor='ServoCity',motor_nominal_voltage_V=12,motor_ambient_max_C=60,motor_nominal_speed_RPM=437,motor_rated_speed_RPM=389,motor_rated_torque_Nm=3.2*.0980665,motor_rated_current_A=2,motor_architecture='Stock32mm floor clamp and3mm spacers; same as axle cartridge mount',rear_extension_mm=extension,terminal_clearance_design_note='15 mm rear extension includes rear motor solder lugs and wire bend space; stock axle/tire/coupler retained.',body_rear_z_mm=P['body_rear_z_mm']-extension,body_length_mm=P['body_length_mm']+extension,conduit_mount_rear_z_mm=P['conduit_mount_rear_z_mm']-extension,rear_clamp_station_z_mm=P['rear_clamp_station_z_mm']-extension,rear_hinge_axis_mm=[P['rear_hinge_axis_mm'][0],P['rear_hinge_axis_mm'][1],P['rear_hinge_axis_mm'][2]-extension],spring_nominal_length_mm=21.0,spring_bottom_y_mm=P['spring_bottom_y_mm']+1.5,release_range_deg=[-.2,.3],nominal_release_deg=0,stroke_time_goal_s=[10,15],stroke_time_is_hard_limit=False,status='T8 digital integration; physical commissioning required')
P.update(**{'shell_outer_length_mm': 219.5, 'temperature_design_target_C': 60, 'commissioning_max_motor_case_and_internal_air_C': 55, 'heat_screen_upper_sensitivity_C': 65.5555556, 'spring_stop_sku': 'McMaster92871A063', 'rear_clamp_sku': 'McMaster8896T104', 'conduit_sku': 'McMaster6963T93', 'gland_sku': '6963T93', 'gland_thread_length_mm': 11.43, 'clear_tube_mount_zone_estimate_z_mm': [-406.61, -101.81], 'site_structure_source': 'Measured27mm clear tube starts90mm behindtube-side rim and continuesabout12in;carrier/roof/brackets remainphoto-derived context', 'rear_bare_tube_photo_reading_mm': None, 'main_screw': 'M4x12 andM4x20 DIN7991 A2', 'model_metadata_update': 'T8 current purchase labels and thermal operating criteria;geometry unchanged'})
P['cover_fasteners_xz_mm']=[[x,z-extension if z<cutz else z] for x,z in P['cover_fasteners_xz_mm']]
for q in P['drive_mount_stacks']:
 if q['part']=='Motor_clamp_88':q.update(part='Motor_clamp_32',spacer_mm=3,screw_length_mm=12,thread_insertion_mm=12-P['base_thickness_mm']-3+P['drive_head_recess_mm'])
P['spring_preload_change_mm']=1.5
P.update(audit_revision='T8.1',motor_shaft_visible_mm=16.2,motor_shaft_tip_from_face_mm=19.2,motor_shaft_flat_length_mm=12.,motor_shaft_across_flat_mm=5.5,nominal_motor_coupler_insertion_mm=12.5,gearbox_face_z_mm=front,motor_boss_length_mm=3.,stock_hinge_pin_diameter_mm=3.,stock_hinge_moving_knuckle_center_span_mm=12.)
for name in ('Spring_bottom_washer','Spring_adjust_locknut','Spring_stop_sleeve'):
 if name in by:by[name]['shape'].translate(V(0,1.5,0))
coil,upper,L=spring_parts(P,0)
by['Front_compression_spring']['shape']=coil
# The upper washer remains on its loaded shelf datum.
P['spring_nominal_length_mm']=L
P['new_motor_source']='research/fast-drive-2026-10-23/sources/638282_437rpm.pdf'
P['input_native_sha256']=SHA
P['rear_shifted_parts']=rear_names
M.update(revision='T8',native_file='cad/transom_hybrid_rev_t8.FCStd',assembly_step='cad/transom_hybrid_rev_t8.step',manufacturing_release=False)
for row in M['parts']:
 sh=by[row['name']]['shape'];assert sh.isValid() and len(sh.Solids)==1,(row['name'],len(sh.Solids))
 row.update(volume_mm3=sh.Volume,mass_g=sh.Volume*(.0079 if row['material']=='304 stainless' else .0027),dimensions_mm=[sh.BoundBox.XLength,sh.BoundBox.YLength,sh.BoundBox.ZLength])
 quote=sh.copy()
 if row['id']=='S01_base':
  for pt in row['flat_outline_mm']:
   if pt[1]<cutz:pt[1]-=extension
  for pt in row['flat_holes_mm']:
   if pt[1]<cutz:pt[1]-=extension
  for ss in row['flat_slots']:
   if ss['center_mm'][1]<cutz:ss['center_mm'][1]-=extension
  for tap in row['tapped_holes']:
   if tap['z_mm']<cutz:tap['z_mm']-=extension
  for cs in row['countersinks']:
   point=V(cs['x_mm'],cs['entry_y_mm'],cs['z_mm']);fill=Part.makeCone(cs['outer_diameter_mm']/2,cs['minor_diameter_mm']/2,cs['depth_mm'],point,V(0,1,0)).cut(cyl(cs['minor_diameter_mm']/2,cs['depth_mm'],tuple(point),(0,1,0)));quote=quote.fuse(fill)
  quote=quote.removeSplitter()
  flat=Part.read(str(OLD/'machining'/row['flat_reference']));flat=stretch(flat,'y',cutz,extension);flat.exportStep(str(R/'machining'/row['flat_reference']))
 quote.exportStep(str(R/'machining'/row['quote_step']));sh.exportStep(str(R/'machining'/row['finished_reference']))
# Native model and exchanges are generated by the same tested exporter as T7.
source=(OLD/'cad/build_measured.py').read_text();tail=source[source.index('# Native model and lightweight review mesh'):]
tail=tail.replace('rev_t7','rev_t8').replace("print('Built measured T7',dy,dz,frontdy,keeperdy,flush=True)","print('Built compact T8',flush=True)")
tail=tail.replace("P['measured_geometry_changes']=dict(drive_raise_y_mm=dy,front_shift_z_mm=dz,front_lower_jaw_shift_y_mm=frontdy,front_keeper_shift_y_mm=keeperdy,old_native_sha256=SHA)","P['input_native_sha256']=SHA")
exec(tail)
