"""Single-model T17 review, with actual section meshes for removable box walls."""
from pathlib import Path
import json,sys
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
data=json.loads((R/'output/model_data.json').read_text())
source=(ROOT/'revisions/rev-t9-value-drive/output/motion_review.html').read_text();page=source[:source.index('<script>')]
page=page.replace('Transom · T9 lower-current value drive','T17.2 · ASA printed box')
page=page.replace('Metal load base. Printed ASA shell.','ASA box · Printed structural variant')
page=page.replace('T9 · Stock 330 RPM drive · Two top enclosure screws · Drag to orbit / scroll to zoom · Dimensions and travel remain provisional','T17.2 · Stock strap clamp and drop-in lid · Cutaway shown · Drag to orbit')
page=page.replace('<div class="buttons">','<div class="buttons"><button id="detail">Opener detail</button><button id="endA">End A</button><button id="endB">End B</button>')
page=page.replace('<label>Window linkage angle','<label><input id="detailmode" type="checkbox" checked> Focus on opener</label><p id="limitstate"></p><label>Window linkage angle')
page=page.replace('ASA covers / OFF = exposed metal base','Show full walls')
page=page.replace('<label><input id="cover"', '<label><input id="lid" type="checkbox"> Show lid</label><label><input id="cover"')
page=page.replace('Show carriage metalwork','Show structural ASA parts')
page=page.replace('<p class="note">Direct drivetrain retained.<br>R: one purchased external rear hinge.<br>The spring bears on the metal base. The covers are removable.</p>','<p class="note"><strong>Blue: printed ASA. Silver: stock metal.</strong><br>Stock straight plate above the yoke and T plate below it. Two M4 screws use the outer factory holes to clamp the measured flat leg. A short centered spring pulls the lower aluminum strap upward. The lower anchor is a pair of stock steel grid plates screwed directly to a stock bearing clamp. There are no printed spring posts. All used metal anchor bores are factory holes. No drilled/elongated holes or separate wire hole. The thin lid rests in an open-top recess: no screws, clips, retaining lips or spring hole. Lift it 5 mm, then withdraw sideways. The wheel-end top rail is removed. A stock Waveshare9522 Hall board screws to an unused steel factory hole over a2mm nylon spacer. One M2 screw,large washers and locknut;no pickup glue. Form the sensor leads once to face the magnets. Board dimensions are a conservative envelope;confirm received board layout and adjust before commissioning.</p>')
page=page.replace('<p><a href="comparison.html">Current model view</a> · <a href="parts_list.html">Parts list</a></p>','<p><a href="parts_list.html">Parts list</a> · <a href="../README.md">Design and assembly</a> · <a href="../print/window_opener_ASA_for_printer.zip">Printer ZIP</a></p>')
a=page.index('<p class="note" id="note">');b=page.index('</aside>',a)
page=page[:a]+'''<p class="note" id="note">ASA powered-prototype variant. Digital fit/load screens are separate from physical proof. Keep the existing actual site measurements; roof clearance and endpoint angles for the switch collar remain unconfirmed.</p><hr><p><a href="../cad/transom_t17.FCStd">FreeCAD assembly</a> · <a href="../cad/transom_t17.step">Assembly STEP</a> · <a href="../print/window_opener_ASA_for_printer.zip">All print files</a> · <a href="export_verification.json">Fit/export checks</a> · <a href="load_screen.json">Load screen</a></p>'''+page[b:]
page=page.replace('</style>','[id^="tag"]{display:none!important}</style>')
# The shared builder extracts these exact retained kinematic functions before
# bundling the modern renderer; the legacy per-triangle renderer is never used.
page+='<script>\n'+(R/'viewer/kinematics.mjs').read_text()+'\n</script></html>'
from viewer.build_three import build
build(page,data,R/'output')
print('T17 retained-GPU review built')
