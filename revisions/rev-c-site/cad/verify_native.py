import sys,json
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
root=Path(__file__).resolve().parent.parent
meta=json.loads((root/'output/model_mesh.json').read_text())
doc=App.openDocument(str(root/'cad/transom_site_rev_c.FCStd'))
objects=[o for o in doc.Objects if o.isDerivedFrom('Part::Feature')]
assert len(objects)==len(meta)
assert all(o.Shape.isValid() and o.Shape.Volume>0 for o in objects)
report=json.loads((root/'output/verification.json').read_text())
assert not report['interferences']
assert all(r['gap_mm']<.001 and r['overlap_mm3']<.05 for r in report['load_path_contacts'])
report['native_file_reopened']={'component_shapes':len(objects),'valid':True,'part_labels_match':all(doc.getObject(m['name']) is not None for m in meta)}
(root/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('Reopened native file:',len(objects),'valid component solids; site interference and load-path contact assertions pass.')
