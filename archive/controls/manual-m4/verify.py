"""Targeted M4 release checks. No mechanical regeneration or physical claims."""
from pathlib import Path
from decimal import Decimal
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import csv,hashlib,io,json,math,struct,subprocess,sys,tempfile,unittest,zipfile
R=Path(__file__).resolve().parent;ROOT=R.parents[1];M=ROOT/'revisions/rev-t9-value-drive';O=M/'output';Q=ROOT/'procurement/2026-10-24'
checks=[];measurements={}
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ok(name,value):
 if not value:raise AssertionError(name)
 checks.append(name)
suite=unittest.defaultTestLoader.discover(str(R),pattern='test_*.py');count=suite.countTestCases();stream=io.StringIO();result=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
(R/'test_results.txt').write_text(stream.getvalue());ok('Core and deployed-adapter fault-injection tests',result.wasSuccessful() and count>=49)
sys.path.insert(0,str(R/'firmware'));from io_adapter import CS_VOLTS_PER_AMP,ntc_c
vmin=4.75*2178/(1515+2178);vmax=5.25*2222/(1485+2222)
wet=4.75/(1515+2222);bleed=4.75/(1515*2222/(1515+2222))
measurements.update(input_divider_min_v=vmin,input_divider_max_v=vmax,minimum_endpoint_wetting_ma=wet*1000,regulator_minimum_load_ma=bleed*1000)
ok('Four input dividers stay below 3.2 V and above 0.7x3.3 V at supply/resistor limits',2.31<vmin<vmax<3.2)
ok('Endpoint wetting exceeds 1 mA through divider alone',wet>.001)
ok('Buffered ADC source impedance below0.25 percent of ADC minimum',220/100000<.0025)
ok('Buffered current offset at4.5mV below0.01A',.0045/CS_VOLTS_PER_AMP<.01)
ok('HCT 2 V high threshold compatible with 3.3 V RUN',3.3>2.0)
ok('Regulator minimum load exceeds 5 mA even with unplugged controller',bleed>.005)
ok('Resistor dissipation below quarter-watt rating',5.25**2/1485<.25)
loading=1+2490/2000000;tau=(1000000*(1000000+2490)/(2000000+2490))*1e-7
ok('CS high-impedance loading less than 0.13 percent',loading-1<.0013)
ok('ADC gain includes carrier loading and divider',abs(CS_VOLTS_PER_AMP-1.1/loading/2)<1e-9)
ok('CS filter time constant approximately 50 ms',.049<tau<.051)
# Include filtering, 20 ms sampling and core persistence for a sustained step.
def current_stop(step):
 from controller import Controller
 c=Controller();i=dict(open_cmd=False,close_cmd=False,open_nc=False,close_nc=False,amps=0.,board_c=25.,driver_ok=True,sensor_ok=True)
 for t in range(0,60241,20):c.step(t,i)
 i.update(open_cmd=True,open_nc=True)
 for t in range(60260,60841,20):c.step(t,i)
 assert c.run
 start=t
 for elapsed in range(20,1501,20):
  i['amps']=step*(1-math.exp(-elapsed/1000/tau));out=c.step(start+elapsed,i)
  if not out['run']:return elapsed,out['fault']
 raise AssertionError('Filtered jam never stopped')
hard=current_stop(4.4);jam=current_stop(2.0)
ok('Filtered 4.4 A step stops within 240 ms',hard[0]<=240 and hard[1]=='hard_current')
ok('Filtered 2 A sustained start load trips jam within 700 ms',jam[0]<=700 and jam[1]=='jam')
measurements.update(cs_loading_percent=(loading-1)*100,adc_gain_v_per_a=CS_VOLTS_PER_AMP,cs_filter_tau_ms=tau*1000,filtered_hard_stop_ms=hard[0],filtered_start_jam_stop_ms=jam[0])
for temp in (25,50,65):
 resistance=10000*math.exp(3977*(1/(temp+273.15)-1/298.15));raw=round(65535*resistance/(10000+resistance));ok('NTC conversion '+str(temp)+' C',abs(ntc_c(raw)-temp)<.02)
