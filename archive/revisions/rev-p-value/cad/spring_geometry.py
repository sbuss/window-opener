"""Loaded extension-spring envelope: catalog OD/eye/wire; coil pitch changes with length.
Wire/eye geometry measured from preserved vendor STEP. Hook transitions simplified.
"""
import math
import FreeCAD as A,Part
V=A.Vector
def spring_shape(a,b,envelope=False):
 a,b=V(*a),V(*b);u=b-a;L=u.Length;u.normalize();w=V(0,0,1);v=w.cross(u)
 assert abs(u.z)<1e-8 and 48<=L<=80,L
 def rod(p,q,r):
  d=q-p;return Part.makeCylinder(r,d.Length,p,d.normalize())
 start=a+u*8.0625;end=b-u*8.0625
 if envelope:body=rod(start,end,4)
 else:
  n=320;pts=[start+u*((L-16.125)*i/n)+v*(3.4*math.cos(2*math.pi*26.5*i/n))+w*(3.4*math.sin(2*math.pi*26.5*i/n)) for i in range(n+1)]
  body=Part.makeCompound([rod(pts[i],pts[i+1],.6) for i in range(n)])
 # Eye annuli span1.2mm alongZ; clean4.2mm eye bore for M4 pin.
 eyes=[Part.makeTorus(2.7,.6,p,w) for p in (a,b)]
 links=[rod(a+u*2.7,start+v*3.4,.6),rod(end-v*3.4,b-u*2.7,.6)]
 return Part.makeCompound([body]+eyes+links)
