"""Verify purchasing arithmetic, release consistency, archives, links and preserved CAD."""
from pathlib import Path
from decimal import Decimal
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import csv,hashlib,json,subprocess,tempfile,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[2];M=ROOT/'revisions/rev-t9-value-drive';O=M/'output';C=ROOT/'controls/manual-m3'
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
d=read(R/'selected_set.json');rows=d['items'];by={r['id']:r for r in rows};checks=[]
def ok(name,value):
 assert value,name
 checks.append(name)
ok('Unique buying references',len(by)==len(rows))
for r in rows:ok('Exact price extension '+r['id'],Decimal(str(r['buy']))*Decimal(str(r['unit_price']))==Decimal(str(r['line_total'])))
ok('Merchandise arithmetic',sum(Decimal(str(r['line_total'])) for r in rows)==Decimal(str(d['stock_subtotal_usd'])))
ok('Basket quantities and prices',all(round(sum(r['line_total'] for r in rows if r['vendor']==b['vendor']),2)==b['subtotal_usd'] and sum(r['vendor']==b['vendor'] for r in rows)==b['lines'] for b in d['baskets']))
ok('Shipping allowance arithmetic',round(sum(b['shipping_usd'] or 0 for b in d['baskets']),2)==d['known_shipping_usd'])
ok('Comparison arithmetic',round(d['stock_subtotal_usd']+d['known_shipping_usd']+d['tariff_estimate_usd'],2)==d['quoted_subtotal_before_tax_and_mcmaster_shipping_usd'])
ok('Unknown freight and no order remain explicit',d['final_delivered_total_usd'] is None and not d['orders_placed'] and next(b for b in d['baskets'] if b['vendor']=='McMaster-Carr')['shipping_usd'] is None)
canonical=read(R.parent/'purchase_ledger.json')
if 'M4' in canonical['revision']:
 ok('Archived VE2 matches the M4 frozen baseline',read(ROOT/'controls/manual-m4/research/baseline_ve2.json')==d)
else:ok('Current canonical ledger matches',canonical==d)
ok('Matched motor/driver/supply/jack/fuse',all(by[k]['sku']==v for k,v in {'D01':'4742','DRV1':'4035','PS1':'GST60A12-P1J','J1':'721A','F1+spare':'0287005.U'}.items()) and 'R4' not in by)
mech=read(O/'bom.json')
ok('Mechanical BOM exactly matches required pieces and purchased packs',len(mech)==sum(r['category']=='mechanism' for r in rows) and all(m['item']==by[m['id']]['item'] and m['quantity']==by[m['id']]['need'] and m['order_quantity']==by[m['id']]['buy'] and m['order_unit']==by[m['id']]['unit'] and m['line_total_usd']==by[m['id']]['line_total'] for m in mech))
elec=read(C/'bom.json')['items'];baseline_ids={r['id'] for r in read(R/'baseline_m2_bom.json')['items']}-{'R4'}
ok('Electrical BOM exact selected references/quantities/prices',set(m['id'] for m in elec)==baseline_ids and all(m['sku']==by[m['id']]['sku'] and m['quantity']==by[m['id']]['buy'] and m['unit_price']==by[m['id']]['unit_price'] for m in elec))
with ((ROOT/'controls/manual-m4/research/baseline_digikey_import.csv') if 'M4' in canonical['revision'] else R.parent/'digikey_import.csv').open() as f:dk=list(csv.DictReader(f))
ok('DigiKey exact 18-line import, including separate Winco shipment',len(dk)==18 and len({r['Customer Reference'] for r in dk})==18 and all(int(r['Quantity'])==by[r['Customer Reference']]['buy'] for r in dk))
if 'M4' not in canonical['revision']:
 for src,dst in [('purchase_ledger.csv','current_purchase_ledger.csv'),('digikey_import.csv','current_digikey_import.csv')]:ok('Download copy '+dst,(R.parent/src).read_bytes()==(O/dst).read_bytes())
ok('All 54 baseline lines ranked',len(read(R/'ranked_parts.json'))==54)
ok('38 candidate decisions recorded',len(read(R/'candidates.json'))==38)
h=sha(M/'cad/transom_hybrid_rev_t9.FCStd')
baseline_hashes=read(M/'research/baseline_native_hashes.json')
ok('All previous native milestones preserved',all(sha(ROOT/p)==v for p,v in baseline_hashes.items()))
ok('T8 native preserved',sha(ROOT/'revisions/rev-t8-compact-drive/cad/transom_hybrid_rev_t8.FCStd')=='965b2b63f9716f836ffa5f7921fbf25ea119a1b6739fb69b7df3ca04bb4690e8')
ok('Current native and purchasing hash',h==d['native_sha256'])
for f in ['check_suite.json','value_interface_checks.json','export_verification.json','drive_checks.json']:
 q=read(O/f);ok('Current-native passing report '+f,q['pass_all'] and q['native_sha256']==h)
ok('18 mechanical/export jobs',len(read(O/'check_suite.json')['jobs'])==18)
control=read(C/'verification.json');ok('12 manual cases and five keepouts',control['pass_all'] and len(control['logic_cases'])==12 and len(control['placement_keepouts'])==5)
ok('Control report copy matches',control==read(O/'control_verification.json'))
for folder,name in [('sendcutsend','sendcutsend_rev_t9.zip'),('print','asa_print_rev_t9.zip')]:
 files={p.name:p for p in (M/folder).iterdir() if p.is_file()}
 with zipfile.ZipFile(O/name) as z:ok('Exact archive members and content '+name,set(z.namelist())==set(files) and all(z.read(n)==p.read_bytes() for n,p in files.items()))
ok('Matching supplier manifests',read(M/'machining/manifest.json')==read(M/'sendcutsend/manifest.json'))
links=[];scripts=[]
class P(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for k in ('href','src'):
   v=a.get(k)
   if v and not urlsplit(v).scheme and not v.startswith('#'):
    dest=self.path.parent/unquote(urlsplit(v).path);ok('Local link '+self.path.name+' '+v,dest.exists());links.append(v)
  if tag=='script' and 'src' not in a:self.inscript=True;self.code=''
 def handle_data(self,data):
  if getattr(self,'inscript',False):self.code+=data
 def handle_endtag(self,tag):
  if tag=='script' and getattr(self,'inscript',False):self.inscript=False;scripts.append(self.code)
for p in O.glob('*.html'):
 x=P();x.path=p;x.feed(p.read_text())
with tempfile.TemporaryDirectory(prefix='t9-js-') as tmp:
 for i,s in enumerate(scripts):
  p=Path(tmp)/f'{i}.js';p.write_text(s);r=subprocess.run(['node','--check',str(p)],capture_output=True,text=True);ok('JavaScript syntax '+str(i),r.returncode==0)
report=dict(pass_all=True,scope='Desktop release/purchasing integrity; not physical qualification',native_sha256=h,checks=len(checks),stock_lines=len(rows),ranked_baseline_lines=54,candidates=38,local_links=len(links),javascript_blocks=len(scripts),merchandise_usd=d['stock_subtotal_usd'],comparison_with_shipping_allowances_and_tariffs_usd=d['quoted_subtotal_before_tax_and_mcmaster_shipping_usd'],orders_placed=False,checks_passed=checks)
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
if 'M4' not in canonical['revision']:(O/'delivery_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks_passed'},indent=2))
