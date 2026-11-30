"""Use the preserved T9 renderer with the additive M5.2 mesh; no T9 writes."""
from pathlib import Path
import json
R=Path(__file__).resolve().parent;ROOT=R.parents[2]
s=(ROOT/'revisions/rev-t9-value-drive/output/motion_review.html').read_text();i=s.index(';const D=')+9;_,n=json.JSONDecoder().raw_decode(s[i:]);s=s[:i]+(R/'model_data.json').read_text()+s[i+n:]
s=s.replace('<title>Transom · T9 lower-current value drive</title>','<title>Transom · M5.2 pulley pickup</title>')
s=s.replace('href="../cad/','href="../../../revisions/rev-t9-value-drive/cad/').replace('href="comparison.html"','href="../review.html"').replace('href="parts_list.html"','href="../../../procurement/2026-10-25/BUYING_LIST.md"')
s=s.replace('Metal load base. Printed ASA shell.','T9 + M5.2 pulley pickup').replace('T9 · Stock 330 RPM drive','M5.2 Hall pickup · Stock 330 RPM drive').replace('M4 maintained wall controls; mechanical T9 unchanged.','M5.2 Wi-Fi and tap controls. Printed Hall carrier at left front clamp; eight evenly spaced captured magnets on pulley face.')
s=s.replace('<aside>','<aside><p><a href="../ENCODER.md">Pickup installation</a> · <a href="cad/installed_pickup.FCStd">Installed FreeCAD</a> · <a href="cad/pulley_pickup.step">Pickup STEP</a></p>')
for f in ['MANUFACTURING.md','PRINTING.md']:s=s.replace('href="../'+f+'"','href="../../../revisions/rev-t9-value-drive/'+f+'"')
for f in ['sendcutsend_rev_t9.zip','geometry_checks.json','drive_checks.json','asa_print_rev_t9.zip']:s=s.replace('href="'+f+'"','href="../../../revisions/rev-t9-value-drive/output/'+f+'"')
(R/'viewer.html').write_text(s)
print('Single current-model viewer generated')
