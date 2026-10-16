"""Actual exported mesh close-ups; fasteners hidden to expose the cut profiles."""
from pathlib import Path
import json
R=Path(__file__).resolve().parent
for which,source in [('old',R.parent/'rev-s-hybrid'),('new',R)]:
 d=json.loads((source/'output/model_data.json').read_text());d['parts']=[q for q in d['parts'] if q['name']=='Front_capture_plate']
 s=(R/'output/new_compare.html').read_text()
 a=s.index(';const D=')+len(';const D=');_,n=json.JSONDecoder().raw_decode(s[a:]);s=s[:a]+json.dumps(d,separators=(',',':'))+s[a+n:]
 a=s.index('const COMPARE_M=')+len('const COMPARE_M=');b=s.index(';const D=',a);s=s[:a]+json.dumps(d['parts'],separators=(',',':'))+s[b:]
 a=s.index('function body(p,s){');b=s.index('function rot(p)',a);s=s[:a]+'function body(p,s){return p}\n'+s[b:]
 s=s.replace('let ay=1.05,ax=.52,zoom=1','let ay=0,ax=1.22,zoom=1').replace('</style>','[id^="tag"]{display:none!important}</style>')
 (R/'output'/('slot_'+which+'.html')).write_text(s)
(R/'output/slot_detail.html').write_text('''<!doctype html><meta charset="utf-8"><title>S1 spring slot detail</title><style>body{margin:0;background:#f5f4ee;color:#263c43;font:16px system-ui}header,footer{padding:18px 28px}h1{font-size:25px}main{display:grid;grid-template-columns:1fr 1fr}h2{padding:0 28px;font-size:19px}iframe{border:0;width:100%;height:62vh}a{color:#277184}p{line-height:1.5}</style><header><h1>S1 · Spring mounting slot</h1><p>Front clamp jaw shown without fasteners. Actual CAD meshes; drag either view to rotate.</p></header><main><section><h2>S / original round hole Ø5.5mm</h2><iframe src="slot_old.html" title="Original jaw"></iframe></section><section><h2>S1 / 5.5 × 11.5mm slot</h2><iframe src="slot_new.html" title="Slotted jaw"></iframe></section></main><footer><p><b>6mm bolt-center adjustment along the tube.</b> Two stock 10mm OD washers and an M5 thin jam nut lock the bolt to this plate. The lower nut separately sets spring preload. Adjust while supporting and unloading the mechanism.</p><p>The base shelf has a matching 8.5 × 14.5mm clearance slot; the printed lid has a 9.5 × 15.5mm slot.</p><p><a href="comparison.html">Full assembly comparison</a> · <a href="../cad/transom_hybrid_rev_s2.FCStd">FreeCAD</a> · <a href="sendcutsend_rev_s2.zip">Updated SendCutSend files</a> · <a href="asa_print_rev_s2.zip">Updated print files</a></p></footer>''')
