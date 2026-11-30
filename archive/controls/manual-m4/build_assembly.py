"""Stock1609 pad-level point-to-point plan, manufacturer-grid derived, no custom PCB."""
from pathlib import Path
from collections import defaultdict
import xml.etree.ElementTree as ET
import math,json,csv,html
R=Path(__file__).resolve().parent
b=ET.parse(R/'research/vendor/half.brd').getroot().find('.//board')
# Component-side view: numbered rows left-to-right, A-J top-to-bottom.
ys=[13.97,11.43,8.89,6.35,3.81,-3.81,-6.35,-8.89,-11.43,-13.97]
xs=sorted({float(v.get('x')) for v in b.findall('./signals/signal/via')})
pads={};groups={};cuts=[]
for n,x in enumerate(xs,1):
 for letter,y in zip('ABCDEFGHIJ',ys):pads[f'{letter}{n}']=(round(x+40.64,4),round(25.4-y,4));groups[f'{letter}{n}']=('L' if letter<'F' else 'R')+str(n)
 for rail,y in [('T1',21.59),('T2',19.05),('B1',-19.05),('B2',-21.59)]:pads[f'{rail}.{n}']=(round(x+40.64,4),round(25.4-y,4));groups[f'{rail}.{n}']=rail
# Separate driver header from MCU header on rows4..10; isolate regulator's three pins.
for n in range(4,12):
 cuts.append([f'C{n}',f'D{n}'])
 for l in 'ABC':groups[f'{l}{n}']='DRV'+str(n)
for l in 'ABC':groups[l+'19']='U1'+l
cuts += [['A19','B19'],['B19','C19'],['C19','D19'],['T2.1','T2.2'],['T2.2','T2.3']]

for n in range(1,31):groups[f'T2.{n}']='T2L' if n<2 else 'T2R'
groups['T2.2']='BULK_VIN'

terms=[];used=set();gn={};counts=defaultdict(int)
major=[dict(name='QT Py',x=8.6995,y=20.32,w=20.701,h=17.78,z=2,d=9),dict(name='DRV8874',x=12.7,y=2.54,w=17.78,h=15.24,z=2,d=7),dict(name='HCT DIP14',x=32.39,y=20.09,w=19.3,h=10.62,z=2,d=7),dict(name='MCP6002 DIP8',x=55.68,y=20.09,w=10.56,h=10.62,z=2,d=7),dict(name='L7805 upright',x=46.07,y=8.5,w=4.6,h=10.5,z=2,d=23),dict(name='Bulk470uF',x=1.35,y=3.89,w=10,h=10,z=2,d=21)]
def add(ref,pin,net,pad):
 assert pad not in used,(ref,pin,pad)
 g=groups[pad];assert g not in gn or gn[g]==net,(ref,pin,net,pad,gn.get(g))
 gn[g]=net;used.add(pad);counts[g]+=1;terms.append(dict(ref=ref,pin=str(pin),net=net,pad=pad))
for l,ns in [('E',['RX','FAULT','UNUSED_MISO','UNUSED_MOSI','3V3','GND','MCU5']),('I',['RUN','CLOSE_NC_3','OPEN_NC_3','NTC_ADC','CLOSE_3','OPEN_3','CS_ADC'])]:
 for n,net in enumerate(ns,4):add('MCU',net,net,f'{l}{n}')
for n,net in enumerate(['VM_UNUSED','GND','EN','PH','GND','5V','VREF_UNUSED'],5):
 if n not in (5,11):add('DRV',net,net,'C'+str(n))
