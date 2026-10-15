"""Q12 MISUMI AUS10-50 dimensional spring envelope.
Inputs are plate-hole centres. The hook bearing seats determine loaded eye centres.
Catalog OD10,wire1.2,hookID7.6,freeoverall50;26.5coil display;transition shapes illustrative.
Coplanar180degree hook orientation. Detailed transitions illustrative;no reforming of hooks.
"""
import math
import FreeCAD as A,Part
V=A.Vector
HOLE_R=2.25;WIRE_R=.6;EYE_R=4.4;EYE_ID=7.6;SEAT=2.25+math.sqrt(3.8**2-.5**2)

def hook_centres(a,b,side_shift=0):
 a,b=V(*a),V(*b);u=b-a;u.normalize()
 seat=2.25+math.sqrt(3.8**2-(.5+abs(side_shift))**2)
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
  #330degree open loop;nominal drawing envelope opening over2mm. Not a closed torus.
  # Start at side below plate;free end is toward the coil,away from loaded crown.
  def pt(t):return p+direction*(EYE_R*math.cos(math.radians(t)))+w*(side*EYE_R*math.sin(math.radians(t)))
  # A 315degree circular hook leaves2.16mm minimum nominal wire-to-wire gap.
  path=Part.Wire([Part.Arc(pt(-90),pt(67.5),pt(225)).toShape()])
  tangent=direction # tangent at -90 degrees
  profile=Part.Wire([Part.makeCircle(WIRE_R,pt(-90),tangent)])
  arc=path.makePipeShell([profile],True,False)
  leg=rod(pt(-90),p+direction*4.4-w*(side*EYE_R),WIRE_R)
  return arc,leg
 ha,la=hook(a,u);hb,lb=hook(b,-u,-1)
 if hook_tilt_deg:
  for sh in (ha,la):sh.rotate(a,u,hook_tilt_deg)
  for sh in (hb,lb):sh.rotate(b,u,hook_tilt_deg)
 return Part.makeCompound([body,ha,hb,la,lb])
