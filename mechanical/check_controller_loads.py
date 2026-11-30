"""Added-mass, power-feed and thermal arithmetic; no physical qualification."""
from pathlib import Path
import json, math, hashlib
R=Path(__file__).resolve().parent;P=json.loads((R/'cad/parameters.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
# Prior T17 printed volumes are frozen release measurements, not a new material rating.
old_volume=336252.53533241793+35760.823001646924
parts=[q for q in J['print_parts']if q['file']in('01_chassis','02_roof')]
current=sum(q['volume_mm3']for q in parts)
old=json.loads((R/'reference/controller_previous_housing.json').read_text())['parts']
added_ASA_X_first_moment=sum(q['volume_mm3']*q['centroid_xyz_mm'][0]for q in parts)-sum(q['volume_mm3']*q['centroid_xyz_mm'][0]for q in old.values())
added_ASA_kg=max(0,current-old_volume)*1.15e-6 # Conservative bulk density1.15g/cm3;100% print.
electronics_allowance_kg=.25 # PCB,modules,wires,antenna,inlet,fuse/cap and fasteners combined.
added_mass=added_ASA_kg+electronics_allowance_kg
g=9.80665;hinge=P['rear_hinge_axis_mm'];wheel_arm=P['wheel_center_z_mm']-hinge[2]
# Printed mass is taken from CAD. Electronics mass is a conservative allowance.
# A100mm YZ lever bounds added pitch; X first moments bound added roll.
# This adverse bound includes rotation; mass is not credited as a spring force.
added_pitch=added_mass*g*100
added_roll=(abs(added_ASA_X_first_moment)*1.15e-6+electronics_allowance_kg*60)*g
normal_loss=added_pitch/wheel_arm
spring_normal=P['spring_reference_moment_Nmm']/wheel_arm
baseline_mass_sensitivity_kg=1.0
baseline_pitch=baseline_mass_sensitivity_kg*g*100
normal_with_weight=(P['spring_reference_moment_Nmm']-added_pitch-baseline_pitch)/wheel_arm
#50% output is the lower manufacturer GST160A bound across the full
#100VAC70C published curve. The60C point permits more than this.
supply_A=11.5*.5
# Deliberate conservative upstream bound: entire5A fuse allowance plus0.3A
# auxiliary power. Fuse is not a precise motor current limiter.
design_input_A=5.0+.3
# Supply has four1m16AWG conductors, two parallel per polarity.12V motor is
#not fed through a20ft DC extension; use25ft factory AC cord to the brick.
r_16_ohm_m=.016;hot_factor=1+.00393*(70-20)
dc_R=2*2*r_16_ohm_m/2*hot_factor
wire_drop=design_input_A*dc_R
# Include30mohm/contact maximum at the new connector; two parallel each pole.
connector_R=2*.030/2
connector_drop=design_input_A*connector_R
head_min_V=12*.95-wire_drop-connector_drop
vref=2.495*(1+390/1000);effective_R=1/(1/2490+1/10000+1/2e6)
nominal_regulation_A=vref/(.00045*effective_R)
# Thermal: existing electrical peak budget, plus driver bridge conduction
# sensitivity at0.2/0.4ohm. Not a case-to-junction temperature prediction.
thermal={'external_NTC_numeric_cutoff':False,'controller_supply_peak_W':2.8,'driver_conduction_W_at_4A_R02':4**2*.2,'driver_conduction_W_at_4A_R04':4**2*.4,'driver_conduction_W_at_1A_R04':.4,'35s_energy_J_at_4A_R04_plus_controller':35*(4**2*.4+2.8),'qualification':'Energy/dissipation sensitivity only. No invented junction rise or whole-housing temperature rating. Follow component operating conditions and commissioning measurements.'}
checks={'200mm_bed':all(max(q['dimensions_mm'][:2])+10<=200 for q in J['print_parts']),'supply_half_rating_exceeds5A_plus_aux':supply_A>design_input_A,'head_above_driver45V_minimum':head_min_V>4.5,'added_normal_loss_under3pct':normal_loss/spring_normal<.03,'no_20ft_motor_or_Hall_route':P['controller_packaging']['long_power_route'].startswith('25ft factory AC'),'one_housing_entry':P['controller_packaging']['housing_cable_entries']==1,'loom_area_fill_under40pct':(4*1.9**2+7*1.524**2)/9.906**2<.4,'no_arbitrary_temperature_cutoff':P['commissioning_max_motor_case_and_internal_air_C']is None}
report={'passed':all(checks.values()),'native_sha256':J['native_sha256'],'checks':checks,'added_ASA_kg_at_density1150':added_ASA_kg,'electronics_mass_allowance_kg':electronics_allowance_kg,'added_mass_bound_kg':added_mass,'added_pitch_moment_bound_Nmm':added_pitch,'added_roll_moment_bound_Nmm':added_roll,'additional_front_floor_reaction_N':added_pitch/(P['spring_crossbar_center_z_mm']-hinge[2]),'additional_midspan_floor_moment_Nmm':added_mass*g*(P['spring_crossbar_center_z_mm']-hinge[2])/4,'added_normal_loss_N':normal_loss,'wheel_normal_with_1kg_baseline_mass_sensitivity_N':normal_with_weight,'required_mu_for_3L_breakaway_with_weight_sensitivity':3*g/normal_with_weight,'supply_GST160A12_R7B_half_rating_A':supply_A,'design_input_bound_A':design_input_A,'loom_area_fill_percent':100*(4*1.9**2+7*1.524**2)/9.906**2,'DC_lead_resistance_ohm_hot':dc_R,'DC_lead_drop_V':wire_drop,'connector_drop_V_at_30mohm_each_parallel':connector_drop,'head_minimum_screen_V':head_min_V,'driver_nominal_current_regulation_A':nominal_regulation_A,'thermal':thermal,'physical_validation':False,'power_brick_mount':'External, horizontal,ventilated,fixed support;never hang it from the opener or DC connector.'}
(R/'output/controller_load_power_checks.json').write_text(json.dumps(report,indent=2)+'\n');print('CONTROLLER_LOAD_POWER',report['passed'],{k:round(v,3)for k,v in report.items()if isinstance(v,float)})
assert report['passed']
