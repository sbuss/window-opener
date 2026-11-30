"""Check the same deforming cable envelope used by the T13 browser."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(R/'cad'));from flex import bend
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());V=A.Vector;C=V(0,26,140);AX=V(1,0,0)
D=json.loads((R/'output/model_data.json').read_text());meta={p['name']:p for p in D['parts']}
rod=lambda a,b,r:Part.makeCylinder(r,(b-a).Length,a,(b-a).normalize())
pts=[V(*p)for p in P['limit_service_loop_points']]
raw=Part.makeCompound([rod(a,b,P['limit_service_loop_radius_mm'])for a,b in zip(pts,pts[1:])])
d=A.openDocument(str(R/'cad/transom_endpoint_t13.FCStd'))
by={o.Name:o for o in d.Objects if hasattr(o,'Role')}
def frame(theta):
 p=solve(P,theta);a=V(*p['A']);rr=A.Rotation(AX,p['housing_angle_deg']);return A.Placement(a-rr.multVec(a),rr)
nom=frame(P['nominal_crank_angle_deg']);hits=[];poses=[]
def overlap(a,b):return all(min(getattr(a.BoundBox,k+'Max'),getattr(b.BoundBox,k+'Max'))-max(getattr(a.BoundBox,k+'Min'),getattr(b.BoundBox,k+'Min'))>1e-6 for k in 'XYZ')
for theta in range(-68,49,2):
 if theta%20==0:print('Flex pose',theta,flush=True)
 wire=bend(raw,theta,P);poses.append(theta)
 for n,o in by.items():
  if o.Role in('wiring','limit_flex','glazing','axes','dynamic'):continue
  shape=o.Shape.copy()
  if o.BarMoving or o.Role=='limit_actuator':shape.rotate(C,AX,-theta+P['nominal_crank_angle_deg'])
  elif o.Role in('housing','adapter','follower','spring'):shape.Placement=frame(theta).multiply(nom.inverse()).multiply(shape.Placement)
  if not overlap(wire,shape):continue
  volume=wire.common(shape).Volume
  if volume>.01:hits.append(dict(angle=theta,part=n,overlap_mm3=volume))
 # Non-neighboring portions of the shared cable must not cross themselves.
 for i,first in enumerate(wire.Solids):
  for k,second in enumerate(wire.Solids):
   if k<=i+1 or not overlap(first,second):continue
   volume=first.common(second).Volume
   if volume>.01:hits.append(dict(angle=theta,part='self_'+str(i)+'_'+str(k),overlap_mm3=volume))
 # Existing pin/lead screw are solved, rather than frozen at their native pose.
 po=solve(P,theta);b=V(*po['B'])
 for n,shape in [('pin',Part.makeCylinder(5,40,V(-20,b.y,b.z),AX)),('lead_screw',rod(frame(theta).multVec(V(0,0,P['pulley_width']/2)),b,6.35))]:
  if overlap(wire,shape):
   volume=wire.common(shape).Volume
   if volume>.01:hits.append(dict(angle=theta,part=n,overlap_mm3=volume))
report=dict(passed=not hits,poses=poses,collisions=hits,radius_mm=P['limit_service_loop_radius_mm'],scope='Sampled deforming cable envelope only; flexible leads, bend dressing and cycle life require installation testing. OEM lead bundles intentionally join this shared envelope.')
(R/'output/service_loop_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report));assert report['passed']
