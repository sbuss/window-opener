"""Check unpublished clamp asymmetry with broad envelopes and both gland tools against saved CAD."""
from pathlib import Path
import json,math,hashlib,sys
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());V=A.Vector
p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));q={};roles={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy();roles[o.Label.replace(' ','_')]=o.Role
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
out={'native_sha256':hashlib.sha256(native.read_bytes()).hexdigest(),'physical_validation':False}
glands=[]
for name,x in [('Cable_gland_threaded_entry',-12.5),('Cable_gland_sensor_entry',12.5)]:
 g=q[name];body=q['Machined_body'];tool=Part.makeCylinder(12,20,V(x,-104.5,-185.5)).cut(Part.makeCylinder(8.5,20,V(x,-104.5,-185.5)))
 other=q['Cable_gland_sensor_entry' if x<0 else 'Cable_gland_threaded_entry']
 assert body.common(g).Volume<.01 and body.common(tool).Volume<.01 and other.common(tool).Volume<.01
 gap=g.distToShape(q['GM37_motor_envelope'])[0];assert gap>5
 glands.append(dict(name=name,motor_gap_mm=gap,other_gland_tool_gap_mm=tool.distToShape(other)[0]))
out['glands']=glands
# No lateral axis offset is published. The fitted pipe radius is a guaranteed
# lower extent on both sides, giving a deliberately broad max extent B-r.
half=58.42-P['tube_od']/2
coll=[];checks=0;bands=[]
for z in P['clamp_centres_z_mm']:
 env=Part.makeBox(2*half,43.18,20,V(-half,-25.4,z-10))
 bands.append([z-10,z+10])
 # Mounting into a new casting/flange/pad is forbidden even at nominal pose.
 for n,s in q.items():
  if roles[n]!='housing' or n=='Operator_tube':continue
  if env.BoundBox.intersect(s.BoundBox):
   vol=env.common(s).Volume
   if vol>.05:coll.append(dict(clamp_z=z,part=n,overlap_mm3=vol))
 for angle in [-68+116*i/8 for i in range(9)]:
  pp=solve(P,angle);aa=V(*pp['A']);rr=A.Rotation(V(1,0,0),pp['housing_angle_deg']);pl=A.Placement(aa-rr.multVec(aa),rr)
  es=env.copy();es.Placement=pl.multiply(es.Placement)
  for n,s in q.items():
   if roles[n] not in ('structure','roof','pivot','output'):continue
   checks+=1
   if not es.BoundBox.intersect(s.BoundBox):continue
   vol=es.common(s).Volume
   if vol>.05:coll.append(dict(clamp_z=z,crank_deg=angle,part=n,overlap_mm3=vol))
assert not coll,coll
assert all(b[1]<-140 for b in bands)
out.update(clamp_half_width_bound_mm=half,clamp_envelope_scope='Broad B-r bound avoids assuming lateral centering. Not exact clamp geometry. Zmountingzone is photo-estimated and must be measured.',clamp_band_z_mm=bands,broad_site_pair_checks=checks,collisions=coll,nominal_envelope_checks_pass=True,measured_site_fit=False)
(R/'output/interface_envelopes.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