for pin,net in enumerate(['PERMIT','RUN','EN','GND','GND','UNUSED_H6','GND'],1):add('HCT',pin,net,'F'+str(12+pin))
for pin,net in zip(range(14,7,-1),['5V','GND','GND','UNUSED_H11','GND','GND','UNUSED_H8']):add('HCT',pin,net,'E'+str(27-pin))
for pin,net in enumerate(['CS_BUF','CS_BUF','CS_FILTER','GND'],1):add('BUF',pin,net,'F'+str(21+pin))
for pin,net in zip(range(8,4,-1),['3V3','NTC_BUF','NTC_BUF','NTC_FILTER']):add('BUF',pin,net,'E'+str(30-pin))
for pin,net,l in [(1,'VIN','A'),(2,'GND','B'),(3,'5V','C')]:add('U1',pin,net,l+'19')
add('CB1','+','VIN','T2.2');add('CB1','-','GND','A2')
# All remaining small parts are upright, <=10mm tall, 2.54..50.8mm termination spacing; sleeve or extend long leads with insulated wire.
components=[]
for k in range(4):components.append((f'R{4+k}','1.5k',['OPEN_CMD','CLOSE_CMD','OPEN_NC','CLOSE_NC'][k],['OPEN_3','CLOSE_3','OPEN_NC_3','CLOSE_NC_3'][k]))
for k in range(4):components.append((f'R{8+k}','2.2k',['OPEN_3','CLOSE_3','OPEN_NC_3','CLOSE_NC_3'][k],'GND'))
components += [('R1','3.9k','PERMIT','GND'),('R2','3.9k','RUN','GND'),('R3','3.9k','PH','GND'),('R12','1M','CS','CS_FILTER'),('R13','1M','CS_FILTER','GND'),('R14','10k','3V3','FAULT'),('R15','10k','3V3','NTC_FILTER'),('R16','1.5k','5V','GND'),('R17','2.2k','5V','GND'),('R18','220','CS_BUF','CS_ADC'),('R19','220','NTC_BUF','NTC_ADC'),('D1','1N4148 anode/cathode','OPEN_NC','PERMIT'),('D2','1N4148 anode/cathode','CLOSE_NC','PERMIT'),('D3','1N5817 anode/cathode','5V','MCU5'),('C_IN','330n','VIN','GND'),('C_U1','100n','5V','GND'),('C_HCT','100n','5V','GND'),('C_CS','100n','CS_FILTER','GND'),('C_NTC','100n','NTC_FILTER','GND'),('C_BUF','100n','3V3','GND')]
# Restrict lead/body positions outside modules, ICs and mounting keepouts.
def clear(p):
 x,y=pads[p]
 # Stock power-rail holes can carry low-current logic and passive terminations.
 for m in major:
  if m['x']-.95<x<m['x']+m['w']+.95 and m['y']-.95<y<m['y']+m['h']+.95:return False
 for hx in (3.81,77.47):
  if math.hypot(x-hx,y-25.4)<4.2:return False
 return True
bodies=[];placements=[]
direct_caps={'C_IN':('U1','1','2'),'C_U1':('U1','3','2'),'C_HCT':('HCT','14','7'),'C_BUF':('BUF','8','4')}
for ref,value,n1,n2 in components:
 if ref in direct_caps:
  ic,a,b=direct_caps[ref]
  for pin,net,target in [(1,n1,a),(2,n2,b)]:
   t=next(t for t in terms if t['ref']==ic and t['pin']==target);terms.append(dict(ref=ref,pin=str(pin),net=net,pad=t['pad'],connection='direct component-side lead joint'))
  continue
 candidates=[]
 for p in pads:
  if p in used or not clear(p) or counts[groups[p]]>=(20 if '.' in p else 4) or (groups[p] in gn and gn[groups[p]]!=n1):continue
  x,y=pads[p]
  if any(math.hypot(x-a,y-b)<2.6 for a,b in bodies):continue
  for q in pads:
   if q in used or not clear(q) or counts[groups[q]]>=(20 if '.' in q else 4) or groups[q]==groups[p] or (groups[q] in gn and gn[groups[q]]!=n2):continue
   d=math.dist(pads[p],pads[q])
   if 2.53<=d<=50.8:
    score=d+(0 if groups[p] in gn else 2)+(0 if groups[q] in gn else 2)
    # Buffer bypass at DIP8 supply; short high-Z leads.
    if ref in ('C_BUF','C_CS','R12','R13'):score+=.8*math.dist(pads[p],(59,22))
    candidates.append((score,p,q))

 assert candidates,('No placement',ref)
 _,p,q=min(candidates);add(ref,1,n1,p);add(ref,2,n2,q);bodies.append(pads[p]);placements.append(dict(ref=ref,value=value,pads=[p,q],body_xy=list(pads[p])))
# A daisy chain joins all separated strips of each net, using one free pad per wire end.
by_net=defaultdict(set)
for t in terms:by_net[t['net']].add(groups[t['pad']])
wireholes={g:[p for p in pads if groups[p]==g and p not in used] for g in gn}
piggyback=[]
for g,holes in wireholes.items():
 if not holes:
  p=next(t['pad'] for t in terms if groups[t['pad']]==g);holes.append(p);piggyback.append(p)
wires=[]
for net,gs in by_net.items():
 gs=set(gs);first=max(gs,key=lambda g:(len(wireholes[g]),g));connected={first};gs.remove(first)
 while gs:
  choices=[(math.dist(pads[wireholes[a][0]],pads[wireholes[b][0]]),a,b) for a in connected if wireholes[a] for b in gs if wireholes[b]]
  assert choices,('Jumper capacity',net)
  _,a,b=min(choices,key=lambda c:(-len(wireholes[c[2]]),c[0],c[1],c[2]));p=wireholes[a].pop(0);q=wireholes[b].pop(0);wires.append(dict(net=net,from_pad=p,to_pad=q));used.update([p,q]);gs.remove(b);connected.add(b)
