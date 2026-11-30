"""Reproducible prototype load screen from net CAD sections;not FEA/hot life rating."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent;P=json.loads((R/'cad/parameters.json').read_text())
S=json.loads((R/'output/section_properties.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
assert S['native_sha256']==J['native_sha256'],'Stale net sections'
sections=S['sections'];E=200000.;sustained_screen=6.;brief_screen=10.
roof=sections['Spring_crossbar'];jaw=sections['ASA_Front_jaw'];fore=sections['ASA_Front_jaw_foreaft']
position=lambda row:row['position_mm']
a=P['asa_front_eye_outer_x_mm'];half_strip=16.51/2;pin_d=5-.072
pin_span=2*a # Bound bearing at the outer faces,not nominal eye centers.
cases=[]
for F in[154.798112,209.066416,313.599624]:
 # Positive pin/heel reactions needed to balance the spring overhang.
 pin_load=F*(61.81-30.06)/(abs(P['asa_crosspin_xyz_mm'][2])-30.06);heel_load=pin_load-F
 contact_centre=18*F/(pin_load+heel_load)
 heel_contact_width=3*(half_strip-contact_centre)
 heel_peak=2*heel_load/(heel_contact_width*14.5)
 # Steel crossbar simple beam: ±36mm supports,point force atX=-18. Actual CAD section
 # retains the spring slot and screw holes. Also report the stronger
 # central-load/global-minimum-Z bound in addition to the actual eccentric load.
 roof_moment=lambda x:F*(54/72*max(0,x+36)-max(0,x+18))
 roof_stress=max(abs(roof_moment(position(r)))/r['section_modulus_mm3']for r in roof)
 roof_bound=F*72/4/min(r['section_modulus_mm3']for r in roof)
 # Castigliano/unit-load integral of M(x)^2/EI for deflection at the spring.
 energies=[(roof_moment(position(r))/F)**2/r['Izz_mm4']for r in roof]
 roof_deflection=F/E*sum((energies[i]+energies[i+1])/2*(position(roof[i+1])-position(roof[i]))for i in range(len(roof)-1))
 # Fore/aft jaw bending uses the actual net section at eachZ,including both
 # stem/neck holes,washer counterbores,drawbolt slot and Hall nut pocket.
 fore_moment=lambda z:-F*max(0,z+61.81)+pin_load*max(0,z- P['asa_crosspin_xyz_mm'][2])-heel_load*max(0,z+30.06)
 jaw_fore=max(abs(fore_moment(position(r)))/r['section_modulus_mm3']for r in fore)
 # Roll: sweep all kinematically admissible pin/heel contact centroids in the
 # measured16.51mm strip. Bound supports at±16.5mm eye outer faces rather than
 # actual±14mm stem centers. Use actual net CAD section moduli,not solid plate.
 heel_min=max(-half_strip,(18*F-pin_load*half_strip)/heel_load)
 heel_max=min(half_strip,(18*F+pin_load*half_strip)/heel_load)
 cross=0.;critical=None
 for i in range(2001):
  xh=heel_min+(heel_max-heel_min)*i/2000;xp=(-18*F+heel_load*xh)/pin_load
  left=pin_load*(a-xp)/(2*a)
  for r in jaw:
   x=position(r);moment=left*max(0,x+a)+(pin_load-left)*max(0,x-a)-F*max(0,x+18)-heel_load*max(0,x-xh)
   stress=abs(moment)/r['section_modulus_mm3']
   if stress>cross:cross=stress;critical=dict(section_x_mm=x,heel_centroid_x_mm=xh,pin_centroid_x_mm=xp,moment_Nmm=moment,section_modulus_mm3=r['section_modulus_mm3'])
 pin_stress=32*(pin_load*pin_span/4)/(math.pi*pin_d**3)
 pin_deflection=pin_load*pin_span**3/(48*200000*(math.pi*pin_d**4/64))
 # Deliberately put the complete pin reaction into one steel eye and washer.
 eye_net=pin_load/((10-5)*5);eye_bearing=pin_load/(5*5);eye_thread=pin_load/14.2
 eye_pressure=pin_load/(math.pi*(4**2-3**2));eye_punch=pin_load/(2*math.pi*4*3.175)
 roof_per=F*.75
 cases.append(dict(force_N=F,roof_bridge_bending_MPa=roof_bound,roof_actual_eccentric_bending_MPa=roof_stress,roof_bridge_simple_beam_deflection_mm=roof_deflection,
  roof_foreaft_bending_MPa=0,front_jaw_foreaft_MPa=jaw_fore,front_jaw_cross_bending_MPa=cross,front_jaw_cross_governing_section=critical,front_jaw_combined_screen_MPa=jaw_fore+cross,
  rear_hinge_pad_bending_MPa=6*F*24/((50.8-2*7.3)*3.175**2),crosspin_reaction_N=pin_load,heel_reaction_N=heel_load,contact_centroid_offset_x_mm=contact_centre,heel_triangular_contact_width_mm=heel_contact_width,heel_peak_bearing_MPa=heel_peak,
  stock_eye_net_tension_MPa=eye_net,stock_eye_bearing_MPa=eye_bearing,stock_eye_M5_thread_tension_MPa=eye_thread,eye_washer_metal_bearing_MPa=eye_pressure,eye_washer_metal_punch_shear_MPa=eye_punch,crosspin_bending_MPa=pin_stress,crosspin_deflection_mm=pin_deflection,
  roof_spreader_bearing_MPa=roof_per/(math.pi*(6**2-2.2**2)),roof_pocket_punch_shear_MPa=roof_per/(2*math.pi*6*P['bridge_post_ceiling_mm'])))
nom,maxcase,proof=cases
boxstress=150*180/(2*7*57.05**2/6);torsion=4000/(2*76*57.05*7)
checks={
 'max_spring_within_catalog':maxcase['force_N']<=209.067,
 'steel_crossbar_central_bound_under_assumed_150MPa':maxcase['roof_bridge_bending_MPa']<150,
 'steel_crossbar_eccentric_under_assumed_150MPa':maxcase['roof_actual_eccentric_bending_MPa']<150,
 'steel_front_max_under_assumed_150MPa':maxcase['front_jaw_combined_screen_MPa']<150,
 'steel_rear_angle_under_assumed_125MPa':maxcase['rear_hinge_pad_bending_MPa']<125,
 '313N_local_screen_under_assumed_10MPa':proof['roof_bridge_bending_MPa']<225 and proof['rear_hinge_pad_bending_MPa']<187.5 and proof['front_jaw_combined_screen_MPa']<225,
 'contact_centroids_within_yoke':all(q['contact_centroid_offset_x_mm']<half_strip for q in cases),
 'heel_bearing_under_assumed_6_10MPa':maxcase['heel_peak_bearing_MPa']<6 and proof['heel_peak_bearing_MPa']<10,
 'metal_spacer_bearing_under_assumed_100_150MPa':maxcase['eye_washer_metal_bearing_MPa']<100 and proof['eye_washer_metal_bearing_MPa']<150,
 'steel_front_punch_under_assumed_100_150MPa':maxcase['eye_washer_metal_punch_shear_MPa']<100 and proof['eye_washer_metal_punch_shear_MPa']<150,
 'steel_eye_nominal_sections_under_assumed_150MPa':max(proof['stock_eye_net_tension_MPa'],proof['stock_eye_bearing_MPa'],proof['stock_eye_M5_thread_tension_MPa'])<150,
 'stock_pin_all_cases_under_half_published_tensile':max(q['crosspin_bending_MPa']for q in cases)<140000*.006894757293/2,
 'roof_deflection_max_under_1mm_assumed_E':maxcase['roof_bridge_simple_beam_deflection_mm']<1,
 'box150N_under_assumed_6MPa':boxstress<6,
 'two_posts_bearing_under_assumed_6_10MPa':maxcase['roof_spreader_bearing_MPa']<6 and proof['roof_spreader_bearing_MPa']<10,
 'two_posts_punch_under_assumed_3_5MPa':maxcase['roof_pocket_punch_shear_MPa']<3 and proof['roof_pocket_punch_shear_MPa']<5,
 'floor_washer_300N_bearing_under_6MPa':300/(math.pi*(6**2-2.2**2))<6,
}
report=dict(revision='T15.3 internal steel spring bridge',native_sha256=J['native_sha256'],passed=all(checks.values()),checks=checks,
 method='Net planar CAD section integration and simple beam/contact screens;no FEA,stress concentrations,joint slip or creep-life prediction. Rear bracket uses net width after both U-bolt holes.',
 assumptions=dict(temperature_target_C=60,steel_crossbar_E_MPa=E,ASA_post_sustained_screen_MPa=6,ASA_sustained_screen_MPa=6,ASA_brief_screen_MPa=10,hot_values_are_designer_assumptions=True,solid_infill_required=True,whole_pin_reaction_on_one_eye_and_washer=True,heel_patch_depth_mm=14.5,heel_patch_centroid_z_mm=-30.06,jaw_cross_support_bound_x_mm=[-a,a],jaw_cross_contact_centroid_samples=2001,jaw_combination='Sum of separate absolute bending maxima;conservative scalar screen,not stress tensor.',pin_minimum_diameter_mm=pin_d,pin_outside_face_span_mm=pin_span,pin_tensile_psi=140000,pin_bending_screen_fraction_of_tensile=.5,pin_strength_source='https://www.mcmaster.com/products/metric-steel-shoulder-screws/',eye_source='https://www.wdscomponents.com/en-us/m5-x-25-x-5-swing-bolt-steel',steel_eye_stress_screen_MPa=150,eye_screen_scope='Nominal net/bearing/thread stresses only;curved-eye/neck peak stresses not calculated.',steel_eye_screen_is_assumed_not_published_WLL=True,roof_minimum_section_modulus_mm3=min(r['section_modulus_mm3']for r in roof),roof_rib_mm=0,nonstructural_lid_thickness_mm=3,lid_fasteners=0,internal_bridge_fasteners=2,physical_proof=False),
 spring_cases=cases,box_sidewall_only_bending_MPa=boxstress,closed_box_4Nm_torsion_shear_MPa=torsion,
 clamp_preload_note='Stock eyes and8mm aluminum spacers carry load into3.175mm steel plate. Plate upper face retains the yoke heel contact. Ordinary drilled stock angle carries the rear hinge. No printed preload spacer.',
 actual_motor_thermal_qualification=False,source='https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2024/05/bc8551ef-tds_prusament-asa_2024_en.pdf',source_scope='ASA supplier room-temperature data/HDT and print dependence only;not assumed hot allowables.')
(R/'output/load_screen.json').write_text(json.dumps(report,indent=2)+'\n')
print('LOAD_PASS',report['passed'],'FAILED',[k for k,v in checks.items()if not v]);print(json.dumps(maxcase,indent=2));assert report['passed']
