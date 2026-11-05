"""Whole-day catalog and fixed local projection reference for the wedding clock."""
import csv
import hashlib
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parent


def prepare(source):
    study=json.loads((ROOT/'data/sky-study.json').read_text())
    assert hashlib.sha256(Path(source).read_bytes()).hexdigest()==study['source']['sha256']
    wedding=json.loads((ROOT/'data/wedding-sky.json').read_text())
    frame=next(f for f in wedding['frames'] if f['time']=='18:00')
    astro=runpy.run_path(str(ROOT/'prepare_wedding.py'))
    latitude=runpy.run_path(str(ROOT/'prepare_milky_way.py'))['galactic_latitude']
    foreground=[];background=[]
    for row in csv.DictReader(Path(source).open()):
        if row['id']=='0' or not row['mag']:continue
        mag=float(row['mag'])
        if mag>10.5:continue
        b=latitude(float(row['ra'])*15,float(row['dec']))
        is_background=7<=mag<=10.5 and abs(b)<=12
        if mag>8.5 and not is_background:continue
        pmra,pmdec=float(row['pmra'] or 0),float(row['pmdec'] or 0)
        ra,dec=astro['position_of_date'](float(row['ra'])*15,float(row['dec']),math.hypot(pmra,pmdec)/1000,
            math.degrees(math.atan2(pmra,pmdec)),frame['julian_date'])
        if dec*180/math.pi<=study['event']['latitude_deg']-90:continue
        key='hip-'+row['hip'] if row['hip'] else 'hyg-'+row['id']
        packed=[key,row['proper'] or row['bf'].strip() or key,
                round(math.cos(dec)*math.cos(ra),11),round(math.cos(dec)*math.sin(ra),11),round(math.sin(dec),11),mag]
        if mag<=8.5:foreground.append((mag,int(row['id']),packed))
        if is_background:
            u=(int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],'big')+.5)/2**64
            priority=-math.log(u)/math.exp(-.5*(b/4.5)**2)
            background.append((priority,packed))
    foreground.sort(key=lambda r:(r[0],r[1]));background.sort(key=lambda r:r[0])
    # Suppress unresolved companions once across the full-day sample. A 3D
    # cell index keeps this independent of viewing projection and time.
    cell=math.sin(math.pi/10800);threshold=math.cos(math.pi/10800)
    grid={};stars=[]
    for _,_,p in foreground:
        v=p[2:5];g=tuple(math.floor(c/cell) for c in v)
        close=False
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                for dz in (-1,0,1):
                    for other in grid.get((g[0]+dx,g[1]+dy,g[2]+dz),[]):
                        if sum(a*b for a,b in zip(v,other))>threshold:close=True
        if close:continue
        stars.append(p);grid.setdefault(g,[]).append(v)
    data=dict(utc=frame['utc'],julian_date=frame['julian_date'],lmst_hours=frame['lmst_hours'],
        latitude_deg=study['event']['latitude_deg'],source=study['source'],
        window=study['window']['projection'],window_bounds_mm=[105,50,850,1750],
        fan_roll_deg=study['projection']['roll_deg'],foreground=stars,background=[r[1] for r in background],
        packed_fields=['key','name','equatorial_of_date_x','equatorial_of_date_y','equatorial_of_date_z','visual_magnitude'],
        method='Wedding-date proper motion and mean precession held fixed across ±12 hours; mean sidereal rotation advances the local sky. Geometric horizon, no refraction, skyline or actual visibility model.')
    (ROOT/'data/gate-time.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
    print('Prepared clock:',len(stars),'foreground and',len(background),'background candidates')


if __name__=='__main__':
    import sys
    prepare(sys.argv[1])
