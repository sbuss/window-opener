"""Exact metal-to-polymer fit copies, with native/export proofs and no production writes."""
from pathlib import Path
import sys,json,hashlib,math,copy
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart,Mesh
R=Path(__file__).resolve().parents[1];ROOT=R.parents[1];T=ROOT/'revisions/rev-t9-value-drive';M=ROOT/'controls/thread-m5/encoder';P=json.loads((R/'cad/parameters.json').read_text());V=A.Vector
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(T/'cad/transom_hybrid_rev_t9.FCStd')==P['t9_native_sha256'],'Preserve T9 native user edits first'
assert sha(M/'cad/pulley_pickup.FCStd')==json.loads((M/'verification.json').read_text())['native_sha256'],'Preserve pickup native user edits first'
sourcefiles=[T/'cad/transom_hybrid_rev_t9.FCStd',M/'cad/installed_pickup.FCStd']+list((T/'machining').glob('*finished_reference.step'))
frozen={str(p.relative_to(ROOT)):sha(p)for p in sourcefiles}
old=R/'cad/fit_mockup.FCStd'
if old.exists():assert sha(old)==json.loads((R/'verification.json').read_text())['native_sha256'],'Preserve mockup GUI edits before regeneration'
manifest=json.loads((T/'machining/manifest.json').read_text());param=json.loads((T/'cad/parameters.json').read_text());doc=A.newDocument('TransomT9FitMockup');rows=[];checks={};assembly={};prototype={}
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,p,u=(0,0,1)):return Part.makeCylinder(r,h,V(*p),V(*u))
def bounds(s):return [getattr(s.BoundBox,a)for a in ['XMin','YMin','ZMin','XMax','YMax','ZMax']]
def add(name,s,kind,folder,source='',orientation='floor',extra=None):
 assert s.isValid() and len(s.Solids)==1,name
 o=doc.addObject('PartDesign::Feature',name);o.Shape=s;o.addProperty('App::PropertyString','Use');o.Use=kind
 o.addProperty('App::PropertyString','ProductionSource');o.ProductionSource=source
 pr=s.copy()
 if orientation=='floor':pr.rotate(V(0,0,0),V(1,0,0),90)
 elif orientation=='spring':pr.rotate(V(0,0,0),V(1,0,0),-90)
 pr.translate(V(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin))
 mm=MeshPart.meshFromShape(Shape=pr,LinearDeflection=.035,AngularDeflection=.10,Relative=False)
 stl=R/folder/(name+'.stl');mm.write(str(stl));step=R/'cad'/(name+'.step');s.exportStep(str(step))
 mesh=Mesh.Mesh(str(stl));re=Part.read(str(step))
 dims=[pr.BoundBox.XLength,pr.BoundBox.YLength,pr.BoundBox.ZLength]
 checks[name+'_STEP']=re.isValid() and abs(re.Volume-s.Volume)<.001 and max(abs(a-b)for a,b in zip(bounds(re),bounds(s)))<.001
 checks[name+'_STL']=mesh.isSolid() and abs(mesh.Volume-s.Volume)/s.Volume<.005
 checks[name+'_STL_dimensions']=max(abs(a-b)for a,b in zip(dims,[mesh.BoundBox.XLength,mesh.BoundBox.YLength,mesh.BoundBox.ZLength]))<.002
 if folder=='print':checks[name+'_200_bed_with_brim']=dims[0]+10<=200 and dims[1]+10<=200 and dims[2]<=200
 row=dict(name=name,quantity=1,folder=folder,stl=str(stl.relative_to(R)),step=str(step.relative_to(R)),volume_mm3=s.Volume,print_dimensions_mm=dims,source=source,use=kind)
 if extra:row.update(extra)
 rows.append(row);prototype[name]=s;return o
