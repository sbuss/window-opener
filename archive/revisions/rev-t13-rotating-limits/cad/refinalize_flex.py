"""Refresh only the service-loop solids/meshes after its deformation correction."""
from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
from flex import segment
R=Path(__file__).resolve().parents[1];p=json.loads((R/'cad/parameters.json').read_text());report=json.loads((R/'output/build_report.json').read_text());native=R/'cad/transom_endpoint_t13.FCStd'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(native)==report['native_sha256'],'Preserve GUI edits first'
doc=A.openDocument(str(native))
for o in list(doc.Objects):
 if hasattr(o,'Role')and o.Role=='limit_flex':doc.removeObject(o.Name)
data=json.loads((R/'output/model_data.json').read_text());data['parameters']=p
for o in doc.Objects:
 if o.Name=='Existing_swing_arm_left':o.DesignNote='Existing crank cheek; photo-derived blade profile and measured37mm axial gap. Switch actuation is by the fixed roof.'
for m in data['parts']:
 if m['name']=='Existing_swing_arm_left':m['note']='Existing crank cheek; photo-derived blade profile and measured37mm axial gap. Switch actuation is by the fixed roof.'
data['parts']=[m for m in data['parts']if m['group']!='limit_flex']
for i in range(len(p['limit_service_loop_points'])-1):
 n='LIMIT_service_loop_'+str(i);o=doc.addObject('PartDesign::Feature',n);o.Label=n.replace('_',' ');o.Shape=segment(i,p['nominal_crank_angle_deg'],p)
 for k,v in [('Role','limit_flex'),('CatalogSKU','Included switch leads'),('DesignNote','Constant-diameter four-lead service-loop envelope; fit actual smooth slack bends.')]:o.addProperty('App::PropertyString',k);setattr(o,k,v)
 o.addProperty('App::PropertyBool','BarMoving');o.BarMoving=False
 mesh=MeshPart.meshFromShape(Shape=segment(i,0,p),LinearDeflection=.18,AngularDeflection=.15,Relative=False);vs,fs=mesh.Topology
 data['parts'].append(dict(name=n,group='limit_flex',color=[.18,.20,.20],opacity=1,note=o.DesignNote,sku=o.CatalogSKU,spring_moving=False,arm_moving=False,flex_index=i,vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs]))
doc.recompute();doc.save();Part.export([o for o in doc.Objects if hasattr(o,'Role')and o.Role not in('glazing','axes')],str(R/'cad/transom_endpoint_t13.step'))
(R/'output/model_data.json').write_text(json.dumps(data,separators=(',',':')))
report['native_sha256']=sha(native);(R/'output/build_report.json').write_text(json.dumps(report,indent=2)+'\n');print('Wire solids/STEP updated; native',report['native_sha256'])
