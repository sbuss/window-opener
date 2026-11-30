"""Check housing-clamp envelope continuity and mounting-face contact on saved CAD."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,P['nominal_crank_angle_deg']);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(R/'cad/transom_value_rev_p.FCStd'));q={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('follower','adapter','spring','housing'):s.Placement=nom.inverse().multiply(s.Placement)
 q[o.Label.replace(' ','_')]=s
checks=[]
for z in (-145,-40):
 clamp=q['Direct_pipe_clamp_'+str(z)];liner=q['Direct_pipe_liner_'+str(z)];backbone=q['Custom_fixed_backbone']
 assert clamp.isValid() and len(clamp.Solids)==1,(z,'Disconnected schematic clamp pieces')
 gap=clamp.distToShape(backbone)[0];liner_gap=clamp.distToShape(liner)[0]
 assert gap<1e-6 and liner_gap<1e-6,(z,gap,liner_gap)
 seat=Part.Face(Part.Wire(Part.makeCircle(7,V(0,-35,z),V(0,1,0)))).cut(Part.Face(Part.Wire(Part.makeCircle(5,V(0,-35,z),V(0,1,0)))))
 faces=[f for f in backbone.Faces if type(f.Surface).__name__=='Plane' and abs(f.CenterOfMass.y+35)<1e-6]
 area=sum(f.common(seat).Area for f in faces)
 assert area>75,(z,area)
 # Root continuity is checked within one stock component, not only between named parts.
 # The continuous envelope is deliberately approximate, not a vendor-certified weld.
 checks.append(dict(station_z_mm=z,connected_solids=len(clamp.Solids),boss_to_backbone_gap_mm=gap,band_to_liner_gap_mm=liner_gap,backbone_seating_area_mm2=area))
report=dict(pass_all=True,checks=checks,previous_band_to_boss_gap_mm=1.312674894097,manufacturer_connection='Factory-welded3/8-inch cap nut',geometry_status='Schematic assembled envelope, NOT manufacturer CAD',unverified=['35mm center-to-mounting-face offset','boss shape and usable thread depth','closure webs/hinge and screw envelope','grip, factory weld and mount capacity'],manufacturing_release=False,physical_validation=False)
(R/'output/clamp_connectivity_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
