"""Verify catalog positions, both projections and handle-only support topology."""
import cmath
import hashlib
import json
import math
from pathlib import Path
import re
import runpy
import struct
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
data=json.loads((ROOT/'data/sky-study.json').read_text())
astro=runpy.run_path(str(ROOT/'prepare_wedding.py'))
wedding=json.loads((ROOT/'data/wedding-sky.json').read_text())
frame=next(f for f in wedding['frames'] if f['time']=='18:00')
assert data['utc']=='2024-04-28T01:00:00+00:00'
assert len(data['nearby'])==49 and len(data['bright'])==101
assert len(data['window']['nearby'])==23 and len(data['window']['bright'])==100
assert data['bright_selection']['supplements']==['Megrez']
assert data['bright_selection']['faintest_magnitude']==3.32
assert set(data['groups']['Orion'])=={27989,25336,24436,27366,26727,26311,25930}
assert set(data['groups']['Big Dipper'])=={54061,53910,58001,59774,62956,65378,67301}
ns={'s':'http://www.w3.org/2000/svg'}
checks=[]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
for scope in ('full','window'):
    for subset in ('nearby','bright'):
        stars=data[subset] if scope=='full' else data['window'][subset]
        assert len({s['key'] for s in stars})==len(stars)
        if subset=='bright':
            assert set(data['groups']['Orion']+data['groups']['Big Dipper'])<={s['hip'] for s in stars}
        name=(subset if scope=='full' else 'window-'+subset)+'-sky-concept'
        doc=ET.parse(ROOT/(name+'.svg')).getroot()
        mask=doc.find('.//s:mask',ns)
        rays=mask.findall('s:path',ns)
        nodes=mask.findall('s:circle[@data-steel-node]',ns)
        assert len(rays)==len(nodes)==len(stars)
        for s,ray,node in zip(stars,rays,nodes):
            assert s['altitude_deg']>0
            if scope=='full':
                z=complex(s['px'],s['py'])
                assert z.real>0 and abs(z)<1
                # Independent inverse restores original altitude and azimuth.
                m=(z+1j)/(1j-z)
                t=m*m
                w=(t+1j)/(t-1j)*cmath.exp(-1j*math.radians(data['projection']['roll_deg']))
                altitude=90-math.degrees(2*math.atan(abs(w)))
                azimuth=math.degrees(math.atan2(-w.real,w.imag))%360
                assert abs(altitude-s['altitude_deg'])<1e-5
                assert abs((azimuth-s['azimuth_deg']+180)%360-180)<1e-5
                x,y=80+760*z.real,900-760*z.imag
            else:
                p=data['window']['projection']
                pos=s if subset=='bright' else frame['systems'][s['rank']-1]
                ra,dec=math.radians(pos['ra_of_date_deg']),math.radians(pos['dec_of_date_deg'])
                v=[math.cos(dec)*math.cos(ra),math.cos(dec)*math.sin(ra),math.sin(dec)]
                z=complex(dot(v,p['east']),dot(v,p['north']))/(1+dot(v,p['center_equatorial_of_date']))
                z*=cmath.exp(1j*p['rotation_rad'])
                x,y=p['center_mm'][0]+p['scale_mm']*z.real,p['center_mm'][1]-p['scale_mm']*z.imag
                assert abs(x-s['x_mm'])<1e-5 and abs(y-s['y_mm'])<1e-5
                assert 120<x<840 and 70<y<1730
            assert abs(float(node.get('cx'))-x)<1e-5 and abs(float(node.get('cy'))-y)<1e-5
            # Every retained line starts at the Sun/handle, never at another star.
            coords=list(map(float,re.findall(r'-?\d+(?:\.\d+)?',ray.get('d'))))
            assert coords[:2]==[80,900] and len(coords)==4
            dx,dy=coords[2]-80,coords[3]-900
            assert dx>=0 and abs((x-80)*dy-(y-900)*dx)/math.hypot(dx,dy)<1e-4
            assert ray.get('data-support-ray')==node.get('data-steel-node')==s['key']
            if subset=='bright':
                pmra,pmdec=s['pmra_mas_yr'],s['pmdec_mas_yr']
                ra,dec=astro['position_of_date'](s['ra_j2000_deg'],s['dec_j2000_deg'],math.hypot(pmra,pmdec)/1000,
                    math.degrees(math.atan2(pmra,pmdec)),frame['julian_date'])
                h=astro['horizon'](ra,dec,data['event']['latitude_deg'],frame['lmst_hours'])
                assert h['above_horizon'] and abs(h['altitude_deg']-s['altitude_deg'])<1e-8
                if s['hip'] in data['groups']['Orion']+data['groups']['Big Dipper']:
                    assert math.hypot(x-80,y-900)>220+s['node_radius_mm']
        png=(ROOT/(name+'.png')).read_bytes()
        assert png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',png[16:24])==(1080,1380)
        checks.append(dict(scope=scope,subject=subset,count=len(stars),topology='handle-origin rays only'))
