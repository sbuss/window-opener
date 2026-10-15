"""Synchronized P3/Q review, using the existing tested linkage viewer."""
from pathlib import Path
import ast,json,re,itertools,math
import numpy as np
R=Path(__file__).resolve().parent;PR=R.parents[1]
a=json.loads((R/'reference/q12_model_data.json').read_text());b=json.loads((R/'output/model_data.json').read_text())
template=(PR/'revisions/rev-f-direct/viewer_template.html').read_text()
tree=ast.parse((PR/'revisions/rev-p-value/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='viewer'],type_ignores=[]),'<inherited viewer>','exec'))
def page(d,isnew,compact):
 t=viewer(d,isnew,compact)
 t=t.replace("P.revision.startsWith('P')","(P.revision.startsWith('P')||P.revision.startsWith('Q'))")
 # Stable component IDs retain the old station number; map them to the current datum.
 t=t.replace("let z=+m.name.split('_').pop(),i=P.hinge_stations_z_mm.indexOf(z),off=", "let id=+m.name.split('_').pop(),i=id===-166?0:1,z=P.hinge_stations_z_mm[i],off=")
 # Q13 centre coordinates represent plate holes. Correct spring mesh mapping.
 if d['parameters'].get('spring_anchor_datum'):
  seat=6.04 if d["parameters"].get("spring_lug_thickness_mm",1)>1.5 else 2.25+math.sqrt(3.8**2-.5**2)
  t=t.replace("h=8.0625,shift=", f"h={seat+4.4:.9f},shift=")
 # One switch hides cosmetic/structural skins for a deliberately labeled virtual cutaway.
 t=t.replace("m.name.startsWith('Enclosure_')||m.name==='Custom_fixed_backbone'","m.name.startsWith('Enclosure_')||m.name==='Custom_fixed_backbone'||m.name==='Machined_cover'||m.name.startsWith('Q_cover_M4_')")
 t=t.replace("P.revision.startsWith('O')||P.revision.startsWith('P')","P.revision.startsWith('O')||P.revision.startsWith('P')||P.revision.startsWith('Q')")
 t=t.replace("function visible(m){", "function visible(m){if(m.name==='Q_body_cutaway')return el('cover')&&!el('cover').checked;if(m.name==='Machined_body'&&el('cover')&&!el('cover').checked)return false;")
 t=t.replace('function visible(m){',"let housingOnly=false;function visible(m){if(housingOnly&&!['Machined_body','Q_body_cutaway'].includes(m.name))return false;")
 t=t.replace("if(m.kind==='controls'){", "if(m.kind==='controls'){housingOnly=!!m.detail;")
 t=t.replace('Rev P springs follow','Springs follow')
 t=t.replace('Transom · Simple spring mount','Transom · '+('Rev Q13 machined housing' if isnew else 'Rev P3 flat-panel housing'))
 if isnew:
  t=t.replace('Custom-cut carriage.','Machined structural housing.')
  t=t.replace('Rev P3 · Supplier audit / fabrication hold','Rev Q13 · Machining study / not released')
  start='Motor boss and D-flat now match the manufacturer drawing.'
  end='Clamp fit and physical testing remain required.'
  st=t.find(start);en=t.find(end,st)
  if st>=0 and en>=0:t=t[:st]+'Springs hook directly through2mm contoured seats at both clamp saddles and the floor. R3.4 bore profiles follow the hook bend with clearance;R0.2 rim blends remove sharp edges. Same stainless AUS spring;no new parts. Physical fit and hot commissioning remain required.'+t[en+len(end):]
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
oldpage=page(a,True,True).replace('Rev Q13','Rev Q12')
start=oldpage.index('Springs hook directly')
end=oldpage.index('Physical fit and hot commissioning remain required.',start)+len('Physical fit and hot commissioning remain required.')
oldpage=oldpage[:start]+'Preserved Q12:1mm straight-bore lips with R0.2 rims. Q13 doubles the bearing depth and contours the bore;all four mounts remain integral and hardware-free. Physical fit and hot commissioning remain required.'+oldpage[end:]
oldpage=oldpage.replace('../cad/transom_machined_rev_q.FCStd','../reference/q12.FCStd').replace('New FreeCAD model','Preserved Q12 FreeCAD model')
oldpage=oldpage.replace('<a href="../cad/transom_machined_rev_q.step">STEP</a>','').replace('<a href="../machining/manifest.json">Machined parts</a>','').replace('<a href="verification.json">Checks</a>','')
(R/'output/old_compare.html').write_text(oldpage);(R/'output/new_compare.html').write_text(page(b,True,True));(R/'output/motion_review.html').write_text(page(b,True,False))
t=(PR/'revisions/rev-p-value/output/comparison.html').read_text()
t=t.replace('Rev O vs Rev P','Rev Q12 vs Rev Q13').replace('Rev O → Rev P · value-engineered mechanism','Thicker contoured spring seats ·same parts')
t=t.replace('Rev O / preserved torsion-spring mechanism','Rev Q12 /1mm straight-bore lips').replace('Rev P / extension springs + shorter pivots','Rev Q13 /2mm contoured seats')
t=t.replace('Preserved Rev O enclosure','Preserved Rev Q12 enclosure').replace('New custom-cut model','Machined Rev Q13 model')
t=t.replace('Cover / roof on','Cover on / OFF = section')
st=t.index('<footer>');en=t.index('<script>',st)
t=t[:st]+'''<footer><p>Q13 thickens all four bearing lips from1to2mm and adds shallow R3.4 bore profiles with R0.2 rim blends. Same stock stainless springs,no new hardware. Require actual hook opening≥2.30mm. Contact-profile conformity is geometric,not a measured wear or fatigue result.</p><p><a href="lower_clip_detail.html">Mount detail</a> · <a href="motion_review.html">Full Q13 model</a> · <a href="../Q13_INTERFACE_CONTROL.md">Fit specification</a> · <a href="parts_list.html">Parts list</a> · <a href="../cad/transom_machined_rev_q.FCStd">FreeCAD</a> · <a href="../cad/transom_machined_rev_q.step">STEP</a> · <a href="../machining/rev-q-machining-review.zip">Review ZIP</a> · <a href="verification.json">Checks</a></p><p>Independent pivots require alignment with the rear seat adjustment and selected shim. Site dimensions and physical grip remain unqualified; this is a comparison prototype.</p></footer>''' +t[en:]
t=t.replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
t=t.replace('id="site" type="checkbox"','id="site" type="checkbox" checked')
t=t.replace('<footer>', '<label style="display:block;margin:0 28px 12px;font:14px system-ui"><input id="detail" type="checkbox"> Housing only — inspect pivot supports</label><footer>',1)
t=t.replace("cover:document.getElementById('cover').checked", "cover:document.getElementById('cover').checked,detail:document.getElementById('detail').checked")
t=t.replace("['crank','release','site','cover'].forEach", "['crank','release','site','cover','detail'].forEach")
t=t.replace('</script></html>',"frames.forEach(f=>f.addEventListener('load',control));control();</script></html>")
(R/'output/comparison.html').write_text(t)
print('Built Q12/Q13 spring-seat comparison')

# Close-up camera on real assembly geometry;no exploded parts or invented supports.
detail=page(b,True,False)
st=detail.index('const COMPARE_M=');end=detail.index('const D=',st)
frame=[dict(name='Mount_detail_frame',group='housing',vertices=list(itertools.product([-45,45],[-80,30],[-178,5])))]
detail=detail[:st]+'const COMPARE_M='+json.dumps(frame,separators=(',',':'))+';'+detail[end:]
detail=detail.replace('Machined structural housing.','Q13 · Thicker contoured spring seats')
detail=detail.replace('let ay=1.05,ax=.52','let ay=2.12,ax=-.30')
detail=detail.replace('header{','[id^="tag"]{display:none!important}header{',1)
detail=detail.replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
(R/'output/lower_clip_detail.html').write_text(detail)

# Virtual section:actual machined seat profile and cropped spring hook geometry.
seatdata=json.loads((R/'output/seat_detail_data.json').read_text())
seatpage=page(seatdata,True,False)
st=seatpage.index('const COMPARE_M=');en=seatpage.index('const D=',st)
seatpage=seatpage[:st]+'const COMPARE_M='+json.dumps(seatdata['parts'],separators=(',',':'))+';'+seatpage[en:]
seatpage=seatpage.replace('Machined structural housing.','Q13 · Spring bearing seat virtual half-section')
seatpage=seatpage.replace('let ay=1.05,ax=.52','let ay=-1.60,ax=.16')
seatpage=re.sub(r'function body\(p,s\)\{[^}]*\}','function body(p,s){return p}',seatpage,count=1)
seatpage=seatpage.replace('header{','[id^="tag"]{display:none!important}header{',1)
seatpage=seatpage.replace('Springs hook directly through2mm contoured seats at both clamp saddles and the floor.','One of four identical seats,virtually sectioned:2.00mm thickness,minimum bore4.50mm,R3.4 profile,R0.2 rims. The other half of the metal is hidden to expose the contact surface.')
seatpage=re.sub(r'<header>.*?</header>','<header><h1>Q13 · Rounded spring bearing seat</h1><p class="muted">CAD virtual half-section · Drag to rotate / scroll to zoom · One of four identical seats</p></header>',seatpage,count=1,flags=re.S)
st=seatpage.index('</div>',seatpage.index('<div class="buttons">'))+len('</div>');en=seatpage.index('<label>Inspect',st)
seatpage=seatpage[:st]+'<div hidden>'+seatpage[st:en]+'</div><p><b>2.00mm bearing depth</b><br>Minimum boreØ4.50mm<br>R3.4 curved bore profile<br>R0.2 rounded rims<br>3mm supporting root</p><p class="muted">Half the metal is hidden to expose the seat. Same stock spring;no added hardware. Hook opening must be at least2.30mm. Contact wear and fatigue require physical inspection.</p><p><a href="comparison.html">Compare complete assemblies</a></p>'+seatpage[en:]
seatpage=seatpage.replace('<label>Inspect','<label><input type="checkbox" id="showhook" checked> Show spring hook</label><label>Inspect',1)
seatpage=seatpage.replace('function visible(m){',"function visible(m){if(m.group==='spring'&&!el('showhook').checked)return false;",1)
seatpage=seatpage.replace("el('part').append","el('showhook').oninput=request;el('part').append",1)
(R/'output/spring_seat_detail.html').write_text(seatpage)
# Make this small change directly inspectable from the main comparison.
p=R/'output/comparison.html';p.write_text(p.read_text().replace('<a href="lower_clip_detail.html">Mount detail</a>','<a href="spring_seat_detail.html">Spring seat half-section</a> · <a href="lower_clip_detail.html">Mount detail</a>'))
