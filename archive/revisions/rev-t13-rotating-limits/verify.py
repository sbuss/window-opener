"""Independent native/STEP/STL and preserved-component checks for compact limits."""
from pathlib import Path
import sys,json,hashlib,re,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,Mesh
R=Path(__file__).resolve().parent;ROOT=R.parents[1];j=json.loads((R/'output/build_report.json').read_text());P=json.loads((R/'cad/parameters.json').read_text());checks={}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for p,h in j['source_hashes'].items():checks['preserved_'+p]=sha(ROOT/p)==h
native=R/'cad/transom_endpoint_t13.FCStd';checks['native_no_untransferred_edits']=sha(native)==j['native_sha256']
d=A.openDocument(str(native));obs=[o for o in d.Objects if hasattr(o,'Role')];by={o.Label.replace(' ','_'):o for o in obs}
checks['all_native_shapes_valid']=all(o.Shape.isValid()and o.Shape.Volume>0 for o in obs)
solids=[s for o in obs if o.Role not in('glazing','axes')for s in o.Shape.Solids];step=Part.read(str(R/'cad/transom_endpoint_t13.step'));compound=Part.makeCompound(solids)
center=lambda s:sum((z.CenterOfMass*z.Volume for z in s.Solids),A.Vector())/s.Volume
bounds=lambda s:[getattr(s.BoundBox,k)for k in ['XMin','XMax','YMin','YMax','ZMin','ZMax']]
checks['STEP_valid_solid_count']=step.isValid()and len(step.Solids)==len(solids)
checks['STEP_volume_matches']=abs(step.Volume-compound.Volume)/compound.Volume<1e-6
checks['STEP_center_matches']=(center(step)-center(compound)).Length<1e-4
checks['STEP_bounds_match']=max(abs(a-b)for a,b in zip(bounds(step),bounds(compound)))<1e-4
for name in ['LIMIT_A','LIMIT_B']:
 ex=Part.read(str(R/'cad'/(name+'_mount_reference.step')));parts=[o.Shape for o in obs if o.Name.startswith(name)]
 checks[name+'_reference_STEP']=ex.isValid()and abs(ex.Volume-sum(s.Volume for s in parts))<.001
for key in ['A','B']:
 flat=Part.read(str(R/'print'/('Collar_half_'+key+'.step')));mesh=Mesh.Mesh(str(R/'print'/('Collar_half_'+key+'.stl')))
 checks[key+'_print_one_valid_solid']=flat.isValid()and len(flat.Solids)==1
 checks[key+'_print_mesh_closed']=mesh.isSolid()
 checks[key+'_mesh_volume']=abs(mesh.Volume-flat.Volume)/flat.Volume<.005
 pr=flat.copy();pr.rotate(A.Vector(),A.Vector(0,1,0),90);pr.translate(A.Vector(-pr.BoundBox.XMin,-pr.BoundBox.YMin,-pr.BoundBox.ZMin))
 checks[key+'_rotated_print_bounds']=max(abs(a-b)for a,b in zip(bounds(pr),bounds(mesh)))<.01
 checks[key+'_200mm_bed']=mesh.BoundBox.XLength+10<200 and mesh.BoundBox.YLength+10<200
 actual=by['LIMIT_collar_half_'+key].Shape.copy();actual.rotate(A.Vector(0,26,140),A.Vector(1,0,0),P['nominal_crank_angle_deg'])
 checks[key+'_installed_matches_print_master']=flat.cut(actual).Volume+actual.cut(flat).Volume<.005
 shaft=Part.makeCylinder(10.75,420,A.Vector(-210,26,140),A.Vector(1,0,0))
 checks[key+'_nominal_bore_clears_rod']=flat.common(shaft).Volume<.005
checks['two_printed_halves']=len([n for n in by if n.startswith('LIMIT_collar_half_')])==2
# Independent cover reconstruction: no new mounting holes or lead ports.
V=A.Vector
cover=Part.makeBox(5,67.5,235,V(-66,.5,-135)).fuse(Part.makeBox(5,51,65,V(-66,.5,100))).cut(Part.makeCylinder(11.25,7,V(-67,26,140),V(1,0,0))).removeSplitter()
checks['existing_cover_has_no_added_holes']=cover.cut(by['Carrier_flange_left'].Shape).Volume+by['Carrier_flange_left'].Shape.cut(cover).Volume<.005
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
checks['no_stationary_beam_clamp_or_tall_carrier']=not any(n in by for n in ['LIMIT_steel_edge_clamp','LIMIT_shared_ASA_carrier'])
checks.update(j['checks']);checks['source_build_passed']=j['passed']
r=dict(revision='T13',passed=all(checks.values()),checks=checks,check_count=len(checks),inherited_components_checked=len(inherited),physical_validation=False,native_sha256=sha(native),scope='Native/STEP/print fidelity, preserved drive geometry and sampled nominal clearances. Does not qualify actual roof clearance, endpoint angles, clamp creep, cable fatigue or stopping margin.')
(R/'output/export_verification.json').write_text(json.dumps(r,indent=2)+'\n');print(len(checks),'checks:',r['passed'],'inherited:',len(inherited));print('Failures',[k for k,v in checks.items()if not v]);assert r['passed']
