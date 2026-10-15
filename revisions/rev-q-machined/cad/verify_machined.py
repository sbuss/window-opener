"""Read saved Q CAD: solids, machined files, changed interfaces and motion."""
import sys,json,math,hashlib,time
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
from spring_geometry import spring_shape
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point,alignment_error
P=json.loads((R/'cad/parameters.json').read_text());S=V(18,-54,0)
def bp(t):
 p=solve(P,t);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-rot.multVec(a),rot)
_,nom=bp(P['nominal_crank_angle_deg']);native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));Q=[]
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 assert o.Shape.isValid() and o.Shape.Volume>0,o.Label
 sh=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 Q.append(dict(name=o.Label.replace(' ','_'),role=o.Role,moving=o.SpringMoving,shape=sh,posed=o.Shape))
custom=lambda q:q['name'].startswith(('Clevis_anchor_','Rear_drop_','Front_capture_','Direct_pipe_','Existing_yoke_','Existing_worm_','Existing_cover_','Existing_swivel_','Machined_','Q_','Extension_anchor_-166_','Internal_','GM37','Motor_clamp','Flexible_','Stock_6mm','Stock_bearing','Pivot_end_shim','Bearing_post_24','Rear_inner','Front_inner','Integral_bearing','Access_hole','Cable_gland','Conduit_'))
def at(q,t=0):
 s=q['shape'].copy()
 if q['moving']:s.rotate(S,V(0,0,1),t)
 return s
def ov(a,b):
 if not a.BoundBox.intersect(b.BoundBox):return 0
 return a.common(b).Volume
def spring_overlap(a,b):
 # OCCT common(compound,solid) can miss overlapping torus/link constituents.
 # Sum nonnegative component intersections;duplicates are acceptable for collision detection.
 return sum(ov(sol,b) for sol in a.Solids)
# Positive collision witness:translate a hook crown into solid lip material.
witness=spring_shape((*P['spring_fixed_xy_mm'],-143.5),(*P['spring_moving_xy_mm'],-143.5),True)
witness.translate(V(0,-.8,0))
parent=next(q['shape'] for q in Q if q['name']=='Machined_rear_drop')
assert spring_overlap(witness,parent)>.1,'Hook-intersection regression failed'
report={'scope':'Nominal CAD/STEP consistency and sampled interference, not machining acceptance, FEA or physical qualification.'}
# Check only changed interfaces, retaining declared thread engagement.
coll=[];count=0;rigid=[q for q in Q if q['role'] in ('housing','adapter','follower')]
for i,a in enumerate(rigid):
 for b in rigid[i+1:]:
  if not(custom(a) or custom(b)):continue
  pair=a['name']+' '+b['name']
  if a['role']==b['role']=='housing':continue
  # Existing coaxial grip/thread engagements retained at the moved station.
  if a['name'].startswith('Internal_') and b['name'].startswith('Internal_'):continue
  if 'Motor_clamp' in pair and 'GM37_motor_envelope' in pair:continue
  if 'GM37_output_shaft' in pair and 'Flexible_' in pair:continue
  if 'Stock_6mm' in pair and any(x in pair for x in ('Flexible_','Bearing_post','Shaft_collar','HD_Nub','Integral_bearing','Stock_bearing')):continue
  if 'Q_clamp_bolt_' in pair and 'Direct_pipe_clamp_' in pair:continue
  if 'Q_drive_M4_' in pair and ('Motor_clamp_' in pair or 'Bearing_post_' in pair or 'Stock_bearing_' in pair):continue
  # M4 threaded bodies modeled at major diameter; intended contact, not interference.
  if 'Internal_pivot_pin_' in pair and any(n in pair for n in ('Machined_front_drop','Machined_rear_drop')):continue # modeled major-diameter M5 threaded engagement
  if 'Conduit_entry_fitting' in pair and 'Conduit_entry_seal' in pair:continue # intentional elastomer compression around nominal thread
  if 'Q_cover_M4_' in pair and 'Machined_body' in pair:continue
  if 'Front_capture_M4_' in pair and any(n in pair for n in ('Machined_front_drop','Machined_rear_drop')):continue
  count+=1;v=ov(a['shape'],b['shape'])
  if v>.05:coll.append(dict(a=a['name'],b=b['name'],volume_mm3=round(v,5)))
