"""Read-only verification of delivered CAD exchange files and native geometry."""
import sys, json
from pathlib import Path
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
import Part, Mesh

root = Path(__file__).resolve().parents[1]
out = {}
for p in sorted((root / 'cad').glob('*.step')):
    shape = Part.read(str(p))
    out[p.name] = {'bytes': p.stat().st_size, 'valid': shape.isValid(),
                   'solids': len(shape.Solids), 'volume_mm3': round(shape.Volume, 2)}
    assert shape.isValid() and shape.Volume > 0 and len(shape.Solids) > 0, p
mesh = Mesh.Mesh(str(root / 'stl/roller_ASA_or_nylon.stl'))
assert mesh.isSolid()
doc = App.openDocument(str(root / 'cad/transom_drive.FCStd'))
shapes = [o for o in doc.Objects if o.isDerivedFrom('Part::Feature')]
assert len(shapes) == 48 and all(o.Shape.isValid() for o in shapes)
out['FCStd'] = {'valid_shapes': len(shapes)}
out['roller_STL'] = {'closed_solid': mesh.isSolid(), 'facets': mesh.CountFacets}
out['scope'] = 'File/solid integrity only; no physical fit, structural load or control commissioning validation.'
(root / 'output/export_verification.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
