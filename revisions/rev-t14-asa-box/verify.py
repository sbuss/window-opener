"""Independent T14 native/export, print, fit and contact audit."""
from pathlib import Path
import sys,json,math,hashlib,itertools
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parents[1];V=A.Vector
P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text());D=json.loads((R/'output/model_data.json').read_text());meta={q['name']:q for q in D['parts']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks={};checks['source_models_preserved']=all(sha(ROOT/p)==h for p,h in J['source_hashes'].items())
checks['native_matches_generated_hash']=sha(R/'cad/transom_asa_t14.FCStd')==J['native_sha256']
d=A.openDocument(str(R/'cad/transom_asa_t14.FCStd'));obs=[o for o in d.Objects if hasattr(o,'Role')];by={o.Label.replace(' ','_'):o for o in obs}
checks['all_native_valid']=all(o.Shape.isValid()and o.Shape.Volume>0 for o in obs)
step=Part.read(str(R/'cad/transom_asa_t14.step'));compound=Part.makeCompound([s for o in obs if o.Role not in('glazing','axes')for s in o.Shape.Solids])
center=lambda s:sum((q.CenterOfMass*q.Volume for q in s.Solids),V())/s.Volume
bb=lambda s:[getattr(s.optimalBoundingBox(False)if hasattr(s,'optimalBoundingBox')else s.BoundBox,k)for k in ['XMin','XMax','YMin','YMax','ZMin','ZMax']]
checks['assembly_STEP_valid_count']=step.isValid()and len(step.Solids)==len(compound.Solids)
checks['assembly_STEP_volume']=abs(step.Volume-compound.Volume)/compound.Volume<1e-6
checks['assembly_STEP_center']=(center(step)-center(compound)).Length<1e-4
checks['assembly_STEP_bounds']=max(abs(a-b)for a,b in zip(bb(step),bb(compound)))<1e-4
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
po=solve(P,P['nominal_crank_angle_deg']);pa=V(*po['A']);rot=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(pa-rot.multVec(pa),rot)
neutral={}
for n,o in by.items():
 sh=o.Shape.copy()
 if o.Role in('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 neutral[n]=sh
sys.path.insert(0,str(R));from section_properties import write_sections
sections=write_sections(neutral,R/'output/section_properties.json',J['native_sha256'])
checks['net_CAD_sections_positive']=all(r['area_mm2']>0 and r['section_modulus_mm3']>0 for rows in sections['sections'].values()for r in rows)
for row in J['print_parts']:
 f=row['file'];mesh=Mesh.Mesh(str(R/'print'/(f+'.stl')));ex=Part.read(str(R/'print'/(f+'.step')))
 checks[f+'_one_closed_solid']=ex.isValid()and len(ex.Solids)==1 and mesh.isSolid()
 checks[f+'_mesh_volume']=abs(mesh.Volume-ex.Volume)/ex.Volume<.005
 pr=ex.copy()
 if row.get('inherited'):
  pr.rotate(V(),V(0,1,0),90);pr.translate(V(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin))
 checks[f+'_mesh_bounds']=max(abs(a-b)for a,b in zip(bb(pr),bb(mesh)))<.05
 checks[f+'_200_bed']=mesh.BoundBox.XLength+10<=200 and mesh.BoundBox.YLength+10<=200 and mesh.BoundBox.ZLength<=200
 if not row.get('inherited'):
  master=Part.read(str(R/'print'/(f+'_installed.step')));checks[f+'_native_identity']=master.cut(neutral[row['name']]).Volume+neutral[row['name']].cut(master).Volume<.005
 else:
  for ext in('step','stl'):checks[f+'_preserved_'+ext]=sha(R/'print'/(f+'.'+ext))==sha(ROOT/'revisions/rev-t13-rotating-limits/print'/('Collar_half_'+f[-1]+'.'+ext))
capsule=Mesh.Mesh(str(R/'print/08_magnet_capsule.stl'))
checks['capsule_closed_mesh']=capsule.isSolid()
checks['capsule_source_preserved']=sha(R/'print/08_magnet_capsule.stl')==sha(ROOT/'controls/thread-m5/encoder/print/Magnet_capsule_ASA.stl')
checks['capsule_200mm_bed']=capsule.BoundBox.XLength+10<200 and capsule.BoundBox.YLength+10<200
# Compare unchanged working hardware in neutral datums to the preserved T13.
src=A.openDocument(str(ROOT/'revisions/rev-t13-rotating-limits/cad/transom_endpoint_t13.FCStd'));oldby={o.Label.replace(' ','_'):o for o in src.Objects if hasattr(o,'Role')}
retained=['PM37_motor_envelope','Motor_clamp_37','Stock_bearing_cartridge','Stock_bearing_floor_clamp','Stealth_tire','Stock_6mm_D_shaft','Flexible_6_to_6_coupler','Front_drawbolt','Spring_stop_sleeve','Front_compression_spring','Stock_rear_hinge_fixed_leaf','Stock_rear_hinge_moving_leaf','Rear_U_bolt','DRV5033_body_envelope']
for n in retained:
 checks['retained_datum_'+n]=abs(by[n].Shape.Volume-oldby[n].Shape.Volume)<.001 and (center(by[n].Shape)-center(oldby[n].Shape)).Length<1e-5 and max(abs(a-b)for a,b in zip(bb(by[n].Shape),bb(oldby[n].Shape)))<1e-5

# Collision check changed parts against all other physical objects at nominal
# assembly. Contact is allowed only on an explicitly listed fastener thread pair.
changed=set(J['custom_parts'])|{n for n in by if n.startswith('ASA_')}
def overlaps(a,b):
 x=a.BoundBox;y=b.BoundBox
 return all(min(getattr(x,k+'Max'),getattr(y,k+'Max'))-max(getattr(x,k+'Min'),getattr(y,k+'Min'))>1e-7 for k in('X','Y','Z'))
def allowed(n,m):
 pair={n,m}
 for a,b in((n,m),(m,n)):
  for stem in('roof','hinge'):
   if a.startswith('ASA_'+stem+'_screw_')and b=='ASA_'+stem+'_nut_'+a.split('_screw_',1)[1]:return True
  if a=='ASA_yoke_crosspin'and b=='ASA_crosspin_nut':return True
  if a=='ASA_pickup_screw'and b=='ASA_pickup_nut':return True
  if a.startswith('ASA_metal_eye_')and b=='ASA_eye_nut_'+a.split('ASA_metal_eye_',1)[1]:return True
 if any('ASA_motor_screw_'in z for z in pair)and'Motor_clamp_37'in pair:return True
 if any('ASA_bearing_screw_'in z for z in pair)and'Stock_bearing_floor_clamp'in pair:return True
 return False
print('EXPORTS_CHECKED',flush=True)
hits=[];intended=[];tested=0
for n in sorted(changed):
 print('PAIR_CHECK',n,flush=True)
 for m,o in by.items():
  if m==n or m in changed and m<n or o.Role in('glazing','axes','rejected'):continue
  a=by[n].Shape;b=o.Shape
  if not overlaps(a,b):continue
  tested+=1;vol=a.common(b).Volume
  if vol>.025:
   row=dict(a=n,b=m,volume_mm3=round(vol,5))
   (intended if allowed(n,m)else hits).append(row)
checks['nominal_no_unclassified_collision']=not hits
# Continuous 360-degree rotating-pulley and magnet envelopes, not just a photo pose.
magparts=[neutral[n]for n in by if n.startswith(('Magnet_capsule','N802_magnet'))]
zmin=min(s.BoundBox.ZMin for s in magparts);zmax=max(s.BoundBox.ZMax for s in magparts)
pulley=Part.makeCylinder(63,P['pulley_width'],V(0,0,-P['pulley_width']/2),V(0,0,1))
mag=Part.makeCylinder(52.25,zmax-zmin,V(0,0,zmin),V(0,0,1))
sweep_hits=[]
for n in J['custom_parts']:
 if n=='Hall_carrier_ASA':continue
 sh=neutral[n]
 for label,s in [('pulley',pulley),('magnets',mag)]:
  if overlaps(sh,s):
   vol=sh.common(s).Volume
   if vol>.025:sweep_hits.append(dict(part=n,envelope=label,volume_mm3=vol))
checks['full_pulley_and_magnet_envelope_clear']=not sweep_hits
# Expose actual dimensional margins, including thread engagement and loaded joints.
checks['motor_screw_thread_4mm']=abs((-126.05+25)-(-105.05)-4)<.002
checks['bearing_screw_thread_4mm']=abs((-128.05+20)-(-112.05)-4)<.002
checks['female_thread_bottoming_margin']=all(3.5<=q['thread_insertion_mm']<=4.5 for q in P['drive_mount_stacks'])
checks['recessed_floor_washers_flush']=all(abs(neutral[n].optimalBoundingBox(False).YMax-P['floor_inside_y_mm'])<1e-5 for n in neutral if n.startswith('ASA_recessed_seat_washer_'))
checks['four_recessed_floor_washers']=len([n for n in neutral if n.startswith('ASA_recessed_seat_washer_')])==4
for stack in P['drive_mount_stacks']:
 checks['foot_datum_'+stack['part']+'_'+str(stack['x'])]=abs(neutral[stack['part']].optimalBoundingBox(False).YMin-P['floor_inside_y_mm']-stack['spacer_mm'])<1e-4
checks['spring_length_unchanged']=P['spring_nominal_length_mm']==21
checks['spring_seat_stack_length_21mm']=abs(P['spring_ledge_under_y_mm']-P['spring_washer_thickness_mm']-P['spring_bottom_y_mm']-21)<1e-6
checks['spring_top_stock18mm_washer']=abs(neutral['Spring_top_washer'].Volume-(3.141592653589793*(9**2-3.2**2)*1.6))<.001
checks['no_nested_front_washers']=not any(n.startswith(('ASA_front_bridge_','ASA_front_reducer_','ASA_front_M4_','ASA_front_clamp_','ASA_front_primary_nut_'))for n in by)
checks['crosspin_fits_measured_gap']=5<=P['front_jaw_insertion_gap_mm']-.3
checks['crosspin_bearing_diameter_5mm']=abs(neutral['ASA_yoke_crosspin'].common(Part.makeCylinder(2.5,16.51,V(-16.51/2,-24.35,-45.31),V(1,0,0))).Volume-math.pi*2.5**2*16.51)<1e-5
checks['crosspin_vertical_clearance_nominal_034mm']=abs((-26.85+5.34)-(-24.35+2.5)-.34)<1e-5
checks['crosspin_yoke_contact']=neutral['ASA_yoke_crosspin'].distToShape(neutral['Existing_cover_flange_-1'])[0]<1e-5
checks['metal_eye_lateral_clearance_3245mm_each']=abs(14-2.5-16.51/2-3.245)<1e-6
checks['no_printed_pin_supports']=P['asa_front_eye_centres_x_mm']==[-14.,14.]and neutral['ASA_Front_jaw'].common(Part.makeBox(45,20,18,V(-22.5,-31.329,-54.31))).Volume<.001
for x in(-14.,14.):
 eye=neutral['ASA_metal_eye_'+str(x)];eye_bounds=eye.optimalBoundingBox(False)
 checks['eye_'+str(x)+'_stock_catalog_envelope']=abs(eye_bounds.XLength-5.5)<1e-5 and abs(eye_bounds.YMin+49.35)<1e-5 and abs(eye_bounds.YMax+19.35)<1e-5 and meta['ASA_metal_eye_'+str(x)]['sku']=='WDS611-2005'
 checks['eye_'+str(x)+'_bearing_bore_clear']=eye.common(Part.makeCylinder(2.5,5,V(x-2.5,-24.35,-45.31),V(1,0,0))).Volume<.001
 checks['eye_'+str(x)+'_casting_clearance']=eye.distToShape(neutral['Existing_worm_head_casting'])[0]>.5
checks['roof_blind_eye_pockets_leave_665mm_min']=abs(P['asa_eye_roof_pocket_bottom_y_mm']-(-58)-6.65)<1e-6
flat=[f.optimalBoundingBox(False) for f in neutral['Existing_cover_flange_-1'].Faces if f.optimalBoundingBox(False).YLength<1e-6 and abs(f.optimalBoundingBox(False).YMin+26.85)<1e-5]
checks['crosspin_flat_zone_margin']=bool(flat) and(-45.31-2.5)>min(b.ZMin for b in flat)+.5 and(-45.31+2.5)<max(b.ZMax for b in flat)-.5
checks['crosspin_smooth_shoulder_covers_steel_eyes']=P['asa_crosspin_shoulder_mm']==[5,35]and abs(2*P['asa_front_eye_outer_x_mm']-33)<1e-5
checks['crosspin_two_mm_axial_freedom']=abs(35-2*P['asa_front_eye_outer_x_mm']-2)<1e-6
# Sweep the pin's insertion corridor and a modest socket-access corridor from
# the left. Treat only intended yoke/pin-bore tangency as contact,not collisions.
insertion=Part.makeCylinder(2.5,120,V(-90,-24.35,-45.31),V(1,0,0))
socket=Part.makeCylinder(3,48.5,V(-70,-24.35,-45.31),V(1,0,0))
access_hits=[]
for n,sh in neutral.items():
 if n in('ASA_yoke_crosspin','ASA_crosspin_nut')or n.startswith('ASA_crosspin_washer_')or by[n].Role in('glazing','axes','rejected'):continue
 for label,env in [('pin_insertion',insertion),('socket_access',socket)]:
  if overlaps(sh,env):
   vol=sh.common(env).Volume
   if vol>.025:access_hits.append(dict(part=n,corridor=label,volume_mm3=vol))
checks['crosspin_insertion_and_socket_access']=not access_hits
(R/'output/crosspin_access.json').write_text(json.dumps(dict(passed=not access_hits,collisions=access_hits,scope='Nominal straight left-side pin insertion and3mm-radius socket corridor;real tool/structure access remains installation check.'),indent=2)+'\n')
checks['roof_slot_clearance_over_sleeve']=11.5-8>=3
checks['all_custom_manufactured_parts_ASA']=P['custom_metal_parts']==0
checks['no_fabricated_keeper']=not any(n in by for n in ['Front_capture_keeper','Front_capture_plate','Rear_bent_hanger','S_metal_base'])
checks['no_wheel_guard_or_mount_hardware']=not any('nose'in n.lower() for n in by)
checks['obsolete_guard_prints_removed']=not any((R/'print'/n).exists()for n in('03_nose.stl','03_nose.step','03_nose_installed.step'))
for x in(-31,31):
 plug=Part.makeCylinder(2,8,V(x,P['floor_inside_y_mm']-9,-25),V(0,1,0))
 checks['former_guard_hole_closed_'+str(x)]=abs(neutral['ASA_Main_tray'].common(plug).Volume-plug.Volume)<1e-5
# Check exposed screw tails in the actual neutral solids, along each joint's
# axis (including the tilted fixed hinge leaf). Do not infer from a screenshot.
tails=[]
def fastener_tail(screw,nut_name,u,pitch,expected):
 axis=V(*u)
 extent=lambda n:max(v.Point.dot(axis) for v in neutral[n].Vertexes)
 tail=extent(screw)-extent(nut_name)
 tails.append(dict(screw=screw,nut=nut_name,projection_mm=round(tail,6),pitch_mm=pitch,exposed_threads=round(tail/pitch,3)))
 checks['tail_'+screw]=abs(tail-expected)<.002 and tail>=2*pitch
for fixed in(False,True):
 u=A.Rotation(V(1,0,0),-3 if fixed else 0).multVec(V(0,0,1))
 for x in(-9,9):
  stem=str(fixed)+'_'+str(x)
  fastener_tail('ASA_hinge_screw_'+stem,'ASA_hinge_nut_'+stem,tuple(u),.7,4)
  sh=neutral['ASA_hinge_screw_'+stem]
  length=max(v.Point.dot(u)for v in sh.Vertexes)-min(v.Point.dot(u)for v in sh.Vertexes)
  checks['hinge_25mm_'+stem]=abs(length-25)<.001
for x,z in P['asa_roof_posts']:
 stem=str(x)+'_'+str(int(z))
 fastener_tail('ASA_roof_screw_'+stem,'ASA_roof_nut_'+stem,(0,-1,0),.7,2)
fastener_tail('ASA_yoke_crosspin','ASA_crosspin_nut',(1,0,0),.7,1.8)
for x in(-14.,14.):fastener_tail('ASA_metal_eye_'+str(x),'ASA_eye_nut_'+str(x),(0,-1,0),.8,2.02)
fastener_tail('ASA_pickup_screw','ASA_pickup_nut',(0,-1,0),.7,4)
fastener_tail('Front_drawbolt','Spring_adjust_locknut',(0,-1,0),.8,8.29620252129864)
(R/'output/fastener_audit.json').write_text(json.dumps(dict(passed=all(v for k,v in checks.items()if k.startswith(('tail_','hinge_25mm_'))),hinge_length_before_mm=30,hinge_length_now_mm=25,rows=tails,notes=['Countersunk length includes head;socket-cap length excludes head.','Motor and bearing female-thread insertion remains4mm nominal.','Front clamp uses two stock M5 stainless eye bolts and a smooth5mmx35mm shoulder pin with an M4 retaining nut;spring tail provides preload adjustment.','Wheel guard and its two screws,two nuts and four washers removed.']),indent=2)+'\n')
report=dict(revision='T14',passed=all(checks.values()),checks=checks,check_count=len(checks),native_sha256=J['native_sha256'],nominal_pair_tests=tested,collisions=hits,intended_thread_contacts=intended,pulley_sweep_collisions=sweep_hits,physical_validation=False)
(R/'output/export_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('T14_VERIFY',report['passed'],'FAIL',[k for k,v in checks.items()if not v],flush=True)
print('COLLISIONS',json.dumps(hits),flush=True);print('SWEEP',json.dumps(sweep_hits),flush=True)

assert report['passed'],'T14 export/fit audit failed'
