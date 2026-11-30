"""Check delivered references, report consistency, syntax and original CAD hashes."""
import ast,csv,hashlib,json,math,re,subprocess,tempfile
from pathlib import Path
from urllib.parse import unquote,urlsplit
ROOT=Path(__file__).resolve().parents[1];PROJECT=ROOT.parents[1]
report={}
for p in ROOT.rglob('*.py'):ast.parse(p.read_text(),filename=str(p))
for p in ROOT.rglob('*.FCMacro'):ast.parse(p.read_text(),filename=str(p))
report['python_sources_parse']=True
h=ROOT/'output/motion_review.html';txt=h.read_text()
scripts=re.findall(r'<script\b[^>]*>(.*?)</script>',txt,re.S)
with tempfile.TemporaryDirectory(prefix='transom-rev-i-') as temp:
 for i,s in enumerate(scripts):
  p=Path(temp)/f'review-{i}.js';p.write_text(s)
  subprocess.run(['/Users/sbuss/.nvm/versions/node/v22.21.1/bin/node','--check',str(p)],check=True,capture_output=True)
report['review_javascript_parses']=True
bad=[];count=0
for file in [h]+list(ROOT.glob('*.md')):
 s=file.read_text()
 links=re.findall(r'(?:href|src)="([^"]+)"',s) if file.suffix=='.html' else re.findall(r'\]\(([^)]+)\)',s)
 for link in links:
  u=urlsplit(link)
  if u.scheme or not u.path:continue
  count+=1
  if not (file.parent/unquote(u.path)).exists():bad.append([str(file),link])
assert not bad,bad
report['local_links_checked']=count
p=json.loads((ROOT/'cad/parameters.json').read_text());m=json.loads((ROOT/'output/model_data.json').read_text())
assert p==m['parameters']
v=json.loads((ROOT/'output/verification.json').read_text())
assert v['sampled_clearance_pass'] and v['catalog_fit_complete'] is False
assert v['native_shape_count']==99 and v['export_check']['step_solids']==244
assert json.loads((ROOT/'output/stock_block_verification.json').read_text())['pass']
audit=json.loads((ROOT/'research/stock_audit.json').read_text())
for f in audit['geometry_sources']:
 assert hashlib.sha256((PROJECT/f['path']).read_bytes()).hexdigest()==f['sha256'],f['path']
report['vendor_archives_hash_checked']=len(audit['geometry_sources'])
rows=list(csv.DictReader((ROOT/'parts_list.csv').open()))
assert len(rows)==29 and len({r['id'] for r in rows})==29
for r in rows:
 assert r['sku'] and urlsplit(r['url']).scheme=='https' and urlsplit(r['url']).netloc,r['id']
 assert int(r['packs_to_buy'])==math.ceil(int(r['quantity_needed'])/int(r['quantity_per_pack'])),r['id']
 assert f"]({r['url']})" in (ROOT/'PARTS_LIST.md').read_text(),r['id']
 if r['line_total_usd']:
  assert abs(float(r['line_total_usd'])-int(r['packs_to_buy'])*float(r['price_per_pack_usd']))<.001
assert abs(sum(float(r['line_total_usd']) for r in rows if r['line_total_usd'])-audit['priced_subset_usd'])<.001
report['priced_subset_usd']=audit['priced_subset_usd']
report['mechanical_rows_with_purchase_urls_and_skus']=len(rows)
report['unpriced_rows']=[r['id'] for r in rows if not r['line_total_usd']]
report['all_purchase_pages_live_verified']=False
loads=json.loads((ROOT/'output/load_path_analysis.json').read_text())
assert loads['equilibrium_checks_pass']
assert loads['assumptions']['spring_max_N']<next(c for c in loads['fixed_preload_sensitivity'] if c['pull_lbf']==10 and c['mu']==.4)['fixed_preload_N']
report.update(model_parameters_match=True,cad_clearance_checks_pass=True,force_balance_checks_pass=True,
 spring_qualification='Fails doubled-pull/friction-0.4 screen; force-at-length still unknown in other cases',
 physical_validation=False,live_gui_checked=False)
(ROOT/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
