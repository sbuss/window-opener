import sys
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
for p in Path(__file__).with_name('vendor').glob('*.step'):
 sh=Part.read(str(p));print(p.stem,'bbox',sh.BoundBox)
 cs=set();ps=set()
 for f in sh.Faces:
  s=f.Surface
  if type(s).__name__=='Cylinder':cs.add((round(s.Radius,4),tuple(round(x,4) for x in s.Center),tuple(round(x,4) for x in s.Axis)))
  if type(s).__name__=='Plane':ps.add((round(f.Area,3),tuple(round(x,4) for x in f.CenterOfMass),tuple(round(x,4) for x in f.normalAt(0,0))))
 print('cyl',sorted(cs));print('planes',sorted(ps,reverse=True)[:12])
