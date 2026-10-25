from pathlib import Path
import html,json
R=Path(__file__).resolve().parent
style='text{font:17px system-ui;fill:#263c43}.small{font-size:14px}.title{font-size:28px;font-weight:700}.box{fill:white;stroke:#698086;stroke-width:2}.sig{fill:none;stroke:#27788b;stroke-width:3}.pwr{fill:none;stroke:#b46b3e;stroke-width:4}'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 860"><style>{style}</style><rect width="1180" height="860" fill="#f5f4ee"/><text x="28" y="40" class="title">M4.1 · Select OPEN or CLOSE and let go</text><text x="28" y="70">Wall electronics stay shaded · OFF and selected NC limit gate enable electrically</text>']
def box(x,y,w,h,lines):
 a.append(f'<rect class="box" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>')
 for i,t in enumerate(lines):a.append(f'<text x="{x+14}" y="{y+28+25*i}"'+(' class="small"' if i else '')+'>'+html.escape(t)+'</text>')
box(28,105,230,105,['12 V / 5 A supply','721A jack → 5 A fuse','470 µF + TVS at driver'])
box(880,105,265,175,['DRV8874 / Pololu 4035','VIN from fuse; OUT1/2 to motor','PMODE = GND · IMODE = GND','SLEEP = regulated 5 V','PH from QT Py · EN from gate','VREF factory network retained'])
box(28,255,230,110,['L7805CV · regulated 5 V','330 nF IN · 100 nF OUT','Parallel 1.5k / 2.2k minimum load','Schottky → QT Py 5V'])
box(28,415,230,105,['Maintained gold SPDT','OPEN – OFF – CLOSE','COM = regulated 5 V'])
box(345,410,235,75,['OPEN endpoint · COM / NC','OPEN → NC loop → return'])
box(345,535,235,75,['CLOSE endpoint · COM / NC','CLOSE → NC loop → return'])
box(650,410,230,100,['Diode OR · D1 and D2','Anodes: two NC returns','Banded ends: HARD_PERMIT'])
box(920,410,225,100,['SN74HCT08 gate 1','pin1: HARD_PERMIT','pin2: MCU_RUN → pin3: EN'])
box(345,650,535,135,['QT Py RP2040 · CircuitPython firmware','Reads command/loop nodes + buffered current/NTC + FAULT','TX → RUN · RX → PH · SCK ← FAULT with 3.3 V pullup','40 s timeout · latched jam/fault · OFF acknowledgement','1 s watchdog · no selected-switch restart after reset'])
a += ['<path class="pwr" d="M258 145H880M290 145V290H258"/>','<path class="sig" d="M140 365V415M258 450H345M258 490H300V575H345M580 450H650M580 575H620V485H650M880 450H920M1033 410V280"/>','<path class="sig" d="M880 690H900V485H920"/>','<path class="sig" d="M880 740H1160V230H1145"/>','<text x="280" y="390" class="small">Two 16 AWG motor leads + four 22 AWG limit-loop leads in existing conduit</text>','<text x="28" y="820" class="small">3.9k pulldowns: RUN, PH, HARD_PERMIT. 5V inputs need dividers. See NETLIST for exact pins and passive values.</text>','<text x="28" y="844" class="small">Overview only: common ground, sensing dividers, decoupling and unused-pin wiring are defined in NETLIST.md.</text></svg>']
(R/'wiring.svg').write_text(''.join(a))

import runpy,shutil
runpy.run_path(str(R/'build_assembly.py'),run_name='__main__')
shutil.copyfile(R/'assembly_map.svg',R/'board_placement.svg')
wall=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 700"><style>{style}</style><rect width="1100" height="700" fill="#f5f4ee"/><text x="35" y="40" class="title">M4.1 · Wall-box fit and service space</text><text x="35" y="70">Existing1591DBK · conservative130 × 60 × 40mm working volume</text><g transform="translate(70,110) scale(7)"><rect width="130" height="60" fill="white" stroke="#263c43" stroke-width=".3"/>']
for name,x,y,w,h,color in [('Stock1609',2,4,81.28,50.8,'#d1dfd9'),('Fuse',90,0,40,26,'#e5d2b4'),('Toggle',90,32,22,22,'#c5d4df'),('Conduit',113,32,17,22,'#c5d4df')]:wall.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" stroke="#6d8285" stroke-width=".2"/><text x="{x+1}" y="{y+4}" style="font-size:2px">{name}</text>')
wall+=['<rect x="0" y="22" width="25" height="16" fill="none" stroke="#b46b3e" stroke-width=".4" stroke-dasharray="1 1"/><text x="1" y="27" style="font-size:2px">Jack above</text></g><text x="35" y="575">Jack overlaps the low QT Py region in plan only: jack envelope z=26..40mm; board parts below20mm.</text><text x="35" y="605">Board standoff4.8mm. Tall regulator and capacitor are beyond the jack footprint; lid clearance≥8mm.</text><text x="35" y="635">Mount-board holes:73.66mm apart. Keep solder/wire layering within4.8mm below the board.</text><text x="35" y="665">Dimensioned placement, not a predrilled stock enclosure. Drill after marking these datums on the received box.</text></svg>']
(R/'wall_box_layout.svg').write_text(''.join(wall))
