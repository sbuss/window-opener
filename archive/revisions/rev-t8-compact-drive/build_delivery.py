"""Rev T8 matching cut files and consolidated mechanical shopping list."""
from pathlib import Path
import csv,hashlib,html,json,math,shutil,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
M=json.loads((R/'machining/manifest.json').read_text());P=json.loads((R/'cad/parameters.json').read_text())
# Same independently checked DXF encoding as S2, now fed the new flat manifest.
src=(ROOT/'revisions/rev-s2-rear-entry/build_delivery.py').read_text();a=src.index('def dxf(');b=src.index('by={',a);code=src[a:b].replace("  rows.extend([0,'LWPOLYLINE',8,'CUT',90,4,70,1])","  if ss.get('axis')=='x':pts2=[(x-(v-y),y+(u-x)) for u,v in pts2]\n  rows.extend([0,'LWPOLYLINE',8,'CUT',90,4,70,1])")
exec(code)
for row in M['parts'][:2]:row.update(dxf(row['flat_dxf'],row['flat_outline_mm'],row['flat_holes_mm'],bulges=row.get('flat_outline_bulges'),slots=row.get('flat_slots',[])))
M['parts'][2].update(dxf('S03_front_plate_0p125_6061.dxf',rr(66,45,3),[(16,29,2.4),(60,29,2.4)],[0,math.tan(math.pi/8)]*4,[dict(center_mm=[20,9],width_mm=5.5,travel_mm=6)]))
M['parts'][3].update(dxf('S04_keeper_0p125_6061.dxf',rr(56,22,2),[(6,6,2.4),(50,6,2.4)],[0,math.tan(math.pi/8)]*4))
M['manufacturing_release']=False;M['supplier_bending_rules_checked']='2026-10-16';(R/'machining/manifest.json').write_text(json.dumps(M,indent=2)+'\n')
import runpy
runpy.run_path(str(ROOT/'procurement/2026-10-24/build_list.py'),run_name='__main__')
for row in M['parts']:
 for field in ('quote_step','flat_dxf'):shutil.copyfile(R/'machining'/row[field],R/'sendcutsend'/row[field])
for ident in ('S01_base','S02_rear_hanger'):shutil.copyfile(R/'sendcutsend'/(ident+'.step'),R/'output'/(ident+'_T8.step'))
shutil.copyfile(R/'PRINTING.md',R/'print/PRINTING.md')
shutil.copyfile(R/'machining/manifest.json',R/'sendcutsend/manifest.json')
files=sorted(p for p in (R/'sendcutsend').iterdir() if p.suffix in ('.step','.dxf'))
(R/'sendcutsend/FILES_SHA256.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
for folder,zname in [('sendcutsend','sendcutsend_rev_t8.zip'),('print','asa_print_rev_t8.zip')]:
 with zipfile.ZipFile(R/'output'/zname,'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted((R/folder).iterdir()):
   if f.is_file():z.write(f,f.name)
runpy.run_path(str(ROOT/'controls/manual-m2/build_review.py'),run_name='__main__')
print('T8 supplier/print packages rebuilt')
