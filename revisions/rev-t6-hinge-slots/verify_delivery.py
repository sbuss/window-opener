"""Final current-native,quantity,package and document consistency checks."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
from collections import Counter
from urllib.parse import unquote
import csv,hashlib,json,re,subprocess,tempfile,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1];native=R/'cad/transom_hybrid_rev_t6.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest()
reports=['hinge_slot_checks','geometry_hinge_-1','geometry_hinge_1','supplier_config_checks','supplier_geometry_checks','build_report','geometry_checks','geometry_slot_-3','geometry_slot_3','export_verification','print_checks','load_checks','mount_alignment_checks','countersunk_checks','cover_retention_checks','sleeve_substitution_checks']
for name in reports:
 d=json.loads((R/'output'/f'{name}.json').read_text());assert d['native_sha256']==sha,name
 if 'pass_all' in d:assert d['pass_all'],name
alignment=json.loads((R/'output/mount_alignment_checks.json').read_text())
assert not alignment['bearing_axis_depends_on_sheet_bend_angle'] and not alignment['manufactured_alignment_verified']
assert hashlib.sha256((ROOT/'revisions/rev-t-standardized/cad/transom_hybrid_rev_t.FCStd').read_bytes()).hexdigest()=='dae725f36e6ebe69c0c5f1e7c20b15b1f1c8bd0f4a864fe33ef62ba869082274'
assert hashlib.sha256((ROOT/'revisions/rev-t1-floor-bearing/cad/transom_hybrid_rev_t1.FCStd').read_bytes()).hexdigest()=='396afd18238a0f63dcff1891b5c5c7d90be2ad7cd5b32a99b5a519e5155d8dc7'
assert hashlib.sha256((ROOT/'revisions/rev-t3-top-cover/cad/transom_hybrid_rev_t3.FCStd').read_bytes()).hexdigest()=='732438a3610ab24b79250b49ea6c21f2f6fc63083b58b1dde10045dcacfe3bbd'
baseline=ROOT/'revisions/rev-s2-rear-entry/cad/transom_hybrid_rev_s2.FCStd'
assert hashlib.sha256(baseline.read_bytes()).hexdigest()=='11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41'
assert hashlib.sha256((ROOT/'revisions/rev-t2-countersunk/cad/transom_hybrid_rev_t2.FCStd').read_bytes()).hexdigest()=='4fcc478033dd77dcf59e984f56eca8e378a3719ed549822dad39fcd2682cb3d4'
M=json.loads((R/'machining/manifest.json').read_text());assert M['parts'][0]['bend']['count']==5 and len(M['parts'][0].get('countersinks',[]))==4 and M['parts'][0]['quote_geometry']=='minor_holes_only'
rows=json.loads((R/'output/bom.json').read_text());by={r['id']:r for r in rows};assert len(by)==len(rows)==28
assert by['T2_M4_CS20']['quantity']==by['T2_M4_CS20']['order_quantity']==8
assert by['T2_M4_CS12']['quantity']==by['T2_M4_CS12']['order_quantity']==4
assert by['T_N4']['quantity']==6 and by['T_N5']['quantity']==2
assert by['T2_FIN4']['quantity']==4 and by['T2_FIN5']['quantity']==1 and by['T_W5']['quantity']==3
assert by['H07']['sku']=='SF5X70SS'
assert by['H11']['sku']=='92871A063' and by['H11']['vendor']=='McMaster-Carr' and by['H11']['line_total_usd']==3.84
assert not any(r['vendor']=='Mouser' for r in rows)
assert by['P03']['sku']=='1521-0008-0040' and by['H01']['sku']=='237-AL-30-30-A-EL'
D=json.loads((R/'output/model_data.json').read_text());parts=D['parts'];skus=Counter(p['sku'] for p in parts)
assert skus['M4x20 DIN7991 A2']==8 and skus['M4x12 DIN7991 A2']==4 and skus['M5x70 DIN7991 A2']==1
assert not any('DIN912' in k or 'DIN933' in k for k in skus)
assert skus['DIN125 M4 A2 WF4SS']==4
assert skus['DIN934 M4 A2']==6 and skus['DIN980 M5 A2 AML5SS']==2
assert skus['WFNSH4SS']==4 and skus['WFNSH5SS']==1
assert sum(v for k,v in skus.items() if k.startswith('DIN9021 M5'))==3
assert any(p['name']=='Stock_bearing_floor_clamp' for p in parts)
assert by['D10']['sku']=='1400-0032-0032' and by['D10']['quantity']==1
assert by['S32']['quantity']==2 and by['T2_M4_CS12']['sku']=='SF4X12SS'
assert skus['1502-0006-0030']==2
assert len([p for p in parts if p['name'].startswith('T_top_screw_')])==2
assert all(not p['spring_moving'] and p['group']=='adapter' for p in parts if p['name'] in ['Spring_bottom_washer','Spring_adjust_locknut','Spring_stop_sleeve'])
money=lambda a:Decimal(str(a)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
for r in rows:assert money(Decimal(str(r['order_quantity']))*Decimal(str(r['unit_price_usd'])))==money(r['line_total_usd'])
assert sum((money(r['line_total_usd']) for r in rows),Decimal(0))==money(json.loads((R/'output/parts_summary.json').read_text())['stock_purchase_subtotal_usd'])
with (R/'output/bom.csv').open() as f:csvrows=list(csv.DictReader(f))
assert [r['id'] for r in csvrows]==[r['id'] for r in rows]
assert sum(float(r['quantity']) for r in rows if r['id']!='F35')==57
links=0;scripts=0
for f in list(R.glob('*.md'))+list((R/'sendcutsend').glob('*.md')):
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if link.startswith(('http:','https:','#')):continue
  assert (f.parent/unquote(link.split('#')[0])).resolve().exists(),(f.name,link);links+=1
for f in (R/'output').glob('*.html'):
 s=f.read_text()
 for link in re.findall(r'href="([^"]+)"',s):
  if link.startswith(('http:','https:','#','/baseline')):continue
  assert (f.parent/unquote(link)).resolve().is_file(),(f.name,link);links+=1
 for script in re.findall(r'<script>(.*?)</script>',s,re.S):
  with tempfile.NamedTemporaryFile(mode='w',suffix='.js') as t:
   t.write(script);t.flush();p=subprocess.run(['node','--check',t.name],capture_output=True,text=True);assert p.returncode==0,p.stderr
  scripts+=1
for folder,name in [('sendcutsend','sendcutsend_rev_t6.zip'),('print','asa_print_rev_t6.zip')]:
 with zipfile.ZipFile(R/'output'/name) as z:
  files=[f for f in (R/folder).iterdir() if f.is_file()];assert set(z.namelist())=={f.name for f in files}
  for f in files:assert z.read(f.name)==f.read_bytes()
assert json.loads((R/'output/browser_checks.json').read_text())['pass_all']
assert (R/'output/S01_base_T6.step').read_bytes()==(R/'sendcutsend/S01_base.step').read_bytes()
supplier=json.loads((R/'output/supplier_config_checks.json').read_text())
assert supplier['uploaded_step_sha256']==hashlib.sha256((R/'output/S01_base_T6.step').read_bytes()).hexdigest()
assert supplier['relief_warnings']==0 and not supplier['deformation_waiver_accepted'] and supplier['countersink_count']==4 and len(supplier['bend_rotations_deg'])==5
assert not supplier['purchase_made']
assert supplier['uploaded_hanger_sha256']==hashlib.sha256((R/'output/S02_rear_hanger_T6.step').read_bytes()).hexdigest()
assert not json.loads((R/'research/T3_supplier_regression_failure.json').read_text())['pass_all']
report=dict(native_sha256=sha,pass_all=True,stock_SKUs=28,required_pieces=57,T1_required_pieces=61,stock_subtotal_usd=float(sum(money(r['line_total_usd']) for r in rows)),T1_stock_subtotal_usd=147.74,M4x20_countersunk_screws=8,top_cover_screws=2,M4x12_countersunk_screws=4,M5x70_countersunk_adjuster=1,M4_finishing_washers=4,M5_finishing_washers=1,OEM_wheel_screws=4,local_links=links,JavaScript_blocks=scripts,packages_match=True,T2_native_preserved=True,T1_native_preserved=True,T_native_preserved=True,S2_native_preserved=True,physical_validation=False,supplier_preflight_accepted=False,supplier_online_configuration_accepted=True,saved_cart_reference=supplier['saved_cart_reference'],cart_subtotal_usd=supplier['cart_subtotal_usd'],bearing_axis_depends_on_sheet_bend_angle=False,manufactured_alignment_verified=False)
(R/'output/delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
