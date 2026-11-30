"""Create an offline CAD viewer, engineering preview, drill profiles and PDF guide."""
import json, math, re, html
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
ROOT=Path(__file__).resolve().parents[1]
mesh=json.loads((ROOT/'output/model_mesh.json').read_text())
parts=json.loads((ROOT/'output/parts_data.json').read_text())
profiles=json.loads((ROOT/'drawings/profile_dimensions.json').read_text())

def project(p):
    x,y,z=p; ay=-.67;ax=.32
    u=math.cos(ay)*x+math.sin(ay)*z;d=-math.sin(ay)*x+math.cos(ay)*z
    return [u,math.cos(ax)*y-math.sin(ax)*d,math.sin(ax)*y+math.cos(ax)*d]
shown=[m for m in mesh if m['group'] not in ('guard','limits') and ('EXISTING' not in m['name'] or 'pulley' in m['name'])]
pts=[project(v) for m in shown for v in m['vertices']]
minx,maxx=min(p[0] for p in pts),max(p[0] for p in pts);miny,maxy=min(p[1] for p in pts),max(p[1] for p in pts)
W,H=1500,1100;scale=min(1220/(maxx-minx),830/(maxy-miny));cx=(minx+maxx)/2;cy=(miny+maxy)/2
img=Image.new('RGB',(W,H),'#f4f5f1');d=ImageDraw.Draw(img)
faces=[]
for m in shown:
    vv=[project(v) for v in m['vertices']]
    for f in m['faces']:
        a,b,c=[vv[i] for i in f];u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)]
        n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
        norm=math.sqrt(sum(x*x for x in n)) or 1
        shade=.64+.36*abs((n[0]*-.35+n[1]*.6+n[2]*.72)/norm)
        color=tuple(int(min(255,255*x*shade)) for x in m['color'])
        poly=[(W/2+(q[0]-cx)*scale,560-(q[1]-cy)*scale) for q in (a,b,c)]
        faces.append((sum(q[2] for q in(a,b,c))/3,poly,color))
