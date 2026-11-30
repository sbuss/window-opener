"""Independent hinge slot,washer land and specified setup travel checks."""
from pathlib import Path
import sys,json,hashlib,math
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());M=json.loads((R/'machining/manifest.json').read_text());native=R/M['native_file']
po=solve(P,P['nominal_crank_angle_deg']);v=A.Vector(*po['A']);rt=A.Rotation(A.Vector(1,0,0),po['housing_angle_deg']);nom=A.Placement(v-rt.multVec(v),rt)
d=A.openDocument(str(native));parts={}
for ob in d.Objects:
 if 'Role' not in ob.PropertiesList:continue
 s=ob.Shape.copy()
 if ob.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 parts[ob.Label.replace(' ','_')]=s
H=A.Vector(*P['rear_hinge_axis_mm']);rows=[]
for fixed in (False,True):
 name='Rear_bent_hanger' if fixed else 'S_metal_base';plate=parts[name].copy()
 if fixed:plate.rotate(H,A.Vector(1,0,0),3)
 thick=3.175 if fixed else P['base_thickness_mm'];yy=H.y+(9 if fixed else -9);z0=H.z-.3
 for x in (-9,9):
  washer=parts['T_hinge_washer_'+str(fixed)+'_'+str(x)].copy()
  if fixed:washer.rotate(H,A.Vector(1,0,0),3)
  for shift in (-1,0,1):
   # Actual full-diameter shaft is unobstructed over the specified setup range.
   shaft=Part.makeCylinder(2,thick,A.Vector(x+shift,yy,z0),A.Vector(0,0,1))
   overlap=shaft.common(plate).Volume;assert overlap<1e-5,(name,x,shift,overlap)
   ww=washer.copy();ww.translate(A.Vector(shift,0,0));assert ww.common(plate).Volume<1e-5
   # A20um slab directly inside the plate measures actual backing under the washer.
   land=ww.copy();land.translate(A.Vector(0,0,-.02));area=land.common(plate).Volume/.02
   assert area>20,(name,x,shift,area)
   # Neither a tap core nor an oversized countersink:the narrow normal width is4.8mm.
   for side in (-1,1):
    assert plate.isInside(A.Vector(x,yy+side*2.41,z0+thick/2),1e-6,False)
    assert not plate.isInside(A.Vector(x,yy+side*2.39,z0+thick/2),1e-6,False)
   rows.append(dict(part=name,x_mm=x,bolt_offset_x_mm=shift,shaft_overlap_mm3=overlap,washer_backed_area_mm2=area))
# Slot ends stay out of the bend area;location and perimeter are independently
# compared against the source T5 finished metal in local coordinates.
oldM=json.loads((ROOT/'revisions/rev-t5-supplier-fit/machining/manifest.json').read_text())
removed=[]
for row,old in zip(M['parts'],oldM['parts']):
 q=Part.read(str(R/'machining'/row['finished_reference']));prior=Part.read(str(ROOT/'revisions/rev-t5-supplier-fit/machining'/old['finished_reference']))
 extra=q.cut(prior).Volume;missing=prior.cut(q).Volume
 assert extra<1e-5
 expected=2*2*4.8*row['thickness_mm'] if row['id'] in ('S01_base','S02_rear_hanger') else 0
 assert abs(missing-expected)<.001,(row['id'],missing,expected)
 removed.append(dict(part=row['id'],added_volume_mm3=extra,removed_volume_mm3=missing,expected_slot_extension_volume_mm3=expected))
# Nominal nut tip projection includes the new0.8mm washers.
projection=[20-4-t-.8-3.2 for t in (3.175,P['base_thickness_mm'])];assert min(projection)>1.4
assert len(M['parts'][0]['tapped_holes'])==2 and all(q['axis']==[0,1,0] for q in M['parts'][0]['tapped_holes'])
assert hashlib.sha256((ROOT/'revisions/rev-t5-supplier-fit/cad/transom_hybrid_rev_t5.FCStd').read_bytes()).hexdigest()=='7c990f112942358cae9b75479f58d43897bef9cff9df006cb5379ef2b9580e08'
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=True,slot_width_mm=4.8,slot_length_mm=6.8,setup_offset_x_mm=[-1,1],normal_M4_diametral_clearance_after_0p127mm_diameter_budget_mm=4.8-.127-4,washer='WF4SS,9OD4.3ID0.8mm',interfaces=rows,metal_change_comparison=removed,minimum_nominal_screw_projection_mm=min(projection),diagnostic_whole_chassis_shift_rejected=True,diagnostic_report='research/whole_chassis_offset_failure.json',hinge_taps=0,cover_taps=2,adjustment_mode="Translate complete hinge along its pin;drive/chassis stays at nominalX",physical_validation=False,limits=['Slots provide setup adjustment only;both leaves must be tightened before running.','Move both hinge leaves together alongX for pattern fit;keep the chassis at nominal wheel/spring alignment. Opposing leaf offsets are not an approved chassis travel range.','Washer backing area and shank clearance are nominal geometry screens,not a certified slip/preload or fastener capacity test.','Real stock hinge hole pattern and countersunk head seating remain receipt checks.'])
(R/'output/hinge_slot_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('interfaces','metal_change_comparison')},indent=2))
