"""Four-STL handoff,stock modifications and inventory from the final CAD."""
from pathlib import Path
from collections import Counter
import json,csv,hashlib,zipfile
R=Path(__file__).resolve().parent;D=json.loads((R/'output/model_data.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=['01_chassis.stl','02_roof.stl','07_collar_A.stl','07_collar_B.stl']
guide='''WINDOW OPENER - ASA PRINT JOB (T20)

Print one of each of the FOUR STLs.
Compact 98 x 158 mm chassis. Use new 01 and 02 together; 07 collars unchanged.
Units:mm;100% scale.
200x200 mm bed including5 mm brim. Supplied print orientations.
ASA,0.4 mm nozzle,0.20 mm layer;use your printer's ASA profile.
Chassis/lid:6 walls,100% infill. Collars:5 walls,100% infill.

01 chassis:floor down. Keep supports OUT of nut channels and small screw
holes;bridge those. Paint-on supports below the SIX stock-module mounting bosses are accessible
from the open bay before assembly. Support only the exposed boss lips;
keep the board solder-clearance spaces open. No wheel-end
top rail or printed spring posts. Clear the outside M3 nut pockets.
02 lid:flat face down;no support. It rests in an open-top recess.
07 collars:as supplied;support the exposed arm/seat overhangs as needed.
Keep support out of small holes. Remove all supports before assembly.

Inspect the slice preview;this is geometry-screened,not printer-specific
G-code. Use these four files together.
Trial-fit ASA for shrink/warp. The metal hardware is separate.
'''
(R/'print/PRINTER_README.txt').write_text(guide)
entries={'README.txt':guide.encode()}|{n:(R/'print'/n).read_bytes()for n in files}
zpath=R/'print/opener-print-files.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED)as z:
 for name,raw in entries.items():
  zi=zipfile.ZipInfo(name,(2026,11,29,0,0,0));zi.compress_type=zipfile.ZIP_DEFLATED;z.writestr(zi,raw)
with zipfile.ZipFile(zpath)as z:
 assert len(z.namelist())==5 and z.testzip()is None
 assert all(z.read(n)==raw for n,raw in entries.items())
manifest=dict(passed=True,native_sha256=J['native_sha256'],STL_count=4,file_count=5,printed_quantity=4,archive=zpath.name,bytes=zpath.stat().st_size,sha256=sha(zpath),entries=[dict(name=n,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())for n,raw in entries.items()],slicer_validated=False,physical_validation=False)
(R/'print/PRINTER_ONLY_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
links={'Waveshare9522':'https://www.waveshare.com/product/hall-sensor.htm','M2x14 DIN912 A2':'https://www.mcmaster.com/socket-head-screws/','Pololu1980 nylon spacer5ODx3.3IDx2L':'https://www.pololu.com/product/1980','M2 DIN9021 washer6ODx0.8':'https://www.mcmaster.com/washers/','M2 nyloc nut':'https://www.mcmaster.com/locknuts/','Electronics-grade neutral-cure RTV (MG1035 or equivalent)':'https://mgchemicals.com/products/adhesives/silicone-adhesive/rtv-glue/','M4x10 ISO7380-1 A2':'https://boltdepot.com/Product-Details?product=6623','M3x50 DIN912 A2':'https://boltdepot.com/Product-Details?product=6389','2807-0609-0250':'https://www.gobilda.com/2807-series-stainless-steel-shim-6mm-id-x-9mm-od-0-25mm-thickness-12-pack/','1614-0016-0006':'https://www.gobilda.com/dual-bearing-pillow-block-6mm-bore/','1401-0043-0032':'https://www.gobilda.com/1401-series-2-side-2-post-clamping-mount-43mm-width-32mm-bore/','1137-0002-0001 trimmed':'https://www.gobilda.com/1137-series-steel-flat-grid-bracket-2-1-2-pack/','1502-0006-0050':'https://www.gobilda.com/1502-series-4mm-id-spacer-6mm-od-5mm-length-4-pack/','1521-0008-0020':'https://www.gobilda.com/6mm-id-x-8mm-od-spacers/','1521-0008-0040':'https://www.gobilda.com/6mm-id-x-8mm-od-spacers/','M3 DIN433 washer6ODx0.5':'https://accu-components.com/de/metrische-flachwaschmaschinen/404911-HRDW-M3-A4','AMPG ZSUM4.5X7-3-188':'https://accu-components.com/pl/cylindryczne-dystansowe/765412-ZSUM4-5X7-3-188',
'Eclipse N801 4x2mm':'https://www.digikey.com/en/products/detail/eclipse-magnetics-ltd/N801/16630803',
'Maker PLATE-STRIP-3':'https://makerstore.cc/product/3-hole-joining-plate/',
'Maker PLATE-T-5 modified':'https://makerstore.cc/product/5-hole-t-joining-plate/',
'Lee LCM125DA01M':'https://www.leespring.com/compression-specific-new/425281',
'Maker PLATE-STRIP-3 edge-trimmed':'https://makerstore.cc/product/3-hole-joining-plate/',
'OnlineMetals9911 cut50.8mm and drill':'https://www.onlinemetals.com/en/buy/carbon-steel/1-5-x-1-5-x-0-125-carbon-steel-angle-a36-hot-rolled/pid/9911',
'goBILDA1522-0010-0080':'https://www.gobilda.com/1522-series-8mm-id-spacer-10mm-od-8mm-length-4-pack/'}
rows=[q for q in D['parts']if(q['name'].startswith(('ASA_','Stock_front','Stock_rear_spacer','Bridge_','Strap_','Spring_'))or q['name']in('Front_compression_spring','Stock_rear_angle','Stock_spring_crossbar','Stock_spring_crossbar_upper','Stock_bearing_floor_clamp','Stock_bearing_cartridge','Front_inner_race_spacer','Rear_inner_race_spacer','Front_race_shim','Hall_PCB')or q['name'].startswith(('Hall_mount_','Anchor_','Bearing_floor_shim','T_bearing'))or q['name'].startswith('N801_')or q['name'].startswith(('Controller_screw_','Controller_nut_','Controller_washer_','Controller_standoff_insulator_','Controller_DC_screw_','Controller_DC_nut_')))and q['sku']not in('Printed ASA','Display-only section')]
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

print("T20 printer ZIP and BOM updated")
