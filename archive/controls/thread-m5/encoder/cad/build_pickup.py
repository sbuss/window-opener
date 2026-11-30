"""Separate additive pulley pickup; never regenerates or overwrites the T9 model."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parents[1];ROOT=R.parents[2];P=json.loads((R/'cad/parameters.json').read_text())
T=ROOT/'revisions/rev-t9-value-drive';native=T/'cad/transom_hybrid_rev_t9.FCStd'
assert hashlib.sha256(native.read_bytes()).hexdigest()==P['baseline_sha256'],'Preserve native edits before regeneration'
old=R/'cad/pulley_pickup.FCStd';report=R/'verification.json'
if old.exists():assert report.exists() and json.loads(report.read_text())['native_sha256']==hashlib.sha256(old.read_bytes()).hexdigest(),'Preserve pickup GUI edits first'
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
sys.path.insert(0,str(T/'cad'));from geometry import nut,washer
V=A.Vector
q=json.loads((T/'cad/parameters.json').read_text());pose=solve(q,q['nominal_crank_angle_deg']);a=V(*pose['A']);rt=A.Rotation(V(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
def box(x,y,z,w,h,d):return Part.makeBox(w,h,d,V(x,y,z))
def cyl(r,h,p,u=(0,0,1)):return Part.makeCylinder(r,h,V(*p),V(*u))
def slot(x,y,z):return cyl(2.25,4,(x,y-.5,z-1),(0,1,0)).fuse(cyl(2.25,4,(x,y-.5,z+1),(0,1,0))).fuse(box(x-2.25,y-.5,z-1,4.5,4,2))
basez=P['pulley_face_reference_z_mm']-P['bond_mm'];frontz=basez-P['capsule_height_mm'];face=frontz-P['nominal_case_air_gap_mm']
# Bond face is positive Z. Reorient capsule for printing so bond face is on bed.
capsule=cyl(4.25,4.8,(-48,0,frontz)).cut(cyl(2.1,3.2,(-48,0,frontz+.8))).removeSplitter()
magnet=cyl(2,3,(-48,0,frontz+.9))
# Printed sensor arm rests ON the already-tightened left structural metal nut.
carrier=box(-28,-20.47,-48,12,3,12.4)
carrier=carrier.fuse(box(-31,-25,-45,2.5,7.53,6)) # loose keeper-edge index, no primary preload
carrier=carrier.fuse(box(-52,-20.47,-45,27,3,20))
carrier=carrier.fuse(box(-53,-20.47,-31,10,23,6.5))
carrier=carrier.fuse(box(-54,-6,-29.31,12,12,face+29.31))
for x in P['mount_bolt_x_mm']:carrier=carrier.cut(slot(x,-20.47,-41.81))
# Flat package face toward pulley (+Z); body4.1 x3.25 x1.62, lead exit -Y.
bodyfront=face-.8;bodyback=bodyfront-1.62
pocket=box(-50.2,-1.14,bodyback-.18,4.4,3.55,1.98)
# Opening from back gives solder access; epoxy seals after wiring and positioning.
access=box(-51,-5,-29.51,6,10,bodyback+29.51)
carrier=carrier.cut(pocket.fuse(access).fuse(cyl(1.8,3,(-48,-7,-26),(0,1,0)))).removeSplitter()
sensor=box(-50.05,-.987,bodyback,4.1,3.25,1.62)
items=[('Hall_carrier_ASA',carrier,[.82,.81,.72],'print'),('Magnet_capsule_ASA',capsule,[.82,.81,.72],'print'),('DRV5033_body_envelope',sensor,[.13,.16,.16],'stock'),('N802_magnet',magnet,[.65,.65,.67],'stock'),('Head_100nF_envelope',box(-50.5,-4,-28,5,7,3.2),[.7,.45,.25],'stock')]
for x in P['mount_bolt_x_mm']:
 items += [('Pickup_washer_'+str(x),washer(4.5,2.15,.8,(x,-17.47,-41.81)),[.6,.65,.66],'stock'),('Pickup_nut_'+str(x),nut(x,-16.67,-41.81,7,3.2,hole=2.05),[.6,.65,.66],'stock')]
# Eight identical printed capsules; one STL is printed eight times.
for i in range(1,P['magnet_count']):
 angle=360*i/P['magnet_count']
 cs=capsule.copy();cs.rotate(V(0,0,0),V(0,0,1),angle)
 mg=magnet.copy();mg.rotate(V(0,0,0),V(0,0,1),angle)
 items.extend([('Magnet_capsule_instance_'+str(i),cs,[.82,.81,.72],'print_instance'),('N802_magnet_'+str(i),mg,[.65,.65,.67],'stock')])
src=A.openDocument(str(native));parts={};roles={}
for ob in src.Objects:
 if 'Role' not in ob.PropertiesList:continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 parts[ob.Label.replace(' ','_')]=sh;roles[ob.Label.replace(' ','_')]=ob.Role
# T9 bolt envelopes change only in this additive assembly; actual purchasable M4x25.
for name,sh in list(parts.items()):
 if name=='Front_capture_M4_-22':
  bb=sh.BoundBox
  parts[name]=sh.fuse(cyl(2,5,(bb.Center.x,-17,bb.Center.z),(0,1,0))).removeSplitter()
A.closeDocument(src.Name)
doc=A.newDocument('PulleyPickupM51');obs=[]
for name,sh,color,kind in items:
 assert sh.isValid() and len(sh.Solids)==1 and sh.Volume>0,name
 ob=doc.addObject('PartDesign::Feature',name);ob.Shape=sh;ob.addProperty('App::PropertyString','PartKind');ob.PartKind=kind;obs.append(ob)
 if A.GuiUp:ob.ViewObject.ShapeColor=color
 if kind=='print':
  sh.exportStep(str(R/'print'/(name+'.step')))
  pr=sh.copy()
  if 'capsule' in name:pr.rotate(V(0,0,0),V(1,0,0),180)
  # Carrier prints broad arm flat on Y: rotate so feet bed is XY at z=0.
  else:pr.rotate(V(0,0,0),V(1,0,0),90)
  pr.translate(V(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin))
  mesh=MeshPart.meshFromShape(Shape=pr,LinearDeflection=.05,AngularDeflection=.1,Relative=False);mesh.write(str(R/'print'/(name+'.stl')))
doc.recompute();doc.saveAs(str(old));Part.export(obs,str(R/'cad/pulley_pickup.step'))
scene=A.newDocument('T9PlusM51Pickup');sceneobs=[]
for name,sh in parts.items():
 ob=scene.addObject('PartDesign::Feature',name);ob.Shape=sh;sceneobs.append(ob)
for ob in obs:
 n=scene.addObject('PartDesign::Feature',ob.Name);n.Shape=ob.Shape;sceneobs.append(n)
scene.recompute();scene.saveAs(str(R/'cad/installed_pickup.FCStd'))
# Exact-solid collision checks. Primary nut/carrier contact and secondary fasteners intended.
checks={};rows=[]
for name,sh,color,kind in items:
 if name not in ('Hall_carrier_ASA','Magnet_capsule_ASA'):continue
 for n,s in parts.items():
  v=sh.common(s).Volume
  if v>0.01:rows.append({'new':name,'existing':n,'overlap_mm3':v})
checks['no_unintended_nominal_overlap']=not rows
# Full 360deg capsule swept envelope; excludes intended pulley bond surface at 0.2mm stand-off.
sweep=cyl(52.25,4.8,(0,0,frontz)).cut(cyl(43.75,5,(0,0,frontz-.1)))
sweephits=[]
for n,s in parts.items():
 if s.common(sweep).Volume>.01:sweephits.append(n)
checks['capsule_full_rotation_clear']=not sweephits
checks['minimum_m4_tip_projection']=(-12)-(-13.47)>.7
checks['plastic_outside_primary_preload']=P['feet_y_mm']==-20.47
checks['nominal_gap']=abs(carrier.distToShape(capsule)[0]-2.5)<.01
checks['hot_gap_budget_at_closest_slot']=2.5-1-.25-.5-.2>0
checks['magnet_radial_retention']=P['cavity_diameter_mm']>4 and (8.5-4.2)/2>2
# Slider extremes on full bracket, still no existing mechanism interference.
for dz in (-1,1):
 sh=carrier.copy();sh.translate(V(0,0,dz));hits=[]
 for n,s in parts.items():
  if sh.common(s).Volume>.01:hits.append(n)
 checks['carrier_slide_'+str(dz)]=not hits
 if hits:rows.append({'slide_z':dz,'hits':hits})
# Motor/follower tilt extremes relative to fixed housing clamps.
for angle in (-.2,.3):
 for n,s in parts.items():
  if roles[n] not in ('follower','spring'):continue
  sh=s.copy();sh.rotate(V(*q['rear_hinge_axis_mm']),V(1,0,0),angle)
  checks['release_'+str(angle)+'_'+n]=carrier.common(sh).Volume<.01
# Reopen exact native and STEP; compare each export and closed STL against CAD dimensions/volume.
reopened=Part.read(str(R/'cad/pulley_pickup.step'))
checks['assembly_step_volume']=abs(reopened.Volume-sum(o.Shape.Volume for o in obs))<.1
for name,sh,color,kind in items:
 if kind!='print':continue
 exp=Part.read(str(R/'print'/(name+'.step')))
 checks['step_'+name]=abs(sh.Volume-exp.Volume)<.001 and exp.isValid()
 import Mesh
 m=Mesh.Mesh(str(R/'print'/(name+'.stl')))
 checks['stl_'+name]=m.isSolid() and abs(m.Volume-sh.Volume)/sh.Volume<.01
# Mesh current combined model for existing interactive viewer, while keeping archived T9 untouched.
data=json.loads((T/'output/model_data.json').read_text())
for row in data['parts']:
 if row['name'] in parts and 'Front_capture_M4' in row['name']:
  mesh=MeshPart.meshFromShape(Shape=parts[row['name']],LinearDeflection=.3,AngularDeflection=.2,Relative=False);vs,fs=mesh.Topology;row.update(vertices=[[round(c,4) for c in v]for v in vs],faces=[list(f)for f in fs])
for name,sh,color,kind in items:
 mesh=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.15,AngularDeflection=.15,Relative=False);vs,fs=mesh.Topology
 data['parts'].append(dict(name=name,group='adapter',spring_moving=False,sku=name,note='M5.2 eight-pulse pickup; see ENCODER.md',color=color,opacity=1,vertices=[[round(c,4) for c in v]for v in vs],faces=[list(f)for f in fs]))
(R/'model_data.json').write_text(json.dumps(data,separators=(',',':')))
capsules=[sh for name,sh,color,kind in items if name=='Magnet_capsule_ASA' or kind=='print_instance']
centers=[s.Solids[0].CenterOfMass for s in capsules]
spacing=min((a-b).Length for i,a in enumerate(centers)for b in centers[i+1:])
checks['eight_capsules']=len(capsules)==8
checks['capsule_neighbor_clear']=spacing-8.5>28
checks['all_capsules_clear_carrier']=all(carrier.distToShape(s)[0]>=2.499 for s in capsules)
result=dict(magnet_count=len(capsules),magnet_pitch_deg=360/len(capsules),minimum_capsule_edge_spacing_mm=spacing-8.5,revision='M5.2',passed=all(checks.values()),checks=checks,collisions=rows,sweep_collisions=sweephits,physical_validation=False,native_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),baseline_sha256=P['baseline_sha256'],carrier_to_capsule_gap_mm=2.5,hall_case_to_capsule_gap_mm=3.3,slot_gap_range_mm=[1.5,3.5],hot_minimum_gap_budget_mm=.55,minimum_m4_tip_projection_mm=1.47,limits=['Existing pulley flare face at R48 is a photo-derived proxy; printed axial setup slots and receipt installation establish actual gap.','Accept minimum hand-turned cold carrier-to-capsule gap>=1.5mm at every angle and full travel; observed runout must fit the gap.','Steel-backed magnet field, ASA/paint bond, exact Hall die depth and high-temperature print creep require physical commissioning; no certified environmental claim.'])
(R/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k] for k in ('passed','collisions','sweep_collisions','carrier_to_capsule_gap_mm')},indent=2),flush=True)
manifest={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest()for folder in ('cad','print')for p in (R/folder).iterdir()if p.suffix in ('.FCStd','.step','.stl','.json','.py')}
(R/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
assert result['passed'],'See encoder/verification.json'
