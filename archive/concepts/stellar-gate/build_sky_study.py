"""Build paired sky-position gate reviews, with no star-to-star connections."""
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)
tag=lambda name:'{'+NS+'}'+name


def scene(study,subset,scope='full'):
    # Reuse the committed gate/pillar scene; replace only retained star material.
    doc=ET.parse(ROOT/'wedding-concept.svg').getroot()
    mask=doc.find('.//'+tag('mask'))
    for el in list(mask)[4:]:
        mask.remove(el)
    clipgroup=next(el for el in doc.iter(tag('g')) if el.get('clip-path'))
    clipgroup.clear()
    clipgroup.set('clip-path','url(#sg-door-clip)')
    sky=study['window'][subset] if scope=='window' else study[subset]
    p=study['projection']
    for s in sky:
        if scope=='window':dx,dy=s['x_mm']-80,s['y_mm']-900
        else:dx,dy=p['radius_mm']*s['px'],-p['radius_mm']*s['py']
        x,y=p['handle_x_mm']+dx,p['handle_y_mm']+dy
        scale=2500/(dx*dx+dy*dy)**.5
        ET.SubElement(mask,tag('path'),dict(d=f'M80 900L{80+dx*scale:.6f} {900+dy*scale:.6f}',
            stroke='white',**{'stroke-width':str(p['web_mm']),'data-support-ray':s['key']}))
        ET.SubElement(mask,tag('circle'),dict(cx=f'{x:.6f}',cy=f'{y:.6f}',r=str(s['node_radius_mm']),fill='white',**{'data-steel-node':s['key']}))
        label=s['name']+' · '+(f"V {s['magnitude']:.2f}" if 'magnitude' in s else f"{s['distance_ly']:.2f} light-years")
        label+=f" · altitude {s['altitude_deg']:.1f}°"
        ET.SubElement(clipgroup,tag('circle'),dict(cx=f'{x:.6f}',cy=f'{y:.6f}',r=str(s['node_radius_mm']),
            fill='#e7b35b',style='display:none',**{'data-highlight-key':s['key'],'pointer-events':'none'}))
        ET.SubElement(clipgroup,tag('circle'),dict(cx=f'{x:.6f}',cy=f'{y:.6f}',r='18',fill='transparent',
            **{'data-star-key':s['key'],'data-tooltip':label,'aria-label':label}))
    title='Nearby systems' if subset=='nearby' else 'Bright stars and recognizable patterns'
    doc.find(tag('title')).text=f'{title}: {len(sky)} handle-origin rays, no constellation links'
    doc.find(tag('desc')).text=(f'San Francisco, April 27 2024 around 6 p.m. PDT. {len(sky)} '+
        ('nearby systems' if subset=='nearby' else 'bright stars, potentially visible in darkness')+
        ('. A uniformly scaled stereographic sky window, cropped from the wedding hemisphere. ' if scope=='window' else '. True sky positions transformed by a conformal hemisphere-to-semicircle map. ')+
        'Local angles preserved; scale varies across the sky. '
        'The handle symbolizes the Sun. All retained support rays originate at the handle; no line joins one star to another. '
        'Dark material is retained steel. Daylight visibility is not implied. Fabrication and security unverified.')
    # Two scenes coexist in the fragment, so give every SVG definition its own ID.
    ids={el.get('id'):scope+'-'+subset+'-'+el.get('id') for el in doc.iter() if el.get('id')}
    for el in doc.iter():
        for key,value in list(el.attrib.items()):
            if key=='id':
                el.set(key,ids[value])
            elif key=='aria-labelledby':
                el.set(key,' '.join(ids.get(v,v) for v in value.split()))
            else:
                for old,new in ids.items():
                    value=value.replace('url(#'+old+')','url(#'+new+')')
                el.set(key,value)
    return ET.tostring(doc,encoding='unicode')


def build():
    study=json.loads((ROOT/'data/sky-study.json').read_text())
    scenes={scope+'-'+key:scene(study,key,scope) for scope in ('full','window') for key in ('nearby','bright')}
    for key,svg in scenes.items():
        name=key.removeprefix('full-')+'-sky-concept'
        (ROOT/f'{name}.svg').write_text(svg+'\n')
        subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/f'{name}.png'),str(ROOT/f'{name}.svg')],check=True)
    fragment=(ROOT/'sky-study-template.html').read_text()
    for scope in ('full','window'):
        for key in ('nearby','bright'):
            fragment=fragment.replace('__'+scope.upper()+'_'+key.upper()+'_SCENE__',scenes[scope+'-'+key])
    fragment=fragment.replace('__STUDY__',json.dumps(study,separators=(',',':'))).replace('__STUDY_SCRIPT__',(ROOT/'sky-study.js').read_text())
    (ROOT/'wedding-sky-comparison.html').write_text(fragment)
    print('Built nearby-system and bright-star sky-position SVG/PNG reviews and paired interactive comparison.')


if __name__=='__main__':
    build()