for _,poly,col in sorted(faces,key=lambda x:x[0]):d.polygon(poly,fill=col)
fontbase='/System/Library/Fonts/Supplemental/Arial.ttf'
f1=ImageFont.truetype(fontbase,42);f2=ImageFont.truetype(fontbase,24);f3=ImageFont.truetype(fontbase,19)
d.text((55,30),'TRANSOM / FRICTION DRIVE',fill='#163940',font=f1)
d.text((56,84),'REV A   •   Measurement-dependent prototype   •   Units: mm',fill='#48636a',font=f2)
for i,(col,label) in enumerate([('#337aaa','New aluminum / printed roller'),('#cc3d26','Replaceable silicone tires'),('#df9436','Spring / coupling / fasteners'),('#7e847d','Existing pulley reference')]):
    xx=55+(i%2)*700;yy=1008+(i//2)*35;d.rectangle((xx,yy+4,xx+20,yy+24),fill=col);d.text((xx+32,yy),label,fill='#264b53',font=f3)
img.save(ROOT/'output/assembly_preview.png')

# Cut files use mm and preserve the source datum. No building mounting locations implied.
for name,p in profiles.items():
    x,y,ww,hh=p['outline'];xmin=x-18;ymin=y-18;sw=ww+36;sh=hh+40
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{sw}mm" height="{sh}mm" viewBox="{xmin} {-y-hh-20} {sw} {sh}">',f'<text x="{x}" y="{-y-hh-13}" font-family="Arial" font-size="4">{name} | qty {p["qty"]} | {p["thickness"]} mm aluminum</text>',f'<g transform="scale(1,-1)" fill="none" stroke="#163940" stroke-width="0.18"><rect x="{x}" y="{y}" width="{ww}" height="{hh}"/>']
    dxf=['0','SECTION','2','HEADER','9','$INSUNITS','70','4','0','ENDSEC','0','SECTION','2','ENTITIES']
    def entity(typ,vals):
        dxf.extend(['0',typ,'8','CUT'])
        for code,value in vals:dxf.extend([str(code),str(value)])
    def line(x1,y1,x2,y2):entity('LINE',[(10,x1),(20,y1),(30,0),(11,x2),(21,y2),(31,0)])
    for a,b in [((x,y),(x+ww,y)),((x+ww,y),(x+ww,y+hh)),((x+ww,y+hh),(x,y+hh)),((x,y+hh),(x,y))]:line(*a,*b)
    for xx,yy,dd in p['holes']:
        svg.append(f'<circle cx="{xx}" cy="{yy}" r="{dd/2}"/><path d="M{xx-2},{yy}h4 M{xx},{yy-2}v4" stroke="#a3b6b9" stroke-width="0.12"/>')
        entity('CIRCLE',[(10,xx),(20,yy),(30,0),(40,dd/2)])
    for xx,yy,ll,dd in p['slots']:
        svg.append(f'<rect x="{xx-dd/2}" y="{yy-ll/2}" width="{dd}" height="{ll}" rx="{dd/2}"/>')
        a=(ll-dd)/2;r=dd/2;line(xx-r,yy-a,xx-r,yy+a);line(xx+r,yy-a,xx+r,yy+a)
        entity('ARC',[(10,xx),(20,yy+a),(30,0),(40,r),(50,0),(51,180)])
        entity('ARC',[(10,xx),(20,yy-a),(30,0),(40,r),(50,180),(51,360)])
    svg.extend(['</g>',f'<text x="{x}" y="{-y+8}" font-family="Arial" font-size="3.2">{ww:.3f} x {hh:.3f} mm | 1:1 only at 100% print scale</text>',f'<path d="M{x},{-y+14}h25.4" stroke="black" stroke-width=".4"/><text x="{x+28}" y="{-y+15}" font-family="Arial" font-size="3">25.4 mm scale check</text>','</svg>'])
    (ROOT/'drawings'/f'{name}_1to1.svg').write_text('\n'.join(svg));dxf.extend(['0','ENDSEC','0','EOF']);(ROOT/'drawings'/f'{name}.dxf').write_text('\n'.join(dxf)+'\n')

# Self-contained canvas viewer. All geometry is from the exported CAD tessellation.
viewer='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Transom drive - CAD review</title>
<style>*{box-sizing:border-box}body{margin:0;background:#eef1ec;color:#173c43;font:15px system-ui}header{padding:20px 28px;border-bottom:1px solid #c8d4d3}h1{font-size:25px;margin:0 0 6px}p{margin:5px 0;line-height:1.5}.layout{display:grid;grid-template-columns:minmax(0,1fr) 320px;height:calc(100vh - 100px)}canvas{width:100%;height:100%;touch-action:none;display:block}aside{padding:22px;background:#fff;overflow:auto;border-left:1px solid #c8d4d3}button,select{font:inherit;padding:9px;border:1px solid #afc1c3;background:#f4f6f3;border-radius:5px;color:inherit;cursor:pointer}button:hover{background:#dce7e4}label{display:block;margin:16px 0}input[type=range],select{width:100%}.muted{color:#60767b;font-size:13px}a{color:#236c89}.chips{display:flex;gap:8px;flex-wrap:wrap}#note{font-size:13px;margin:15px 0;border-left:3px solid #db993d;padding-left:12px}@media(max-width:750px){.layout{display:block;height:auto}canvas{height:62vh}aside{border-left:0}header{padding:16px}}
</style><header><h1>Motorized transom · CAD review</h1><p class="muted">Rev A prototype · Actual geometry, adjustable source dimensions · Drag to orbit, scroll to zoom</p></header>
<div class="layout"><canvas id="view" aria-label="Interactive 3D CAD assembly"></canvas><aside><div class="chips"><button id="iso">Isometric</button><button id="front">Front</button><button id="side">Side</button></div>
<label>Explode assembly <input id="explode" type="range" min="0" max="1" value="0" step=".01"></label>
<label><input id="existing" type="checkbox"> Full existing operator envelope</label><label><input id="guard" type="checkbox"> Site-trim guard envelope</label><label><input id="limits" type="checkbox"> Schematic limit-switch placement</label>
<label>Highlight component<select id="part"><option value="">All components</option></select></label><p id="note">Mounting adapter, spring force, rim spacing and end-stop positions require field measurements. Purchased components are simplified envelopes.</p>
<p><b>Approx. $156 manual / $180 smart</b></p><p class="muted">Includes allowances. Excludes tax, shipping, tools and outsourced work. Smart device firmware still needs implementation.</p><hr><p><a href="../cad/transom_drive.FCStd">FreeCAD assembly</a></p><p><a href="../cad/transom_drive.step">STEP assembly</a></p><p><a href="../stl/roller_ASA_or_nylon.stl">Printable roller STL</a></p><p><a href="build_guide.pdf">Build guide PDF</a></p><p><a href="../parts_list.csv">Parts list CSV</a></p><p><a href="parts_list.html">Linked shopping list</a></p></aside></div>
<script>const data=__DATA__;const canvas=document.getElementById('view'),ctx=canvas.getContext('2d'),sel=document.getElementById('part');
data.forEach((m,i)=>{let o=document.createElement('option');o.value=i;o.textContent=m.name.replaceAll('_',' ');sel.append(o)});
let ay=-.67,ax=.32,zoom=1,drag=null,pending=false;function request(){if(!pending){pending=true;requestAnimationFrame(draw)}}
function rot(p){let [x,y,z]=p;let u=Math.cos(ay)*x+Math.sin(ay)*z,d=-Math.sin(ay)*x+Math.cos(ay)*z;return [u,Math.cos(ax)*y-Math.sin(ax)*d,Math.sin(ax)*y+Math.cos(ax)*d]}
function draw(){pending=false;let W=canvas.clientWidth,H=canvas.clientHeight;let pr=Math.min(devicePixelRatio||1,2);canvas.width=W*pr;canvas.height=H*pr;ctx.scale(pr,pr);ctx.fillStyle='#eef1ec';ctx.fillRect(0,0,W,H);
let e=+document.getElementById('explode').value;let shown=data.filter(m=>m.group==='guard'?document.getElementById('guard').checked:m.group==='limits'?document.getElementById('limits').checked:m.group==='existing'&&!m.name.includes('pulley')?document.getElementById('existing').checked:true);
let models=shown.map(m=>({m,v:m.vertices.map(p=>rot(p.map((a,i)=>a+e*m.explode[i])))}));let all=models.flatMap(o=>o.v),xs=all.map(p=>p[0]),ys=all.map(p=>p[1]),minx=Math.min(...xs),maxx=Math.max(...xs),miny=Math.min(...ys),maxy=Math.max(...ys);let sc=Math.min((W-70)/(maxx-minx),(H-70)/(maxy-miny))*zoom,cx=(minx+maxx)/2,cy=(miny+maxy)/2;let fs=[];
for(let {m,v} of models){let highlight=sel.value!==''&&data[+sel.value]===m;for(let f of m.faces){let [a,b,c]=f.map(i=>v[i]),u=b.map((n,i)=>n-a[i]),q=c.map((n,i)=>n-a[i]);let n=[u[1]*q[2]-u[2]*q[1],u[2]*q[0]-u[0]*q[2],u[0]*q[1]-u[1]*q[0]],nn=Math.hypot(...n)||1;let sh=.64+.36*Math.abs((n[0]*-.35+n[1]*.6+n[2]*.72)/nn);let col=highlight?[.98,.65,.15]:m.color;fs.push({depth:(a[2]+b[2]+c[2])/3,p:[a,b,c].map(p=>[W/2+(p[0]-cx)*sc,H/2-(p[1]-cy)*sc]),color:`rgb(${col.map(x=>Math.round(x*255*sh)).join(',')})`})}}
fs.sort((a,b)=>a.depth-b.depth);for(let f of fs){ctx.fillStyle=f.color;ctx.beginPath();ctx.moveTo(...f.p[0]);ctx.lineTo(...f.p[1]);ctx.lineTo(...f.p[2]);ctx.closePath();ctx.fill()}ctx.fillStyle='#45646b';ctx.font='12px system-ui';ctx.fillText('Blue: new plates / roller    Red: silicone tires    Gold: spring / hardware',18,H-15)}
canvas.onpointerdown=e=>{drag=[e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId)};canvas.onpointermove=e=>{if(drag){ay+=(e.clientX-drag[0])*.008;ax+=(e.clientY-drag[1])*.008;drag=[e.clientX,e.clientY];request()}};canvas.onpointerup=()=>drag=null;canvas.onwheel=e=>{e.preventDefault();zoom=Math.max(.4,Math.min(3,zoom*Math.exp(-e.deltaY*.001)));request()};
for(let id of ['explode','existing','guard','limits'])document.getElementById(id).oninput=request;sel.onchange=()=>{document.getElementById('note').textContent=sel.value===''?'Measurement-dependent prototype; inspect site interfaces before fabrication.':data[+sel.value].note||data[+sel.value].name.replaceAll('_',' ');request()};
document.getElementById('iso').onclick=()=>{ay=-.67;ax=.32;zoom=1;request()};document.getElementById('front').onclick=()=>{ay=0;ax=0;zoom=1;request()};document.getElementById('side').onclick=()=>{ay=-Math.PI/2;ax=0;zoom=1;request()};new ResizeObserver(request).observe(canvas);request();</script></html>'''
(ROOT/'output/model_viewer.html').write_text(viewer.replace('__DATA__',json.dumps(mesh,separators=(',',':'))))

def inl(s):
    s=html.escape(s).replace('×','x').replace('·',' / ').replace('−','-').replace('’',"'").replace('“','"').replace('”','"')
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2" color="#236c89">\1</a>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'`([^`]+)`',r'<font face="Courier">\1</font>',s)
    return s
styles=getSampleStyleSheet();styles.add(ParagraphStyle(name='BodyCustom',fontName='Helvetica',fontSize=9.4,leading=14,spaceAfter=8,textColor=colors.HexColor('#25474e')))
styles.add(ParagraphStyle(name='SmallCustom',fontSize=7.4,leading=10,textColor=colors.HexColor('#25474e')))
styles['Heading1'].textColor=styles['Heading2'].textColor=colors.HexColor('#163940')
styles['Heading1'].keepWithNext=True;styles['Heading2'].keepWithNext=True;styles['Heading1'].fontSize=21;styles['Heading1'].leading=26;styles['Heading2'].fontSize=13;styles['Heading2'].spaceBefore=13
story=[]
def para(s,small=False):return Paragraph(inl(s),styles['SmallCustom' if small else 'BodyCustom'])
def table(rows,widths,header=True):
    data=[[para(str(c),True) for c in row] for row in rows]
    tb=Table(data,colWidths=widths,repeatRows=1 if header else 0,hAlign='LEFT')
    tb.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e4edeb')),('LINEBELOW',(0,0),(-1,0),.5,colors.HexColor('#829f9f')),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#d7e0dd')),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    return tb

story += [Paragraph('TRANSOM WINDOW<br/>MOTORIZED FRICTION DRIVE',styles['Heading1']),para('Rev A / September 12, 2026 / Measurement-dependent prototype'),RLImage(str(ROOT/'output/assembly_preview.png'),width=500,height=366.67),Spacer(1,12),para('**One small printed roller. Metal spring arm. Reversible 12 V drive. Independent direction limits.**'),table([['Manual hardware budget','Smart hardware budget','Price limits'],['$156.05','$179.85','Before shipping, tax and outsourced work. Includes unquoted allowances.']],[150,150,200]),Spacer(1,12),para('Before ordering the motor: measure peak rope pull. Before cutting brackets: confirm rim spacing and fixed mounting geometry. The CAD has been checked for valid geometry, not physically fitted or load-tested.'),PageBreak()]
def add_markdown(path):
    lines=path.read_text().splitlines();i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip():i+=1;continue
        if line.startswith('# '):story.append(Paragraph(inl(line[2:]),styles['Heading1']));i+=1;continue
        if line.startswith('## '):story.append(Paragraph(inl(line[3:]),styles['Heading2']));i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                row=[q.strip() for q in lines[i].strip('|').split('|')]
                if not all(re.match(r'^:?-+:?$',q.replace(' ','')) for q in row):rows.append(row)
                i+=1
            story.append(table(rows,[500/len(rows[0])]*len(rows[0])));story.append(Spacer(1,10));continue
        block=[line];i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','- ')) and not re.match(r'^\d+\.',lines[i]):block.append(lines[i]);i+=1
        story.append(para(' '.join(block)))
add_markdown(ROOT/'BUILD_GUIDE.md')
story += [PageBreak(),Paragraph('Parts list / purchase quantities',styles['Heading1']),para('Observed prices and allowances are deliberately separated. Links are clickable. Quantities refer to purchased units/packs as described, not a prorated fraction of an unseen pack.')]
for group in ('Core','Smart add-on'):
    story.append(Paragraph(group,styles['Heading2']))
    rows=[['Part / link','Qty','USD','Basis / buying note']]
    for r in parts['rows']:
        if r['group']!=group:continue
        name=f"[{r['id']} {r['part']}]({r['url']})" if r['url'] else r['id']+' '+r['part']
        rows.append([name,r['quantity'],f"{r['extended_usd']:.2f}",r['price_basis']+'. '+r['notes']])
    # Short chunks allow the shopping list to flow beneath its title.
    for start in range(1,len(rows),8):
        story.append(table([rows[0]]+rows[start:start+8],[158,25,45,272]))
        story.append(Spacer(1,12))
story += [PageBreak(),Paragraph('Manual direction-limit circuit',styles['Heading1']),RLImage(str(ROOT/'output/wiring_manual.png'),width=500,height=366.67),para('Wire the limit contacts in the logic input chain. Do not put motor current through these low-current switches. The following control specification defines the full power path and smart upgrade.'),PageBreak()];add_markdown(ROOT/'controls/CONTROL_SPEC.md')
story += [PageBreak(),Paragraph('Plate hole schedules',styles['Heading1']),para('All coordinates are millimeters relative to each profile datum in the DXF. Through-holes unless noted. Plate thickness 3.175 mm. Use the separate 1:1 SVG/DXF files; do not scale measurements off the assembly image. Mounting slots are not a building drilling template.')]
for name,p in profiles.items():
    profile_story=[Paragraph(name.replace('_',' ')+' / qty '+str(p['qty']),styles['Heading2'])]
    profile_story.append(para(f"Outline lower-left x/y {p['outline'][0]:.3f}, {p['outline'][1]:.3f}; width {p['outline'][2]:.3f}; height {p['outline'][3]:.3f}."))
    rows=[['X','Y','Diameter / feature']]+[[f'{x:.3f}',f'{y:.3f}',f'{di:.3f} mm drill'] for x,y,di in p['holes']]+[[str(x),str(y),f'{le} long x {di} wide vertical slot'] for x,y,le,di in p['slots']]
    profile_story.append(table(rows,[90,90,320]));story.append(KeepTogether(profile_story));story.append(Spacer(1,10))
def footer(c,doc):
    c.setStrokeColor(colors.HexColor('#c3d1cf'));c.line(47,39,547,39);c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#5e787c'));c.drawString(47,25,'TRANSOM / REV A PROTOTYPE - MEASURE BEFORE FABRICATION');c.drawRightString(547,25,str(doc.page))
pdf=SimpleDocTemplate(str(ROOT/'output/build_guide.pdf'),pagesize=(595.28,841.89),rightMargin=47,leftMargin=47,topMargin=45,bottomMargin=53,title='Transom window motorized friction drive - Rev A',author='Codex')
pdf.build(story,onFirstPage=footer,onLaterPages=footer)

# Linked shopping page for fast use without PDF/CSV software.
trs=''.join('<tr>'+''.join(f'<td>{v}</td>' for v in [html.escape(r['id']),f'<a href="{html.escape(r["url"])}">{html.escape(r["part"])}</a>' if r['url'] else html.escape(r['part']),r['quantity'],f'${r["extended_usd"]:.2f}',html.escape(r['price_basis']),html.escape(r['notes'])])+'</tr>' for r in parts['rows'])
(ROOT/'output/parts_list.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Transom shopping list</title><style>body{font:15px system-ui;margin:30px;color:#163940;background:#f5f6f1}table{border-collapse:collapse;width:100%;background:white}th,td{padding:12px;text-align:left;vertical-align:top;border-bottom:1px solid #ccd9d6}th{background:#deebe7}a{color:#126781}td:nth-child(2){min-width:200px}td:last-child{max-width:550px}p{max-width:950px;line-height:1.6}</style><h1>Transom window / shopping list</h1><p><b>Approx. $156 manual or $180 with smart components.</b> Checked September 12, 2026. Manual subtotal: $102.05 observed prices + $54 allowances. Smart add-on: $23.80. Tax, shipping, tools and outsourced fabrication excluded. Review the pull-force and mounting conditions before ordering. Smart firmware still needs implementing.</p><p><a href="model_viewer.html">3D viewer</a> · <a href="build_guide.pdf">Printable build guide</a> · <a href="../parts_list.csv">CSV download</a></p><table><thead><tr><th>ID</th><th>Part / supplier</th><th>Qty</th><th>Extended USD</th><th>Price basis</th><th>Compatibility / buying notes</th></tr></thead><tbody>'+trs+'</tbody></table></html>')
print('Created preview PNG, offline viewer, plate DXF/SVG, linked BOM and build_guide.pdf')
