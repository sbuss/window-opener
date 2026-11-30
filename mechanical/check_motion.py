"""Sample the new ASA parts against retained interfaces during release/travel."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parent;V=A.Vector
sys.path.insert(0,str(R));from boolean_checks import common_volume
P=json.loads((R/'cad/parameters.json').read_text());D=json.loads((R/'output/model_data.json').read_text());meta={q['name']:q for q in D['parts']};J=json.loads((R/'output/build_report.json').read_text())
sys.path.insert(0,str(R/'cad'));from kinematics import solve
po=solve(P,18);a=V(*po['A']);rot=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(R/'cad/assembly.FCStd'));shapes={}
for o in d.Objects:
 n=o.Label.replace(' ','_')
 if n not in meta:continue
 sh=o.Shape.copy()
 if meta[n]['group']in('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 shapes[n]=sh
H=V(*P['rear_hinge_axis_mm']);SX,SZ=P['drawbolt_xz_mm'];SEAT=P['spring_ledge_under_y_mm']
def release(n,angle):
 s=shapes[n].copy();m=meta[n]
 if n=='Front_compression_spring':
  top=V(SX,P['spring_upper_y_mm'],SZ)
  t=math.radians(angle);dy=top.y-H.y;dz=top.z-H.z
  top=V(SX,H.y+dy*math.cos(t)-dz*math.sin(t),H.z+dy*math.sin(t)+dz*math.cos(t))
  base=V(SX,P['spring_base_y_mm'],SZ);delta=top-base;length=delta.Length;delta.normalize()
  env=Part.makeCylinder(P['compression_spring_od_mm']/2,length+.2,base-delta*.1,delta).cut(Part.makeCylinder(P['compression_spring_id_mm']/2,length+.2,base-delta*.1,delta))
  # The flexible end coils seat on different planes;clip only at those seats.
  env=env.cut(Part.makeBox(20,10,20,V(SX-10,base.y-10,SZ-10)))
  cap=Part.makeBox(20,10,20,V(SX-10,P['spring_upper_y_mm'],SZ-10));cap.rotate(H,V(1,0,0),angle)
  return env.cut(cap)
 if n=='Spring_guide_sleeve':
  t=math.radians(angle);g=P['spring_base_y_mm']+.05;yy=H.y+(g-H.y)*math.cos(t)-(SZ-H.z)*math.sin(t);delta=g-yy
  s.rotate(H,V(1,0,0),angle);s.translate(V(0,delta,delta*math.tan(t)));return s
 if m.get('spring_moving'):s.rotate(H,V(1,0,0),angle)
 return s

def bbox(a,b):
 x=a.BoundBox;y=b.BoundBox
 return all(min(getattr(x,k+'Max'),getattr(y,k+'Max'))-max(getattr(x,k+'Min'),getattr(y,k+'Min'))>1e-6 for k in('X','Y','Z'))
new=J['custom_parts'];internal=[n for n in shapes if meta[n]['group']in('housing','adapter','follower','spring')]
releases=[-.2,-.1,0,.1,.2,.3];hits=[];pairs=0;minimums={};sensor_corridor_hits=[]
for ang in releases:
 print('RELEASE_POSE',ang,flush=True)
 posed={n:release(n,ang)for n in internal}
 face=posed['Hall_sensor_body'].BoundBox
 corridor=Part.makeBox(face.XLength+1,face.YLength+1,max(.01,-14.01-face.ZMax),V(face.XMin-.5,face.YMin-.5,face.ZMax))
 for n in ('Spring_bolt','Spring_guide_sleeve','Spring_base_washer','Spring_head_washer','Spring_anchor_washer','Spring_anchor_nut','Front_compression_spring'):
  if n in posed and bbox(corridor,posed[n]) and common_volume(corridor,posed[n])>.001:sensor_corridor_hits.append(dict(release_deg=ang,part=n))
 for n in new:
  for m in internal:
   if m==n or m in new and m<n:continue
   if {n,m}=={'Stealth_tire','Existing_pulley'}:continue # intended compliant tire contact;bounded separately below
   # Equal rigid transforms preserve the already checked nominal intersection.
   if meta[n].get('spring_moving')==meta[m].get('spring_moving')and m not in('Front_compression_spring','Spring_guide_sleeve') and n not in('Front_compression_spring','Spring_guide_sleeve'):continue
   if not bbox(posed[n],posed[m]):continue
   pairs+=1;vol=common_volume(posed[n],posed[m])
   if vol>.025:hits.append(dict(release_deg=ang,a=n,b=m,volume_mm3=vol))
 for n,m in [('Hall_sensor_body','N801_magnet_2'),('ASA_Roof_bridge','Stock_front_plate'),('ASA_Roof_bridge','PM37_motor_envelope'),('Spring_bolt','Stock_bearing_cartridge'),('Spring_bolt','Stock_aluminum_coupler'),('Stock_front_straight','Existing_worm_collar')]:
  if n not in posed or m not in posed:continue
  key=n+' / '+m;gap=posed[n].distToShape(posed[m])[0];minimums[key]=min(gap,minimums.get(key,1e9))
# Pulley and magnets turn continuously:check their complete swept volumes
# at every sampled release,not merely the eight illustrated magnet positions.
mag_sweep=Part.makeCylinder(P['pickup_radius_mm']+2.1,2.3,V(0,0,-14.21),V(0,0,1)).cut(Part.makeCylinder(P['pickup_radius_mm']-2.1,2.3,V(0,0,-14.21),V(0,0,1)))
sweep_hits=[]
for ang in releases:
 for n in new:
  if n.startswith('N801_'):continue
  sh=release(n,ang)
  if bbox(sh,mag_sweep):
   volume=common_volume(sh,mag_sweep)
   if volume>.025:sweep_hits.append(dict(release_deg=ang,part=n,volume_mm3=volume))
minimums['Spring_bolt / full_magnet_sweep_with_allowance']=min(release('Spring_bolt',ang).distToShape(mag_sweep)[0]for ang in releases)
# Fixed reference roof/frame and rotating linkage are outside the head; test
# the actual posed solids instead of assuming neutral clearance implies travel.
static=[n for n in shapes if meta[n]['group']not in('housing','adapter','follower','spring','glazing','axes','rejected','limit_actuator','limit_flex')]
angles=list(range(-68,49,4));sitehits=[];site_pairs=0
for theta in angles:
 print('LINKAGE_POSE',theta,flush=True)
 s=solve(P,theta);p=V(*s['A']);r=A.Rotation(V(1,0,0),s['housing_angle_deg']);placement=A.Placement(p-r.multVec(p),r)
 posed_static={}
 for m in static:
  other=shapes[m].copy()
  if meta[m].get('arm_moving'):other.rotate(V(0,P['cross_shaft_y'],P['cross_shaft_z']),V(1,0,0),18-theta)
  posed_static[m]=other
 for rel in[-.2,0,.3]:
  for n in new:
   sh=release(n,rel);sh.Placement=placement.multiply(sh.Placement)
   for m,other in posed_static.items():
    if not bbox(sh,other):continue
    site_pairs+=1;vol=common_volume(sh,other)
    if vol>.025:sitehits.append(dict(angle_deg=theta,release_deg=rel,a=n,b=m,volume_mm3=vol))
rubber=[]
for ang in releases:
 t=math.radians(ang);cy=H.y+(-88.05-H.y)*math.cos(t)-(P['wheel_center_z_mm']-H.z)*math.sin(t)
 rubber.append(dict(release_deg=ang,geometric_compression_mm=63+25.4-abs(cy)))
assert max(q['geometric_compression_mm']for q in rubber)<1.5
report=dict(rubber_contact= rubber,tire_compression_screen_assumption_mm=1.5,rubber_contact_physical_validation=False,native_sha256=J['native_sha256'],passed=not hits and not sitehits and not sweep_hits and not sensor_corridor_hits,sensor_to_magnet_corridor_obstructions=sensor_corridor_hits,release_samples_deg=releases,linkage_angles_deg=angles,combined_linkage_release_poses=len(angles)*3,internal_exact_pair_tests=pairs,site_exact_pair_tests=site_pairs,internal_collisions=hits,site_collisions=sitehits,magnet_sweep_collisions=sweep_hits,minimum_sampled_distances_mm=minimums,scope='Changed ASA and stock strap/spring hardware;full magnet annulus includes0.1mm radial/0.2mm rearward allowance against retained stock/site shapes; Housing-edge Hall sensor,three lead envelopes and bare-magnet setup included; original T13 limit motion/service-loop checks retained. Sampled context endpoints remain unmeasured.')
(R/'output/motion_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True);assert report['passed']
