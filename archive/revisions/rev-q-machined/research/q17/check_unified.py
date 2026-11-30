"""Q17 positive skin witnesses,localized sweep and single-entry fit checks."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[2];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18)
a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
native=R/'cad/transom_machined_rev_q.FCStd';d=A.openDocument(str(native));q={}
for o in d.Objects:
    if 'Role' not in o.PropertiesList:continue
    sh=o.Shape.copy()
    if o.Role in ('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
    q[o.Label.replace(' ','_')]=sh
body=q['Machined_body'];S=V(18,-54,0)
assert not any(n.startswith('Cable_gland') for n in q)
assert len([n for n in q if n=='Conduit_entry_fitting'])==1
skin=[]
for z in (-151.5,-54):
    for x,width in [(-37.9,4.8),(31.01,1.9)]:
        probe=Part.makeBox(width,20,.4,V(x,-79,z+3.5))
        actual=body.common(probe).Volume
        assert abs(actual-probe.Volume)<.005,(z,x,actual,probe.Volume)
        skin.append(dict(station_z_mm=z,x_mm=x,witness_volume_mm3=actual,required_mm3=probe.Volume))
collisions=[];samples=[]
for ang in [-2+i*.25 for i in range(45)]:
    sh=body.copy();sh.rotate(S,V(0,0,1),ang)
    for n in ('Machined_front_drop','Machined_rear_drop'):
        overlap=sh.common(q[n]).Volume
        if overlap>.05:collisions.append([ang,n,overlap])
    samples.append(ang)
assert not collisions,collisions
f=q['Conduit_entry_fitting'];nut=q['Conduit_entry_locknut'];seal=q['Conduit_entry_seal']
assert body.common(f).Volume<.01 and body.common(nut).Volume<.01
assert abs(nut.BoundBox.ZMin+160.5)<.001
assert abs(nut.BoundBox.ZMax+157)<.001
assert abs(f.BoundBox.ZMax+154)<.001
motor=q['GM37_motor_envelope'];gap=f.distToShape(motor)[0]
assert gap>1
tool=Part.makeCylinder(14,4.5,V(0,-100,-160.5)).cut(Part.makeCylinder(8.3,4.5,V(0,-100,-160.5)))
assert tool.common(body).Volume<.01
# Ordinary panel tolerance plus stated INCOMING acceptance bands,not supplier guarantees.
thread=(10.75,11.25);seal_band=(.8,1.5);panel=(3-.127,3+.127);nut_band=(3.4,3.6)
projection=[thread[0]-seal_band[1]-panel[1]-nut_band[1],thread[1]-seal_band[0]-panel[0]-nut_band[0]]
assert projection[0]>.5+1.5 # half-mm total thread breaks plus at least one full pitch
tip_max=-163.5-seal_band[0]+thread[1]
rear_gap=motor.BoundBox.ZMin-tip_max
assert rear_gap>.5
out=dict(revision='Q17',native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),
         calculated_geometry_pass=True,physical_validation=False,skin_witnesses=skin,
         blind_pocket_skin_nominal_mm=2,bracket_release_samples_deg=samples,
         bracket_collisions=collisions,one_mechanism_entry=True,
         conduit=dict(hole_mm=16.5,pocket_mm=30,land_mm=3,fitting_motor_nominal_gap_mm=gap,
         nominal_thread_beyond_nut_mm=3,purchased_acceptance_mm=dict(thread=thread,compressed_seal=seal_band,nut=nut_band),
         tip_projection_range_mm=projection,tip_to_motor_axial_min_mm=rear_gap,
         inward_socket_od_mm=28,thread_break_allowance_mm=.5,
         scope='Incoming dimensions are acceptance requirements,not measured or published tolerance guarantees. Install before motor;inspectfreewirepath.'),
         current_limitations=['conduit whole-route swept clearance and restoring force require installation measurement','no hot-system or supplier manufacturing acceptance'],
         scope='Closed sidewall positive geometry and45nominal carriage release poses;not FEA,manufacturingapproval or physical flex-loop validation')
(R/'output/unified_system_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
