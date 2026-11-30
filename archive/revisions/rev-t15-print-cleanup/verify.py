"""Exact native/export/contact audit for the T15 changes; no physical proof."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parents[1];V=A.Vector
J=json.loads((R/'output/build_report.json').read_text());P=json.loads((R/'cad/parameters.json').read_text());D=json.loads((R/'output/model_data.json').read_text());meta={q['name']:q for q in D['parts']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();checks={}
checks['T14_source_files_unchanged']=all(sha(ROOT/p)==h for p,h in J['source_hashes'].items())
checks['native_matches_build']=sha(R/'cad/transom_t15.FCStd')==J['native_sha256']
d=A.openDocument(str(R/'cad/transom_t15.FCStd'));by={o.Label.replace(' ','_'):o for o in d.Objects if hasattr(o,'Role')}
checks['native_valid_solids']=all(o.Shape.isValid()and o.Shape.Volume>0 for o in by.values())
step=Part.read(str(R/'cad/transom_t15.step'));cmp=Part.makeCompound([s for o in by.values()if o.Role not in('glazing','axes')for s in o.Shape.Solids])
checks['assembly_STEP_count_volume']=step.isValid()and len(step.Solids)==len(cmp.Solids)and abs(step.Volume-cmp.Volume)/cmp.Volume<1e-6
center=lambda s:sum((q.CenterOfMass*q.Volume for q in s.Solids),V())/s.Volume
checks['assembly_STEP_center']=(center(step)-center(cmp)).Length<1e-4
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
po=solve(P,18);a=V(*po['A']);r=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-r.multVec(a),r)
neutral={}
for n,o in by.items():
 sh=o.Shape.copy()
 if o.Role in('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 neutral[n]=sh
sys.path.insert(0,str(R));from section_properties import write_sections
write_sections(neutral,R/'output/section_properties.json',J['native_sha256'])
for row in J['print_parts']:
 f=row['file'];m=Mesh.Mesh(str(R/'print'/(f+'.stl')));s=Part.read(str(R/'print'/(f+'.step')))
 checks[f+'_closed_solid']=s.isValid()and len(s.Solids)==1 and m.isSolid()
 checks[f+'_mesh_volume']=abs(m.Volume-s.Volume)/s.Volume<.005
 checks[f+'_bed200_with_brim']=m.BoundBox.XLength+10<=200 and m.BoundBox.YLength+10<=200 and m.BoundBox.ZLength<=200
 if not row.get('inherited'):
  master=Part.read(str(R/'print'/(f+'_installed.step')));checks[f+'_native_identity']=master.cut(neutral[row['name']]).Volume+neutral[row['name']].cut(master).Volume<.001
old=A.openDocument(str(ROOT/'revisions/rev-t14-asa-box/cad/transom_asa_t14.FCStd'));oldby={o.Label.replace(' ','_'):o for o in old.Objects if hasattr(o,'Role')}
for n in ['Stealth_tire','Motor_clamp_37','PM37_motor_envelope','Stock_bearing_cartridge','Stock_6mm_D_shaft','ASA_yoke_crosspin','Stock_rear_hinge_moving_leaf','LIMIT_collar_half_A','LIMIT_collar_half_B']:
 checks['retained_'+n]=abs(by[n].Shape.Volume-oldby[n].Shape.Volume)<.001 and(center(by[n].Shape)-center(oldby[n].Shape)).Length<1e-4
changed=set(J['custom_parts'])|{n for n in by if n not in oldby or abs(by[n].Shape.Volume-oldby[n].Shape.Volume)>.001 or(center(by[n].Shape)-center(oldby[n].Shape)).Length>.001}
def overlap(a,b):
 x=a.BoundBox;y=b.BoundBox
 return all(min(getattr(x,k+'Max'),getattr(y,k+'Max'))-max(getattr(x,k+'Min'),getattr(y,k+'Min'))>1e-6 for k in('X','Y','Z'))
def allowed(n,m):
 for x,y in((n,m),(m,n)):
  if x.startswith('Bridge_cap_screw_')and y=='Bridge_captive_nut_'+x.split('Bridge_cap_screw_')[1]:return True
  if x.startswith('ASA_roof_screw_')and y=='ASA_roof_nut_'+x.split('_screw_')[1]:return True
  if x.startswith('ASA_hinge_screw_')and y=='ASA_hinge_nut_'+x.split('_screw_')[1]:return True
  if x.startswith('ASA_metal_eye_')and y=='ASA_eye_nut_'+x.split('ASA_metal_eye_')[1]:return True
  if x.startswith('ASA_motor_screw_')and y=='Motor_clamp_37':return True
  if x.startswith('ASA_bearing_screw_')and y=='Stock_bearing_floor_clamp':return True
 return{n,m}=={'Pickup_screw','Pickup_nut'}
hits=[];intended=[];tests=0
for n in sorted(changed):
 print('PAIR',n,flush=True)
 for m,o in by.items():
  if m==n or m in changed and m<n or o.Role in('axes','glazing','rejected'):continue
  if not overlap(by[n].Shape,o.Shape):continue
  tests+=1;vol=by[n].Shape.common(o.Shape).Volume
  if vol>.025:(intended if allowed(n,m)else hits).append(dict(a=n,b=m,volume_mm3=vol))
checks['no_nominal_unclassified_interference']=not hits
front=neutral['Stock_front_plate'];yoke=neutral['Existing_cover_flange_-1']
checks['front_heel_contact_retained']=front.distToShape(yoke)[0]<1e-5
heel=Part.makeBox(16.51,.1,14.5,V(-16.51/2,-31.33,-37.31))
checks['entire_previous_heel_patch_supported']=front.common(heel.translated(V(0,-.1,0))).Volume>.99*16.51*.1*14.5
checks['front_plate_thickness_3175']=abs(front.BoundBox.YLength-3.175)<1e-5
checks['front_stock_outline']=abs(front.BoundBox.XLength-50.8)<1e-5 and abs(front.BoundBox.ZLength-53.975)<1e-5
checks['sensor_adhesive_gap_02']=abs(neutral['ASA_Main_tray'].distToShape(neutral['DRV5033_body_envelope'])[0]-.2)<.001
checks['no_sensor_arm_or_pickup_hardware']=not any(n in by for n in ['Hall_carrier_ASA','Pickup_screw','ASA_pickup_screw'])
checks['sensor_centered_on_magnet_circle']=abs(neutral['DRV5033_body_envelope'].CenterOfMass.x)<.001 and abs(neutral['DRV5033_body_envelope'].CenterOfMass.y+50.7)<.001
checks['no_capsules']=not any(n.startswith('Magnet_capsule')for n in by)
tails=[]
def tail(s,n,axis,min_tail=1.4):
 u=V(*axis);extent=lambda sh:max(v.Point.dot(u)for v in sh.Vertexes)
 t=extent(neutral[s])-extent(neutral[n]);tails.append(dict(screw=s,nut=n,tail_mm=t));checks['tail_'+s]=min_tail<=t<=5
for x in(-36.,36.):tail('Bridge_cap_screw_'+str(x),'Bridge_captive_nut_'+str(x),(0,-1,0))
checks['two_internal_bridge_fasteners']=len([n for n in by if n.startswith('Bridge_cap_screw_')])==2
checks['no_lid_fasteners_or_sleeves']=not P['cover_fasteners_xz_mm'] and not any(n.startswith(('ASA_roof_screw_','Bridge_cover_sleeve_'))for n in by)
checks['thin_lid_3mm']=P['box_roof_thickness_mm']==3
lid=neutral['ASA_Roof_bridge'];tray=neutral['ASA_Main_tray'];top=P['body_roof_seat_y_mm']
checks['internal_heads_clear_lid']=min(top-neutral['Bridge_cap_screw_'+str(x)].BoundBox.YMax for x in(-36.,36.))>1.1
checks['lid_no_underside_nubs']=lid.common(Part.makeBox(92,6,165,V(-46,top-6.01,-180))).Volume<.001
checks['lid_flat_3mm_envelope']=abs(lid.BoundBox.YMin-top)<1e-5 and abs(lid.BoundBox.YLength-3)<1e-5
checks['lid_inset_84mm_width']=abs(lid.BoundBox.XLength-84)<1e-5
for sign in(-1,1):
 ledge=Part.makeBox(3.5,.1,20,V(38.25 if sign>0 else -41.75,top-.1,-135))
 checks['side_seating_ledge_'+str(sign)]=abs(tray.common(ledge).Volume-ledge.Volume)<.001
for name,z in [('rear',-172.5),('front',-28.2)]:
 lip=Part.makeBox(70,1,1,V(-35,top+3.6,z))
 air=Part.makeBox(70,.44,1,V(-35,top+3.03,z))
 checks[name+'_channel_retaining_lip']=abs(tray.common(lip).Volume-lip.Volume)<.001
 checks[name+'_channel_vertical_air']=tray.common(air).Volume+lid.common(air).Volume<.001
# Differential-heat + print-error budget. CTE is a design assumption because
# the actual filament supplier and print direction are unspecified.
z0,z1=P['lid_channel_stops_z_mm'];L=lid.BoundBox.ZLength
alpha=P['lid_CTE_assumption_per_K'];delta=P['lid_temperature_difference_screen_K'];err=P['lid_combined_print_error_allowance_mm']
thermal=dict(lid_length_mm=L,channel_stop_distance_mm=z1-z0,cold_total_clearance_mm=z1-z0-L,CTE_assumption_per_K=alpha,differential_temperature_K=delta,combined_print_error_allowance_mm=err,length_growth_mm=L*alpha*delta)
thermal['remaining_length_clearance_mm']=z1-z0-L-thermal['length_growth_mm']-err
thermal['remaining_height_clearance_mm']=P['lid_channel_height_mm']-3-3*alpha*delta-err
checks['heat_and_print_error_length_budget']=thermal['remaining_length_clearance_mm']>.3
checks['heat_and_print_error_height_budget']=thermal['remaining_height_clearance_mm']>.08
checks['channel_overlap_after_full_cold_float']=P['lid_channel_overlap_mm']-thermal['cold_total_clearance_mm']/2>=2.39
# Verify every millimetre of the90mm lid withdrawal against the stationary
# assembly,including drawbolt,internal bridge screws and fixed Hall wiring.
removal_hits=[];removal_tests=0
H=V(*P['rear_hinge_axis_mm']);service_releases=[-.2,0,.3]
def service_pose(s,n,angle):
 sh=s.copy()
 if meta[n].get('spring_moving'):sh.rotate(H,V(1,0,0),angle)
 if by[n].Role in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 return sh
for angle in service_releases:
 posed={n:service_pose(sh,n,angle)for n,sh in neutral.items()}
 for shift in range(91):
  sh=service_pose(lid.translated(V(shift,0,0)),'ASA_Roof_bridge',angle)
  for n,other in posed.items():
   if n=='ASA_Roof_bridge' or by[n].Role in('axes','glazing','rejected'):continue
   if not overlap(sh,other):continue
   removal_tests+=1;vol=sh.common(other).Volume
   if vol>.025:removal_hits.append(dict(release_deg=angle,shift_x_mm=shift,part=n,volume_mm3=vol))
checks['lid_273_pose_removal_path']=not removal_hits
checks['lid_fully_outside_chassis_at_90mm']=lid.BoundBox.XMin+90>tray.BoundBox.XMax
# Expand panel around its Z centre,from its lower Y surface,free toward +X.
# Added dimensional error consumes the full stated combined tolerance budget.
b=lid.BoundBox;mx=A.Matrix();mx.A11=1+alpha*delta;mx.A22=1+alpha*delta+err/3;mx.A33=1+alpha*delta+err/L
mx.A14=b.XMin*(1-mx.A11);mx.A24=top*(1-mx.A22);mx.A34=(b.ZMin+b.ZMax)/2*(1-mx.A33)
hot=lid.transformGeometry(mx);hot_hits=[]
for n,other in neutral.items():
 if n=='ASA_Roof_bridge' or by[n].Role in('axes','glazing','rejected'):continue
 if overlap(hot,other)and hot.common(other).Volume>.025:hot_hits.append(n)
checks['expanded_panel_no_installed_collision']=not hot_hits
service=dict(native_sha256=J['native_sha256'],passed=not removal_hits and not hot_hits and all(v for k,v in checks.items()if k.startswith(('heat_','channel_overlap'))),thermal_budget=thermal,removal_positions=91,release_samples_deg=service_releases,removal_poses=273,extraction_direction='+X',extraction_travel_mm=90,exact_pair_tests=removal_tests,collisions=removal_hits,expanded_panel_collisions=hot_hits,scope='Actual nominal head placement and1mm-spaced removal samples at3 release states;50K differential heat with assumed CTE and0.4mm combined print error. Actual ASA shrink/warp and site access require trial fit.',physical_validation=False)
(R/'output/lid_service_checks.json').write_text(json.dumps(service,indent=2)+'\n')
for x in(-14.,14.):tail('ASA_metal_eye_'+str(x),'ASA_eye_nut_'+str(x),(0,-1,0),1.6)
for x in(-9,9):tail('ASA_hinge_screw_True_'+str(x),'ASA_hinge_nut_True_'+str(x),(0,0,1))
# Full pulley and inherited magnet swept envelopes.
env=[Part.makeCylinder(63,P['pulley_width'],V(0,0,-P['pulley_width']/2),V(0,0,1)),Part.makeCylinder(52.7,4.8,V(0,0,-16.81),V(0,0,1))]
sweep=[]
for n in J['custom_parts']:
 if n=='DRV5033_body_envelope':continue
 for i,s in enumerate(env):
  if overlap(neutral[n],s)and neutral[n].common(s).Volume>.025:sweep.append([n,i])
checks['pulley360_sweep_clear']=not sweep
report=dict(passed=all(checks.values()),checks=checks,check_count=len(checks),native_sha256=J['native_sha256'],changed_parts=sorted(changed),nominal_pair_tests=tests,collisions=hits,intended_thread_contacts=intended,tails=tails,sweep_collisions=sweep,physical_validation=False)
(R/'output/export_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('T15_VERIFY',report['passed'],'FAIL',[k for k,v in checks.items()if not v],flush=True);print('COLLISIONS',json.dumps(hits),flush=True)
assert report['passed']
