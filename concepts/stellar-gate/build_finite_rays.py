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
    fragment=(ROOT/'finite-rays-template.html').read_text().replace('__FINITE_DATA__',compact)
    fragment=fragment.replace('__RENDERER__',(ROOT/'finite-rays-renderer.js').read_text()).replace('__CONTROLLER__',(ROOT/'finite-rays.js').read_text())
    (ROOT/'finite-wedding-rays.html').write_text(fragment)
    print('Built 500 / 1000 / 2000 finite-ray material previews and shared interactive review.')


if __name__=='__main__':build()
