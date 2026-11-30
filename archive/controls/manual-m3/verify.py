from pathlib import Path
import json,itertools
R=Path(__file__).resolve().parent;cases=[]
for switch,lo,lc in itertools.product(('neutral','open','close'),(False,True),(False,True)):
 o=switch=='open' and lo;c=switch=='close' and lc;en=o or c;ph=o
 # Manufacturer PH/EN truth table,not copied controller result.
 out1=bool(en and ph);out2=bool(en and not ph)
 result='open' if out1 else 'close' if out2 else 'brake'
 expected='brake' if switch=='neutral' or(switch=='open' and not lo) or(switch=='close' and not lc) else switch
 assert result==expected and not(out1 and out2)
 cases.append(dict(switch=switch,openNC=lo,closeNC=lc,EN=en,PH=ph,out1=out1,out2=out2,result=result))
assert 5-1>1.8 and 4.4*1.1<5
# Wall-box planning keepouts inside a deliberately conservative central130x60x40mm.
# User drills after actual-component placement. These are conservative envelope
# allocations,not claimed manufacturer tolerances or pin-accurate PCB routing.
items=[dict(name='PCB with carrier and components',x=30,y=8,z=5,w=55,h=44,d=28),dict(name='fuse holder pocket',x=90,y=0,z=3,w=40,h=26,d=28),dict(name='toggle rear/pigtail keepout',x=90,y=32,z=20,w=22,h=22,d=20),dict(name='jack rear/pigtail pocket',x=0,y=22,z=12,w=25,h=16,d=18),dict(name='conduit rear pocket',x=113,y=32,z=8,w=17,h=22,d=24)]
for a in items:
 assert all(a[k]>=0 for k in ('x','y','z')) and a['x']+a['w']<=130 and a['y']+a['h']<=60 and a['z']+a['d']<=40
for a,b in itertools.combinations(items,2):
 overlap=all(min(a[k]+a[d],b[k]+b[d])-max(a[k],b[k])>0 for k,d in [('x','w'),('y','h'),('z','d')])
 assert not overlap,(a['name'],b['name'])
report=dict(pass_all=True,logic_cases=cases,driver_mode='PH/EN;PMODEhardground',selected_wire_open_stops=True,power_off_coasts=True,nominal_limit_A=4.4,ten_percent_high_current_limit_sensitivity_A=4.84,source_and_jack_A=5,wall_box_conservative_working_envelope_mm=[130,60,40],placement_keepouts=items,manufacturer_box_dimensions_mm=[150,80,50],not_a_production_PCB_or_measured_box=True,hardware_tested=False)
(R/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 520"><style>text{font:16px system-ui;fill:#263c43}.small{font-size:13px}</style><rect width="850" height="520" fill="#f5f4ee"/><text x="35" y="40" font-size="24">M3 wall control box / placement plan</text><text x="35" y="68">Stock 1591DBK · 150 × 80 × 50 mm · lid removed</text><g transform="translate(55,100) scale(5)"><rect width="130" height="60" fill="white" stroke="#263c43" stroke-width=".5"/>']
for i,a in enumerate(items):
 svg.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["w"]}" height="{a["h"]}" fill="{["#ceddd9","#d9ddbd","#e5d2b4","#bed0df","#bed0df"][i]}" stroke="#617a7e" stroke-width=".3"/><text x="{a["x"]+1}" y="{a["y"]+5}" style="font-size:3px">{i+1}</text>')
svg+=['</g><text x="55" y="430" class="small">1 PCB + driver · 2 fuse pocket · 3 toggle on lid · 4 jack · 5 conduit entry</text><text x="55" y="455" class="small">130 × 60 × 40 mm conservative working volume; leave corner posts clear.</text><text x="55" y="480" class="small">Keepouts include component/lead allowance. Dry-fit before field drilling.</text><text x="55" y="505" class="small">Diagram is a placement plan, not a pin-accurate PCB or drilling template.</text></svg>']
(R/'wall_box_layout.svg').write_text(''.join(svg));print('M3:12logiccases and5nonoverlappingplanningkeepouts pass')
