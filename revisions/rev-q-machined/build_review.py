"""Synchronized P3/Q review, using the existing tested linkage viewer."""
from pathlib import Path
import ast,json,re,itertools
import numpy as np
R=Path(__file__).resolve().parent;PR=R.parents[1]
a=json.loads((R/'reference/q10_model_data.json').read_text());b=json.loads((R/'output/model_data.json').read_text())
template=(PR/'revisions/rev-f-direct/viewer_template.html').read_text()
tree=ast.parse((PR/'revisions/rev-p-value/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='viewer'],type_ignores=[]),'<inherited viewer>','exec'))
def page(d,isnew,compact):
 t=viewer(d,isnew,compact)
 t=t.replace("P.revision.startsWith('P')","(P.revision.startsWith('P')||P.revision.startsWith('Q'))")
 # Stable component IDs retain the old station number; map them to the current datum.
 t=t.replace("let z=+m.name.split('_').pop(),i=P.hinge_stations_z_mm.indexOf(z),off=", "let id=+m.name.split('_').pop(),i=id===-166?0:1,z=P.hinge_stations_z_mm[i],off=")
 # One switch hides cosmetic/structural skins for a deliberately labeled virtual cutaway.
 t=t.replace("m.name.startsWith('Enclosure_')||m.name==='Custom_fixed_backbone'","m.name.startsWith('Enclosure_')||m.name==='Custom_fixed_backbone'||m.name==='Machined_cover'||m.name.startsWith('Q_cover_M4_')")
 t=t.replace("P.revision.startsWith('O')||P.revision.startsWith('P')","P.revision.startsWith('O')||P.revision.startsWith('P')||P.revision.startsWith('Q')")
 t=t.replace("function visible(m){", "function visible(m){if(m.name==='Q_body_cutaway')return el('cover')&&!el('cover').checked;if(m.name==='Machined_body'&&el('cover')&&!el('cover').checked)return false;")
 t=t.replace('function visible(m){',"let housingOnly=false;function visible(m){if(housingOnly&&!['Machined_body','Q_body_cutaway'].includes(m.name))return false;")
 t=t.replace("if(m.kind==='controls'){", "if(m.kind==='controls'){housingOnly=!!m.detail;")
 t=t.replace('Rev P springs follow','Springs follow')
 t=t.replace('Transom · Simple spring mount','Transom · '+('Rev Q11 machined housing' if isnew else 'Rev P3 flat-panel housing'))
 if isnew:
  t=t.replace('Custom-cut carriage.','Machined structural housing.')
  t=t.replace('Rev P3 · Supplier audit / fabrication hold','Rev Q11 · Machining study / not released')
  start='Motor boss and D-flat now match the manufacturer drawing.'
  end='Clamp fit and physical testing remain required.'
  st=t.find(start);en=t.find(end,st)
  if st>=0 and en>=0:t=t[:st]+'Each spring end is now captured between two short ears. Fixed ears are integral with the front clamp saddle and rear pipe-clamp foot;moving ears grow directly from the floor. Long anchor studs,spacers and projecting spring tabs are removed. The remaining webs carry pivot and stop loads. Spring leverage has changed and requires calibration. Physical fit and hot commissioning remain required.'+t[en+len(end):]
  t=t.replace('transom_value_rev_p','transom_machined_rev_q')
 else:
  t=t.replace('Rev O · Preserved enclosure','Rev P3 · Preserved flat-panel baseline').replace('Preserved stock-parts carriage.','Preserved flat-panel housing.').replace('Original Rev O model, preserved unchanged.','Audited Rev P3 model, preserved unchanged.')
  t=t.replace('../cad/transom_value_rev_p.FCStd','http://127.0.0.1:8774/cad/transom_value_rev_p.FCStd').replace('../cad/transom_value_rev_p.step','http://127.0.0.1:8774/cad/transom_value_rev_p.step')
 t=t.replace('<a href="cut_layout.png">Cut layout</a>','<a href="../machining/manifest.json">Machined parts</a>')
 t=t.replace('Cover / roof on','Cover on / OFF = section')
 if isnew:t=t.replace('Proposed housing clamps','Direct pivot drops + clamps')
 if isnew and not compact:
  t=t.replace('id="release" type="range" min="0"','id="release" type="range" min="-2"')
  t=t.replace('Roller release <b','Contact / release <b')
 return t
oldpage=page(a,True,True).replace('Rev Q11','Rev Q10')
start=oldpage.index('Each spring end')
end=oldpage.index('Physical fit and hot commissioning remain required.',start)+len('Physical fit and hot commissioning remain required.')
oldpage=oldpage[:start]+'Preserved Q10:simpler jaws and webs,but springs remain on offset M4pins and spacers. Q11 removes these cantilever assemblies and supports every spring pin on both sides,directly at the clamp or floor. Physical fit and hot commissioning remain required.'+oldpage[end:]
oldpage=oldpage.replace('../cad/transom_machined_rev_q.FCStd','../reference/q10.FCStd').replace('New FreeCAD model','Preserved Q10 FreeCAD model')
oldpage=oldpage.replace('<a href="../cad/transom_machined_rev_q.step">STEP</a>','').replace('<a href="../machining/manifest.json">Machined parts</a>','').replace('<a href="verification.json">Checks</a>','')
(R/'output/old_compare.html').write_text(oldpage);(R/'output/new_compare.html').write_text(page(b,True,True));(R/'output/motion_review.html').write_text(page(b,True,False))
t=(PR/'revisions/rev-p-value/output/comparison.html').read_text()
t=t.replace('Rev O vs Rev P','Rev Q10 vs Rev Q11').replace('Rev O → Rev P · value-engineered mechanism','Direct spring saddles · offset spring tabs removed')
t=t.replace('Rev O / preserved torsion-spring mechanism','Rev Q10 / offset spring pins + tabs').replace('Rev P / extension springs + shorter pivots','Rev Q11 / direct saddle forks + floor forks')
t=t.replace('Preserved Rev O enclosure','Preserved Rev Q10 enclosure').replace('New custom-cut model','Machined Rev Q11 model')
t=t.replace('Cover / roof on','Cover on / OFF = section')
st=t.index('<footer>');en=t.index('<script>',st)
t=t[:st]+'''<footer><p>Q11 removes the spring tabs and long spacer/stud assemblies. Each fixed spring pin is held between short ears directly on its clamp saddle;each moving pin is held by floor cheeks. The webs retain the pivot and stop only. Spring leverage/preload is recalculated.</p><p><a href="lower_clip_detail.html">Mount detail</a> · <a href="motion_review.html">Full Q11 model</a> · <a href="../Q11_INTERFACE_CONTROL.md">Fit specification</a> · <a href="parts_list.html">Parts list</a> · <a href="../cad/transom_machined_rev_q.FCStd">FreeCAD</a> · <a href="../cad/transom_machined_rev_q.step">STEP</a> · <a href="../machining/rev-q-machining-review.zip">Review ZIP</a> · <a href="verification.json">Checks</a></p><p>Independent pivots require alignment with the rear seat adjustment and selected shim. Site dimensions and physical grip remain unqualified; this is a comparison prototype.</p></footer>''' +t[en:]
t=t.replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
t=t.replace('id="site" type="checkbox"','id="site" type="checkbox" checked')
t=t.replace('<footer>', '<label style="display:block;margin:0 28px 12px;font:14px system-ui"><input id="detail" type="checkbox"> Housing only — inspect pivot supports</label><footer>',1)
t=t.replace("cover:document.getElementById('cover').checked", "cover:document.getElementById('cover').checked,detail:document.getElementById('detail').checked")
t=t.replace("['crank','release','site','cover'].forEach", "['crank','release','site','cover','detail'].forEach")
t=t.replace('</script></html>',"frames.forEach(f=>f.addEventListener('load',control));control();</script></html>")
(R/'output/comparison.html').write_text(t)
print('Built Q10/Q11 direct pivot-drop comparison')

# Close-up camera on real assembly geometry;no exploded parts or invented supports.
detail=page(b,True,False)
st=detail.index('const COMPARE_M=');end=detail.index('const D=',st)
frame=[dict(name='Mount_detail_frame',group='housing',vertices=list(itertools.product([-45,45],[-80,30],[-178,5])))]
detail=detail[:st]+'const COMPARE_M='+json.dumps(frame,separators=(',',':'))+';'+detail[end:]
detail=detail.replace('Machined structural housing.','Q11 · Direct spring saddle forks')
detail=detail.replace('let ay=1.05,ax=.52','let ay=2.12,ax=-.30')
detail=detail.replace('header{','[id^="tag"]{display:none!important}header{',1)
detail=detail.replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
(R/'output/lower_clip_detail.html').write_text(detail)
