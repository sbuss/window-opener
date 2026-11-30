"""Single-model T14 review, with actual section meshes for removable box walls."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
data=json.loads((R/'output/model_data.json').read_text())
source=(ROOT/'revisions/rev-t9-value-drive/output/motion_review.html').read_text();page=source[:source.index('<script>')]
page=page.replace('Transom · T9 lower-current value drive','T14 · ASA printed box')
page=page.replace('Metal load base. Printed ASA shell.','ASA box · Printed structural variant')
page=page.replace('T9 · Stock 330 RPM drive · Two top enclosure screws · Drag to orbit / scroll to zoom · Dimensions and travel remain provisional','T14 · ASA chassis, structural roof and stock hardware · Cutaway shown · Drag to orbit')
page=page.replace('<div class="buttons">','<div class="buttons"><button id="detail">Opener detail</button><button id="endA">End A</button><button id="endB">End B</button>')
page=page.replace('<label>Window linkage angle','<label><input id="detailmode" type="checkbox" checked> Focus on opener</label><p id="limitstate"></p><label>Window linkage angle')
page=page.replace('ASA covers / OFF = exposed metal base','Complete box / OFF = cutaway')
page=page.replace('Show carriage metalwork','Show structural ASA parts')
page=page.replace('<p class="note">Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The spring bears on the metal base. The covers are removable.</p>','<p class="note">ASA tray and structural roof replace the metal base. The spring loads a wide roof bridge tied to both sides. Stock motor/bearing mounts, steel hinge and steel fasteners stay. Cutaway removes walls for inspection; print files contain the complete parts.</p>')
page=page.replace('<p><a href="comparison.html">Current model view</a> · <a href="parts_list.html">Parts list</a></p>','<p><a href="../README.md">Design and assembly</a> · <a href="../print/T14_ASA_print_package.zip">Printer ZIP</a></p>')
page=page.replace('<p class="note">ASA tray and structural roof', '<p class="note"><strong>Blue: printed ASA. Silver: stock metal hardware.</strong><br>Both pin holders are bought steel WDS eye bolts. Their M5 stems attach through the printed lower plate with wide washers and nuts. The bought5mm steel cross-pin is now35mm long;it leaves0.34mm nominal clearance in the measured5.34mm gap. There are no printed pin eyes.</p><p class="note">ASA tray and structural roof')
a=page.index('<p class="note" id="note">');b=page.index('</aside>',a)
page=page[:a]+'''<p class="note" id="note">ASA powered-prototype variant. Digital fit/load screens are separate from physical proof. Keep the existing actual site measurements; roof clearance and endpoint angles for the switch collar remain unconfirmed.</p><hr><p><a href="../cad/transom_asa_t14.FCStd">FreeCAD assembly</a> · <a href="../cad/transom_asa_t14.step">Assembly STEP</a> · <a href="../print/T14_ASA_print_package.zip">All print files</a> · <a href="export_verification.json">Fit/export checks</a> · <a href="load_screen.json">Load screen</a></p>'''+page[b:]
page=page.replace('</style>','[id^="tag"]{display:none!important}</style>')
# The shared builder extracts these exact retained kinematic functions before
# bundling the modern renderer; the legacy per-triangle renderer is never used.
page+='<script>\n'+(R/'viewer/kinematics.mjs').read_text()+'\n</script></html>'
from viewer.build_three import build
build(page,data,R/'output')
print('T14 retained-GPU review built')
