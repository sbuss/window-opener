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
 for n in ('new_compare.html','motion_review.html','lower_clip_detail.html'):
  if p.name==n:
   embedded=json.JSONDecoder().raw_decode(s[s.index('const D=')+8:])[0]
   assert embedded==json.loads((R/'output/model_data.json').read_text()),n
# Exercise actual shipped spring transform, including the relocated rear station.
# Syntax/mesh equality alone missed a legacy component-name to station-index mismatch.
for filename,datafile in [('old_compare.html','reference/q14_model_data.json'),('new_compare.html','output/model_data.json')]:
 htmltext=(R/'output'/filename).read_text();start=htmltext.index('function spring(');brace=htmltext.index('{',start);depth=1;end=brace+1
 while depth:
  depth+=(htmltext[end]=='{')-(htmltext[end]=='}');end+=1
 fn=htmltext[start:end];data=json.loads((R/datafile).read_text());springs=[p for p in data['parts'] if p['group']=='spring']
 code='const P='+json.dumps(data['parameters'])+';const springs='+json.dumps(springs)+';let release=0;const el=()=>({value:release});'+fn+";for(release=0;release<=8;release++){for(const m of springs){for(const p of m.vertices){const q=spring(p,m);if(!q.every(Number.isFinite))throw Error('Nonfinite spring '+m.name);if(release===0&&q.some((v,i)=>Math.abs(v-p[i])>1e-6))throw Error('Nominal spring moved');}}}"
 with tempfile.NamedTemporaryFile(suffix='.js',mode='w',delete=False) as f:f.write(code)
 subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node',f.name],check=True,capture_output=True)
report['both_springs_animate_finitely_at_nine_poses']=True
old=(R/'output/old_compare.html').read_text()
expected_old=json.loads((R/'reference/q14_model_data.json').read_text())
assert json.JSONDecoder().raw_decode(old[old.index('const D=')+8:])[0]==expected_old
assert hashlib.sha256((R/'reference/q14.FCStd').read_bytes()).hexdigest()=='ff705e0a1a7b7c0e29f9f6e9959c9e15eb322ce61d3eca66e3307cdd133989df'
rows=json.loads((R/'output/bom.json').read_text());ids={r['id']:r for r in rows}
assert len(ids)==len(rows)==60 and all(r['url'].startswith('https://') for r in rows)
for n,num in [('F18',4),('P02',2),('P07',2),('P08',2),('E30',1),('F30',4),('F40',4),('B16',2),('Q01_body',1),('Q02_cover',1),('Q03_front_drop',1),('Q06_rear_drop',1),('F44',2),('Q04_axle',1),('Q05_keeper',1),('C01',1),('C02',1),('E15',4),('S10',2),('S11',1)]:assert ids[n]['quantity']==num
assert not {'D09','D10','F16','F20','F25','F31','V01','B25','D08','F12','P01','P06','F33','F34','F43','V02','V03','B20','B30','F32','F45'}&ids.keys()
with zipfile.ZipFile(R/'machining/rev-q-machining-review.zip') as z:
 expected={'Q01_body.step','Q02_cover.step','Q03_front_drop.step','Q06_rear_drop.step','manifest.json','READ_BEFORE_QUOTING.md','FIT_AUDIT.md','LOAD_PATH_AUDIT.md','SENDCUTSEND_FEASIBILITY.md','Q15_INTERFACE_CONTROL.md','Q04_axle.step','Q05_keeper.step','Q05_keeper_4mm_6061.dxf'}
 assert set(z.namelist())==expected
 for n in expected:
  p=R/'MANUFACTURING.md' if n=='READ_BEFORE_QUOTING.md' else (R/'audit/FIT_AUDIT.md' if n=='FIT_AUDIT.md' else (R/n if n in ('Q15_INTERFACE_CONTROL.md','LOAD_PATH_AUDIT.md','SENDCUTSEND_FEASIBILITY.md') else R/'machining'/n))
  assert z.read(n)==p.read_bytes(),n
seat=json.loads((R/'output/seat_detail_data.json').read_text())
seatpage=(R/'output/spring_seat_detail.html').read_text()
assert json.JSONDecoder().raw_decode(seatpage[seatpage.index('const D=')+8:])[0]==seat
assert seat['native_sha256']==hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()
assert len(seat['parts'])==2 and all(p['faces'] and p['vertices'] for p in seat['parts'])
for key,filename,nativefile in [('q14','old_root_compare.html','reference/q14.FCStd'),('q15','new_root_compare.html','cad/transom_machined_rev_q.FCStd')]:
 data=json.loads((R/'output'/f'{key}_root_detail_data.json').read_text())
 page=(R/'output'/filename).read_text();assert json.JSONDecoder().raw_decode(page[page.index('const D=')+8:])[0]==data
 assert data['native_sha256']==hashlib.sha256((R/nativefile).read_bytes()).hexdigest()
 assert len(data['parts'])==1 and data['parts'][0]['faces']
