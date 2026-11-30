"""Minimal printer handoff: seven unchanged STLs;magnet capsules omitted."""
from pathlib import Path
import hashlib,json,zipfile

R=Path(__file__).resolve().parent
files=[('01_chassis.stl',1,6,100),('02_roof.stl',1,6,100),
       ('04_front_jaw.stl',1,6,100),('05_rear_hanger.stl',1,6,100),
       ('06_pickup_bracket.stl',1,5,100),('07_collar_A.stl',1,5,100),
       ('07_collar_B.stl',1,5,100)]
guide='''WINDOW OPENER - ASA PRINT JOB

ASA filament. Files are in mm; print at 100% scale in supplied orientations.
Sized for a 200 x 200 mm bed, including a 5 mm brim.
Starting settings: 0.4 mm nozzle, 0.20 mm layers, 5 mm brim.
Use your printer/filament's ASA temperature profile.

FILE                         COPIES    WALLS    INFILL
01_chassis.stl                   1        6       100%
02_roof.stl                      1        6       100%
04_front_jaw.stl                 1        6       100%
05_rear_hanger.stl               1        6       100%
06_pickup_bracket.stl            1        5       100%
07_collar_A.stl                  1        5       100%
07_collar_B.stl                  1        5       100%

Print front jaw and rear hanger first so I can check their fit.
Please keep the structural pieces at 100% infill.
Check supports for nut pockets, roof recesses and projecting arms/brackets.
Keep bolt holes and nut pockets clear when removing supports.
The main five pieces use about 670 g before supports/brims; check slicer total.
'''
(R/'print/PRINTER_README.txt').write_text(guide)
entries={'README.txt':guide.encode()}
manifest=[]
full=json.loads((R/'print/PRINT_MANIFEST.json').read_text())
for name,qty,walls,infill in files:
    raw=(R/'print'/name).read_bytes();digest=hashlib.sha256(raw).hexdigest()
    assert digest==full['files']['STL/'+name]['sha256'],name
    entries[name]=raw
    manifest.append(dict(file=name,quantity=qty,sha256=digest,walls=walls,infill_percent=infill))
dest=R/'print/window_opener_ASA_for_printer.zip'
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED)as z:
    for name,raw in entries.items():
        info=zipfile.ZipInfo(name,date_time=(2026,11,29,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
        z.writestr(info,raw)
with zipfile.ZipFile(dest)as z:
    assert z.testzip()is None and len(z.namelist())==8
    assert set(z.namelist())==set(entries)
    assert all(z.read(n)==raw for n,raw in entries.items())
report=dict(passed=True,file_count=8,STL_count=7,total_printed_pieces=sum(q[1]for q in files),
            archive=dest.name,bytes=dest.stat().st_size,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),
            geometry_changed=False,entries=manifest,instructions='README.txt',
            omitted_prints=['08_magnet_capsule.stl'],
            pickup_note='Capsules omitted at user request. Retained CAD/full archive shows prior encapsulated pickup;bare-magnet retention and sensor gap require installation check. No bare-magnet sensing qualification claimed.',
            settings_note='100% infill selected for small brackets/collars within existing60-100% guidance;structural settings unchanged.')
(R/'print/PRINTER_ONLY_MANIFEST.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items()if k!='entries'},indent=2))
