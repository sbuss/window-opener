"""Build a self-contained offline playground and matching review exports."""
import copy
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)
tag=lambda s:'{'+NS+'}'+s


def evaluate(states):
    code=r'''
const fs=require('fs'),vm=require('vm'),root=process.argv[1];
const data=JSON.parse(fs.readFileSync(root+'/data/gate-playground.json','utf8'));
const model=vm.runInNewContext(fs.readFileSync(root+'/gate-playground-model.js','utf8')+'\n({computeGatePlayground})');
const states=JSON.parse(fs.readFileSync(0,'utf8'));
process.stdout.write(JSON.stringify(states.map(s=>{
 const m=model.computeGatePlayground(data,s);delete m.points;delete m.map;return m;
})));
'''
    p=subprocess.run(['node','-e',code,str(ROOT)],input=json.dumps(states),text=True,capture_output=True,check=True)
    return json.loads(p.stdout)


def scene(state,model):
    doc=ET.parse(ROOT/'wedding-concept.svg').getroot()
    defs=doc.find(tag('defs'))
    ET.SubElement(defs,tag('path'),id='pg-ray-geometry',d=model['rayPath'])
    ET.SubElement(defs,tag('path'),id='pg-node-geometry',d=model['nodePath'])
    clip=ET.SubElement(defs,tag('clipPath'),id='pg-interior-clip')
    ET.SubElement(clip,tag('rect'),x='40',y='40',width='820',height='1720')
    mask=doc.find('.//'+tag('mask'))
    for e in list(mask):mask.remove(e)
    rays=state['mode']=='rays'
    ET.SubElement(mask,tag('rect'),id='pg-retained-bg',width='900',height='1800',fill='black' if rays else 'white')
    stile=ET.SubElement(mask,tag('rect'),id='pg-latch-stile',width='80',height='1800',fill='white')
    if not rays:stile.set('style','display:none')
    ET.SubElement(mask,tag('rect'),width='900',height='1800',fill='none',stroke='white',**{'stroke-width':'80'})
    material=ET.SubElement(mask,tag('g'),id='pg-ray-material')
    if not rays:material.set('style','display:none')
    ET.SubElement(material,tag('use'),id='pg-rays-use',href='#pg-ray-geometry',fill='none',stroke='white',**{'stroke-width':str(model['width']),'stroke-linecap':'butt'})
    ET.SubElement(material,tag('use'),href='#pg-node-geometry',fill='white')
    holes=ET.SubElement(mask,tag('g'),id='pg-hole-material',**{'clip-path':'url(#pg-interior-clip)'})
    if rays:holes.set('style','display:none')
    cut_rays=ET.SubElement(holes,tag('use'),id='pg-cut-rays-use',href='#pg-ray-geometry',fill='none',stroke='black',**{'stroke-width':str(model['width']),'stroke-linecap':'butt'})
    if state['mode']!='rayholes':cut_rays.set('style','display:none')
    ET.SubElement(holes,tag('use'),href='#pg-node-geometry',fill='black')
    ET.SubElement(mask,tag('circle'),id='pg-handle-guard',cx='80',cy='900',r=str(model['guard']),fill='white')
    overlay=next(e for e in doc.iter(tag('g')) if e.get('clip-path')=='url(#sg-door-clip)')
    for e in list(overlay):overlay.remove(e)
    review=ET.SubElement(overlay,tag('g'),{'data-review':''})
    ET.SubElement(review,tag('path'),id='pg-review-line',d=model['reviewLine'],fill='none',stroke='#e7b35b',**{'stroke-width':str(model['width']+1),'stroke-linecap':'butt'})
    ET.SubElement(review,tag('path'),id='pg-review-dots',d=model['reviewDots'],fill='#e7b35b')
    for parent in doc.iter():
        for child in list(parent):
            if child.tag==tag('path') and child.get('stroke')=='#5b6565':parent.remove(child)
    title=doc.find(tag('title'));title.set('id','pg-chart-title')
    title.text=f"{dict(rays='Retained rays',holes='Star cutouts',rayholes='Ray cutouts')[state['mode']]}, {model['n']} stars, zoom {model['zoom']:.2f}, spread {model['spread']:.1f}°, rotation {model['rotation']:.1f}°"
    doc.set('aria-labelledby','pg-chart-title sg-desc')
    doc.find(tag('desc')).text=('Interactive gate material study. Dark is retained steel and light areas are cut away. '+
        'Zoom scales star positions about the handle, while physical ray widths and marker sizes are independent. '+
        'Fan rotation turns the whole pattern around the handle without changing its shape. '+
        'Fan spread remaps the selected angular range, changing angular spacing while preserving distances from the handle. '+
        'Rays stop at in-panel stars or clip at the outside of the gate when their stars lie beyond it. '+
        'Star and ray cutouts are clipped to preserve the perimeter frame and solid handle guard. Frame-contact counts are geometric and do not demonstrate strength.')
    return ET.tostring(doc,encoding='unicode')


def build():
    data=json.loads((ROOT/'data/gate-playground.json').read_text())
    default=copy.deepcopy(data['defaults'])
    holes=copy.deepcopy(default);holes['mode']='holes'
    unzoomed=copy.deepcopy(default);unzoomed['zoom']=1
    rayholes=copy.deepcopy(default);rayholes['mode']='rayholes'
    aligned=copy.deepcopy(default);aligned['rotation']=-evaluate([default])[0]['startAngle']
    spread=copy.deepcopy(default);spread['spread']=180
    states=[default,holes,unzoomed,rayholes,aligned,spread]
    models=evaluate(states)
    names=['playground-rays','playground-punched','playground-rays-unclipped','playground-ray-cutouts','playground-rays-vertical','playground-rays-spread']
    for name,s,m in zip(names,states,models):
        svg=scene(s,m)
        (ROOT/(name+'.svg')).write_text(svg+'\n')
        subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/(name+'.png')),str(ROOT/(name+'.svg'))],check=True)
    options=''.join('<option value="'+m['id']+'"'+(' selected' if m['id']==default['mapId'] else '')+(' hidden disabled' if m['subject']!='wedding' else '')+'>'+m['label']+'</option>' for m in data['maps'])
    page=(ROOT/'gate-playground-template.html.in').read_text()
    page=page.replace('__MAP_OPTIONS__',options).replace('__SCENE__',scene(default,models[0]))
    page=page.replace('__INITIAL_RESULT__',f"{models[0]['frameHits']:,} of {models[0]['n']:,} rays reach the frame")
    page=page.replace('__DATA__',json.dumps(data,separators=(',',':')).replace('<','\\u003c'))
    page=page.replace('__MODEL__',(ROOT/'gate-playground-model.js').read_text()).replace('__CONTROLLER__',(ROOT/'gate-playground.js').read_text())
    (ROOT/'gate-playground.html').write_text(page)
    # Keep the local-file URL already open in the user's browser functional.
    (ROOT/'finite-wedding-rays-fixed.html').write_text(page)
    report=dict(default=default,examples=[dict(file=name,state=s,stars=m['n'],frame_intersections=m['frameHits'],internal_endpoints=m['free'],visible_star_centers=m['visible']) for name,s,m in zip(names,states,models)])
    (ROOT/'data/gate-playground-review.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps([(name,m['frameHits'],m['free']) for name,m in zip(names,models)]))
    print('Built standalone playground, current-URL alias and six material review exports.')


if __name__=='__main__':build()
