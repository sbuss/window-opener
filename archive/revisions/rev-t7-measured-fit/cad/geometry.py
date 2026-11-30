"""Shared exact-solid helpers and new transverse suspension kinematics."""
import math
import FreeCAD as A, Part
V=A.Vector
def cyl(r,h,p,u=(0,0,1)): return Part.makeCylinder(r,h,V(*p),V(*u))
def rod(a,b,r):
 a,b=V(*a),V(*b);u=b-a
 return Part.makeCylinder(r,u.Length,a,u.normalize())
def poly(ps): return Part.Face(Part.makePolygon([V(x,y,0) for x,y in ps+[ps[0]]]))
def rounded(x,y,w,h,r):
 pieces=[]
 if w>2*r+1e-8:pieces.append(Part.makeBox(w-2*r,h,1,V(x+r,y,0)))
 if h>2*r+1e-8:pieces.append(Part.makeBox(w,h-2*r,1,V(x,y+r,0)))
 for xx in (x+r,x+w-r):
  for yy in (y+r,y+h-r):pieces.append(cyl(r,1,(xx,yy,0)))
 b=pieces[0]
 for s in pieces[1:]:b=b.fuse(s)
 return max([f for f in b.removeSplitter().Faces if abs(f.CenterOfMass.z)<1e-7],key=lambda f:f.Area)
def xzface(face,y):
 s=face.copy();s.Placement=A.Placement(V(0,y,0),A.Rotation(V(1,0,0),90));return s
def nut(x,y,z,af,h,axis=(0,1,0),hole=2.5):
 sh=poly([(af/math.sqrt(3)*math.cos(math.pi*i/3),af/math.sqrt(3)*math.sin(math.pi*i/3)) for i in range(6)]).extrude(V(0,0,h))
 sh=sh.cut(cyl(hole,h+.2,(0,0,-.1)))
 sh.Placement=A.Placement(V(x,y,z),A.Rotation(V(0,0,1),V(*axis)));return sh
def washer(r,ri,h,p,u=(0,1,0)): return cyl(r,h,p,u).cut(cyl(ri,h+.2,tuple(V(*p)-V(*u)*.1),u))
def pitch(shape,P,degrees):
 s=shape.copy();s.rotate(V(*P['rear_hinge_axis_mm']),V(1,0,0),degrees);return s
def spring_parts(P,degrees=0,envelope=False):
 # Fixed draw-bolt is vertical. The upper washer may slide/tilt on the
 # ordinary-clearance ledge. Its center follows the ledge-plane intersection
 # with the fixed rod;ground-end coil tilt is not a contact-stress model.
 x,z=P['drawbolt_xz_mm'];H=V(*P['rear_hinge_axis_mm'])
 t=math.radians(degrees);yy=H.y+(P['spring_ledge_under_y_mm']-H.y-(z-H.z)*math.sin(t))/math.cos(t)
 top=yy-P['spring_washer_thickness_mm'];bottom=P['spring_bottom_y_mm'];L=top-bottom
 rr=P['compression_spring_od_mm']/2;wire=P['compression_spring_wire_mm'];rc=rr-wire/2
 if envelope:coil=cyl(rr,L,(x,bottom,z),(0,1,0)).cut(cyl(P['compression_spring_id_mm']/2,L,(x,bottom,z),(0,1,0)))
 else:
  n=360;turns=8.1;pts=[(x+rc*math.cos(i*2*math.pi*turns/n),bottom+wire/2+(L-wire)*i/n,z+rc*math.sin(i*2*math.pi*turns/n)) for i in range(n+1)]
  coil=Part.makeCompound([rod(pts[i],pts[i+1],wire/2) for i in range(n)])
 upper=washer(7.5,2.65,P['spring_washer_thickness_mm'],(x,top,z))
 return coil,upper,L
