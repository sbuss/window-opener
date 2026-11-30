"""Q17 current report fingerprints, archive bytes, BOM links and viewer syntax."""
from pathlib import Path
import json,hashlib,zipfile,re,subprocess,tempfile,urllib.parse
R=Path(__file__).resolve().parents[1]
native=R/'cad/transom_machined_rev_q.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest()
required=['stock_interface_checks','verification','export_verification','load_path_checks','joint_demand_checks','support_checks','fit_audit','interface_envelopes','spring_mount_checks','spring_acceptance_checks','root_section_checks','cover_revision_checks','tolerance_checks','direct_drop_checks','drivetrain_checks','sendcutsend_checks','comparison_metrics','site_batch_0','site_batch_1','site_batch_2','unified_system_checks','q17_validation_run']
for name in required:
 d=json.loads((R/'output'/f'{name}.json').read_text());assert d['native_sha256']==sha,(name,d.get('native_sha256'))
for name,field in [('verification','sampled_clearance_pass'),('export_verification','pass_all'),('stock_interface_checks','nominal_geometry_pass'),('load_path_checks','pass_section_comparison'),('support_checks','pass_all'),('spring_acceptance_checks','pass_all'),('tolerance_checks','calculated_budgets_pass')]:assert json.loads((R/'output'/f'{name}.json').read_text())[field]
assert hashlib.sha256((R/'reference/q15.FCStd').read_bytes()).hexdigest()=='e47a1902fc0290f00b2aa60d14f2f6601bf66dc371664acbc0ba28fbb81bd93e'
bom=json.loads((R/'output/bom.json').read_text());assert len(bom)==77 and len({x['id'] for x in bom})==77 and all(x['url'].startswith('https://') for x in bom)
b={x['id']:x for x in bom};assert b['D05']['quantity']==1 and b['D05']['sku']=='1614-0016-0006' and b['D10']['sku']=='1400-0032-0032' and b['P07']['sku']=='90833A121' and 'P08' not in b and 'T01' not in b
manifest=json.loads((R/'machining/manifest.json').read_text())
with zipfile.ZipFile(R/'machining/rev-q-machining-review.zip') as z:
 for p in manifest['parts']:assert z.read(p['quote_step'])==(R/'machining'/p['quote_step']).read_bytes(),p['id']
 assert z.read('Q17_INTERFACE_CONTROL.md')==(R/'Q17_INTERFACE_CONTROL.md').read_bytes()
local=[];scripts=0
for name in ('comparison.html','motion_review.html','new_compare.html','old_compare.html','lower_clip_detail.html','spring_seat_detail.html','system_review.html'):
 path=R/'output'/name;txt=path.read_text()
 for link in re.findall(r'(?:href|src)="([^"]+)"',txt):
  if link.startswith(('http:','https:','data:','#')):continue
  target=((R.parents[1]/link.lstrip('/')) if link.startswith('/controls/') else (path.parent/urllib.parse.unquote(link.split('#')[0].split('?')[0]))).resolve();assert target.is_file(),(name,link);local.append([name,link])
 for i,script in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',txt,re.S)):
  f=Path(tempfile.gettempdir())/f'window-q17-{name}-{i}.js';f.write_text(script)
  check=subprocess.run(['node','--check',str(f)],capture_output=True,text=True);assert check.returncode==0,(name,check.stderr);scripts+=1
assert (R/'output/q17_comparison.png').is_file()
out=dict(revision='Q17',native_sha256=sha,pass_all=True,current_report_fingerprints=len(required),bom_rows=len(bom),local_links_checked=len(local),browser_scripts_parsed=scripts,review_archive_matches_parts_and_specification=True,q15_preserved=True,q16_preserved=hashlib.sha256((R/'reference/q16.FCStd').read_bytes()).hexdigest()=='c83157de8fbde97cfe90ddedd483d99f65f93e4b0825fcb681f817719bf71656',physical_validation=False,historical_artifacts=['pricing_summary.json is historical Q5 costing,not Q17 total','q13/q14/q15 root detail data and root comparison pages are preserved historical views'],scope='Delivery integrity and declared current report results. Not supplier quote/approval,physical fit,wear/fatigue or hot-service qualification.')
(R/'output/delivery_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
