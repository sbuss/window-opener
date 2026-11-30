"""Read saved native/STEP/DXF files, check changed geometry and sampled motion."""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
from spring_geometry import spring_shape
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve,body_point,alignment_error
P=json.loads((R/'cad/parameters.json').read_text());report={'scope':'File integrity, actual changed-part interferences, sampled release/site motion. Not structural qualification or supplier acceptance.'}
def bp(theta):
 p=solve(P,theta);a=V(*p['A']);r=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-r.multVec(a),r)
pose,nom=bp(P['nominal_crank_angle_deg']);S=V(P['hinge_x'],P['hinge_y'],0);eng=P['engagement_angle_deg']
doc=A.openDocument(str(R/'cad/transom_value_rev_p.FCStd'));objects=[o for o in doc.Objects if 'Role' in o.PropertiesList];assert all(o.Shape.isValid() and o.Shape.Volume>0 for o in objects)
step=Part.read(str(R/'cad/transom_value_rev_p.step'));assert step.isValid()
obs=[o for o in objects if o.Role!='glazing'];ns=[(s.CenterOfMass,s.Volume) for o in obs for s in o.Shape.Solids];ss=[(s.CenterOfMass,s.Volume) for s in step.Solids];assert len(ns)==len(ss)
diffs=[]
for c,v in ns:
 j=min(range(len(ss)),key=lambda j:(c-ss[j][0]).Length+abs(v-ss[j][1])/max(1,v));e=ss.pop(j);diffs.append((c-e[0]).Length)
