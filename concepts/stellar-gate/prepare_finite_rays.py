"""Expand the wedding-sky window without moving or fabricating star positions."""
import cmath
import csv
import hashlib
import json
import math
from pathlib import Path
import runpy
import numpy as np

ROOT=Path(__file__).resolve().parent


def prepare(source):
    params=json.loads((ROOT/'finite-rays-parameters.json').read_text())
    old=json.loads((ROOT/'data/sky-study.json').read_text())
    assert hashlib.sha256(Path(source).read_bytes()).hexdigest()==old['source']['sha256']
    wedding=json.loads((ROOT/'data/wedding-sky.json').read_text())
    frame=next(f for f in wedding['frames'] if f['time']=='18:00')
    astro=runpy.run_path(str(ROOT/'prepare_wedding.py'))
    p=old['window']['projection']
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    rows=[]
    for row in csv.DictReader(Path(source).open()):
        if row['id']=='0' or not row['mag'] or float(row['mag'])>params['maximum_catalog_magnitude']:continue
        pmra,pmdec=float(row['pmra'] or 0),float(row['pmdec'] or 0)
        ra,dec=astro['position_of_date'](float(row['ra'])*15,float(row['dec']),math.hypot(pmra,pmdec)/1000,
            math.degrees(math.atan2(pmra,pmdec)),frame['julian_date'])
        h=astro['horizon'](ra,dec,old['event']['latitude_deg'],frame['lmst_hours'])
        if not h['above_horizon']:continue
        v=[math.cos(dec)*math.cos(ra),math.cos(dec)*math.sin(ra),math.sin(dec)]
        z=complex(dot(v,p['east']),dot(v,p['north']))/(1+dot(v,p['center_equatorial_of_date']))
        z*=cmath.exp(1j*p['rotation_rad'])
        x,y=p['center_mm'][0]+p['scale_mm']*z.real,p['center_mm'][1]-p['scale_mm']*z.imag
        left,top,right,bottom=params['window_bounds_mm']
        if not (left<x<right and top<y<bottom):continue
        key='hip-'+row['hip'] if row['hip'] else 'hyg-'+row['id']
        rows.append(dict(key=key,hyg_id=int(row['id']),name=row['proper'] or row['bf'].strip() or key,
            x_mm=round(x,6),y_mm=round(y,6),magnitude=float(row['mag']),
            ra_j2000_deg=float(row['ra'])*15,dec_j2000_deg=float(row['dec']),
            pmra_mas_yr=pmra,pmdec_mas_yr=pmdec,
            altitude_deg=round(h['altitude_deg'],8),v=v))
    rows.sort(key=lambda s:(s['magnitude'],s['hyg_id']))
    count=max(params['counts']);vectors=np.zeros((count,3));selected=[]
    threshold=math.cos(math.radians(params['close_record_separation_arcmin']/60))
    for s in rows:
        n=len(selected)
        v=np.array(s.pop('v'))
        if n and np.any(vectors[:n]@v>threshold):continue
        vectors[n]=v
        s['radius_mm']=round(max(2.4,min(8,7-1.2*s['magnitude'])),3)
        selected.append(s)
        if len(selected)==count:break
    assert len(selected)==count,(len(selected),len(rows))
    stats=[]
    for n in params['counts']:
        a=selected[:n]
        # Endpoint grid occupancy provides a reproducible check against big
        # catalog-sampling gaps; it is not a structural or reach-through metric.
        bins={(min(7,int((s['x_mm']-105)/745*8)),min(17,int((s['y_mm']-50)/1700*18))) for s in a}
        stats.append(dict(count=n,faintest_magnitude=a[-1]['magnitude'],occupied_endpoint_bins=len(bins),total_endpoint_bins=144))
    data=dict(event=old['event'],utc=frame['utc'],parameters=params,projection=p,source=old['source'],stars=selected,density_stats=stats,
        rule='Brightest HYG catalog records above the wedding horizon and in the expanded stereographic window; remove records within one arcminute of a brighter selected record.',
        line_rule='Straight centerline from handle to the star center, and nothing past that endpoint. Retain the line and terminal star disc as steel.',
        visibility='Deeper catalog samples include stars too faint for unaided vision; not a daylight or San Francisco visibility claim.')
    (ROOT/'data/finite-rays.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(stats))


if __name__=='__main__':
    import sys
    prepare(sys.argv[1])