# External connections use component-side insulated pigtails on these named terminals.
external={net:next(t['pad'] for t in terms if t['net']==net) for net in ['VIN','GND','5V','OPEN_CMD','CLOSE_CMD','OPEN_NC','CLOSE_NC','CS','FAULT','NTC_FILTER']}
plan=dict(revision='M4.1',board_sku='1609',board_mm=[81.28,50.8],view='Component side; rows1..30 left-to-right; A..J top-to-bottom; do not mirror',pads=pads,groups=groups,cuts=cuts,terminals=terms,passives=placements,jumpers=wires,piggyback_pads=piggyback,external=external,major_parts=major)
(R/'assembly_map.json').write_text(json.dumps(plan,indent=2)+'\n')
# Independently union cut-board groups and explicit jumpers; every assembled net must match.
parent={g:g for g in gn}
def root(g):
 while parent[g]!=g:g=parent[g]
 return g
for w in wires:
 a=root(groups[w['from_pad']]);z=root(groups[w['to_pad']]);parent[a]=z
nets=defaultdict(set);roots=defaultdict(set)
for t in terms:nets[root(groups[t['pad']])].add(t['net']);roots[t['net']].add(root(groups[t['pad']]))
assert all(len(x)==1 for x in nets.values()) and all(len(x)==1 for x in roots.values())
assert len(used)==sum('connection' not in t for t in terms)+2*len(wires)-sum(w[k] in piggyback for w in wires for k in ('from_pad','to_pad'))
report=dict(pass_all=True,scope='Nominal pad occupancy, cut-strip topology, jumper connectivity and package envelopes; physical soldering not performed',terminals=len(terms),jumpers=len(wires),cuts=len(cuts),nets=len(roots),board_mm=[81.28,50.8])
(R/'assembly_checks.json').write_text(json.dumps(report,indent=2)+'\n')
md=['# M4.1 exact board assembly','','Use stock Adafruit1609 half-size Perma-Proto. View from component side, row1 at left and row30 at right; A above B..J. Drawing orientation is defined by manufacturer coordinates, not a mirrored solder-side view. Print assembly_map.svg or open it alongside this list.','','## Preparation','','Cut the following copper links on the underside before mounting parts. Cut only between adjacent pads; inspect with magnification and verify every cut is open with a meter. These are trace cuts, not holes or board-outline cutting.','','|Cut|Between pads|','|---|---|']
for n,c in enumerate(cuts,1):md.append(f'|{n}|{c[0]} — {c[1]}|')
md+=['','## Main parts','','QT Py headers: E4..E10 and I4..I10, USB toward row1. Driver components face up: only its five middle logic pins get header pins in C6..C10. Leave VM and VREF unconnected; no power-side header. Driver VIN/GND/OUT1/OUT2 use direct insulated16AWG pigtails, IMODE gets a direct GND jumper, and FAULT/CS get signal pigtails. Insulate the underside of its power pads; prototype copper never carries motor current. See driver_pinout.jpg in the firmware ZIP, or research/vendor/driver_pinout.jpg in the project. Bulk capacitor positive is T2.2, negative A2; its isolated VIN stub is connected directly to driver VIN within20mm. HCT notch toward row1, pins1..7 F13..F19; pins14..8 E13..E19. MCP6002 notch toward row1, pins1..4 F22..F25; pins8..5 E22..E25. Regulator marked face toward row30, IN/GND/OUT at A19/B19/C19; tab grounded, keep clear of wiring. HCT and buffer supply bypass leads run directly to their supply/ground pins, with the C_BUF body beside BUF pin8; the table provides tie points, not permission to lengthen the local bypass leads.','','Mount the board through its two existing3.2mm holes at3.81/77.47mm from its left edge, centered across its width. Use two existing M3×20 screws, four M3 nuts as4.8mm spacer stacks, two upper retaining nuts and four washers. Four M3 nuts and four M3 screws remain for the two field limits. Do not use the printed head cover for electronics mounting.','','## Every component terminal','','One component lead per listed hole, except the four bypass capacitors marked direct IC lead joint: solder their sleeved leads directly to the specified IC/regulator leads above the board. Their supply-side body sits within2mm of the supply pin; they do not occupy another hole. Extended termination spacing for other small parts uses sleeved leads or short insulated extensions, with the body fixed at the gold marker. Resistors/diodes may stand upright, body height<=10mm; sleeve exposed leads. Diode pin1 is anode, pin2 is banded cathode. Capacitors except CB1 are nonpolar. Power/ground bypass connections to IC pins are short component-side leads.','','|Part|Pin|Net|Hole|','|---|---|---|---|']
for t in terms:md.append(f"|{t['ref']}|{t['pin']}|{t['net']}|{t['pad']}{' (direct IC lead joint)' if 'connection' in t else ''}|")
md+=['','## Insulated underside jumpers','','Add all listed jumpers; crossing insulated wires do not connect. Cut to route with slack, not to a straight-line drawing length. Keep solder/lead protrusion below1mm and jumper layering below3mm, leaving the4.8mm board standoff clear. Each jumper endpoint has its own free pad except the isolated regulator leads and bulk ground: those use one insulated component-side piggyback lead, explicitly marked in assembly_map.json. Do not force two leads into their holes. The digital connectivity audit verifies these connections and trace cuts, not the quality of solder joints.','','|Net|From|To|','|---|---|---|']
for w in wires:md.append(f"|{w['net']}|{w['from_pad']}|{w['to_pad']}|")
md+=['','## Field and pigtail connections','','|Connection|Board net/tie point|','|---|---|']
for net,p in external.items():md.append(f'|{net}|{p}|')
md+=['','Join grounds at the driver supply return, with a separate logic return. Connect loop wires exactly as NETLIST.md. Connect NTC bead from NTC_FILTER to GND at the driver PCB. Use component-side piggyback joints with sleeving at the listed tie points; do not add another lead into occupied1.2mm holes. VIN and motor power are direct heavy-wire branches; soldering them to the proto rails would invalidate the plan. Label both ends of every field wire.','','After assembly, verify continuity against the table with boards unpowered, then follow COMMISSIONING.md. No power or motion test has been performed by the software audit.']
(R/'ASSEMBLY.md').write_text('\n'.join(md)+'\n')
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1250 850"><style>text{font:15px system-ui;fill:#263c43}.tiny{font-size:10px}</style><rect width="1250" height="850" fill="#f5f4ee"/><text x="35" y="36" style="font-size:26px;font-weight:bold">M4.1 · Exact stock-board assembly</text><text x="35" y="65">Adafruit1609 · component-side view · 81.28 × 50.8 mm · all jumpers listed in ASSEMBLY.md</text><g transform="translate(60,100) scale(12)"><rect width="81.28" height="50.8" rx="2.54" fill="white" stroke="#657c80" stroke-width=".2"/>']
for number,m in enumerate(major,1):a.append(f'<rect x="{m["x"]}" y="{m["y"]}" width="{m["w"]}" height="{m["h"]}" fill="#d8e2dc" stroke="#738c88" stroke-width=".1"/><text x="{m["x"]+1}" y="{m["y"]+2.5}" style="font-size:1.8px">{number}</text>')
for p,(x,y) in pads.items():a.append(f'<circle cx="{x}" cy="{y}" r=".5" fill="'+('#357382' if p in used else '#ddd')+'"/>')
for c in cuts:
 x1,y1=pads[c[0]];x2,y2=pads[c[1]];x=(x1+x2)/2;y=(y1+y2)/2;a.append(f'<path d="M{x-.7} {y-.7}l1.4 1.4m0 -1.4l-1.4 1.4" stroke="#b14a3a" stroke-width=".2"/>')
