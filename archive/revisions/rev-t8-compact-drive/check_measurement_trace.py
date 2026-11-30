"""Measure current native faces and compare fabrication solids to prior Git milestone."""
from pathlib import Path
import json,hashlib,subprocess,tempfile
R=Path(__file__).resolve().parent
s=(R/'check_mount_alignment.py').read_text();exec(s[:s.index("F=P['floor_inside_y_mm']")])
rows=[]
def check(name,value,target,tol=1e-5):
 assert abs(value-target)<=tol,(name,value,target)
 rows.append(dict(feature=name,native_mm=value,reference_mm=target,tolerance_for_numeric_check_mm=tol))
pul=parts['Existing_pulley'];yoke=parts['Existing_cover_flange_-1'];keeper=parts['Front_capture_keeper'];tube=parts['Operator_tube']
check('pulley outside diameter',pul.BoundBox.XLength,126)
check('pulley overall width',pul.BoundBox.ZLength,23.62)
check('bare tube outside diameter',tube.BoundBox.XLength,27)
check('C-yoke strip width',yoke.BoundBox.XLength,16.51)
flat=[f for f in yoke.Faces if f.BoundBox.YLength<1e-6 and abs(f.BoundBox.YMin+26.85)<1e-5][0].BoundBox
check('lower leg top below tube axis',-flat.YMin,26.85)
check('lower leg thickness',flat.YMin-yoke.BoundBox.YMin,4.48)
check('lower leg straight land',flat.ZLength,28)
check('keeper footprint along tube',keeper.BoundBox.ZLength,22)
check('keeper rear land margin',keeper.BoundBox.ZMin-flat.ZMin,1)
check('keeper front land margin',flat.ZMax-keeper.BoundBox.ZMax,5)
# Actual cylindrical lip faces end at +/-4.965: the groove mouth between them.
lips=[f.BoundBox for f in pul.Faces if type(f.Surface).__name__=='Cylinder' and abs(f.Surface.Radius-63)<1e-5]
neg=[b.ZMax for b in lips if b.ZMax<0];pos=[b.ZMin for b in lips if b.ZMin>0]
check('groove mouth between outer lips',min(pos)-max(neg),9.93)
# 25mm refers to yoke station, not the center of asymmetric straight land.
check('yoke station from tube-side flared lip',-P['c_yoke_center_z_mm']-23.62/2,25) if 'c_yoke_center_z_mm' in P else check('yoke station from tube-side flared lip',-P['front_capture_z_mm']-23.62/2,25)
check('clear tube start from tube-side lip',-P['clear_rear_tube_start_z_mm']-23.62/2,90)
check('rear U-bolt center inside clear tube',P['clear_rear_tube_start_z_mm']-P['rear_clamp_station_z_mm'],61.69)
check('stock axle length',parts['Stock_6mm_D_shaft'].BoundBox.ZLength,60)
check('stock tire width',parts['Stealth_tire'].BoundBox.ZLength,25.4)
check('stock tire outside diameter',parts['Stealth_tire'].BoundBox.XLength,50.8)
check('stock coupler length',parts['Flexible_6_to_6_coupler'].BoundBox.ZLength,25)
# Compare actual solids rather than regenerated STEP header bytes.
old=json.loads((R/'research/pre_audit_geometry_hashes.json').read_text());comparisons=[]
with tempfile.TemporaryDirectory() as td:
 for relative in old['files']:
  p=R/relative
  prior=subprocess.check_output(['git','show',old['git_milestone']+':'+str(p.relative_to(ROOT))],cwd=ROOT)
  if p.suffix=='.dxf':
   assert prior==p.read_bytes(),relative
   comparisons.append(dict(file=relative,identical_bytes=True));continue
  temp=Path(td)/p.name;temp.write_bytes(prior)
  a=Part.read(str(temp));b=Part.read(str(p))
  delta=a.cut(b).Volume+b.cut(a).Volume
  assert delta<1e-4,(relative,delta)
  comparisons.append(dict(file=relative,symmetric_difference_mm3=delta,unchanged_geometry=True))
report=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),pass_all=True,measurements=rows,fabrication_comparison=comparisons,all_custom_cut_geometry_unchanged=True,context_proxy_notes=['34.7mm attachment region is represented by35.78mm obstacle envelope,1.08mm larger;not an exact reconstruction.','Upper yoke,groove root and building/linkage/swivel geometry remain photo proxies.','12-inch clear continuation is approximate;display tube is cropped rather than locating an end cap.','27mm tube is the user value;photo27.01 differs0.01mm,not a new high-precision specification.','Numerical agreement does not establish measurement uncertainty,received-part tolerances or physical clearance.'],physical_validation=False)
(R/'output/measurement_trace_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
