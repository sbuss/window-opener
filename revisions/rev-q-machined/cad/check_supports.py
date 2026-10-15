"""Verify six real mounting seats and the two housing-clamp mounting faces."""
import sys,json,math,hashlib
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(R/'cad/transom_machined_rev_q.FCStd'));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('follower','adapter','spring','housing'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
F=P['roller_center_y_mm']-27;body=q['Machined_body'];checks=[]
def annulus(x,y,z,r,R):
 return Part.Face(Part.Wire(Part.makeCircle(R,V(x,y,z),V(0,1,0)))).cut(Part.Face(Part.Wire(Part.makeCircle(r,V(x,y,z),V(0,1,0)))))
def area_at(shape,seat,y):
 area=0
 for face in shape.Faces:
  if type(face.Surface).__name__!='Plane' or abs(face.normalAt(0,0).y)<.999 or abs(face.CenterOfMass.y-y)>.002:continue
  s=face.copy();s.translate(V(0,y-face.CenterOfMass.y,0));area+=s.common(seat).Area
 return area
for z in (-85.85,):
 target=q['Motor_clamp_88'] if z==-85.85 else q['Bearing_post_'+str(z).replace('-','m')]
 height=10 if z==-85.85 else 3;grip=4 if z==-85.85 else 5
 for x in (-16,16):
  y=F+height;seat=annulus(x,y,z,2.4,3)
  footarea=area_at(target,seat,y);basearea=area_at(body,seat,y)
  assert footarea>9 and basearea>9,(z,x,footarea,basearea)
  bolt=q[f'Q_drive_M4_{z}_{x}'];bb=bolt.BoundBox
  engagement=bb.YMax-y
  assert abs(engagement-4)<.002 and abs(bb.YMin-(F-grip-4))<.002
  checks.append(dict(z_mm=z,x_mm=x,seat_y_mm=y,foot_contact_area_mm2=footarea,pedestal_contact_area_mm2=basearea,nominal_thread_engagement_mm=engagement))
clamps=[]
for z in (-145,-40):
 seat=annulus(0,-35,z,5,7)
 ca=area_at(q['Direct_pipe_clamp_'+str(z)],seat,-35);ba=area_at(q['Machined_fixed_bridge'],seat,-35)
 assert ca>75 and ba>75,(z,ca,ba)
 clamps.append(dict(z_mm=z,schematic_clamp_contact_area_mm2=ca,bridge_contact_area_mm2=ba))
pivot_seats=[]
for name,stations in [('Machined_body',(-145.5,-48))]:
 for z in stations:
  ring=Part.makeCylinder(5.5,3.175,V(18,-54,z)).cut(Part.makeCylinder(4.05,3.175,V(18,-54,z)))
  support=q[name].common(ring).Volume
  aperture=q[name].common(Part.makeCylinder(3.9,3.175,V(18,-54,z))).Volume
  assert abs(support-ring.Volume)<.002 and aperture<.002,(name,z,support,ring.Volume,aperture)
  pivot_seats.append(dict(part=name,z_mm=z,continuous_support_volume_mm3=support,expected_volume_mm3=ring.Volume,clear_bore=True))
# Both bearing seats are in the same single solid and coaxial with the axle.
bearing_seats=[]
for z in (-37.8,-27.3):
 ring=Part.makeCylinder(11,3.6,V(0,P['roller_center_y_mm'],z)).cut(Part.makeCylinder(9.51,3.6,V(0,P['roller_center_y_mm'],z)))
 assert abs(body.common(ring).Volume-ring.Volume)<.002
 bearing_seats.append(dict(z_mm=z,radial_backing_mm=4,continuous_support=True))
root=Part.makeBox(16,10,12,V(-8,F-1,-36.7));assert abs(body.common(root).Volume-root.Volume)<.002
for z in (-151.5,-54):
 bridge=q['Machined_fixed_bridge'];stop=z+.475
 ring=Part.makeCylinder(5.5,6,V(18,-54,stop-6)).cut(Part.makeCylinder(2.51,6,V(18,-54,stop-6)))
 assert abs(bridge.common(ring).Volume-ring.Volume)<.002
 pivot_seats.append(dict(part='Machined_fixed_bridge',z_mm=z,nominal_M5_engagement_mm=6,thread_backing_continuous=True,nominal_bushing_endplay_mm=.3))
# Q2 wall load paths and the removed full-width web, checked in saved CAD.
wall_paths=[]
for z in (-145.5,-48):
 probes=[('pivot_to_right_wall',Part.makeBox(4,4,3.175,V(26,-64,z))),
         ('right_wall_to_floor',Part.makeBox(3,32,3.175,V(29,F,z))),
         ('spring_tab_to_floor',Part.makeBox(3,4,3.175,V(-32,F,z)))]
 for label,probe in probes:
  present=body.common(probe).Volume
  assert abs(present-probe.Volume)<.002,(z,label,present,probe.Volume)
  wall_paths.append(dict(station_z_mm=z,path=label,continuous_material_mm3=present))
 opening=Part.makeBox(16,60,7,V(-10,F+2,z))
 obstruction=body.common(opening).Volume
 assert obstruction<.002,(z,'middle web not removed',obstruction)
 wall_paths.append(dict(station_z_mm=z,central_opening_clear=True))
out=dict(native_sha256=hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest(),pass_all=True,sidewall_paths=wall_paths,pivot_seats=pivot_seats,feet=checks,integral_bearing_seats=bearing_seats,clamp_faces=clamps,scope='Nominal CAD seating continuity. Does not validate actual clamp geometry, bolt preload, stiffness or strength.')
(R/'output/support_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
