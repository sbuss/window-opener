"""Fainter real catalog stars near the Galactic plane, in wedding-sky frames."""
import cmath
import csv
import hashlib
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parent
RAD=math.pi/180
POLE_RA,POLE_DEC=192.8594812065348,27.12825118085622


def galactic_latitude(ra_deg,dec_deg):
    ra,dec=ra_deg*RAD,dec_deg*RAD
    return math.asin(max(-1,min(1,math.sin(dec)*math.sin(POLE_DEC*RAD)+
        math.cos(dec)*math.cos(POLE_DEC*RAD)*math.cos(ra-POLE_RA*RAD))))/RAD


def prepare(source):
    study=json.loads((ROOT/'data/sky-study.json').read_text())
    assert hashlib.sha256(Path(source).read_bytes()).hexdigest()==study['source']['sha256']
    wedding=json.loads((ROOT/'data/wedding-sky.json').read_text())
    frame=next(f for f in wedding['frames'] if f['time']=='18:00')
    astro=runpy.run_path(str(ROOT/'prepare_wedding.py'))
    fan=runpy.run_path(str(ROOT/'prepare_sky_study.py'))['project']
    wp=study['window']['projection']
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    candidates={k:[] for k in ('window','full','fan')};records={}
    for row in csv.DictReader(Path(source).open()):
        if not row['mag'] or not (7<=float(row['mag'])<=10.5):continue
        ra0,dec0=float(row['ra'])*15,float(row['dec'])
        b=galactic_latitude(ra0,dec0)
        if abs(b)>12:continue
        pmra,pmdec=float(row['pmra'] or 0),float(row['pmdec'] or 0)
        ra,dec=astro['position_of_date'](ra0,dec0,math.hypot(pmra,pmdec)/1000,
            math.degrees(math.atan2(pmra,pmdec)),frame['julian_date'])
        h=astro['horizon'](ra,dec,study['event']['latitude_deg'],frame['lmst_hours'])
        if not h['above_horizon']:continue
        key='hip-'+row['hip'] if row['hip'] else 'hyg-'+row['id']
        records[key]=dict(magnitude=float(row['mag']),galactic_lat_deg=round(b,8),
            ra_j2000_deg=ra0,dec_j2000_deg=dec0,altitude_deg=round(h['altitude_deg'],8),
            azimuth_deg=round(h['azimuth_deg'],8),ra_of_date_deg=round(ra/RAD,10),dec_of_date_deg=round(dec/RAD,10))
        v=[math.cos(dec)*math.cos(ra),math.cos(dec)*math.sin(ra),math.sin(dec)]
        z=complex(dot(v,wp['east']),dot(v,wp['north']))/(1+dot(v,wp['center_equatorial_of_date']))
        z*=cmath.exp(1j*wp['rotation_rad'])
        window=[wp['center_mm'][0]+wp['scale_mm']*z.real,wp['center_mm'][1]-wp['scale_mm']*z.imag]
        r=370*math.tan((90-h['altitude_deg'])*RAD/2);az=h['azimuth_deg']*RAD
        full=[465-r*math.sin(az),900-r*math.cos(az)]
        f=fan(h['altitude_deg'],h['azimuth_deg'],study['projection']['roll_deg'])
        positions=dict(window=window,full=full,fan=[80+760*f.real,900-760*f.imag])
        # Deterministic weighted ordering favors the Galactic midplane. Only
        # selection is weighted: no catalog direction is invented or moved.
        u=(int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],'big')+.5)/2**64
        priority=-math.log(u)/math.exp(-.5*(b/4.5)**2)
        for name,(x,y) in positions.items():
            if math.hypot(x-80,y-900)>2450:continue
            in_panel=40<x<860 and 40<y<1760
            candidates[name].append((not in_panel,priority,key,round(x,6),round(y,6)))
    layers={};used=set()
    for name,rows in candidates.items():
        rows.sort()
        layers[name]=[[key,x,y] for _,_,key,x,y in rows[:4000]]
        used.update(p[0] for p in layers[name])
    data=dict(event=study['event'],utc=frame['utc'],source=study['source'],
        galactic_pole_j2000_deg=[POLE_RA,POLE_DEC],
        coordinate_reference='https://github.com/astropy/astropy/blob/main/astropy/coordinates/builtin_frames/galactic.py',
        selection=dict(magnitude_range=[7,10.5],max_abs_galactic_latitude_deg=12,latitude_sigma_deg=4.5,
            max_candidates_per_projection=4000,max_visible_background=2000,hole_diameter_mm=3),
        note='Decorative density emphasis using real fainter catalog positions near the Galactic plane. Not a photograph, measured surface-brightness map, dust model or actual daylight visibility claim.',
        stars={k:records[k] for k in sorted(used)},layers=layers)
    (ROOT/'data/milky-way.json').write_text(json.dumps(data,indent=2)+'\n')
    print('Prepared Milky Way:',len(used),'unique catalog records;', {k:len(v) for k,v in layers.items()})


if __name__=='__main__':
    import sys
    prepare(sys.argv[1])
