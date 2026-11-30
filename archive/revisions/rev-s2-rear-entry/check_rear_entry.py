"""Regression:rear-facing metal-mounted entry,clear print and internal wire route.
CAD route is a conservative7mm bundle envelope,not a supplied harness or a
validation of external flexible-conduit bend stiffness/strain relief.
"""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent
if len(sys.argv)>1:R=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(R/'cad'));from geometry import V,rod,pitch
ROOT=R.parents[1];sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());d=json.loads((R/'output/model_data.json').read_text())
f=next(q for q in d['parts'] if q['name']=='Conduit_entry_fitting')
assert max(v[2] for v in f['vertices'])<-150,'Conduit entry is at the wheel end,not rear.'
native=R/'cad/transom_hybrid_rev_s2.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest()
p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
doc=A.openDocument(str(native));parts=[]
for ob in doc.Objects:
 if 'Role' not in ob.PropertiesList:continue
 sh=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 parts.append(dict(name=ob.Label.replace(' ','_'),shape=sh,role=ob.Role,moving=ob.SpringMoving))
by={q['name']:q['shape'] for q in parts}
# Whole lower front wall at former port center must now be solid.
assert by['S_printed_shell'].isInside(V(0,-100,32.5),1e-6,False)
port=Part.makeCylinder(8.1,10,V(-16,-94,-169),V(0,0,1))
assert by['S_metal_base'].common(port).Volume<.001
cover_clear=Part.makeCylinder(13.4,5,V(-16,-94,-171.5),V(0,0,1))
assert by['S_printed_shell'].common(cover_clear).Volume<.001
projection=by['Conduit_entry_fitting'].BoundBox.ZMax-by['Conduit_entry_locknut'].BoundBox.ZMax
assert abs(projection-(11-1.5-P['base_thickness_mm']-3.5))<1e-5 and projection>1
#7mm envelope accepts ten max-OD3051 wires in3/4/3 hex packing.
# Datasheet minimum10x1.6256=16.256mm per wire;R21 bundle minus
#3.5mm envelope radius gives17.5mm worst inner-wire radius.
points=[(-16,-94,-195),(-16,-94,-164)]
Rbend=21.;turn=math.pi/6
for i in range(1,25):
 t=turn*i/24;points.append((-37+Rbend*math.cos(t),-94,-164+Rbend*math.sin(t)))
end=points[-1];cc=(end[0]+Rbend*math.cos(turn),end[2]+Rbend*math.sin(turn))
for i in range(1,25):
 t=turn*(1-i/24);points.append((cc[0]-Rbend*math.cos(t),-94,cc[1]-Rbend*math.sin(t)))
points.append((points[-1][0],-94,-110))
assert 21-3.5-(.062+.002)*25.4/2>10*(.062+.002)*25.4
assert 4*(.062+.002)*25.4<7
r=3.5
segments=[rod(a,b,r) for a,b in zip(points,points[1:])]
#Sphere joints fill the small chord gaps in the swept envelope conservatively.
segments += [Part.makeSphere(r,V(*p)) for p in points[1:-1]]
route=Part.makeCompound(segments)
hits=[];tests=0
for deg in [-.2]+[i*.1 for i in range(12)]:
 guide=pitch(route,P,deg)
 for q in parts:
  if q['role'] not in ('housing','adapter','follower','spring'):continue
  sh=pitch(q['shape'],P,deg) if q['moving'] else q['shape']
  if not guide.BoundBox.intersect(sh.BoundBox):continue
  tests+=1;common=guide.common(sh);v=0 if common.isNull() else common.Volume
  if v>.05:hits.append(dict(degrees=deg,part=q['name'],volume_mm3=v))
assert not hits,('Wire routing envelope intersects hardware',hits)
out=dict(native_sha256=sha,pass_all=True,entry='rear hinge end',center_xy_mm=[-16,-94],metal_rear_z_mm=-165.5,metal_hole_diameter_mm=16.5,ASA_clearance_diameter_mm=27,nominal_fitting_to_ASA_radial_clearance_mm=1.5,nominal_nut_projection_mm=projection,front_former_port_closed=True,wire_route=dict(envelope_diameter_mm=7,centerline_radius_mm=21,minimum_wire_inside_bend_radius_mm=16.6872,manufacturer_wire_radius_required_mm=16.256,ten_wire_packing_envelope_mm=6.5024,wire_source="https://www.alphawire.com/en/products/wire/hook-up-wire/premium/3051",points_mm=points,release_samples=13,nearby_pair_tests=tests,collisions=hits),physical_wire_routing_tested=False,scope='Exact native geometry and conservative short internal bundle envelope. No external conduit stiffness,connector termination,crimp access,physical print or continuous cable flex-life proof. Install entry/wires before motor;support service slack during shell removal.')
(R/'output/rear_entry_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='wire_route'},indent=2))
