"""Project the existing nearby-system sample above the wedding-night horizon.

Mean coordinates with catalog proper motion and IAU 1976 precession; no
refraction, nutation, annual aberration, topocentric parallax or local skyline.
"""
from datetime import datetime, timezone
import hashlib
import html
import json
import math
from pathlib import Path
import re
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
RAD = math.pi/180
ARCSEC = RAD/3600


def julian_date(utc):
    return utc.timestamp()/86400 + 2440587.5


def gmst_hours(jd):
    # USNO mean sidereal time; UTC approximates UT1 at concept precision.
    jd0 = math.floor(jd-.5)+.5
    d = jd0-2451545.0
    h = (jd-jd0)*24
    t = (jd-2451545.0)/36525
    return (6.697375 + .065709824279*d + 1.0027379*h + .0000258*t*t) % 24


def position_of_date(ra_deg, dec_deg, pm_arcsec_yr, pa_deg, jd):
    ra, dec = ra_deg*RAD, dec_deg*RAD
    v = (math.cos(dec)*math.cos(ra), math.cos(dec)*math.sin(ra), math.sin(dec))
    east = (-math.sin(ra), math.cos(ra), 0)
    north = (-math.sin(dec)*math.cos(ra), -math.sin(dec)*math.sin(ra), math.cos(dec))
    angle = pm_arcsec_yr*ARCSEC*(jd-2451545.0)/365.25
    tangent = [math.sin(pa_deg*RAD)*a+math.cos(pa_deg*RAD)*b for a,b in zip(east,north)]
    moved = [a*math.cos(angle)+b*math.sin(angle) for a,b in zip(v,tangent)]
    ra, dec = math.atan2(moved[1],moved[0]), math.asin(moved[2])
    # Lieske IAU 1976 J2000->date angles, also implemented by ERFA prec76.
    t = (jd-2451545.0)/36525
    zeta = (2306.2181*t + .30188*t*t + .017998*t*t*t)*ARCSEC
    z = (2306.2181*t + 1.09468*t*t + .018203*t*t*t)*ARCSEC
    theta = (2004.3109*t - .42665*t*t - .041833*t*t*t)*ARCSEC
    a = math.cos(dec)*math.sin(ra+zeta)
    b = math.cos(theta)*math.cos(dec)*math.cos(ra+zeta)-math.sin(theta)*math.sin(dec)
    c = math.sin(theta)*math.cos(dec)*math.cos(ra+zeta)+math.cos(theta)*math.sin(dec)
    return (math.atan2(a,b)+z) % (2*math.pi), math.asin(c)


def horizon(ra, dec, latitude_deg, sidereal_hours):
    phi, ha = latitude_deg*RAD, sidereal_hours*15*RAD-ra
    east = -math.cos(dec)*math.sin(ha)
    north = math.sin(dec)*math.cos(phi)-math.cos(dec)*math.cos(ha)*math.sin(phi)
    zenith = math.sin(dec)*math.sin(phi)+math.cos(dec)*math.cos(ha)*math.cos(phi)
    return dict(altitude_deg=math.asin(max(-1,min(1,zenith)))/RAD,
                azimuth_deg=(math.atan2(east,north)/RAD)%360,
                # Orthographic meridian plane: gate inward=zenith; gate up=north.
                angle_rad=math.atan2(north,zenith), above_horizon=zenith>0)


def prepare(source):
    raw = Path(source).read_bytes()
    data = json.loads((ROOT/'data/nearby-systems.json').read_text())
    assert hashlib.sha256(raw).hexdigest()==data['source_sha256']
    text = html.unescape(re.sub(r'</?[A-Za-z][^>]*>','',raw.decode()))
    motion = {}
    for line in text.splitlines():
        rank = re.match(r'^\s*(\d+)\.\s+',line)
        if not rank or not 1<=int(rank[1])<=100:
            continue
        coord = re.search(r'\d{2} \d{2} \d{2}\.\d [+-]\d{2} \d{2} \d{2}',line)
        pm = re.search(r'\s*[A-Z*]?\s*(\d+\.\d+)\s+(\d+\.\d+)',line[coord.end():])
        assert pm, line
        motion[int(rank[1])] = dict(pm_arcsec_yr=float(pm[1]),pa_deg=float(pm[2]))
    assert len(motion)==100
    event=dict(date='2024-04-27',location='San Francisco',latitude_deg=37.7749,
               longitude_deg=-122.4194,time_zone='America/Los_Angeles',
               default_time='18:00',time_status='User supplied approximately 6 p.m. local time; modeled at 18:00 PDT.',
               coordinate_status='Approximate city center, not a measured venue location.')
    frames=[]
    for minutes in range(17*60,24*60,30):
        time=f'{minutes//60:02}:{minutes%60:02}'
        local=datetime.fromisoformat(event['date']+'T'+time).replace(tzinfo=ZoneInfo(event['time_zone']))
        utc=local.astimezone(timezone.utc)
        jd=julian_date(utc)
        gmst=gmst_hours(jd)
        lst=(gmst+event['longitude_deg']/15)%24
        systems=[]
        for s in data['systems']:
            ra,dec=position_of_date(s['ra_deg'],s['dec_deg'],**motion[s['rank']],jd=jd)
            row=horizon(ra,dec,event['latitude_deg'],lst)
            row={k:round(v,9) if isinstance(v,float) else v for k,v in row.items()}
            systems.append(dict(rank=s['rank'],ra_of_date_deg=round(ra/RAD,9),dec_of_date_deg=round(dec/RAD,9),**row))
        frames.append(dict(time=time,label=local.strftime('%-I:%M %p')+' PDT',utc=utc.isoformat(),
                           julian_date=jd,gmst_hours=gmst,lmst_hours=lst,
                           above_horizon_count=sum(s['above_horizon'] for s in systems),systems=systems))
    result=dict(event=event,frames=frames,motion_by_rank=motion,
                method='Proper motion from J2000; IAU 1976 mean precession; USNO GMST; geometric altitude > 0; orthographic north/zenith meridian-plane projection.',
                limitations='No refraction, nutation, aberration, parallax, perspective acceleration, skyline, weather or brightness selection. Above horizon does not mean visible unaided.',
                sources=[data['source_url'],'https://aa.usno.navy.mil/faq/GAST','https://aa.usno.navy.mil/faq/alt_az','https://github.com/liberfa/erfa/blob/master/src/prec76.c'])
    (ROOT/'data/wedding-sky.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps([dict(time=f['time'],above_horizon=f['above_horizon_count'],lmst=f['lmst_hours']) for f in frames]))


if __name__=='__main__':
    import sys
    prepare(sys.argv[1])
