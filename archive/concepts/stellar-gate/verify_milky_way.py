"""Check the background's actual Galactic selection and projection alignment."""
import cmath
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parent
mw=json.loads((ROOT/'data/milky-way.json').read_text())
study=json.loads((ROOT/'data/sky-study.json').read_text())
pg=json.loads((ROOT/'data/gate-playground.json').read_text())
prep=runpy.run_path(str(ROOT/'prepare_milky_way.py'))
latitude=prep['galactic_latitude']
assert abs(latitude(192.8594812065348,27.12825118085622)-90)<1e-6
assert abs(latitude(266.405,-28.93617))<.0001
assert mw['source']['sha256']==study['source']['sha256']
assert mw['event']==study['event'] and mw['utc']=='2024-04-28T01:00:00+00:00'
assert pg['milkyWay']==mw
for key,s in mw['stars'].items():
    assert key.startswith(('hip-','hyg-'))
    assert 7<=s['magnitude']<=10.5 and 0<s['altitude_deg']<=90
    b=latitude(s['ra_j2000_deg'],s['dec_j2000_deg'])
    assert abs(b)<=12 and abs(b-s['galactic_lat_deg'])<1e-7
fan=runpy.run_path(str(ROOT/'prepare_sky_study.py'))['project']
p=study['window']['projection'];rad=math.pi/180
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
used=set()
for name,rows in mw['layers'].items():
    assert len(rows)==4000 and len({r[0] for r in rows})==4000
    for key,x,y in rows:
        used.add(key);s=mw['stars'][key]
        assert math.hypot(x-80,y-900)<=2450.000001
        if name=='window':
            a,d=s['ra_of_date_deg']*rad,s['dec_of_date_deg']*rad
            v=[math.cos(d)*math.cos(a),math.cos(d)*math.sin(a),math.sin(d)]
            z=complex(dot(v,p['east']),dot(v,p['north']))/(1+dot(v,p['center_equatorial_of_date']))
            z*=cmath.exp(1j*p['rotation_rad'])
            expected=[470+1300*z.real,900-1300*z.imag]
        elif name=='full':
            r=370*math.tan((90-s['altitude_deg'])*rad/2);a=s['azimuth_deg']*rad
            expected=[465-r*math.sin(a),900-r*math.cos(a)]
        else:
            z=fan(s['altitude_deg'],s['azimuth_deg'],study['projection']['roll_deg'])
            expected=[80+760*z.real,900-760*z.imag]
        assert math.hypot(x-expected[0],y-expected[1])<.00001
assert used==set(mw['stars'])
print('PASS: Milky Way records are faint, near the Galactic plane and above the wedding horizon; all three projections match the foreground frame.')