# Finished metal references preserve formed bends/countersinks (not flat quote profiles).
for r in manifest['parts']:
 source=T/'machining'/r['finished_reference'];sh=Part.read(str(source));prodname=r['name']
 checks[r['id']+'_source_volume']=abs(sh.Volume-r['volume_mm3'])<.001
 if r['id']=='S01_base':
  add('FIT_01_base',sh,'Exact future metal base;cover tap-prep bores retained3.41mm','print',str(source.relative_to(ROOT)))
  assembly[prodname]=sh
  checks['base_geometry_identical_to_production']=abs(prototype['FIT_01_base'].Volume-sh.Volume)<.001 and prototype['FIT_01_base'].cut(sh).Volume<.001 and sh.cut(prototype['FIT_01_base']).Volume<.001

 else:
  name={'S02_rear_hanger':'FIT_02_rear_hanger','S03_front_plate':'FIT_03_front_plate','S04_keeper':'FIT_04_keeper'}[r['id']]
  add(name,sh,'Exact formed/flat metal fit copy;do not clamp tightly','optional',str(source.relative_to(ROOT)));assembly[prodname]=sh
# Existing outer covers are reference context only;user explicitly excludes printing them.
D=json.loads((M/'model_data.json').read_text());meta={q['name']:q for q in D['parts']}
src=A.openDocument(str(M/'cad/installed_pickup.FCStd'));original={o.Name:o.Shape.copy()for o in src.Objects if hasattr(o,'Shape')};A.closeDocument(src.Name)
# A dimensionally correct rigid spring envelope avoids applying154.8N to the mockup.
x,z=param['drawbolt_xz_mm'];bottom=param['spring_bottom_y_mm'];L=P['spring_placeholder_length_mm'];spring=cyl(7.25,L,(x,bottom,z),(0,1,0)).cut(cyl(5.25,L+.2,(x,bottom-.1,z),(0,1,0)))
add('FIT_05_spring_placeholder',spring,'Rigid21mm dummy;omit real compression spring','optional','T9 spring envelope',orientation='spring');assembly['Front_compression_spring']=spring
# Cold fit dimensional calibration sample:never globally rescale the entire model.
coupon=box(0,0,0,100,14,4.7498)
for x,d in [(10,3.2),(30,4.2),(50,4.5),(70,5.3),(90,6.2)]:coupon=coupon.cut(cyl(d/2,6,(x,7,-.5)))
add('OPTIONAL_100mm_calibration_coupon',coupon,'Measure100mm overall and test holes3.2/4.2/4.5/5.3/6.2mm','optional','Generated dimensional print check',orientation='none')
doc.recompute();doc.saveAs(str(old))
# Installed view keeps all purchased hardware as reference only;none exported as printable stock substitutes.
scene=A.newDocument('T9UnpoweredFitAssembly')
for name,s in original.items():
 sh=assembly.get(name,s);o=scene.addObject('PartDesign::Feature',name);o.Shape=sh;o.addProperty('App::PropertyString','ReferenceOnly');o.ReferenceOnly='Stock/site reference only'if name not in assembly else'Printed fit copy'
scene.recompute();scene.saveAs(str(R/'cad/installed_fit_mockup.FCStd'))
# Mesh matches current single-model viewer and can be shown with covers on or off.
for r in D['parts']:
 if r['name'] not in assembly:continue
 sh=assembly[r['name']];mm=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.2,AngularDeflection=.15,Relative=False);vs,fs=mm.Topology
 r.update(vertices=[[round(c,4)for c in v]for v in vs],faces=[list(f)for f in fs],color=[.93,.51,.22]if r['name']in ('S_metal_base','Rear_bent_hanger','Front_capture_plate','Front_capture_keeper')else[.78,.78,.66],note='FIT MOCKUP ONLY:unpowered,no real spring preload. '+r.get('note',''))
(R/'model_data.json').write_text(json.dumps(D,separators=(',',':')))
checks['production_files_preserved']=all(sha(ROOT/p)==h for p,h in frozen.items())
result=dict(revision='T9-F1',passed=all(checks.values()),checks=checks,native_sha256=sha(old),source_hashes=frozen,parts=rows,print_count_default=len([r for r in rows if r['folder']=='print']),physical_validation=False,purpose=P['purpose'],geometry_exception=P['only_geometry_change'])
(R/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(passed=result['passed'],default_prints=result['print_count_default'],dimensions={r['name']:[round(v,2)for v in r['print_dimensions_mm']]for r in rows if r['folder']=='print'}),indent=2),flush=True)
assert result['passed'],'Check fit export report'
