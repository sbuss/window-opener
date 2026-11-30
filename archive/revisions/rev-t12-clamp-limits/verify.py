"""Independent native/STEP/STL and preserved-component checks for compact limits."""
from pathlib import Path
import sys,json,hashlib,re,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parents[1];j=json.loads((R/'output/build_report.json').read_text());P=json.loads((R/'cad/parameters.json').read_text());checks={}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for p,h in j['source_hashes'].items():checks['preserved_'+p]=sha(ROOT/p)==h
native=R/'cad/transom_endpoint_t12.FCStd';checks['native_no_untransferred_edits']=sha(native)==j['native_sha256']
d=A.openDocument(str(native));obs=[o for o in d.Objects if hasattr(o,'Role')];by={o.Label.replace(' ','_'):o for o in obs}
checks['all_native_shapes_valid']=all(o.Shape.isValid()and o.Shape.Volume>0 for o in obs)
solids=[s for o in obs if o.Role not in('glazing','axes')for s in o.Shape.Solids];step=Part.read(str(R/'cad/transom_endpoint_t12.step'));compound=Part.makeCompound(solids)
center=lambda s:sum((z.CenterOfMass*z.Volume for z in s.Solids),A.Vector())/s.Volume
bounds=lambda s:[getattr(s.BoundBox,k)for k in ['XMin','XMax','YMin','YMax','ZMin','ZMax']]
checks['STEP_valid_solid_count']=step.isValid()and len(step.Solids)==len(solids)
checks['STEP_volume_matches']=abs(step.Volume-compound.Volume)/compound.Volume<1e-6
checks['STEP_center_matches']=(center(step)-center(compound)).Length<1e-4
checks['STEP_bounds_match']=max(abs(a-b)for a,b in zip(bounds(step),bounds(compound)))<1e-4
for name in ['LIMIT_A','LIMIT_B']:
 ex=Part.read(str(R/'cad'/(name+'_mount_reference.step')));parts=[o.Shape for o in obs if o.Name.startswith(name)]
 checks[name+'_reference_STEP']=ex.isValid()and abs(ex.Volume-sum(s.Volume for s in parts))<.001
flat=Part.read(str(R/'print/Shared_limit_carrier.step'));mesh=Mesh.Mesh(str(R/'print/Shared_limit_carrier.stl'))
checks['saddle_STEP_one_valid_solid']=flat.isValid()and len(flat.Solids)==1
checks['saddle_mesh_closed']=mesh.isSolid()
checks['saddle_mesh_volume']=abs(mesh.Volume-flat.Volume)/flat.Volume<.005
checks['saddle_print_dimensions']=max(abs(a-b)for a,b in zip([mesh.BoundBox.XLength,mesh.BoundBox.YLength,mesh.BoundBox.ZLength],P['saddle_print_dimensions_mm']))<.01
pr=flat.copy();pr.rotate(A.Vector(),A.Vector(1,0,0),90);pr.translate(A.Vector(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin))
checks['print_rotated_master_bounds']=max(abs(a-b)for a,b in zip(bounds(pr),bounds(mesh)))<.01
checks['saddle_print_origin']=abs(mesh.BoundBox.ZMin)<1e-6 and abs(mesh.BoundBox.XMin)<1e-6 and abs(mesh.BoundBox.YMin)<1e-6
checks['200mm_bed']=mesh.BoundBox.XLength+10<200 and mesh.BoundBox.YLength+10<200
checks['one_shared_print']=P['saddle_print_quantity']==1
actual=by['LIMIT_shared_ASA_carrier'].Shape
checks['installed_carrier_matches_print_master']=flat.cut(actual).Volume+actual.cut(flat).Volume<.005
# Independent cover reconstruction: no new mounting holes or lead ports.
V=A.Vector
cover=Part.makeBox(5,67.5,235,V(-66,.5,-135)).fuse(Part.makeBox(5,51,65,V(-66,.5,100))).cut(Part.makeCylinder(11.25,7,V(-67,26,140),V(1,0,0))).removeSplitter()
checks['existing_cover_has_no_added_holes']=cover.cut(by['Carrier_flange_left'].Shape).Volume+by['Carrier_flange_left'].Shape.cut(cover).Volume<.005
raw=Part.read(str(R/'research/McMaster-88715T713.step'))
checks['unmodified_supplier_clamp_body_volume']=abs(raw.Solids[0].Volume-by['LIMIT_steel_edge_clamp'].Shape.Volume)<.001
checks['unmodified_supplier_clamp_screw_volume']=abs(raw.Solids[1].Volume-by['LIMIT_edge_clamp_screw'].Shape.Volume)<.001
checks['clamp_jaw_contacts_cover']=by['LIMIT_steel_edge_clamp'].Shape.distToShape(cover)[0]<.02
checks['clamp_screw_contacts_cover']=by['LIMIT_edge_clamp_screw'].Shape.distToShape(cover)[0]<.02
checks['individual_adjustment_slots']=P['individual_switch_adjustment_mm']==[-2,2]
# Every inherited drive/housing/adapter component must survive with its correct
# nominal world pose. Site cover, shaft and crank references are intentional changes.
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
pose=solve(P,P['nominal_crank_angle_deg']);a=A.Vector(*pose['A']);rot=A.Rotation(A.Vector(1,0,0),pose['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
srcdir=ROOT/'controls/thread-m5/encoder';D=json.loads((srcdir/'model_data.json').read_text());meta={x['name']:x for x in D['parts']};lookup={re.sub(r'[^A-Za-z0-9_]','_',n):n for n in meta};src=A.openDocument(str(srcdir/'cad/installed_pickup.FCStd'))
inherited=[]
for ob in src.Objects:
 n=lookup.get(ob.Name)
 if not n or n in('Cross_shaft','Carrier_flange_left','Carrier_web'):continue
 expected=ob.Shape.copy()
 if meta[n]['group']in('housing','adapter','follower','spring'):expected.Placement=nom.multiply(expected.Placement)
 actual=by[n].Shape
 inherited.append((n,abs(expected.Volume-actual.Volume)<.001 and(center(expected)-center(actual)).Length<1e-5 and max(abs(x-y)for x,y in zip(bounds(expected),bounds(actual)))<1e-5))
checks['all_inherited_component_geometry_and_poses_match']=bool(inherited)and all(v for n,v in inherited)
checks['no_new_metal_extension_or_standoffs']=not any('standoff'in n.lower()or'extension'in n.lower()for n in by)
checks.update(j['checks']);checks['source_build_passed']=j['passed']
r=dict(revision='T12',passed=all(checks.values()),checks=checks,check_count=len(checks),inherited_components_checked=len(inherited),physical_validation=False,native_sha256=sha(native),scope='Native/STEP/print fidelity, preserved drive geometry and sampled nominal clearances. Does not qualify actual endpoint angles, print creep or stopping margin.')
(R/'output/export_verification.json').write_text(json.dumps(r,indent=2)+'\n');print(len(checks),'checks:',r['passed'],'inherited:',len(inherited));print('Failures',[k for k,v in checks.items()if not v]);assert r['passed']
