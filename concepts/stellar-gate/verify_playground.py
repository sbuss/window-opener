"""Targeted standalone page, export and source-selection verification."""
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
page=(ROOT/'gate-playground.html').read_text()
assert page.startswith('<!doctype html>')
assert page==(ROOT/'finite-wedding-rays-fixed.html').read_text()
assert not re.search(r'__[A-Z_]+__',page)
assert '<script src=' not in page and '<link rel="stylesheet"' not in page
from html.parser import HTMLParser
class Inspect(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.svgs=0
    def handle_starttag(self,t,attrs):
        d=dict(attrs)
        if 'id'in d:self.ids.append(d['id'])
        if t=='svg':self.svgs+=1
p=Inspect();p.feed(page)
assert len(p.ids)==len(set(p.ids)) and p.svgs==2
ns={'s':'http://www.w3.org/2000/svg'}
for name,style in [('playground-rays','rays'),('playground-punched','holes'),('playground-rays-unclipped','rays'),('playground-ray-cutouts','rayholes'),('playground-rays-vertical','rays'),('playground-rays-spread','rays')]:
    svg=ET.parse(ROOT/(name+'.svg')).getroot()
    bg=svg.find('.//*[@id="pg-retained-bg"]')
    assert bg.get('fill')==('black' if style=='rays' else 'white')
    holes=svg.find('.//*[@id="pg-hole-material"]')
    assert holes.get('clip-path')=='url(#pg-interior-clip)'
    cut_rays=holes.find('s:use[@id="pg-cut-rays-use"]',ns)
    assert cut_rays.get('stroke')=='black'
    assert (cut_rays.get('style')!='display:none')==(style=='rayholes')
    assert cut_rays.get('stroke-width')=='4'
    assert svg.find('.//*[@id="pg-handle-guard"]').get('fill')=='white'
    for ident in ('pg-ray-geometry','pg-node-geometry'):
        assert svg.find('.//*[@id="'+ident+'"]').get('d')
    png=(ROOT/(name+'.png')).read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',png[16:24])==(1080,1380)
vertical=ET.parse(ROOT/'playground-rays-vertical.svg').getroot()
tips=[tuple(map(float,p)) for p in re.findall(r'M80 900L(-?[\d.]+) (-?[\d.]+)',vertical.find('.//*[@id="pg-ray-geometry"]').get('d'))]
assert len(tips)==1000 and any(abs(x-80)<1e-7 and y<900 for x,y in tips)
assert all(x>=80-1e-7 for x,y in tips)
spread=ET.parse(ROOT/'playground-rays-spread.svg').getroot()
tips=[tuple(map(float,p)) for p in re.findall(r'M80 900L(-?[\d.]+) (-?[\d.]+)',spread.find('.//*[@id="pg-ray-geometry"]').get('d'))]
assert len(tips)==1000
assert any(abs(x-80)<1e-7 and y<900 for x,y in tips)
assert any(abs(x-80)<1e-7 and y>900 for x,y in tips)
download=ET.parse(ROOT/'playground-browser-export.svg').getroot()
reference=ET.parse(ROOT/'playground-rays.svg').getroot()
assert download.find('.//*[@data-review]') is None
for ident in ('pg-ray-geometry','pg-node-geometry'):
    assert download.find('.//*[@id="'+ident+'"]').get('d')==reference.find('.//*[@id="'+ident+'"]').get('d')
assert download.find('.//*[@id="pg-rays-use"]').get('stroke-width')=='4'
browser=json.loads((ROOT/'data/playground-browser-checks.json').read_text())
assert len(browser['options'])==24
assert len({(v['map'],v['mode']) for v in browser['options']})==24
assert browser['spreadFit']['bothVerticalBefore'] and browser['spreadFit']['bothVerticalAfterReload']
assert all(v['viewport']==v['content'] for v in browser['mobileWidths'])
for name in ('desktop','mobile','punched','ray-cutouts','vertical','spread','supports','supports-highlight','brightness-holes','milky-way'):
    assert (ROOT/f'playground-browser-{name}.jpg').read_bytes()[:3]==b'\xff\xd8\xff'
subprocess.run(['node','--check',str(ROOT/'gate-playground-model.js')],check=True)
subprocess.run(['node','--check',str(ROOT/'gate-playground.js')],check=True)
subprocess.run(['node',str(ROOT/'verify_playground.js')],check=True)
subprocess.run(['node','--check',str(ROOT/'gate-sheet.js')],check=True)
subprocess.run(['node',str(ROOT/'verify_sheet_controls.js')],check=True)
subprocess.run(['node',str(ROOT/'verify_gate_time.js')],check=True)
subprocess.run(['node',str(ROOT/'verify_constellation_guides.js')],check=True)
subprocess.run(['node',str(ROOT/'verify_gate_sheet.js')],check=True)
import runpy
runpy.run_path(str(ROOT/'verify_milky_way.py'),run_name='__main__')
for name in ('playground-supported-rays','playground-supported-cutouts','playground-supported-current','playground-brightness-holes','playground-milky-way','playground-clock-midnight','playground-constellations-supported'):
    doc=ET.parse(ROOT/(name+'.svg')).getroot()
    assert doc.find('.//*[@id="pg-base-material"]').get('style')=='display:none'
    assert doc.find('.//*[@id="pg-sheet-material"]').get('d')
    png=(ROOT/(name+'.png')).read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',png[16:24])==(1080,1380)
worker=json.loads(re.search(r'<script type="application/json" id="pg-sheet-code">([\s\S]*?)</script>',page).group(1))
assert 'module.exports' in worker and 'GateSheet.reinforce' in worker
assert (ROOT/'gate-sheet.js').read_text() in worker
assert browser['sheetSupport']['restoredAfterRefresh'] and browser['sheetSupport']['highlightChecked']
assert browser['brightnessHoles']['sizeHelpObserved']
assert browser['milkyWay']['enabled'] and browser['milkyWay']['cutExportEnabled']
assert browser['milkyWay']['backgroundCountsObserved']==[600,1200]
guides=json.loads((ROOT/'data/constellation-guides.json').read_text())
assert len(guides['groups'])==88 and len({g['id'] for g in guides['groups']})==88
for name in ('playground-constellations-all','playground-constellations-orion'):
    doc=ET.parse(ROOT/(name+'.svg')).getroot()
    path=doc.find('.//*[@id="pg-constellation-lines"]')
    assert path.get('d') and path.get('fill')=='black' and path.get('stroke') is None
    review=doc.find('.//*[@data-review]');assert path not in list(review.iter())
    assert any(e.get('id')=='pg-constellation-lines' for mask in doc.iter('{'+ns['s']+'}mask') for e in mask.iter())
    png=(ROOT/(name+'.png')).read_bytes();assert png[:8]==b'\x89PNG\r\n\x1a\n'
report=dict(status='PASS: unified local appearance playground',offline=True,maps=8,styles=['rays','holes','rayholes'],
    rotation_review='Legacy rigid rotation remains optional; current primary alignment uses fan spread.',
    spread_review='Angular fan spread aligns both boundary rays vertically; radial distances preserved, count changes recomputed, original spacing recoverable.',
    browser_review='Original 16 browser map/style cases retained; all eight new ray-cutout maps and zoom clipping checked. Prior console and responsive review at 390px and 320px retained.',
    limitations='Frame contact counts are centerline intersections, not stiffness, joint or security approval.',
    sheet_supports='Polygon bridges and curved ribs; one connected steel piece and one minimum-web core. Sub-tolerance numerical core specks removed; actual steel islands always counted. No physical strength or kerf validation.',
    brightness_apertures='Wedding-sky punched stars use catalog apparent visual magnitude, square-root-compressed flux area above a radius floor, and independent global size scaling. No event-specific brightness reconstruction.',
    milky_way='Fainter HYG stars near the Galactic plane, propagated to the wedding date and projected with foreground maps. Fixed 3 mm background holes, adjustable decorative density, clearance checks and shared release-only sheet processing.',
    wedding_clock='24-hour local dial with ±12 hours from confirmed 5:38 p.m. PDT, minute resolution, geometric horizon filtering and fixed local projection reference. Gold marker and return button use official time. Source offsets retain the 6 p.m. reference with explicit epoch metadata. Supports deferred until release.',
    constellation_guides='Stellarium Modern HIP figure connections are physical round holes or rounded dash cutouts. Width/length/gap stay fixed under zoom; clipped and handle-guarded; processed by sheet supports and retained in exports.',
    worker_sha256=hashlib.sha256(worker.encode()).hexdigest(),
    polygon_library_sha256=hashlib.sha256((ROOT/'vendor/clipper.js').read_bytes()).hexdigest(),
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.iterdir() if 'playground' in p.name and p.name!='playground-validation.json' and p.suffix in ('.html','.svg','.png','.jpg','.js')})
(ROOT/'playground-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS: standalone offline page, current-file alias, ray/void exports, clipping and all controls.')
