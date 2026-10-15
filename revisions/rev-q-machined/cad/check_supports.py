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
  assert abs(engagement-6)<.002 and abs(bb.YMin-(F-grip-4))<.002
  checks.append(dict(z_mm=z,x_mm=x,seat_y_mm=y,foot_contact_area_mm2=footarea,pedestal_contact_area_mm2=basearea,nominal_thread_engagement_mm=engagement))
clamps=[]
for z in P['clamp_centres_z_mm']:
 seat=annulus(0,-25.4,z,6.05,7)
 clamp=q['Direct_pipe_clamp_'+str(z)];drop=q['Machined_rear_drop'];shim=q['Rear_drop_alignment_shim']
 areas=[area_at(clamp,seat,-25.4),area_at(shim,seat,-25.4),area_at(shim,annulus(0,-25.9,z,6.05,7),-25.9),area_at(drop,annulus(0,-25.9,z,6.05,7),-25.9)]
 expected=math.pi*(7**2-6.05**2)
 assert all(abs(a-expected)<.002 for a in areas),areas
 bolt=q['Q_clamp_bolt_'+str(z)];headseat=annulus(0,-30.45,z,6.05,7.10)
 assert area_at(drop,headseat,-30.45)>40 and area_at(bolt,headseat,-30.45)>40
 clamps.append(dict(z_mm=z,nominal_shim_mm=.5,four_contact_areas_mm2=areas,minimum_hex_head_seat_area_mm2=area_at(drop,headseat,-30.45),bolt_clearance_diameter_mm=12,alignment_adjustment_lateral_mm=1.0))
# No longitudinal bridge is present;each drop reaches exactly one fixed pivot.
assert 'Machined_fixed_bridge' not in q
frontdrop=q['Machined_front_drop'];reardrop=q['Machined_rear_drop']
assert len(frontdrop.Solids)==len(reardrop.Solids)==1
assert frontdrop.BoundBox.ZMin>-66 and reardrop.BoundBox.ZMax<-137
assert frontdrop.distToShape(reardrop)[0]>60
# Lower-leg capture:upper finger and lowerpressureplate touch opposing faces of one leg.
front=[];cz=P['front_capture_z_mm'];bridge=q['Machined_front_drop'];keeper=q['Front_capture_keeper'];w=P['existing_yoke_strip_width_mm'];bx=P['keeper_bolt_x_mm'];jz=P['jaw_bolt_z_mm']
for y,part in [(-26,keeper),(-30,bridge)]:
 land=Part.Face(Part.makePolygon([V(-w/2,y,cz-11),V(w/2,y,cz-11),V(w/2,y,cz+11),V(-w/2,y,cz+11),V(-w/2,y,cz-11)]))
 oldarea=area_at(q['Existing_cover_flange_-1'],land,y);newarea=area_at(part,land,y)
 assert abs(oldarea-w*22)<.002 and abs(newarea-w*22)<.002,(y,oldarea,newarea)
 front.append(dict(y_mm=y,opposed_contact_area_mm2=newarea,existing_contact_area_mm2=oldarea,single_lower_leg_only=True))
for x in (-bx,bx):
 bolt=q['Front_capture_M4_'+str(int(x))];headseat=annulus(x,-36,jz,2.4,3.5)
 assert area_at(bridge,headseat,-36)>20 and area_at(bolt,headseat,-36)>20
 nut=q['Front_capture_nut_'+str(int(x))];insertion=bolt.BoundBox.YMax-nut.BoundBox.YMax;assert abs(insertion-2.8)<.002
 assert area_at(keeper,annulus(x,-22,jz,2.4,3.5),-22)>20 and area_at(nut,annulus(x,-22,jz,2.4,3.5),-22)>20
 front.append(dict(x_mm=x,nominal_M4_tip_beyond_nut_mm=insertion,bolt_head_seated=True,full_yoke_wrap=False))
assert not any(n.startswith('Front_capture_spacer_') for n in q)
collar=q['Existing_worm_head_casting']
finger_gap=keeper.distToShape(collar)[0];bolt_gap=min(q['Front_capture_M4_'+str(int(x))].distToShape(collar)[0] for x in (-bx,bx))
assert finger_gap>.99 and bolt_gap>4
front.append(dict(upper_jaw_to_collar_gap_mm=finger_gap,bolt_to_collar_gap_mm=bolt_gap,lower_gap_finger_thickness_mm=4,physical_gap_is_unmeasured=True))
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
 name='Machined_rear_drop' if z<-100 else 'Machined_front_drop';bridge=q[name];stop=z+.475
 ring=Part.makeCylinder(5.5,6,V(18,-54,stop-6)).cut(Part.makeCylinder(2.51,6,V(18,-54,stop-6)))
 assert abs(bridge.common(ring).Volume-ring.Volume)<.002
 pivot_seats.append(dict(part=name,z_mm=z,nominal_M5_engagement_mm=6,thread_backing_continuous=True,nominal_bushing_endplay_mm=.3))
# Q2 wall load paths and the removed full-width web, checked in saved CAD.
wall_paths=[]
for z in (-145.5,-48):
 probes=[('pivot_to_right_wall',Part.makeBox(4,4,3.175,V(26,-64,z))),
         ('right_wall_to_floor',Part.makeBox(3,32,3.175,V(29,F,z)))]
 for label,probe in probes:
  present=body.common(probe).Volume
  assert abs(present-probe.Volume)<.002,(z,label,present,probe.Volume)
  wall_paths.append(dict(station_z_mm=z,path=label,continuous_material_mm3=present))
 opening=Part.makeBox(16,60,7,V(-10,F+2,z))
 obstruction=body.common(opening).Volume
 assert obstruction<.002,(z,'middle web not removed',obstruction)
 wall_paths.append(dict(station_z_mm=z,central_opening_clear=True))
for station,off in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
 E=station+off;x,y=P['spring_moving_xy_mm']
 probe=Part.makeBox(8,2,2,V(x-4,F-.5,E-1))
 assert abs(body.common(probe).Volume-probe.Volume)<.002
 wall_paths.append(dict(station_z_mm=E,path='single_holed_plate_to_floor',continuous_material_mm3=probe.Volume))
out=dict(native_sha256=hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest(),pass_all=True,front_capture=front,sidewall_paths=wall_paths,pivot_seats=pivot_seats,feet=checks,integral_bearing_seats=bearing_seats,clamp_faces=clamps,scope='Nominal CAD seating continuity. Does not validate actual clamp geometry, bolt preload, stiffness or strength.')
(R/'output/support_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
