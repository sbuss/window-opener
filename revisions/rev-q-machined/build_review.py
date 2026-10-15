"""Synchronized P3/Q review, using the existing tested linkage viewer."""
from pathlib import Path
import ast,json,re,itertools
import numpy as np
R=Path(__file__).resolve().parent;PR=R.parents[1]
a=json.loads((R/'reference/q7_model_data.json').read_text());b=json.loads((R/'output/model_data.json').read_text())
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
 t=t.replace('Transom · Simple spring mount','Transom · '+('Rev Q8 machined housing' if isnew else 'Rev P3 flat-panel housing'))
 if isnew:
  t=t.replace('Custom-cut carriage.','Machined structural housing.')
  t=t.replace('Rev P3 · Supplier audit / fabrication hold','Rev Q8 · Machining study / not released')
  start='Motor boss and D-flat now match the manufacturer drawing.'
  end='Clamp fit and physical testing remain required.'
  st=t.find(start);en=t.find(end,st)
  if st>=0 and en>=0:t=t[:st]+'Two sealed flanged bearings seat directly in the enclosure behind the wheel. No outer bearing post; the shaft is cantilevered. Short 10 mm shoulder screws thread into the fixed bridge, removing long pivot spacers and nuts. A plugged nose port gives straight machining access. A short upper jaw enters the bottom gap of the vertical gear-tube C-yoke; a small pressure plate grips only its lower leg; one stock pipe clamp supports the rear. Strip width is 30 mm, confirmed by the user; the local gap and thickness remain provisional. Q8 retains the axle, bearing float, fastener stacks and separate motor/sensor entries; see the interface specification and heat audit.'+t[en+len(end):]
  t=t.replace('transom_value_rev_p','transom_machined_rev_q')
 else:
  t=t.replace('Rev O · Preserved enclosure','Rev P3 · Preserved flat-panel baseline').replace('Preserved stock-parts carriage.','Preserved flat-panel housing.').replace('Original Rev O model, preserved unchanged.','Audited Rev P3 model, preserved unchanged.')
  t=t.replace('../cad/transom_value_rev_p.FCStd','http://127.0.0.1:8774/cad/transom_value_rev_p.FCStd').replace('../cad/transom_value_rev_p.step','http://127.0.0.1:8774/cad/transom_value_rev_p.step')
 t=t.replace('<a href="cut_layout.png">Cut layout</a>','<a href="../machining/manifest.json">Machined parts</a>')
 t=t.replace('Cover / roof on','Cover on / OFF = section')
 if isnew:t=t.replace('Proposed housing clamps','Lower-leg clip + rear clamp')
 if isnew and not compact:
  t=t.replace('id="release" type="range" min="0"','id="release" type="range" min="-2"')
  t=t.replace('Roller release <b','Contact / release <b')
 return t
oldpage=page(a,True,True).replace('Rev Q8','Rev Q7')
start=oldpage.index('Two sealed flanged bearings')
end=oldpage.index('heat audit.',start)+len('heat audit.')
oldpage=oldpage[:start]+'Preserved Q7: horizontal flange interpretation and full-wrap front keeper with two spacers. This mounting interpretation was corrected in Q8. The motor enclosure, axle and bearings are retained in the revised design.'+oldpage[end:]
oldpage=oldpage.replace('../cad/transom_machined_rev_q.FCStd','../reference/q7.FCStd').replace('New FreeCAD model','Preserved Q7 FreeCAD model')
oldpage=oldpage.replace('<a href="../cad/transom_machined_rev_q.step">STEP</a>','').replace('<a href="../machining/manifest.json">Machined parts</a>','').replace('<a href="verification.json">Checks</a>','')
(R/'output/old_compare.html').write_text(oldpage);(R/'output/new_compare.html').write_text(page(b,True,True));(R/'output/motion_review.html').write_text(page(b,True,False))
t=(PR/'revisions/rev-p-value/output/comparison.html').read_text()
t=t.replace('Rev O vs Rev P','Rev Q7 vs Rev Q8').replace('Rev O → Rev P · value-engineered mechanism','Vertical gear-tube yoke · lower-gap clip')
t=t.replace('Rev O / preserved torsion-spring mechanism','Rev Q7 / prior horizontal yoke').replace('Rev P / extension springs + shorter pivots','Rev Q8 / vertical yoke + lower clip')
t=t.replace('Preserved Rev O enclosure','Preserved Rev Q7 enclosure').replace('New custom-cut model','Machined Rev Q8 model')
t=t.replace('Cover / roof on','Cover on / OFF = section')
st=t.index('<footer>');en=t.index('<script>',st)
t=t[:st]+'''<footer><p>Q8 corrects the gear-tube C-yoke to vertical. Its 30 mm strip width is user-confirmed. A short upper jaw enters the bottom gap; the 56 × 22 mm pressure plate grips only the lower leg. The full-wrap keeper and two spacers are removed. One rear stock pipe clamp remains. The attachment follows the original housing swivel; existing housing bolts stay untouched.</p><p><a href="lower_clip_detail.html">Close-up of lower clip</a> · <a href="motion_review.html">Full Q8 model</a> · <a href="../Q8_INTERFACE_CONTROL.md">Fit specification</a> · <a href="parts_list.html">Parts list</a> · <a href="../cad/transom_machined_rev_q.FCStd">FreeCAD</a> · <a href="../cad/transom_machined_rev_q.step">STEP</a> · <a href="../machining/rev-q-machining-review.zip">Review ZIP</a> · <a href="verification.json">Checks</a></p><p>The local gap, strip thickness and absolute stations still use photo estimates. Nominal checks do not release fabrication or hot operation.</p></footer>''' +t[en:]
t=t.replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
t=t.replace('id="site" type="checkbox"','id="site" type="checkbox" checked')
t=t.replace('<footer>', '<label style="display:block;margin:0 28px 12px;font:14px system-ui"><input id="detail" type="checkbox"> Housing only — inspect pivot supports</label><footer>',1)
t=t.replace("cover:document.getElementById('cover').checked", "cover:document.getElementById('cover').checked,detail:document.getElementById('detail').checked")
t=t.replace("['crank','release','site','cover'].forEach", "['crank','release','site','cover','detail'].forEach")
t=t.replace('</script></html>',"frames.forEach(f=>f.addEventListener('load',control));control();</script></html>")
(R/'output/comparison.html').write_text(t)
print('Built Q7/Q8 compact drivetrain comparison')

# Close-up camera on real assembly geometry;no exploded parts or invented supports.
detail=page(b,True,False)
st=detail.index('const COMPARE_M=');end=detail.index('const D=',st)
frame=[dict(name='Mount_detail_frame',group='housing',vertices=list(itertools.product([-43,43],[-46,42],[-63,6])))]
detail=detail[:st]+'const COMPARE_M='+json.dumps(frame,separators=(',',':'))+';'+detail[end:]
detail=detail.replace('Machined structural housing.','Q8 · Lower-leg clamp detail')
detail=detail.replace('let ay=1.05,ax=.52','let ay=2.12,ax=-.30')
detail=detail.replace('header{','[id^="tag"]{display:none!important}header{',1)
detail=detail.replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
(R/'output/lower_clip_detail.html').write_text(detail)
