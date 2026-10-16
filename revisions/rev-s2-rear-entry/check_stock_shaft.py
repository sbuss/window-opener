"""Nominal catalog interface checks and shaft demand,without inventing a rating."""
from pathlib import Path
import hashlib,json,math
R=Path(__file__).resolve().parent
P=json.loads((R/'cad/parameters.json').read_text())
L=json.loads((R/'output/load_checks.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
# Supplier STEP has6mm diameter,60mm length,a full-length flat2.5mm from
# axis and small end chamfers. Numerical integration of its uniform section.
r=3.;flat=2.5;n=20000;dy=(flat+r)/n
rows=[(-r+(i+.5)*dy,2*math.sqrt(r*r-(-r+(i+.5)*dy)**2)) for i in range(n)]
area=sum(w*dy for y,w in rows);yc=sum(y*w*dy for y,w in rows)/area
Ix=sum((y-yc)**2*w*dy for y,w in rows);Iy=sum(w**3/12*dy for y,w in rows)
Z=min(Ix,Iy)/(r+abs(yc)) # conservative rotating-direction bound
core_d=r+flat # inscribed circular torsion core,not exact D-section torsion
def demand(normal,tangent,torque):
 radial=math.hypot(normal,tangent);moment=radial*24.2
 bending=moment/Z;shear=16*abs(torque)*1000/(math.pi*core_d**3)
 return dict(normal_N=normal,tangent_N=tangent,torque_Nm=torque,radial_N=radial,
             bending_MPa=bending,torsion_core_shear_MPa=shear,
             nominal_VM_MPa=math.sqrt(bending*bending+3*shear*shear),
             K2_sensitivity_VM_MPa=2*math.sqrt(bending*bending+3*shear*shear),
             front_bearing_reaction_N=radial*(1+24.2/11),rear_bearing_reaction_N=radial*24.2/11)
five=demand(max(L['operating_normal_range_N']),22.2411080763,.565)
overload=demand(150,0,1.35)
interfaces=dict(stock_length_mm=60,stock_diameter_mm=6,flat_axis_distance_mm=2.5,
 axle_z_mm=[-52.85,7.15],motor_end_z_mm=-54.35,shaft_end_gap_mm=1.5,
 coupling_axle_insertion_mm=11,Nub_insertion_mm=10,
 front_bearing_face_z_mm=-21.7,front_spacer_mm=2,Nub_rear_z_mm=-19.7,
 rear_bearing_face_z_mm=-37.7,rear_spacer_end_z_mm=-37.85,cold_axial_gap_mm=.15,
 bearing_compatibility='Manufacturer1614-0016-0006 page explicitly supports6mm D-shaft family2101',
 tolerance_status='Supplier numerical shaft tolerance not published;nominal CAD and factory compatibility only',
 retention='Nub/front spacer and clamping coupler/rear spacer capture assembly;no641/activator;check0.10-0.30mm cold free movement',
 shaft_family_material='Stainless steel;alloy/heat treatment/yield/fatigue unpublished')
out=dict(native_sha256=sha(R/'cad/transom_hybrid_rev_s2.FCStd'),
 supplier_step_sha256=sha(R.parent/'rev-r2-stock-shaft/research/vendor/2101-0006-0060.STEP'),
 supplier_zip_sha256=sha(R.parent/'rev-r2-stock-shaft/research/vendor/2101-0006-0060.zip'),
 stock_sku='2101-0006-0060',price_usd=3.39,price_checked='2026-10-15',
 interfaces=interfaces,section=dict(area_mm2=area,centroid_y_mm=yc,Ix_mm4=Ix,Iy_mm4=Iy,
 minimum_bending_modulus_bound_mm3=Z,inscribed_torsion_core_diameter_mm=core_d),
 five_lbf_demand=five,independent_150N_1350Nmm_sensitivity=overload,
 nominal_interface_pass=True,strength_capacity_confirmed=False,fatigue_qualified=False,
 physical_validation=False,custom_17_4_capacity_claim_withdrawn=True,
 scope='Stock-parts prototype selection. Nominal fit/factory compatibility and demand arithmetic are not a material-strength or fatigue rating. No assumed900MPa yield,custom journal tolerance or adhesive bond remains.')
assert abs(interfaces['front_bearing_face_z_mm']+interfaces['front_spacer_mm']-interfaces['Nub_rear_z_mm'])<1e-9
assert .1<=interfaces['cold_axial_gap_mm']<=.3
(R/'output/stock_shaft_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
