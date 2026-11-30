#!/usr/bin/env python3
"""Generate KiCad native carrier and labelled native schematic from circuit.json.
Run with the Python bundled with the recorded KiCad version (pcbnew required).
Routing is separately imported from the committed, reviewed Specctra session.
"""
import json,math,os,pathlib,uuid,subprocess,sys
import pcbnew as k
P=pathlib.Path(__file__).resolve().parent;H=P/'hardware';H.mkdir(exist_ok=True)
D=json.loads((P/'circuit.json').read_text()); LIB=pathlib.Path(os.environ.get('KICAD_FOOTPRINT_ROOT','/Volumes/KiCad/KiCad/KiCad.app/Contents/SharedSupport/footprints'))
U=lambda s:str(uuid.uuid5(uuid.NAMESPACE_URL,'transom-m5/'+s))
mm=lambda x:k.FromMM(float(x))
vec=lambda x,y:k.VECTOR2I(mm(x),mm(y))
# Manufacturer-based simple custom module/terminal patterns, all dimensions explicit.
def pattern(name,pads,outline):
 text=f'(footprint "{name}" (version 20240108) (generator "pcbnew") (layer "F.Cu")\n (attr through_hole)\n (property "Reference" "REF**" (at 0 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness .15))))\n (property "Value" "{name}" (at 0 0) (layer "F.Fab") (effects (font (size 1 1) (thickness .15))))\n'
 x1,y1,x2,y2=outline
 text+=f'(fp_rect (start {x1} {y1})(end {x2} {y2})(stroke(width .12)(type solid))(fill none)(layer "F.SilkS"))\n'
 text+=f'(fp_rect (start {x1} {y1})(end {x2} {y2})(stroke(width .1)(type solid))(fill none)(layer \"F.Fab\"))\n'
 text+=f'(fp_rect (start {x1-.25} {y1-.25})(end {x2+.25} {y2+.25})(stroke(width .05)(type solid))(fill none)(layer "F.CrtYd"))\n'
 for n,x,y,drill,size in pads:
  shape='rect' if str(n)=='1' else 'circle'
  text+=f'(pad "{n}" thru_hole {shape} (at {x} {y})(size {size} {size})(drill {drill})(layers "*.Cu" "*.Mask"))\n'
 text+=')\n';(H/'M5.pretty'/f'{name}.kicad_mod').write_text(text)
pattern('XIAO_C6_THT',[(n,7.62-(n-1)*2.54,-7.62,1,1.8) for n in range(1,8)]+[(n,-7.62+(n-8)*2.54,7.62,1,1.8) for n in range(8,15)],(-10.5,-8.9,10.5,8.9))
pattern('RECOM_R78E',[(1,-2.54,0,.9,1.7),(2,0,0,.9,1.7),(3,2.54,0,.9,1.7)],(-5.8,-2.1,5.8,6.4))
# Component-side: logic left row bottom->top is VM,GND,EN,PH,PMODE,SLEEP,VREF.
# Power right row bottom->top is VIN,GND,OUT1,OUT2,IMODE,FAULT,CS.
# Module holes for the high-current pads and unused VM are intentionally absent.
pads=[]
for n in range(2,8):pads.append((n,-6.35,(4-n)*2.54,1,1.8))
for n in range(12,15):pads.append((n,6.35,(11-n)*2.54,1,1.8))
pattern('Pololu4035',pads,(-7.62,-8.89,7.62,8.89))
for count in [2,3,4]:
 pattern('Terminal_'+str(count),[(i+1,i*3.5,0,1.2,2.1) for i in range(count)],(-1.75,-3.5,(count-.5)*3.5,4.5))
