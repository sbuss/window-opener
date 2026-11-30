from pathlib import Path
import ast,csv,hashlib,json,re,subprocess,tempfile
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
for p in R.rglob('*.py'):ast.parse(p.read_text())
links=[];scripts=0
for p in (R/'output').glob('*.html'):
 s=p.read_text()
 for i,js in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
  f=Path(tempfile.gettempdir())/f'transom-k-{p.stem}-{i}.js';f.write_text(js)
  subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',str(f)],check=True,capture_output=True);scripts+=1
 for url in re.findall(r'(?:href|src)="([^"]+)"',s):
  if url.startswith(('http:','https:','#','data:')):continue
  assert (p.parent/url).resolve().is_file(),(p,url);links.append(url)
rows=list(csv.DictReader((R/'parts_list.csv').open()));assert len({r['id'] for r in rows})==len(rows)
assert all(r['url'].startswith('https://') and int(r['quantity'])>0 for r in rows)
subprocess.run(['git','diff','--exit-code','295985a','--','revisions/rev-i-load-path','revisions/rev-j-sendcutsend'],cwd=PR,check=True,capture_output=True)
report=dict(python_syntax='pass',browser_script_count=scripts,local_links_checked=len(links),mechanical_bom_rows=len(rows),historical_I_J_unchanged=True,old_J_sha256=hashlib.sha256((PR/'revisions/rev-j-sendcutsend/cad/transom_custom_rev_j.FCStd').read_bytes()).hexdigest(),new_model_sha256=hashlib.sha256((R/'cad/transom_compact_rev_k.FCStd').read_bytes()).hexdigest(),supplier_fit_approval=False,physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
