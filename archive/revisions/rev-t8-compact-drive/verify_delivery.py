"""Final current-native reports,packages,quantities and local-link consistency."""
from pathlib import Path
from collections import Counter
import csv,hashlib,json,re,subprocess,tempfile,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1];native=R/'cad/transom_hybrid_rev_t8.FCStd';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();digest=sha(native)
required=['build_report','check_suite','geometry_checks','mount_alignment_checks','countersunk_checks','cover_retention_checks','hinge_slot_checks','print_checks','supplier_geometry_checks','sleeve_substitution_checks','measured_fit_checks','load_checks','export_verification','fast_drive_envelope_checks','drive_checks','measurement_trace_checks']
required+=['geometry_hinge_'+str(h)+'_slot_'+str(s) for h in (-1,0,1) for s in (-3,0,3) if h or s]
for name in required:
 d=json.loads((R/'output'/(name+'.json')).read_text());assert d['native_sha256']==digest,name
 if 'pass_all' in d:assert d['pass_all'],name
suite=json.loads((R/'output/check_suite.json').read_text());assert all(j['exit_code']==0 for j in suite['jobs']) and suite['combined_hinge_spring_adjustment_cases']==9
M=json.loads((R/'machining/manifest.json').read_text());assert M['revision']=='T8' and len(M['parts'])==4
for row in M['parts']:
 for key in ('quote_step','flat_dxf'):assert (R/'sendcutsend'/row[key]).read_bytes()==(R/'machining'/row[key]).read_bytes()
assert len(M['parts'][0]['countersinks'])==4 and len(M['parts'][0]['tapped_holes'])==2 and M['parts'][0]['bend']['count']==5
assert [p['material'] for p in M['parts']]==['5052-H32','304 stainless','6061-T6','6061-T6']
for line in (R/'sendcutsend/FILES_SHA256.txt').read_text().splitlines():
 expected,name=line.split('  ');assert sha(R/'sendcutsend'/name)==expected
for folder,zname in [('sendcutsend','sendcutsend_rev_t8.zip'),('print','asa_print_rev_t8.zip')]:
 with zipfile.ZipFile(R/'output'/zname) as z:
  files=[p for p in (R/folder).iterdir() if p.is_file()];assert set(z.namelist())=={p.name for p in files}
  assert all(z.read(p.name)==p.read_bytes() for p in files)
rows=json.loads((R/'output/bom.json').read_text());summary=json.loads((R/'output/parts_summary.json').read_text());assert len(rows)==26 and summary['required_pieces_excluding_threadlocker']==57
assert round(sum(r['line_total_usd'] for r in rows),2)==summary['stock_purchase_subtotal_usd']
D=json.loads((R/'output/model_data.json').read_text());c=Counter(p['sku'] for p in D['parts']);assert c['M4x20 DIN7991 A2']==6 and c['M4x12 DIN7991 A2']==6 and c['M5x70 DIN7991 A2']==1
links=0;scripts=0
for f in list((R/'output').glob('*.html'))+list(R.glob('*.md'))+list((R/'sendcutsend').glob('*.md')):
 text=f.read_text()
 for href in re.findall(r'(?:href|src)="([^"]+)"',text)+re.findall(r'\]\(([^)]+)\)',text):
  if href.startswith(('http:','https:','#','javascript:')):continue
  p=(f.parent/href.split('#')[0].split('?')[0]).resolve()
  assert p.is_file(),(str(f.relative_to(R)),href);links+=1
 if f.suffix=='.html':
  for code in re.findall(r'<script[^>]*>(.*?)</script>',text,re.S):
   if not code.strip():continue
   with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
    tmp.write(code);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True,capture_output=True)
   scripts+=1
basehashes=json.loads((R/'research/baseline_native_hashes.json').read_text());assert all(sha(ROOT/p)==h for p,h in basehashes.items())
geometry=[json.loads((R/'output'/(name+'.json')).read_text()) for name in required if name.startswith('geometry')]
release=sum(len(q['release_poses']) for q in geometry);site=sum(len(q['site_poses']) for q in geometry)
report=dict(native_sha256=digest,pass_all=True,checks_verified=len(required),combined_adjustment_cases=9,release_pose_checks=release,site_pose_checks=site,local_links_checked=links,javascript_blocks_checked=scripts,packages_match=True,stock_purchase_lines=26,stock_pieces=57,previous_native_files_preserved=len(basehashes),supplier_online_quote_updated=False,physical_validation=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
