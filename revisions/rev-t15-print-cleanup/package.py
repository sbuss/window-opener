"""Four-STL handoff, stock drilling template and inventory from final CAD."""
from pathlib import Path
from collections import Counter
import json,csv,hashlib,zipfile
R=Path(__file__).resolve().parent;D=json.loads((R/'output/model_data.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=['01_chassis.stl','02_roof.stl','07_collar_A.stl','07_collar_B.stl']
guide='''WINDOW OPENER T15 - ASA PRINT JOB

Print one of each of the FOUR STLs. No pickup bracket or magnet enclosures.
mm,100% scale, supplied orientations;200x200 mm bed with5 mm brim.
ASA,0.4 mm nozzle,0.20 mm layer. Use your machine's ASA temperature profile.
Chassis/roof:6 walls,100% infill. Collars:5 walls,100% infill.

01 chassis:floor down. Keep supports OUT of nut channels and small screw
holes;bridge those. Nut channels open into the tray for insertion/cleanup.
02 lid:flat outer top down. Support only the small exterior dimples if needed.
Rear locating tongues grow from the supported panel;do not add lid screws.
07 collars:as supplied;support outside arm/seat overhangs as needed.
Keep support out of the small screw holes. Remove support before assembly.

Inspect actual slice preview;this is geometry-screened,not machine-specific
G-code. Use these files together;discard old04/05/06 files from this print job.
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
links={'OnlineMetals4808 cut53.975mm and drill':'https://www.onlinemetals.com/en/buy/carbon-steel/0-125-x-2-carbon-steel-rectangle-bar-1018-cold-finish/pid/4808',
'OnlineMetals9911 cut50.8mm and drill':'https://www.onlinemetals.com/en/buy/carbon-steel/1-5-x-1-5-x-0-125-carbon-steel-angle-a36-hot-rolled/pid/9911',
'goBILDA1521-0008-0080':'https://www.gobilda.com/1521-series-6mm-id-spacer-8mm-od-8mm-length-4-pack/',
'OnlineMetals4807 cut88.9mm and drill':'https://www.onlinemetals.com/en/buy/carbon-steel/0-125-x-1-5-carbon-steel-rectangle-bar-1018-cold-finish/pid/4807',
'goBILDA1502-0006-0100':'https://www.gobilda.com/1502-series-4mm-id-spacer-6mm-od-10mm-length-4-pack/',
'goBILDA1522-0010-0080':'https://www.gobilda.com/1522-series-8mm-id-spacer-10mm-od-8mm-length-4-pack/',
'WDS611-2005':'https://www.wdscomponents.com/en-us/m5-x-25-x-5-swing-bolt-steel',
'McMaster92981A911':'https://www.mcmaster.com/92981A911/'}
rows=[q for q in D['parts']if(q['name'].startswith(('ASA_','Stock_front','Stock_rear_spacer','Bridge_'))or q['name']in('Spring_top_washer','Stock_rear_angle','Stock_spring_crossbar'))and q['sku']not in('Printed ASA','Display-only section')]
with(R/'hardware_bom.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['Specification','Installed quantity in changed assemblies','Buy/source link','Notes'])
 for sku,count in sorted(Counter(q['sku']for q in rows).items()):
  notes='; '.join(dict.fromkeys(q['note']for q in rows if q['sku']==sku and q['note']))
  url=links.get(sku,'https://www.mcmaster.com/washers/'if'washer'in sku.lower()else'https://www.mcmaster.com/nuts/'if'nut'in sku.lower()or'DIN934'in sku else'https://www.mcmaster.com/screws/')
  w.writerow([sku,count,url,notes])
with(R/'assembly_bom.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['Model component','Specification','Role','Notes'])
 for q in D['parts']:
  if q['sku']and q['sku']!='Display-only section'and q['group']in('housing','adapter','follower','spring','limits','wiring','limit_flex','limit_actuator'):w.writerow([q['name'],q['sku'],q['group'],q['note']])
# Dimensioned1:1 drawing of stock section faces;these are drill templates,
# not files asking a sheet vendor to manufacture the complete stock assembly.
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">','<style>text{font:3px sans-serif;fill:#172e36} .s{fill:none;stroke:#172e36;stroke-width:.25}</style>','<text x="12" y="12">T15 STOCK METAL DRILL TEMPLATES - mm - PRINT100%</text>']
def label(x,y,s):svg.append(f'<text x="{x}" y="{y}">{s}</text>')
def hole(x,y,r):
 svg.append(f'<circle class="s" cx="{x}" cy="{y}" r="{r}"/><path class="s" d="M{x-1.5},{y}h3 M{x},{y-1.5}v3"/>')
def rect(x,y,w,h):svg.append(f'<rect class="s" x="{x}" y="{y}" width="{w}" height="{h}"/>')
label(12,23,'FRONT:1/8 x2 inch1018 bar,cut2-1/8 inch long')
x,y=15,30;rect(x,y,50.8,53.975)
for xx in(12,40):hole(x+xx,y+30.69,3.25)
svg.append(f'<rect class="s" x="{x+8-2.75}" y="{y+14.19-3-2.75}" width="5.5" height="11.5" rx="2.75"/>')
label(75,40,'Two eye holes:D6.5,28 mm centers')
label(75,47,'Centers:12/40 mm from left,30.69 from top')
label(75,55,'Slot:D5.5,6 mm center travel')
label(75,62,'Slot center:8 mm from left,14.19 from top')
label(12,97,'REAR:1-1/2 x1-1/2 x1/8 steel angle,cut2 inch long')
label(12,104,'Horizontal leg viewed from above;rear outside edge is top')
x,y=15,110;rect(x,y,50.8,38.1)
for xx in(25.4-17.4625,25.4+17.4625):hole(x+xx,y+17,3.65)
label(75,120,'D7.3 U-bolt holes,34.925 mm centers')
label(75,127,'Each17 mm from rear OUTSIDE face')
label(12,161,'Vertical leg:hinge mounting face;top is outside bend edge')
x,y=15,168;rect(x,y,50.8,33.63379747870135)
for xx in(25.4-9,25.4+9):hole(x+xx,y+28.63379747870135,2.4)
label(75,178,'D4.8 hinge holes,18 mm centers')
label(75,185,'Centers28.634 mm below top outside edge')
label(75,193,'Trim free leg edge from38.1 to33.634 mm')
label(12,220,'Deburr;coat bare steel. No tapping. Countersinks are in purchased hinge.')
label(12,228,'Verify geometry/fit before transferring holes;stock section radii vary.')
svg.append('<path class="s" d="M15,245h50 M15,242v6 M65,242v6"/>');label(15,254,'50 mm scale check')
svg.append('</svg>');(R/'templates/drilling_templates.svg').write_text('\n'.join(svg))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="148mm" viewBox="0 0 210 148">','<style>text{font:3px sans-serif;fill:#172e36} .s{fill:none;stroke:#172e36;stroke-width:.25}</style>']
label(12,15,'T15.1 STEEL SPRING CROSSBAR - mm - PRINT100%')
label(12,23,'Stock1/8 x1-1/2 inch1018 flat bar,cut3-1/2 inches long')
x,y=15,35;rect(x,y,88.9,38.1)
for xx in(8.45,80.45):hole(x+xx,y+19.05,2.3)
svg.append(f'<rect class="s" x="{x+26.45-5.75}" y="{y+19.05-8.75}" width="11.5" height="17.5" rx="5.75"/>')
label(12,86,'Two D4.6 holes,72mm centers;each8.45mm from end,19.05mm from edge.')
label(12,94,'Slot11.5x17.5,center26.45mm from left end,19.05mm from edge.')
label(12,102,'Slot retains6mm center travel;drill/file,deburr and coat.No taps.')
svg.append('<path class="s" d="M15,120h50 M15,117v6 M65,117v6"/>');label(15,132,'50mm scale check');svg.append('</svg>')
(R/'templates/spring_crossbar_template.svg').write_text('\n'.join(svg))
print(json.dumps(manifest,indent=2))
