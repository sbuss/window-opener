"""Check document/BOM/package linkage against the exact generated S model."""
from pathlib import Path
import json,re,hashlib,zipfile,subprocess,tempfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sha=hashlib.sha256((R/'cad/transom_hybrid_rev_s2.FCStd').read_bytes()).hexdigest()
reports=['build_report','geometry_checks','load_checks','export_verification','print_checks','stock_shaft_checks','slot_checks','rear_entry_checks']
for name in reports:
 d=json.loads((R/'output'/(name+'.json')).read_text());assert d['native_sha256']==sha,name
 if 'pass_all' in d:assert d['pass_all'],name
assert hashlib.sha256((ROOT/'revisions/rev-r2-stock-shaft/cad/transom_hanger_rev_r2.FCStd').read_bytes()).hexdigest()=='4bb246228ad80578da1b9223ad7ed58a4131618e509fac5298c7af8d46df62f3'
assert json.loads((R/'output/export_verification.json').read_text())['checker_sha256']==hashlib.sha256((ROOT/'research/verify_exports.py').read_bytes()).hexdigest()
rows=json.loads((R/'output/bom.json').read_text());by={q['id']:q for q in rows}
assert len(rows)==len(by)
assert by['S37']['quantity']==2 and by['S38']['quantity']==1
assert hashlib.sha256((ROOT/'revisions/rev-s-hybrid/cad/transom_hybrid_rev_s.FCStd').read_bytes()).hexdigest()=='dd35c6aa6b8cbef645ecbe080eeae3504dbdda28391f2aeeff5755238a666044'
assert by['H03']['quantity']==4 and by['H05']['quantity']==4 and 'H04' not in by and 'H06' not in by
assert by['F45']['quantity']==4 and by['S32']['quantity']==4 and by['S33']['quantity']==6
assert not ({'R01_body','R02_cover','F40','E30'}&set(by))
assert all(q['url'] and q['sku'] for q in rows)
assert hashlib.sha256((ROOT/'revisions/rev-s1-slotted-spring/cad/transom_hybrid_rev_s1.FCStd').read_bytes()).hexdigest()=='ce977b6e3023adc5a27a7de9fa0727e3467c3ae0a5fd59e579bea64ced73ea71'
links=0;scripts=0
for p in sorted((R/'output').glob('*.html')):
 text=p.read_text()
 for href in re.findall(r'href="([^"]+)"',text):
  if href.startswith(('https:','#','/baseline','http:')):continue
  assert (p.parent/href).is_file(),(p.name,href);links+=1
 for script in re.findall(r'<script>(.*?)</script>',text,re.S):
  with tempfile.NamedTemporaryFile(mode='w',suffix='.js') as f:
   f.write(script);f.flush();result=subprocess.run(['node','--check',f.name],capture_output=True,text=True);assert result.returncode==0,result.stderr
  scripts+=1
for folder,package in [('sendcutsend','sendcutsend_rev_s2.zip'),('print','asa_print_rev_s2.zip')]:
 with zipfile.ZipFile(R/'output'/package) as z:
  files=[p for p in (R/folder).iterdir() if p.is_file()]
  assert set(z.namelist())=={p.name for p in files}
  for p in files:assert z.read(p.name)==p.read_bytes()
out=dict(native_sha256=sha,pass_all=True,BOM_rows=len(rows),local_links=links,JavaScript_blocks=scripts,packages_match=True,R2_native_preserved=True,physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
