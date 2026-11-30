"""Refresh only manufacturing pilots from saved finished CAD; leave native assembly untouched."""
import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest();d=A.openDocument(str(native));shapes={o.Label.replace(' ','_'):o.Shape.copy() for o in d.Objects if 'Role' in o.PropertiesList}
manifest=json.loads((R/'machining/manifest.json').read_text())
for name,sku,stations in [('Machined_body','Q01_body',(-160,-48)),('Machined_fixed_bridge','Q03_bridge',(-166,-54))]:
 sh=shapes[name];sh.Placement=nom.inverse().multiply(sh.Placement)
 for z in stations:
  ring=Part.makeCylinder(4.02,3.175,V(18,-54,z)).cut(Part.makeCylinder(3.9,3.175,V(18,-54,z)))
  sh=sh.fuse(ring).removeSplitter()
 assert sh.isValid() and len(sh.Solids)==1,(sku,len(sh.Solids))
 path=R/'machining'/f'{sku}.step';sh.exportStep(str(path));check=Part.read(str(path))
 assert check.isValid() and len(check.Solids)==1,(sku,'STEP round trip',len(check.Solids))
 m=next(m for m in manifest['parts'] if m['id']==sku);m['volume_mm3']=sh.Volume;m['mass_g']=sh.Volume*.0027
 print(sku,'single-solid export',check.Volume,flush=True)
(R/'machining/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
br=json.loads((R/'output/build_report.json').read_text());br['custom_mass_g']=sum(m['mass_g'] for m in manifest['parts']);(R/'output/build_report.json').write_text(json.dumps(br,indent=2)+'\n')
assert hashlib.sha256(native.read_bytes()).hexdigest()==sha
