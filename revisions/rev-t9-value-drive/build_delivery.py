"""Package final T9 sources,matchingSCSbase and unchangedASA geometry."""
from pathlib import Path
import json,hashlib,shutil,zipfile,runpy
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
runpy.run_path(str(ROOT/'procurement/2026-10-24/value-optimization/build_list.py'),run_name='__main__')
runpy.run_path(str(ROOT/'procurement/2026-10-24/value-optimization/build_report.py'),run_name='__main__')
runpy.run_path(str(ROOT/'controls/manual-m3/build_review.py'),run_name='__main__')
runpy.run_path(str(R/'build_review.py'),run_name='__main__')
M=json.loads((R/'machining/manifest.json').read_text());shutil.copyfile(R/'machining/manifest.json',R/'sendcutsend/manifest.json')
files=sorted(p for p in (R/'sendcutsend').iterdir() if p.suffix in('.step','.dxf'))
(R/'sendcutsend/FILES_SHA256.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
for folder,zname in [('sendcutsend','sendcutsend_rev_t9.zip'),('print','asa_print_rev_t9.zip')]:
 with zipfile.ZipFile(R/'output'/zname,'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted((R/folder).iterdir()):
   if f.is_file():z.write(f,f.name)
for row in M['parts']:
 if row['id'] in ('S01_base','S02_rear_hanger'):shutil.copyfile(R/'sendcutsend'/row['quote_step'],R/'output'/(row['id']+'_T9.step'))
print('T9supplier,print,parts,comparisonandM3reviewpackagesbuilt')
