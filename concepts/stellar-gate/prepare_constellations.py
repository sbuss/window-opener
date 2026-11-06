"""Normalize only the HIP stick-figure data; no artwork or boundaries."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
COMMIT='daace2add6a1bf886e8ee1934f51e9c69f818d18'


def prepare(source):
    raw=Path(source).read_bytes();sky=json.loads(raw);groups=[]
    for figure in sky['constellations']:
        segments=[];seen=set()
        for line in figure['lines']:
            for a,b in zip(line,line[1:]):
                if not isinstance(a,int) or not isinstance(b,int) or a==b:continue
                pair=tuple(sorted((a,b)))
                if pair in seen:continue
                seen.add(pair);segments.append([a,b])
        name=figure['common_name']
        groups.append(dict(id=figure['id'].split()[-1],name=name.get('native',name['english']),segments=segments))
    groups.sort(key=lambda g:g['name'])
    data=dict(source=dict(name='Stellarium team, Modern sky culture constellation line data',
        url=f'https://github.com/Stellarium/stellarium/blob/{COMMIT}/skycultures/modern/index.json',
        attribution_url=f'https://github.com/Stellarium/stellarium/blob/{COMMIT}/skycultures/modern/description.md',
        commit=COMMIT,sha256=hashlib.sha256(raw).hexdigest(),license='CC BY-SA 4.0',
        license_url='https://creativecommons.org/licenses/by-sa/4.0/'),
        note='Conventional figure connections, not IAU constellation boundaries. HIP segments only; repeated edges removed; unsupported non-HIP endpoints omitted. Application converts connections to physical holes or dashes.',groups=groups)
    (ROOT/'data/constellation-guides.json').write_text(json.dumps(data,indent=2)+'\n')
    print('Prepared',len(groups),'figures with',sum(len(g['segments']) for g in groups),'HIP segments.')


if __name__=='__main__':
    import sys
    prepare(sys.argv[1])
