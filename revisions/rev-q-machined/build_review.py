"""Synchronized P3/Q review, using the existing tested linkage viewer."""
from pathlib import Path
import ast,json,re,itertools,math
import numpy as np
R=Path(__file__).resolve().parent;PR=R.parents[1]
a=json.loads((R/'reference/q14_model_data.json').read_text());b=json.loads((R/'output/model_data.json').read_text())
template=(PR/'revisions/rev-f-direct/viewer_template.html').read_text()
tree=ast.parse((PR/'revisions/rev-p-value/build_review.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='viewer'],type_ignores=[]),'<inherited viewer>','exec'))
def page(d,isnew,compact):
 t=viewer(d,isnew,compact)
 t=t.replace("P.revision.startsWith('P')","(P.revision.startsWith('P')||P.revision.startsWith('Q'))")
 # Stable component IDs retain the old station number; map them to the current datum.
 t=t.replace("let z=+m.name.split('_').pop(),i=P.hinge_stations_z_mm.indexOf(z),off=", "let id=+m.name.split('_').pop(),i=id===-166?0:1,z=P.hinge_stations_z_mm[i],off=")
 # Q15 centre coordinates represent plate holes. Correct spring mesh mapping.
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
 t=t.replace('Transom · Simple spring mount','Transom · '+('Rev Q15 machined housing' if isnew else 'Rev P3 flat-panel housing'))
 if isnew:
  t=t.replace('Custom-cut carriage.','Machined structural housing.')
  t=t.replace('Rev P3 · Supplier audit / fabrication hold','Rev Q15 · Machining study / not released')
  start='Motor boss and D-flat now match the manufacturer drawing.'
  end='Clamp fit and physical testing remain required.'
  st=t.find(start);en=t.find(end,st)
  if st>=0 and en>=0:t=t[:st]+'Springs retain their2mm contoured seats. Q15 closes the obsolete cover channel and simplifies root transitions to circularR6 rear/R3 front fillets. No new parts. Physical fit and hot commissioning remain required.'+t[en+len(end):]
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
oldpage=page(a,True,True).replace('Rev Q15','Rev Q14')
start=oldpage.index('Springs retain')
end=oldpage.index('Physical fit and hot commissioning remain required.',start)+len('Physical fit and hot commissioning remain required.')
oldpage=oldpage[:start]+'Preserved Q14:reinforced roots with the inherited long cover channel. Q15 closes the middle of that channel;local pivot and spring openings remain. Physical fit and hot commissioning remain required.'+oldpage[end:]
oldpage=oldpage.replace('../cad/transom_machined_rev_q.FCStd','../reference/q14.FCStd').replace('New FreeCAD model','Preserved Q14 FreeCAD model')
oldpage=oldpage.replace('<a href="../cad/transom_machined_rev_q.step">STEP</a>','').replace('<a href="../machining/manifest.json">Machined parts</a>','').replace('<a href="verification.json">Checks</a>','')
(R/'output/old_compare.html').write_text(oldpage);(R/'output/new_compare.html').write_text(page(b,True,True));(R/'output/motion_review.html').write_text(page(b,True,False))
t=(PR/'revisions/rev-p-value/output/comparison.html').read_text()
t=t.replace('Rev O vs Rev P','Rev Q14 vs Rev Q15').replace('Rev O → Rev P · value-engineered mechanism','Cover channel closed ·same mechanism')
t=t.replace('Rev O / preserved torsion-spring mechanism','Rev Q14 /long cover channel').replace('Rev P / extension springs + shorter pivots','Rev Q15 /closed cover channel')
t=t.replace('Preserved Rev O enclosure','Preserved Rev Q14 enclosure').replace('New custom-cut model','Machined Rev Q15 model')
t=t.replace('Cover / roof on','Cover on / OFF = section')
st=t.index('<footer>');en=t.index('<script>',st)
t=t[:st]+'''<footer><p>Q15 closes the obsolete cover channel and replaces elliptical root transitions with circularR6 rear/R3 front fillets. Reinforced webs and all purchased parts remain. The load-path and SendCutSend audits distinguish digital checks from physical and supplier acceptance.</p><p><a href="lower_clip_detail.html">Mount detail</a> · <a href="motion_review.html">Full Q15 model</a> · <a href="../Q15_INTERFACE_CONTROL.md">Fit specification</a> · <a href="../LOAD_PATH_AUDIT.md">Load paths</a> · <a href="../SENDCUTSEND_FEASIBILITY.md">SendCutSend review</a> · <a href="parts_list.html">Parts list</a> · <a href="../cad/transom_machined_rev_q.FCStd">FreeCAD</a> · <a href="../cad/transom_machined_rev_q.step">STEP</a> · <a href="../machining/rev-q-machining-review.zip">Review ZIP</a> · <a href="verification.json">Checks</a></p><p>Independent pivots require alignment with the rear seat adjustment and selected shim. Site dimensions and physical grip remain unqualified; this is a comparison prototype.</p></footer>''' +t[en:]
# Start with the covers on so the corrected channel is immediately visible.
t=t.replace('id="site" type="checkbox"','id="site" type="checkbox" checked')
t=t.replace('<footer>', '<label style="display:block;margin:0 28px 12px;font:14px system-ui"><input id="detail" type="checkbox"> Housing only — inspect pivot supports</label><footer>',1)
t=t.replace("cover:document.getElementById('cover').checked", "cover:document.getElementById('cover').checked,detail:document.getElementById('detail').checked")
t=t.replace("['crank','release','site','cover'].forEach", "['crank','release','site','cover','detail'].forEach")
t=t.replace('</script></html>',"frames.forEach(f=>f.addEventListener('load',control));control();</script></html>")
(R/'output/comparison.html').write_text(t)
print('Built Q14/Q15 cover and circular-root comparison')

# Close-up camera on real assembly geometry;no exploded parts or invented supports.
detail=page(b,True,False)
st=detail.index('const COMPARE_M=');end=detail.index('const D=',st)
frame=[dict(name='Mount_detail_frame',group='housing',vertices=list(itertools.product([-45,45],[-80,30],[-178,5])))]
detail=detail[:st]+'const COMPARE_M='+json.dumps(frame,separators=(',',':'))+';'+detail[end:]
detail=detail.replace('Machined structural housing.','Q15 · Reinforced clamp junctions')
detail=detail.replace('let ay=1.05,ax=.52','let ay=2.12,ax=-.30')
detail=detail.replace('header{','[id^="tag"]{display:none!important}header{',1)
detail=detail.replace('id="cover" type="checkbox" checked','id="cover" type="checkbox"')
(R/'output/lower_clip_detail.html').write_text(detail)

# Virtual section:actual machined seat profile and cropped spring hook geometry.
seatdata=json.loads((R/'output/seat_detail_data.json').read_text())
seatpage=page(seatdata,True,False)
st=seatpage.index('const COMPARE_M=');en=seatpage.index('const D=',st)
seatpage=seatpage[:st]+'const COMPARE_M='+json.dumps(seatdata['parts'],separators=(',',':'))+';'+seatpage[en:]
seatpage=seatpage.replace('Machined structural housing.','Q15 · Spring bearing seat virtual half-section')
seatpage=seatpage.replace('let ay=1.05,ax=.52','let ay=-1.60,ax=.16')
seatpage=re.sub(r'function body\(p,s\)\{[^}]*\}','function body(p,s){return p}',seatpage,count=1)
seatpage=seatpage.replace('header{','[id^="tag"]{display:none!important}header{',1)
seatpage=seatpage.replace('Springs hook directly through unchanged2mm contoured seats.','One of four identical seats,virtually sectioned:2.00mm thickness,minimum bore4.50mm,R3.4 profile,R0.2 rims. The other half of the metal is hidden to expose the contact surface.')
seatpage=re.sub(r'<header>.*?</header>','<header><h1>Q15 · Rounded spring bearing seat</h1><p class="muted">CAD virtual half-section · Drag to rotate / scroll to zoom · One of four identical seats</p></header>',seatpage,count=1,flags=re.S)
st=seatpage.index('</div>',seatpage.index('<div class="buttons">'))+len('</div>');en=seatpage.index('<label>Inspect',st)
seatpage=seatpage[:st]+'<div hidden>'+seatpage[st:en]+'</div><p><b>2.00mm bearing depth</b><br>Minimum boreØ4.50mm<br>R3.4 curved bore profile<br>R0.2 rounded rims<br>3mm supporting root</p><p class="muted">Half the metal is hidden to expose the seat. Same stock spring;no added hardware. Hook opening must be at least2.30mm. Contact wear and fatigue require physical inspection.</p><p><a href="comparison.html">Compare complete assemblies</a></p>'+seatpage[en:]
seatpage=seatpage.replace('<label>Inspect','<label><input type="checkbox" id="showhook" checked> Show spring hook</label><label>Inspect',1)
seatpage=seatpage.replace('function visible(m){',"function visible(m){if(m.group==='spring'&&!el('showhook').checked)return false;",1)
seatpage=seatpage.replace("el('part').append","el('showhook').oninput=request;el('part').append",1)
(R/'output/spring_seat_detail.html').write_text(seatpage)
# Make this small change directly inspectable from the main comparison.
p=R/'output/comparison.html';p.write_text(p.read_text().replace('<a href="lower_clip_detail.html">Mount detail</a>','<a href="spring_seat_detail.html">Spring seat half-section</a> · <a href="lower_clip_detail.html">Mount detail</a>'))

# Shared-scale close-up of the actual rear bracket before and after reinforcement.
for key,filename in [('q14','old_root_compare.html'),('q15','new_root_compare.html')]:
 d=json.loads((R/'output'/f'{key}_root_detail_data.json').read_text())
 rootpage=page(d,True,True)
 st=rootpage.index('const COMPARE_M=');en=rootpage.index('const D=',st)
 frame=[dict(name='Shared_root_frame',group='adapter',spring_moving=False,vertices=list(itertools.product([-8,34],[-64,-25],[-169,-134])))]
 rootpage=rootpage[:st]+'const COMPARE_M='+json.dumps(frame,separators=(',',':'))+';'+rootpage[en:]
 rootpage=re.sub(r'function body\(p,s\)\{[^}]*\}','function body(p,s){return p}',rootpage,count=1)
 rootpage=rootpage.replace('let ay=1.05,ax=.52','let ay=.65,ax=-.35')
 rootpage=rootpage.replace('id="structure" type="checkbox" checked','id="structure" type="checkbox"')
 rootpage=rootpage.replace('header{','[id^="tag"]{display:none!important}header{',1)
 if key=='q14':rootpage=rootpage.replace('Rev Q15','Rev Q14').replace('../cad/transom_machined_rev_q.FCStd','../reference/q14.FCStd')
 (R/'output'/filename).write_text(rootpage)
rootcomp=(R/'output/comparison.html').read_text().replace('old_compare.html','old_root_compare.html').replace('new_compare.html','new_root_compare.html')
rootcomp=rootcomp.replace('Cover channel closed ·same mechanism','Root fillets ·Q14 versus Q15')
rootcomp=rootcomp.replace('Drag either model to rotate both. Scroll to zoom. Views share the same scale. Turn on surroundings to inspect the housing swivel and linkage.','Drag either bracket to rotate both. Scroll to zoom. Same scale. The spring tab and lower web are hidden in this CAD crop.')
rootcomp=rootcomp.replace('id="site" type="checkbox" checked','id="site" type="checkbox"')
rootcomp=rootcomp.replace('Rev Q14 /long cover channel','Rev Q14 /elliptical roots').replace('Rev Q15 /closed cover channel','Rev Q15 /circular fillets')
rootcomp=rootcomp.replace('</style>','label{display:none!important}</style>',1)
(R/'output/root_comparison.html').write_text(rootcomp)
p=R/'output/comparison.html';p.write_text(p.read_text().replace('<a href="spring_seat_detail.html">Spring seat half-section</a>','<a href="root_comparison.html">Junction close-up</a> · <a href="spring_seat_detail.html">Spring seat half-section</a>'))
