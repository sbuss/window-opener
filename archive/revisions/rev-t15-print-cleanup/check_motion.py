"""Sample the new ASA parts against retained interfaces during release/travel."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1];V=A.Vector
P=json.loads((R/'cad/parameters.json').read_text());D=json.loads((R/'output/model_data.json').read_text());meta={q['name']:q for q in D['parts']};J=json.loads((R/'output/build_report.json').read_text())
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
po=solve(P,18);a=V(*po['A']);rot=A.Rotation(V(1,0,0),po['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(R/'cad/transom_t15.FCStd'));shapes={}
for o in d.Objects:
 n=o.Label.replace(' ','_')
 if n not in meta:continue
 sh=o.Shape.copy()
 if meta[n]['group']in('housing','adapter','follower','spring'):sh.Placement=nom.inverse().multiply(sh.Placement)
 shapes[n]=sh
H=V(*P['rear_hinge_axis_mm']);SX,SZ=P['drawbolt_xz_mm'];SEAT=P['spring_ledge_under_y_mm']
def release(n,angle):
 s=shapes[n].copy();m=meta[n]
 if n in('Spring_top_washer','Front_compression_spring'):
  t=math.radians(angle);yy=H.y+(SEAT-H.y-(SZ-H.z)*math.sin(t))/math.cos(t);top=yy-P['spring_washer_thickness_mm'];bottom=P['spring_bottom_y_mm']
  if n=='Front_compression_spring':return Part.makeCylinder(7.25,top-bottom,V(SX,bottom,SZ),V(0,1,0)).cut(Part.makeCylinder(5.25,top-bottom,V(SX,bottom,SZ),V(0,1,0)))
  s.rotate(V(SX,SEAT,SZ),V(1,0,0),angle);s.translate(V(0,yy-SEAT,0));return s
 if m.get('spring_moving'):s.rotate(H,V(1,0,0),angle)
 return s

def bbox(a,b):
 x=a.BoundBox;y=b.BoundBox
 return all(min(getattr(x,k+'Max'),getattr(y,k+'Max'))-max(getattr(x,k+'Min'),getattr(y,k+'Min'))>1e-6 for k in('X','Y','Z'))
new=J['custom_parts']+[n for n in shapes if n.startswith(('ASA_metal_eye_','ASA_eye_nut_','ASA_eye_washer_'))]+['ASA_yoke_crosspin','ASA_crosspin_nut'];internal=[n for n in shapes if meta[n]['group']in('housing','adapter','follower','spring')]
releases=[-.2,-.1,0,.1,.2,.3];hits=[];pairs=0;minimums={}
for ang in releases:
 posed={n:release(n,ang)for n in internal}
 for n in new:
  for m in internal:
   if m==n or m in new and m<n:continue
   # Equal rigid transforms preserve the already checked nominal intersection.
   if meta[n].get('spring_moving')==meta[m].get('spring_moving')and m not in('Spring_top_washer','Front_compression_spring'):continue
   if not bbox(posed[n],posed[m]):continue
   pairs+=1;vol=posed[n].common(posed[m]).Volume
   if vol>.025:hits.append(dict(release_deg=ang,a=n,b=m,volume_mm3=vol))
 for n,m in [('DRV5033_body_envelope','N802_magnet_2'),('ASA_Roof_bridge','Stock_front_plate'),('ASA_Roof_bridge','PM37_motor_envelope')]+[('ASA_Roof_bridge','ASA_eye_nut_'+str(x))for x in(-14.,14.)]+[('ASA_Roof_bridge','ASA_metal_eye_'+str(x))for x in(-14.,14.)]:
  key=n+' / '+m;gap=posed[n].distToShape(posed[m])[0];minimums[key]=min(gap,minimums.get(key,1e9))
# Fixed reference roof/frame and rotating linkage are outside the head; test
# the actual posed solids instead of assuming neutral clearance implies travel.
static=[n for n in shapes if meta[n]['group']not in('housing','adapter','follower','spring','glazing','axes','rejected','limit_actuator','limit_flex')]
angles=list(range(-68,49,4));sitehits=[];site_pairs=0
for theta in angles:
 s=solve(P,theta);p=V(*s['A']);r=A.Rotation(V(1,0,0),s['housing_angle_deg']);placement=A.Placement(p-r.multVec(p),r)
 for rel in[-.2,0,.3]:
  for n in new:
   sh=release(n,rel);sh.Placement=placement.multiply(sh.Placement)
   for m in static:
    other=shapes[m].copy()
    if meta[m].get('arm_moving'):other.rotate(V(0,P['cross_shaft_y'],P['cross_shaft_z']),V(1,0,0),18-theta)
    if not bbox(sh,other):continue
    site_pairs+=1;vol=sh.common(other).Volume
    if vol>.025:sitehits.append(dict(angle_deg=theta,release_deg=rel,a=n,b=m,volume_mm3=vol))
report=dict(native_sha256=J['native_sha256'],passed=not hits and not sitehits,release_samples_deg=releases,linkage_angles_deg=angles,combined_linkage_release_poses=len(angles)*3,internal_exact_pair_tests=pairs,site_exact_pair_tests=site_pairs,internal_collisions=hits,site_collisions=sitehits,minimum_sampled_distances_mm=minimums,scope='Changed ASA and front metal pin-support hardware against retained stock/site shapes; Housing-edge Hall sensor,three lead envelopes and bare-magnet setup included; original T13 limit motion/service-loop checks retained. Sampled context endpoints remain unmeasured.')
(R/'output/motion_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True);assert report['passed']
