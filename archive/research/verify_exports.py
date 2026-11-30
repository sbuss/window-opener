"""Read-only verification of delivered CAD exchange files and native geometry."""
import sys, json
from pathlib import Path
# A gate concept is an SVG material illustration, not a FreeCAD release.
# Dispatch its targeted preview checks without loading the unrelated CAD.
if len(sys.argv)==3 and sys.argv[1]=='--gate-concept':
    import runpy
    root=Path(__file__).resolve().parents[1]
    target=(root/sys.argv[2]).resolve()
    assert target.is_relative_to(root/'concepts') and (target/'verify.py').is_file()
    runpy.run_path(str(target/'verify.py'),run_name='__main__')
    raise SystemExit(0)
sys.path.insert(0, '/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App
import Part, Mesh

root = Path(__file__).resolve().parents[1]
# Disposable metal fit-copy package has its own native/STEP/STL checks.
if len(sys.argv)==3 and sys.argv[1]=='--fit-print':
    import runpy
    target=(root/sys.argv[2]).resolve()
    assert target.is_relative_to(root) and (target/'verify_fit.py').is_file()
    runpy.run_path(str(target/'verify_fit.py'),run_name='__main__')
    raise SystemExit(0)
# Separate structural ASA prototype: native/STEP/STL and mechanical interfaces.
if len(sys.argv)==3 and sys.argv[1]=='--printed-housing':
    import runpy
    target=(root/sys.argv[2]).resolve()
    assert target.is_relative_to(root) and (target/'verify.py').is_file()
    runpy.run_path(str(target/'verify.py'),run_name='__main__')
    raise SystemExit(0)
# Additive endpoint-switch assembly has no changes to the T9 manufacturing set.
if len(sys.argv)==3 and sys.argv[1]=='--endpoint-mount':
    import runpy
    target=(root/sys.argv[2]).resolve()
    assert target.is_relative_to(root) and (target/'verify.py').is_file()
    runpy.run_path(str(target/'verify.py'),run_name='__main__')
    raise SystemExit(0)
# Optional current revision audit; the original root-model check remains the default.
if len(sys.argv)>1:
    assert len(sys.argv)==3 and sys.argv[1]=='--revision'
    import hashlib,math
    rev=(root/sys.argv[2]).resolve()
    manifest=json.loads((rev/'machining/manifest.json').read_text())
    if manifest.get('revision') in ('R1','R2','S','S1','S2','T','T1','T2','T3','T4','T5','T6','T7','T8','T9'):
        native_path=rev/manifest['native_file'];d=App.openDocument(str(native_path))
        native=[o for o in d.Objects if 'Role' in o.PropertiesList]
        assert native and all(o.Shape.isValid() and o.Shape.Volume>0 for o in native)
        exchange=Part.read(str(rev/manifest['assembly_step']))
        ns=[s for o in native if o.Role!='glazing' for s in o.Shape.Solids]
        assert exchange.isValid() and len(exchange.Solids)==len(ns)
        assert abs(exchange.Volume-sum(s.Volume for s in ns))/exchange.Volume<1e-5
        compound=Part.makeCompound(ns)
        center=lambda sh:sum((s.CenterOfMass*s.Volume for s in sh.Solids),App.Vector())/sum(s.Volume for s in sh.Solids)
        assert (center(exchange)-center(compound)).Length<.0001
        bounds=lambda sh:[getattr(sh.BoundBox,k) for k in ('XMin','XMax','YMin','YMax','ZMin','ZMax')]
        assert max(abs(a-b) for a,b in zip(bounds(exchange),bounds(compound)))<.0001
        sys.path.insert(0,str(root/'revisions/rev-f-direct/cad'))
        from kinematics import solve
        params=json.loads((rev/'cad/parameters.json').read_text())
        pose=solve(params,params['nominal_crank_angle_deg']);pivot=App.Vector(*pose['A'])
        rot=App.Rotation(App.Vector(1,0,0),pose['housing_angle_deg'])
        nominal=App.Placement(pivot-rot.multVec(pivot),rot)
        byname={o.Label.replace(' ','_'):o for o in native}
        pairs=[]
        for row in manifest['parts']:
            q=Part.read(str(rev/'machining'/row['quote_step']))
            f=Part.read(str(rev/'machining'/row['finished_reference']))
            assert q.isValid() and f.isValid() and len(q.Solids)==len(f.Solids)==1
            if row.get('quote_geometry')=='minor_holes_only':
                expected=f.copy()
                for cs in row['countersinks']:
                    pt=App.Vector(cs['x_mm'],cs['entry_y_mm'],cs['z_mm']);axis=App.Vector(*cs['axis'])
                    fill=Part.makeCone(cs['outer_diameter_mm']/2,cs['minor_diameter_mm']/2,cs['depth_mm'],pt,axis).cut(Part.makeCylinder(cs['minor_diameter_mm']/2,cs['depth_mm'],pt,axis))
                    expected=expected.fuse(fill)
                assert q.cut(expected).Volume+expected.cut(q).Volume<.01,row['id']
                assert q.Volume>f.Volume
            else:assert abs(q.Volume-f.Volume)<.001
            assert abs(f.Volume-row['volume_mm3'])<.001
            if not row.get('quote_geometry'):assert (center(q)-center(f)).Length<.0001
            local=byname[row['name']].Shape.copy()
            local.Placement=nominal.inverse().multiply(local.Placement)
            assert abs(local.Volume-f.Volume)<.001
            assert (center(local)-center(f)).Length<.0001
            assert max(abs(a-b) for a,b in zip(bounds(local),bounds(f)))<.0001
            pairs.append(row['id'])
        expected={'R01_body','R02_cover','R03_rear_hanger','R04_front_plate','R05_keeper'}
        if manifest['revision'] in ('S','S1','S2','T','T1','T2','T3','T4','T5','T6','T7','T8','T9'):expected={'S01_base','S02_rear_hanger','S03_front_plate','S04_keeper'}
        if manifest['revision']=='R1':expected.add('R06_axle')
        assert set(pairs)==expected
        # Flat DXFs have no bend lines or dimensions that could be cut by mistake.
        flat=[]
        for row in manifest['parts']:
            if not row.get('flat_dxf'):continue
            lines=(rev/'machining'/row['flat_dxf']).read_text().splitlines()
            assert len(lines)%2==0
            p=[(int(lines[i]),lines[i+1]) for i in range(0,len(lines),2)]
            assert (9,'$INSUNITS') in p and p[p.index((9,'$INSUNITS'))+1]==(70,'4')
            entities=[]
            for code,val in p:
                if code==0:entities.append([val,[]])
                elif entities:entities[-1][1].append((code,val))
            profiles=[a for kind,a in entities if kind=='LWPOLYLINE'];circles=[a for kind,a in entities if kind=='CIRCLE']
            assert len(profiles)==1+row.get('flat_slot_count',0) and all((70,'1') in pp for pp in profiles)
            xs=[float(v) for c,v in profiles[0] if c==10];ys=[float(v) for c,v in profiles[0] if c==20]
            assert len(xs)==len(ys)>=4
            assert len(circles)==row['flat_hole_count']
            assert abs((max(xs)-min(xs))-row['flat_bounds_mm'][0])<.001
            assert abs((max(ys)-min(ys))-row['flat_bounds_mm'][1])<.001
            # Closed polyline bulge area,including exact tangent quarter arcs.
            bs=[float(v) for c,v in profiles[0] if c==42];assert len(bs)==len(xs)
            area=0.;edges=[]
            for i,(x,y,b) in enumerate(zip(xs,ys,bs)):
                j=(i+1)%len(xs);area+=(x*ys[j]-xs[j]*y)/2
                va=App.Vector(x,0,y);vb=App.Vector(xs[j],0,ys[j])
                if b:
                    theta=4*math.atan(b);chord=math.hypot(xs[j]-x,ys[j]-y);rad=chord/(2*math.sin(theta/2));area+=rad**2*(theta-math.sin(theta))/2
                    mid=App.Vector((x+xs[j])/2+(ys[j]-y)*b/2,0,(y+ys[j])/2-(xs[j]-x)*b/2)
                    edges.append(Part.Arc(va,mid,vb).toShape())
                else:edges.append(Part.makeLine(va,vb))
            face=Part.Face(Part.Wire(edges));circle_keys=[]
            for profile in profiles[1:]:
                sx=[float(v) for c,v in profile if c==10];sy=[float(v) for c,v in profile if c==20];sb=[float(v) for c,v in profile if c==42]
                assert len(sx)==len(sy)==len(sb)==4
                sedges=[];slot_area=0.
                for i,(x,y,b) in enumerate(zip(sx,sy,sb)):
                    j=(i+1)%len(sx);slot_area+=(x*sy[j]-sx[j]*y)/2
                    va=App.Vector(x,0,y);vb=App.Vector(sx[j],0,sy[j])
                    if b:
                        theta=4*math.atan(b);rad=math.hypot(sx[j]-x,sy[j]-y)/(2*math.sin(theta/2));slot_area+=rad**2*(theta-math.sin(theta))/2
                        mid=App.Vector((x+sx[j])/2+(sy[j]-y)*b/2,0,(y+sy[j])/2-(sx[j]-x)*b/2)
                        sedges.append(Part.Arc(va,mid,vb).toShape())
                    else:sedges.append(Part.makeLine(va,vb))
                inner=Part.Face(Part.Wire(sedges));assert inner.isValid() and abs(inner.Area-abs(slot_area))<.001
                assert abs(face.common(inner).Area-inner.Area)<.001
                face=face.cut(inner);area-=abs(slot_area)

            for circle in circles:
                values={c:float(v) for c,v in circle if c in (10,20,40)};assert values[40]>0
                area-=math.pi*values[40]**2
                key=tuple(values[k] for k in (10,20,40));assert key not in circle_keys;circle_keys.append(key)
                hole=Part.Face(Part.Wire([Part.makeCircle(values[40],App.Vector(values[10],0,values[20]),App.Vector(0,1,0))]))
                face=face.cut(hole)
            assert area>0
            assert face.isValid() and len(face.Faces)==1 and abs(face.Area-area)<.001
            current=Part.read(str(rev/'machining'/row['quote_step']))
            if row['process']=='Flat laser cutting':
                assert abs(current.Volume-area*3.175)<.01,(row['id'],current.Volume,area)
                solid=face.extrude(App.Vector(0,3.175,0))
                offset={'R04_front_plate':(-38,-33.175,-65),'R05_keeper':(-28,-26,-42),'S03_front_plate':(-38,-33.175,-65),'S04_keeper':(-28,-26,-42)}[row['id']]
                offset=row.get('flat_assembly_origin_mm',offset)
                solid.translate(App.Vector(*offset))
                assert solid.cut(current).Volume+current.cut(solid).Volume<.01,row['id']
            elif row.get('flat_reference'):
                # Independently reconstructed DXF face into the XY flat-STEP frame.
                thickness=row['thickness_mm']
                solid=face.extrude(App.Vector(0,thickness,0))
                solid.rotate(App.Vector(),App.Vector(1,0,0),-90)
                solid.translate(App.Vector(0,0,thickness))
                ref=Part.read(str(rev/'machining'/row['flat_reference']))
                assert ref.isValid() and len(ref.Solids)==1
                assert solid.cut(ref).Volume+ref.cut(solid).Volume<.01,row['id']
            flat.append(row['id'])
        assert len(flat)==(4 if manifest['revision'] in ('S','S1','S2','T','T1','T2','T3','T4','T5','T6','T7','T8','T9') else 3)
        printed=[]
        if manifest['revision'] in ('S','S1','S2','T','T1','T2','T3','T4','T5','T6','T7','T8','T9'):
            for ident,name in ([('S05_left_half','S_printed_left_half'),('S06_right_half','S_printed_right_half')] if manifest.get('revision') in ('T3','T4','T5','T6','T7','T8','T9') else [('S05_shell','S_printed_shell'),('S06_lid','S_printed_lid')]):
                step=Part.read(str(rev/'print'/(ident+'.step')))
                sh=byname[name].Shape.copy();sh.Placement=nominal.inverse().multiply(sh.Placement)
                assert step.isValid() and len(step.Solids)==1
                assert abs(step.Volume-sh.Volume)<.001
                assert (center(step)-center(sh)).Length<.0001
                for suffix in ('','_print_oriented'):
                    mesh=Mesh.Mesh(str(rev/'print'/(ident+suffix+'.stl')))
                    assert mesh.isSolid(),ident+suffix
                    assert abs(abs(mesh.Volume)-step.Volume)/step.Volume<.005
                printed.append(ident)
        out=dict(native_sha256=hashlib.sha256(native_path.read_bytes()).hexdigest(),checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Native/STEP/flat-DXF and optional closed print-STL integrity;formed parts still require supplier preflight.',native_components=len(native),assembly_solids=len(ns),valid_custom_pairs=pairs,flat_dxf_checked=flat,print_pairs_checked=printed,pass_all=True)
        (rev/'output/export_verification.json').write_text(json.dumps(out,indent=2)+'\n')
        print(json.dumps(out,indent=2));sys.exit(0)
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
