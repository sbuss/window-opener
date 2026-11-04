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
assert not (ROOT/'finite-rays-template.html').exists()
assert (ROOT/'finite-rays-template.html.in').is_file()
assert len(fragment.encode())<1000000 and '<html' not in fragment.lower()
assert '__FINITE_DATA__' not in fragment and '__RENDERER__' not in fragment
# The default gate must be present in the literal markup without script execution.
literal=fragment[fragment.index('<svg'):fragment.index('</svg>')+6]
preview=ET.fromstring(literal)
layers=preview.findall('.//s:g[@data-density-layer]',ns)
assert len(layers)==3
visible=0;previous=0
for layer in layers:
    n=int(layer.get('data-density-layer'))
    paths=layer.find('s:g',ns).findall('s:path',ns)
    nodes=layer.findall('s:g',ns)[1].findall('s:circle',ns)
    assert len(paths)==len(nodes)==n-previous
    for row,path,node in zip(data['stars'][previous:n],paths,nodes):
        coords=list(map(float,re.findall(r'-?\d+(?:\.\d+)?',path.get('d'))))
        assert coords==[80,900,row['x_mm'],row['y_mm']]
        assert float(node.get('cx'))==row['x_mm'] and float(node.get('cy'))==row['y_mm']
        assert float(node.get('r'))==row['radius_mm']
    if layer.get('style')!='display:none':visible+=n-previous
    previous=n
assert visible==1000
assert len(fragment.encode())<256*1024
assert (ROOT/'finite-wedding-rays-fixed.html').read_text()==fragment
from html.parser import HTMLParser
class Scripts(HTMLParser):
    def __init__(self):super().__init__();self.blocks=[];self.active=False
    def handle_starttag(self,tag,attrs):
        if tag=='script':self.blocks.append([dict(attrs),'']);self.active=True
    def handle_data(self,text):
        if self.active:self.blocks[-1][1]+=text
    def handle_endtag(self,tag):
        if tag=='script':self.active=False
scripts=Scripts();scripts.feed(fragment)
assert len(scripts.blocks)==2
options=json.loads(scripts.blocks[0][1])
assert options['default_count']==1000 and 'stars' not in options and len(scripts.blocks[0][1])<2048
assert scripts.blocks[1][1]==(ROOT/'finite-rays.js').read_text()
assert 'innerHTML' not in scripts.blocks[1][1] and 'renderFiniteStarGate' not in scripts.blocks[1][1]
for filename in ('finite-rays-renderer.js','finite-rays.js'):
    subprocess.run(['node','--check',str(ROOT/filename)],check=True)
harness=r'''
const fs=require('fs'),assert=require('assert'),root=process.argv[1];
const html=fs.readFileSync(root+'/finite-wedding-rays-fixed.html','utf8');
const data=JSON.parse(html.match(/<script type="application\/json" data-options>([\s\S]*?)<\/script>/)[1]);
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
for(const hostThrows of [false,true]){
 const e={};let saves=[];
 function el(k){return e[k]||(e[k]={value:'',textContent:'',events:{},addEventListener(t,f){this.events[t]=f;},set innerHTML(v){throw new Error('Dynamic HTML must not be used');}});}
 el('[data-options]').textContent=JSON.stringify(data);
 const layers=[500,1000,2000].map(n=>({dataset:{densityLayer:String(n)},style:{}}));
 const examples=['hip-24436','hip-27989','hip-67301'].map(key=>({dataset:{exampleKey:key},style:{}}));
 global.document={getElementById:()=>({querySelector:el,querySelectorAll:k=>k==='[data-density-layer]'?layers:examples})};
 const win={addEventListener(){}};
 if(hostThrows)Object.defineProperty(win,'openai',{get(){throw new Error('Optional host API unavailable');}});
 else win.openai={setWidgetState(s){saves.push(s);return Promise.resolve();}};
 global.window=win;
 eval(script);
 assert(el('[data-count]').value==='1000' && layers[2].style.display==='none');
 assert(el('[data-detail]').textContent.includes('Rigel'));
 el('[data-count]').value='2000';el('[data-count]').events.change();
 assert(layers.every(x=>x.style.display===''));
 el('[data-example]').value='none';el('[data-example]').events.change();
 assert(examples.every(x=>x.style.display==='none'));
 if(!hostThrows)assert(saves.at(-1).modelContent.count===2000);
}
console.log('Pre-rendered finite-ray controls pass with dynamic HTML disabled and with optional host APIs throwing.');
'''
subprocess.run(['node','-e',harness,str(ROOT)],check=True)
report=dict(status='PASS: finite-ray appearance study only',checks=checks,density_stats=data['density_stats'],
    display=dict(initial_static_rays=1000,fragment_bytes=len(fragment.encode()),dynamic_html=False,inline_global_renderer=False,host_api_failure_test='PASS',live_host_error_trace='unavailable'),
    limits='Free-ended cantilevers, strip merging, tiny slots, steel thickness and security require physical/fabrication review.',
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.iterdir() if 'finite' in p.name and p.name!='finite-rays-validation.json' and p.suffix in ('.svg','.png','.html','.js','.json')})
(ROOT/'finite-rays-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS: 500/1000/2000 exact handle-to-star line endings; zero frame extensions; source projection and controls.')
