"""CAD-only cropped Q14/Q15 rear junction views. No new physical cut surfaces."""
from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
for rev,native,datafile in [('q14',R/'reference/q14.FCStd',R/'reference/q14_model_data.json'),('q15',R/'cad/transom_machined_rev_q.FCStd',R/'output/model_data.json')]:
 D=json.loads(datafile.read_text());P=D['parameters'];pose=solve(P,18);a=V(*pose['A']);rot=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
 doc=A.openDocument(str(native));o=next(o for o in doc.Objects if o.Label.replace(' ','_')=='Machined_rear_drop');s=o.Shape.copy();s.Placement=nom.inverse().multiply(s.Placement)
 # Hide the separate spring tab and crop the lower web to expose this junction.
 crop=Part.makeBox(42,39,35,V(-8,-64,-169));s=s.common(crop);assert s.isValid()
 mesh=MeshPart.meshFromShape(Shape=s,LinearDeflection=.035,AngularDeflection=.12,Relative=False);vs,fs=mesh.Topology
 D['parts']=[dict(name='Rear_root_cropped_'+rev,group='adapter',spring_moving=False,color=[.67,.73,.75],opacity=1,vertices=[[v.x,v.y,v.z] for v in vs],faces=[list(f) for f in fs],note='Cropped inspection view of actual rear drop. Separate spring tab and lower web hidden;no physical section required.')]
 D['native_sha256']=hashlib.sha256(native.read_bytes()).hexdigest();(R/'output'/f'{rev}_root_detail_data.json').write_text(json.dumps(D,separators=(',',':')))
 A.closeDocument(doc.Name)
print('Saved Q14/Q15 CAD junction details')
