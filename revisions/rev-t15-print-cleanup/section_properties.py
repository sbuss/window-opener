"""Integrate net CAD sections, including slots, recesses and the roof rib."""
import json

def write_sections(neutral, destination, native_sha256):
 import FreeCAD as A,Part
 V=A.Vector;result={}
 for name,lo,hi,count,axis in [('ASA_Roof_bridge',-37.9,37.9,153,'x'),('ASA_Front_jaw',-25.,24.7,201,'x'),('ASA_Front_jaw_foreaft',-75.9,-22.91,215,'z')]:
  sh=neutral['Stock_front_plate'if name.startswith('ASA_Front_jaw')else name].copy()
  if name=='ASA_Roof_bridge':sh=sh.common(Part.makeBox(100,30,33,V(-50,-75,-77)))
  else:sh=sh.common(Part.makeBox(100,12,54,V(-50,-43.33,-76)))
  rows=[]
  for i in range(count):
   x=lo+(hi-lo)*i/(count-1);normal=V(1,0,0)if axis=='x'else V(0,0,1);wires=sh.slice(normal,x)
   # An exact tangent may produce a degenerate open wire. Evaluate the adjacent
   # section0.00017mm away;keep its actual coordinate in the reported sample.
   if not all(w.isClosed() for w in wires):
    x+=.00017;wires=sh.slice(normal,x)
   assert wires and all(w.isClosed()for w in wires),(name,x,'open section')
   f=Part.makeFace(wires,'Part::FaceMakerBullseye');area=sum(g.Area for g in f.Faces)
   y=sum(g.Area*g.CenterOfMass.y for g in f.Faces)/area;b=f.BoundBox
   inertia=sum((g.MatrixOfInertia.A33 if axis=='x'else g.MatrixOfInertia.A11)+g.Area*(g.CenterOfMass.y-y)**2 for g in f.Faces)
   modulus=inertia/max(b.YMax-y,y-b.YMin)
   rows.append(dict(position_mm=x,axis=axis,area_mm2=area,Izz_mm4=inertia,centroid_y_mm=y,y_min_mm=b.YMin,y_max_mm=b.YMax,section_modulus_mm3=modulus))
  result[name]=rows
 report=dict(native_sha256=native_sha256,method='Exact planar CAD section area/inertia with parallel-axis combination;finite transverse sample grid,not FEA.',sections=result)
 destination.write_text(json.dumps(report,indent=2)+'\n')
 return report
