"""Constant-diameter service-loop segments; no wire cross-section collapse."""
import math
import FreeCAD as A
import Part

def endpoints(index,theta,P):
    points=[A.Vector(*q)for q in P['limit_service_loop_points']]
    lengths=[(b-a).Length for a,b in zip(points,points[1:])];total=sum(lengths)
    def posed(p,along):
        u=along/total;w=1-u*u*(3-2*u);t=math.radians(-theta*w)
        dy=p.y-P['cross_shaft_y'];dz=p.z-P['cross_shaft_z']
        return A.Vector(p.x,P['cross_shaft_y']+dy*math.cos(t)-dz*math.sin(t),P['cross_shaft_z']+dy*math.sin(t)+dz*math.cos(t))
    start=sum(lengths[:index])
    return posed(points[index],start),posed(points[index+1],start+lengths[index])

def segment(index,theta,P):
    a,b=endpoints(index,theta,P);delta=b-a
    return Part.makeCylinder(P['limit_service_loop_radius_mm'],delta.Length,a,delta.normalize())

def bend(shape,theta,P):
    return Part.makeCompound([segment(i,theta,P)for i in range(len(P['limit_service_loop_points'])-1)])
