"""Stock limit switch mounting station; endpoint placement is not determined."""
import sys,json
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent.parent;V=A.Vector;doc=A.newDocument('LimitMountFitRevG')
def add(n,s,note):
 assert s.isValid() and s.Volume>0
 o=doc.addObject('PartDesign::Feature',n);o.Shape=s;o.addProperty('App::PropertyString','DesignNote');o.DesignNote=note;return o
mount=Part.read(str(next((R/'cad/vendor').glob('1207-0032*'))))
mount.translate(V(34.8347443231,2.5-6.6659712380,-12.7728347987))
for i,s in enumerate(mount.Solids):add('Stock_mount_'+str(i),s,'1207-0032-0001; original vendor plastic mount and included switch screws; one of a two-pack.')
plate=Part.read(str(R/'cad/vendor/1116-0040-0040.STEP'));plate.translate(V(-16,0,-16));add('Stock_grid_plate',plate,'1116-0040-0040. Only stock factory holes; final attachment to window/frame must be established at actual endpoint.')
# Omron drawing B032-E1: 19.8 x 6.4 x 10.2 mm body, 9.5 mm hole pitch.
# Hole axis is Y; row lies 5.1 mm above body base.
body=Part.makeBox(19.8,6.4,10.2,V(-9.85,6.5,-5.1))
for x in (-4.75,4.75):body=body.cut(Part.makeCylinder(1.175,6.4,V(x,6.5,0),V(0,1,0)))
add('SS_01GL2_body_envelope',body,'Omron SS-01GL2 gold contact switch; envelope from manufacturer drawing, not original switch CAD. Two 2.35 mm holes at 9.5 mm pitch fit included nominal #2 screws. Verify production version.')
# Pins and lever are placement envelopes; use manufacturer actuation travel, not these display shapes.
for x in (-6.4,0,6.4):add('Solder_terminal_'+str(x).replace('-','m').replace('.','p'),Part.makeBox(.5,3.2,3.8,V(x,8.1,-8.9)),'Insulate individual solder terminals.')
add('Roller_lever_envelope',Part.makeBox(14.5,3.2,.3,V(-7,8.1,9.0)),'Illustrative lever position only; roller operating position is 14.5 +/-0.8 mm from switch datum in datasheet.')
add('Roller_envelope',Part.makeCylinder(2.4,3.2,V(7.5,8.1,9.15),V(0,1,0)),'Polyacetal roller; actuation direction and overtravel must be commissioned at real endpoint.')
for x in (-16,16):
 screw=Part.makeCylinder(2,16,V(x,6.5,0),V(0,-1,0)).fuse(Part.makeCylinder(3.5,4,V(x,6.5,0),V(0,1,0)))
 add('M4x16_'+str(x).replace('-','m'),screw,'Shared stock M4 x16 bag. 4 mm mount +2.5 mm plate +1 mm washer +5.2 mm nut envelope.')
 washer=Part.makeCylinder(4,1,V(x,0,0),V(0,-1,0)).cut(Part.makeCylinder(2.15,1,V(x,0,0),V(0,-1,0)))
 add('Washer_'+str(x).replace('-','m'),washer,'2801-0004-0008, 1 mm thick.')
 nut=Part.makeCylinder(4.05,5.2,V(x,-1,0),V(0,-1,0)).cut(Part.makeCylinder(2,5.2,V(x,-1,0),V(0,-1,0)))
 add('Nut_'+str(x).replace('-','m'),nut,'2812-0004-0007 purchased nut; clearance envelope.')
probes=[]
for x in (-16,16):
 p=Part.makeCylinder(1.9,6.4,V(x,.05,0),V(0,1,0));a=p.common(plate);b=p.common(mount.Solids[0]);probes.append((0 if a.isNull() else a.Volume)+(0 if b.isNull() else b.Volume))
# Switch mounting screw shanks pass through body holes; heads sit beyond 12.9 mm front face.
cs=body.common(mount);switch_overlap=0 if cs.isNull() else cs.Volume
report={'status':'Unpositioned stock limit station, build two. Not a verified installed endpoint.','mount_hole_pitch_mm':32,'switch_hole_pitch_mm':9.5,'mounting_hole_probe_overlap_mm3':probes,'switch_to_stock_mount_overlap_mm3':switch_overlap,'all_native_shapes_valid':True}
doc.recompute();doc.saveAs(str(R/'cad/limit_mount_fit.FCStd'));Part.export([o for o in doc.Objects if o.isDerivedFrom('Part::Feature')],str(R/'cad/limit_mount_fit.step'))
s=Part.read(str(R/'cad/limit_mount_fit.step'));report['step_valid']=s.isValid();assert s.isValid();assert max(probes)<.01 and switch_overlap<.01
(R/'output/limit_mount_verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