for n in range(1,31):a.append(f'<text x="{pads["A"+str(n)][0]-.5}" y="49.5" style="font-size:1.1px">{n}</text>')
for l in 'ABCDEFGHIJ':a.append(f'<text x="-2" y="{pads[l+"1"][1]+.5}" style="font-size:1.4px">{l}</text>')
for p in placements:
 x,y=p['body_xy'];a.append(f'<circle cx="{x}" cy="{y}" r=".9" fill="#d9b46f"/><text x="{x-1}" y="{y-.9}" style="font-size:1px">{p["ref"]}</text>')
a+=['</g><text x="35" y="730">1 QT Py · 2 driver · 3 HCT logic · 4 analog buffer · 5 regulator · 6 bulk capacitor</text><text x="35" y="755">Red ×: underside copper cut. Gold: upright small component. Blue: occupied assembly/jumper pad.</text><text x="35" y="785">The full terminal and jumper tables define every connection; insulated wire crossings are not junctions.</text><text x="35" y="815">Driver power uses direct pigtails. Unused VM/VREF pads stay insulated. No custom circuit board purchase.</text></svg>']
(R/'assembly_map.svg').write_text(''.join(a));print(report)
# Shared placement source for release checks and wall-box drawing.
(R/'placement.json').write_text(json.dumps(dict(board_mm=[81.28,50.8],board_component_height_mm=28,parts=major,pin_routing_is_not_a_manufactured_PCB=True,assembly_map='assembly_map.json'),indent=2)+'\n')
