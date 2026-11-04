"""Render the corrected finite-ray geometry from a single shared renderer."""
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)
tag=lambda s:'{'+NS+'}'+s


def build():
    data=json.loads((ROOT/'data/finite-rays.json').read_text())
    doc=ET.parse(ROOT/'wedding-concept.svg').getroot()
    mask=doc.find('.//'+tag('mask'))
    for node in list(mask)[4:]:mask.remove(node)
    mask.append(ET.Comment('FINITE_STEEL'))
    group=next(x for x in doc.iter(tag('g')) if x.get('clip-path'))
    for node in list(group):group.remove(node)
    group.append(ET.Comment('FINITE_HITS'))
    doc.find(tag('title')).text='__FINITE_TITLE__'
    doc.find(tag('desc')).text=('Dense wedding-sky rays in retained steel. Every line starts at the handle and ends at its star center. '
        'No line extends to the frame beyond a star. Other overlapping rays can share material. '
        'Real catalog positions in a stereographic sky window for San Francisco, April 27 2024 around 6 p.m. PDT. '
        'Dark steel remains; light gaps are cut away. Gold is a review-only example ray. Cantilever stiffness and security unverified.')
    base=ET.tostring(doc,encoding='unicode').replace('<!--FINITE_STEEL-->','__FINITE_STEEL__').replace('<!--FINITE_HITS-->','__FINITE_HITS__')
    data['base_svg']=base
    compact=json.dumps(data,separators=(',',':'))
    # The Node renderer is identical to the inline browser renderer.
    harness=r'''
const fs=require('fs'),root=process.argv[1];
const data=JSON.parse(fs.readFileSync(root+'/data/finite-rays-runtime.json','utf8'));
eval(fs.readFileSync(root+'/finite-rays-renderer.js','utf8'));
for(const n of data.parameters.counts){
 fs.writeFileSync(root+'/finite-rays-'+n+'.svg',renderFiniteStarGate(data,n,null)+'\n');
}
'''
    (ROOT/'data/finite-rays-runtime.json').write_text(compact+'\n')
    subprocess.run(['node','-e',harness,str(ROOT)],check=True)
    for n in data['parameters']['counts']:
        subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/f'finite-rays-{n}.png'),str(ROOT/f'finite-rays-{n}.svg')],check=True)
    # Render the initial view as literal SVG, with only three density layers.
    # The embedded view no longer parses the full catalog, inserts innerHTML,
    # creates thousands of hit targets, or relies on a global renderer function.
    preview=ET.parse(ROOT/'finite-rays-2000.svg').getroot()
    pmask=preview.find('.//'+tag('mask'))
    for node in list(pmask)[4:]:pmask.remove(node)
    previous=0
    for n in data['parameters']['counts']:
        layer=ET.SubElement(pmask,tag('g'),{'data-density-layer':str(n)})
        if n>data['parameters']['default_count']:layer.set('style','display:none')
        lines=ET.SubElement(layer,tag('g'),fill='none',stroke='white',**{'stroke-width':'4','stroke-linecap':'butt'})
        nodes=ET.SubElement(layer,tag('g'),fill='white')
        for s in data['stars'][previous:n]:
            ET.SubElement(lines,tag('path'),d=f"M80 900L{s['x_mm']} {s['y_mm']}")
            ET.SubElement(nodes,tag('circle'),cx=str(s['x_mm']),cy=str(s['y_mm']),r=str(s['radius_mm']))
        previous=n
    overlays=next(x for x in preview.iter(tag('g')) if x.get('clip-path'))
    for node in list(overlays):overlays.remove(node)
    examples={}
    for key in ('hip-24436','hip-27989','hip-67301'):
        s=next(s for s in data['stars'] if s['key']==key)
        examples[key]=s['name']
        layer=ET.SubElement(overlays,tag('g'),{'data-example-key':key})
        if key!='hip-24436':layer.set('style','display:none')
        ET.SubElement(layer,tag('path'),d=f"M80 900L{s['x_mm']} {s['y_mm']}",fill='none',stroke='#e7b35b',**{'stroke-width':'4','stroke-linecap':'butt'})
        ET.SubElement(layer,tag('circle'),cx=str(s['x_mm']),cy=str(s['y_mm']),r=str(s['radius_mm']+2),fill='#e7b35b')
    title=preview.find(tag('title'))
    title.text='1000 retained steel rays, each ending at its catalog star'
    title.set('data-chart-title','')
    literal=ET.tostring(preview,encoding='unicode')
    (ROOT/'finite-rays-interactive.svg').write_text(literal+'\n')
    subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/'finite-rays-interactive.png'),str(ROOT/'finite-rays-interactive.svg')],check=True)
    options=dict(default_count=data['parameters']['default_count'],counts=data['parameters']['counts'],
                 density_stats=data['density_stats'],examples=examples)
    fragment=(ROOT/'finite-rays-template.html.in').read_text().replace('__OPTIONS__',json.dumps(options,separators=(',',':')))
    fragment=fragment.replace('__PRERENDERED_SCENE__',literal).replace('__CONTROLLER__',(ROOT/'finite-rays.js').read_text())
    (ROOT/'finite-wedding-rays.html').write_text(fragment)
    (ROOT/'finite-wedding-rays-fixed.html').write_text(fragment)
    print('Built 500 / 1000 / 2000 previews and pre-rendered interactive review; initial geometry needs no JavaScript.')


if __name__=='__main__':build()
