from pathlib import Path
import html,json
R=Path(__file__).resolve().parent
style='text{font:17px system-ui;fill:#263c43}.small{font-size:14px}.title{font-size:28px;font-weight:700}.box{fill:white;stroke:#698086;stroke-width:2}.sig{fill:none;stroke:#27788b;stroke-width:3}.pwr{fill:none;stroke:#b46b3e;stroke-width:4}'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 860"><style>{style}</style><rect width="1180" height="860" fill="#f5f4ee"/><text x="28" y="40" class="title">M4 · Select OPEN or CLOSE and let go</text><text x="28" y="70">Wall electronics stay shaded · OFF and selected NC limit gate enable electrically</text>']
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
box(345,650,535,135,['QT Py RP2040 · CircuitPython firmware','Reads four divided command/loop nodes + filtered CS + NTC + FAULT','TX → RUN · RX → PH · SCK ← FAULT with 3.3 V pullup','40 s timeout · latched jam/fault · OFF acknowledgement','1 s watchdog · no selected-switch restart after reset'])
a += ['<path class="pwr" d="M258 145H880M290 145V290H258"/>','<path class="sig" d="M140 365V415M258 450H345M258 490H300V575H345M580 450H650M580 575H620V485H650M880 450H920M1033 410V280"/>','<path class="sig" d="M880 690H900V485H920"/>','<path class="sig" d="M880 740H1160V230H1145"/>','<text x="280" y="390" class="small">Two 16 AWG motor leads + four 22 AWG limit-loop leads in existing conduit</text>','<text x="28" y="820" class="small">3.9k pulldowns: RUN, PH, HARD_PERMIT. 5V inputs need dividers. See NETLIST for exact pins and passive values.</text>','<text x="28" y="844" class="small">Overview only: common ground, sensing dividers, decoupling and unused-pin wiring are defined in NETLIST.md.</text></svg>']
(R/'wiring.svg').write_text(''.join(a))
# Existing wall-box service pockets are retained. Detail the contents of its PCB pocket.
parts=[dict(name='QT Py including loose-header footprint',x=2,y=2,w=22,h=18,z=2,d=10),dict(name='DRV8874 and insulated NTC',x=29,y=2,w=16,h=18,z=2,d=13),dict(name='HCT DIP-14 and solder footprint',x=2,y=25,w=22,h=13,z=2,d=8),dict(name='TO-220 upright regulator',x=29,y=26,w=11,h=5,z=2,d=23),dict(name='470uF bulk capacitor',x=43,y=32,w=10,h=10,z=2,d=21)]
(R/'placement.json').write_text(json.dumps(dict(board_mm=[55,44],board_component_height_mm=28,parts=parts,passive_wiring_corridors='24–28mm central column;20–24mm center row;right-lower component gaps. Axial resistors may stand upright. Keep mounting holes and underside strip cuts clear.',pin_routing_is_not_a_manufactured_PCB=True),indent=2)+'\n')
boxplan=(R.parent/'manual-m3/wall_box_layout.svg').read_text().replace('M3 wall control box / placement plan','M4 wall control box / placement plan').replace('1 PCB + driver','1 PCB + QT Py / driver / gate')
(R/'wall_box_layout.svg').write_text(boxplan)
b=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 580"><style>{style}</style><rect width="900" height="580" fill="#f5f4ee"/><text x="30" y="42" class="title">M4 · Quarter-proto placement</text><text x="30" y="72">55 × 44 mm · component / service space, not copper routing</text><g transform="translate(80,110) scale(7)"><rect width="55" height="44" fill="white" stroke="#263c43" stroke-width=".3"/>']
for i,p in enumerate(parts):b.append(f'<rect x="{p["x"]}" y="{p["y"]}" width="{p["w"]}" height="{p["h"]}" fill="'+['#c6dcd5','#c2d1de','#e1d8b6','#d7c7c4','#c6d3ae'][i]+'" stroke="#536e73" stroke-width=".2"/><text x="'+str(p['x']+1)+'" y="'+str(p['y']+4)+'" style="font-size:2.8px">'+str(i+1)+'</text>')
b+=['</g>','<text x="510" y="145">1 QT Py RP2040</text><text x="510" y="178">2 DRV8874 + insulated bead</text><text x="510" y="211">3 HCT AND gate DIP-14</text><text x="510" y="244">4 L7805CV upright</text><text x="510" y="277">5 Bulk capacitor</text>','<text x="30" y="470" class="small">Keep analog filter leads short; isolate every named copper net. Use wire bridges for crossing nets.</text>','<text x="30" y="502" class="small">Resistors/caps use open corridors. No motor power through proto strips. Keep mounting copper clear.</text>','<text x="30" y="534" class="small">QT Py USB faces left. Component height budget 28 mm. Actual solder routing and dry fit remain bench work.</text></svg>']
(R/'board_placement.svg').write_text(''.join(b))
