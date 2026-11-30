"""Single-model T17 review, with actual section meshes for removable box walls."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent;ROOT=R.parent
data=json.loads((R/'output/model_data.json').read_text())
source=(R/'viewer/template.html').read_text();page=source[:source.index('<script>')]
page=page.replace('Transom · T9 lower-current value drive','T18 · Controller inside')
page=page.replace('Metal load base. Printed ASA shell.','ASA box · Printed structural variant')
page=page.replace('T9 · Stock 330 RPM drive · Two top enclosure screws · Drag to orbit / scroll to zoom · Dimensions and travel remain provisional','T18 · Integrated controller and local wiring · Cutaway shown · Drag to orbit')
page=page.replace('<div class="buttons">','<div class="buttons"><button id="detail">Opener detail</button><button id="endA">End A</button><button id="endB">End B</button>')
page=page.replace('<label>Window linkage angle','<label><input id="detailmode" type="checkbox" checked> Focus on opener</label><p id="limitstate"></p><label>Window linkage angle')
page=page.replace('ASA covers / OFF = exposed metal base','Show full walls')
page=page.replace('<label><input id="cover"', '<label><input id="lid" type="checkbox"> Show lid</label><label><input id="cover"')
page=page.replace('Show carriage metalwork','Show structural ASA parts')
page=page.replace('<p class="note">Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The spring bears on the metal base. The covers are removable.</p>','<p class="note"><strong>Blue: ASA. Silver: stock metal. Green: controller.</strong><br>The controller, driver, main fuse and capacitor sit inside the side bay. A cabled antenna attaches to the plastic wall. A factory plug-in 12 V adapter powers the head. Controls use Wi-Fi; power and local sensor wires share one rear entry. The 3 mm lid rests in a depression and lifts out without disturbing the spring.</p>')
page=page.replace('<p><a href="comparison.html">Current model view</a> · <a href="parts_list.html">Parts list</a></p>','<p><a href="parts_list.html">Parts list</a> · <a href="../README.md">Design and assembly</a> · <a href="../print/opener-print-files.zip">Printer ZIP</a></p>')
a=page.index('<p class="note" id="note">');b=page.index('</aside>',a)
page=page[:a]+'''<p class="note" id="note">Controller-in-housing prototype. Digital fit/load screens are separate from physical proof. Keep the existing actual site measurements; roof clearance and endpoint angles for the switch collar remain unconfirmed.</p><hr><p><a href="../cad/assembly.FCStd">FreeCAD assembly</a> · <a href="../cad/assembly.step">Assembly STEP</a> · <a href="../print/opener-print-files.zip">All print files</a> · <a href="export_verification.json">Fit/export checks</a> · <a href="load_screen.json">Load screen</a></p>'''+page[b:]
page=page.replace('</style>','[id^="tag"]{display:none!important}</style>')
# The shared builder extracts these exact retained kinematic functions before
# bundling the modern renderer; the legacy per-triangle renderer is never used.
page+='<script>\n'+(R/'viewer/kinematics.mjs').read_text()+'\n</script></html>'
from viewer.build_three import build
build(page,data,R/'output')
print('T18 integrated-controller review built')
