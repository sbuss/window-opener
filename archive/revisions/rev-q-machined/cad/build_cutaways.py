"""Display-only sections: remove near wall skin, retain actual spring anchor tabs."""
import sys,json
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
def mesh(path):
 d=A.openDocument(str(path));body=next(o.Shape.copy() for o in d.Objects if o.Label=='Machined body');body.Placement=nom.inverse().multiply(body.Placement)
 F=P['roller_center_y_mm']-27
 section=body.cut(Part.makeBox(9,120,260,V(-42,F+1,-195)))
 m=MeshPart.meshFromShape(Shape=section,LinearDeflection=.4,AngularDeflection=.3,Relative=False);v,f=m.Topology
 result=dict(vertices=[[round(c,4) for c in p] for p in v],faces=[list(t) for t in f]);A.closeDocument(d.Name);return result
newmesh=mesh(R/'cad/transom_machined_rev_q.FCStd')
d=json.loads((R/'output/model_data.json').read_text());next(q for q in d['parts'] if q['name']=='Q_body_cutaway').update(newmesh)
(R/'output/model_data.json').write_text(json.dumps(d,separators=(',',':')))
(R/'reference/q1_cutaway.json').write_text(json.dumps(mesh(R/'reference/q1.FCStd'),separators=(',',':')))
print('Display sections refreshed; both native files unchanged.')
