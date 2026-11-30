"""Check the new solid-panel illustration and exact catalog-position cutouts."""
import hashlib
import json
import math
from pathlib import Path
import re
import struct
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
data=json.loads((ROOT/'data/punched-stars.json').read_text())
study=json.loads((ROOT/'data/sky-study.json').read_text())
ns={'s':'http://www.w3.org/2000/svg'}
checks=[]
for scope,count in [('window',100),('full',101)]:
    stars=data['layout'][scope]['stars']
    assert len(stars)==count
    source=study['window']['bright'] if scope=='window' else study['bright']
    assert [s['key'] for s in stars]==[s['key'] for s in source]
    doc=ET.parse(ROOT/f'punched-stars-{scope}.svg').getroot()
    mask=doc.find('.//s:mask',ns)
    rects=mask.findall('s:rect',ns)
    assert len(rects)==1 and rects[0].get('fill')=='white'
    assert rects[0].get('width')=='900' and rects[0].get('height')=='1800'
    assert not mask.findall('s:path',ns)
    assert not doc.findall('.//*[@data-support-ray]')
    assert not doc.findall('.//*[@data-steel-node]')
    holes=mask.findall('s:circle',ns)
    assert len(holes)==count
    for hole,star,original in zip(holes,stars,source):
        assert hole.get('fill')=='black' and hole.get('data-star-aperture')==star['key']
        x,y,r=map(float,[hole.get('cx'),hole.get('cy'),hole.get('r')])
        assert abs(x-star['x_mm'])<1e-6 and abs(y-star['y_mm'])<1e-6 and abs(r-star['radius_mm'])<1e-6
        assert 40<x-r<x+r<860 and 40<y-r<y+r<1760
        if scope=='window':
            assert abs(x-original['x_mm'])<1e-6 and abs(y-original['y_mm'])<1e-6
        else:
            # Inverse conventional stereographic chart restores the source sky.
            dx,dy=465-x,900-y
            alt=90-math.degrees(2*math.atan(math.hypot(dx,dy)/370))
            az=math.degrees(math.atan2(dx,dy))%360
            assert abs(alt-original['altitude_deg'])<1e-5
            assert abs((az-original['azimuth_deg']+180)%360-180)<1e-5
    png=(ROOT/f'punched-stars-{scope}.png').read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',png[16:24])==(1080,1380)
    pairs=[]
    for i,a in enumerate(stars):
        for b in stars[i+1:]:
            if math.hypot(a['x_mm']-b['x_mm'],a['y_mm']-b['y_mm'])<a['radius_mm']+b['radius_mm']:
                pairs.append([a['name'],b['name']])
    assert pairs==[v['stars'] for v in data['layout'][scope]['overlapping_aperture_pairs']]
    checks.append(dict(scope=scope,stellar_positions=count,round_apertures=count,
                       overlapping_pairs=len(pairs),solid_mask_background=True,support_rays=0))
fragment=(ROOT/'punched-wedding-stars.html').read_text()
assert len(fragment.encode())<1000000 and '<html' not in fragment.lower()
assert not re.search(r'__[A-Z_]+__',fragment)
ids=re.findall(r'\bid="([^"]+)"',fragment)
assert len(ids)==len(set(ids))
subprocess.run(['node','--check',str(ROOT/'punched-stars.js')],check=True)
harness=r'''
const fs=require('fs'),assert=require('assert'),folder=process.argv[1];
const data=JSON.parse(fs.readFileSync(folder+'/data/punched-stars.json','utf8')),e={},all={};let saves=[];
function el(k){return e[k]||(e[k]={value:'',textContent:'',events:{},addEventListener(t,f){this.events[t]=f;}});}
el('[data-punch]').textContent=JSON.stringify(data);
all['[data-view]']=['window','full'].map(v=>({dataset:{view:v},hidden:false}));
all['[data-highlight-key]']=[...data.layout.window.stars,...data.layout.full.stars].map(s=>({dataset:{highlightKey:s.key},style:{}}));
all['[data-star-key]']=[];
global.document={getElementById:()=>({querySelector:el,querySelectorAll:k=>all[k]||[]})};
global.window={addEventListener(){},openai:{setWidgetState(v){saves.push(v);return Promise.resolve();}}};
eval(fs.readFileSync(folder+'/punched-stars.js','utf8'));
assert(el('[data-detail]').textContent.startsWith('100 '));
assert(all['[data-highlight-key]'].every(e=>e.style.display==='none'));
el('[data-group]').value='Orion';el('[data-group]').events.change();
assert(all['[data-highlight-key]'].filter(e=>e.style.display==='').length===14);
el('[data-scope]').value='full';el('[data-scope]').events.change();
assert(el('[data-detail]').textContent.startsWith('101 '));
assert(all['[data-view]'][0].hidden && !all['[data-view]'][1].hidden);
el('[data-group]').value='Big Dipper';el('[data-group]').events.change();
assert(all['[data-highlight-key]'].filter(e=>e.style.display==='').length===14);
assert(saves.at(-1).modelContent.concept==='stellar-gate-e');
console.log('Punched-panel framing, separate-star highlights, unhighlighted default and saved state pass.');
'''
subprocess.run(['node','-e',harness,str(ROOT)],check=True)
report=dict(status='PASS: visual solid-panel study only',checks=checks,
    limitations='Overlapping apertures explicitly recorded. No closed laser toolpath release, material thickness, strength or reach-through approval.',
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.iterdir() if 'punch' in p.name and p.suffix in ('.svg','.png','.html','.js')})
(ROOT/'punched-stars-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS: solid retained panel; 100/101 correct sky-position round cutouts; no rays; overlaps documented.')
