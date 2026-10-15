"""Q13 MISUMI AUS10-50 dimensional spring envelope.
Inputs are plate-hole centres. The hook bearing seats determine loaded eye centres.
Catalog OD10,wire1.2,hookID7.6,freeoverall50;26.5coil display;transition shapes illustrative.
Coplanar180degree hook orientation. Detailed transitions illustrative;no reforming of hooks.
"""
import math
import FreeCAD as A,Part
V=A.Vector
HOLE_R=2.25;WIRE_R=.6;EYE_R=4.4;EYE_ID=7.6
LIP_T=2.0;PROFILE_R=3.4;EDGE_R=.2;CAD_SEAT_CLEARANCE=.01

def bore_radius(z):
 return HOLE_R+PROFILE_R-math.sqrt(PROFILE_R**2-z*z)

def seat_offset(shift=0,inner_r=EYE_ID/2,hole_r=HOLE_R,thickness=LIP_T,profile_r=PROFILE_R):
 # Largest eye-centre offset that clears the pre-edge-break bore profile.
 # Edge blends remove additional metal;this is a conservative envelope,not
 # an elastic contact-pressure solution. A10micron display separation avoids
 # OCCT exact-tangency errors;it is not a specified loaded physical gap.
 # Shift sensitivity samples full depth.
 return min(hole_r+profile_r-math.sqrt(profile_r**2-z*z)+math.sqrt(inner_r**2-(z-shift)**2)
            for z in (-thickness/2+i*thickness/1000 for i in range(1001)))-CAD_SEAT_CLEARANCE
SEAT=seat_offset()

def seat_bore(x,y,z):
 # Revolve the shallow R3.4 relieved bore. It is4.5mm diameter at mid-plane,
 # opening gradually at each face. The R0.2 rim blends are applied afterwards.
 h=LIP_T/2+.1
 p=V(bore_radius(h),0,-h);q=V(bore_radius(h),0,h)
 wire=Part.Wire([Part.makeLine(V(0,0,-h),p),Part.Arc(p,V(HOLE_R,0,0),q).toShape(),Part.makeLine(q,V(0,0,h)),Part.makeLine(V(0,0,h),V(0,0,-h))])
 cut=Part.Face(wire).revolve(V(0,0,0),V(0,0,1),360)
 cut.translate(V(x,y,z));return cut

def hook_centres(a,b,side_shift=0):
 a,b=V(*a),V(*b);u=b-a;u.normalize()
 seat=seat_offset(side_shift)
 return a+u*seat+V(0,0,side_shift),b-u*seat+V(0,0,side_shift),u

def spring_shape(a,b,envelope=False,side_shift=0,hook_tilt_deg=0):
 a,b,u=hook_centres(a,b,side_shift);L=(b-a).Length;w=V(0,0,1);v=w.cross(u)
 working=L+10.0
 assert abs(u.z)<1e-8 and 50<=working<=74.8,working
 def rod(p,q,r):
  d=q-p;return Part.makeCylinder(r,d.Length,p,d.normalize())
 # Body extends between the loop shoulders;hook paths are perpendicular to plates.
 start=a+u*4.4;end=b-u*4.4
 if envelope:body=rod(start,end,5)
 else:
  n=360;pts=[start+u*((L-8.8)*i/n)+v*(4.4*math.sin(2*math.pi*26.5*i/n))-w*(4.4*math.cos(2*math.pi*26.5*i/n)) for i in range(n+1)]
  body=Part.makeCompound([rod(pts[i],pts[i+1],.6) for i in range(n)])
 def hook(p,direction,side=1):
  # Manufacturer's AUS drawing shows an open approximately270degree hook.
  # Hook/coil transitions and undimensioned opening remain illustrative.
  def pt(t):return p+direction*(EYE_R*math.cos(math.radians(t)))+w*(side*EYE_R*math.sin(math.radians(t)))
  path=Part.Wire([Part.Arc(pt(0),pt(-135),pt(-270)).toShape()])
  profile=Part.Wire([Part.makeCircle(WIRE_R,pt(0),w)])
  arc=path.makePipeShell([profile],True,False)
  leg=rod(pt(0),p+direction*EYE_R-w*(side*EYE_R),WIRE_R)
  return arc,leg
 ha,la=hook(a,u);hb,lb=hook(b,-u,-1)
 if hook_tilt_deg:
  for sh in (ha,la):sh.rotate(a,u,hook_tilt_deg)
  for sh in (hb,lb):sh.rotate(b,u,hook_tilt_deg)
 return Part.makeCompound([body,ha,hb,la,lb])