# Sensitivity, not a temperature-qualified production design.
reg_p=(12.36-4.75)*.060+12.36*.008;reg_t50=40+50*reg_p;reg_t100=40+100*reg_p
supply_peak=4.4*loading*1.1+.068
measurements.update(regulator_loss_w=reg_p,regulator_junction_c_at_50_c_per_w=reg_t50,regulator_junction_c_at_100_c_per_w=reg_t100,supply_peak_a_with_10pct_limit_sensitivity=supply_peak)
ok('60 mA logic-load regulator heat sensitivity below 125 C at 40 C wall air',reg_t100<125)
ok('Current-limit +10 percent plus logic remains below 5 A source/jack rating',supply_peak<5)
import runpy
runpy.run_path(str(R/'verify_assembly.py'),run_name='__main__')
independent=read(R/'independent_assembly_checks.json');ok('Independent manufacturer-copper and3D wall-box reconstruction',independent['pass_all'] and independent['removed_edges']==13)
assembly=read(R/'assembly_checks.json');ok('Complete pad-level assembly topology',assembly['pass_all'] and assembly['terminals']==102 and assembly['cuts']==13)
place=read(R/'placement.json');parts=place['parts'];bw,bh=place['board_mm']
for p in parts:ok('Placement envelope '+p['name'],p['x']>=0 and p['y']>=0 and p['x']+p['w']<=bw and p['y']+p['h']<=bh and p['z']+p['d']<=place['board_component_height_mm'])
for n,p in enumerate(parts):
 for q in parts[n+1:]:ok('Major part separation '+p['name']+' / '+q['name'],p['x']+p['w']<=q['x'] or q['x']+q['w']<=p['x'] or p['y']+p['h']<=q['y'] or q['y']+q['h']<=p['y'])
ok('Wall-board placement fits retained PCB pocket',bw==81.28 and bh==50.8 and place['board_component_height_mm']<=28)
ok('Placement explicitly does not claim manufactured copper routing',place['pin_routing_is_not_a_manufactured_PCB'])
d=read(Q/'purchase_ledger.json');rows=d['items'];by={r['id']:r for r in rows};baseline=read(R/'research/baseline_ve2.json');sel=read(R/'research/selection.json')
ok('Unique current buying references',len(by)==len(rows)==66)
for r in rows:ok('Price extension '+r['id'],Decimal(str(r['buy']))*Decimal(str(r['unit_price']))==Decimal(str(r['line_total'])))
ok('Current merchandise sum',sum(Decimal(str(r['line_total'])) for r in rows)==Decimal('372.72'))
ok('M4.1 delta +19.92',round(d['stock_subtotal_usd']-baseline['stock_subtotal_usd'],2)==d['control_change_usd']==19.92)
ok('No vendor added',set(r['vendor'] for r in rows)==set(r['vendor'] for r in baseline['items']))
ok('No unverified delivered quote or order',d['final_delivered_total_usd'] is None and d['quoted_subtotal_before_tax_and_mcmaster_shipping_usd'] is None and not d['orders_placed'])
ok('Planning figure labeled with previous allowances',d['planning_subtotal_with_previous_freight_and_tariff_allowances_usd']==455.83 and d['tariff_estimate_usd'] is None)
ok('McMaster freight remains unconfirmed',next(b for b in d['baskets'] if b['vendor']=='McMaster-Carr')['shipping_usd'] is None)
for b in d['baskets']:ok('Basket subtotal '+b['vendor'],round(sum(r['line_total'] for r in rows if r['vendor']==b['vendor']),2)==b['subtotal_usd'])
for s in sel['items']:ok('Stocked exact selected control part '+s['id'],s['stock_observed']>=s['quantity'] and by[s['id']]['sku']==s['sku'] and by[s['id']]['buy']==s['quantity'] and by[s['id']]['url']==s['url'])
for r in baseline['items']:
 if r['category']=='mechanism':ok('Mechanical purchased item unchanged '+r['id'],by[r['id']]==r)
cb=read(R/'bom.json')['items'];ok('Control BOM matches current buying set',all(r['quantity']==by[r['id']]['buy'] and r['sku']==by[r['id']]['sku'] and r['unit_price']==by[r['id']]['unit_price'] for r in cb))
with (Q/'digikey_import.csv').open() as f:dk=list(csv.DictReader(f))
ok('Exact 29-line DigiKey/Winco import',len(dk)==29 and {x['Customer Reference'] for x in dk}=={r['id'] for r in rows if r['vendor'] in ('DigiKey','JW Winco')} and all(int(x['Quantity'])==by[x['Customer Reference']]['buy'] for x in dk))
for a,b in [('purchase_ledger.json','current_purchase_ledger.json'),('purchase_ledger.csv','current_purchase_ledger.csv'),('digikey_import.csv','current_digikey_import.csv')]:ok('Review download matches '+a,(Q/a).read_bytes()==(O/b).read_bytes())
for f,h in read(R/'research/mechanical_baseline.json').items():ok('Mechanical native/manufacturing hash unchanged '+f,sha(M/f)==h)
for p in [M/'output/sendcutsend_rev_t9.zip',M/'output/asa_print_rev_t9.zip',M/'output/bom.json']:
 old=subprocess.run(['git','show','HEAD:'+str(p.relative_to(ROOT))],cwd=ROOT,capture_output=True,check=True).stdout;ok('Previous mechanical package unchanged '+p.name,old==p.read_bytes())
