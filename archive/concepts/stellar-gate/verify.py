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
wedding = json.loads((ROOT/'data/wedding-sky.json').read_text())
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

# Check geometric horizon with a separate Cartesian east/north/zenith basis.
assert wedding['event']['date']=='2024-04-27'
assert wedding['event']['time_zone']=='America/Los_Angeles'
assert len(wedding['frames'])==14
for frame in wedding['frames']:
    phi=math.radians(wedding['event']['latitude_deg'])
    lst=math.radians(frame['lmst_hours']*15)
    north=[-math.sin(phi)*math.cos(lst),-math.sin(phi)*math.sin(lst),math.cos(phi)]
    east=[-math.sin(lst),math.cos(lst),0]
    zenith=[math.cos(phi)*math.cos(lst),math.cos(phi)*math.sin(lst),math.sin(phi)]
    assert [s['rank'] for s in frame['systems']]==list(range(1,101))
    for s in frame['systems']:
        ra,dec=math.radians(s['ra_of_date_deg']),math.radians(s['dec_of_date_deg'])
        v=[math.cos(dec)*math.cos(ra),math.cos(dec)*math.sin(ra),math.sin(dec)]
        assert abs(s['altitude_deg']-math.degrees(math.asin(dot(v,zenith))))<1e-7
        assert abs(s['angle_rad']-math.atan2(dot(v,north),dot(v,zenith)))<1e-8
        assert s['above_horizon']==(dot(v,zenith)>0)
        assert abs(s['azimuth_deg']-math.degrees(math.atan2(dot(v,east),dot(v,north)))%360)<1e-7
    assert sum(s['above_horizon'] for s in frame['systems'])==frame['above_horizon_count']
default_frame=next(f for f in wedding['frames'] if f['time']==wedding['event']['default_time'])
assert wedding['event']['default_time']=='18:00'
assert default_frame['above_horizon_count']==49
assert default_frame['utc']=='2024-04-28T01:00:00+00:00'
assert abs(default_frame['julian_date']-2460428.5416666665)<1e-9
import runpy
astro=runpy.run_path(str(ROOT/'prepare_wedding.py'))
assert abs(astro['gmst_hours'](2451545.0)-18.6973748878605)<1e-8
ra,dec=astro['position_of_date'](120,20,0,0,2451545.0)
assert abs(math.degrees(ra)-120)<1e-10 and abs(math.degrees(dec)-20)<1e-10
assert abs(astro['horizon'](0,0,0,0)['altitude_deg']-90)<1e-10
assert abs(astro['horizon'](0,math.pi/2,37.7749,0)['altitude_deg']-37.7749)<1e-10

ns={'s':'http://www.w3.org/2000/svg'}
for mode, expected in [('hemisphere',61),('compressed',100),('wedding',49)]:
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
assert all(s not in fragment for s in ('__SYSTEMS__','__PARAMETERS__','__WEDDING__','__SCRIPT__'))
assert len(fragment.encode())<1000000
assert (ROOT/'gate-scene.js').read_text() in fragment
subprocess.run(['node','--check',str(ROOT/'gate-scene.js')],check=True)

harness=r'''
const fs=require('fs'),assert=require('assert');
const folder=process.argv[1],e={};
function el(k){return e[k]||(e[k]={textContent:'',innerHTML:'',value:'',checked:false,events:{},addEventListener(t,f){this.events[t]=f;},querySelectorAll(){return [];}});}
el('[data-systems]').textContent=fs.readFileSync(folder+'/data/nearby-systems.json','utf8');
el('[data-parameters]').textContent=fs.readFileSync(folder+'/parameters.json','utf8');
el('[data-wedding]').textContent=fs.readFileSync(folder+'/data/wedding-sky.json','utf8');
const root={querySelector:el};let saves=[];
global.document={getElementById:()=>root};
global.window={addEventListener(){},openai:{setWidgetState(s){saves.push(s);return Promise.resolve();}}};
eval(fs.readFileSync(folder+'/gate-scene.js','utf8'));
assert(el('[data-count]').textContent.startsWith('49 / 100'));
assert(el('[data-time]').value==='18:00');
assert(el('[data-time-field]').hidden===false);
el('[data-time]').value='21:30';el('[data-time]').events.change();
assert(el('[data-count]').textContent.startsWith('48 / 100'));
assert(saves.at(-1).modelContent.time==='21:30');
el('[data-mode]').value='hemisphere';el('[data-mode]').events.change();
assert(el('[data-count]').textContent.startsWith('61 / 100'));
assert(el('[data-time-field]').hidden===true);
el('[data-mode]').value='compressed';el('[data-mode]').events.change();
assert(el('[data-count]').textContent.startsWith('100 / 100'));
el('[data-web]').value='14';el('[data-web]').events.input();el('[data-web]').events.change();
assert(el('[data-scene]').innerHTML.includes('stroke-width="14"'));
el('[data-shield]').value='300';el('[data-shield]').events.input();el('[data-shield]').events.change();
assert(el('[data-scene]').innerHTML.includes('r="300" fill="white"'));
el('[data-map]').checked=true;el('[data-map]').events.change();
assert(el('[data-scene]').innerHTML.includes('stroke="#d69a43"'));
assert(saves.at(-1).modelContent.mode==='compressed' && saves.at(-1).modelContent.map===true);
console.log('Three projections, wedding-time selection, web, shield, overlay and saved state interactions pass.');
'''
subprocess.run(['node','-e',harness,str(ROOT)],check=True)
report=dict(status='PASS: visual concept integrity only',
            scope='Coordinates, projection, preview SVG/PNG, local interactions. No CAD, toolpaths, thickness, strength or security validation.',
            system_count=100, hemisphere_count=61, candidate_orientations=39600,
            wedding_default_time='2024-04-27 18:00 PDT (user: around 6 p.m.)',wedding_default_count=49,wedding_time_frames=14,
            hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.iterdir() if p.suffix in ('.svg','.png','.html','.js')},
            unresolved=['Exact wedding time and venue coordinates; naked-eye star selection preference','Actual gate dimensions and handle/lock position','Required reach exclusion region and adjacent gaps','Steel thickness, support, web and slot sizes, corner radii, kerf and laser preflight','Updated nearby-star census and preferred landmark inclusion'])
(ROOT/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS: 100 directions; 61/100/49-ray SVG/PNG reviews; 14 wedding horizon calculations; local controls.')
runpy.run_path(str(ROOT/'verify_sky_study.py'),run_name='__main__')
runpy.run_path(str(ROOT/'verify_punched_stars.py'),run_name='__main__')
runpy.run_path(str(ROOT/'verify_finite_rays.py'),run_name='__main__')
runpy.run_path(str(ROOT/'verify_playground.py'),run_name='__main__')
