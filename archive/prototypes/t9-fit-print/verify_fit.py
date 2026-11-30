"""Read-only native, exact STEP, printer bounds and production preservation audit."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parents[1];j=json.loads((R/'verification.json').read_text());checks={}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for file,h in j['source_hashes'].items():checks['source_preserved_'+file]=sha(ROOT/file)==h
checks['native_guard']=sha(R/'cad/fit_mockup.FCStd')==j['native_sha256']
d=A.openDocument(str(R/'cad/fit_mockup.FCStd'));by={o.Name:o.Shape for o in d.Objects if hasattr(o,'Shape')}
def dims(s):return [s.BoundBox.XLength,s.BoundBox.YLength,s.BoundBox.ZLength]
def centroid(s):return sum((a.CenterOfMass*a.Volume for a in s.Solids),A.Vector())/s.Volume
for r in j['parts']:
 name=r['name'];native=by[name];step=Part.read(str(R/r['step']));mesh=Mesh.Mesh(str(R/r['stl']))
 checks[name+'_native_valid']=native.isValid() and len(native.Solids)==1
 checks[name+'_STEP_symmetric_difference']=step.cut(native).Volume+native.cut(step).Volume<.002
 checks[name+'_mesh_closed']=mesh.isSolid()
 checks[name+'_mesh_volume']=abs(mesh.Volume-native.Volume)/native.Volume<.005
 checks[name+'_mesh_dimensions']=max(abs(a-b)for a,b in zip(dims(mesh),r['print_dimensions_mm']))<.002
 checks[name+'_200_bed_with_5mm_brim']=r['print_dimensions_mm'][0]+10<=200 and r['print_dimensions_mm'][1]+10<=200 and r['print_dimensions_mm'][2]<=200
 if name.startswith(('FIT_01','FIT_02','FIT_03','FIT_04')):
  source=Part.read(str(ROOT/r['source']))
  checks[name+'_identical_finished_metal']=source.cut(native).Volume+native.cut(source).Volume<.002
  checks[name+'_center_unchanged']=(centroid(source)-centroid(native)).Length<.001
# No cover STLs and no accidentally retained duplicate optional exports.
checks['only_base_in_primary_print_folder']={p.name for p in (R/'print').glob('*.stl')}=={'FIT_01_base.stl'}
checks['no_outer_cover_STLs']=not any('cover'in p.name.lower()for p in R.rglob('*.stl'))
checks['exact_base_no_extra_holes']=j['checks'].get('base_geometry_identical_to_production',False)
checks['no_wrong_extension_exports']=len(list((R/'print').glob('*.stl')))+len(list((R/'optional').glob('*.stl')))==len(j['parts'])
report=dict(revision='T9-F1',passed=all(checks.values()),checks=checks,physical_validation=False,scope='Nominal geometry and exchange/mesh fidelity. Does not prove printed dimensions,strength or supplier bend tolerances.')
(R/'export_verification.json').write_text(json.dumps(report,indent=2)+'\n');print(len(checks),'fit-print native/export/bed checks:',report['passed']);assert report['passed']