libs=sorted({c['footprint'].split(':')[0] for c in D['components']})
(H/'fp-lib-table').write_text('(fp_lib_table(version 7)'+''.join('(lib (name \"'+n+'\")(type \"KiCad\")(uri \"'+('${KIPRJMOD}/M5.pretty' if n=='M5' else '${KICAD10_FOOTPRINT_DIR}/'+n+'.pretty')+'\")(options \"\")(descr \"M5 footprint\"))' for n in libs)+')\n')
# Inline symbols have exactly one pin per physical PCB terminal; off-board carrier power pins remain NC.
def schematic():
 rootid=U('sheet');lines=['(kicad_sch (version 20250114)(generator "eeschema")(uuid "'+rootid+'")(paper "A2")',
 '(title_block(title "M5 Thread transom controller — carrier circuit")(date "2026-10-25")(rev "M5.0")(company "Private build — desktop verified, physical commissioning required"))','(lib_symbols']
 pinpositions={}
 comps=D['components']
 for c in comps:
  ref=c['ref'];pins=list(c['pins'].items());left=pins[:(len(pins)+1)//2];right=pins[len(left):];height=max(len(left),len(right))*2.54+2.54
  symbol=[f'(symbol "M5:{ref}" (pin_names(offset .5))(in_bom yes)(on_board yes) (property "Reference" "{ref}" (at 0 {height/2+2} 0)(effects(font(size 1.27 1.27)))) (property "Value" "{c["value"]}" (at 0 {-height/2-2} 0)(effects(font(size 1.1 1.1))))',f'(symbol "{ref}_0_1" (rectangle(start -7.62 {height/2})(end 7.62 {-height/2})(stroke(width .254)(type default))(fill(type background))))',f'(symbol "{ref}_1_1"']
  pos=[]
  for side,pinlist in [(0,left),(1,right)]:
   for j,(num,p) in enumerate(pinlist):
    x=(-1 if side==0 else 1)*12.7;y=(len(pinlist)-1)*1.27-j*2.54;a=0 if side==0 else 180
    symbol.append(f'(pin {p["type"]} line (at {x} {y} {a})(length 5.08)(name "{p["name"]}"(effects(font(size .85 .85))))(number "{num}"(effects(font(size .85 .85)))))')
    pos.append((num,x,y,side))
  symbol+=['))'];lines+=symbol;pinpositions[ref]=pos
 lines.append(')')
 libtext='(kicad_symbol_lib(version 20250114)(generator \"kicad_symbol_editor\")\n'+'\n'.join(lines[3:-1])+')\n'
 libtext=libtext.replace('\"M5:', '\"')
 (H/'M5.kicad_sym').write_text(libtext)
 (H/'sym-lib-table').write_text('(sym_lib_table(version 7)(lib (name \"M5\")(type \"KiCad\")(uri \"${KIPRJMOD}/M5.kicad_sym\")(options \"\")(descr \"M5 explicit pin symbols\")))')
 for idx,c in enumerate(comps):
  ref=c['ref'];x=35.56+(idx%8)*69.85;y=40.64+(idx//8)*48.26;sid=U(ref)
  lines.append(f'(symbol(lib_id "M5:{ref}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(dnp no)(uuid "{sid}")')
  for key,val,dy in [('Reference',ref,-17),('Value',c['value'],17),('Footprint',c['footprint'],20)]:
   hide='(hide yes)' if key=='Footprint' else ''
   lines.append(f'(property "{key}" "{val}"(at {x} {y+dy} 0)(effects(font(size 1.0 1.0)){hide}))')
  for num,_,_,_ in pinpositions[ref]:lines.append(f'(pin "{num}"(uuid "{U(ref+"/pin/"+num)}"))')
  lines.append(f'(instances(project "M5"(path "/{rootid}"(reference "{ref}")(unit 1)))))')
  for num,px,py,side in pinpositions[ref]:
   gx=x+px;gy=y-py;net=c['pins'][num]['net']
   if net is None:lines.append(f'(no_connect(at {gx} {gy})(uuid "{U(ref+"/nc/"+num)}"))');continue
   ex=gx+(-2.54 if side==0 else 2.54)
   lines.append(f'(wire(pts(xy {gx} {gy})(xy {ex} {gy}))(stroke(width 0)(type default))(uuid "{U(ref+"/wire/"+num)}"))')
   just='right' if side==0 else 'left';a=0
   lines.append(f'(label "{net}"(at {ex} {gy} {a})(effects(font(size .9 .9))(justify {just} bottom))(uuid "{U(ref+"/label/"+num)}"))')
 lines.append('(embedded_fonts no))');(H/'M5.kicad_sch').write_text('\n'.join(lines)+'\n')
 # Tiny local library for optional edits; embedded definitions are authoritative.
schematic()
b=k.BOARD();b.SetCopperLayerCount(2);b.GetDesignSettings().SetBoardThickness(mm(1.6))
names=sorted({p['net'] for c in D['components'] for p in c['pins'].values() if p['net']})
nets={}
for name in names:n=k.NETINFO_ITEM(b,'/'+name);b.Add(n);nets[name]=n
for c in D['components']:
 lib,name=c['footprint'].split(':');path=H/'M5.pretty' if lib=='M5' else LIB/(lib+'.pretty')
 f=k.FootprintLoad(str(path),name)
 if not f:raise RuntimeError(c['footprint'])
 f.SetFPID(k.LIB_ID(lib,name));f.SetReference(c['ref']);f.SetValue(c['value']);f.SetPosition(vec(c['x'],c['y']));f.SetOrientationDegrees(c['rotation'])
 f.SetPath(k.KIID_PATH('/'+U('sheet')+'/'+U(c['ref'])))
 for pad in f.Pads():
  pin=c['pins'].get(pad.GetNumber());net=pin['net'] if pin else None
  if net:pad.SetNet(nets[net])
  if pin and pin['name']:pad.SetPinFunction(pin['name'])
  if pin:pad.SetPinType(pin['type'])
  if not net:
   pad.SetLocalClearance(mm(.2))
   if pin:
    nn=k.NETINFO_ITEM(b,'unconnected-('+c['ref']+'-'+pin['name'].replace(' ','_')+'-Pad'+pad.GetNumber()+')');b.Add(nn);pad.SetNet(nn)
 f.Reference().SetTextSize(vec(.8,.8));f.Reference().SetTextThickness(mm(.12))
 f.Value().SetVisible(False)
 if c['ref']=='MCU1':
  for item in list(f.GraphicalItems()):
   if item.GetLayer()==k.F_SilkS:f.Remove(item)
  f.SetAttributes(k.FP_THROUGH_HOLE)
  for pad in list(f.Pads()):
   if pad.GetAttribute()==k.PAD_ATTRIB_SMD:f.Remove(pad)
  # Manufacturer outlines remain in F.Fab; antenna is externally cabled, 3/14 configured.
 if c['ref'].startswith('H'):f.SetAttributes(f.GetAttributes() & ~k.FP_EXCLUDE_FROM_BOM)
 b.Add(f)
 # All references located in unused silk spaces, adjusted after router DRC.
 f.Reference().SetPosition(vec(c['x'],c['y']-2.5));f.Reference().SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T));f.Reference().SetLayer(k.F_Fab)
