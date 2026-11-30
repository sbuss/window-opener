"""Collect all existing map options and a denser full wedding hemisphere."""
import csv
import hashlib
import json
import math
from pathlib import Path
import runpy
import numpy as np

ROOT=Path(__file__).resolve().parent


def prepare(source):
    dense=json.loads((ROOT/'data/finite-rays.json').read_text())
    study=json.loads((ROOT/'data/sky-study.json').read_text())
    assert hashlib.sha256(Path(source).read_bytes()).hexdigest()==study['source']['sha256']
    nearby=json.loads((ROOT/'data/nearby-systems.json').read_text())
    wedding=json.loads((ROOT/'data/wedding-sky.json').read_text())
    frame=next(f for f in wedding['frames'] if f['time']=='18:00')
    astro=runpy.run_path(str(ROOT/'prepare_wedding.py'))
    # Packed point: key, name, x mm, y mm, marker radius mm, magnitude or null.
    pack=lambda s,x=None,y=None,r=None:[s['key'],s['name'],round(s['x_mm'] if x is None else x,6),
        round(s['y_mm'] if y is None else y,6),s.get('radius_mm',s.get('node_radius_mm',6)) if r is None else r,s.get('magnitude')]
    candidates=[]
    for row in csv.DictReader(Path(source).open()):
        if row['id']=='0' or not row['mag'] or float(row['mag'])>8.5:continue
        pmra,pmdec=float(row['pmra'] or 0),float(row['pmdec'] or 0)
        ra,dec=astro['position_of_date'](float(row['ra'])*15,float(row['dec']),math.hypot(pmra,pmdec)/1000,
            math.degrees(math.atan2(pmra,pmdec)),frame['julian_date'])
        h=astro['horizon'](ra,dec,study['event']['latitude_deg'],frame['lmst_hours'])
        if not h['above_horizon']:continue
        key='hip-'+row['hip'] if row['hip'] else 'hyg-'+row['id']
        radius=370*math.tan(math.radians((90-h['altitude_deg'])/2));az=math.radians(h['azimuth_deg'])
        mag=float(row['mag'])
        candidates.append((mag,int(row['id']),[math.cos(dec)*math.cos(ra),math.cos(dec)*math.sin(ra),math.sin(dec)],
            [key,row['proper'] or row['bf'].strip() or key,round(465-radius*math.sin(az),6),round(900-radius*math.cos(az),6),round(max(2.4,min(8,7-1.2*mag)),3),mag]))
    candidates.sort(key=lambda s:(s[0],s[1]))
    full=[];vectors=np.zeros((2000,3));threshold=math.cos(math.radians(1/60))
    for _,_,v,p in candidates:
        n=len(full)
        if n and np.any(vectors[:n]@v>threshold):continue
        vectors[n]=v;full.append(p)
        if len(full)==2000:break
    assert len(full)==2000
    maps=[]
    def add(key,subject,label,points,default=None,distance=False):
        maps.append(dict(id=key,subject=subject,label=label,points=points,
            defaultCount=default or len(points),distanceBased=distance))
    add('wedding-window','wedding','Constellation window · dense catalog',[pack(s) for s in dense['stars']],1000)
    add('wedding-full','wedding','Whole overhead sky · circular map',full,1000)
    add('wedding-bright-window','wedding','Original bright-star window · 100 stars',[pack(s) for s in study['window']['bright']])
    add('wedding-bright-fan','wedding','Original full-hemisphere fan · 101 stars',
        [pack(s,80+760*s['px'],900-760*s['py']) for s in study['bright']])
    def spatial(rows,angles):
        out=[]
        for s,a in zip(rows,angles):
            r=30*s['distance_ly']
            out.append(['recons-'+str(s['rank']),s['name'],round(80+r*math.cos(a),6),round(900-r*math.sin(a),6),6,None])
        return out
    a=[s for s in nearby['systems'] if s['visible']]
    add('nearby-dense','nearby','Densest 180° view · 61 systems',spatial(a,[s['angle_rad'] for s in a]),distance=True)
    a=[s for s in frame['systems'] if s['above_horizon']]
    add('nearby-wedding','nearby','Wedding hemisphere · 49 systems',spatial([nearby['systems'][s['rank']-1] for s in a],[s['angle_rad'] for s in a]),distance=True)
    a=nearby['systems']
    add('nearby-compressed','nearby','All 100 systems · compressed fan',spatial(a,[s['angle_rad']/2 for s in a]),distance=True)
    add('nearby-window','nearby','Constellation window · 23 systems',[pack(s) for s in study['window']['nearby']])
    for m in maps:
        if m['subject']=='wedding':m['milkyWayLayer']='full' if m['id']=='wedding-full' else 'fan' if m['id']=='wedding-bright-fan' else 'window'
    event={**study['event'], 'default_time':'17:38',
           'time_status':'User confirmed official marriage at 17:38 PDT on 27 April 2024.'}
    data=dict(event=event,maps=maps,groups=study['groups'],
        constellations=json.loads((ROOT/'data/constellation-guides.json').read_text()),
        wedding=dict(local_time='17:38',utc='2024-04-28T00:38:00+00:00',reference_offset_minutes=-22),
        timeSky=json.loads((ROOT/'data/gate-time.json').read_text()),
        milkyWay=json.loads((ROOT/'data/milky-way.json').read_text()),
        dimensions=dict(width=900,height=1800,frame=40,origin=[80,900]),
        defaults=dict(mode='rays',subject='wedding',mapId='wedding-window',count=1000,zoom=1.45,rotation=0,spread=None,width=4,size=1,
                      guards=dict(rays=220,holes=0,rayholes=220),highlight='none',
                      supports=True,bridgeWidth=10,minWeb=3,supportSpacing=120,showSupports=False,
                      milkyWay=True,milkyWayDensity=60,timeOffset=-22,
                      showConstellations=True,constellationFilter='all',
                      constellationWidth=4,constellationLength=8,constellationGap=12,
                      weddingTimeUtc='2024-04-28T00:38:00+00:00',timeReferenceUtc=frame['utc']),
        source=study['source'])
    (ROOT/'data/gate-playground.json').write_text(json.dumps(data,indent=2)+'\n')
    print('Prepared',len(maps),'map options:',[(m['id'],len(m['points'])) for m in maps])


if __name__=='__main__':
    import sys
    prepare(sys.argv[1])
