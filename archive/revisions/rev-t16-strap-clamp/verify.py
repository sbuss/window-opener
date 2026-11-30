"""Exact native/export/contact audit for the T16 changes; no physical proof."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parents[1];V=A.Vector
J=json.loads((R/'output/build_report.json').read_text());P=json.loads((R/'cad/parameters.json').read_text());D=json.loads((R/'output/model_data.json').read_text());meta={q['name']:q for q in D['parts']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();checks={}
checks['T14_source_files_unchanged']=all(sha(ROOT/p)==h for p,h in J['source_hashes'].items())
checks['native_matches_build']=sha(R/'cad/transom_t16.FCStd')==J['native_sha256']
d=A.openDocument(str(R/'cad/transom_t16.FCStd'));by={o.Label.replace(' ','_'):o for o in d.Objects if hasattr(o,'Role')}
checks['native_valid_solids']=all(o.Shape.isValid()and o.Shape.Volume>0 for o in by.values())
step=Part.read(str(R/'cad/transom_t16.step'));cmp=Part.makeCompound([s for o in by.values()if o.Role not in('glazing','axes')for s in o.Shape.Solids])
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
for n in ['Stealth_tire','Motor_clamp_37','PM37_motor_envelope','Stock_bearing_cartridge','Stock_6mm_D_shaft','Stock_rear_hinge_moving_leaf','LIMIT_collar_half_A','LIMIT_collar_half_B']:
 checks['retained_'+n]=abs(by[n].Shape.Volume-oldby[n].Shape.Volume)<.001 and(center(by[n].Shape)-center(oldby[n].Shape)).Length<1e-4
changed=set(J['custom_parts'])|{n for n in by if n not in oldby or abs(by[n].Shape.Volume-oldby[n].Shape.Volume)>.001 or(center(by[n].Shape)-center(oldby[n].Shape)).Length>.001}
def overlap(a,b):
 x=a.BoundBox;y=b.BoundBox
 return all(min(getattr(x,k+'Max'),getattr(y,k+'Max'))-max(getattr(x,k+'Min'),getattr(y,k+'Min'))>1e-6 for k in('X','Y','Z'))
def allowed(n,m):
 for x,y in((n,m),(m,n)):
  if x.startswith('Strap_bolt_')and y=='Strap_nut_'+x.split('Strap_bolt_')[1]:return True
  if {x,y}=={'Spring_bolt','Spring_anchor_nut'}:return True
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
front=neutral['Stock_front_plate'];yoke=neutral['Existing_cover_flange_-1'];upper=neutral['Stock_front_straight']
checks['two_straps_contact_yoke']=front.distToShape(yoke)[0]<1e-5 and upper.distToShape(yoke)[0]<1e-5
checks['upper_strap_fits_534_gap']=P['front_strap_gap_mm']-upper.BoundBox.YLength>1.3
checks['upper_strap_fits_28_land']=upper.BoundBox.ZLength<=18.001 and P['front_strap_flat_length_mm']-upper.BoundBox.ZLength>=9.99
checks['two_4mm_straps']=abs(upper.BoundBox.YLength-4)<1e-5 and abs(front.BoundBox.YLength-4)<1e-5
checks['no_front_eye_pin_or_spacers']=not any(n.startswith(('ASA_metal_eye_','ASA_eye_','Stock_front_spacer_'))or n in('ASA_yoke_crosspin','ASA_crosspin_nut')for n in by)
# Count actual through-bore surfaces:all metal bores must match stock pattern.
def holes(name):
 out=[]
 for f in neutral[name].Faces:
  surf=f.Surface
  if isinstance(surf,Part.Cylinder)and abs(surf.Radius-2.65)<1e-5 and abs(abs(surf.Axis.y)-1)<1e-5:out.append([round(surf.Center.x,4),round(surf.Center.z,4)])
 return sorted(out)
C=P['front_plate_clamp_center_z_mm'];SZ=P['drawbolt_xz_mm'][1]
checks['upper_strip_only_three_factory_holes']=holes('Stock_front_straight')==sorted([[x,round(C,4)]for x in(-20.,0.,20.)])
checks['T_only_four_remaining_factory_holes']=holes('Stock_front_plate')==sorted([[x,round(C,4)]for x in(-20.,0.,20.)]+[[0.,round(C+20,4)]])
checks['anchor_only_three_factory_holes']=holes('Stock_spring_crossbar')==sorted([[x,round(SZ,4)]for x in(-20.,0.,20.)])
checks['spring_axis_matches_both_factory_holes']=abs(C+20-SZ)<1e-5 and abs(P['spring_crossbar_center_z_mm']-SZ)<1e-5
checks['centered_spring_no_lateral_moment']=abs(P['drawbolt_xz_mm'][0])<1e-6
checks['sensor_adhesive_gap_02']=abs(neutral['ASA_Main_tray'].distToShape(neutral['DRV5033_body_envelope'])[0]-.2)<.001
checks['no_sensor_arm_or_pickup_hardware']=not any(n in by for n in ['Hall_carrier_ASA','Pickup_screw','ASA_pickup_screw'])
c=neutral['DRV5033_body_envelope'].CenterOfMass
checks['sensor_centered_on_magnet_circle']=abs(math.hypot(c.x,c.y)-50.7)<.001
checks['no_capsules']=not any(n.startswith('Magnet_capsule')for n in by)
tails=[]
def tail(s,n,axis,min_tail=1.4):
 u=V(*axis);extent=lambda sh:max(v.Point.dot(u)for v in sh.Vertexes)
 t=extent(neutral[s])-extent(neutral[n]);tails.append(dict(screw=s,nut=n,tail_mm=t));checks['tail_'+s]=min_tail<=t<=6
for x in(-20.,20.):tail('Bridge_cap_screw_'+str(x),'Bridge_captive_nut_'+str(x),(0,-1,0))
checks['two_internal_bridge_fasteners']=len([n for n in by if n.startswith('Bridge_cap_screw_')])==2
checks['no_lid_fasteners_or_sleeves']=not P['cover_fasteners_xz_mm'] and not any(n.startswith(('ASA_roof_screw_','Bridge_cover_sleeve_'))for n in by)
checks['thin_lid_3mm']=P['box_roof_thickness_mm']==3
lid=neutral['ASA_Roof_bridge'];tray=neutral['ASA_Main_tray'];top=P['body_roof_seat_y_mm']
checks['forward_bridge_outside_lid']=neutral['Stock_spring_crossbar'].BoundBox.ZMin>lid.BoundBox.ZMax
checks['lid_flat_3mm_envelope']=abs(lid.BoundBox.YMin-top)<1e-5 and abs(lid.BoundBox.YLength-3)<1e-5
expected=(84*142-(4-math.pi)*3**2)*3
checks['lid_solid_panel_without_openings']=abs(lid.Volume-expected)<.001
checks['lid_inset_84mm_width']=abs(lid.BoundBox.XLength-84)<1e-5
profile=Part.makeFace(lid.slice(V(0,1,0),top+1.5),'Part::FaceMakerBullseye');profile.translate(V(0,-1.49,0));projection=profile.extrude(V(0,10,0))
checks['no_plastic_lips_above_lid_projection']=tray.common(projection).Volume<.001
for sign in(-1,1):
 ledge=Part.makeBox(3.5,.1,20,V(38.25 if sign>0 else -41.75,top-.1,-135))
 checks['side_seating_ledge_'+str(sign)]=abs(tray.common(ledge).Volume-ledge.Volume)<.001
x0,x1,z0,z1=P['lid_pocket_bounds_xz_mm'];L=lid.BoundBox.ZLength;W=lid.BoundBox.XLength
alpha=P['lid_CTE_assumption_per_K'];delta=P['lid_temperature_difference_screen_K'];err=P['lid_combined_print_error_allowance_mm']
thermal=dict(lid_length_mm=L,lid_width_mm=W,cold_length_clearance_mm=z1-z0-L,cold_width_clearance_mm=x1-x0-W,CTE_assumption_per_K=alpha,differential_temperature_K=delta,combined_print_error_allowance_mm=err,length_growth_mm=L*alpha*delta,width_growth_mm=W*alpha*delta)
thermal['remaining_length_clearance_mm']=z1-z0-L-L*alpha*delta-err
thermal['remaining_width_clearance_mm']=x1-x0-W-W*alpha*delta-err
thermal['height_constrained']=False
checks['heat_and_print_error_length_budget']=thermal['remaining_length_clearance_mm']>.3
checks['heat_and_print_error_width_budget']=thermal['remaining_width_clearance_mm']>.65
removal_hits=[];removal_tests=0;H=V(*P['rear_hinge_axis_mm']);service_releases=[-.2,0,.3]
def service_pose(s,n,angle):
 sh=s.copy()
 if meta[n].get('spring_moving'):sh.rotate(H,V(1,0,0),angle)
 if by[n].Role in('housing','adapter','follower','spring'):sh.Placement=nom.multiply(sh.Placement)
 return sh
path=[(0,i*.5)for i in range(11)]+[(i,5)for i in range(1,91)]
for angle in service_releases:
 posed={n:service_pose(sh,n,angle)for n,sh in neutral.items()}
 for shift,lift in path:
  sh=service_pose(lid.translated(V(shift,lift,0)),'ASA_Roof_bridge',angle)
  for n,other in posed.items():
   if n=='ASA_Roof_bridge'or by[n].Role in('axes','glazing','rejected'):continue
   if not overlap(sh,other):continue
   removal_tests+=1;vol=sh.common(other).Volume
   if vol>.025:removal_hits.append(dict(release_deg=angle,shift_x_mm=shift,lift_y_mm=lift,part=n,volume_mm3=vol))
checks['lid_303_pose_lift_out_path']=not removal_hits
b=lid.BoundBox;mx=A.Matrix();mx.A11=1+alpha*delta+err/W;mx.A22=1+alpha*delta;mx.A33=1+alpha*delta+err/L
mx.A24=top*(1-mx.A22);mx.A34=(b.ZMin+b.ZMax)/2*(1-mx.A33)
hot=lid.transformGeometry(mx);hot_hits=[]
for n,other in neutral.items():
 if n=='ASA_Roof_bridge'or by[n].Role in('axes','glazing','rejected'):continue
 if overlap(hot,other)and hot.common(other).Volume>.025:hot_hits.append(n)
checks['expanded_panel_no_installed_collision']=not hot_hits
service=dict(native_sha256=J['native_sha256'],passed=not removal_hits and not hot_hits and all(v for k,v in checks.items()if k.startswith(('heat_','no_plastic'))),thermal_budget=thermal,removal_positions=len(path),release_samples_deg=service_releases,removal_poses=len(path)*3,extraction_lift_mm=5,extraction_direction='+Y then +X',extraction_travel_mm=90,exact_pair_tests=removal_tests,collisions=removal_hits,expanded_panel_collisions=hot_hits,scope='Plain open-top pocket;CAD projection excludes retaining overhangs;303 lift/withdrawal poses. Filament/print warp and physical site access require trial fit.',physical_validation=False)
(R/'output/lid_service_checks.json').write_text(json.dumps(service,indent=2)+'\n')
for x in(-20.,20.):tail('Strap_bolt_'+str(x),'Strap_nut_'+str(x),(0,-1,0),1.0)
tail('Spring_bolt','Spring_anchor_nut',(0,-1,0),1.0)
for x in(-9,9):tail('ASA_hinge_screw_True_'+str(x),'ASA_hinge_nut_True_'+str(x),(0,0,1))
# Full pulley and inherited magnet swept envelopes.
env=[Part.makeCylinder(63,P['pulley_width'],V(0,0,-P['pulley_width']/2),V(0,0,1)),Part.makeCylinder(52.7,2,V(0,0,-14.01),V(0,0,1)).cut(Part.makeCylinder(48.7,2,V(0,0,-14.01),V(0,0,1)))]
sweep=[]
for n in J['custom_parts']:
 if n=='DRV5033_body_envelope':continue
 for i,s in enumerate(env):
  if overlap(neutral[n],s)and neutral[n].common(s).Volume>.025:sweep.append([n,i])
checks['pulley360_sweep_clear']=not sweep
report=dict(passed=all(checks.values()),checks=checks,check_count=len(checks),native_sha256=J['native_sha256'],changed_parts=sorted(changed),nominal_pair_tests=tests,collisions=hits,intended_thread_contacts=intended,tails=tails,sweep_collisions=sweep,physical_validation=False)
(R/'output/export_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('T16_VERIFY',report['passed'],'FAIL',[k for k,v in checks.items()if not v],flush=True);print('COLLISIONS',json.dumps(hits),flush=True)
assert report['passed']
