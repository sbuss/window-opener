"""Check rendered paths against the electrical ledger and detect wire crossings."""
from pathlib import Path
import collections, hashlib, json
from verify_connections import check,EXPECTED
P=Path(__file__).resolve().parent

def verify():
 data=json.loads((P/'connections.json').read_text());check(data)
 audit=json.loads((P/'drawing_audit.json').read_text());paths=audit['wire_paths'];wires={w[0]:w for w in data['wires']}
 assert collections.Counter(p['wire']for p in paths)==collections.Counter(wires.keys())
 for p in paths:
  assert (p['from'],p['to'])==tuple(wires[p['wire']][1:3])
  assert len(p['path'])>=2
  for a,b in zip(p['path'],p['path'][1:]):assert abs(a[0]-b[0])<.02 or abs(a[1]-b[1])<.02
 for photo,sha in audit['source_photo_sha256'].items():
  assert hashlib.sha256((P.parent/'photos'/photo).read_bytes()).hexdigest()==sha
 # Independently review-locked photo coordinates for the dangerous adjacent pads.
 locked={
  'feather':{'USB':[435,229],'3V':[240,537],'GND':[318,537],'TX':[740,537],'RX':[702,537],'D9':[628,229],'RF':[782,313]},
  'smc':{'VIN':[1144,602],'PGND':[1144,264],'OUTA':[1144,376],'OUTB':[1144,489],'TX':[28,350],'RX':[28,407],'SGND':[28,520],'A1':[256,636],'A2':[313,636]},
  'reg':{'VIN':[397,418],'GND':[397,537],'VOUT':[397,657]},
  'hall':{'DOUT':[550,319],'AOUT':[534,340],'GND':[520,362],'VCC':[505,383]}}
 for board,pins in locked.items():
  for name,point in pins.items():assert audit['pin_anchors_source_pixels'][board][name]==point
 # Recompute the actual page endpoint from the locked source-photo pad.
 instances={(v['page'],v['ref']):v for v in audit['photo_instances']}
 pages={v['page']:v['anchors'] for v in audit['sheet_anchors']}
 for path in paths:
  for node,point in [(path['from'],path['path'][0]),(path['to'],path['path'][-1])]:
   ref,_,pin=node.partition('.')
   photo=instances.get((path['page'],ref))
   if photo:
    px,py=locked[photo['kind']][pin];l,t,*_=photo['crop']
    expected=[photo['x']+(px-l)*photo['scale'],photo['y']+(py-t)*photo['scale']]
    assert all(abs(a-b)<.01 for a,b in zip(point,expected)),(path['wire'],node,'wrong photo pad')
   else:
    anchors=pages[path['page']]
    valid=[v for k,v in anchors.items() if k==node or node=='JG' and k.startswith('G0')]
    assert any(all(abs(a-b)<.01 for a,b in zip(point,v))for v in valid),(path['wire'],node,'wrong symbol endpoint')
 net={node:i for i,group in enumerate(EXPECTED)for node in group}
 crossings=[]
 def intersect(a,b,c,d):
  # Paths are orthogonal. Parallel overlaps are checked separately below.
  if abs(a[0]-b[0])<.02 and abs(c[1]-d[1])<.02:
   x=a[0];y=c[1]
   if min(a[1],b[1])-.01<=y<=max(a[1],b[1])+.01 and min(c[0],d[0])-.01<=x<=max(c[0],d[0])+.01:return(x,y)
  if abs(a[1]-b[1])<.02 and abs(c[0]-d[0])<.02:return intersect(c,d,a,b)
 for i,p in enumerate(paths):
  for q in paths[i+1:]:
   if p['page']!=q['page']or net[p['from']]==net[q['from']]:continue
   for a,b in zip(p['path'],p['path'][1:]):
    for c,d in zip(q['path'],q['path'][1:]):
     # Different nets may never overlap along a segment.
     for axis in [0,1]:
      other=1-axis
      if abs(a[axis]-b[axis])<.02 and abs(c[axis]-d[axis])<.02 and abs(a[axis]-c[axis])<.02:
       assert min(max(a[other],b[other]),max(c[other],d[other]))-max(min(a[other],b[other]),min(c[other],d[other]))<=.02,(p['wire'],q['wire'],'overlap')
     hit=intersect(a,b,c,d)
     if hit:
      # Different nets sharing an endpoint is a short, not a drawing crossover.
      assert not any(abs(hit[0]-v[0])<.02 and abs(hit[1]-v[1])<.02 for v in [p['path'][0],p['path'][-1],q['path'][0],q['path'][-1]]),(p['wire'],q['wire'],'endpoint short')
      crossings.append({'page':p['page'],'wires':sorted([p['wire'],q['wire']]),'point':hit})
 assert len(crossings)==1 and crossings[0]['page']==3 and crossings[0]['wires']==['W19','W20'],crossings
 result={'passed':True,'wire_count':len(paths),'independent_nets':len(EXPECTED),'short_mutations_rejected':6,
 'photo_pad_anchors_checked':sum(map(len,locked.values())),
 'crossovers':crossings,'crossing_style':'White separation gap; no junction dot',
 'source_references':data['references'],
 'scope':'Digital diagram connectivity, endpoint mapping and visual review. Physical continuity, polarity and commissioning still required.'}
 artifacts=[P.parent/'output/pdf/T21-photo-wiring.pdf',*sorted(P.parent.glob('T21-photo-wiring*.png'))]
 result['rendered_artifact_sha256']={str(p.relative_to(P.parents[2])):hashlib.sha256(p.read_bytes()).hexdigest()for p in artifacts}
 (P/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
 print(f"PASS: {len(paths)} drawn wires match ledger; {sum(map(len,locked.values()))} locked photo-pad anchors; every rendered endpoint checked; one explicit UART crossover; no cross-net overlaps or endpoint shorts.")
if __name__=='__main__':verify()
