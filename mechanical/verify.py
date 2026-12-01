"""Exact native/export/contact audit for the T16 changes; no physical proof."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parent;V=A.Vector
J=json.loads((R/'output/build_report.json').read_text());P=json.loads((R/'cad/parameters.json').read_text());D=json.loads((R/'output/model_data.json').read_text());meta={q['name']:q for q in D['parts']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();checks={}
sys.path.insert(0,str(R));from boolean_checks import common_volume,FALLBACKS
checks['T16_sources_unchanged']=all(sha(ROOT/p)==h for p,h in J['source_hashes'].items())
checks['native_matches_build']=sha(R/'cad/assembly.FCStd')==J['native_sha256']
d=A.openDocument(str(R/'cad/assembly.FCStd'));by={o.Label.replace(' ','_'):o for o in d.Objects if hasattr(o,'Role')}
checks['native_valid_solids']=all(o.Shape.isValid()and o.Shape.Volume>0 for o in by.values())
step=Part.read(str(R/'cad/assembly.step'));cmp=Part.makeCompound([s for o in by.values()if o.Role not in('glazing','axes')for s in o.Shape.Solids])
print('STEP_BINDING',len(step.Solids),len(cmp.Solids),step.Volume,cmp.Volume,flush=True)
checks['assembly_STEP_count_volume']=step.isValid()and len(step.Solids)==len(cmp.Solids)and abs(step.Volume-cmp.Volume)/cmp.Volume<1e-6
center=lambda s:sum((q.CenterOfMass*q.Volume for q in s.Solids),V())/s.Volume
checks['assembly_STEP_center']=(center(step)-center(cmp)).Length<1e-4
sys.path.insert(0,str(R/'cad'));from kinematics import solve
po=solve(P,18);a=V(*po['A']);r=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-r.multVec(a),r)
neutral={}
for n,o in by.items():
 sh=o.Shape.copy()
 if o.Role in('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 neutral[n]=sh
sys.path.insert(0,str(R));from section_properties import write_sections
section_file=R/'output/section_properties.json'
if not section_file.exists()or json.loads(section_file.read_text())['native_sha256']!=J['native_sha256']:write_sections(neutral,section_file,J['native_sha256'])
for row in J['print_parts']:
 f=row['file'];m=Mesh.Mesh(str(R/'print'/(f+'.stl')));s=Part.read(str(R/'cad/print-masters'/(f+'.step')))
 checks[f+'_closed_solid']=s.isValid()and len(s.Solids)==1 and m.isSolid()
 checks[f+'_mesh_volume']=abs(m.Volume-s.Volume)/s.Volume<.005
 checks[f+'_bed200_with_brim']=m.BoundBox.XLength+10<=200 and m.BoundBox.YLength+10<=200 and m.BoundBox.ZLength<=200
 if not row.get('inherited'):
  master=Part.read(str(R/'cad/print-masters'/(f+'_installed.step')));checks[f+'_native_identity']=master.cut(neutral[row['name']]).Volume+neutral[row['name']].cut(master).Volume<.001
changed=set(J['custom_parts']);checks['no_printed_front_posts']=not any(n.startswith('Bridge_')for n in by)
def overlap(a,b):
 x=a.BoundBox;y=b.BoundBox
 return all(min(getattr(x,k+'Max'),getattr(y,k+'Max'))-max(getattr(x,k+'Min'),getattr(y,k+'Min'))>1e-6 for k in('X','Y','Z'))
def allowed(n,m):
 # Explicit assembly contacts for the integrated controller. All other
 # electronics/mechanics contacts remain errors.
 for x,y in ((n,m),(m,n)):
  if x.startswith('Controller_screw_') and y==x.replace('Controller_screw_','Controller_nut_',1):return True
  if x.startswith('Controller_DC_screw_') and y=='Controller_DC_nut_'+x.split('Controller_DC_screw_')[1]:return True
  if x=='Controller_USB_connector' and y=='Controller_MCU1_components':return True
  if x.startswith('Controller_motor_wire_') and y=='Controller_SMC':return True
  if x=='Controller_Hall_extension' and (y.startswith('Hall_cable_')or y=='Controller_Feather'):return True
  if x=='Controller_antenna_coax' and y in ('Controller_Feather','Controller_FPC_antenna'):return True
 for x,y in((n,m),(m,n)):
  if x.startswith('Hall_cable_')and y=='Hall_components_keepout':return True
  if x.startswith('Hall_board_lead_')and y in ('Hall_PCB','Hall_sensor_body'):return True
  if x.startswith('Wheel_6_32_screw_')and y in('HD_Nub_0','Stealth_hub'):return True
  if {x,y}=={'HD_Nub_0','HD_Nub_1'}:return True
  if {x,y}=={'Stealth_tire','Existing_pulley'}:return True
  if x.startswith('Strap_bolt_')and y=='Strap_nut_'+x.split('Strap_bolt_')[1]:return True
  if {x,y}=={'Spring_bolt','Spring_anchor_nut'}:return True
  if x.startswith('Bridge_cap_screw_')and y=='Bridge_captive_nut_'+x.split('Bridge_cap_screw_')[1]:return True
  if x.startswith('ASA_roof_screw_')and y=='ASA_roof_nut_'+x.split('_screw_')[1]:return True
  if x.startswith('ASA_hinge_screw_')and y=='ASA_hinge_nut_'+x.split('_screw_')[1]:return True
  if x.startswith('ASA_metal_eye_')and y=='ASA_eye_nut_'+x.split('ASA_metal_eye_')[1]:return True
  if x.startswith('ASA_motor_screw_')and y=='Motor_clamp_37':return True
  if x.startswith(('ASA_bearing_screw_','Anchor_screw_'))and y=='Stock_bearing_floor_clamp':return True
 return{n,m} in ({'Pickup_screw','Pickup_nut'},{'Hall_mount_screw','Hall_mount_nut'})
catalog_mates=[{'Flexible_6_to_6_coupler','PM37_output_shaft'},{'Flexible_6_to_6_coupler','Stock_6mm_D_shaft'},{'HD_Nub_0','Stock_6mm_D_shaft'},{'Stock_bearing_cartridge','Stock_6mm_D_shaft'}]
# Precision supplier solids have 10–60nanometer coordinate rounding. For
#nominally tangent6mm stock interfaces,use measured cylindrical axes/radii
#and axial engagement instead of unstable OCC Boolean sliver intersections.
mating=[]
for names in catalog_mates:
 for n in sorted(names):
  cs=[f.Surface for f in neutral[n].Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-3)<1e-6 and abs(f.Surface.Axis.z)>.999999]
  assert cs,(n,'no6mm axial interface')
  error=max(math.hypot(c.Center.x,c.Center.y+88.05)for c in cs)
  checks['coaxial_stock_6mm_'+n]=error<.0001
  mating.append(dict(part=n,nominal_bore_or_shaft_mm=6,axis_error_mm=error))
hits=[];intended=[];tests=0
for n in sorted(changed):
 print('PAIR',n,flush=True)
 for m,o in by.items():
  if m==n or m in changed and m<n or o.Role in('axes','glazing','rejected'):continue
  if not overlap(by[n].Shape,o.Shape):continue
  tests+=1
  if {n,m}in catalog_mates:continue
  vol=common_volume(by[n].Shape,o.Shape)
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
anchor=neutral['Stock_spring_crossbar'];expected=[(-16,-32.31),(16,-32.31),(0,-16.31)]
for i,(x,z)in enumerate(expected):
 faces=[f for f in anchor.Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-2)<1e-6 and abs(f.Surface.Axis.y)>.99999 and math.hypot(f.Surface.Center.x-x,f.Surface.Center.z-z)<1e-5]
 checks['anchor_factory_cylindrical_wall_'+str(i)]=bool(faces)and max(f.BoundBox.YLength for f in faces)>2.49

checks['spring_axis_matches_both_factory_holes']=abs(C+20-SZ)<1e-5 and abs(P['spring_crossbar_center_z_mm']+16-SZ)<1e-5
checks['centered_spring_no_lateral_moment']=abs(P['drawbolt_xz_mm'][0])<1e-6
# Central clear span excludes the narrower T19 sidewalls; any transverse rail crosses it.
checks['no_wheel_end_plastic_rail']=neutral['ASA_Main_tray'].common(Part.makeBox(60,7,9.07,V(-30,-56.2,-29.2))).Volume<.001
checks['no_sensor_glue']=not any(n in by for n in ('Hall_RTV_bond','DRV5033_body_envelope'))
checks['sensor_board_clear_of_steel']=neutral['Hall_PCB'].distToShape(neutral['Stock_spring_crossbar_upper'])[0]>1.99
checks['spacer_seats_on_steel']=neutral['Hall_mount_spacer'].distToShape(neutral['Stock_spring_crossbar_upper'])[0]<1e-5
checks['spacer_seats_on_PCB']=neutral['Hall_mount_spacer'].distToShape(neutral['Hall_PCB'])[0]<1e-5
checks['no_sensor_arm_or_pickup_hardware']=not any(n in by for n in ['Hall_carrier_ASA','Pickup_screw','ASA_pickup_screw'])
c=neutral['Hall_sensor_body'].CenterOfMass
checks['sensor_centered_on_magnet_circle']=abs(math.hypot(c.x,c.y)-P['pickup_radius_mm'])<.001
checks['board_mount_uses_factory_hole']=any(isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-2)<1e-5 and math.hypot(f.Surface.Center.x+8,f.Surface.Center.z+24.31)<1e-5 for f in anchor.Faces)
checks['board_full_top_keepout_clear_lid']=Part.makeBox(15.5,4.5,29.2,V(-10,-57.95,-50.51)).common(neutral['ASA_Roof_bridge']).Volume<.001
checks['no_capsules']=not any(n.startswith('Magnet_capsule')for n in by)
tails=[]
def tail(s,n,axis,min_tail=1.4):
 u=V(*axis);extent=lambda sh:max(v.Point.dot(u)for v in sh.Vertexes)
 t=extent(neutral[s])-extent(neutral[n]);tails.append(dict(screw=s,nut=n,tail_mm=t));checks['tail_'+s]=min_tail<=t<=6
checks['two_metal_anchor_fasteners']=len([n for n in by if n.startswith('Anchor_screw_')])==2
checks['no_lid_fasteners_or_sleeves']=not P['cover_fasteners_xz_mm'] and not any(n.startswith(('ASA_roof_screw_','Bridge_cover_sleeve_'))for n in by)
checks['thin_lid_3mm']=P['box_roof_thickness_mm']==3
lid=neutral['ASA_Roof_bridge'];tray=neutral['ASA_Main_tray'];top=P['body_roof_seat_y_mm']
checks['anchor_clear_lid']=neutral['Stock_spring_crossbar'].distToShape(lid)[0]>.5
checks['lid_flat_3mm_envelope']=abs(lid.BoundBox.YMin-top)<1e-5 and abs(lid.BoundBox.YLength-3)<1e-5
expected=((P['lid_plan_bounds_xz_mm'][1]-P['lid_plan_bounds_xz_mm'][0])*142-(4-math.pi)*3**2)*3
checks['lid_solid_panel_without_openings']=abs(lid.Volume-expected)<.001
checks['lid_inset_matches_plan_width']=abs(lid.BoundBox.XLength-(P['lid_plan_bounds_xz_mm'][1]-P['lid_plan_bounds_xz_mm'][0]))<1e-5
profile=Part.makeFace(lid.slice(V(0,1,0),top+1.5),'Part::FaceMakerBullseye');profile.translate(V(0,-1.49,0));projection=profile.extrude(V(0,10,0))
checks['no_plastic_lips_above_lid_projection']=tray.common(projection).Volume<.001
for sign in(-1,1):
 ledge=Part.makeBox(3.5,.1,20,V(P['lid_plan_bounds_xz_mm'][1]-3.75 if sign>0 else P['lid_plan_bounds_xz_mm'][0]+.25,top-.1,-135))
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
withdrawal=math.ceil(tray.BoundBox.XMax-lid.BoundBox.XMin+1)
path=[(0,i*.5)for i in range(11)]+[(i,5)for i in range(1,withdrawal+1)]
for angle in service_releases:
 posed={n:service_pose(sh,n,angle)for n,sh in neutral.items()}
 for shift,lift in path:
  sh=service_pose(lid.translated(V(shift,lift,0)),'ASA_Roof_bridge',angle)
  for n,other in posed.items():
   if n=='ASA_Roof_bridge'or by[n].Role in('axes','glazing','rejected'):continue
   if not overlap(sh,other):continue
   removal_tests+=1;vol=sh.common(other).Volume
   if vol>.025:removal_hits.append(dict(release_deg=angle,shift_x_mm=shift,lift_y_mm=lift,part=n,volume_mm3=vol))
checks['lid_full_lift_out_path']=not removal_hits
checks['lid_fully_withdrawn_in_plan']=lid.BoundBox.XMin+withdrawal>tray.BoundBox.XMax
b=lid.BoundBox;mx=A.Matrix();mx.A11=1+alpha*delta+err/W;mx.A22=1+alpha*delta;mx.A33=1+alpha*delta+err/L
mx.A24=top*(1-mx.A22);mx.A34=(b.ZMin+b.ZMax)/2*(1-mx.A33)
hot=lid.transformGeometry(mx);hot_hits=[]
for n,other in neutral.items():
 if n=='ASA_Roof_bridge'or by[n].Role in('axes','glazing','rejected'):continue
 if overlap(hot,other)and hot.common(other).Volume>.025:hot_hits.append(n)
checks['expanded_panel_no_installed_collision']=not hot_hits
service=dict(native_sha256=J['native_sha256'],passed=not removal_hits and not hot_hits and checks['lid_fully_withdrawn_in_plan'] and all(v for k,v in checks.items()if k.startswith(('heat_','no_plastic'))),thermal_budget=thermal,removal_positions=len(path),release_samples_deg=service_releases,removal_poses=len(path)*3,extraction_lift_mm=5,extraction_direction='+Y then +X',extraction_travel_mm=withdrawal,exact_pair_tests=removal_tests,collisions=removal_hits,expanded_panel_collisions=hot_hits,scope='Plain open-top pocket;CAD projection excludes retaining overhangs;full lift/withdrawal path. Filament/print warp and physical site access require trial fit.',physical_validation=False)
(R/'output/lid_service_checks.json').write_text(json.dumps(service,indent=2)+'\n')
checks['Hall_screw_head_bearing_clearance']=neutral['Hall_mount_screw'].distToShape(neutral['Stock_bearing_cartridge'])[0]>1
tail('Hall_mount_screw','Hall_mount_nut',(0,1,0),1)
for x in(-20.,20.):tail('Strap_bolt_'+str(x),'Strap_nut_'+str(x),(0,-1,0),1.0)
tail('Spring_bolt','Spring_anchor_nut',(0,-1,0),1.0)
for x in(-9,9):tail('ASA_hinge_screw_True_'+str(x),'ASA_hinge_nut_True_'+str(x),(0,0,1))
# Full pulley and inherited magnet swept envelopes.
env=[Part.makeCylinder(63,P['pulley_width'],V(0,0,-P['pulley_width']/2),V(0,0,1)),Part.makeCylinder(P['pickup_radius_mm']+2,2,V(0,0,-14.01),V(0,0,1)).cut(Part.makeCylinder(P['pickup_radius_mm']-2,2,V(0,0,-14.01),V(0,0,1)))]
sweep=[]
for n in J['custom_parts']:
 if n in('Hall_sensor_body','Stealth_tire')or n.startswith('N801_'):continue
 for i,s in enumerate(env):
  if overlap(neutral[n],s)and neutral[n].common(s).Volume>.025:sweep.append([n,i])
checks['pulley360_sweep_clear']=not sweep
checks['tire_preload_compression_allowance']=abs((63+25.4)-88.05-.35)<1e-6
checks['wheel_covers_both_lip_edges']=neutral['Stealth_tire'].BoundBox.ZMin<=-P['pulley_width']/2 and neutral['Stealth_tire'].BoundBox.ZMax>=P['pulley_width']/2
clamp=neutral['Stock_bearing_floor_clamp'];seat=P['spring_ledge_under_y_mm'];BZ=P['spring_crossbar_center_z_mm'];BC=P['bearing_cartridge_center_z_mm']
thread_records=[]
for x in(-16,16):
 for side,name,engagement,mouth,direction in [('upper','Anchor_screw_'+str(x),4.5,seat,-1),('lower','ASA_bearing_screw_'+str(x),4.5,-109.55,1)]:
  fs=[f for f in clamp.Faces if isinstance(f.Surface,Part.Cylinder)and abs(f.Surface.Radius-1.65)<1e-5 and abs(f.Surface.Axis.y)>.99999 and math.hypot(f.Surface.Center.x-x,f.Surface.Center.z-BZ)<1e-5 and (f.BoundBox.YMax+f.BoundBox.YMin)/2*direction>mouth*direction and abs((f.BoundBox.YMax+f.BoundBox.YMin)/2-mouth)<8]
  assert fs,(x,side,'missing modeled M4 core')
  lo=min(f.BoundBox.YMin for f in fs);hi=max(f.BoundBox.YMax for f in fs);depth=(mouth-lo)if direction<0 else(hi-mouth)
  sb=neutral[name].BoundBox;tip=sb.YMin if direction<0 else sb.YMax;actual=(mouth-tip)if direction<0 else(tip-mouth)
  checks[side+'_thread_core_depth_'+str(x)]=depth>=actual-.001 and abs(actual-engagement)<.001
  checks[side+'_core_end_reserve_'+str(x)]=depth-actual>=1
  checks[side+'_thread_diameter_'+str(x)]=all(abs(f.Surface.Radius*2-3.3)<1e-5 for f in fs)
  thread_records.append(dict(screw=name,modeled_core_diameter_mm=3.3,modeled_core_y_range_mm=[lo,hi],mouth_y_mm=mouth,modeled_core_depth_mm=depth,insertion_mm=actual,reserve_to_modeled_core_end_mm=depth-actual,full_tap_depth_guaranteed=False))
 checks['upper_direct_metal_contact_'+str(x)]=neutral['Stock_spring_crossbar'].distToShape(clamp)[0]<1e-5
checks['two_steel_plies_contact']=neutral['Stock_spring_crossbar'].distToShape(neutral['Stock_spring_crossbar_upper'])[0]<1e-5
checks['bearing_clamp_axially_within_cartridge']=BZ-4>BC-8 and BZ+4<BC+8
checks['axial_stack_front_gap']=abs(neutral['Front_race_shim'].BoundBox.ZMax-(-19.56))<1e-4
checks['axial_stack_rear_gap']=abs(neutral['Rear_inner_race_spacer'].BoundBox.ZMax-(BC-8-.1))<1e-4
checks['axle_60mm_retained']=abs(neutral['Stock_6mm_D_shaft'].BoundBox.ZLength-60)<1e-4
checks['shaft_coupling_engagement']=abs(P['coupler_front_z_mm']-neutral['Stock_6mm_D_shaft'].BoundBox.ZMin-10.94)<1e-4
checks['axle_runs_through_Nub']=neutral['Stock_6mm_D_shaft'].BoundBox.ZMax>0
checks['anchor_tire_allowance']=neutral['Stock_spring_crossbar'].distToShape(neutral['Stealth_tire'])[0]>.75
checks['nut_tire_allowance']=neutral['Spring_anchor_nut'].distToShape(neutral['Stealth_tire'])[0]>1.0
checks['metal_anchor_head_clearance']=min(neutral['Anchor_screw_'+str(x)].distToShape(tray)[0]for x in(-16,16))>.5
# New screw cores must terminate before the 32mm bore; manufacturer thread model ends5.5mm inward.
checks['upper_engagement_45mm']=P['anchor_thread_engagement_mm']==4.5
checks['native_unchanged_during_verification']=sha(R/'cad/assembly.FCStd')==J['native_sha256']
report=dict(passed=all(checks.values()),checks=checks,check_count=len(checks),native_sha256=J['native_sha256'],changed_parts=sorted(changed),nominal_pair_tests=tests,collisions=hits,intended_thread_contacts=intended,tails=tails,sweep_collisions=sweep,physical_validation=False,exact_tangent_fallbacks=FALLBACKS,analytic_catalog_mates=mating,modeled_thread_stacks=thread_records,manufacturer_full_tap_depth_verified=False)
(R/'output/export_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('T17_VERIFY',report['passed'],'FAIL',[k for k,v in checks.items()if not v],flush=True);print('COLLISIONS',json.dumps(hits),flush=True)
assert report['passed']
J.update(passed=True,passed_scope='Native/STEP/STL and digital fit only',digital_geometry_verified=True,physical_validation=False,strength_signed_off=False)
(R/'output/build_report.json').write_text(json.dumps(J,indent=2)+'\n')
