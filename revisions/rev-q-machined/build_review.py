"""Synchronized P3/Q review, using the existing tested linkage viewer."""
from pathlib import Path
import ast,json,re,itertools
import numpy as np
R=Path(__file__).resolve().parent;PR=R.parents[1]
a=json.loads((PR/'revisions/rev-p-value/output/model_data.json').read_text());b=json.loads((R/'output/model_data.json').read_text())
template=(PR/'revisions/rev-f-direct/viewer_template.html').read_text()
tree=ast.parse((PR/'revisions/rev-p-value/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='viewer'],type_ignores=[]),'<inherited viewer>','exec'))
def page(d,isnew,compact):
 t=viewer(d,isnew,compact)
 t=t.replace("P.revision.startsWith('P')","(P.revision.startsWith('P')||P.revision.startsWith('Q'))")
 # One switch hides cosmetic/structural skins for a deliberately labeled virtual cutaway.
 t=t.replace("m.name.startsWith('Enclosure_')||m.name==='Custom_fixed_backbone'","m.name.startsWith('Enclosure_')||m.name==='Custom_fixed_backbone'||m.name==='Machined_cover'||m.name.startsWith('Q_cover_M4_')")
 t=t.replace("P.revision.startsWith('O')||P.revision.startsWith('P')","P.revision.startsWith('O')||P.revision.startsWith('P')||P.revision.startsWith('Q')")
 t=t.replace("function visible(m){", "function visible(m){if(m.name==='Q_body_cutaway')return el('cover')&&!el('cover').checked;if(m.name==='Machined_body'&&el('cover')&&!el('cover').checked)return false;")
 t=t.replace('Rev P springs follow','Springs follow')
 t=t.replace('Transom · Simple spring mount','Transom · '+('Rev Q1 machined housing' if isnew else 'Rev P3 flat-panel housing'))
 if isnew:
  t=t.replace('Custom-cut carriage.','Machined structural housing.')
  t=t.replace('Rev P3 · Supplier audit / fabrication hold','Rev Q1 · Machining study / not released')
  start='Motor boss and D-flat now match the manufacturer drawing.'
  end='Clamp fit and physical testing remain required.'
  st=t.find(start);en=t.find(end,st)
  if st>=0 and en>=0:t=t[:st]+'One machined body carries the motor, bearing pedestals and pivot webs. One fixed bridge reacts those loads into stock pipe clamps. Four screws retain the stepped cover. Cover OFF also sections the near wall for visibility; it is not an assembly-removal animation. The existing clamp selection, pivot retention and protected controls remain unresolved.'+t[en+len(end):]
  t=t.replace('transom_value_rev_p','transom_machined_rev_q')
 else:
  t=t.replace('Rev O · Preserved enclosure','Rev P3 · Preserved flat-panel baseline').replace('Preserved stock-parts carriage.','Preserved flat-panel housing.').replace('Original Rev O model, preserved unchanged.','Audited Rev P3 model, preserved unchanged.')
  t=t.replace('../cad/transom_value_rev_p.FCStd','http://127.0.0.1:8774/cad/transom_value_rev_p.FCStd').replace('../cad/transom_value_rev_p.step','http://127.0.0.1:8774/cad/transom_value_rev_p.step')
 t=t.replace('<a href="cut_layout.png">Cut layout</a>','<a href="../machining/manifest.json">Machined parts</a>')
 t=t.replace('Cover / roof on','Cover on / OFF = section')
 return t
(R/'output/old_compare.html').write_text(page(a,False,True));(R/'output/new_compare.html').write_text(page(b,True,True));(R/'output/motion_review.html').write_text(page(b,True,False))
t=(PR/'revisions/rev-p-value/output/comparison.html').read_text()
t=t.replace('Rev O vs Rev P','Rev P3 vs Rev Q1').replace('Rev O → Rev P · value-engineered mechanism','Flat panels → machined housing')
t=t.replace('Rev O / preserved torsion-spring mechanism','Rev P3 / preserved flat-panel baseline').replace('Rev P / extension springs + shorter pivots','Rev Q1 / integrated machined body')
t=t.replace('Preserved Rev O enclosure','Preserved Rev P3 enclosure').replace('New custom-cut model','Machined Rev Q1 model')
t=t.replace('Cover / roof on','Cover on / OFF = section')
st=t.index('<footer>');en=t.index('<script>',st)
t=t[:st]+'''<footer><p>Same scale and drive geometry. Q1 softens the exposed outside edges (body R2, cover R0.5, bridge R1 mm). Q combines the chassis, supports and side walls into one body, plus a fixed bridge and a four-screw service cover. Cover OFF shows a virtual section of the near wall. Stock clamp, pivot retention, spring calibration and controls remain open; this is a machining comparison, not an order release.</p><p><a href="motion_review.html">Inspect Q1</a> · <a href="../README.md">Design and cost comparison</a> · <a href="../machining/manifest.json">Three machined parts</a> · <a href="../cad/transom_machined_rev_q.FCStd">FreeCAD</a> · <a href="../cad/transom_machined_rev_q.step">Assembly STEP</a> · <a href="parts_list.html">Parts list</a> · <a href="../machining/rev-q-machining-review.zip">Machining review ZIP</a> · <a href="verification.json">Checks</a></p></footer>'''+t[en:]
(R/'output/comparison.html').write_text(t)
print('Built P3/Q interactive comparison')
