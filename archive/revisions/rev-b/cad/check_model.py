"""File integrity and interference checks for the Rev B review geometry."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part,Mesh
ROOT=Path(__file__).resolve().parent.parent
P=json.loads((ROOT/'cad/parameters.json').read_text())
meta=json.loads((ROOT/'output/model_mesh.json').read_text())
doc=App.openDocument(str(ROOT/'cad/transom_slim_rev_b.FCStd'))
shapes={m['name']:doc.getObject(m['name']).Shape for m in meta}
assert len(shapes)==44 and all(s.isValid() for s in shapes.values())
files={}
for p in sorted((ROOT/'cad').glob('*.step')):
    s=Part.read(str(p));assert s.isValid() and s.Volume>0
    files[p.name]={'valid':True,'solids':len(s.Solids),'volume_mm3':round(s.Volume,2)}
for p in sorted((ROOT/'stl').glob('*.stl')):
    m=Mesh.Mesh(str(p));assert m.isSolid()
    files[p.name]={'closed_solid':True,'facets':m.CountFacets}
R=P['pulley_diameter_mm']/2
cs=P['oring_section_mm']*math.sqrt(P['oring_id_mm']/P['groove_root_diameter_mm'])
cy=-(R+P['groove_root_diameter_mm']/2+cs-P['tire_compression_mm'])
shell=Part.makeCompound([shapes[n] for n in ('Shell_main','Shell_service_lid')])
moving=[m for m in meta if m['group']=='moving']
fixed=[m for m in meta if m['group'] in ('fixed','mount') and m['name'] not in ('Compression_spring_reference','Pivot_M6') and not m['name'].startswith('Pivot_spacer')]
issues=[];gaps=[]
for angle in (0,-P['release_angle_deg']):
    for m in moving:
        s=shapes[m['name']].copy();s.rotate(App.Vector(-P['pivot_to_roller_mm'],cy,0),App.Vector(0,0,1),angle)
        intersection=s.common(shell).Volume
        if intersection>.02:issues.append({'angle':angle,'a':m['name'],'b':'shell','overlap_mm3':round(intersection,3)})
        gaps.append({'angle':angle,'part':m['name'],'shell_gap_mm':round(s.distToShape(shell)[0],3)})
        for q in fixed:
            overlap=s.common(shapes[q['name']]).Volume
            if overlap>.02:issues.append({'angle':angle,'a':m['name'],'b':q['name'],'overlap_mm3':round(overlap,3)})
report={'files':files,'moving_vs_fixed_interferences':issues,'moving_to_shell_clearances':gaps,
        'scope':'Nominal and 8-degree service positions checked. Spring shape under compression, fastener threads, bend radii, mounting clamps, thermal behavior and guarding access are not validated.'}
(ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'files_checked':len(files),'interferences':issues,'min_moving_shell_gap_mm':min(g['shell_gap_mm'] for g in gaps)},indent=2))
assert not issues,'Resolve or explicitly classify interference before releasing this review.'
