"""Targeted document/procurement checks; does not rerun or change CAD."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
from urllib.parse import urlparse,unquote
import json,csv,hashlib,re
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
ledger=json.loads((R/'purchase_ledger.json').read_text());rs=ledger['items'];s=ledger['summary']
original=json.loads((ROOT/'revisions/rev-s2-rear-entry/output/bom.json').read_text())
ids=[r['id'] for r in rs]
assert len(ids)==len(set(ids))==85
assert set(r['id'] for r in original).issubset(ids)
assert set(ids)-set(r['id'] for r in original)=={'A01','A02','A03'}
assert len(original)==82
money=lambda n:Decimal(str(n)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
for r in rs:
 assert r['sku'] and r['url'] and r['purchase_note'],r['id']
 assert r['checked']=='2026-10-16'
 if r['price_per_order_unit_usd'] is not None:
  assert r['evidence'],r['id']
  assert money(Decimal(str(r['price_per_order_unit_usd']))*Decimal(str(r['order_quantity'])))==money(r['line_total_usd']),r['id']
  if r['order_quantity']==0:assert r['id']=='E17'
 else:assert r['line_total_usd'] is None
 if r['stage']=='mechanical':assert r['line_total_usd'] is not None
 if r['url'].startswith('http'):assert urlparse(r['url']).scheme=='https'
 else:assert (R/r['url']).resolve().is_file(),(r['id'],r['url'])
known=sum((money(r['line_total_usd']) for r in rs if r['line_total_usd'] is not None),Decimal('0'))
mech=[r for r in rs if r['stage']=='mechanical']
assert len(mech)==32
assert money(known)==money(s['listed_lines_subtotal_usd'])==Decimal('603.06')
assert sum((money(r['line_total_usd']) for r in mech),Decimal('0'))==money(s['mechanical_stock_parts_usd'])==Decimal('154.98')
assert sorted(s['unknown_price_ids'])==sorted(r['id'] for r in rs if r['line_total_usd'] is None)
assert s['not_a_complete_project_total'] and not s['shipping_tax_tariffs_included']
assert s['delivery_zip']=='94131'
byid={r['id']:r for r in rs}
assert byid['H08']['order_quantity']==1 and byid['H08']['order_unit']=='pack of 5'
assert byid['F01']['order_unit']=='pack of 10' and byid['F01']['sku']=='92185A155'
assert byid['H03']['sku']=='SF6X16SS' and byid['H07']['sku']=='BR5X70FSS'
assert byid['P03']['sku']=='1521-0008-0040'
assert byid['E16']['order_quantity']==120 and byid['E16']['line_total_usd']==56.23
assert byid['E23']['order_quantity']==10 and byid['E23']['line_total_usd']==126.27
assert byid['E31']['order_quantity']==5 and byid['E31']['line_total_usd']==12.75
assert all('unavailable' in byid[id]['price_status'] for id in ['E15','E18','S23'])
assert byid['A02']['order_quantity']==1
assert all('A02' in byid[id]['purchase_note'] for id in ['S05_shell','S06_lid'])
with (R/'purchase_ledger.csv').open() as f:csvrows=list(csv.DictReader(f))
assert [r['id'] for r in csvrows]==ids
md=(R/'BUYING_LIST.md').read_text();page=(R/'buying_list.html').read_text()
for id in ids:
 assert '|'+id+'|' in md
 assert '>'+id+'</td>' in page
for file in ['BUYING_LIST.md','SOURCING_NOTES.md']:
 for link in re.findall(r'\]\(([^)]+)\)',(R/file).read_text()):
  if not link.startswith(('http:','https:','#')):assert (R/unquote(link.split('#')[0])).resolve().exists(),(file,link)
native=ROOT/'revisions/rev-s2-rear-entry/cad/transom_hybrid_rev_s2.FCStd'
assert hashlib.sha256(native.read_bytes()).hexdigest()==s['native_sha256']
report=dict(status='PASS',base_ids_reconciled=82,ledger_rows=85,priced_stock_mechanical_rows=32,mechanical_subtotal_usd=154.98,all_priced_lines_subtotal_usd=603.06,unpriced_ids=s['unknown_price_ids'],checks=['unique IDs and complete original-BOM coverage','decimal line/pack totals and vendor grouping','exact key SKUs and quantity-break purchases','unavailable selections and unknown costs explicit','CSV/JSON/Markdown/HTML agreement','relative artifact links exist','preserved native CAD SHA256 matches'],limitation='Public price and document validation only; no supplier checkout quotation, physical fit, electrical completion or manufacturing approval.')
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
