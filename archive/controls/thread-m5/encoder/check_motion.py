"""Read-only additive pickup vs fixed site, screw/cranks and hinge setup extremes."""
from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[2];T=ROOT/'revisions/rev-t9-value-drive'
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve,body_point
sys.path.insert(0,str(T/'cad'));from geometry import rod,cyl
P=json.loads((T/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);V=A.Vector;a=V(*p['A']);rt=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rt.multVec(a),rt)
src=A.openDocument(str(T/'cad/transom_hybrid_rev_t9.FCStd'));context=[];hinges=[]
for o in src.Objects:
 if 'Role'not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 if o.Role in ('structure','roof','pivot','output'):context.append((o.Label,s))
 if 'hinge'in o.Label.lower():hinges.append((o.Label,s))
d=A.openDocument(str(R/'cad/pulley_pickup.FCStd'));carrier=d.getObject('Hall_carrier_ASA').Shape
# Annulus bounds the capsule at every angle, including its outer corners.
sweep=cyl(52.25,4.8,(0,0,-16.81)).cut(cyl(43.75,5,(0,0,-16.91)))
def overlap(a,b):return a.common(b).Volume if a.BoundBox.intersect(b.BoundBox)else 0
hits=[];poses=0;pairchecks=0
for crank in [-68+116*i/8 for i in range(9)]:
 p=solve(P,crank);a=V(*p['A']);rt=A.Rotation(V(1,0,0),p['housing_angle_deg']);place=A.Placement(a-rt.multVec(a),rt)
 b,c=p['B'],p['C'];dynamic=[('Crank'+str(x),rod((x,c[1],c[2]),(x,b[1],b[2]),8))for x in (-16,16)]+[('screw',rod(body_point(P,p,(0,0,P['pulley_width']/2)),b,6.35))]
 for dz in (-1,0,1):
  poses+=1
  moved=carrier.copy();moved.translate(V(0,0,dz))
  for label,local in [('carrier',moved),('capsule_full_rotation',sweep)]:
   sh=local.copy();sh.Placement=place.multiply(sh.Placement)
   for name,other in context+dynamic:
    pairchecks+=1;vv=overlap(sh,other)
    if vv>.01:hits.append(dict(crank=crank,slide=dz,part=label,existing=name,volume_mm3=vv))
# Hinge setup translates its complete leaves/pin/fasteners along X, never the chassis.
for dx in (-1,0,1):
 for name,s in hinges:
  other=s.copy();other.translate(V(dx,0,0))
  for label,sh in [('carrier',carrier),('capsule_sweep',sweep)]:
   pairchecks+=1;vv=overlap(sh,other)
   if vv>.01:hits.append(dict(hinge_x=dx,part=label,existing=name,volume_mm3=vv))
report=dict(passed=not hits,window_and_pickup_slot_poses=poses,hinge_setup_x_mm=[-1,0,1],pair_checks=pairchecks,collisions=hits,native_sha256=hashlib.sha256((R/'cad/pulley_pickup.FCStd').read_bytes()).hexdigest(),physical_validation=False,scope='9 illustrative window poses x3 pickup axial settings;full360capsule annulus;fixed context+dynamic screw/cranks. Inherited rear hinge setup ±1mm checked separately;motor release screen in verification.json. Photo-derived surroundings and physical endpoints remain provisional.')
(R/'motion-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(poses,'window/slot poses,',pairchecks,'pairs,',len(hits),'collisions');assert report['passed']
