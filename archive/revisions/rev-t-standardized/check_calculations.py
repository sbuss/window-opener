"""Rev T static demand,metal load paths and standardized screw stack checks."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
# Retain the preceding revision's complete correlated force/moment equilibrium,
# evaluated with T's changed hinge station. No old section/fastener assumptions.
s=(ROOT/'revisions/rev-s2-rear-entry/check_loads.py').read_text();exec(s[:s.index('# Gross,')].replace("R=Path(__file__).resolve().parent;ROOT=R.parents[1]", "R=Path(__file__).resolve().parent;ROOT=R.parents[1]"))
bt=P['base_thickness_mm'];w=76-2*(P['base_inside_radius_mm']+bt);radial=max(math.hypot(q['contact_or_manual_hold_N'],q['tangent_N']) for q in cases)
# Full radial load treated out of plane,plus wheel overhang moment;K2 screen.
flange_stress=2*(radial*(27-P['base_inside_radius_mm'])+radial*24.2+10*27)/((w-10)*bt*bt/6)
bolt_demand=radial/2+radial*24.2/16
stacks=[dict(interface='motor',screw='M4x20 DIN912',nominal_engagement_mm=20-bt-1-10,receipt_stack_spread_mm=.527,minimum_nominal_tip_clearance_mm=7.1-(20-bt-1-10)-.527),dict(interface='bearing_face',screw='M4x20 DIN7991',nominal_engagement_mm=20-bt+.1,receipt_stack_spread_mm=.527,nominal_remaining_to_hub_mm=18-(20-bt+.1)),dict(interface='hinge_fixed',screw='M4x20 DIN7991',nominal_projection_beyond_nut_mm=20-4-3.175-3.2),dict(interface='hinge_moving',screw='M4x20 DIN7991',nominal_projection_beyond_nut_mm=20-4-bt-3.2),dict(interface='front_jaw_at_5mm_old_strip',screw='M4x20 DIN912',minimum_projection_mm=19.8-2*(3.175+.127)-5-(3.2+.15)),dict(interface='lid',screw='M4x20 DIN912',nominal_projection_mm=1.8)]
# Nut limiter3.2 versus2.5mm ASA web, not a printed preload-bearing standoff.
thermal=[]
for temp in (20,50,65.5555556,70):
 differential=65*(120e-6-23e-6)*(temp-20)
 stop=(19.9)*(1+17.3e-6*(temp-20))
 thermal.append(dict(sensitivity_C=temp,shell_slot_longitudinal_allowance_mm=3,expansion_sensitivity_mm=differential,remaining_allowance_mm=3-differential,stop_length_min_mm=stop,clearance_above_spring_working_min_mm=stop-.2-16.4))
checks=dict(force_moment_equilibrium=True,positive_nominal_contact=all(q['contact_or_manual_hold_N']>0 for q in op),coil_above_stop=min(q['spring_length_mm'] for q in cases)>20,spring_stop_load_below_catalog=spring_stop<P['compression_spring_max_load_N'],motor_and_bearing_screws_nonbottoming=all(q['minimum_nominal_tip_clearance_mm']>.5 for q in stacks if 'minimum_nominal_tip_clearance_mm' in q),front_jaw_nut_engagement=stacks[4]['minimum_projection_mm']>1.4,ASA_expansion_clearance=all(q['remaining_allowance_mm']>0 for q in thermal))
report=dict(native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t.FCStd').read_bytes()).hexdigest(),case_count=len(cases),assumptions=dict(mass_kg=[1.2,1.6],CG_not_measured=True,radial_force_includes_53N_tangent_contingency=True,conduit_force_not_included=True),operating_normal_range_N=[min(q['contact_or_manual_hold_N'] for q in op),max(q['contact_or_manual_hold_N'] for q in op)],nominal_spring_N=spring_nom,nominal_spring_length_mm=span(0),max_radial_demand_N=radial,front_flange_conservative_K2_MPa=flange_stress,bearing_M4_fastener_demand_per_bolt_N=bolt_demand,M4_nominal_stress_area_mm2=8.78,fastener_nominal_tensile_demand_MPa=bolt_demand/8.78,stock_hinge_catalog=dict(radial_N=1000,axial_N=500,source='JWWinco GN237 load-rating table;rating is not a combined-moment or hot-life certification'),screw_stacks=stacks,thermal_dimensional_sensitivities=thermal,checks=checks,pass_all=all(checks.values()),physical_validation=False,limitations=['Flange calculation is a gross demand screen,not FEA or a certified strength rating.','Smaller hinge has published component loads,not a combined installed wrench/hot rating.','Axle coupling grip reduced11 to9mm;stock clamp contact checked in CAD,torque grip and fatigue remain physical tests.','Motor/tire/cartridge hot-service qualifications remain open;manual M1 has no thermal/jam cutoff.'])
(R/'output/load_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert report['pass_all']
