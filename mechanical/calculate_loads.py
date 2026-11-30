"""Equilibrium and net-section screening of T17. Explicit assumptions, not certification."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent;P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text());S=json.loads((R/'output/section_properties.json').read_text());E=json.loads((R/'output/engineering_sections.json').read_text())
assert S['native_sha256']==E['native_sha256']==J['native_sha256']
integration=json.loads((R/'output/controller_load_power_checks.json').read_text())
assert integration['native_sha256']==J['native_sha256']
H=P['rear_hinge_axis_mm'];SZ=P['drawbolt_xz_mm'][1];BZ=P['spring_crossbar_center_z_mm'];BC=P['bearing_cartridge_center_z_mm'];C=P['front_plate_clamp_center_z_mm'];base=P['spring_base_y_mm'];L=P['spring_nominal_length_mm'];k=P['compression_spring_rate_N_per_mm'];sec=S['sections'];shaft=E['shaft'];g=9.80665
# User water measurements are DIFFERENTIAL loads; equal1L rope pretension cancels.
traction=3*g;running=1.1*g # design sensitivity,not a measured upper bound
Tstart=traction*.0254;Tstall=14*0.0980665;Tsolid=P['compression_spring_load_at_solid_N']
travel=[]
for deg in[-.2,-.1,0,.1,.2,.3]:
 t=math.radians(deg);dy=base+L-H[1];dz=SZ-H[2];y=H[1]+dy*math.cos(t)-dz*math.sin(t);z=H[2]+dy*math.sin(t)+dz*math.cos(t);ell=math.hypot(y-base,z-SZ);F=k*(12-ell)
 travel.append(dict(release_deg=deg,length_mm=ell,force_N=F,solid_margin_mm=ell-P['compression_spring_solid_height_mm'],normal_N_ignoring_weight=F*(SZ-H[2])/(P['wheel_center_z_mm']-H[2])))
# TWO separate2.5mm plies,not one bonded5mm plate. 70% load in one ply screens
# unequal sharing;no full-thickness composite action is credited.
def plate(F):
 cross=max(.7*F*max(0,16-abs(s['position_mm']))/2/s['section_modulus_mm3']for s in sec['Spring_crossbar']if abs(s['position_mm'])<16)
 fore=max(.7*F*max(0,SZ-s['position_mm'])/s['section_modulus_mm3']for s in sec['Anchor_fore']if s['position_mm']>=BZ)
 tau=max(.7*F*16/2/(s['area_mm2']/2.5*2.5**2/6)for s in sec['Spring_crossbar']if abs(s['position_mm'])<16)
 # Virtual-work integration over actual net sections,with independent plies.
 rows=sorted((q for q in sec['Anchor_fore']if BZ<=q['position_mm']<=SZ),key=lambda q:q['position_mm'])
 fore_d=sum((b['position_mm']-a['position_mm'])*.7*F*(SZ-(a['position_mm']+b['position_mm'])/2)**2/(200000*min(a['Izz_mm4'],b['Izz_mm4']))for a,b in zip(rows,rows[1:]))
 rows=sorted((q for q in sec['Spring_crossbar']if 0<=q['position_mm']<=16),key=lambda q:q['position_mm'])
 cross_d=sum((b['position_mm']-a['position_mm'])*.7*F/2*(16-(a['position_mm']+b['position_mm'])/2)**2/(200000*min(a['Izz_mm4'],b['Izz_mm4']))for a,b in zip(rows,rows[1:]))
 #Thin-strip J approximation,conservative minimum net-width at every station.
 Jmin=min(q['area_mm2']/2.5*2.5**3/3 for q in sec['Spring_crossbar']if abs(q['position_mm'])<16)
 twist_d=.7*F*16/2*16/(77000*Jmin)*16
 return dict(eye_deflection_screen_mm=fore_d+cross_d+twist_d,eye_deflection_preload_sensitivity_N=(fore_d+cross_d+twist_d)*k,fore_deflection_mm=fore_d,cross_deflection_mm=cross_d,torsion_displacement_screen_mm=twist_d,cross_bending_MPa=cross,fore_bending_MPa=fore,torsion_bound_MPa=tau,combined_bound_MPa=math.sqrt(cross**2+fore**2+cross*fore+3*tau**2),minimum_root_Z_per_ply_mm3=min(s['section_modulus_mm3']for s in sec['Anchor_fore']if BZ<=s['position_mm']<=BZ+4))
# Retained upper yoke clamp,including heel prying and worst-sign biaxial bending.
def yoke(F):
 heel=F*20/9;bolts=F+heel
 cross=max(bolts*max(0,20-abs(s['position_mm']))/2/s['section_modulus_mm3']for s in sec['T_cross'])
 fore=max(abs(-heel*max(0,s['position_mm']-(C-9))+bolts*max(0,s['position_mm']-C)-F*max(0,s['position_mm']-SZ))/s['section_modulus_mm3']for s in sec['T_fore'])
 tau=max(F*10/(s['area_mm2']/4*16/6)for s in sec['T_cross'])
 return dict(heel_N=heel,bolt_total_N=bolts,combined_bound_MPa=math.sqrt(cross**2+fore**2+cross*fore+3*tau**2))
cases=[]
for tag,F in [('neutral',P['spring_reference_force_N']),('max_sampled_release',max(t['force_N']for t in travel)),('solid_load_bound_not_working_setting',Tsolid),('full_motor_stall_at_solid_load_bound',Tsolid)]:
 traction_case=Tstall/.0254 if tag=='full_motor_stall_at_solid_load_bound'else traction
 N=F*(SZ-H[2])/(P['wheel_center_z_mm']-H[2]);rad=math.hypot(N,traction_case);over=P['wheel_overhang_mm'];span=11.;bend=rad*over;T=Tstall*1000 # jam torque;static only
 sigma=bend/shaft['rotating_section_modulus_mm3'];tau=16*T/(math.pi*shaft['inscribed_conservative_torsion_core_mm']**3);vm=math.hypot(sigma,math.sqrt(3)*tau)
 # Moment at the lower clamp/floor joint: wheel normal ahead of row opposes
 # spring load16mm ahead of row. No cancellation assumed for tangential roll.
 floor_M=abs(N*(P['wheel_center_z_mm']-BZ)-F*(SZ-BZ));roll=abs(traction_case*(P['floor_inside_y_mm']-(-62.65)))+integration['added_roll_moment_bound_Nmm']
 #3mm heel distance in spacer/washer contact is conservative relative6mm OD.
 heel=1.5;top_bolt_total=F*(1+16/heel);lower_pry=floor_M/heel+abs(F-N)
 max_lower_one=lower_pry/2+abs(roll)/32+integration['additional_front_floor_reaction_N']/2
 clamp_stress=max((F+abs(traction_case*27)/32)/s['area_mm2']+max(floor_M,F*16)/s['Zx_mm3']for s in E['clamp_sections']if -108<s['y_mm']<-68)
 # Original6OD floor spacers bear via12OD recessed load-spreading washers.
 floor_bearing=max_lower_one/(math.pi*(6**2-2.2**2))
 yaw=abs(traction_case*(P['wheel_center_z_mm']-BZ));shear=math.hypot(traction_case/2,yaw/32);shaft_core=3.1;bolt_bending=shear*5.5/(math.pi*shaft_core**3/32)
 #Use half the washer annulus for eccentric contact sensitivity,not a uniform
 #full-area bearing-capacity claim. Spacer contact can be even more localized.
 eccentric_pressure=2*floor_bearing
 cases.append(dict(case=tag,spring_N=F,wheel_normal_N=N,traction_N=traction_case,wheel_radial_N=rad,front_bearing_reaction_N=rad*(1+over/span),rear_bearing_reaction_N=rad*over/span,shaft_bending_Nmm=bend,shaft_bending_MPa=sigma,shaft_torsion_MPa=tau,shaft_nominal_combined_MPa=vm,shaft_required_yield_with1_5_static_factor_MPa=1.5*vm,shaft_elastic_deflection_mm=rad*over**2*(over+span)/(3*190000*shaft['Imin_mm4']),plate=plate(F),upper_yoke=yoke(F),top_bolt_total_prying_N=top_bolt_total,top_M4_one_bolt_70pct_MPa=.7*top_bolt_total/8.78,lower_joint_pitch_moment_Nmm=floor_M,roll_moment_Nmm=roll,lower_M4_one_bolt_MPa=max_lower_one/8.78,lower_floor_washer_pressure_MPa=floor_bearing,clamp_net_combined_normal_stress_MPa=clamp_stress,anchor_metal_thread_shear_70pct_MPa=.7*top_bolt_total/(math.pi*3.3*4.0*.5),clamp_contact_pressure_screen_MPa=top_bolt_total/E['anchor_clamp_contact_area_mm2'],spring_M3_tension_MPa=F/5.03,spring_anchor_washer_bending_MPa=F*.2/(2*math.pi*2*.5**2/6),yaw_moment_Nmm=yaw,lower_screw_shear_N=shear,lower_screw_shear_MPa=shear/8.78,lower_ASA_hole_bearing_MPa=shear/(4*7.9),required_joint_friction_preload_per_screw_N_at_mu02=shear/.2,lower_screw_bending_MPa=bolt_bending,lower_screw_combined_load_screen_MPa=math.sqrt((max_lower_one/8.78+bolt_bending)**2+3*(shear/8.78)**2),lower_eccentric_half_washer_pressure_MPa=eccentric_pressure,heel_screen_mm=heel,floor_global_bending_MPa=(floor_M+integration['additional_midspan_floor_moment_Nmm'])/((76-2*4.6)*7.9**2/6),stock_clamp_closing_screw_tension_MPa=(F+abs(traction_case*27)/32)/8.78))
nom,op,bound,jam=cases
# Screening assumptions are intentionally stated separately from manufacturer
#ratings. Steel grade,shaft proof strength,bearing capacity and hot ASA creep
#are NOT specified by the selected suppliers. These are not supplier guarantees.
checks=dict(moment_preserved=abs(P['spring_reference_force_N']*(SZ-H[2])-P['spring_reference_moment_Nmm'])<1e-5,spring_margin=min(t['solid_margin_mm']for t in travel)>.3,spring_not_solid=max(t['force_N']for t in travel)<Tsolid,anchor_steel_screen_170MPa=bound['plate']['combined_bound_MPa']<170,upper_yoke_screen_125MPa=bound['upper_yoke']['combined_bound_MPa']<125,M4_stress_screen_200MPa=max(bound['top_M4_one_bolt_70pct_MPa'],bound['lower_M4_one_bolt_MPa'])<200,clamp_aluminum_screen_100MPa=bound['clamp_net_combined_normal_stress_MPa']<100,thread_shear_screen_60MPa=bound['anchor_metal_thread_shear_70pct_MPa']<60,M3_stress_screen_200MPa=bound['spring_M3_tension_MPa']<200,lower_washer_bending_screen_150MPa=bound['spring_anchor_washer_bending_MPa']<150,shaft_deflection_screen_025mm=bound['shaft_elastic_deflection_mm']<.25,ASA_floor_creep_assumption_screen_3MPa=bound['floor_global_bending_MPa']<3,front_overhang_change_under_05mm=abs(P['wheel_overhang_mm']-24.2)<.5)
checks['plate_eye_deflection_under03mm']=jam['plate']['eye_deflection_screen_mm']<.3
checks['jam_lower_M4_combined_assumed200MPa']=jam['lower_screw_combined_load_screen_MPa']<200
checks['jam_M4_shear_under100MPa']=jam['lower_screw_shear_MPa']<100
checks['jam_ASA_hole_bearing_assumed3MPa']=jam['lower_ASA_hole_bearing_MPa']<3
report=dict(native_sha256=J['native_sha256'],controller_added_weight_screen=integration,calculation_complete=True,assumption_based_screens_passed=all(checks.values()),checks=checks,physical_validation=False,manufacturer_capacity_verified=False,design_capacity_signoff=False,release_class='Powered ASA prototype;not production or fatigue qualification',spring_motion=travel,cases=cases,motor_and_rear_mounts=dict(motor_stator_torque_Nm=Tstall,motor_floor_screw_couple_force_N=Tstall*1000/32,motor_grip_normal_required_N_at_mu02=Tstall/(.0185*.2),coupling_grip_normal_required_N_at_mu02=Tstall/(.003*.2),rear_hinge_resultant_N=math.hypot(jam['spring_N']-jam['wheel_normal_N'],jam['traction_N']),rear_steel_angle_screen_MPa=6*math.hypot(jam['spring_N']-jam['wheel_normal_N'],jam['traction_N'])*24/((50.8-2*7.3)*3.175**2),vendor_grip_rating_verified=False),drive=dict(measured_start_traction_N=traction_case,measured_start_torque_Nm=Tstart,stall_torque_Nm=Tstall,stall_to_start_ratio=Tstall/Tstart,running_reference_N=running,running_reference_is_design_sensitivity=True,estimated_running_rpm=330*(1-running*.0254/Tstall),estimated_49_turn_time_s=49*126/50.8/(330*(1-running*.0254/Tstall))*60,force_source='reference/force_measurements.json',motor_source='https://www.pololu.com/product/4742'),friction=dict(minimum_normal_N_with_1kg_body_weight_allowance=min(t['normal_N_ignoring_weight']for t in travel)-g,required_mu_with_weight_allowance=traction/(min(t['normal_N_ignoring_weight']for t in travel)-g),surface_friction_measured=False),assumptions=dict(plate_load_fraction_worst_ply=.7,plate_composite_credit=False,steel_allowable_screen_MPa=170,steel_grade_unpublished=True,shaft_required_yield_MPa=jam['shaft_required_yield_with1_5_static_factor_MPa'],shaft_supplier_grade_unpublished=True,bearing_required_static_capacity_with1_5_factor_N=1.5*jam['front_bearing_reaction_N'],bearing_supplier_capacity_unpublished=True,clamp_load_friction_not_certified=True,static_shaft_factor=1.5,shaft_torsion_core_mm=5,hot_ASA_long_term_allowable_unpublished=True,floor_net_section_ignores_sidewall_stiffness=True,closed_clamp_screw_carries_roll_couple=True,washer_pressure_excludes_bolt_installation_preload=True,heel_effective_radius_mm=1.5,local_eccentric_ASA_bearing_capacity_unverified=True,lower_screw_preload_bending_interaction_unverified=True,full_manufacturer_tap_depth_unverified=True,minimum_usable_M4_thread_length_requirement_mm=4.0,hinge_angle_unmeasured=True),torque_paths=['Motor rotor -> flexible clamping coupler -> stock D shaft -> HD Nub -> friction tire -> existing pulley.','Motor stator countertorque -> stock motor clamp -> two M4 screws -> chassis floor -> bearing floor joint and rear hinge.','Spring -> M3 tie/nut -> two steel plates -> stock metal bearing clamp -> dual bearings -> shaft -> tire. No printed front posts or lid participate in this path.','Bearing overturning moment and residual spring/wheel force -> lower M4 joint/spacers/load-spreading washers -> ASA floor -> rear hinge. ASA floor remains structural.','Tangential tire reaction creates roll/twist -> two laterally separated bearing/motor mounting screws and closed sidewalls -> rear hinge. Centered spring introduces no lateral preload torque.'],commissioning=['Measure installed spring length8.10mm;verify>=7.24mm through the allowed release range.','Set0.15–0.30mm measured axle endplay by clamping the coupling and Nub,not by crushing the bearing races.','With motor off,load the assembled metal anchor to140N briefly;measure eye deflection<=0.30mm and residual set<=0.10mm after unloading,clamp slip and free shaft rotation.','Run a short current-limited test;verify traction at3L-equivalent opening breakaway,limit-switch stop and STOP before automatic operation.','At hottest expected conditions,check floor washer embedding,preload loss,shaft runout and joint creep after a sustained parked preload.','Supplier pages confirm existence/geometry,but do not certify the computed~400N bearing reaction,shaft proof strength or clamp holding torque. A physical prototype test is necessary for these undocumented capacities.'])
(R/'output/load_screen.json').write_text(json.dumps(report,indent=2)+'\n');print('SCREENS',report['assumption_based_screens_passed'],[k for k,v in checks.items()if not v]);print(json.dumps(jam,indent=2))
