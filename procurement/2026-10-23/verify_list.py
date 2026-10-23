"""Check the final procurement ledger, packaging and preserved CAD artifacts."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import csv, hashlib, json, re, subprocess, tempfile, zipfile
from urllib.parse import unquote, urlparse
R=Path(__file__).resolve().parent;ROOT=R.parents[1];T7=ROOT/'revisions/rev-t7-measured-fit'
D=json.loads((R/'purchase_ledger.json').read_text());items=D['items'];byid={i['id']:i for i in items}
assert len(items)==len(byid)==48
assert len(D['baskets'])==D['fulfillment_groups']==7
assert len({i['vendor'] for i in items})==7
assert sum((Decimal(i['line_total']) for i in items),Decimal(0))==Decimal('326.57')
assert D['stock_subtotal_usd']=='326.57' and D['known_marketplace_shipping_usd']=='16.90'
for basket in D['baskets']:
    rows=[r for r in items if r['vendor']==basket['vendor']]
    assert len(rows)==basket['lines']
    assert sum((Decimal(r['line_total']) for r in rows),Decimal(0))==Decimal(basket['subtotal_usd'])
for r in items:
    assert urlparse(r['url']).scheme=='https' and urlparse(r['url']).netloc
    assert r['checked']=='2026-10-23'
    evidence=ROOT/r['evidence'] if r['evidence'].startswith('procurement/') else R/r['evidence']
    assert evidence.is_file(),evidence
    expected=(Decimal(str(r['unit_price']))*Decimal(str(r['buy']))).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    assert expected==Decimal(r['line_total']),r['id']
observations=json.loads((R/'price_updates.json').read_text())['items']
core=json.loads((T7/'output/bom.json').read_text())
assert len(observations)==len(core)==28
for row in core:
    observed=next(o for o in observations if o['id']==row['id'])
    assert observed['sku']==row['sku'] and Decimal(str(observed['price']))==Decimal(str(row['unit_price_usd']))
assert byid['W1']['buy']==75 and byid['C_TUBE']['sku']=='6959T252'
assert byid['C_TUBE']['buy']==1 and byid['C_TUBE']['unit']=='25 ft length'
assert byid['C_FIT']['buy']==byid['C_NUT']['buy']==2
assert all(byid[k]['buy']==4 for k in ('L_M3_20','L_M3_NUT','L_M3_WASHER'))
with (R/'purchase_ledger.csv').open() as f:csvrows=list(csv.DictReader(f))
assert len(csvrows)==48
for actual,expected in zip(csvrows,items):
    assert actual=={k:str(v) for k,v in expected.items()}
with (R/'digikey_import.csv').open() as f:dk=list(csv.DictReader(f))
assert len(dk)==14
specific={'W1':('216-3051SL013-DS-ND',75),'HS1':('A018B-4-ND',1),'HS2':('A014B-4-ND',1),'DO,DC':('SB560-TDICT-ND',2),'LO,LC':('SW438-ND',2)}
for ref,(sku,qty) in specific.items():
    row=next(r for r in dk if r['Customer Reference']==ref)
    assert row['Part Number']==sku and int(row['Quantity'])==qty
for src,dst in [('purchase_ledger.csv','current_purchase_ledger.csv'),('digikey_import.csv','current_digikey_import.csv')]:
    assert (R/src).read_bytes()==(T7/'output'/dst).read_bytes()
# Preserve every native/STEP/DXF/STL from the current released model. ZIP
# timestamps may change on rebuilding; member contents must remain identical.
tracked=subprocess.check_output(['git','ls-tree','-r','--name-only','5dd47b5','revisions/rev-t7-measured-fit'],cwd=ROOT,text=True).splitlines()
geometry=0
for path in tracked:
    if Path(path).suffix.lower() in ('.fcstd','.step','.stp','.dxf','.stl'):
        baseline=subprocess.check_output(['git','show','5dd47b5:'+path],cwd=ROOT)
        assert baseline==(ROOT/path).read_bytes(),path
        geometry+=1
for name in ('sendcutsend_rev_t7.zip','asa_print_rev_t7.zip'):
    path='revisions/rev-t7-measured-fit/output/'+name
    blob=subprocess.check_output(['git','show','5dd47b5:'+path],cwd=ROOT)
    import io
    with zipfile.ZipFile(io.BytesIO(blob)) as old,zipfile.ZipFile(ROOT/path) as new:
        assert set(old.namelist())==set(new.namelist())
        assert all(old.read(n)==new.read(n) for n in old.namelist())
nativehash=hashlib.sha256((T7/'cad/transom_hybrid_rev_t7.FCStd').read_bytes()).hexdigest()
assert nativehash==D['native_sha256']=='bffbfa0f3dc17b951c01d6e1188632b32c4e22438ba3a09703bdef77f56c86fc'
fit=json.loads((R/'purchase_fit_checks.json').read_text())
assert fit['pass_all'] and all(fit['checks'].values()) and len(fit['checks'])==13
assert fit['native_sha256']==nativehash and fit['conduit']['conduit']=='6959T25'
manual=json.loads((ROOT/'controls/manual-m1/verification.json').read_text())
assert manual['status']=='PASS' and manual['subtotal_usd']=='128.80'
assert manual['wire_route_assessment']['main_route_ft']==20
assert json.loads((T7/'output/delivery_checks.json').read_text())['pass_all']
linkcount=0
for p in (R/'BUYING_LIST.md',R/'buying_list.html',ROOT/'PARTS_TO_BUY.md'):
    text=p.read_text()
    for link in re.findall(r'(?:href|src)="([^"]+)"',text)+re.findall(r'\]\(([^)]+)\)',text):
        if link.startswith(('http:','https:','#')):continue
        assert (p.parent/unquote(link.split('#')[0])).resolve().is_file(),(p,link)
        linkcount+=1
    if p.suffix=='.html':
        for script in re.findall(r'<script[^>]*>(.*?)</script>',text,re.S):
            with tempfile.NamedTemporaryFile(mode='w',suffix='.js') as f:
                f.write(script);f.flush();subprocess.run(['node','--check',f.name],check=True,capture_output=True)
report=dict(status='PASS',purchase_lines=48,fulfillment_groups=7,stock_subtotal_usd='326.57',
    known_marketplace_freight_usd='16.90',observed_core_variants=28,purchase_interface_checks=13,
    unchanged_geometry_files=geometry,unchanged_package_contents=True,local_links_checked=linkcount,
    native_sha256=nativehash,manual_controls='PASS',physical_validation=False,shipping_tax_quote=False)
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
