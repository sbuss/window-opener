from pathlib import Path
import ast,json,re,subprocess,tempfile,hashlib
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
for p in R.rglob('*.py'):ast.parse(p.read_text())
v=json.loads((R/'output/verification.json').read_text());assert v['sampled_clearance_pass'] and v['changed_pair_checks']>3000
scripts=0;links=[]
for p in (R/'output').glob('*.html'):
 s=p.read_text()
 for i,js in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
  f=Path(tempfile.gettempdir())/f'transom-n-{p.stem}-{i}.js';f.write_text(js)
  subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',str(f)],check=True,capture_output=True);scripts+=1
 for u in re.findall(r'(?:href|src)="([^"]+)"',s):
  if u.startswith(('https:','http:','data:','#')):continue
  assert (p.parent/u).resolve().is_file(),(p,u);links.append(u)
subprocess.run(['git','diff','--exit-code','77c9b18','--','revisions/rev-i-load-path','revisions/rev-j-sendcutsend','revisions/rev-k-compact','revisions/rev-l-hybrid','revisions/rev-m-enclosure'],cwd=PR,check=True,capture_output=True)
d=json.loads((R/'output/model_data.json').read_text());parts=d['parts']
assert sum(q['name'].startswith('Direct_pipe_clamp_') for q in parts)==2
assert sum(q['name'].startswith('Internal_pivot_pin_') for q in parts)==2
assert sum(q['name'].startswith('Internal_torsion_coil_') for q in parts)==2
assert not any(q['name'].startswith(('Hybrid_','Compact_','Stock_pivot_mount_','Extension_spring')) for q in parts)
load=json.loads((R/'output/load_screen.json').read_text());assert load['envelopes']['N']['xyz_mm'][0]<.6*load['envelopes']['M']['xyz_mm'][0]
report=dict(python_syntax='pass',browser_script_count=scripts,local_links_checked=len(links),nominal_and_sampled_geometry='pass',architecture_counts='2 clamps, 2 short pivots, 2 torsion coil envelopes; external arms/spring removed',historical_I_through_M_unchanged=True,new_native_sha256=hashlib.sha256((R/'cad/transom_integrated_rev_n.FCStd').read_bytes()).hexdigest(),scope='Layout prototype. Spring legs/selection, pin retention and shell manufacture incomplete; not an order-ready BOM.',physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
