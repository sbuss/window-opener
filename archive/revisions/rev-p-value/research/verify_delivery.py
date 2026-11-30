"""Final delivery consistency: CAD inventory, links, archives, syntax and preservation."""
from pathlib import Path
import ast,json,re,subprocess,tempfile,hashlib,zipfile
R=Path(__file__).resolve().parents[1];PR=R.parents[1]
for p in R.rglob('*.py'):ast.parse(p.read_text())
v=json.loads((R/'output/verification.json').read_text());assert v['sampled_clearance_pass'] and v['changed_pair_checks']>8000
mm=json.loads((R/'output/motor_mount_checks.json').read_text());assert mm['pass_all'] and mm['legacy_orientation_rejected'] and len(mm['foot_checks'])==6
cc=json.loads((R/'output/clamp_connectivity_checks.json').read_text());assert cc['pass_all'] and not cc['manufacturing_release']
ad=json.loads((R/'output/adjustment_checks.json').read_text());assert ad['pass_all']
scripts=0;links=[]
for p in list((R/'output').glob('*.html'))+list(R.glob('*.html')):
 s=p.read_text()
 for i,js in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
  f=Path(tempfile.gettempdir())/f'transom-p-{p.stem}-{i}.js';f.write_text(js)
  subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',str(f)],check=True,capture_output=True);scripts+=1
 for u in re.findall(r'(?:href|src)="([^"]+)"',s):
  if u.startswith(('https:','http:','data:','#')):continue
  assert (p.parent/u).resolve().is_file(),(p,u);links.append(u)
subprocess.run(['git','diff','--exit-code','b4f1d73','--','revisions/rev-o-fabrication','revisions/rev-n-integrated','revisions/rev-i-load-path'],cwd=PR,check=True,capture_output=True)
d=json.loads((R/'output/model_data.json').read_text());
for name in ('new_compare.html','motion_review.html'):
 embedded=json.loads(re.search(r'const D=(.*?),report=',(R/'output'/name).read_text()).group(1));assert embedded==d,name
parts=d['parts'];bom=json.loads((R/'research/bom.json').read_text());byid={q['id']:q for q in bom}
# P1/P2/P3 repair existing-part representations; purchased quantities and cuts stay fixed.
prior=json.loads(subprocess.check_output(['git','show','rev-p-value-prototype:revisions/rev-p-value/output/model_data.json'],cwd=PR))
prior_parts={q['name']:q for q in prior['parts']}
geometry_changes=[q['name'] for q in parts if any(q[k]!=prior_parts[q['name']][k] for k in ('vertices','faces'))]
assert set(geometry_changes)=={'GM37_motor_envelope','GM37_output_shaft','Motor_clamp_88','Direct_pipe_clamp_-145','Direct_pipe_clamp_-40'},geometry_changes
md=json.loads((R/'output/motor_drawing_checks.json').read_text());assert md['pass_all']
assert md['native_sha256']==hashlib.sha256((R/'cad/transom_value_rev_p.FCStd').read_bytes()).hexdigest()
assert 'HOLD' in byid['C01']['notes'] and 'HOLD' in byid['F34']['notes']
assert '2800-series' in byid['F25']['url']
assert 'next.henkel' in byid['F35']['url']
prior_bom=json.loads(subprocess.check_output(['git','show','rev-p-value-prototype:revisions/rev-p-value/research/bom.json'],cwd=PR))
assert [(q['id'],q['sku'],q['quantity']) for q in bom]==[(q['id'],q['sku'],q['quantity']) for q in prior_bom]
assert len(byid)==len(bom);assert all(q['url'].startswith('https://') for q in bom)
def count(prefix):return sum(q['name'].startswith(prefix) for q in parts)
assert count('Direct_pipe_clamp_')==2 and count('Internal_pivot_pin_')==2 and count('Extension_spring_')==2
assert count('Internal_stop_sleeve_')==2 and count('Internal_torsion_')==0 and count('Internal_spring_sleeve_')==0
checks=[]
for sku,bomid in [('QFM-0608-03','P08'),('1521-0008-0080','P01'),('1521-0008-0020','P02'),('1502-0006-0080','P05'),('2807-0609-0500','P06'),('90323A338','P07'),('2915-0001-0002','P09'),('1502-0006-0060','V01'),('1502-0006-0110','V02'),('1502-0006-0050','V03')]:
 n=sum(q['sku']==sku for q in parts);assert n==byid[bomid]['quantity'],(sku,n,byid[bomid]['quantity']);checks.append(dict(sku=sku,quantity=n,bom_id=bomid))
