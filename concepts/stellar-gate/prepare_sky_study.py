"""Two wedding-hemisphere subjects with sky positions, without constellation edges."""
import cmath
import csv
import hashlib
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parent
ASTRO=runpy.run_path(str(ROOT/'prepare_wedding.py'))
RAD=math.pi/180
ORION=[27989,25336,24436,27366,26727,26311,25930]
DIPPER=[54061,53910,58001,59774,62956,65378,67301]


def project(altitude_deg,azimuth_deg,roll_deg):
    """Stereographic upper hemisphere -> conformal right half disk.

    w is the stereographic unit disk. t maps it to the lower half plane,
    sqrt(t) to the fourth quadrant; the final Mobius map gives Re(z)>0,
    |z|<1. The composition is conformal in the open hemisphere.
    """
    radius=math.tan((math.pi/2-altitude_deg*RAD)/2)
    w=radius*complex(-math.sin(azimuth_deg*RAD),math.cos(azimuth_deg*RAD))*cmath.exp(1j*roll_deg*RAD)
    t=-1j*(1+w)/(1-w)
    m=cmath.sqrt(t)
    return 1j*(m-1)/(m+1)


def prepare(source):
    wedding=json.loads((ROOT/'data/wedding-sky.json').read_text())
    frame=next(f for f in wedding['frames'] if f['time']=='18:00')
    nearby=json.loads((ROOT/'data/nearby-systems.json').read_text())
    bright_candidates=[]
    for row in csv.DictReader(Path(source).open()):
        if row['id']=='0' or not row['mag'] or float(row['mag'])>4.5:
            continue
        pmra,pmdec=float(row['pmra'] or 0),float(row['pmdec'] or 0)
        ra,dec=ASTRO['position_of_date'](float(row['ra'])*15,float(row['dec']),
            math.hypot(pmra,pmdec)/1000,math.degrees(math.atan2(pmra,pmdec)),frame['julian_date'])
        hor=ASTRO['horizon'](ra,dec,wedding['event']['latitude_deg'],frame['lmst_hours'])
        if not hor['above_horizon']:
            continue
        key='hip-'+row['hip'] if row['hip'] else 'hyg-'+row['id']
        name=row['proper'] or row['bf'].strip() or key
        bright_candidates.append(dict(key=key,hip=int(row['hip']) if row['hip'] else None,
            hyg_id=int(row['id']),name=name,constellation=row['con'],magnitude=float(row['mag']),
            ra_j2000_deg=float(row['ra'])*15,dec_j2000_deg=float(row['dec']),
            pmra_mas_yr=pmra,pmdec_mas_yr=pmdec,
            ra_of_date_deg=ra/RAD,dec_of_date_deg=dec/RAD,
            altitude_deg=hor['altitude_deg'],azimuth_deg=hor['azimuth_deg']))
    bright_candidates.sort(key=lambda s:(s['magnitude'],s['hyg_id']))
    # Avoid visually duplicating unresolved close components; no summed-flux claim.
    bright=[]
    duplicate_keys=[]
    for s in bright_candidates:
        ra,dec=s['ra_of_date_deg']*RAD,s['dec_of_date_deg']*RAD
        if any(math.cos(dec)*math.cos(o['dec_of_date_deg']*RAD)*math.cos(ra-o['ra_of_date_deg']*RAD)+math.sin(dec)*math.sin(o['dec_of_date_deg']*RAD)>math.cos(RAD/60) for o in bright):
            duplicate_keys.append(s['key'])
            continue
        bright.append(s)
        if len(bright)==100:
            break
    assert len(bright)==100
    groups={'Orion':ORION,'Big Dipper':DIPPER}
    selected_hips={s['hip'] for s in bright}
    supplements=[]
    for hip in ORION+DIPPER:
        if hip not in selected_hips:
            match=next(s for s in bright_candidates if s['hip']==hip)
            bright.append(match)
            supplements.append(match['name'])
            selected_hips.add(hip)
    assert set(ORION+DIPPER)<=selected_hips,selected_hips
    # Fit a common orientation without independently moving any star or group.
    landmarks={s['hip']:s for s in bright if s['hip'] in ORION+DIPPER}
    best=None
    for roll in range(360):
        points={hip:project(s['altitude_deg'],s['azimuth_deg'],roll) for hip,s in landmarks.items()}
        clear=min(abs(z) for z in points.values())
        belt=[points[hip] for hip in [26727,26311,25930]]
        belt_gap=min(abs(a-b) for i,a in enumerate(belt) for b in belt[i+1:])
        dipper=[points[hip] for hip in DIPPER]
        dipper_gap=min(abs(a-b) for i,a in enumerate(dipper) for b in dipper[i+1:])
        # Favor visible separate belt markers and keep both asterisms off the hub.
        score=min(clear-.30,.15)*3 + min(belt_gap,.08)*8 + min(dipper_gap,.08)*3
        if best is None or score>best[0]:
            best=(score,roll,clear,belt_gap,dipper_gap)
    _,roll,clear,belt_gap,dipper_gap=best
    systems=[]
    for row in frame['systems']:
        if not row['above_horizon']:
            continue
        s=nearby['systems'][row['rank']-1]
        systems.append(dict(key='recons-'+str(s['rank']),name=s['name'],rank=s['rank'],
            distance_ly=s['distance_ly'],altitude_deg=row['altitude_deg'],azimuth_deg=row['azimuth_deg']))
    for subset in (bright,systems):
        for s in subset:
            z=project(s['altitude_deg'],s['azimuth_deg'],roll)
            s['px']=round(z.real,10)
            s['py']=round(z.imag,10)
            s['groups']=[name for name,hips in groups.items() if s.get('hip') in hips]
            # Node radii are review choices; local spacing governs later laser details.
            s['node_radius_mm']=round(max(3,5.4-1.25*s['magnitude']),2) if 'magnitude' in s else 6
    # A uniformly scaled stereographic window makes constellation details larger.
    # Its center is halfway between the Orion and Dipper spherical centroids.
    def vec(s):
        ra,dec=s['ra_of_date_deg']*RAD,s['dec_of_date_deg']*RAD
        return [math.cos(dec)*math.cos(ra),math.cos(dec)*math.sin(ra),math.sin(dec)]
    def unit(v):
        norm=math.sqrt(sum(x*x for x in v));return [x/norm for x in v]
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    centers=[]
    for hips in (ORION,DIPPER):
        points=[vec(landmarks[h]) for h in hips]
        centers.append(unit([sum(p[k] for p in points) for k in range(3)]))
    center=unit([a+b for a,b in zip(*centers)])
    ra0=math.atan2(center[1],center[0]);dec0=math.asin(center[2])
    east=[-math.sin(ra0),math.cos(ra0),0]
    north=[-math.sin(dec0)*math.cos(ra0),-math.sin(dec0)*math.sin(ra0),math.cos(dec0)]
    def tangent(v):
        den=1+dot(v,center)
        return complex(dot(v,east),dot(v,north))/den
    direction=tangent(centers[1])-tangent(centers[0])
    rotation=cmath.exp(1j*(math.pi/2-cmath.phase(direction)))
    scale=1300
    def window_position(v):
        z=tangent(v)*rotation
        return 470+scale*z.real,900-scale*z.imag
    def window_rows(rows,near=False):
        out=[]
        for s in rows:
            if near:
                date_row=frame['systems'][s['rank']-1]
                v=vec(date_row)
            else:v=vec(s)
            x,y=window_position(v)
            if not (120<x<840 and 70<y<1730):continue
            row=dict(s,x_mm=round(x,6),y_mm=round(y,6))
            row['groups']=[name for name,hips in groups.items() if s.get('hip') in hips]
            row['node_radius_mm']=round(max(6,11-1.5*s['magnitude']),2) if not near else 8
            out.append(row)
        return out
    window_bright=window_rows(bright_candidates)
    window_bright=sorted(window_bright,key=lambda s:(s['magnitude'],s['hyg_id']))
    # The earlier all-sky list is already filtered for close components. Apply the
    # same separation criterion here before selecting the brightest window stars.
    selected=[]
    for s in window_bright:
        if any(dot(vec(s),vec(o))>math.cos(RAD/60) for o in selected):continue
        selected.append(s)
        if len(selected)==100:break
    window_hips={s['hip'] for s in selected}
    for hip in ORION+DIPPER:
        if hip not in window_hips:
            selected.append(next(s for s in window_bright if s['hip']==hip))
    assert set(ORION+DIPPER)<={s['hip'] for s in selected}
    window_nearby=window_rows(systems,near=True)
    result=dict(event=wedding['event'],time='18:00',utc=frame['utc'],
        projection=dict(name='Stereographic hemisphere with conformal right-half-disk map',
            roll_deg=roll,radius_mm=760,web_mm=4,handle_x_mm=80,handle_y_mm=900,
            orion_belt_min_gap_mm=belt_gap*760,big_dipper_min_gap_mm=dipper_gap*760,
            landmark_min_radius_mm=clear*760,
            note='Local angles preserved; scale varies across field. Nodes encode sky positions, not stellar distance. Handle Sun is symbolic origin of support rays, not the apparent position of the Sun in this sky chart.'),
        bright_selection=dict(count=len(bright),faintest_magnitude=max(s['magnitude'] for s in bright),
            rule='100 brightest HYG v4.1 records above geometric horizon, plus missing main Orion/Big Dipper members. Drop entries within one arcminute of a brighter selected record. Catalog magnitudes; no flux combination.',
            supplements=supplements,
            dropped_close_components=duplicate_keys,
            visibility='Potential unaided stars in darkness. Not a claim of visual visibility at 6 p.m. in daylight, or through San Francisco light pollution.'),
        groups=groups,nearby=systems,bright=bright,
        window=dict(nearby=window_nearby,bright=selected,projection=dict(
            name='Uniform-scale stereographic sky window',center_equatorial_of_date=center,
            east=east,north=north,rotation_rad=cmath.phase(rotation),scale_mm=scale,
            center_mm=[470,900],window_bounds_mm=[120,70,840,1730],web_mm=4,
            note='Crops the wedding hemisphere. Local angles retained without anisotropic stretch; all nodes stay at projected sky positions.')),
        source=dict(name='HYG v4.1, David Nash / Astronomy Nexus',
            url='https://github.com/astronexus/HYG-Database',
            download='https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv',
            sha256=hashlib.sha256(Path(source).read_bytes()).hexdigest(),
            license='CC BY-SA 4.0',license_url='https://creativecommons.org/licenses/by-sa/4.0/',
            modifications='Selected, propagated to wedding date, horizon-filtered and projected; marker sizes derived from magnitude.'))
    (ROOT/'data/sky-study.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(nearby=len(systems),bright=len(bright),faintest=result['bright_selection']['faintest_magnitude'],projection=result['projection']),indent=2))


if __name__=='__main__':
    import sys
    prepare(sys.argv[1])
