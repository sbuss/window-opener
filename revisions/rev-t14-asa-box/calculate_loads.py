"""Transparent hand-calculation screen, not FEA or a hot ASA life rating."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent;P=json.loads((R/'cad/parameters.json').read_text())
# Deliberately reduced assumptions, not vendor data at temperature. Full-solid
# structural parts required. Datasheet values cannot define long-term creep.
E=500.;sustained_screen=6.;brief_screen=10.
seat_t=(-46)-P['spring_ledge_under_y_mm'];net_bridge_depth=33-(11.5+6)
Z=net_bridge_depth*seat_t**2/6;I=net_bridge_depth*seat_t**3/12
cases=[]
for F in[154.798112,209.066416,313.599624]:
 bridge_stress=F*76/4/Z
 bridge_deflection=F*76**3/(48*E*I)
 # Front jaw: conservative effective48mm strip,24.5mm fore/aft cantilever,
 # plus an independently screened off-center cross-bending component.
 jaw_fore=6*F*24.5/(48*12**2)
 jaw_cross=6*(F*5.5*41.5/47)/(53.19*12**2)
 rear_hinge=6*F*20/(44*11**2)
 roof_fore=6*F*20.19/(76*12**2)
 left=F*(23.5+18)/47
 contact_width=2*math.sqrt(18.5**2-(23.5-16.51/2)**2)
 steel_stress=6*left*(23.5-16.51/2)/(contact_width*3**2)
 # Roof nut has a12OD spreader and four millimetres of ASA above its pocket.
 roof_per_bolt=F/4 # four nearest fasteners conservatively take the full load
 washer_pressure=roof_per_bolt/(math.pi*(6**2-2.2**2))
 roof_punch=roof_per_bolt/(2*math.pi*6*3.8)
 cases.append(dict(force_N=F,roof_bridge_bending_MPa=bridge_stress,
 roof_bridge_simple_beam_deflection_mm=bridge_deflection,
 roof_foreaft_bending_MPa=roof_fore,front_jaw_foreaft_MPa=jaw_fore,
 front_jaw_cross_bending_MPa=jaw_cross,front_jaw_combined_screen_MPa=jaw_fore+jaw_cross,
 rear_hinge_pad_bending_MPa=rear_hinge,left_yoke_bridge_force_N=left,
 steel_fender_washer_bending_screen_MPa=steel_stress,
 roof_spreader_bearing_MPa=washer_pressure,roof_pocket_punch_shear_MPa=roof_punch))
nom,maxcase,proof=cases
# Box longitudinal bending screen: treat only two7mm sidewalls as beams,
# omitting the10mm floor,roof and posts;150N at180mm ahead of rear support.
wall_height=57.05;boxZ=2*7*wall_height**2/6
boxstress=150*180/boxZ
#4N m abnormal torsion sensitivity as a closed thin-walled rectangular box.
torsion=4000/(2*(76*57.05)*7)
checks={
 'max_spring_within_catalog':maxcase['force_N']<=209.067,
 'nominal_and_max_roof_under_assumed_6MPa':all(q['roof_bridge_bending_MPa']<sustained_screen for q in cases[:2]),
 'front_jaw_max_under_assumed_6MPa':maxcase['front_jaw_combined_screen_MPa']<sustained_screen,
 'rear_hinge_max_under_assumed_6MPa':maxcase['rear_hinge_pad_bending_MPa']<sustained_screen,
 '313N_local_screen_under_assumed_10MPa':max(proof['roof_bridge_bending_MPa'],proof['front_jaw_combined_screen_MPa'],proof['rear_hinge_pad_bending_MPa'])<brief_screen,
 'box150N_under_assumed_6MPa':boxstress<sustained_screen,
 'floor_washer_300N_bearing_under_6MPa':300/(math.pi*(6**2-2.2**2))<sustained_screen,
 'steel_washer_max_under_100MPa_screen':maxcase['steel_fender_washer_bending_screen_MPa']<100,
 'roof_deflection_max_under_1mm_assumed_E':maxcase['roof_bridge_simple_beam_deflection_mm']<1,
}
report=dict(revision='T14',passed=all(checks.values()),checks=checks,
 method='Simple beam/net-section and bearing screens; no FEA,stress concentrations,joint slip or creep-life prediction.',
 assumptions=dict(temperature_target_C=60,ASA_effective_E_MPa=E,ASA_sustained_screen_MPa=sustained_screen,ASA_brief_screen_MPa=brief_screen,hot_values_are_designer_assumptions=True,solid_infill_required=True,roof_net_depth_mm=net_bridge_depth,roof_loaded_thickness_mm=seat_t,physical_proof=False),
 spring_cases=cases,box_sidewall_only_bending_MPa=boxstress,floor_spreader_300N_bearing_MPa=300/(math.pi*(6**2-2.2**2)),floor_spreader_note='Four recessed12OD steel washers under stock spacers;300N per-seat sensitivity includes assumed bolt preload,not a published tightening torque.',closed_box_4Nm_torsion_shear_MPa=torsion,
 clamp_preload_note='Use flat washers and captive nuts. Snug without crushing; published metal bolt torques are unsuitable for ASA. Actual grip/retightening/creep require hot-cycle check.',
 actual_motor_thermal_qualification=False,
 source='https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2024/05/bc8551ef-tds_prusament-asa_2024_en.pdf',
 source_scope='ASA supplier room-temperature data/HDT and print dependence only; not a source for the assumed hot allowables.')
(R/'output/load_screen.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2));assert report['passed']
