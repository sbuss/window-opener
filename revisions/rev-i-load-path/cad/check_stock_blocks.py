"""Check full screw envelopes through the thicker stock blocks and channel."""
import sys,json
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1]
d=A.openDocument(str(R/'cad/transom_load_rev_i.FCStd'))
targets=[o for o in d.Objects if o.Name.startswith('Hinge_support_plate_') or o.Name=='Stock_motor_channel']
screws=[o for o in d.Objects if o.Name.startswith(('Plate_M4_','Pivot_mount_M4_'))]
assert len(screws)==8
rows=[]
for o in screws:
 for p in targets:
  ov=o.Shape.common(p.Shape).Volume
  rows.append(dict(screw=o.Name,part=p.Name,overlap_mm3=ov))
assert all(q['overlap_mm3']<.01 for q in rows),rows
report={'screws':len(screws),'part_pairs':len(rows),'pass':True,'checks':rows,'scope':'Full nominal screw/head through-stock clearance; thread engagement in tapped shaft clamps excluded.'}
(R/'output/stock_block_verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))
