"""Independent copper reconstruction from manufacturer Eagle, not allocator groups."""
from pathlib import Path
from collections import defaultdict
import json,math,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parent;p=json.loads((R/'assembly_map.json').read_text());b=ET.parse(R/'research/vendor/half.brd').getroot().find('.//board')
xy={tuple(v):k for k,v in p['pads'].items()};parent={k:k for k in p['pads']}
def root(x):
 while parent[x]!=x:x=parent[x]
 return x
def join(a,b):parent[root(a)]=root(b)
cut={frozenset(x) for x in p['cuts']};removed=set();count=0
for w in b.findall('./signals/signal/wire'):
 a=(round(float(w.get('x1'))+40.64,4),round(25.4-float(w.get('y1')),4));z=(round(float(w.get('x2'))+40.64,4),round(25.4-float(w.get('y2')),4))
 assert a in xy and z in xy,(a,z)
 edge=frozenset((xy[a],xy[z]))
 if edge in cut:removed.add(edge)
 else:join(xy[a],xy[z]);count+=1
assert removed==cut,('Cut not on copper',cut-removed)
# Compare all derived board groups with source groups before jumpers.
for a in parent:
 for z in parent:assert (root(a)==root(z))==(p['groups'][a]==p['groups'][z]),('Copper mismatch',a,z)
for w in p['jumpers']:join(w['from_pad'],w['to_pad'])
nets=defaultdict(set);connected=defaultdict(set)
for t in p['terminals']:nets[root(t['pad'])].add(t['net']);connected[t['net']].add(root(t['pad']))
assert all(len(v)==1 for v in nets.values()),'Short circuit'
assert all(len(v)==1 for v in connected.values()),'Open circuit'
# QT Py header pads are independently transformed from its manufacturer Eagle file.
q=ET.parse(R/'research/vendor/qtpy.brd').getroot().find('.//board')
import re
for element in ('JP1','JP3'):
 e=q.find("./elements/element[@name='%s']"%element);pkg=q.find("./libraries/library/packages/package[@name='1X07_CASTEL']")
 angle=math.radians(float(e.get('rot')[1:]));cx=float(e.get('x'));cy=float(e.get('y'))
 for pad in pkg.findall('pad'):
  if not pad.get('name').isdigit():continue
  x=float(pad.get('x'));y=float(pad.get('y'));ox=cx+x*math.cos(angle)-y*math.sin(angle);oy=cy+x*math.sin(angle)+y*math.cos(angle)
  physical=(round(oy+8.6995,4),round(38.1-ox,4));ref=q.find("./signals/signal/contactref[@element='%s'][@pad='%s']/.."%(element,pad.get('name'))).get('name')
  net={'RX':'RX','SCK':'FAULT','MISO':'UNUSED_MISO','MOSI':'UNUSED_MOSI','+3V3':'3V3','+5V':'MCU5','GND':'GND','TX':'RUN','SCL':'CLOSE_NC_3','SDA':'OPEN_NC_3','A3':'NTC_ADC','A2':'CLOSE_3','A1':'OPEN_3','A0':'CS_ADC'}[ref]
  terminal=next(t for t in p['terminals'] if t['ref']=='MCU' and t['net']==net)
  assert tuple(p['pads'][terminal['pad']])==physical,(net,physical)
# 3D wall fit, including the deliberate jack-over-MCU stack.
major=p['major_parts'];boxes=[]
for m in major:boxes.append(dict(name=m['name'],x=m['x']+2,y=m['y']+4,z=m['z']+6.4,w=m['w'],h=m['h'],d=m['d']))
boxes += [dict(name='Jack',x=0,y=22,z=26,w=25,h=16,d=14),dict(name='Fuse',x=90,y=0,z=0,w=40,h=26,d=26),dict(name='Toggle',x=90,y=32,z=18,w=22,h=22,d=22),dict(name='Conduit',x=113,y=32,z=0,w=17,h=22,d=22)]
for v in boxes:assert all(v[a]>=0 and v[a]+v[d]<=n for a,d,n in [('x','w',130),('y','h',60),('z','d',40)]),('Box envelope',v)
for i,a in enumerate(boxes):
 for z in boxes[i+1:]:assert any(a[k]+a[d]<=z[k] or z[k]+z[d]<=a[k] for k,d in [('x','w'),('y','h'),('z','d')]),('Collision',a['name'],z['name'])
report=dict(pass_all=True,manufacturer_trace_edges=count+len(removed),removed_edges=len(removed),pads=len(parent),net_count=len(connected),terminals=len(p['terminals']),jumpers=len(p['jumpers']),wall_box_parts=len(boxes),scope='Source-copper connectivity and nominal3D envelope reconstruction, not physical solder/build validation')
(R/'independent_assembly_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
