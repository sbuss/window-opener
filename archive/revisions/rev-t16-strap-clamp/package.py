"""Four-STL handoff,stock modifications and inventory from the final CAD."""
from pathlib import Path
from collections import Counter
import json,csv,hashlib,zipfile
R=Path(__file__).resolve().parent;D=json.loads((R/'output/model_data.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=['01_chassis.stl','02_roof.stl','07_collar_A.stl','07_collar_B.stl']
guide='''WINDOW OPENER T16.1 - ASA PRINT JOB

Print one of each of the FOUR STLs. Units:mm;100% scale.
200x200 mm bed including5 mm brim. Supplied print orientations.
ASA,0.4 mm nozzle,0.20 mm layer;use your printer's ASA profile.
Chassis/lid:6 walls,100% infill. Collars:5 walls,100% infill.

01 chassis:floor down. Keep supports OUT of nut channels and small screw
holes;bridge those. Channels open into the tray for nut insertion/cleanup.
02 lid:flat face down;no support. It rests in an open-top recess.
07 collars:as supplied;support the exposed arm/seat overhangs as needed.
Keep support out of small holes. Remove all supports before assembly.

Inspect the slice preview;this is geometry-screened,not printer-specific
G-code. Use these four files together;do not print old04/05/06 pieces.
Trial-fit ASA for shrink/warp. The metal hardware is separate.
'''
(R/'print/PRINTER_README.txt').write_text(guide)
entries={'README.txt':guide.encode()}|{n:(R/'print'/n).read_bytes()for n in files}
zpath=R/'print/window_opener_ASA_for_printer.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED)as z:
 for name,raw in entries.items():
  zi=zipfile.ZipInfo(name,(2026,11,29,0,0,0));zi.compress_type=zipfile.ZIP_DEFLATED;z.writestr(zi,raw)
with zipfile.ZipFile(zpath)as z:
 assert len(z.namelist())==5 and z.testzip()is None
 assert all(z.read(n)==raw for n,raw in entries.items())
manifest=dict(passed=True,native_sha256=J['native_sha256'],STL_count=4,file_count=5,printed_quantity=4,archive=zpath.name,bytes=zpath.stat().st_size,sha256=sha(zpath),entries=[dict(name=n,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())for n,raw in entries.items()],slicer_validated=False,physical_validation=False)
(R/'print/PRINTER_ONLY_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
links={'AMPG ZSUM4.5X7-3-188':'https://accu-components.com/pl/cylindryczne-dystansowe/765412-ZSUM4-5X7-3-188',
'Eclipse N801 4x2mm':'https://www.digikey.com/en/products/detail/eclipse-magnetics-ltd/N801/16630803',
'Maker PLATE-STRIP-3':'https://makerstore.cc/product/3-hole-joining-plate/',
'Maker PLATE-T-5 modified':'https://makerstore.cc/product/5-hole-t-joining-plate/',
'Lee LCM125DA01M':'https://www.leespring.com/compression-specific-new/425281',
'Maker PLATE-STRIP-3 edge-trimmed':'https://makerstore.cc/product/3-hole-joining-plate/',
'OnlineMetals9911 cut50.8mm and drill':'https://www.onlinemetals.com/en/buy/carbon-steel/1-5-x-1-5-x-0-125-carbon-steel-angle-a36-hot-rolled/pid/9911',
'goBILDA1522-0010-0080':'https://www.gobilda.com/1522-series-8mm-id-spacer-10mm-od-8mm-length-4-pack/'}
rows=[q for q in D['parts']if(q['name'].startswith(('ASA_','Stock_front','Stock_rear_spacer','Bridge_','Strap_','Spring_'))or q['name']in('Front_compression_spring','Stock_rear_angle','Stock_spring_crossbar')or q['name'].startswith('N801_'))and q['sku']not in('Printed ASA','Display-only section')]
with(R/'hardware_bom.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['Specification','Installed quantity in changed assemblies','Buy/source link','Notes'])
 buy_sku=lambda q:q['sku'].replace(' edge-trimmed','')
 for sku,count in sorted(Counter(buy_sku(q)for q in rows).items()):
  notes='; '.join(dict.fromkeys(q['note']for q in rows if buy_sku(q)==sku and q['note']))
  url=links.get(sku,'https://www.mcmaster.com/washers/'if'washer'in sku.lower()else'https://www.mcmaster.com/nuts/'if'nut'in sku.lower()or'DIN934'in sku else'https://www.mcmaster.com/screws/')
  w.writerow([sku,count,url,notes])
with(R/'assembly_bom.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['Model component','Specification','Role','Notes'])
 for q in D['parts']:
  if q['sku']and q['sku']!='Display-only section'and q['group']in('housing','adapter','follower','spring','limits','wiring','limit_flex','limit_actuator'):w.writerow([q['name'],q['sku'],q['group'],q['note']])
# Basic shop modifications to stock;not SendCutSend/CNC orders.
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">','<style>text{font:3px sans-serif;fill:#172e36} .s{fill:none;stroke:#172e36;stroke-width:.25}.new{fill:none;stroke:#b64c27;stroke-width:.3}</style>']
def label(x,y,s):svg.append(f'<text x="{x}" y="{y}">{s}</text>')
def hole(x,y,r,cl='s'):
 svg.append(f'<circle class="{cl}" cx="{x}" cy="{y}" r="{r}"/><path class="{cl}" d="M{x-1.5},{y}h3 M{x},{y-1.5}v3"/>')
def rect(x,y,w,h):svg.append(f'<rect class="s" x="{x}" y="{y}" width="{w}" height="{h}"/>')
label(12,13,'T16.1 STOCK PLATES - USE FACTORY HOLES - mm - PRINT100%')
label(12,22,'Upper:Maker PLATE-STRIP-3,60x18x4;NO modifications.')
x,y=15,29;rect(x,y,60,18)
for xx in(10,30,50):hole(x+xx,y+9,2.65)
label(85,36,'Clamp screws use OUTER factory holes.')
label(85,43,'40mm between screws;center hole remains unused.')
label(12,61,'Lower clamp:Maker PLATE-T-5,60x60x4;trim STEM TIP only.')
x,y=15,70
svg.append(f'<path class="s" d="M{x},{y}h60 v18 h-21 v14.5 h-18 v-14.5 h-21Z"/>')
for xx,yy in [(10,9),(30,9),(50,9),(30,29)]:hole(x+xx,y+yy,2.65)
label(85,78,'Outer factory holes take clamp screws.')
label(85,85,'Existing stem hole takes spring bolt.')
label(85,92,'Trim tip23.5mm beyond factory crossbar row.')
label(85,99,'Do not drill or elongate any hole.')
label(12,116,'Factory bores nominal5.3mm;confirm stock dimensions before trimming.')
label(12,130,'Rear stock angle unchanged:38.1x38.1x3.175,cut50.8 long.')
label(12,137,'Top leg:two D7.3 holes,34.925mm centers,17mm from rear outside face.')
x,y=15,144;rect(x,y,50.8,38.1)
for xx in(25.4-17.4625,25.4+17.4625):hole(x+xx,y+17,3.65)
label(12,195,'Rear vertical leg:trim free edge to33.634mm from outside bend edge.')
label(12,202,'Two D4.8 hinge holes,18mm centers,28.634mm below top outside edge.')
x,y=15,209;rect(x,y,50.8,33.6338)
for xx in(25.4-9,25.4+9):hole(x+xx,y+28.6338,2.4)
svg.append('<path class="s" d="M15,264h50 M15,261v6 M65,261v6"/>');label(15,276,'50mm scale check. Red=new/extended hole. No tapping.')
svg.append('</svg>');(R/'templates/drilling_templates.svg').write_text('\n'.join(svg))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="148mm" viewBox="0 0 210 148">','<style>text{font:3px sans-serif;fill:#172e36} .s{fill:none;stroke:#172e36;stroke-width:.25}</style>']
label(12,15,'T16.1 SPRING ANCHOR - SECOND STOCK3-HOLE STRIP')
label(12,24,'Maker PLATE-STRIP-3,60x18x4mm;trim FRONT EDGE only.')
x,y=15,38;rect(x,y,60,18)
for xx in(10,30,50):hole(x+xx,y+9,2.65)
svg.append(f'<path class="s" d="M{x},{y+12.5}h60"/>')
label(85,43,'Factory outer holes:ASA mounting screws.')
label(85,50,'Factory center hole:spring bolt.')
label(12,70,'Keep12.5mm strip depth;cut5.5mm from the front edge.')
label(12,79,'Finished edge is3.5mm forward of the hole-center row.')
label(12,88,'Deburr;do not drill/elongate any hole. Route Hall wires around one end.')
svg.append('<path class="s" d="M15,115h50 M15,112v6 M65,112v6"/>');label(15,128,'50mm scale check');svg.append('</svg>')
(R/'templates/spring_crossbar_template.svg').write_text('\n'.join(svg))
print(json.dumps(manifest,indent=2))
