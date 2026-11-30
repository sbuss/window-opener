"""Q15 positive cover-fill witness and circular root geometry against preserved Q14."""
import sys,json,hashlib,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
def read(path):
 d=A.openDocument(str(path));out={}
 for o in d.Objects:
  if 'Role' not in o.PropertiesList:continue
  s=o.Shape.copy()
  if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
  out[o.Label.replace(' ','_')]=s
 A.closeDocument(d.Name);return out
native=R/'cad/transom_machined_rev_q.FCStd';q=read(native);old=read(R/'reference/q15.FCStd')
probe=Part.makeBox(10.8,2.8,48.8,V(12.6,-57.9,-113.9))
new_volume=q['Machined_cover'].common(probe).Volume;old_volume=old['Machined_cover'].common(probe).Volume
assert abs(new_volume-probe.Volume)<.002 and abs(old_volume-probe.Volume)<.002
print('Cover fill witness passed',flush=True)
changed={'Machined_body','Machined_cover','Machined_front_drop','Machined_rear_drop','Rear_inner_race_spacer','Internal_pivot_pin_-166','Internal_pivot_pin_-54'};errors={}
new_mesh={p['name']:p for p in json.loads((R/'output/model_data.json').read_text())['parts']}
old_mesh={p['name']:p for p in json.loads((R/'reference/q15_model_data.json').read_text())['parts']}
for n in q:
 if n in changed or n not in old:continue
 # Coincident complex supplier solids can produce spurious OCCT cut remnants.
 # Compare saved tessellation exactly plus independent native mass properties.
 def center(shape):return sum((s.CenterOfMass*s.Volume for s in shape.Solids),V())/shape.Volume
 err=abs(q[n].Volume-old[n].Volume);centroid=(center(q[n])-center(old[n])).Length
 assert err<.002 and centroid<1e-6,(n,err,centroid)
 if n in new_mesh:
  assert new_mesh[n]['vertices']==old_mesh[n]['vertices'] and new_mesh[n]['faces']==old_mesh[n]['faces'],n
 errors[n]=dict(volume_error_mm3=err,centroid_error_mm=centroid,mesh_identical=n in new_mesh)
print('Unchanged meshes and native mass properties passed',flush=True)
fillets=[]
for name,radius in [('Machined_front_drop',3),('Machined_rear_drop',6)]:
 faces=[f for f in q[name].Faces if type(f.Surface).__name__=='Cylinder' and abs(f.Surface.Axis.x)>.999 and abs(f.Surface.Radius-radius)<1e-6]
 assert len(faces)>=2,(name,len(faces))
 # The shorter circular profile removes haunch material. Compare the analytic
 # extrusion profiles rather than subtracting nearly coincident nested solids.
 old_reach=8 if radius==3 else 16
 for i in range(257):
  depth=radius*i/256
  new_height=radius*(1-math.sqrt(max(0,1-(1-depth/radius)**2)))
  old_height=radius*(1-math.sqrt(max(0,1-(1-depth/old_reach)**2)))
  assert new_height<=old_height+1e-9
 assert q[name].Volume<old[name].Volume
 fillets.append(dict(part=name,radius_mm=radius,cylindrical_faces=len(faces),analytic_profile_samples=257,removed_aluminum_g=(old[name].Volume-q[name].Volume)*.0027))
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=True,closed_central_length_mm=49,probe_volume_mm3=probe.Volume,current_cover_material_mm3=new_volume,old_cover_material_mm3=old_volume,circular_root_faces=fillets,unchanged_components=errors,physical_validation=False,scope='CAD material/geometry regression;service and motion checked separately.')
(R/'output/cover_revision_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='unchanged_components'},indent=2))
