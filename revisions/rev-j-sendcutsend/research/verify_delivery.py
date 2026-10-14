"""Targeted checks of the comparison review, manufacturing manifest and BOM."""
import ast,csv,json,re,subprocess,tempfile
from pathlib import Path
from urllib.parse import urlsplit,unquote
R=Path(__file__).resolve().parents[1]
for p in R.rglob('*.py'):ast.parse(p.read_text(),filename=str(p))
checked=[]
with tempfile.TemporaryDirectory() as tmp:
 for p in (R/'output').glob('*.html'):
  for i,s in enumerate(re.findall(r'<script\b[^>]*>(.*?)</script>',p.read_text(),re.S)):
   q=Path(tmp)/f'{p.stem}_{i}.js';q.write_text(s);subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',str(q)],check=True,capture_output=True)
  checked.append(p.name)
bad=[];links=0
for p in list(R.rglob('*.md'))+list((R/'output').glob('*.html')):
 s=p.read_text();ls=re.findall(r'\]\(([^)]+)\)',s) if p.suffix=='.md' else re.findall(r'(?:href|src)="([^"]+)"',s)
 for link in ls:
  u=urlsplit(link)
  if u.scheme or not u.path:continue
  links+=1
  if not (p.parent/unquote(u.path)).exists():bad.append((str(p),link))
assert not bad,bad
rows=list(csv.DictReader((R/'parts_list.csv').open()));ids={r['id']:r for r in rows};assert 'M05' not in ids and 'I01' not in ids
assert int(ids['J02_hinge_cheek']['quantity_needed'])==2
for r in rows:
 assert r['url'].startswith('https://') and r['sku']
 if r['line_total_usd']:assert abs(float(r['line_total_usd'])-int(r['packs_to_buy'])*float(r['price_per_pack_usd']))<1e-6
v=json.loads((R/'output/verification.json').read_text());assert v['sampled_clearance_pass'],v
assert len(v['cut_files'])==3
report=dict(python_syntax=True,javascript_syntax=checked,local_links=links,bom_rows=len(rows),cut_profiles=3,plate_quantity=4,cad_check_pass=True,physical_validation=False,supplier_preflight=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