report['root_comparison_meshes_match_native_snapshots']=True
v=json.loads((R/'output/verification.json').read_text());s=json.loads((R/'output/support_checks.json').read_text());m=json.loads((R/'output/comparison_metrics.json').read_text())
drive=json.loads((R/'output/drivetrain_checks.json').read_text())
assert drive['pass_geometry'] and drive['native_sha256']==v['native_sha256']
assert 'D06' not in ids and ids['Q04_axle']['quantity']==1 and ids['F18']['sku']=='2800-0004-0020'
assert ids['C01']['sku']=='CR3379028' and ids['E05']['sku']=='GST60A12-P1J' and ids['E13']['sku']=='1554V2GY'
assert s['native_sha256']==m['native_sha256']==v['native_sha256']
fit=json.loads((R/'output/fit_audit.json').read_text())
assert fit['native_sha256']==v['native_sha256'] and fit['nominal_checks_pass'] and not fit['all_fits_qualified']
assert ids['E22']['quantity']==2
for filename in ('direct_drop_checks.json','tolerance_checks.json','interface_envelopes.json','export_verification.json'):
 data=json.loads((R/'output'/filename).read_text());assert data['native_sha256']==v['native_sha256']
assert json.loads((R/'output/tolerance_checks.json').read_text())['calculated_budgets_pass']
assert json.loads((R/'output/interface_envelopes.json').read_text())['nominal_envelope_checks_pass']
assert json.loads((R/'output/export_verification.json').read_text())['keeper_dxf_matches_step']
assert json.loads((R/'output/direct_drop_checks.json').read_text())['pass_all']
direct=json.loads((R/'output/direct_drop_checks.json').read_text())
assert direct['front_lower_stem_continuous'] and len(direct['plain_web_seats'])==2
assert direct['rear_foot_neck_area_mm2']>85
assert all(x['side_approach_clear'] and not x['axial_socket_approach'] for x in direct['nut_tool_checks'])
assert all(v<.002 for v in direct['q10_vs_q9_unchanged_geometry_mm3'].values())
rootcheck=json.loads((R/'output/root_section_checks.json').read_text())
assert rootcheck['pass_all'] and rootcheck['native_sha256']==v['native_sha256']
loads=json.loads((R/'output/load_path_checks.json').read_text())
assert loads['native_sha256']==v['native_sha256'] and loads['case_count']==1488 and loads['pass_section_comparison']
covercheck=json.loads((R/'output/cover_revision_checks.json').read_text())
assert covercheck['native_sha256']==v['native_sha256'] and covercheck['pass_all'] and covercheck['closed_central_length_mm']==53
dfm=json.loads((R/'output/sendcutsend_checks.json').read_text())
assert dfm['native_sha256']==v['native_sha256'] and not dfm['as_finished_sendcutsend_compatible'] and not dfm['supplier_acceptance']
assert not dfm['front_haunch']['below_published_minimum_internal_radius']
assert json.loads((R/'output/joint_demand_checks.json').read_text())['native_sha256']==v['native_sha256']
spr=json.loads((R/'output/spring_mount_checks.json').read_text())
assert spr['native_sha256']==v['native_sha256'] and spr['pass_geometry'] and len(spr['holes'])==4
assert all(h['local_plate_thickness_mm']==2 and h['seat_profile_radius_mm']==3.4 for h in spr['holes'])
assert spr['insertion_gauge']['required_hook_throat_min_mm']==2.30
assert spr['contact_profile']['maximum_unloaded_profile_gap_mm']<.01
acc=json.loads((R/'output/spring_acceptance_checks.json').read_text())
assert acc['native_sha256']==v['native_sha256'] and acc['pass_all'] and acc['poses']==60
assert acc['thermal_sensitivity']['minimum_hot_extension_reserve_after_stack_mm']>.35
assert len(s['front_capture'])==5
assert v['export']['native_components']==83 and len(v['machining_files'])==6
assert v['spring_constituent_checks'] and v['shifted_eye_collision_regression']
assert v['sampled_clearance_pass'] and s['pass_all'] and m['bench_cover_lift']['pass_sampled'] and m['pivot_withdrawal']['pass_sampled']
assert hashlib.sha256((R/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest()==v['native_sha256']
assert not subprocess.check_output(['git','diff','a62d462','--','revisions/rev-p-value','revisions/rev-o-fabrication','revisions/rev-i-load-path'],cwd=PR).strip()
report.update(pass_all=True,html_scripts_checked=scripts,local_links_checked=links,bom_rows=len(rows),viewer_mesh_matches=True,archive_matches=True,prior_models_preserved=True,native_sha256=v['native_sha256'],manufacturing_release=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
