"""Solid steel infill with bright-star apertures; no support/constellation rays."""
import json
import math
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)
tag=lambda name:'{'+NS+'}'+name


def make_scene(study,scope):
    doc=ET.parse(ROOT/'wedding-concept.svg').getroot()
    mask=doc.find('.//'+tag('mask'))
    for el in list(mask):mask.remove(el)
    ET.SubElement(mask,tag('rect'),width='900',height='1800',fill='white')
    clipgroup=next(el for el in doc.iter(tag('g')) if el.get('clip-path'))
    clipgroup.clear();clipgroup.set('clip-path','url(#sg-door-clip)')
    # The previous hub boundary is no longer an element of this solid-panel idea.
    for parent in doc.iter():
        for child in list(parent):
            if child.tag==tag('path') and child.get('stroke')=='#5b6565':parent.remove(child)
    stars=study['window']['bright'] if scope=='window' else study['bright']
    holes=[]
    for s in stars:
        if scope=='window':
            x,y=s['x_mm'],s['y_mm']
            radius=.85*s['node_radius_mm']
        else:
            # With no handle-origin constraint, show a conventional circular
            # stereographic full sky: north up, east left, uniform display scale.
            r=370*math.tan(math.radians((90-s['altitude_deg'])/2))
            az=math.radians(s['azimuth_deg'])
            x,y=465-r*math.sin(az),900-r*math.cos(az)
            radius=max(2.5,4.8-1.15*s['magnitude'])
        hole=dict(key=s['key'],name=s['name'],hip=s['hip'],x_mm=round(x,6),y_mm=round(y,6),
                  radius_mm=round(radius,3),groups=s['groups'],magnitude=s['magnitude'])
        holes.append(hole)
        ET.SubElement(mask,tag('circle'),cx=f'{x:.6f}',cy=f'{y:.6f}',r=f'{radius:.3f}',fill='black',
                      **{'data-star-aperture':s['key']})
        ET.SubElement(clipgroup,tag('circle'),cx=f'{x:.6f}',cy=f'{y:.6f}',r=f'{radius+3:.3f}',
                      fill='none',stroke='#e7b35b',**{'stroke-width':'2.5','data-highlight-key':s['key'],'style':'display:none','pointer-events':'none'})
        ET.SubElement(clipgroup,tag('circle'),cx=f'{x:.6f}',cy=f'{y:.6f}',r='18',fill='transparent',
                      **{'data-star-key':s['key'],'data-tooltip':s['name']+f" · V {s['magnitude']:.2f}",'aria-label':s['name']})
    doc.find(tag('title')).text=f'Solid steel gate with {len(holes)} bright-star aperture positions'
    doc.find(tag('desc')).text=('Bright stars above the San Francisco horizon on April 27, 2024 around 6 p.m. PDT. '+
        ('Uniform-scale stereographic constellation window.' if scope=='window' else 'Full overhead sky in a circular stereographic projection, north up and east left.')+
        ' Dark material is retained steel; small round openings are cut out at projected star positions. '+
        'Larger holes represent brighter stars. There are no radial beams or constellation links. '+
        'The handle is ordinary hardware and is not the Sun or the chart origin. Daylight visibility is not implied. Fabrication unverified.')
    ids={el.get('id'):'punch-'+scope+'-'+el.get('id') for el in doc.iter() if el.get('id')}
    for el in doc.iter():
        for k,v in list(el.attrib.items()):
            if k=='id':el.set(k,ids[v])
            elif k=='aria-labelledby':el.set(k,' '.join(ids.get(s,s) for s in v.split()))
            else:
                for old,new in ids.items():v=v.replace('url(#'+old+')','url(#'+new+')')
                el.set(k,v)
    overlaps=[]
    for i,a in enumerate(holes):
        for b in holes[i+1:]:
            gap=math.hypot(a['x_mm']-b['x_mm'],a['y_mm']-b['y_mm'])-a['radius_mm']-b['radius_mm']
            if gap<0:overlaps.append(dict(stars=[a['name'],b['name']],overlap_mm=round(-gap,4)))
    return ET.tostring(doc,encoding='unicode'),dict(stars=holes,overlapping_aperture_pairs=overlaps)


def build():
    study=json.loads((ROOT/'data/sky-study.json').read_text())
    scenes={};layout={}
    for scope in ('window','full'):
        svg,layout[scope]=make_scene(study,scope)
        scenes[scope]=svg
        name='punched-stars-'+scope
        (ROOT/(name+'.svg')).write_text(svg+'\n')
        subprocess.run(['rsvg-convert','-w','1080','-o',str(ROOT/(name+'.png')),str(ROOT/(name+'.svg'))],check=True)
    metadata=dict(event=study['event'],concept='E: solid panel with star apertures',width_mm=900,height_mm=1800,
        layout=layout,status='Visual material study; overlapping circles intentionally depict merged openings. No manufacturing toolpaths or strength/security approval.',
        source_attribution=study['source'])
    (ROOT/'data/punched-stars.json').write_text(json.dumps(metadata,indent=2)+'\n')
    fragment=(ROOT/'punched-stars-template.html').read_text().replace('__WINDOW__',scenes['window']).replace('__FULL__',scenes['full'])
    fragment=fragment.replace('__PUNCH_DATA__',json.dumps(metadata,separators=(',',':'))).replace('__PUNCH_SCRIPT__',(ROOT/'punched-stars.js').read_text())
    (ROOT/'punched-wedding-stars.html').write_text(fragment)
    print('Built solid-panel punched-star material views: 100 window / 101 full-sky positions.')
    print('Merged aperture pairs:',{k:len(v['overlapping_aperture_pairs']) for k,v in layout.items()})


if __name__=='__main__':build()