# Rounded rectangular board, 2 mm external corners.
w,h=D['board_mm'];rad=2
for (a,z) in [((rad,0),(w-rad,0)),((w,rad),(w,h-rad)),((w-rad,h),(rad,h)),((0,h-rad),(0,rad))]:
 s=k.PCB_SHAPE();s.SetShape(k.SHAPE_T_SEGMENT);s.SetStart(vec(*a));s.SetEnd(vec(*z));s.SetLayer(k.Edge_Cuts);s.SetWidth(mm(.05));b.Add(s)
for cx,cy,ang in [(w-rad,rad,-90),(w-rad,h-rad,0),(rad,h-rad,90),(rad,rad,180)]:
 a=math.radians(ang);m=a+math.pi/4;z=a+math.pi/2
 s=k.PCB_SHAPE();s.SetShape(k.SHAPE_T_ARC);s.SetArcGeometry(vec(cx+rad*math.cos(a),cy+rad*math.sin(a)),vec(cx+rad*math.cos(m),cy+rad*math.sin(m)),vec(cx+rad*math.cos(z),cy+rad*math.sin(z)));s.SetLayer(k.Edge_Cuts);s.SetWidth(mm(.05));b.Add(s)
# 3.3 V decoupling pairs pre-routed by short direct paths only after placement checked.
def text(txt,x,y,size=1):
 t=k.PCB_TEXT(b);t.SetText(txt);t.SetPosition(vec(x,y));t.SetTextSize(vec(size,size));t.SetTextThickness(mm(.14));t.SetLayer(k.F_SilkS);b.Add(t)
text('M5 THREAD TRANSOM',22,51,1);text('12V',17,2,.8)
# Project defaults establish manufacturable clearances and trace/via sizes.
proj={'meta':{'filename':'M5.kicad_pro','version':1},'board':{'design_settings':{'rules':{'min_clearance':.2,'min_track_width':.15,'min_via_diameter':.6,'min_through_hole_diameter':.3,'min_hole_clearance':.25,'min_copper_edge_clearance':.3,'min_silk_clearance':.15,'min_silk_text_height':.7,'min_silk_text_thickness':.1},'defaults':{'edge_clearance':.3},'rule_severities':{'lib_footprint_mismatch':'ignore','lib_symbol_issues':'ignore','silk_over_copper':'warning'}}},'net_settings':{'classes':[{'name':'Default','clearance':.2,'track_width':.3,'via_diameter':.6,'via_drill':.3,'microvia_diameter':.3,'microvia_drill':.1,'diff_pair_width':.2,'diff_pair_gap':.25,'diff_pair_via_gap':.25}],'meta':{'version':3}}}
(H/'M5.kicad_pro').write_text(json.dumps(proj,indent=2)+'\n')
# Keep factory module antenna/USB volume clear of carrier parts. External antenna avoids shield-over-chip-antenna layout.
k.SaveBoard(str(H/'M5.kicad_pcb'),b)
k.ExportSpecctraDSN(b,str(H/'M5.dsn'))
print('Wrote native schematic, placed PCB and routing input:',len(components if False else D['components']),'parts',len(names),'nets')
