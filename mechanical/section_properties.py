"""Actual net sections of the two stock plates and forward steel anchor."""
import json

def write_sections(neutral,destination,native_sha256):
 import FreeCAD as A,Part
 V=A.Vector;result={}
 for name,key,lo,hi,count,axis in [('Spring_crossbar','Stock_spring_crossbar',-19.99,19.99,201,'x'),('Anchor_fore','Stock_spring_crossbar',-43.99,-13.32,213,'z'),('T_cross','Stock_front_plate',-19.99,19.99,201,'x'),('T_fore','Stock_front_plate',-45.3,-12.82,215,'z'),('Upper_strip','Stock_front_straight',-29.9,29.9,201,'x')]:
  sh=neutral[key];rows=[]
  for i in range(count):
   x=lo+(hi-lo)*i/(count-1);normal=V(1,0,0)if axis=='x'else V(0,0,1);wires=sh.slice(normal,x)
   if not all(w.isClosed()for w in wires):x+=.00017;wires=sh.slice(normal,x)
   assert wires and all(w.isClosed()for w in wires),(name,x)
   f=Part.makeFace(wires,'Part::FaceMakerBullseye');area=sum(g.Area for g in f.Faces);y=sum(g.Area*g.CenterOfMass.y for g in f.Faces)/area;b=f.BoundBox
   inertia=sum((g.MatrixOfInertia.A33 if axis=='x'else g.MatrixOfInertia.A11)+g.Area*(g.CenterOfMass.y-y)**2 for g in f.Faces)
   rows.append(dict(position_mm=x,area_mm2=area,Izz_mm4=inertia,centroid_y_mm=y,y_min_mm=b.YMin,y_max_mm=b.YMax,section_modulus_mm3=inertia/max(b.YMax-y,y-b.YMin)))
  result[name]=rows
 report=dict(native_sha256=native_sha256,method='Net planar CAD area/inertia including holes;finite grid;not FEA.',sections=result);destination.write_text(json.dumps(report,indent=2)+'\n');return report
