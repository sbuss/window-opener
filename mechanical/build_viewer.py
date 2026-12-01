"""Single-model T17 review, with actual section meshes for removable box walls."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent;ROOT=R.parent
data=json.loads((R/'output/model_data.json').read_text())
source=(R/'viewer/template.html').read_text();page=source[:source.index('<script>')]
page=page.replace('Transom · T9 lower-current value drive','T21 · Compact housing')
page=page.replace('Metal load base. Printed ASA shell.','ASA box · Printed structural variant')
page=page.replace('T9 · Stock 330 RPM drive · Two top enclosure screws · Drag to orbit / scroll to zoom · Dimensions and travel remain provisional','T21 · 98 × 158 mm housing · Direct-wired Feather; no carrier · Cutaway shown · Drag to orbit')
page=page.replace('<div class="buttons">','<div class="buttons"><button id="detail">Opener detail</button><button id="endA">End A</button><button id="endB">End B</button>')
page=page.replace('<label>Window linkage angle','<label><input id="detailmode" type="checkbox" checked> Focus on opener</label><p id="limitstate"></p><label>Window linkage angle')
page=page.replace('ASA covers / OFF = exposed metal base','Show full walls')
page=page.replace('<label><input id="cover"', '<label><input id="lid" type="checkbox"> Show lid</label><label><input id="cover"')
page=page.replace('Show carriage metalwork','Show structural ASA parts')
page=page.replace('<p class="note">Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The spring bears on the metal base. The covers are removable.</p>','<p class="note"><strong>Blue: ASA. Silver: stock metal. Green: stock electronics.</strong><br>The Feather mounts directly to the wall with six soldered leads. The motor controller, regulator and main fuse share the side bay. A cabled antenna attaches to the plastic wall. A factory plug-in 12 V adapter powers the head. Controls use Wi-Fi; power and local sensor wires share one rear entry. The 3 mm lid rests in a depression and lifts out without disturbing the spring.</p>')
page=page.replace('<p><a href="comparison.html">Current model view</a> · <a href="parts_list.html">Parts list</a></p>','<p><a href="parts_list.html">Parts list</a> · <a href="../README.md">Design and assembly</a> · <a href="../print/opener-print-files.zip">Printer ZIP</a></p>')
a=page.index('<p class="note" id="note">');b=page.index('</aside>',a)
page=page[:a]+'''<p class="note" id="note">Controller-in-housing prototype. Digital fit/load screens are separate from physical proof. Keep the existing actual site measurements; roof clearance and endpoint angles for the switch collar remain unconfirmed.</p><hr><p><a href="../cad/assembly.FCStd">FreeCAD assembly</a> · <a href="../cad/assembly.step">Assembly STEP</a> · <a href="../print/opener-print-files.zip">All print files</a> · <a href="export_verification.json">Fit/export checks</a> · <a href="load_screen.json">Load screen</a></p>'''+page[b:]
page=page.replace('</style>','[id^="tag"]{display:none!important}</style>')
# The shared builder extracts these exact retained kinematic functions before
# bundling the modern renderer; the legacy per-triangle renderer is never used.
page+='<script>\n'+(R/'viewer/kinematics.mjs').read_text()+'\n</script></html>'
from viewer.build_three import build
build(page,data,R/'output')
print('T21 compact-housing review built')

# The model's buying link always targets the active electrical BOM,not a frozen
# historical webpage. Detailed mechanical inventory remains separately linked.
import csv,html
rows=list(csv.DictReader((ROOT/'electronics/installation_bom.csv').open()))
esc=lambda v:html.escape(str(v),quote=True)
table=''.join('<tr><td>'+esc(q['Installed quantity'])+'</td><td><a href="'+esc(q['Vendor/source'])+'">'+esc(q['Part'])+'</a></td><td>'+esc(q['Notes'])+'</td></tr>'for q in rows)
(R/'output/parts_list.html').write_text('<!doctype html><html lang="en"><meta name="viewport" content="width=device-width,initial-scale=1"><title>T21 parts</title><style>body{font:17px/1.5 system-ui;max-width:1100px;margin:24px auto;padding:16px;color:#203a3e;background:#f4f3eb}a{color:#12687b}td,th{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid #ccd0c9}.scroll{overflow:auto}</style><h1>Opener parts</h1><p>Three stock boards replace the custom PCB. <a href="../../electronics/PRICING.md">Current prices and vendor grouping</a> · <a href="../../electronics/review.html">Electronics overview</a> · <a href="../../electronics/WIRING_OPTIONS.md">Wiring</a></p><p>Board, antenna, diode and signal-pigtail subtotal: $205.52 before freight/tax. Retained power, sensor and mechanical parts are additional. No PCB fabrication order.</p><div class="scroll"><table><tr><th>Installed quantity</th><th>Part / source</th><th>Notes</th></tr>'+table+'</table></div><p><a href="../hardware_bom.csv">Mounting hardware</a> · <a href="../assembly_bom.csv">Mechanical inventory</a> · <a href="../SENSOR_BOARD.md">Hall mounting</a> · <a href="motion_review.html">Interactive model</a> · <a href="../print/opener-print-files.zip">Print package</a></p><p>Hardware category links specify sizes;they are not newly quoted supplier packs. Received-part fit and hot operation require physical checks.</p></html>')
