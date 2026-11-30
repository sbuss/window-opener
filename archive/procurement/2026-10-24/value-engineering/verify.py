"""Targeted procurement checks; no physical fit or hot-operation qualification."""
from pathlib import Path
from html.parser import HTMLParser
import csv, hashlib, json, math

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
Q=HERE.parent
MODEL=ROOT/'revisions/rev-t8-compact-drive'
d=json.loads((Q/'purchase_ledger.json').read_text())
base=json.loads((HERE/'baseline_ledger.json').read_text())
rows=d['items']; by={r['id']:r for r in rows}
checks=[]
def check(name,condition):
    checks.append({'name':name,'pass':bool(condition)})
    assert condition,name

check('Unique purchasing references',len(by)==len(rows))
check('Quantities and prices multiply',all(round(r['buy']*r['unit_price'],2)==r['line_total'] for r in rows))
check('Stock subtotal',round(sum(r['line_total'] for r in rows),2)==d['stock_subtotal_usd']==428.13)
check('Basket parts reconcile',round(sum(b['subtotal_usd'] for b in d['baskets']),2)==428.13)
check('Known freight reconciles',round(sum(b['shipping_usd'] or 0 for b in d['baskets']),2)==62.55)
check('No invented McMaster freight',next(b for b in d['baskets'] if b['vendor']=='McMaster-Carr')['shipping_usd'] is None)
check('No fully delivered price',d['final_delivered_total_usd'] is None)
check('Quoted subtotal arithmetic',round(428.13+62.55+31.09,2)==d['quoted_subtotal_before_tax_and_mcmaster_shipping_usd']==521.77)
check('Comparison arithmetic',round(624.11-521.77,2)==d['comparable_reduction_usd']==102.34)
check('Existing seven fulfillment groups',len(d['baskets'])==7)
for b in d['baskets']:
    check(b['vendor']+' basket arithmetic',round(sum(r['line_total'] for r in rows if r['vendor']==b['vendor']),2)==b['subtotal_usd'])
check('Configured McMaster basket',next(b for b in d['baskets'] if b['vendor']=='McMaster-Carr')['subtotal_usd']==134.85)
check('Conduit uses actual ordering units',by['C_TUBE']['buy']==25 and by['C_TUBE']['unit']=='foot' and by['C_TUBE']['unit_price']==1.02)
check('Combined DigiKey/Winco cart',round(sum(b['subtotal_usd'] for b in d['baskets'] if b['vendor'] in ['DigiKey','JW Winco']),2)==143.72)

# These substitutions must not change any mechanical item, quantity or configuration.
for r in base['items']:
    if r['category']=='mechanism':
        check('Mechanical selection '+r['id'],all(by[r['id']][k]==r[k] for k in ['sku','buy','unit','unit_price','line_total']))
native=hashlib.sha256((MODEL/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest()
check('Native CAD preserved',native==base['native_sha256']==d['native_sha256'])
check('No duplicate driver',sum(r['buy'] for r in rows if r['id']=='DRV1')==1 and by['DRV1']['url']=='https://www.pololu.com/product/2991')
check('Wire spool quantities',all(by[i]['buy']==1 for i in ['W16','W22','W22_RESERVE']))
check('Original wire lengths preserved',by['W16']['required_length_ft']==50 and by['W22']['required_length_ft']+by['W22_RESERVE']['required_length_ft']==125)
check('Route plus allowances',50>=2*20+10 and 125>=4*20+16)

od16=.09*25.4;od22=.06*25.4;conduit_id=9.906
fill=(2*od16**2+4*od22**2)/conduit_id**2
check('Nominal six-wire area below prior 24 percent',fill<.24)
wire_max_c=(220-32)*5/9
check('Wire rated above existing 60 C ambient limit',wire_max_c>60)
# Same nominal copper gauge means voltage-drop screening is retained, not improved by claim.
loop_r_60=40*4.016/1000*(1+.00393*(60-20))
wire=dict(conduit_id_mm=conduit_id,power_OD_mm=od16,signal_OD_mm=od22,nominal_area_fill_percent=100*fill,
          wire_max_C=wire_max_c,loop_40ft_16AWG_resistance_60C_ohm=loop_r_60,
          motor_drop_2A_V=2*loop_r_60,motor_drop_7_27A_V=7.27*loop_r_60,
          physical_pull_tested=False,continuous_flex_life_qualified=False)
check('105 C class wire calculation consistent',104<wire_max_c<105)
check('Power loop drop below prior 1.5 V startup allowance',7.27*loop_r_60<1.5)
check('Both tubing packs have adequate length',28*6/12>=4 and 20*6/12>=4)

imports=list(csv.DictReader((Q/'digikey_import.csv').open()))
check('Import has exact live 19 lines',len(imports)==19)
check('No wire or duplicate driver in DigiKey import',not any(r['Customer Reference'] in ['W16','W22','W22_RESERVE','DRV1'] for r in imports))
check('Short tubing SKUs in import',{r['Part Number'] for r in imports if r['Customer Reference'] in ['HS1','HS2']}=={'Q2F5-KIT-ND','Q2F7-KIT-ND'})
check('Winco import separately fulfilled',any(r['Customer Reference']=='H01' for r in imports))
m2=json.loads((ROOT/'controls/manual-m2/bom.json').read_text())
check('M2 BOM matches purchasing quantities',all(r['quantity']==by[r['id']]['buy'] and float(r['unit_price'])==by[r['id']]['unit_price'] for r in m2['items']))
for src,dst in [('purchase_ledger.csv','current_purchase_ledger.csv'),('digikey_import.csv','current_digikey_import.csv')]:
    check('Matching viewer download '+src,(Q/src).read_bytes()==(MODEL/'output'/dst).read_bytes())

evidence=(HERE/'evidence/digikey-shipping.txt').read_text()
check('Destination checkout evidence',all(s in evidence for s in ['Select Shipping Options','$143.72','$25.39','$31.09','$215.28']))
check('Oversized tubing shipments eliminated','Large/Heavy Product' not in evidence)
mc=(HERE/'evidence/mcmaster-revised-cart.txt').read_text()
check('McMaster actual merchandise observation','$134.85' in mc)
check('Actual direct Pololu observation','6.45' in (HERE/'evidence/pololu-direct.txt').read_text())
check('Manufacturer wire temperature evidence',all('220' in (HERE/'evidence'/f).read_text() for f in ['mcmaster-power-wire.txt','mcmaster-signal-wire.txt']))
for f in (HERE/'evidence').glob('*.txt'):
    check('No private contact data in '+f.name,not any(s.lower() in f.read_text().lower() for s in ['Bemis','Bacio','buss@gmail','352-200','352200']))

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        if tag=='a':self.links += [v for k,v in attrs if k=='href']
page=MODEL/'output/parts_list.html';parser=Links();parser.feed(page.read_text())
for link in parser.links:
    if '://' not in link and not link.startswith('#'):
        check('Local viewer link '+link,(page.parent/link.split('#')[0]).exists())
check('Current price visible in shopping page','$521.77' in page.read_text() and '$428.13' in page.read_text())
result=dict(pass_all=all(c['pass'] for c in checks),check_count=len(checks),checks=checks,wire_screen=wire,
            native_sha256=native,geometry_changed=False,circuit_changed=False,physical_validation=False,
            mcmaster_freight_unconfirmed=True,orders_placed=False)
(HERE/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
