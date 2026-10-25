"""Reuse the current CAD renderer with only the metal fit copies visible."""
from pathlib import Path
import json,re
R=Path(__file__).resolve().parent;ROOT=R.parents[1];s=(ROOT/'controls/thread-m5/encoder/viewer.html').read_text();D=json.loads((R/'model_data.json').read_text());names={'S_metal_base','Front_capture_plate','Front_capture_keeper','Rear_bent_hanger'};D['parts']=[p for p in D['parts']if p['name']in names]
i=s.index(';const D=')+9;_,n=json.JSONDecoder().raw_decode(s[i:]);s=s[:i]+json.dumps(D,separators=(',',':'))+s[i+n:]
i=s.index('const COMPARE_M=')+16;_,n=json.JSONDecoder().raw_decode(s[i:]);bounds=[]
for p in D['parts']:
 vs=p['vertices'];lo=[min(v[a]for v in vs)for a in range(3)];hi=[max(v[a]for v in vs)for a in range(3)];bounds.append(dict(name=p['name'],group=p['group'],vertices=[[x,y,z]for x in [lo[0],hi[0]]for y in [lo[1],hi[1]]for z in [lo[2],hi[2]]]))
s=s[:i]+json.dumps(bounds,separators=(',',':'))+s[i+n:]
s=re.sub(r'<title>.*?</title>','<title>T9-F1 printable base fit check</title>',s)
a=s.index('<header>');b=s.index('</header>',a)+9
s=s[:a]+'''<header><h1>Printable metal-base fit copy</h1><p>77.5 ×162.5 ×64.67mm · 200mm bed · Exact finished metal geometry · Unpowered,without the real spring</p><p><a href="print/FIT_01_base.stl">Base STL</a> · <a href="T9-metal-fit-print.zip">Print ZIP</a> · <a href="README.md">Instructions</a> · <label><input id="optional_mounts" type="checkbox">Show optional attachment plates</label></p></header>'''+s[b:]
s=s.replace('id="adapter" type="checkbox" checked','id="adapter" type="checkbox"')
s=s.replace('</style>','header{height:auto!important}.layout{display:block;height:75vh}canvas{height:75vh!important;width:100%!important}aside,[id^="tag"]{display:none!important}</style>')
s=s.replace('</script>','document.getElementById("optional_mounts").oninput=e=>{el("adapter").checked=e.target.checked;request()};</script>')
# Hidden historical download links are irrelevant;remove rather than publish broken links.
a=s.index('<aside>');b=s.index('</aside>',a);s=s[:a]+re.sub(r'<a\b[^>]*>.*?</a>','',s[a:b],flags=re.S)+s[b:]
(R/'preview.html').write_text(s);print('Base-only fit preview generated')
