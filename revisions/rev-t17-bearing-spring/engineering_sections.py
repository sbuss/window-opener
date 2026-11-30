"""Read net shaft and bearing-clamp sections from the saved native model."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1];V=A.Vector
P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'));from kinematics import solve
p=solve(P,18);a=V(*p['A']);r=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-r.multVec(a),r)
d=A.openDocument(str(R/'cad/transom_t17.FCStd'));sh={}
for o in d.Objects:
 if not hasattr(o,'Role'):continue
 s=o.Shape.copy()
 if o.Role in('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 sh[o.Label.replace(' ','_')]=s
s=sh['Stock_6mm_D_shaft'];f=Part.makeFace(s.slice(V(0,0,1),-20),'Part::FaceMakerBullseye');I=f.MatrixOfInertia;c=f.CenterOfMass;worst=0;rad=0
for e in f.Edges:
 for p in e.discretize(Deflection=.002):
  x=p.x-c.x;y=p.y-c.y;det=I.A11*I.A22-I.A12**2;worst=max(worst,math.hypot((I.A11*x+I.A12*y)/det,(I.A12*x+I.A22*y)/det));rad=max(rad,math.hypot(x,y))
shaft=dict(area_mm2=f.Area,Ixx_mm4=I.A11,Iyy_mm4=I.A22,Ixy_mm4=I.A12,Imin_mm4=(I.A11+I.A22-math.hypot(I.A11-I.A22,2*I.A12))/2,rotating_section_modulus_mm3=1/worst,centroid_xy_mm=[c.x,c.y],inscribed_conservative_torsion_core_mm=5.0)
cl=sh['Stock_bearing_floor_clamp'];body=max(cl.Solids,key=lambda x:x.Volume);rows=[]
for yy in[-67.35-i*.25 for i in range(168)]:
 w=body.slice(V(0,1,0),yy)
 if not w or not all(q.isClosed()for q in w):continue
 f=Part.makeFace(w,'Part::FaceMakerBullseye');area=sum(q.Area for q in f.Faces);c=sum((q.CenterOfMass*q.Area for q in f.Faces),V())/area;b=f.BoundBox
 ix=sum(q.MatrixOfInertia.A11+q.Area*(q.CenterOfMass.z-c.z)**2 for q in f.Faces);iz=sum(q.MatrixOfInertia.A33+q.Area*(q.CenterOfMass.x-c.x)**2 for q in f.Faces)
 rows.append(dict(y_mm=yy,area_mm2=area,Zx_mm3=ix/max(b.ZMax-c.z,c.z-b.ZMin),Zz_mm3=iz/max(b.XMax-c.x,c.x-b.XMin)))
# True contact patches on top of the stock clamp,including factory threaded bores.
plate=sh['Stock_spring_crossbar'];eps=.02;t=plate.copy();t.translate(V(0,-eps,0));contact=t.common(body).Volume/eps
out=dict(native_sha256=J['native_sha256'],shaft=shaft,clamp_sections=rows,anchor_clamp_contact_area_mm2=contact)
(R/'output/engineering_sections.json').write_text(json.dumps(out,indent=2)+'\n');print('ENGINEERING_SECTIONS',shaft,contact)
