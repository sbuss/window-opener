"""Single-model T15 review, with actual section meshes for removable box walls."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
data=json.loads((R/'output/model_data.json').read_text())
source=(ROOT/'revisions/rev-t9-value-drive/output/motion_review.html').read_text();page=source[:source.index('<script>')]
page=page.replace('Transom · T9 lower-current value drive','T15 · ASA printed box')
page=page.replace('Metal load base. Printed ASA shell.','ASA box · Printed structural variant')
page=page.replace('T9 · Stock 330 RPM drive · Two top enclosure screws · Drag to orbit / scroll to zoom · Dimensions and travel remain provisional','T15 · Housing-mounted sensor and slim steel mounts · Cutaway shown · Drag to orbit')
page=page.replace('<div class="buttons">','<div class="buttons"><button id="detail">Opener detail</button><button id="endA">End A</button><button id="endB">End B</button>')
page=page.replace('<label>Window linkage angle','<label><input id="detailmode" type="checkbox" checked> Focus on opener</label><p id="limitstate"></p><label>Window linkage angle')
page=page.replace('ASA covers / OFF = exposed metal base','Show full walls')
page=page.replace('<label><input id="cover"', '<label><input id="lid" type="checkbox"> Show lid</label><label><input id="cover"')
page=page.replace('Show carriage metalwork','Show structural ASA parts')
page=page.replace('<p class="note">Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The spring bears on the metal base. The covers are removable.</p>','<p class="note">ASA tray and screwless sliding lid with slim steel attachment plates. The spring loads a stock steel crossbar. Two internal screws secure the steel bridge below the3mm lid. The lid slides sideways in wall grooves;an open slot releases it around the spring drawbolt. The Hall sensor stays on the fixed front edge. Stock motor/bearing mounts, steel hinge and steel fasteners stay. Cutaway removes walls for inspection; print files contain the complete parts.</p>')
page=page.replace('<p><a href="comparison.html">Current model view</a> · <a href="parts_list.html">Parts list</a></p>','<p><a href="../README.md">Design and assembly</a> · <a href="../print/window_opener_ASA_for_printer.zip">Printer ZIP</a></p>')
page=page.replace('<p class="note">ASA tray and screwless sliding lid', '<p class="note"><strong>Blue: printed ASA. Silver: stock metal hardware.</strong><br>Slim drilled steel front plate and rear stock L-angle. WDS eye bolts and shoulder pin are retained. Sensor bonds directly to the housing edge; no pickup arm. The bought5mm steel cross-pin is now35mm long;it leaves0.34mm nominal clearance in the measured5.34mm gap. There are no printed pin eyes.</p><p class="note">ASA tray and screwless sliding lid')
a=page.index('<p class="note" id="note">');b=page.index('</aside>',a)
page=page[:a]+'''<p class="note" id="note">ASA powered-prototype variant. Digital fit/load screens are separate from physical proof. Keep the existing actual site measurements; roof clearance and endpoint angles for the switch collar remain unconfirmed.</p><hr><p><a href="../cad/transom_t15.FCStd">FreeCAD assembly</a> · <a href="../cad/transom_t15.step">Assembly STEP</a> · <a href="../print/window_opener_ASA_for_printer.zip">All print files</a> · <a href="export_verification.json">Fit/export checks</a> · <a href="load_screen.json">Load screen</a></p>'''+page[b:]
page=page.replace('</style>','[id^="tag"]{display:none!important}</style>')
# The shared builder extracts these exact retained kinematic functions before
# bundling the modern renderer; the legacy per-triangle renderer is never used.
page+='<script>\n'+(R/'viewer/kinematics.mjs').read_text()+'\n</script></html>'
from viewer.build_three import build
build(page,data,R/'output')
print('T15 retained-GPU review built')
