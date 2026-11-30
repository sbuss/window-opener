"""Build the one-stop printer ZIP and a BOM derived from actual modeled hardware."""
from pathlib import Path
from collections import Counter
import json,csv,hashlib,zipfile
R=Path(__file__).resolve().parent
D=json.loads((R/'output/model_data.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
rows=[q for q in D['parts']if(q['name'].startswith('ASA_')or q['name']=='Spring_top_washer')and q['sku']not in('Printed ASA','Display-only section')]
counts=Counter(q['sku']for q in rows)
links={
 'McMaster92981A911':'https://www.mcmaster.com/92981A911/',
 'WDS611-2005':'https://www.wdscomponents.com/en-us/m5-x-25-x-5-swing-bolt-steel',
 'DIN934 M5 A2':'https://www.mcmaster.com/nuts/thread-size~m5/',
 'DIN9021 M5 15OD x1.2':'https://www.mcmaster.com/washers/for-screw-size~m5/',
 'DIN9021 M6 18OD x1.6':'https://www.asmc.net/product_images/ASMC_reference_full/metdin9021.pdf',
 'M4 washer 12OD x1':'https://www.asmc.net/product_images/ASMC_reference_full/metdin9021.pdf',
 'DIN934 M4 A2':'https://belmetric.com/nuts/',
 'M4 locknut DIN985 A2':'https://belmetric.com/nuts/locking-nylon-insert-nuts/',
}
with(R/'hardware_bom.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['Stock part specification','Installed quantity in T14 changed assemblies','Source/catalog reference','Notes'])
 for sku,n in sorted(counts.items()):
  url=links.get(sku,'https://www.mcmaster.com/screws/')
  note='Replaces the T9 short/countersunk fastener stack;use this exact dimension.'if sku.startswith('M4x')else'Retained original stock hardware not listed here remains required. No live price/stock quote.'
  if sku=='McMaster92981A911':note='5mm shoulder x35mm;M4x0.7x5mm thread;9ODx4mm head. Alloy steel140000psi tensile. No live quote. Retain with M4 plain nut and metal-only threadlocker.'
  if sku=='WDS611-2005':note='M5x25 swing bolt;5mm eye10ODx5thick,14mm thread. Replaces printed pin eyes. USmanufacturer pageprice$11.12each,$22.24pair;destination shipping/taxnotquoted. Use exact small-eye size,not DIN44412ODsubstitute.'
  w.writerow([sku,n,url,note])
 w.writerow(['Medium-strength metal threadlocker','Small amount;use existing supply if available','https://www.mcmaster.com/threadlockers/','Cross-pin and both M5eye retaining nuts;keep off ASA. No new structural fabricated part.'])
# A full mechanical inventory, including inherited working parts, without
# pretending that old purchase prices are current quotes.
with(R/'assembly_bom.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['Model component','Part/specification','Role','Notes'])
 for q in D['parts']:
  if q['sku']=='Display-only section'or q['group']in('glazing','axes','roof','structure','output','pivot','arm'):continue
  w.writerow([q['name'],q['sku'],q['group'],q['note']])
start='''T14 ASA WORKING-PROTOTYPE PRINT PACKAGE

This is the new structural ASA version,not the T9 disposable fit copy.
Read PRINTING.md and ASSEMBLY.md before slicing. All STL units are mm.
Keep supplied orientations and100%scale.200x200mm bed with5mm brim.

PRINT QUANTITIES:
  01_chassis.stl             1 (100%infill,6walls)
  02_roof.stl                1 (100%infill,6walls)
  04_front_jaw.stl           1 (100%infill,6walls)
  05_rear_hanger.stl         1 (100%infill,6walls)
  06_pickup_bracket.stl      1 (60-100%infill,5walls)
  07_collar_A.stl            1 (60-100%infill,5walls)
  07_collar_B.stl            1 (60-100%infill,5walls)
  08_magnet_capsule.stl      8 (100%infill)

If the T13 switch collars and M5.2 magnet capsules are already printed in ASA,
reuse them;their geometry is unchanged. The other five prints are T14-specific. The wheel guard is removed;discard obsolete03_nose files.
Reprint updated02_roof and04_front_jaw for the stock steel eye-bolt mount.
The other six STLs are unchanged from the c51a6d4 cross-pin release.
All custom fabricated pieces are ASA;stock motor/bearings/hinge/spring/steel
fasteners and load-spreading washers are NOT printed substitutes.

Inspect actual support/bridge layers. Roof nut pockets and the hanger/Hall/
switch arms may need small supports. No printer-specific G-code is supplied.
Use6wall/solid structural settings;the earlier25-35%fit-copy settings do notapply.
The five new parts have about0.67kg nominal solid ASA volume,plus supports/brims.

This is a powered-prototype design with digital fit/load checks. Real site,
printed fit,layer quality and warm loaded commissioning remain necessary.
Do not treat ASA supplier HDT as a long-term loaded-part temperature rating.
'''
(R/'print/START_HERE.txt').write_text(start)
overview='''# T14 ASA working prototype

Start with START_HERE.txt,then PRINTING.md and ASSEMBLY.md.
The STL folder contains8unique printable files;print quantities are listed in START_HERE.
The reference STEP files are optional CAD references,not a multi-part print job.

![Assembled](REVIEW/assembled.png)

![Cutaway](REVIEW/cutaway.png)

Digital fit,motion and load reports are in REVIEW. Real print quality and warm
loaded operation need checking on the assembled prototype. The older T9 metal
model and its dry-fit files remain separate and unchanged.
'''
(R/'print/DESIGN_OVERVIEW.md').write_text(overview)
manifest=dict(revision='T14 ASA working prototype',units='mm',scale_percent=100,bed_mm=[200,200],print_rows=J['print_parts'],magnet_capsule_quantity=8,support_profile_validated=False,physical_proven=False,files={})
files=list((R/'print').glob('*.stl'))+list((R/'print').glob('*.step'))+[R/'print/START_HERE.txt',R/'print/DESIGN_OVERVIEW.md',R/'PRINTING.md',R/'ASSEMBLY.md',R/'FASTENERS.md',R/'CROSSPIN_CLAMP.md',R/'hardware_bom.csv',R/'output/assembled.png',R/'output/cutaway.png',R/'output/clamp_detail.png',R/'output/export_verification.json',R/'output/motion_checks.json',R/'output/load_screen.json',R/'output/fastener_audit.json',R/'output/crosspin_access.json',R/'output/crosspin_review.json',R/'output/crosspin_catalog_evidence.json',R/'output/material_verification.json',R/'output/section_properties.json',R/'output/print_change_audit.json']
with zipfile.ZipFile(R/'print/T14_ASA_print_package.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in files:
  if p.parent==R/'print':name=('STL/'if p.suffix=='.stl'else'REFERENCE_STEP/'if p.suffix=='.step'else'')+p.name
  elif p.parent==R/'output':name='REVIEW/'+p.name
  else:name=p.name
  z.write(p,'T14_ASA_Print/'+name);manifest['files'][name]=dict(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 z.writestr('T14_ASA_Print/PRINT_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
(R/'print/PRINT_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('BOM',dict(counts));print('ZIP', (R/'print/T14_ASA_print_package.zip').stat().st_size)
