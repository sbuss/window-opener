"""Small printer handoff ZIP;excludes outer covers and full stock-reference scene."""
from pathlib import Path
import json,hashlib,zipfile
R=Path(__file__).resolve().parent
selected=[R/'START_HERE.txt',R/'README.md',R/'FIT_CHECKLIST.md',R/'verification.json',R/'export_verification.json',R/'cad/fit_mockup.FCStd',R/'cad/parameters.json']
selected+=list((R/'print').glob('*.stl'))+list((R/'optional').glob('*.stl'))+list((R/'cad').glob('FIT_*.step'))+list((R/'cad').glob('OPTIONAL_*.step'))
manifest=dict(revision='T9-F1',units='mm',scale_percent=100,primary_print='print/FIT_01_base.stl',base_print_dimensions_mm=[77.5,162.5,64.66600252129868],minimum_usable_bed_with_5mm_brim_mm=[87.5,172.5],chosen_bed_mm=[200,200],purpose='Unpowered fit only,no real spring preload',outer_covers_included=False,print_jobs=[dict(file='print/FIT_01_base.stl',quantity=1,required=True)]+[dict(file='optional/'+n,quantity=1,required=False) for n in ['FIT_02_rear_hanger.stl','FIT_03_front_plate.stl','FIT_04_keeper.stl','FIT_05_spring_placeholder.stl','OPTIONAL_100mm_calibration_coupon.stl']],files={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest()for p in selected})
(R/'PRINT_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n');selected.append(R/'PRINT_MANIFEST.json')
with zipfile.ZipFile(R/'T9-metal-fit-print.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in selected:z.write(p,str(p.relative_to(R)))
with zipfile.ZipFile(R/'T9-metal-fit-print.zip')as z:
 assert z.testzip()is None
 assert all(hashlib.sha256(z.read(n)).hexdigest()==s for n,s in manifest['files'].items())
 assert not any('cover'in n.lower()for n in z.namelist())
print(len(selected),'files,',round((R/'T9-metal-fit-print.zip').stat().st_size/1024),'KiB,all packaged hashes verified')
