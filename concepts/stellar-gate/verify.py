"""Targeted integrity checks for visual SVG previews, not manufacturing CAD."""
import hashlib
import json
import math
from pathlib import Path
import struct
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT/'data/nearby-systems.json').read_text())
params = json.loads((ROOT/'parameters.json').read_text())
dot = lambda a,b: sum(x*y for x,y in zip(a,b))
n, u = data['inward_axis_equatorial'], data['up_axis_equatorial']
assert abs(dot(n,n)-1)<1e-10 and abs(dot(u,u)-1)<1e-10
assert abs(dot(n,u))<1e-10
assert [s['rank'] for s in data['systems']] == list(range(1,101))
for s in data['systems']:
    ra, dec = math.radians(s['ra_deg']), math.radians(s['dec_deg'])
    v = [math.cos(dec)*math.cos(ra), math.cos(dec)*math.sin(ra), math.sin(dec)]
    assert max(abs(a-b) for a,b in zip(v,s['v'])) < 1e-8
    assert s['visible'] == (dot(v,n)>0)
    assert abs(s['angle_rad']-math.atan2(dot(v,u),dot(v,n))) < 1e-8
assert sum(s['visible'] for s in data['systems']) == data['hemisphere_count'] == 61
assert data['candidate_max_count'] == 61 and data['candidates_searched'] == 39600
assert data['systems'][0]['name'] == 'Proxima Centauri'
assert 4.2 < data['systems'][0]['distance_ly'] < 4.3
assert data['systems'][4]['name'] == 'Sirius'

ns={'s':'http://www.w3.org/2000/svg'}
for mode, expected in [('hemisphere',61),('compressed',100)]:
    doc=ET.parse(ROOT/f'{mode}-concept.svg').getroot()
    mask=doc.find('.//s:mask',ns)
    assert mask is not None
    # One opaque web and one opaque node per included catalog direction.
    rays=mask.findall('s:path',ns)
    nodes=mask.findall('s:circle',ns)
    assert len(rays)==expected and len(nodes)==expected+1
    assert all(float(ray.attrib['stroke-width'])==params['web_mm'] for ray in rays)
    assert float(nodes[0].attrib['r'])==params['shield_radius_mm']
    assert len(doc.findall('.//*[@id]'))==len({x.attrib['id'] for x in doc.findall('.//*[@id]')})
    png=(ROOT/f'{mode}-concept.png').read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n'
    assert struct.unpack('>II',png[16:24])==(1080,1380)

fragment=(ROOT/'stellar-gate.html').read_text()
assert '<!doctype' not in fragment.lower() and '<html' not in fragment.lower()
assert all(s not in fragment for s in ('__SYSTEMS__','__PARAMETERS__','__SCRIPT__'))
assert len(fragment.encode())<1000000
assert (ROOT/'gate-scene.js').read_text() in fragment
subprocess.run(['node','--check',str(ROOT/'gate-scene.js')],check=True)

harness=r'''
const fs=require('fs'),assert=require('assert');
const folder=process.argv[1],e={};
function el(k){return e[k]||(e[k]={textContent:'',innerHTML:'',value:'',checked:false,events:{},addEventListener(t,f){this.events[t]=f;},querySelectorAll(){return [];}});}
el('[data-systems]').textContent=fs.readFileSync(folder+'/data/nearby-systems.json','utf8');
el('[data-parameters]').textContent=fs.readFileSync(folder+'/parameters.json','utf8');
const root={querySelector:el};let saves=[];
global.document={getElementById:()=>root};
global.window={addEventListener(){},openai:{setWidgetState(s){saves.push(s);return Promise.resolve();}}};
eval(fs.readFileSync(folder+'/gate-scene.js','utf8'));
assert(el('[data-count]').textContent.startsWith('61 / 100'));
el('[data-mode]').value='compressed';el('[data-mode]').events.change();
assert(el('[data-count]').textContent.startsWith('100 / 100'));
el('[data-web]').value='14';el('[data-web]').events.input();el('[data-web]').events.change();
assert(el('[data-scene]').innerHTML.includes('stroke-width="14"'));
el('[data-shield]').value='300';el('[data-shield]').events.input();el('[data-shield]').events.change();
assert(el('[data-scene]').innerHTML.includes('r="300" fill="white"'));
el('[data-map]').checked=true;el('[data-map]').events.change();
assert(el('[data-scene]').innerHTML.includes('stroke="#d69a43"'));
assert(saves.at(-1).modelContent.mode==='compressed' && saves.at(-1).modelContent.map===true);
console.log('Projection, web, shield, bearing overlay and saved state interactions pass.');
'''
subprocess.run(['node','-e',harness,str(ROOT)],check=True)
report=dict(status='PASS: visual concept integrity only',
            scope='Coordinates, projection, preview SVG/PNG, local interactions. No CAD, toolpaths, thickness, strength or security validation.',
            system_count=100, hemisphere_count=61, candidate_orientations=39600,
            hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.iterdir() if p.suffix in ('.svg','.png','.html','.js')},
            unresolved=['Actual gate dimensions and handle/lock position','Required reach exclusion region and adjacent gaps','Steel thickness, support, web and slot sizes, corner radii, kerf and laser preflight','Updated nearby-star census and preferred landmark inclusion'])
(ROOT/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS: 100 source directions; 61-system hemisphere; matching 61/100-ray SVG and PNG reviews.')
