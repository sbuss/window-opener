"""Face-level overhang and straight support-removal corridor screen, not a slicer."""
from pathlib import Path
import json,sys,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;V=A.Vector
J=json.loads((R/'output/build_report.json').read_text());rows=[]
def audit(s):
 b=s.optimalBoundingBox(False);down=[]
 bed=s.common(Part.makeBox(b.XLength+2,b.YLength+2,.05,V(b.XMin-1,b.YMin-1,b.ZMin))).Volume/.05
 for i,f in enumerate(s.Faces):
  vs,fs=f.tessellate(.3);candidates=[]
  for tri in fs:
   a,c,d=[vs[k]for k in tri];n=(c-a).cross(d-a)
   if n.Length<1e-8:continue
   n.normalize()
   # Tessellated face orientation is outward on these solids.
   if n.z<-.71:
    p=(a+c+d)/3
    if p.z>b.ZMin+.15:candidates.append((p,(c-a).cross(d-a).Length/2))
  if not candidates:continue
  area=sum(a for p,a in candidates)
  if area<.15:continue
  # Sample largest facet. A clear 1.6mm diameter straight corridor is evidence
  # for removal,not an instruction to place support in every overhang.
  p=max(candidates,key=lambda q:q[1])[0]-V(0,0,1)
  clear=[]
  for u in[V(1,0,0),V(-1,0,0),V(0,1,0),V(0,-1,0),V(0,0,-1)]:
   ray=Part.makeCylinder(.8,max(b.XLength,b.YLength,b.ZLength)*2+10,p,u)
   if s.common(ray).Volume<.02:clear.append(list(u))
  if not clear:
   # Interior tray pockets open into a box, then out the top; a ray all the
   # way to infinity falsely reports the opposite wall as trapping them.
   for u in[V(1,0,0),V(-1,0,0),V(0,1,0),V(0,-1,0)]:
    for length in[3,6,10,15,20,30]:
     end=p+u*length
     if s.common(Part.makeCylinder(.8,length,p,u)).Volume>.02:break
     turn=Part.makeCylinder(.8,b.ZMax+5-end.z,end,V(0,0,1))
     if s.common(turn).Volume<.02:
      clear.append(dict(first=list(u),length_mm=length,then=[0,0,1]));break
  down.append(dict(face=i,area_mm2=round(area,3),sample=list(p),clear_escape_directions=clear,span_bounds_mm=[f.BoundBox.XLength,f.BoundBox.YLength]))
 return dict(bed_area_mm2=bed,overhang_faces=down,overhang_area_mm2=sum(f['area_mm2']for f in down),small_hole_bridges=[q for q in down if not q['clear_escape_directions']and min(q['span_bounds_mm'])<=5],blocked_samples=[q for q in down if not q['clear_escape_directions']and min(q['span_bounds_mm'])>5])
for row in J['print_parts']:
 s=Part.read(str(R/'cad/print-masters'/(row['file']+'.step')))
 result=audit(s);print(row['file'],result['overhang_area_mm2'],'blocked',len(result['blocked_samples']),flush=True)
 rows.append(dict(file=row['file'],**result))
report=dict(method='Down-facing tessellated faces steeper than45deg;bed contact and1.6mm straight escape probes. Curved escape routes and slicer extrusion are not modeled.',native_sha256=J['native_sha256'],STL_sha256={r['file']:hashlib.sha256((R/'print'/(r['file']+'.stl')).read_bytes()).hexdigest()for r in J['print_parts']},layer_mm=.2,rows=rows,passed=all(not r['blocked_samples']and r['bed_area_mm2']>100 for r in rows),small_hole_bridge_limit_mm=5,slicer_validated=False)
(R/'output/print_constraints.json').write_text(json.dumps(report,indent=2)+'\n')
