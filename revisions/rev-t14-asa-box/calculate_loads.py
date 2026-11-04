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
 # Front jaw: conservative effective48mm strip,16.5mm fore/aft cantilever,
 # plus an independently screened off-center cross-bending component.
 jaw_fore=6*F*abs(61.81+P['asa_crosspin_xyz_mm'][2])/(48*12**2)
 rear_hinge=6*F*20/(44*11**2)
 roof_fore=6*F*20.19/(76*12**2)
 # Positive normal reactions at the rear cross-pin and front underside heel.
 # Heel patch spansZ=-37.31..-22.81;its centroid is-30.06. This includes the
 # spring's fore/aft overhang rather than treating pin load as simplyF.
 pin_load=F*((61.81-30.06)/(abs(P['asa_crosspin_xyz_mm'][2])-30.06));heel_load=pin_load-F
 # Equal/opposite transverse contact-centroid offsets balanceX=-18mm spring
 # eccentricity. Both centroids must remain inside the16.51mm steel strip.
 contact_centre=18*F/(pin_load+heel_load)
 heel_contact_width=3*(16.51/2-contact_centre) # triangular edge pressure
 heel_peak=2*heel_load/(heel_contact_width*14.5)
 # Replace the former47mm washer-support model with the actual pin/heel
 # system. Bound cheek reaction locations by their outer faces(+/-25mm),
 # sweep admissible pin/heel contact centroids within the steel strip,and
 # check section loss through the6mm-travel/5.5mm-wide drawbolt slot.
 a=P['asa_front_cheek_outer_x_mm'];half_strip=16.51/2
 heel_min=max(-half_strip,(18*F-pin_load*half_strip)/heel_load)
 heel_max=min(half_strip,(18*F+pin_load*half_strip)/heel_load)
 jaw_cross=0.;cross_moment=0.;cross_location=None
 slot_x=[-18-2.75+5.5*i/100 for i in range(101)]
 for i in range(2001):
  xh=heel_min+(heel_max-heel_min)*i/2000
  xp=(-18*F+heel_load*xh)/pin_load
  left_reaction=pin_load*(a-xp)/(2*a)
  for xx in [-a,-18,xh,a]+slot_x:
   moment=abs(left_reaction*(xx+a)-F*max(0,xx+18)-heel_load*max(0,xx-xh))
   cut_depth=6+2*math.sqrt(max(0,2.75**2-(xx+18)**2)) if abs(xx+18)<=2.75 else 0
   stress=6*moment/((53.19-cut_depth)*12**2)
   cross_moment=max(cross_moment,moment)
   if stress>jaw_cross:jaw_cross=stress;cross_location=dict(section_x_mm=xx,heel_centroid_x_mm=xh,pin_centroid_x_mm=xp,net_section_depth_mm=53.19-cut_depth)

 cheek_t=P['asa_front_cheek_outer_x_mm']-P['asa_front_cheek_inner_x_mm']
 bearing=pin_load/(5*cheek_t) # deliberately put entire reaction on one cheek
 upper_ligament=-16.3-(-24.5+2.65)
 # Fore shear plane loses some inner top material to the casting relief.
 # Integrate its remaining ligament across cheek thickness;rear plane is full.
 dx=cheek_t/2000
 fore_area=sum(max(0,min(-16.3,-math.sqrt(max(0,22**2-(P['asa_front_cheek_inner_x_mm']+(i+.5)*dx)**2)))+21.85)*dx for i in range(2000))
 shear_area=fore_area+cheek_t*upper_ligament
 cheek_shear=pin_load/shear_area
 cheek_net=pin_load/(cheek_t*(30-5.3))
 pin_span=P['asa_front_cheek_outer_x_mm']+P['asa_front_cheek_inner_x_mm']
 pin_moment=pin_load*pin_span/4 # conservative central point contact
 pin_stress=32*pin_moment/(math.pi*5**3)
 pin_deflection=pin_load*pin_span**3/(48*200000*(math.pi*5**4/64))
 # Roof nut has a12OD spreader and four millimetres of ASA above its pocket.
 roof_per_bolt=F/4 # four nearest fasteners conservatively take the full load
 washer_pressure=roof_per_bolt/(math.pi*(6**2-2.2**2))
 roof_punch=roof_per_bolt/(2*math.pi*6*3.8)
 cases.append(dict(force_N=F,roof_bridge_bending_MPa=bridge_stress,
 roof_bridge_simple_beam_deflection_mm=bridge_deflection,
 roof_foreaft_bending_MPa=roof_fore,front_jaw_foreaft_MPa=jaw_fore,
 front_jaw_cross_bending_MPa=jaw_cross,front_jaw_cross_max_moment_Nmm=cross_moment,front_jaw_cross_governing_section=cross_location,front_jaw_combined_screen_MPa=jaw_fore+jaw_cross,
 rear_hinge_pad_bending_MPa=rear_hinge,crosspin_reaction_N=pin_load,heel_reaction_N=heel_load,
 contact_centroid_offset_x_mm=contact_centre,heel_triangular_contact_width_mm=heel_contact_width,heel_peak_bearing_MPa=heel_peak,
 cheek_bearing_MPa=bearing,cheek_shear_out_MPa=cheek_shear,cheek_net_tension_MPa=cheek_net,crosspin_bending_MPa=pin_stress,crosspin_deflection_mm=pin_deflection,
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
 'contact_centroids_within_yoke':all(q['contact_centroid_offset_x_mm']<16.51/2 for q in cases),
 'heel_peak_bearing_under_assumed_6MPa':maxcase['heel_peak_bearing_MPa']<sustained_screen,
 'cheek_bearing_under_assumed_6MPa':maxcase['cheek_bearing_MPa']<sustained_screen,
 'cheek_shear_out_under_assumed_3MPa':maxcase['cheek_shear_out_MPa']<sustained_screen/2,
 'cheek_net_tension_under_assumed_6MPa':maxcase['cheek_net_tension_MPa']<sustained_screen,
 'brief_cheek_and_heel_under_assumed_10MPa':max(proof['cheek_bearing_MPa'],proof['heel_peak_bearing_MPa'])<brief_screen,
 'brief_cheek_shear_under_assumed_5MPa':proof['cheek_shear_out_MPa']<brief_screen/2,
 'stock_pin_all_cases_under_half_published_tensile':max(q['crosspin_bending_MPa']for q in cases)<(140000*.006894757293)/2,
 'roof_deflection_max_under_1mm_assumed_E':maxcase['roof_bridge_simple_beam_deflection_mm']<1,
}
report=dict(revision='T14',passed=all(checks.values()),checks=checks,
 method='Simple beam/net-section and bearing screens; no FEA,stress concentrations,joint slip or creep-life prediction.',
 assumptions=dict(temperature_target_C=60,ASA_effective_E_MPa=E,ASA_sustained_screen_MPa=sustained_screen,ASA_brief_screen_MPa=brief_screen,hot_values_are_designer_assumptions=True,solid_infill_required=True,cheek_whole_pin_reaction_on_one_side=True,heel_patch_depth_mm=14.5,heel_patch_centroid_z_mm=-30.06,cheek_casting_relief_in_shear_area=True,jaw_cross_support_bound_x_mm=[-25,25],jaw_cross_contact_centroid_samples=2001,jaw_cross_slot_section_samples=101,jaw_combination='Sum of separate absolute bending maxima;conservative scalar screen,not a stress tensor or single-point FEA.',pin_smooth_diameter_mm=5,pin_tensile_psi=140000,pin_bending_screen_fraction_of_tensile=.5,pin_strength_source='https://www.mcmaster.com/products/metric-steel-shoulder-screws/',roof_net_depth_mm=net_bridge_depth,roof_loaded_thickness_mm=seat_t,physical_proof=False),
 spring_cases=cases,box_sidewall_only_bending_MPa=boxstress,floor_spreader_300N_bearing_MPa=300/(math.pi*(6**2-2.2**2)),floor_spreader_note='Four recessed12OD steel washers under stock spacers;300N per-seat sensitivity includes assumed bolt preload,not a published tightening torque.',closed_box_4Nm_torsion_shear_MPa=torsion,
 clamp_preload_note='Front clevis is seated by the spring load;cross-pin nut is retention only,not vertical jaw preload. Use flat washers and captive nuts elsewhere. Snug without crushing; published metal bolt torques are unsuitable for ASA. Actual grip/retightening/creep require hot-cycle check.',
 actual_motor_thermal_qualification=False,
 source='https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2024/05/bc8551ef-tds_prusament-asa_2024_en.pdf',
 source_scope='ASA supplier room-temperature data/HDT and print dependence only; not a source for the assumed hot allowables.')
(R/'output/load_screen.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2));assert report['passed']
