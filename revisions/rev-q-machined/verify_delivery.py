"""Check source/output agreement, links, BOM and machining archive without ordering anything."""
from pathlib import Path
import ast,json,re,subprocess,tempfile,zipfile,hashlib
from urllib.parse import urlsplit,unquote
R=Path(__file__).resolve().parent;PR=R.parents[1]
report={'scope':'Local delivery integrity. Not online stock/price verification or manufacturing acceptance.'}
for p in R.rglob('*.py'):ast.parse(p.read_text(),str(p))
scripts=0;links=0
for p in (R/'output').glob('*.html'):
 s=p.read_text()
 for js in re.findall(r'<script[^>]*>(.*?)</script>',s,re.S):
  with tempfile.NamedTemporaryFile(suffix='.js',mode='w',delete=False) as f:f.write(js)
  subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',f.name],check=True,capture_output=True);scripts+=1
 for url in re.findall(r'(?:href|src)="([^"]+)"',s):
  u=urlsplit(url)
  if u.scheme or url.startswith('#'):continue
  assert (p.parent/unquote(u.path)).resolve().is_file(),(p.name,url)
  links+=1
 for n in ('new_compare.html','motion_review.html'):
  if p.name==n:
   embedded=json.JSONDecoder().raw_decode(s[s.index('const D=')+8:])[0]
   assert embedded==json.loads((R/'output/model_data.json').read_text()),n
old=(R/'output/old_compare.html').read_text()
expected_old=json.loads((R/'reference/q1_model_data.json').read_text())
next(q for q in expected_old['parts'] if q['name']=='Q_body_cutaway').update(json.loads((R/'reference/q1_cutaway.json').read_text()))
assert json.JSONDecoder().raw_decode(old[old.index('const D=')+8:])[0]==expected_old
assert hashlib.sha256((R/'reference/q1.FCStd').read_bytes()).hexdigest()=='a23ee38a0fb1a76d14e03ea9593a9b92d4979034faa6e2232dff64cf958a7c22'
rows=json.loads((R/'output/bom.json').read_text());ids={r['id']:r for r in rows}
assert len(ids)==len(rows)==64 and all(r['url'].startswith('https://') for r in rows)
for n,num in [('F12',4),('F20',2),('F30',10),('F32',8),('F40',4),('Q01_body',1),('Q02_cover',1),('Q03_bridge',1)]:assert ids[n]['quantity']==num
assert not {'D09','D10','F16','F18','F25','F31'}&ids.keys()
with zipfile.ZipFile(R/'machining/rev-q-machining-review.zip') as z:
 expected={'Q01_body.step','Q02_cover.step','Q03_bridge.step','manifest.json','READ_BEFORE_QUOTING.md'}
 assert set(z.namelist())==expected
 for n in expected:
  p=R/'MANUFACTURING.md' if n=='READ_BEFORE_QUOTING.md' else R/'machining'/n
  assert z.read(n)==p.read_bytes(),n
v=json.loads((R/'output/verification.json').read_text());s=json.loads((R/'output/support_checks.json').read_text());m=json.loads((R/'output/comparison_metrics.json').read_text())
assert s['native_sha256']==m['native_sha256']==v['native_sha256']
assert v['sampled_clearance_pass'] and s['pass_all'] and m['bench_cover_lift']['pass_sampled'] and m['pivot_withdrawal']['pass_sampled']
assert hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()==v['native_sha256']
assert not subprocess.check_output(['git','diff','a62d462','--','revisions/rev-p-value','revisions/rev-o-fabrication','revisions/rev-i-load-path'],cwd=PR).strip()
report.update(pass_all=True,html_scripts_checked=scripts,local_links_checked=links,bom_rows=len(rows),viewer_mesh_matches=True,archive_matches=True,prior_models_preserved=True,native_sha256=v['native_sha256'],manufacturing_release=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
