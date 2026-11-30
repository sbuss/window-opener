"""DC graph audit of a reversing circuit, plus release-document consistency.

Ideal switches and forward diodes only; no transient, contact-life or hot-load
simulation. The motor is removed for direct supply-short searches and inserted
as a directed load for each possible polarity search.
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from itertools import product
from urllib.parse import unquote, urlparse
import copy, csv, hashlib, json, re
import xml.etree.ElementTree as ET

R=Path(__file__).resolve().parent; ROOT=R.parents[1]
circuit=json.loads((R/'circuit.json').read_text())
bom=json.loads((R/'bom.json').read_text())

def graph(c,command,open_hit,close_hit,broken=None):
    edges=[]
    def wire(a,b): edges.extend(((a,b),(b,a)))
    for a,b in c['selector'][command]:wire(a,b)
    for limit,hit in zip(c['limits'],(open_hit,close_hit)):
        if not hit and broken!=limit['id']:wire(*limit['nodes'])
    for diode in c['diodes']:
        if broken!=diode['id']:edges.append((diode['anode'],diode['cathode']))
    return edges

def reach(edges,start,end):
    seen={start};pending=[start]
    while pending:
        node=pending.pop()
        for a,b in edges:
            if a==node and b not in seen:seen.add(b);pending.append(b)
    return end in seen

def motion(c,command,lo,lc,broken=None):
    e=graph(c,command,lo,lc,broken)
    assert not reach(e,'PLUS','ZERO'),'direct supply short'
    pos=reach(e,'PLUS','P') and reach(e,'Q','ZERO')
    neg=reach(e,'PLUS','Q') and reach(e,'P','ZERO')
    assert not (pos and neg)
    return 'OPEN' if pos else 'CLOSE' if neg else 'STOP'

states=[]
for cmd,lo,lc in product(('OPEN','OFF','CLOSE'),(False,True),(False,True)):
    expect=cmd if (cmd=='OPEN' and not lo) or (cmd=='CLOSE' and not lc) else 'STOP'
    observed=motion(circuit,cmd,lo,lc)
    assert observed==expect,(cmd,lo,lc,expect,observed)
    states.append(dict(command=cmd,open_limit_actuated=lo,close_limit_actuated=lc,motion=observed))

# Pin assignments must produce the same selector graph, not crossed rails.
for cmd,pairs in circuit['switch_closed_pairs'].items():
    pins=circuit['switch_lugs']
    observed={frozenset((pins[a],pins[b])) for a,b in pairs}
    assert observed=={frozenset(p) for p in circuit['selector'][cmd]}
assert circuit['diodes']==[{'id':'DO','anode':'P','cathode':'X'},{'id':'DC','anode':'Q','cathode':'Y'}]

faults=[]
for i,(limit,command,lo,lc) in enumerate((('LO','OPEN',True,False),('LC','CLOSE',False,True))):
    c=copy.deepcopy(circuit);d=c['diodes'][i]
    # A shorted diode is modeled as a permanent wire in parallel with NC.
    c['limits'].append({'id':'fault','nodes':[d['anode'],d['cathode']]})
    # graph intentionally iterates two real limits, add the short to all selector states.
    c['selector']={k:v+[[d['anode'],d['cathode']]] for k,v in c['selector'].items()}
    assert motion(c,command,lo,lc)==command
    faults.append(f'{d["id"]} short defeats {limit} stopping; circuit is not single-fault tolerant')
    c=copy.deepcopy(circuit);d=c['diodes'][i]
    d['anode'],d['cathode']=d['cathode'],d['anode']
    assert motion(c,command,lo,lc)==command
    reverse='CLOSE' if command=='OPEN' else 'OPEN'
    assert motion(c,reverse,lo,lc)=='STOP'
    faults.append(f'{d["id"]} reversed defeats stop and prevents retreat at {limit}')
    assert motion(circuit,reverse,lo,lc,broken=circuit['diodes'][i]['id'])=='STOP'
    assert motion(circuit,command,False,False,broken=limit)=='STOP'

money=lambda n:Decimal(str(n)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
with (R/'bom.csv').open() as f:rows=list(csv.DictReader(f))
assert len(rows)==len(bom['items'])==14
total=Decimal(0)
for item,row in zip(bom['items'],rows):
    for k,v in item.items():assert str(v)==row[k],(k,v,row[k])
    line=money(Decimal(item['unit_price'])*item['quantity'])
    assert money(row['line_total'])==line
    total+=line
    assert urlparse(item['url']).hostname=='www.digikey.com'
assert total==Decimal('128.80')
assert total-Decimal('21.95')==Decimal('106.85')
assert total-Decimal('21.95')-Decimal('36.92')-Decimal('3.16')-Decimal('4.49')==Decimal('62.28')
assert bom['delivery_zip']=='94131'
md=(R/'PARTS.md').read_text();guide=(R/'README.md').read_text();page=(R/'review.html').read_text()
for item in bom['items']:assert item['url'] in md and item['url'] in page
assert '$128.80' in md and '$128.80' in guide and '$128.80' in page
for f in ['PARTS.md','README.md','SOURCES.md']:
    for link in re.findall(r'\]\(([^)]+)\)',(R/f).read_text()):
        if not link.startswith(('https:','http:','#')) and link!='verification.json':assert (R/unquote(link.split('#')[0])).resolve().is_file(),(f,link)
ET.parse(R/'wiring.svg')
with (R/'wiring.csv').open() as f:wiring=list(csv.DictReader(f))
assert len(wiring)==25 and len({r['connection'] for r in wiring})==25
for ref in ['LO','LC','DO','DC','C1','TVS1']:assert ref in (R/'wiring.svg').read_text()
native=ROOT/'revisions/rev-s2-rear-entry/cad/transom_hybrid_rev_s2.FCStd'
hash_expected='11aea12f1476f9e9d15048a8c76205a3fe77f42547c0aeb5decc28df86f13f41'
assert hashlib.sha256(native.read_bytes()).hexdigest()==hash_expected
loop_m=(2*20+2*4+2*4)*0.3048+1
resistance=0.060*loop_m*(1+0.00393*(65.5555556-20))
report=dict(status='PASS',revision='Manual M1',date='2026-10-23',selector_limit_states=states,
    checks=['12 selector/limit states: polarity, stopped endpoints and retreat',
            'no ideal direct supply short in any state','physical lug net assignments agree with selector',
            'diode fault demonstrations and open-contact inhibition','14 priced rows, CSV/JSON/Markdown/HTML agreement',
            '25 wire connections, local links and SVG XML validity','native S2 CAD hash preserved'],
    fault_findings=faults,subtotal_usd=str(total),native_sha256=hash_expected,
    wire_route_assessment=dict(main_route_ft=20,assumed_each_limit_branch_ft=4,internal_wire_m=1,loop_metres=loop_m,ambient_C=65.5556,ohm_per_m_20C_allowance=0.060,resistance_ohm=resistance,load_current_A=.48,load_drop_V=resistance*.48,stall_current_A=1.6,stall_drop_V=resistance*1.6,stall_wire_loss_W=resistance*1.6**2,excludes="contact/connector/diode losses; physical voltage check required"),
    limits='Ideal DC connectivity and document checks only. No physical electrical build, contact/transient life, installed flag/wire routing, thermal or CAD fit qualification.')
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='selector_limit_states'},indent=2))
