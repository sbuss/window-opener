"""Read frozen native sleeve;check exact purchasing substitute and tolerance budget."""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
native=R/'cad/transom_hybrid_rev_t7.FCStd';sha=hashlib.sha256(native.read_bytes()).hexdigest()
assert hashlib.sha256((ROOT/'revisions/rev-t3-top-cover/cad/transom_hybrid_rev_t3.FCStd').read_bytes()).hexdigest()=='732438a3610ab24b79250b49ea6c21f2f6fc63083b58b1dde10045dcacfe3bbd'
P=json.loads((R/'cad/parameters.json').read_text());e=json.loads((R/'research/sleeve_purchase_override.json').read_text())
d=A.openDocument(str(native));obj=next(o for o in d.Objects if o.Label.replace(' ','_')=='Spring_stop_sleeve')
assert obj.CatalogSKU=='McMaster'+e['sku']
po=solve(P,P['nominal_crank_angle_deg']);v=A.Vector(*po['A']);rt=A.Rotation(A.Vector(1,0,0),po['housing_angle_deg']);nom=A.Placement(v-rt.multVec(v),rt)
sh=obj.Shape.copy();sh.Placement=nom.inverse().multiply(sh.Placement)
bb=sh.BoundBox;assert abs(bb.YLength-20)<1e-5 and abs(bb.XLength-8)<1e-5 and abs(bb.ZLength-8)<1e-5
radii=sorted({round(f.Surface.Radius,6) for f in sh.Faces if type(f.Surface).__name__=='Cylinder'});assert radii==[2.65,4]
area=math.pi/4*((8-.13)**2-(5.3+.3)**2);force=P['compression_spring_max_load_N'];demand=force/area
thermal=[]
for T in (20,65.5555556,70):
 length=(20-.13)*(1+17.3e-6*(T-20));od=(8+.13)*(1+17.3e-6*(T-20));bore=5.3*(1+17.3e-6*(T-20));bolt=5*(1+17.3e-6*(T-20))
 thermal.append(dict(C=T,shortest_stop_mm=length,clearance_to_16p4mm_spring_min_with_0p2mm_budget_mm=length-.2-16.4,largest_od_mm=od,radial_clearance_to_10p2mm_spring_bore_acceptance_mm=(10.2-od)/2,bolt_diametral_clearance_mm=bore-bolt))
rows=json.loads((R/'output/bom.json').read_text());h=next(r for r in rows if r['id']=='H11');assert h['sku']==e['sku'] and h['vendor']=='McMaster-Carr' and h['quantity']==1 and h['line_total_usd']==3.84
checks=dict(nominal_native_envelope_unchanged=True,no_Mouser_mechanical_order=all(r['vendor']!='Mouser' for r in rows),length_above_spring_working_min=all(r['clearance_to_16p4mm_spring_min_with_0p2mm_budget_mm']>3 for r in thermal),spring_bore_clearance=all(r['radial_clearance_to_10p2mm_spring_bore_acceptance_mm']>1 for r in thermal),M5_bolt_clearance=all(r['bolt_diametral_clearance_mm']>=.299 for r in thermal))
out=dict(native_sha256=sha,procurement_revision='T7',pass_all=all(checks.values()),checks=checks,sku=e['sku'],native_reference_sku=obj.CatalogSKU,native_radii_mm=radii,conservative_annular_area_mm2=area,stop_force_screen_N=force,axial_stress_demand_MPa=demand,thermal_tolerance_screens=thermal,previous_part_usd=2.42,replacement_part_usd=3.84,part_price_delta_usd=1.42,delivered_shipping_savings_unquoted=True,geometry_changed=False,physical_validation=False,limitations=['Dimensions/tolerances from live supplier page;no actual part measured.','Stress is demand,not certified hot yield or impact rating;stop is not motor end-limit protection.','Spring10.2mm minimum bore is a receipt acceptance budget;nominal catalogue bore10.5mm.','18-8 thermal expansion uses the retained17.3e-6/K engineering estimate;exact alloy not specified.'])
(R/'output/sleeve_substitution_checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));assert out['pass_all']
