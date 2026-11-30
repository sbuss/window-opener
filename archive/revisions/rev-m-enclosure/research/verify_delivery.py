from pathlib import Path
import ast,csv,hashlib,json,re,subprocess,tempfile
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
for p in R.rglob('*.py'):ast.parse(p.read_text())
links=[];scripts=0
for p in (R/'output').glob('*.html'):
 s=p.read_text()
 for i,js in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
  f=Path(tempfile.gettempdir())/f'transom-m-{p.stem}-{i}.js';f.write_text(js)
  subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',str(f)],check=True,capture_output=True);scripts+=1
 for url in re.findall(r'(?:href|src)="([^"]+)"',s):
  if url.startswith(('http:','https:','#','data:')):continue
  assert (p.parent/url).resolve().is_file(),(p,url);links.append(url)
rows=list(csv.DictReader((R/'parts_list.csv').open()));assert len({r['id'] for r in rows})==len(rows)
assert all(r['url'].startswith('https://') and int(r['quantity'])>0 for r in rows)
subprocess.run(['git','diff','--exit-code','bc76a15','--','revisions/rev-i-load-path','revisions/rev-j-sendcutsend','revisions/rev-k-compact','revisions/rev-l-hybrid'],cwd=PR,check=True,capture_output=True)
v=json.loads((R/'output/verification.json').read_text());assert v['sampled_clearance_pass']
d=json.loads((R/'output/model_data.json').read_text());parts=d['parts'];byid={q['id']:q for q in rows}
assert sum(q['name'].startswith('Hybrid_pipe_clamp_') for q in parts)==int(byid['L07']['quantity'])==3
assert sum(q['name'].startswith('Hybrid_stock_eye_') for q in parts)==int(byid['L09']['quantity'])==3
assert sum(q['name'].startswith('Compact_retaining_collar_') for q in parts)==int(byid['I04']['quantity'])==2
for length in (10,12,18,20,25):
 assert sum(q['sku']==f'M4 x {length}' for q in parts)==int(byid['L11_'+str(length)]['quantity'])
assert sum(q['sku']=='M4 DIN934 plain nut' for q in parts)==int(byid['L12']['quantity'])
assert sum(q['sku']=='M4 nyloc envelope' for q in parts)==int(byid['L13']['quantity'])
assert sum(q['sku']=='1400-0032-0375' for q in parts)==int(byid['E07']['quantity'])==2
assert len(json.loads((R/'cut-files/manifest.json').read_text())['parts'])==6
assert sum(q['name'].startswith('Enclosure_roof_washer') for q in parts)==int(byid['E08']['quantity'])==4
report=dict(python_syntax='pass',mechanical_quantity_checks='pass',sampled_geometry_checks='pass',browser_script_count=scripts,local_links_checked=len(links),mechanical_bom_rows=len(rows),historical_I_J_K_L_unchanged=True,old_J_sha256=hashlib.sha256((PR/'revisions/rev-j-sendcutsend/cad/transom_custom_rev_j.FCStd').read_bytes()).hexdigest(),new_model_sha256=hashlib.sha256((R/'cad/transom_enclosure_rev_m.FCStd').read_bytes()).hexdigest(),browser_review='See output/browser_review.json for actual visual inspection status.',supplier_fit_approval=False,physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