vol=sum(o.Shape.Volume for o in obs);assert abs(vol-step.Volume)/vol<1e-5 and max(diffs)<.01
report['export']={'native_shapes':len(objects),'native_valid':True,'step_valid':True,'step_solids':len(ns),'centroid_error_mm':max(diffs),'volume_relative_error':abs(vol-step.Volume)/vol}
Q=[]
for o in objects:
 if o.Role=='dynamic':continue
 s=o.Shape.copy()
 if o.Role in ('housing','follower','adapter','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 if o.SpringMoving:s.rotate(S,V(0,0,1),-eng)
 Q.append(dict(name=o.Label.replace(' ','_'),base=s,moving=o.SpringMoving,role=o.Role))
def local(q,r=0):
 if q['role']=='spring':
  z=int(q['name'].split('_')[-1]);off=P['spring_eye_plane_offsets_mm'][P['hinge_stations_z_mm'].index(z)]
  aa=V(*P['spring_fixed_xy_mm'],z+off);bb=V(*P['spring_moving_xy_mm'],z+off);bb=S+A.Rotation(V(0,0,1),r).multVec(bb-S)
  return spring_shape(tuple(aa),tuple(bb),True)
 s=q['base'].copy()
 if q['moving']:s.rotate(S,V(0,0,1),eng+r)
 return s
def overlap(a,b):
 if not a.BoundBox.intersect(b.BoundBox):return 0.
 s=a.common(b);return 0 if s.isNull() else s.Volume
changed=lambda q:q['name'].startswith(('Motor_clamp_','Custom_','Joint_','Base_M4_','Compact_','Hybrid_','Enclosure_','Hinge_M4_','Stock_pivot_mount_','Direct_','Internal_','Torsion_','Extension_'))
coll=[];checked=0
# Spring rods have real wire envelopes; test against rigid parts separately.
spring_checks=[]
from spring_geometry import spring_shape
for rel in (0,4,8):
 for station,off in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
  aa=V(*P['spring_fixed_xy_mm'],station+off);bb=V(*P['spring_moving_xy_mm'],station+off)
  bb=S+A.Rotation(V(0,0,1),rel).multVec(bb-S)
  sh=spring_shape(tuple(aa),tuple(bb),True)
  for b in [q for q in Q if q['role'] in ('follower','adapter','housing')]:
   ov=overlap(sh,local(b,rel))
   if ov>.05:spring_checks.append(dict(release=rel,a='Extension_spring_'+str(station),b=b['name'],volume_mm3=round(ov,4)))
report['spring_envelope_collisions']=spring_checks
print('Spring envelope collisions',spring_checks,flush=True)
for i,a in enumerate(Q):
 if a['role'] not in ('follower','adapter','housing'):continue
 for b in Q[i+1:]:
  if b['role'] not in ('follower','adapter','housing') or not(changed(a) or changed(b)):continue
  # Thread engagement in receiving stock mounts/nuts is intentional.
  pair=a['name']+' '+b['name']
  if 'Direct_mount_bolt' in pair and 'Direct_pipe_clamp' in pair:continue
  if 'Hybrid_stock_eye_' in pair and ('Hybrid_pipe_clamp_' in pair or 'Hybrid_eye_jam_' in pair):continue
  if 'Compact_spring_fixed_pin' in pair and 'Hybrid_stock_eye_-62' in pair:continue
  if ('Compact_spring_fixed_pin' in pair and 'Compact_fixed_anchor_nut' in pair) or ('Compact_spring_moving_pin' in pair and 'Compact_moving_anchor_nut' in pair):continue
  if ('Compact_hub_bolt' in pair and 'Compact_hyper_hub' in pair) or ('Compact_laminate_bolt' in pair and 'Compact_laminate_nut' in pair) or ('Compact_clamp_screw' in pair and 'Compact_clamp_nut' in pair):continue
  if ('Joint_M4_' in pair and 'Joint_nut_' in pair) or ('Base_M4_' in pair and ('Motor_clamp_' in pair or 'Bearing_post_' in pair)) or ('Hinge_M4_' in pair and 'Stock_pivot_mount_' in pair) or ('Moving_spring_M4_anchor' in pair and 'Moving_anchor_nut' in pair):continue
  if 'Extension_anchor_' in pair and '_screw' in pair and ('_clampnut' in pair or '_retainer' in pair):continue # intended thread engagement
  checked+=1;ov=overlap(local(a),local(b))
  if ov>.05:coll.append(dict(a=a['name'],b=b['name'],volume_mm3=round(ov,4)))
report['changed_pair_checks']=checked;report['changed_pair_collisions']=coll
print('Changed pairs',len(coll),flush=True)
for c in coll:print(c,flush=True)
release_coll=[]
for rel in range(9):
 for a in [q for q in Q if q['moving']]:
  for b in [q for q in Q if q['role'] in ('housing','adapter')]:
   if a['name']=='Stealth_tire' and b['name']=='Existing_pulley':continue # intended nominal tire compression
   ov=overlap(local(a,rel),b['base'])
   if ov>.05:release_coll.append(dict(release=rel,a=a['name'],b=b['name'],volume_mm3=round(ov,4)))
report['release_samples']=9;report['release_collisions']=release_coll
print('Release collisions',len(release_coll),flush=True)
for c in release_coll:print(c,flush=True)
def rod(a,b,r):
 a,b=V(*a),V(*b);u=b-a;return Part.makeCylinder(r,u.Length,a,u.normalize())
site=[q for q in Q if q['role'] in ('structure','roof','pivot','output')];sc=[]
for i in range(15):
 theta=-68+116*i/14;p,place=bp(theta);b,c=p['B'],p['C'];dyn=[('Crank'+str(x),rod((x,c[1],c[2]),(x,b[1],b[2]),8)) for x in (-16,16)]+[('Crank_pin',rod((-20,b[1],b[2]),(20,b[1],b[2]),5)),('Straight_screw',rod(body_point(P,p,(0,0,P['pulley_width']/2)),b,6.35))]
 for rel in (0,4,8):
  for a in [q for q in Q if changed(q) or q['moving']]:
   sh=local(a,rel);sh.Placement=place.multiply(sh.Placement)
   for name,s in [(q['name'],q['base']) for q in site]+dyn:
    ov=overlap(sh,s)
    if ov>.05:sc.append(dict(theta=theta,release=rel,a=a['name'],b=name,volume_mm3=round(ov,4)))
report['combined_site_poses']=45;report['site_collisions']=sc
report['axis_closure_max_mm']=max(alignment_error(P,solve(P,-68+116*i/1000)) for i in range(1001))
# Parse our DXF entities independently and rebuild closed flat faces.
manifest=json.loads((R/'cut-files/manifest.json').read_text());checks=[]
for m in manifest['parts']:
 lines=(R/'cut-files'/m['dxf']).read_text().splitlines();pairs=list(zip(map(int,lines[::2]),lines[1::2]));assert (9,'$INSUNITS') in pairs
 idx=pairs.index((9,'$INSUNITS'));assert pairs[idx+1]==(70,'4')
 ents=[];current=None
 for code,val in pairs:
  if code==0:
   if current:ents.append(current)
   current={'type':val,'vals':{}} if val in ('LINE','CIRCLE','ARC') else None
  elif current:current['vals'][code]=val
 edges=[];keys=[]
 for e in ents:
  v=e['vals'];x=float(v[10]);y=float(v[20]);assert v[8]=='0'
  if e['type']=='ARC':
   rad=float(v[40]);aa=math.radians(float(v[50]));bb=math.radians(float(v[51]));bb+=2*math.pi if bb<=aa else 0
   circle=Part.Circle(V(x,y,0),V(0,0,1),rad);edges.append(Part.ArcOfCircle(circle,aa,bb).toShape());keys.append(('A',round(x,6),round(y,6),round(rad,6),round(aa,6),round(bb,6)))
  elif e['type']=='CIRCLE':
   rad=float(v[40]);edges.append(Part.makeCircle(rad,V(x,y,0)));keys.append(('C',round(x,6),round(y,6),round(rad,6)))
  else:
   x2=float(v[11]);y2=float(v[21]);assert math.hypot(x-x2,y-y2)>1e-6;edges.append(Part.makeLine(V(x,y,0),V(x2,y2,0)));keys.append(('L',tuple(sorted([(round(x,6),round(y,6)),(round(x2,6),round(y2,6))]))))
 assert len(keys)==len(set(keys))
 wires=[Part.Wire(e) for e in Part.sortEdges(edges)];assert all(w.isClosed() for w in wires),m['id']
 face=Part.makeFace(wires,'Part::FaceMakerBullseye');assert face.isValid() and len(face.Faces)==1
 flat=Part.read(str(R/'cut-files'/m['step']));assert flat.isValid() and len(flat.Solids)==1
 assert abs(face.Area*m['thickness_mm']-flat.Volume)<1e-5
 assert abs(face.Area-m['area_mm2'])<1e-5
 checks.append(dict(id=m['id'],closed_contours=len(wires),duplicate_entities=0,dxf_units='mm',area_roundtrip_mm2=face.Area,step_valid=True))
report['cut_files']=checks
old=PR/'revisions/rev-i-load-path/cad/transom_load_rev_i.FCStd';report['old_model_sha256']=hashlib.sha256(old.read_bytes()).hexdigest();assert report['old_model_sha256']==json.loads((R/'output/build_report.json').read_text())['old_model_sha256']
report['sampled_clearance_pass']=not(coll or release_coll or sc or spring_checks)
report['manufacturing_release']=False;report['physical_validation']=False
(R/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

assert report['sampled_clearance_pass'], 'Unresolved CAD interference; see verification.json'