report.update(changed_pair_checks=count,nominal_collisions=coll)
print('Nominal',coll,flush=True)
release=[];spring=[];motor_clearance=[]
for t in range(-2,9):
 for a in [q for q in rigid if q['moving']]:
  for b in [q for q in rigid if not q['moving']]:
   if not(custom(a) or custom(b)):continue
   v=ov(at(a,t),b['shape'])
   if v>.05:release.append(dict(angle=t,a=a['name'],b=b['name'],volume_mm3=round(v,5)))
 for z,off in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
  aa=V(*P['spring_fixed_xy_mm'],z+off);bb=V(*P['spring_moving_xy_mm'],z+off);bb=S+A.Rotation(V(0,0,1),t).multVec(bb-S)
  for side_shift in (-.6,0,.6):
   sh=spring_shape(tuple(aa),tuple(bb),True,side_shift=side_shift)
   for q in rigid:
    if z==P['hinge_stations_z_mm'][0] and q['name']=='GM37_motor_envelope':motor_clearance.append(sh.distToShape(at(q,t))[0])
    v=spring_overlap(sh,at(q,t))
    if v>.05:spring.append(dict(angle=t,spring=z,side_shift_mm=side_shift,part=q['name'],volume_mm3=round(v,5)))
report['rear_spring_motor_clearance_mm']=min(motor_clearance)
report.update(spring_constituent_checks=True,shifted_eye_collision_regression=True,spring_plane_sensitivity_mm=.6,release_samples=11,release_collisions=release,spring_collisions=spring)
print('Release',release,flush=True);print('Spring',spring,flush=True)
# Site batches run independently against the exact same saved native SHA.
site=[];poses=[];sha=hashlib.sha256(native.read_bytes()).hexdigest()
for batch in range(3):
 path=R/'output'/f'site_batch_{batch}.json';deadline=time.monotonic()+1200
 while True:
  try:
   result=json.loads(path.read_text())
   if result['native_sha256']==sha:break
  except (FileNotFoundError,json.JSONDecodeError):pass
  assert time.monotonic()<deadline,'Site batch timed out; inspect worker log'
  time.sleep(2)
 assert result['native_sha256']==sha and result['batch']==batch
 site.extend(result['collisions']);poses.extend(result['poses'])
expected={(round(-68+116*i/8,8),rel) for i in range(9) for rel in (-2,0,4,8)}
assert len(poses)==36 and {(round(t,8),rel) for t,rel in poses}==expected
report.update(site_poses=36,site_collisions=site,axis_closure_mm=max(alignment_error(P,solve(P,-68+116*i/1000)) for i in range(1001)))
step=Part.read(str(R/'cad/transom_machined_rev_q.step'));ns=[s for q in Q if q['role']!='glazing' for s in q['posed'].Solids];ss=list(step.Solids);assert step.isValid() and len(ns)==len(ss)
# Cache mass properties once. Recomputing OCCT integrals inside an O(n^2)
# assignment loop made export verification needlessly slow.
nm=[(s.CenterOfMass,s.Volume) for s in ns];sm=[(s.CenterOfMass,s.Volume) for s in ss]
vol=sum(v for c,v in nm);maxerr=0;maxvol=0
for center,volume in nm:
 j=min(range(len(sm)),key=lambda j:(center-sm[j][0]).Length+abs(volume-sm[j][1])/max(1,volume))
 otherc,otherv=sm.pop(j);maxerr=max(maxerr,(center-otherc).Length);maxvol=max(maxvol,abs(volume-otherv)/max(1,volume))
step_volume=step.Volume
assert maxerr<.01 and maxvol<1e-5 and abs(step_volume-vol)/vol<1e-5
report['export']=dict(native_components=len(Q),step_solids=len(ns),centroid_error_mm=maxerr,maximum_individual_volume_relative_error=maxvol,volume_relative_error=abs(step_volume-vol)/vol)
checks=[]
for m in json.loads((R/'machining/manifest.json').read_text())['parts']:
 a=Part.read(str(R/'machining'/m['quote_step']));b=Part.read(str(R/'machining'/m['finished_reference']));assert a.isValid() and b.isValid() and len(a.Solids)==len(b.Solids)==1
 expected=0 # Q16 final clearance holes;no precision finishing pilots
 assert abs((a.Volume-b.Volume)-expected)<.002,(m['id'],a.Volume-b.Volume,expected)
 checks.append(dict(id=m['id'],valid_single_solids=True,pilot_stock_volume_mm3=a.Volume-b.Volume,bounds_mm=[a.BoundBox.XLength,a.BoundBox.YLength,a.BoundBox.ZLength]))
report['machining_files']=checks
report['baseline_preserved']=hashlib.sha256((PR/'revisions/rev-p-value/cad/transom_value_rev_p.FCStd').read_bytes()).hexdigest()==json.loads((R/'output/build_report.json').read_text())['baseline_sha256'];assert report['baseline_preserved']
report.update(sampled_clearance_pass=not(coll or release or spring or site),manufacturing_release=False,physical_validation=False,native_sha256=hashlib.sha256(native.read_bytes()).hexdigest())
(R/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True)
assert report['sampled_clearance_pass'],'See interference report'