fragment=(ROOT/'wedding-sky-comparison.html').read_text()
assert len(fragment.encode())<1000000 and '<html' not in fragment.lower()
assert not re.search(r'__[A-Z_]+__',fragment)
ids=re.findall(r'\bid="([^"]+)"',fragment)
assert len(ids)==len(set(ids))
subprocess.run(['node','--check',str(ROOT/'sky-study.js')],check=True)
harness=r'''
const fs=require('fs'),assert=require('assert');const folder=process.argv[1];
const study=JSON.parse(fs.readFileSync(folder+'/data/sky-study.json','utf8')),e={},all={};let saves=[];
function el(k){return e[k]||(e[k]={textContent:'',value:'',checked:false,events:{},addEventListener(t,f){this.events[t]=f;}});}
el('[data-study]').textContent=JSON.stringify(study);
all['[data-view]']=['window','full','window','full'].map(v=>({dataset:{view:v},hidden:false}));
const stars=[...study.nearby,...study.bright,...study.window.nearby,...study.window.bright];
all['[data-highlight-key]']=stars.map(s=>({dataset:{highlightKey:s.key},style:{}}));
all['[data-support-ray]']=stars.map(s=>({style:{}}));
all['[data-star-key]']=stars.map(s=>({dataset:{starKey:s.key},events:{},addEventListener(t,f){this.events[t]=f;}}));
const root={querySelector:el,querySelectorAll:k=>all[k]||[]};
global.document={getElementById:()=>root};global.window={addEventListener(){},openai:{setWidgetState(s){saves.push(s);return Promise.resolve();}}};
eval(fs.readFileSync(folder+'/sky-study.js','utf8'));
assert(el('[data-count="nearby"]').textContent.startsWith('23 '));
assert(el('[data-count="bright"]').textContent.startsWith('100 '));
assert(all['[data-highlight-key]'].filter(x=>x.style.display==='').length===14);
el('[data-scope]').value='full';el('[data-scope]').events.change();
assert(el('[data-count="nearby"]').textContent.startsWith('49 '));assert(el('[data-count="bright"]').textContent.startsWith('101 '));
el('[data-group]').value='Big Dipper';el('[data-group]').events.change();
assert(all['[data-highlight-key]'].filter(x=>x.style.display==='').length===14);
el('[data-rays]').checked=false;el('[data-rays]').events.change();
assert(all['[data-support-ray]'].every(x=>x.style.display==='none'));
el('[data-group]').value='none';el('[data-group]').events.change();
assert(all['[data-highlight-key]'].every(x=>x.style.display==='none'));
assert(saves.at(-1).modelContent.rays===false && saves.at(-1).modelContent.scope==='full');
console.log('Sky framing, two subjects, unconnected constellation highlights, ray inspection and state pass.');
'''
subprocess.run(['node','-e',harness,str(ROOT)],check=True)
report=dict(status='PASS: visual sky study only',checks=checks,
    limits='No physical/laser/security validation. Daylight visibility is not implied. Some stars merge into the solid handle shield.',
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.iterdir() if 'sky' in p.name and p.suffix in ('.svg','.png','.html','.js')})
(ROOT/'sky-study-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS: sky-position projection round trips; 23/100 window and 49/101 hemisphere handle-only ray/node exports.')
