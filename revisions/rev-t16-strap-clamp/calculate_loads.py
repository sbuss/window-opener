"""Net-section static screens for the stock strap concept;not FEA or life proof."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent;P=json.loads((R/'cad/parameters.json').read_text());S=json.loads((R/'output/section_properties.json').read_text());J=json.loads((R/'output/build_report.json').read_text())
assert S['native_sha256']==J['native_sha256'],'Stale net sections'
sec=S['sections'];H=P['rear_hinge_axis_mm'];sx,sz=P['drawbolt_xz_mm'];C=P['front_plate_clamp_center_z_mm'];a=20.0;k=P['compression_spring_rate_N_per_mm'];L=P['spring_nominal_length_mm'];base=P['spring_base_y_mm'];free=P['compression_spring_free_mm'];solid=P['compression_spring_solid_height_mm'];E=70000.
# The8OD spreader is clipped by the post's inner/bearing and front/tire reliefs.
# Subtract both circular caps without adding their overlap back:conservative.
def cap(R,d):return R*R*math.acos(d/R)-d*math.sqrt(R*R-d*d)
post_contact_area=math.pi*(4**2-2.2**2)-cap(4,3)-cap(4,2.61)
post_punch_perimeter=2*math.pi*4-2*4*math.acos(3/4)-2*4*math.acos(2.61/4)
#6105-T5 minimum yield240MPa from primary extrusion references. Ten percent
#temperature derating at60C is an explicit design assumption,not a test result.
upper_yield_screen=240*.9;upper_allowable=upper_yield_screen/1.5
travel=[]
for angle in [-.2,-.1,0,.1,.2,.3]:
 t=math.radians(angle);dy=base+L-H[1];dz=sz-H[2];ty=H[1]+dy*math.cos(t)-dz*math.sin(t);tz=H[2]+dy*math.sin(t)+dz*math.cos(t);length=math.hypot(ty-base,tz-sz)
 travel.append(dict(release_deg=angle,length_mm=length,force_N=k*(free-length),remaining_to_solid_mm=length-solid))
Fmax=max(q['force_N']for q in travel);Fsolid=P['compression_spring_load_at_solid_N'];cases=[]
for tag,F in [('nominal',P['spring_reference_force_N']),('sampled_release_max',Fmax),('catalog_load_at_solid_bound',Fsolid),('brief_1_5x_solid_load_screen',1.5*Fsolid)]:
 heel=F*(sz-C)/9;bolts=F+heel
 cross=fore=upper=tau=0
 for row in sec['T_cross']:
  x=row['position_mm'];cross=max(cross,bolts*max(0,a-abs(x))/2/row['section_modulus_mm3'])
  # Rectangular thin-strip torsion bound,coefficient6,full net width from CAD.
  width=row['area_mm2']/4;W=width*4**2/6;tau=max(tau,F*(sz-C)/2/W)
 for row in sec['T_fore']:
  z=row['position_mm'];m=-heel*max(0,z-(C-9))+bolts*max(0,z-C)-F*max(0,z-sz);fore=max(fore,abs(m)/row['section_modulus_mm3'])
 for row in sec['Upper_strip']:
  x=row['position_mm'];upper=max(upper,bolts*max(0,a-abs(x))/2/row['section_modulus_mm3'])
 vm=math.sqrt(cross**2+fore**2+cross*fore+3*tau**2)
 roof=max(F*max(0,20-abs(row['position_mm']))/2/row['section_modulus_mm3']for row in sec['Spring_crossbar'])
 roof_bound=F*40/4/min(row['section_modulus_mm3']for row in sec['Spring_crossbar'])
 # Carry the whole clamp tension in one bolt as an unequal-load screen.
 boltstress=bolts/8.78;headarea=math.pi*(3.8**2-3.2**2)
 # M3 small washer bears on the stock aluminum anchor,not ASA.
 anchorarea=math.pi*(3.5**2-2.25**2)
 cases.append(dict(case=tag,force_N=F,T_heel_contact_reaction_N=heel,total_clamp_bolt_tension_N=bolts,T_cross_bending_MPa=cross,T_fore_bending_MPa=fore,T_torsion_bound_MPa=tau,T_combined_von_Mises_bound_MPa=vm,upper_strip_bending_MPa=upper,single_M4_bolt_tension_MPa=boltstress,single_button_head_annulus_bearing_MPa=bolts/headarea,aluminum_anchor_bending_MPa=roof,aluminum_anchor_global_minimum_section_bound_MPa=roof_bound,spring_M3_bolt_tension_MPa=F/5.03,spring_lower_washer_ring_bending_MPa=F*.625/(2*math.pi*2.65*.5**2/6),spring_head_washer_ring_bending_MPa=F*.4/(2*math.pi*2.75*.5**2/6),spring_anchor_washer_ring_bending_MPa=F*((2.25**2-1.5**2)/(2.75**2-1.5**2))*.75/(2*math.pi*2.25*.5**2/6),aluminum_anchor_washer_bearing_MPa=F/anchorarea,aluminum_anchor_front_edge_punch_shear_MPa=F/(math.pi*7*4/2),ASA_post_washer_bearing_MPa=F/2/post_contact_area,ASA_post_ceiling_punch_shear_MPa=F/2/(post_punch_perimeter*P['bridge_post_ceiling_mm'])))
nom,operating,bound,brief=cases
checks={
 'nominal_hinge_moment_preserved':abs(nom['force_N']*(sz-H[2])-P['spring_reference_moment_Nmm'])<1e-5,
 'spring_all_samples_above_solid_with_0_3mm_margin':min(q['remaining_to_solid_mm']for q in travel)>.3,
 'spring_all_samples_below_catalog_solid_load':Fmax<Fsolid,
 'T_plate_nominal_screen_125MPa':bound['T_combined_von_Mises_bound_MPa']<125,
 'T_plate_brief_screen_187_5MPa':brief['T_combined_von_Mises_bound_MPa']<187.5,
 'upper_plate_point_contact_under_derated_yield_over1_5':bound['upper_strip_bending_MPa']<upper_allowable,
 'upper_plate_brief_point_contact_below_derated_yield':brief['upper_strip_bending_MPa']<upper_yield_screen,
 'spring_M3_tension_screen_200MPa':bound['spring_M3_bolt_tension_MPa']<200,
 'M4_nominal_tension_screen_200MPa':bound['single_M4_bolt_tension_MPa']<200,
 'head_bearing_screen_100_150MPa':bound['single_button_head_annulus_bearing_MPa']<100 and brief['single_button_head_annulus_bearing_MPa']<150,
 'aluminum_anchor_bending_screen_125_187_5MPa':bound['aluminum_anchor_global_minimum_section_bound_MPa']<125 and brief['aluminum_anchor_global_minimum_section_bound_MPa']<187.5,
 'aluminum_anchor_washer_bearing_screen_100_150MPa':bound['aluminum_anchor_washer_bearing_MPa']<100 and brief['aluminum_anchor_washer_bearing_MPa']<150,
 'aluminum_anchor_edge_punch_screen_100_150MPa':bound['aluminum_anchor_front_edge_punch_shear_MPa']<100 and brief['aluminum_anchor_front_edge_punch_shear_MPa']<150,
 'ASA_post_bearing_screen_6_10MPa':bound['ASA_post_washer_bearing_MPa']<6 and brief['ASA_post_washer_bearing_MPa']<10,
 'ASA_post_punch_screen_3_5MPa':bound['ASA_post_ceiling_punch_shear_MPa']<3 and brief['ASA_post_ceiling_punch_shear_MPa']<5,
 'spring_washer_ring_bending_screen_150_225MPa':max(bound[k]for k in ['spring_lower_washer_ring_bending_MPa','spring_head_washer_ring_bending_MPa','spring_anchor_washer_ring_bending_MPa'])<150 and max(brief[k]for k in ['spring_lower_washer_ring_bending_MPa','spring_head_washer_ring_bending_MPa','spring_anchor_washer_ring_bending_MPa'])<225,
 'stock_guide_length_plus_tolerance_clears_shortest_spring':min(q['length_mm']for q in travel)-.05-(7+.13)-2.25*math.sin(math.radians(.3))>.05,
 'no_nominal_lateral_spring_torque':sx==0,
 'retained_rear_bracket_conservative_209N_screen':6*209.066416*24/((50.8-2*7.3)*3.175**2)<125,
 'floor_washer_300N_bearing_screen_6MPa':300/(math.pi*(6**2-2.2**2))<6,
}
report=dict(revision='T16.1 factory-hole straps',native_sha256=J['native_sha256'],passed=all(checks.values()),checks=checks,method='Finite-grid net CAD sections;simple beam and rectangular-strip torsion bound;worst-sign biaxial bending plus torsion. No FEA,stress concentrations,joint slip,preload,hot fatigue or creep-life qualification.',assumptions=dict(aluminum_screen_MPa=125,brief_aluminum_screen_MPa=187.5,anchor_material='6105-T5 aluminum4mm',upper_min_yield_reference_MPa=240,upper_temperature_derating_assumption=.9,upper_point_contact_allowable_MPa=upper_allowable,upper_yield_reference='https://catalogs.8020.net/data/uni19flx/011/html/export/80-20%20Inc.%20University%20Booklet.pdf',post_supported_washer_area_mm2=post_contact_area,post_supported_punch_perimeter_mm=post_punch_perimeter,ASA_post_bearing_screen_MPa=6,ASA_post_punch_screen_MPa=3,temperature_target_C=60,hot_allowables_are_designer_assumptions=True,spring_rate_and_free_length_are_nominal=True,whole_clamp_tension_on_one_M4=True,washer_ring_load_assumption='Uniform circumferential coil load;0.625mm lower-seat overhang,0.4mm upper-seat span;uniform nut annulus pressure for lower-anchor washer',spring_load_at_solid_is_not_recommended_working_load=True,physical_proof=False),spring_cases=cases,spring_motion=travel,commissioning='Set preload by loaded spring length8.12mm at neutral and verify remaining travel;minimum sampled height~7.26mm. Do not run against coil bind. Actual spring rate/tolerance,washer seating,clamp slip and hot ASA creep require physical commissioning. A purchased-stock assembly is not physically proven by CAD.')
(R/'output/load_screen.json').write_text(json.dumps(report,indent=2)+'\n');print('LOAD_PASS',report['passed'],'FAILED',[k for k,v in checks.items()if not v]);print(json.dumps(bound,indent=2));print(json.dumps(travel,indent=2));assert report['passed']
