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
checks['sensor_adhesive_gap_02']=abs(neutral['ASA_Roof_bridge'].distToShape(neutral['DRV5033_body_envelope'])[0]-.2)<.001
checks['no_sensor_arm_or_pickup_hardware']=not any(n in by for n in ['Hall_carrier_ASA','Pickup_screw','ASA_pickup_screw'])
checks['sensor_centered_on_magnet_circle']=abs(neutral['DRV5033_body_envelope'].CenterOfMass.x)<.001 and abs(neutral['DRV5033_body_envelope'].CenterOfMass.y+50.7)<.001
checks['no_capsules']=not any(n.startswith('Magnet_capsule')for n in by)
tails=[]
def tail(s,n,axis,min_tail=1.4):
 u=V(*axis);extent=lambda sh:max(v.Point.dot(u)for v in sh.Vertexes)
 t=extent(neutral[s])-extent(neutral[n]);tails.append(dict(screw=s,nut=n,tail_mm=t));checks['tail_'+s]=min_tail<=t<=5
for x in(-36.,36.):tail('Bridge_cap_screw_'+str(x),'Bridge_captive_nut_'+str(x),(0,-1,0))
checks['two_top_fasteners']=len([n for n in by if n.startswith('Bridge_cap_screw_')])==2 and not any(n.startswith('ASA_roof_screw_')for n in by)
checks['thin_lid_3mm']=P['box_roof_thickness_mm']==3
checks['lid_has_metal_load_bypass']=.13<P['bridge_cover_capture_gap_mm']<.15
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