for length,bomid in [(20,'B20'),(25,'B25'),(30,'B30')]:
 n=sum(q['name'].startswith('Extension_anchor_') and q['sku']==f'ISO7380-1 M4x{length}' for q in parts);assert n==byid[bomid]['quantity']
nuts=count('Joint_nut_')+sum(q['name'].startswith('Enclosure_') and q['name'].endswith('_nut') for q in parts)+sum(q['name'].startswith('Extension_anchor_') and q['name'].endswith(('_clampnut','_retainer')) for q in parts)+count('Internal_stop_nut_');assert nuts==byid['F30']['quantity']==28
washers=count('Joint_washer_f_')+sum(q['name'].startswith('Extension_anchor_') and '_washer_' in q['name'] for q in parts);assert washers==byid['F32']['quantity']==12
manifest=json.loads((R/'cut-files/manifest.json').read_text())['parts'];assert len(manifest)==9
assert sum(q['quantity'] for q in manifest if not q['id'].startswith('P09'))==11
# Unchanged flat contours are intentionally identical, not inadvertently regenerated revisions.
changed=[]
for q in manifest:
 assert subprocess.check_output(['git','show','rev-p-value-prototype:revisions/rev-p-value/cut-files/'+q['dxf']],cwd=PR)==(R/'cut-files'/q['dxf']).read_bytes()
 old=PR/'revisions/rev-o-fabrication/cut-files'/q['dxf'].replace('P0','O0',1)
 if old.read_bytes()!=(R/'cut-files'/q['dxf']).read_bytes():changed.append(q['id'])
assert changed==['P02_fixed_ear','P04_moving_rib'],changed
with zipfile.ZipFile(R/'sendcutsend/Rev_P_SendCutSend.zip') as z:
 assert z.testzip() is None
 ds=[n for n in z.namelist() if n.endswith('.dxf')];assert len(ds)==9
 for n in ds:assert z.read(n)==(R/'cut-files'/Path(n).name).read_bytes()
 assert not any(n.endswith(('.FCStd1','.step','.FCStd')) for n in z.namelist())
for rel,sha in json.loads((R/'sendcutsend/SHA256SUMS.json').read_text()).items():assert hashlib.sha256((R/rel).read_bytes()).hexdigest()==sha,rel
old=PR/'revisions/rev-o-fabrication/cad/transom_integrated_rev_o.FCStd';assert hashlib.sha256(old.read_bytes()).hexdigest()=='09b69328e7d6a137ccb89e49aa8b882e07741aa1b3f98b7536f5bacf5ccea041'
report=dict(housing_clamp_envelope_connectivity_pass=True,housing_clamp_vendor_geometry_verified=False,motor_mount_contact_pass=True,python_syntax='pass',browser_scripts=scripts,local_links_checked=len(links),bom_rows=len(bom),all_rows_linked=True,stock_inventory_checks=checks,plain_M4_nuts=nuts,M4_washers=washers,changed_cut_profiles=changed,cut_profiles=9,assembly_cut_pieces=11,optional_fit_coupon=1,zip_matches_cut_masters=True,baseline_O_unchanged=True,new_native_sha256=hashlib.sha256((R/'cad/transom_value_rev_p.FCStd').read_bytes()).hexdigest(),motor_drawing_check_pass=True,manufacturing_release=False,scope='Supplier audit and corrected motor representation; not a complete installation or fabrication release. Stock clamp, pivot retention, bearing bolt depth and protected controls remain open.',physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
