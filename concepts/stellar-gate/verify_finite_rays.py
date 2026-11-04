"""Exact line termination checks for the corrected dense-ray study."""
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
data=json.loads((ROOT/'data/finite-rays.json').read_text())
runtime=json.loads((ROOT/'data/finite-rays-runtime.json').read_text())
params=json.loads((ROOT/'finite-rays-parameters.json').read_text())
assert data['parameters']==runtime['parameters']==params
assert data['stars']==runtime['stars'] and len(data['stars'])==2000
assert len({s['key'] for s in data['stars']})==2000
assert [s['magnitude'] for s in data['stars']]==sorted(s['magnitude'] for s in data['stars'])
astro=runpy.run_path(str(ROOT/'prepare_wedding.py'))
wed=json.loads((ROOT/'data/wedding-sky.json').read_text())
frame=next(f for f in wed['frames'] if f['time']=='18:00')
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
p=data['projection']
for s in data['stars']:
    ra,dec=astro['position_of_date'](s['ra_j2000_deg'],s['dec_j2000_deg'],
        math.hypot(s['pmra_mas_yr'],s['pmdec_mas_yr'])/1000,
        math.degrees(math.atan2(s['pmra_mas_yr'],s['pmdec_mas_yr'])),frame['julian_date'])
    v=[math.cos(dec)*math.cos(ra),math.cos(dec)*math.sin(ra),math.sin(dec)]
    z=complex(dot(v,p['east']),dot(v,p['north']))/(1+dot(v,p['center_equatorial_of_date']))
    z*=cmath.exp(1j*p['rotation_rad'])
    assert abs(s['x_mm']-p['center_mm'][0]-p['scale_mm']*z.real)<1e-5
    assert abs(s['y_mm']-p['center_mm'][1]+p['scale_mm']*z.imag)<1e-5
    h=astro['horizon'](ra,dec,data['event']['latitude_deg'],frame['lmst_hours'])
    assert h['above_horizon'] and abs(h['altitude_deg']-s['altitude_deg'])<1e-7
ns={'s':'http://www.w3.org/2000/svg'}
checks=[]
for count in params['counts']:
    doc=ET.parse(ROOT/f'finite-rays-{count}.svg').getroot()
    rays=doc.findall('.//s:path[@data-finite-ray]',ns)
    stars=doc.findall('.//s:circle[@data-terminal-star]',ns)
    assert len(rays)==len(stars)==count
    for row,ray,node in zip(data['stars'][:count],rays,stars):
        numbers=list(map(float,re.findall(r'-?\d+(?:\.\d+)?',ray.get('d'))))
        assert numbers==[*params['origin_mm'],row['x_mm'],row['y_mm']],row['key']
        assert ray.get('stroke-linecap')=='butt'
        assert ray.get('data-finite-ray')==node.get('data-terminal-star')==row['key']
        assert float(node.get('cx'))==numbers[2] and float(node.get('cy'))==numbers[3]
        assert float(node.get('r'))==row['radius_mm']
        assert 105<numbers[2]<850 and 50<numbers[3]<1750
    png=(ROOT/f'finite-rays-{count}.png').read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',png[16:24])==(1080,1380)
    ids=[e.get('id') for e in doc.iter() if e.get('id')]
    assert len(ids)==len(set(ids))
    checks.append(dict(count=count,exact_star_endpoints=count,extended_rays=0))
fragment=(ROOT/'finite-wedding-rays.html').read_text()
assert len(fragment.encode())<1000000 and '<html' not in fragment.lower()
assert '__FINITE_DATA__' not in fragment and '__RENDERER__' not in fragment
for filename in ('finite-rays-renderer.js','finite-rays.js'):
    subprocess.run(['node','--check',str(ROOT/filename)],check=True)
harness=r'''
const fs=require('fs'),assert=require('assert'),root=process.argv[1],data=JSON.parse(fs.readFileSync(root+'/data/finite-rays-runtime.json','utf8'));
const e={};let saves=[];
function el(k){return e[k]||(e[k]={value:'',innerHTML:'',textContent:'',events:{},addEventListener(t,f){this.events[t]=f;}});}
el('[data-finite]').textContent=JSON.stringify(data);
global.document={getElementById:()=>({querySelector:el,querySelectorAll:()=>[]})};
global.window={addEventListener(){},openai:{setWidgetState(s){saves.push(s);return Promise.resolve();}}};
eval(fs.readFileSync(root+'/finite-rays-renderer.js','utf8')+'\n'+fs.readFileSync(root+'/finite-rays.js','utf8'));
assert(el('[data-count]').value==='1000');
assert((el('[data-scene]').innerHTML.match(/data-finite-ray=/g)||[]).length===1000);
assert(el('[data-detail]').textContent.includes('Rigel'));
el('[data-count]').value='2000';el('[data-count]').events.change();
assert((el('[data-scene]').innerHTML.match(/data-finite-ray=/g)||[]).length===2000);
el('[data-example]').value='none';el('[data-example]').events.change();
assert(!el('[data-scene]').innerHTML.includes('data-example-ray'));
assert(saves.at(-1).modelContent.count===2000);
console.log('Finite-ray count selector, endpoint highlight and saved state pass.');
'''
subprocess.run(['node','-e',harness,str(ROOT)],check=True)
report=dict(status='PASS: finite-ray appearance study only',checks=checks,density_stats=data['density_stats'],
    limits='Free-ended cantilevers, strip merging, tiny slots, steel thickness and security require physical/fabrication review.',
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.iterdir() if 'finite' in p.name and p.name!='finite-rays-validation.json' and p.suffix in ('.svg','.png','.html','.js','.json')})
(ROOT/'finite-rays-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS: 500/1000/2000 exact handle-to-star line endings; zero frame extensions; source projection and controls.')
