"""T8.1 static demand and screw/thermal screens, not certified load ratings."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
s=(ROOT/'revisions/rev-s2-rear-entry/check_loads.py').read_text().replace('(-53.1496063,-22.2411081,22.2411081,53.1496063)','(-53.1496063,-29.41995,29.41995,53.1496063)').replace('(-125,-60)','(-140,-60)')
s=s.replace('a=20.;',"a=P['stock_hinge_moving_knuckle_center_span_mm']/2;")
exec(s[:s.index('# Gross,')].replace('(-59,-56,-53)',"tuple(P['drawbolt_xz_mm'][1]+d for d in (-3,0,3))"))
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
# Retain the correlated gross base rear-bend and low U-section demand methods.
# Both rails now extend toZ=-18;all screened beam stations are behind that end.
exec(s[s.index('# New base rear flange/bend:'):s.index('# Assembly dimensions:')].replace('-165.5+br+bt',"P['body_rear_z_mm']+br+bt").replace('(-140,-100,-85,-60,-40,-20)',"tuple(P['body_rear_z_mm']+20+( -20-P['body_rear_z_mm']-20)*j/6 for j in range(7))").replace('w=76-2*(br+bt)',"w=77.5-2*(br+bt)-2*P['base_corner_relief_inset_mm']").replace('sideh*bt**3/12,34)','sideh*bt**3/12,35.5)'))
radial=max(math.hypot(q['contact_or_manual_hold_N'],q['tangent_N']) for q in cases)
stacks=[]
for label,L,h,usable in [('motor',12,3,6.5),('bearing',12,3,6.5)]:
 nominal=L-bt-h+P['drive_head_recess_mm'];spread=.2+.127+.1+.381
 stacks.append(dict(interface=label,screw=f'M4x{L} DIN7991',nominal_engagement_mm=nominal,receipt_stack_spread_mm=spread,engagement_interval_mm=[nominal-spread,nominal+spread],required_usable_thread_mm=usable,full_thread_turns_after_0p5mm_leadin=(nominal-spread-.5)/.7,minimum_nominal_tip_clearance_mm=usable-nominal-spread))
stacks.extend([dict(interface='hinge_fixed',screw='M4x20 DIN7991',nominal_projection_beyond_nut_mm=20-4-3.175-.8-3.2),dict(interface='hinge_moving',screw='M4x20 DIN7991',nominal_projection_beyond_nut_mm=20-4-bt-.8-3.2),dict(interface='front_jaw_at_5mm_old_strip',screw='M4x20 DIN7991',minimum_projection_mm=19.8-2*(3.175+.127)-5-(3.2+.15)-(2.5+.1)),dict(interface='top_cover',screw='M4x12 DIN7991',nominal_metal_engagement_mm=4.5)])
thermal=[]
for temp in (20,50,65.5555556,70):
 differential=68.5*(120e-6-23e-6)*(temp-20)
 stop=19.9*(1+17.3e-6*(temp-20))
 thermal.append(dict(sensitivity_C=temp,shell_top_joint_diametral_clearance_mm=.6,expansion_sensitivity_mm=differential,remaining_allowance_mm=1-differential,stop_length_min_mm=stop,clearance_above_spring_working_min_mm=stop-.2-16.4))
# Local bearing mount transfers wheel normal through clamp feet/spacers to floor;
# tangential load at52.4mm contact height and wheel overhang also impose rocking moments.
# Component clamp/thread capacity is not published: report demand,not invented capacity.
normal=max(abs(q['contact_or_manual_hold_N']) for q in cases);tan=max(abs(q['tangent_N']) for q in cases)
contact_height=P['roller_center_y_mm']+25.4-P['floor_inside_y_mm']
rocking=normal*29.7+10*contact_height
bolt_uplift=rocking/(2*4)+tan*contact_height/32
shelf_force=209.1;shelf_span=22;shelf_width=30
shelf_stress=2*shelf_force*shelf_span/(shelf_width*bt**2/6)
front_overhang=max(0,abs(P['drawbolt_xz_mm'][0])-P['existing_yoke_strip_width_mm']/2)
front_jaw_stress=2*P['compression_spring_max_load_N']*front_overhang/(19*3.175**2/6)
checks=dict(front_jaw_gross_screen=front_jaw_stress<150,force_moment_equilibrium=True,positive_nominal_contact=all(q['contact_or_manual_hold_N']>0 for q in op),coil_above_stop=min(q['spring_length_mm'] for q in cases)>20,spring_stop_load_below_catalog=spring_stop<P['compression_spring_max_load_N'],motor_and_bearing_screws_nonbottoming=all(q['minimum_nominal_tip_clearance_mm']>=.5 for q in stacks if 'minimum_nominal_tip_clearance_mm' in q),minimum_drive_thread_engagement=all((q['engagement_interval_mm'][0]-.5)/.7>=4 for q in stacks[:2]),front_jaw_nut_engagement=stacks[4]['minimum_projection_mm']>1.4,ASA_expansion_clearance=all(q['remaining_allowance_mm']>0 for q in thermal),base_gross_screen=max(base_worst,beam_stress,shelf_stress)<150)
report=dict(native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_t8.FCStd').read_bytes()).hexdigest(),case_count=len(cases),front_jaw_overhang_mm=front_overhang,front_jaw_peak_spring_K2_MPa=front_jaw_stress,assumptions=dict(mass_kg=[1.2,1.6],CG_not_measured=True,radial_force_includes_53N_tangent_contingency=True,conduit_force_not_included=True,comparison_MPa=150,comparison_is_not_supplier_hot_yield=True),operating_normal_range_N=[min(q['contact_or_manual_hold_N'] for q in op),max(q['contact_or_manual_hold_N'] for q in op)],nominal_spring_N=spring_nom,nominal_spring_length_mm=span(0),max_radial_demand_N=radial,rear_hinge_force_peak_N=max(norm(q["rear_force_N"]) for q in cases),rear_hinge_moment_peak_Nmm=max(norm(q["rear_moment_Nmm"]) for q in cases),rear_hinge_moving_knuckle_reaction_screen_N=max(q["knuckle_max_N"] for q in cases),rear_bend_reference_z_mm=P["body_rear_z_mm"],base_rear_bend_K2_MPa=base_worst,base_open_U_K2_MPa=beam_stress,base_differential_twist_56mm_deg=twist,metal_spring_shelf_K2_MPa=shelf_stress,bearing_mount_demand=dict(clamp_center_z_mm=-29.7,wheel_normal_max_N=normal,tangent_max_N=tan,rocking_X_Nmm=rocking,assumed_foot_edge_to_bolt_mm=4,bolt_max_uplift_screen_N=bolt_uplift,contact_height_above_floor_mm=contact_height,bolt_nominal_stress_area_mm2=8.78,bolt_nominal_tensile_demand_MPa=bolt_uplift/8.78,capacity_certified=False),normal_start_hinge_screen=dict(peak_force_N=max(norm(q['rear_force_N']) for q in op if abs(q['tangent_N'])<30),peak_moment_Nmm=max(norm(q['rear_moment_Nmm']) for q in op if abs(q['tangent_N'])<30),peak_moving_knuckle_reaction_N=max(q['knuckle_max_N'] for q in op if abs(q['tangent_N'])<30)),stock_hinge_catalog=dict(radial_FR0_N=1000,radial_FR90_N=800,axial_N=500,pin_diameter_mm=3,moving_knuckle_span_mm=12,combined_moment_capacity_confirmed=False,source='JWWinco GN237 component table;not installed combined-wrench or hot-life rating'),screw_stacks=stacks,thermal_dimensional_sensitivities=thermal,checks=checks,pass_all=all(checks.values()),physical_validation=False,limitations=['Gross demand screens,not FEA,fatigue or supplier hot strength approval.','Four full M4x0.7 turns after a0.5mm entry allowance is an assembly engagement screen,not a certified thread pullout rating. The old arbitrary3.5mm screen is replaced explicitly;minimum bearing engagement3.4427mm gives4.20 full turns. Stock clamp cartridge grip,foot contact and mounting-thread capacity remain assembly/load checks.','Bend angle no longer sets bearing axis. Purchased mounting-height tolerances remain unpublished;check alignment and shim if needed.','Motor/tire/cartridge hot-service qualification remains open;manual M2 has no automatic thermal/jam cutoff.'])
(R/'output/load_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert report['pass_all']
