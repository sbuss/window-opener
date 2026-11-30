"""Produce the Q05 one-part millimetre flat-cut profile. No bends or fabrication upload."""
from pathlib import Path
import math, json
R=Path(__file__).resolve().parent
pairs=[]
def pair(code,value):pairs.extend((str(code),str(value)))
pair(0,'SECTION');pair(2,'HEADER');pair(9,'$ACADVER');pair(1,'AC1015');pair(9,'$INSUNITS');pair(70,4);pair(0,'ENDSEC')
pair(0,'SECTION');pair(2,'ENTITIES');pair(0,'LWPOLYLINE');pair(8,'CUT');pair(90,8);pair(70,1)
for x,y,b in [(-26,-11,0),(26,-11,math.tan(math.pi/8)),(28,-9,0),(28,9,math.tan(math.pi/8)),(26,11,0),(-26,11,math.tan(math.pi/8)),(-28,9,0),(-28,-9,math.tan(math.pi/8))]:
 pair(10,x);pair(20,y);pair(42,b)
for x in (-22,22):
 pair(0,'CIRCLE');pair(8,'CUT');pair(10,x);pair(20,-5);pair(30,0);pair(40,2.4)
pair(0,'ENDSEC');pair(0,'EOF')
(R/'Q05_keeper_4mm_6061.dxf').write_text('\n'.join(pairs)+'\n')
m=json.loads((R/'manifest.json').read_text())
for p in m['parts']:
 if p['id']=='Q05_keeper':p.update(flat_cut_dxf='Q05_keeper_4mm_6061.dxf',flat_material_thickness_mm=4,flat_units='mm',flat_note='One closed rounded outline plus two circles;alternative to STEP machining,quantityone;plain upperjaw now enterslowergap;fitprovisional')
(R/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
