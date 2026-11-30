"""Build a self-contained offline playground and matching review exports."""
import copy
from datetime import datetime, timedelta
import html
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
const model=vm.runInNewContext(fs.readFileSync(root+'/gate-playground-model.js','utf8')+fs.readFileSync(root+'/gate-sheet.js','utf8')+'\n({computeGatePlayground,GateSheet})',{SheetClipper:require(root+'/vendor/clipper.js')});
const states=JSON.parse(fs.readFileSync(0,'utf8'));
process.stdout.write(JSON.stringify(states.map(s=>{
 const m=model.computeGatePlayground(data,s);m.sheet=model.GateSheet.reinforce(data,m,s);delete m.points;delete m.map;delete m.milkyWayPoints;return m;
})));
'''
    p=subprocess.run(['node','-e',code,str(ROOT)],input=json.dumps(states),text=True,capture_output=True,check=True)
    return json.loads(p.stdout)


def scene(state,model):
    doc=ET.parse(ROOT/'wedding-concept.svg').getroot()
    defs=doc.find(tag('defs'))
    ET.SubElement(defs,tag('path'),id='pg-ray-geometry',d=model['rayPath'])
    ET.SubElement(defs,tag('path'),id='pg-node-geometry',d=model['nodePath'])
    ET.SubElement(defs,tag('path'),id='pg-milkyWay-geometry',d=model['milkyWayPath'])
    clip=ET.SubElement(defs,tag('clipPath'),id='pg-interior-clip')
    ET.SubElement(clip,tag('rect'),x='40',y='40',width='820',height='1720')
    mask=doc.find('.//'+tag('mask'))
    for e in list(mask):mask.remove(e)
    base=ET.SubElement(mask,tag('g'),id='pg-base-material')
    if model.get('sheet'):base.set('style','display:none')
    mask=base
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
    ET.SubElement(holes,tag('use'),href='#pg-milkyWay-geometry',fill='black')
    ET.SubElement(mask,tag('path'),id='pg-constellation-lines',d=model.get('constellationCutPath',''),fill='black',**{'clip-path':'url(#pg-interior-clip)'})
    ET.SubElement(mask,tag('circle'),id='pg-handle-guard',cx='80',cy='900',r=str(model['guard']),fill='white')
    sheet_group=ET.SubElement(doc.find('.//'+tag('mask')),tag('g'),id='pg-sheet-mask')
    if not model.get('sheet'):sheet_group.set('style','display:none')
    ET.SubElement(sheet_group,tag('rect'),width='900',height='1800',fill='black')
    ET.SubElement(sheet_group,tag('path'),id='pg-sheet-material',d=(model.get('sheet') or {}).get('materialPath',''),fill='white',**{'fill-rule':'evenodd'})
    overlay=next(e for e in doc.iter(tag('g')) if e.get('clip-path')=='url(#sg-door-clip)')
    for e in list(overlay):overlay.remove(e)
    review=ET.SubElement(overlay,tag('g'),{'data-review':''})
    ET.SubElement(review,tag('path'),id='pg-review-line',d=model['reviewLine'],fill='none',stroke='#e7b35b',**{'stroke-width':str(model['width']+1),'stroke-linecap':'butt'})
    ET.SubElement(review,tag('path'),id='pg-review-dots',d=model['reviewDots'],fill='#e7b35b')
    ET.SubElement(review,tag('path'),id='pg-review-supports',d=(model.get('sheet') or {}).get('supportPath','') if state.get('showSupports') else '',fill='#d8a158',opacity='.85',mask='url(#sg-steel)')
    for parent in doc.iter():
        for child in list(parent):
            if child.tag==tag('path') and child.get('stroke')=='#5b6565':parent.remove(child)
    title=doc.find(tag('title'));title.set('id','pg-chart-title')
    title.text=f"{dict(rays='Retained rays',holes='Star cutouts',rayholes='Ray cutouts')[state['mode']]}, {model['n']} stars, zoom {model['zoom']:.2f}, spread {model['spread']:.1f}°, rotation {model['rotation']:.1f}°"
    anchor=-22
    title.text+='; '+str(model.get('timeOffset',0)-anchor)+' minutes from 27 April 2024, 5:38 p.m. PDT'
    doc.set('aria-labelledby','pg-chart-title sg-desc')
    doc.find(tag('desc')).text=('Interactive gate material study. Dark is retained steel and light areas are cut away. '+
        'Zoom scales star positions about the handle, while physical ray widths and marker sizes are independent. '+
        'Fan rotation turns the whole pattern around the handle without changing its shape. '+
        'Fan spread remaps the selected angular range, changing angular spacing while preserving distances from the handle. '+
        'Punched wedding-sky star holes use a compressed apparent visual magnitude scale: brighter stars have larger apertures. '+
        'Optional Milky Way background uses fainter catalog stars near the Galactic plane, projected with the foreground sky; its density is a decorative emphasis. '+
        'The wedding clock advances the local sky with mean sidereal time and filters the geometric horizon. '+
        'Optional constellation connections are actual round holes or rounded dash cutouts using Stellarium team Modern sky culture HIP connections under CC BY-SA 4.0. Their width, length and gaps are physical dimensions; sheet supports process them with the stars. '+
        'Sheet support mode adds ribs and tabs, widens undersized retained rays and removes fragile slivers; its polygon connectivity is checked. '+
        'Rays stop at in-panel stars or clip at the outside of the gate when their stars lie beyond it. '+
        'Star and ray cutouts are clipped to preserve the perimeter frame and solid handle guard. Frame-contact counts are geometric and do not demonstrate strength.')
    return ET.tostring(doc,encoding='unicode')


def build_clock_reviews():
    data=json.loads((ROOT/'data/gate-playground.json').read_text())
    base=copy.deepcopy(data['defaults']);base.update(mode='holes',count=2000,zoom=1.1,spread=180,size=.7,bridgeWidth=7,supportSpacing=60,showConstellations=False)
    before=copy.deepcopy(base);before.update(timeOffset=data['wedding']['reference_offset_minutes']-240,supports=False)
    after=copy.deepcopy(base);after.update(timeOffset=360)
    rows=[]
    for name,state,model in zip(['playground-clock-before','playground-clock-midnight'],[before,after],evaluate([before,after])):
        (ROOT/(name+'.svg')).write_text(scene(state,model)+'\n')
        subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/(name+'.png')),str(ROOT/(name+'.svg'))],check=True)
        sheet=model.get('sheet')
        if sheet:
            out=ET.Element(tag('svg'),width='900mm',height='1800mm',viewBox='0 0 900 1800')
            ET.SubElement(out,tag('title')).text='Wedding clock gate cut-outline — midnight PDT, 28 April 2024'
            ET.SubElement(out,tag('desc')).text='Assumed dimensions and 3 mm steel; no kerf or hardware holes; fabrication review required. '+json.dumps(state)
            ET.SubElement(out,tag('path'),d=sheet['materialPath'],fill='none',stroke='black',**{'stroke-width':'.2'})
            (ROOT/(name+'-cut-outline.svg')).write_text(ET.tostring(out,encoding='unicode')+'\n')
        rows.append(dict(file=name,state=state,utc=(datetime.fromisoformat(data['timeSky']['utc'])+timedelta(minutes=state['timeOffset'])).isoformat(),stars=model['n'],background_stars=model['milkyWayCount'],sheet={k:v for k,v in sheet.items() if k not in ('materialPath','supportPath','links')} if sheet else None))
    (ROOT/'data/gate-clock-review.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('Built before-wedding and supported midnight clock reviews.')


def build_constellation_reviews():
    data=json.loads((ROOT/'data/gate-playground.json').read_text())
    states=[]
    for selection in ('all','Ori','all'):
        state=copy.deepcopy(data['defaults']);state.update(mode='holes',count=2000,zoom=1.1,spread=180,size=1,supports=len(states)==2,bridgeWidth=7,supportSpacing=60,milkyWayDensity=65,showConstellations=True,constellationFilter=selection)
        states.append(state)
    rows=[]
    for name,state,model in zip(('playground-constellations-all','playground-constellations-orion','playground-constellations-supported'),states,evaluate(states)):
        (ROOT/(name+'.svg')).write_text(scene(state,model)+'\n')
        subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/(name+'.png')),str(ROOT/(name+'.svg'))],check=True)
        sheet=model.get('sheet')
        if sheet:
            out=ET.Element(tag('svg'),width='900mm',height='1800mm',viewBox='0 0 900 1800')
            ET.SubElement(out,tag('title')).text='Constellation dash cutouts — fabricator preflight required'
            ET.SubElement(out,tag('desc')).text='Assumed 3 mm steel; no kerf compensation or hardware holes. '+json.dumps(state)
            ET.SubElement(out,tag('path'),d=sheet['materialPath'],fill='none',stroke='black',**{'stroke-width':'.2'})
            (ROOT/(name+'-cut-outline.svg')).write_text(ET.tostring(out,encoding='unicode')+'\n')
        rows.append(dict(file=name,state=state,connections=len(model['constellationCuts']),sheet={k:v for k,v in sheet.items() if k not in ('materialPath','supportPath','links')} if sheet else None))
    (ROOT/'data/constellation-cut-review.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('Built physical constellation cutout reviews and supported cut outline.')


def build():
    data=json.loads((ROOT/'data/gate-playground.json').read_text())
    default=copy.deepcopy(data['defaults'])
    default['timeOffset']=0 # Preserve the original 6 p.m. comparison studies.
    default['showConstellations']=False
    # Preserve earlier named material studies as unsupported comparisons.
    default['supports']=False
    default['milkyWay']=False
    holes=copy.deepcopy(default);holes['mode']='holes'
    unzoomed=copy.deepcopy(default);unzoomed['zoom']=1
    rayholes=copy.deepcopy(default);rayholes['mode']='rayholes'
    aligned=copy.deepcopy(default);aligned['rotation']=-evaluate([default])[0]['startAngle']
    spread=copy.deepcopy(default);spread['spread']=180
    supported=copy.deepcopy(data['defaults']);supported.update(spread=180,timeOffset=0,showConstellations=False)
    supported_holes=copy.deepcopy(supported);supported_holes['mode']='rayholes';supported_holes.update(count=484,zoom=1.1,width=2,size=2.5)
    user_view=json.loads((ROOT/'data/gate-sheet-user-view.json').read_text())['state']
    user_view={**user_view,'timeOffset':0,'showConstellations':False}
    bright_holes=copy.deepcopy(data['defaults']);bright_holes['mode']='holes'
    bright_holes['timeOffset']=0
    bright_holes['showConstellations']=False
    bright_holes['milkyWay']=False
    milky=copy.deepcopy(bright_holes);milky.update(milkyWay=True,count=2000,zoom=1.1,spread=180)
    milky_raw=copy.deepcopy(milky);milky_raw['supports']=False
    states=[default,holes,unzoomed,rayholes,aligned,spread,supported,supported_holes,user_view,bright_holes,milky,milky_raw]
    models=evaluate(states)
    names=['playground-rays','playground-punched','playground-rays-unclipped','playground-ray-cutouts','playground-rays-vertical','playground-rays-spread','playground-supported-rays','playground-supported-cutouts','playground-supported-current','playground-brightness-holes','playground-milky-way','playground-milky-way-raw']
    for name,s,m in zip(names,states,models):
        svg=scene(s,m)
        (ROOT/(name+'.svg')).write_text(svg+'\n')
        subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/(name+'.png')),str(ROOT/(name+'.svg'))],check=True)
    options=''.join('<option value="'+m['id']+'"'+(' selected' if m['id']==default['mapId'] else '')+(' hidden disabled' if m['subject']!='wedding' else '')+'>'+m['label']+'</option>' for m in data['maps'])
    page=(ROOT/'gate-playground-template.html.in').read_text()
    initial=evaluate([data['defaults']])[0]
    page=page.replace('__MAP_OPTIONS__',options).replace('__SCENE__',scene(data['defaults'],initial))
    constellation_options='<option value="all">All visible constellations</option>'+''.join('<option value="'+g['id']+'">'+html.escape(g['name'])+'</option>' for g in data['constellations']['groups'])
    page=page.replace('__CONSTELLATION_OPTIONS__',constellation_options)
    page=page.replace('__INITIAL_RESULT__',f"{initial['frameHits']:,} of {initial['n']:,} rays reach the frame")
    page=page.replace('__DATA__',json.dumps(data,separators=(',',':')).replace('<','\\u003c'))
    page=page.replace('__MODEL__',(ROOT/'gate-playground-model.js').read_text()).replace('__CONTROLLER__',(ROOT/'gate-playground.js').read_text())
    licenses='\n'.join((ROOT/'vendor'/n).read_text() for n in ('LICENSE-BOOST.txt','LICENSE-JSBN.txt'))
    worker=('/*\n'+licenses.replace('*/','* /')+'\n*/\nconst SheetClipper=(()=>{const module={exports:{}};'+(ROOT/'vendor/clipper.js').read_text()+';return module.exports;})();\n'+
            (ROOT/'gate-playground-model.js').read_text()+(ROOT/'gate-sheet.js').read_text()+
            '\nonmessage=e=>{try{const {data,state}=e.data;const model=computeGatePlayground(data,state);postMessage({sheet:GateSheet.reinforce(data,model,state)});}catch(error){postMessage({error:String(error)});}};')
    page=page.replace('__SHEET_CODE__',json.dumps(worker).replace('<','\\u003c'))
    initial_stats={k:v for k,v in initial['sheet'].items() if k not in ('materialPath','supportPath','links')}
    # The initial outline is already in the SVG; reuse it until controls change.
    support_path=initial['sheet']['supportPath']
    page=page.replace('__INITIAL_SHEET__',json.dumps(dict(stats=initial_stats,supportPath=support_path)).replace('<','\\u003c'))
    page=page.replace('__SHEET_RESULT__','One connected steel piece' if initial['sheet']['ok'] else 'Support geometry needs review')
    (ROOT/'gate-playground.html').write_text(page)
    # Keep the local-file URL already open in the user's browser functional.
    (ROOT/'finite-wedding-rays-fixed.html').write_text(page)
    report=dict(default=data['defaults'],examples=[dict(file=name,state=s,stars=m['n'],background_stars=m['milkyWayCount'],frame_intersections=m['frameHits'],internal_endpoints=m['free'],visible_star_centers=m['visible'],sheet={k:v for k,v in m['sheet'].items() if k not in ('materialPath','supportPath','links')} if m['sheet'] else None) for name,s,m in zip(names,states,models)])
    (ROOT/'data/gate-playground-review.json').write_text(json.dumps(report,indent=2)+'\n')
    # Flat millimetre boundary contours for the supported review states. These
    # are design studies, with no kerf compensation or hardware mounting holes.
    for name,s,m in zip(names,states,models):
        if not m['sheet']:continue
        out=ET.Element(tag('svg'),width='900mm',height='1800mm',viewBox='0 0 900 1800')
        ET.SubElement(out,tag('title')).text='Gate cut-outline design study — fabricator preflight required'
        ET.SubElement(out,tag('desc')).text='Assumed 3 mm steel. No kerf compensation or hardware holes. '+json.dumps(s)
        ET.SubElement(out,tag('path'),d=m['sheet']['materialPath'],fill='none',stroke='black',**{'stroke-width':'.2'})
        (ROOT/(name+'-cut-outline.svg')).write_text(ET.tostring(out,encoding='unicode')+'\n')
    print(json.dumps([(name,m['frameHits'],m['free']) for name,m in zip(names,models)]))
    print('Built standalone playground, current-URL alias and twelve material review exports.')
    build_clock_reviews()
    build_constellation_reviews()


if __name__=='__main__':
    import sys
    if '--clock-only' in sys.argv:build_clock_reviews()
    else:build()
