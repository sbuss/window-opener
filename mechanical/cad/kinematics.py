"""Planar revolute–prismatic–revolute operator loop; dimensions are provisional.
A: housing swivel, C: long cross-shaft, B: crank-to-screw pin.
The housing axis is always the line A–B. No hinge exists at the pulley face.
"""
import math

def solve(p,theta):
 a=(0.,p['housing_pivot_y'],p['housing_pivot_z'])
 c=(0.,p['cross_shaft_y'],p['cross_shaft_z'])
 t=math.radians(theta);r=p['crank_radius']
 b=(0.,c[1]-r*math.cos(t),c[2]+r*math.sin(t))
 dy=b[1]-a[1];dz=b[2]-a[2];length=math.hypot(dy,dz)
 # Permit a measured offset between the swivel axis and the tube centerline.
 if abs(a[1])>=length:raise ValueError('Pivot offset exceeds A-to-B distance')
 phi=math.asin(-a[1]/length)-math.atan2(dy,dz)
 return {'theta_deg':theta,'housing_angle_deg':math.degrees(phi),'A':a,'B':b,'C':c,'length_AB_mm':length,'axis_unit':(0.,-math.sin(phi),math.cos(phi)), 'screw_coordinate_mm':a[2]+math.sqrt(length*length-a[1]*a[1])}

def body_point(p,pose,point):
 x,y,z=point;a=pose['A'];phi=math.radians(pose['housing_angle_deg']);dy=y-a[1];dz=z-a[2]
 return (x,a[1]+dy*math.cos(phi)-dz*math.sin(phi),a[2]+dy*math.sin(phi)+dz*math.cos(phi))

def alignment_error(p,pose):
 origin=body_point(p,pose,(0,0,0));u=pose['axis_unit'];b=pose['B'];v=[b[i]-origin[i] for i in range(3)]
 # Report line closure, including a possible measured trunnion-to-axis offset.
 cross=(v[1]*u[2]-v[2]*u[1],v[2]*u[0]-v[0]*u[2],v[0]*u[1]-v[1]*u[0])
 return math.sqrt(sum(n*n for n in cross))
