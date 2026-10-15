"""Read-only verification of delivered CAD exchange files and native geometry."""
import sys, json
from pathlib import Path
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
import Part, Mesh

root = Path(__file__).resolve().parents[1]
# Optional current revision audit; the original root-model check remains the default.
if len(sys.argv)>1:
    assert len(sys.argv)==3 and sys.argv[1]=='--revision'
    import hashlib,math
    rev=(root/sys.argv[2]).resolve()
    manifest=json.loads((rev/'machining/manifest.json').read_text())
    d=App.openDocument(str(rev/'cad/transom_machined_rev_q.FCStd'))
    native=[o for o in d.Objects if 'Role' in o.PropertiesList]
    assert native and all(o.Shape.isValid() and o.Shape.Volume>0 for o in native)
    exchange=Part.read(str(rev/'cad/transom_machined_rev_q.step'))
    ns=[s for o in native if o.Role!='glazing' for s in o.Shape.Solids]
    assert exchange.isValid() and len(exchange.Solids)==len(ns)
    assert abs(exchange.Volume-sum(s.Volume for s in ns))/exchange.Volume<1e-5
    parts=[]
    for item in manifest['parts']:
        for field in ('quote_step','finished_reference'):
            shape=Part.read(str(rev/'machining'/item[field]))
            assert shape.isValid() and len(shape.Solids)==1 and shape.Volume>0,item[field]
        parts.append(item['id'])
    assert set(parts)=={'Q01_body','Q02_cover','Q03_front_drop','Q06_rear_drop','Q04_axle','Q05_keeper'}
    # Independently parse the flat DXF instead of trusting its generator parameters.
    lines=(rev/'machining/Q05_keeper_4mm_6061.dxf').read_text().splitlines()
    pairs=[(int(lines[i]),lines[i+1]) for i in range(0,len(lines),2)]
    assert (9,'$INSUNITS') in pairs and pairs[pairs.index((9,'$INSUNITS'))+1]==(70,'4')
    entities=[]
    for code,value in pairs:
        if code==0:
            entities.append([value,[]])
        elif entities:entities[-1][1].append((code,value))
    profiles=[a for kind,a in entities if kind=='LWPOLYLINE'];circles=[a for kind,a in entities if kind=='CIRCLE']
    assert len(profiles)==1 and len(circles)==2 and (70,'1') in profiles[0]
    xs=[float(v) for c,v in profiles[0] if c==10];ys=[float(v) for c,v in profiles[0] if c==20];bulges=[float(v) for c,v in profiles[0] if c==42]
    assert len(xs)==len(ys)==len(bulges)==8 and max(xs)-min(xs)==56 and max(ys)-min(ys)==22
    area=0
    for i,(x,y,b) in enumerate(zip(xs,ys,bulges)):
        j=(i+1)%8;area+=(x*ys[j]-xs[j]*y)/2
        if b:
            theta=4*math.atan(b);chord=math.hypot(xs[j]-x,ys[j]-y);radius=chord/(2*math.sin(theta/2))
            assert abs(radius-2)<1e-8
            area+=radius**2*(theta-math.sin(theta))/2
    centers=[]
    for circle in circles:
        vals={c:float(v) for c,v in circle if c in (10,20,30,40)};assert vals[40]==2.4
        centers.append([vals[10],vals[20]]);area-=math.pi*vals[40]**2
    pars=json.loads((rev/'cad/parameters.json').read_text());dy=pars.get('jaw_bolt_z_mm',pars['front_capture_z_mm'])-pars['front_capture_z_mm']
    assert sorted(centers)==[[-22,dy],[22,dy]]
    keeper=Part.read(str(rev/'machining/Q05_keeper.step'))
    assert abs(keeper.Volume-area*4)<.002
    for x,y in centers:
        probe=Part.makeCylinder(2.3,4.2,App.Vector(x,-26.1,pars['front_capture_z_mm']+y),App.Vector(0,1,0))
        assert keeper.common(probe).Volume<.002
    sha=hashlib.sha256((rev/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()
    out=dict(scope='File/solid and DXF/STEP integrity only; not physical fit or manufacturing acceptance.',native_sha256=sha,native_components=len(native),assembly_solids=len(ns),valid_custom_pairs=parts,keeper_dxf_area_mm2=area,keeper_dxf_matches_step=True,pass_all=True)
    (rev/'output/export_verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2));sys.exit(0)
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
