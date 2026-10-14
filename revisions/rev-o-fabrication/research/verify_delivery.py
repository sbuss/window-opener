from pathlib import Path
import ast,json,re,subprocess,tempfile,hashlib,zipfile,csv
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
for p in R.rglob('*.py'):ast.parse(p.read_text())
v=json.loads((R/'output/verification.json').read_text());assert v['sampled_clearance_pass'] and v['changed_pair_checks']>9000
scripts=0;links=[]
for p in list((R/'output').glob('*.html'))+list(R.glob('*.html')):
 s=p.read_text()
 for i,js in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
  f=Path(tempfile.gettempdir())/f'transom-o-{p.stem}-{i}.js';f.write_text(js)
  subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',str(f)],check=True,capture_output=True);scripts+=1
 for u in re.findall(r'(?:href|src)="([^"]+)"',s):
  if u.startswith(('https:','http:','data:','#')):continue
  assert (p.parent/u).resolve().is_file(),(p,u);links.append(u)
subprocess.run(['git','diff','--exit-code','e280ee8','--','revisions/rev-i-load-path','revisions/rev-j-sendcutsend','revisions/rev-k-compact','revisions/rev-l-hybrid','revisions/rev-m-enclosure','revisions/rev-n-integrated'],cwd=PR,check=True,capture_output=True)
d=json.loads((R/'output/model_data.json').read_text());parts=d['parts'];bom=json.loads((R/'research/bom.json').read_text());byid={q['id']:q for q in bom}
assert len(byid)==len(bom);assert all(q['url'].startswith('https://') for q in bom)
def count(prefix):return sum(q['name'].startswith(prefix) for q in parts)
assert count('Direct_pipe_clamp_')==2 and count('Internal_pivot_pin_')==2 and count('Internal_torsion_coil_')==2
assert count('Internal_stop_sleeve_')==2
for sku,bomid in [('QFM-0608-03','P08'),('1521-0008-0080','P01'),('1521-0008-0020','P02'),('1522-0010-0060','P03'),('1502-0006-0180','P04'),('1502-0006-0080','P05'),('2807-0609-0500','P06'),('90323A469','P07'),('LTR078N01S','P09')]:assert sum(q['sku']==sku for q in parts)==byid[bomid]['quantity'],sku
assert count('Joint_nut_')+sum(q['name'].startswith('Enclosure_') and q['name'].endswith('_nut') for q in parts)+sum(q['name'].startswith('Torsion_anchor_') and q['name'].endswith('_nut') for q in parts)+count('Internal_stop_nut_')==byid['F30']['quantity']==24
manifest=json.loads((R/'cut-files/manifest.json').read_text())['parts'];assert len(manifest)==9
assert sum(q['quantity'] for q in manifest if not q['id'].startswith('O09'))==11
with zipfile.ZipFile(R/'sendcutsend/Rev_O_SendCutSend.zip') as z:
 assert z.testzip() is None
 ds=[n for n in z.namelist() if n.endswith('.dxf')];assert len(ds)==9
 for n in ds:assert z.read(n)==(R/'cut-files'/Path(n).name).read_bytes()
 assert not any(n.endswith(('.FCStd1','.step','.FCStd')) for n in z.namelist())
report=dict(python_syntax='pass',browser_scripts=scripts,local_links_checked=len(links),bom_rows=len(bom),all_rows_linked=True,stock_inventory_checks='catalog spring/pivot/spacer quantities and24 plain M4 nuts match modeled parts',cut_profiles=9,assembly_cut_pieces=11,optional_fit_coupon=1,zip_matches_cut_masters=True,historical_I_through_N_unchanged=True,new_native_sha256=hashlib.sha256((R/'cad/transom_integrated_rev_o.FCStd').read_bytes()).hexdigest(),scope='Prototype quote/fit package. Clamp dimensions/grip and endpoint installation not verified. Not a manufacturing/installation approval.',physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
