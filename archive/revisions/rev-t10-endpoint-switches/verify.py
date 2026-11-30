"""Read-only native/STEP/flat-profile verification of the additive endpoint model."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
j=json.loads((R/'output/build_report.json').read_text());checks={}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for p,h in j['source_hashes'].items():checks['preserved_'+p]=sha(ROOT/p)==h
native=R/'cad/transom_endpoint_t10.FCStd';checks['native_has_no_untransferred_edits']=sha(native)==j['native_sha256']
d=A.openDocument(str(native));objects=[o for o in d.Objects if hasattr(o,'Role')];checks['all_native_shapes_valid']=all(o.Shape.isValid()and o.Shape.Volume>0 for o in objects)
solids=[s for o in objects if o.Role not in('glazing','axes')for s in o.Shape.Solids];step=Part.read(str(R/'cad/transom_endpoint_t10.step'));compound=Part.makeCompound(solids)
checks['STEP_valid_and_solid_count']=step.isValid()and len(step.Solids)==len(solids)
checks['STEP_volume_matches']=abs(step.Volume-compound.Volume)/compound.Volume<1e-6
center=lambda s:sum((z.CenterOfMass*z.Volume for z in s.Solids),A.Vector())/s.Volume
checks['STEP_center_matches']=(center(step)-center(compound)).Length<1e-4
bounds=lambda s:[getattr(s.BoundBox,k)for k in ['XMin','XMax','YMin','YMax','ZMin','ZMax']]
checks['STEP_bounds_match']=max(abs(a-b)for a,b in zip(bounds(step),bounds(compound)))<1e-4
for name in ['LIMIT_A','LIMIT_B']:
 ex=Part.read(str(R/'cad'/(name+'_mount_reference.step')));native_parts=[o.Shape for o in objects if o.Name.startswith(name)]
 checks[name+'_reference_STEP_valid']=ex.isValid()and abs(ex.Volume-sum(s.Volume for s in native_parts))<.001
flat=Part.read(str(R/'cad/L01_extension_flat.step'));installed=next(o.Shape for o in objects if o.Name=='Limit_B_flat_extension')
checks['extension_flat_volume']=flat.isValid()and len(flat.Solids)==1 and abs(flat.Volume-installed.Volume)<.001
checks['extension_flat_dimensions']=all(abs(x-y)<1e-5 for x,y in zip([flat.BoundBox.XLength,flat.BoundBox.YLength,flat.BoundBox.ZLength],[39.5,43,3.175]))
lines=(R/'cad/L01_extension_cut_mm.dxf').read_text().splitlines();pairs=[(int(lines[i]),lines[i+1])for i in range(0,len(lines),2)]
checks['DXF_mm_units']=(9,'$INSUNITS')in pairs and pairs[pairs.index((9,'$INSUNITS'))+1]==(70,'4')
entities=[]
for c,v in pairs:
 if c==0:entities.append([v,[]])
 elif entities:entities[-1][1].append((c,v))
profiles=[a for k,a in entities if k=='LWPOLYLINE'];circles=[a for k,a in entities if k=='CIRCLE'];checks['DXF_closed_profile_count']=len(profiles)==3 and all((70,'1')in p for p in profiles)and len(circles)==2
faces=[]
for p in profiles:
 xs=[float(v)for c,v in p if c==10];ys=[float(v)for c,v in p if c==20];bs=[float(v)for c,v in p if c==42];edges=[]
 for i,(x,y,b)in enumerate(zip(xs,ys,bs)):
  ii=(i+1)%len(xs);a=A.Vector(x,y,0);z=A.Vector(xs[ii],ys[ii],0)
  if b:
   mid=A.Vector((x+xs[ii])/2+(ys[ii]-y)*b/2,(y+ys[ii])/2-(xs[ii]-x)*b/2,0);edges.append(Part.Arc(a,mid,z).toShape())
  else:edges.append(Part.makeLine(a,z))
 faces.append(Part.Face(Part.Wire(edges)))
face=faces[0]
for f in faces[1:]:face=face.cut(f)
for p in circles:
 v=dict(p);face=face.cut(Part.Face(Part.Wire([Part.makeCircle(float(v[40]),A.Vector(float(v[10]),float(v[20]),0))])))
reconstructed=face.extrude(A.Vector(0,0,3.175))
checks['DXF_exact_flat_STEP']=reconstructed.isValid()and reconstructed.cut(flat).Volume+flat.cut(reconstructed).Volume<.005
checks.update(j['checks']);checks['source_build_passed']=j['passed']
r=dict(revision='T10',passed=all(checks.values()),checks=checks,check_count=len(checks),physical_validation=False,native_sha256=sha(native),scope='Nominal context sweep, dimensional envelopes and export fidelity; not measured endpoint/stopping qualification.')
(R/'output/export_verification.json').write_text(json.dumps(r,indent=2)+'\n');print(len(checks),'endpoint/export checks:',r['passed']);print('Failures',[n for n,v in checks.items()if not v]);assert r['passed']
