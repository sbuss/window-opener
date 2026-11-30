"""System diagram and review page;one source for physical/electrical placement."""
from pathlib import Path
import html,json
R=Path(__file__).resolve().parents[2];C=R.parents[1]/'controls/rev-c'
heat=json.loads((C/'sizing_results.json').read_text())
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="690" viewBox="0 0 1200 690">',
'''<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="none" stroke="#256c78" stroke-width="1.5"/></marker></defs>
<rect width="1200" height="690" fill="#f7f6f0"/>
<style>text{font-family:Arial,sans-serif;fill:#203943}.title{font-size:30px;font-weight:bold}.head{font-size:20px;font-weight:bold}.copy{font-size:16px}.small{font-size:14px}.wire{fill:none;stroke:#256c78;stroke-width:3;marker-end:url(#arrow)}</style>
<text x="38" y="48" class="title">One system. One entry at the motor.</text>
<text x="38" y="78" class="copy">Q17 / control architecture C   •   All project wiring is low voltage</text>
''']
def card(x,y,w,h,title,lines,color='#e2ebeb'):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{color}" stroke="#9aaeb0"/>')
    svg.append(f'<text x="{x+20}" y="{y+32}" class="head">{html.escape(title)}</text>')
    for i,line in enumerate(lines):svg.append(f'<text x="{x+20}" y="{y+62+i*25}" class="copy">{html.escape(line)}</text>')
card(38,130,310,224,'Shaded wall control station',[
    'OPEN • STOP • CLOSE buttons','ESP32 + current sensor + driver','Hard limits + watchdog stop chain',
    'Controller-temperature sensor','Plastic box keeps Wi-Fi usable','Guarded ARM inside; Auto via HA'])
card(478,142,260,142,'Fixed passive junction',[
    'Main run: ten insulated wires','Branches to frame limit switches','Five wires continue to motor'])
card(868,130,294,224,'Moving metal housing',[
    'Motor, tire, bearings and springs','Motor-case temperature sensor','One stock conduit fitting',
    'Closed outside sidewalls','No logic board or radio here'])
card(478,350,260,105,'Two physical end stops',[
    'OPEN and CLOSED / NC + NO','Sense actual linkage travel'],'#eee9da')
card(38,432,310,105,'Room-air sensor',[
    'Shaded, ventilated; short cable','Away from motor and PCB heat'],'#eee9da')
card(478,524,260,117,'Home Assistant kit',[
    '75°F open / 70°F close','Or schedule / free-cooling mode','Manual commands disable Auto'])
card(868,524,294,117,'Google Home',[
    '“Open the transom”','Home Assistant Google bridge','Voice uses cloud; wall stays local'])
svg += ['<path class="wire" d="M348 238H478"/>',
        '<text x="365" y="225" class="small">Main conduit</text>',
        '<path class="wire" d="M738 214C795 214 797 264 868 264"/>',
        '<text x="759" y="194" class="small">Flexible loop</text>',
        '<text x="759" y="305" class="small">R75 mm bend</text>',
        '<path class="wire" d="M608 284V350"/>',
        '<path class="wire" d="M193 432V354"/>',
        '<path class="wire" d="M478 575H395V395H193V354"/>',
        '<text x="309" y="390" class="small">Local Wi-Fi / ESPHome</text>',
        '<path class="wire" d="M868 580H738"/>',
        '<text x="767" y="565" class="small">Voice bridge</text>',
        '<text x="38" y="592" class="small">12V supply at a cooler indoor outlet.</text>',
        '<text x="38" y="615" class="small">Motor protection runs locally, without Wi-Fi.</text>',
        '<text x="38" y="661" class="small">Design and calculated checks: not a fabricated PCB, flashed controller or physical hot-operation qualification.</text>',
        '</svg>']
svg=''.join(svg);(R/'output/system_design.svg').write_text(svg);(C/'system_design.svg').write_text(svg)
page='''<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Transom Q17 system</title><style>body{font:17px/1.6 system-ui;background:#f7f6f0;color:#203943;max-width:1200px;margin:30px auto;padding:0 20px}img{width:100%;height:auto}a{color:#256c78}p{max-width:950px}table{border-collapse:collapse}td,th{padding:12px;border-bottom:1px solid #b7c4c3;text-align:left}</style><p><a href="comparison.html">3D comparison</a> · <a href="parts_list.html">Purchase list</a> · <a href="/controls/rev-c/SYSTEM_DESIGN.md">Full system design</a> · <a href="/controls/rev-c/wiring.csv">Wiring schedule</a></p><img src="system_design.svg" alt="Wall ESP32 controller connects through one conduit and a fixed limit junction to the motor housing;Home Assistant connects Google Home and temperature automation."><p>The controller lives at the wall. The moving housing stays compact, and the Wi-Fi antenna stays outside metal. There are three distinct temperature measurements: room air, motor case, and controller protection.</p><table><tr><th>Control</th><th>Behavior</th></tr><tr><td>Wall or voice</td><td>Open / Close / Stop. Manual commands disable Auto until explicitly re-enabled.</td></tr><tr><td>Indoor temperature</td><td>Open above75°F;close below70°F,with2-minute persistence and10-minute automatic cooldown.</td></tr><tr><td>Free cooling</td><td>Indoor demand,plus fresh outdoor air55–85°F and at least3°F cooler;stop admitting warmer air.</td></tr><tr><td>Schedule</td><td>Your Home Assistant Schedule helper;no arbitrary times preselected.</td></tr></table><p>Calculated at122°F room ambient,the selected wall box reaches about157°F internal air in the pessimistic budget. A small sealed switch-size box fails that same comparison. This is a sensitivity calculation,not a hot-soak test. The board adapter and PCB are not yet manufactured or flashed.</p></html>'''
(R/'output/system_review.html').write_text(page)