changed=subprocess.run(['git','diff','--name-only','HEAD','--','controls/manual-m3'],cwd=ROOT,capture_output=True,text=True,check=True).stdout
ok('Archived M3 not modified',not changed.strip())
ok('Value study has one current-release notice',(O/'value_comparison.html').read_text().count('id="m4-current-notice"')==1)
manifest=read(R/'firmware_manifest.json');ok('Firmware not falsely claimed installed',manifest['installed_on_hardware'] is False)
with zipfile.ZipFile(R/'firmware.zip') as z:
 ok('Firmware archive exact members',set(z.namelist())==set(manifest['files'])|{'firmware_manifest.json'})
 for name,h in manifest['files'].items():ok('Firmware member hash '+name,hashlib.sha256(z.read(name)).hexdigest()==h)
 for p in (R/'firmware').iterdir():
  if p.suffix in ('.py','.uf2'):ok('Deployed source matches ZIP '+p.name,z.read(p.name)==p.read_bytes())
ok('Public firmware ZIP identical',(R/'firmware.zip').read_bytes()==(O/'manual_m4_firmware.zip').read_bytes())
uf=next((R/'firmware').glob('*.uf2')).read_bytes();ok('Runtime UF2 framing',len(uf)%512==0 and struct.unpack_from('<II',uf)==(0x0a324655,0x9e5d5157) and struct.unpack_from('<I',uf,508)[0]==0x0ab16f30)
ok('Runtime RP2040 family ID',struct.unpack_from('<I',uf,28)[0]==0xe48bff56)
# Write preliminary report before link checking so links to it resolve.
report=dict(revision='M4.1',pass_all=True,scope='Digital firmware/electrical/placement/release checks; no assembled-board or thermal qualification',software_tests=count,checks_passed=checks,measurements=measurements,stock_parts_usd=372.72,additional_parts_usd=19.92,shipping_requoted=False,orders_placed=False,installed_on_hardware=False,native_sha256=sha(M/'cad/transom_hybrid_rev_t9.FCStd'),physical_checks_remaining=['Continuity and divided-input voltages','CS gain/current thresholds and real stop timing','Actual field limits/overtravel and tire traction','5V rail load <=60mA and assembled wall-box fit','Motor/head and wall-board hot-duty qualification'])
for p in (R/'verification.json',O/'manual_m4_checks.json',O/'delivery_checks.json'):p.write_text(json.dumps(report,indent=2)+'\n')
links=[];scripts=[]
class Parser(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for k in ('href','src'):
   v=a.get(k)
   if v and not urlsplit(v).scheme and not v.startswith('#'):
    ok('Local review link '+self.path.name+' '+v,(self.path.parent/unquote(urlsplit(v).path)).exists());links.append(v)
  if tag=='script' and 'src' not in a:self.inscript=True;self.code=''
 def handle_data(self,s):
  if getattr(self,'inscript',False):self.code+=s
 def handle_endtag(self,tag):
  if tag=='script' and getattr(self,'inscript',False):scripts.append(self.code);self.inscript=False
for p in list(O.glob('*.html'))+[R/'review.html']:
 x=Parser();x.path=p;x.feed(p.read_text())
with tempfile.TemporaryDirectory(prefix='m4-js-') as tmp:
 for n,s in enumerate(scripts):
  p=Path(tmp)/f'{n}.js';p.write_text(s);job=subprocess.run(['node','--check',str(p)],capture_output=True,text=True);ok('Interactive JS syntax '+str(n),job.returncode==0)
report.update(checks=len(checks),local_links=len(links),javascript_blocks=len(scripts))
for p in (R/'verification.json',O/'manual_m4_checks.json',O/'delivery_checks.json'):p.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('checks_passed','physical_checks_remaining','measurements')},indent=2))
print(json.dumps(measurements,indent=2))
