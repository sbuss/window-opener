"""Reproducible thermal SCREENING, not measurement or a qualified device rating.

Run: python3 research/thermal-audit-2026-10-15/calculate.py
All assumed heat-transfer coefficients, power budgets and thermal resistances
are explicit below. No external packages or network required.
"""
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parent
V = 12.0
KGFCM_NM = 0.0980665
TQ = 13.8 * KGFCM_NM
PMECH = TQ * 14 * 2 * math.pi / 60
PMOTOR = V * .48 - PMECH
R20 = V / 1.6  # effective terminal resistance; assumes stall datum at 20 C
ALPHA_CU = .00393  # assumed copper coefficient, not a winding measurement
RDC_PER_M = 16.3 / 304.8  # Alpha datasheet ohm/1000ft -> ohm/m per conductor

def box_model(name, length, width, height):
    # Exclude wall-mounted rear face; all other faces have uniform coefficients.
    area = length * width + 2 * height * (length + width)
    return {
        'name': name, 'dimensions_m': [length, width, height],
        'five_face_area_m2': area,
        'wall_thickness_m_assumed': .003,
        'wall_k_W_per_mK_assumed': .2,
        'thermal_cases': [
            {'h_inside_W_m2K': hi, 'h_outside_W_m2K': ho,
             'R_box_K_W': 1/(hi*area) + .003/(.2*area) + 1/(ho*area)}
            for hi,ho in [(2,3),(4,6)]
        ],
    }

BOXES = [box_model('Hammond1591XXEGY', .19341, .11341, .061),
         box_model('candidateHammond1554V2GY', .240, .160, .091)]
# Current is a total budget for everything downstream of the 5V converter.
# At 0.25A this is >3 times Seeed's documented 75mA active value. It is NOT
# a measured maximum; no battery charging is allowed in this power budget.
ILO = .25
ETA = .85  # assumed lower efficiency for screening, not MPS guaranteed minimum
PBUCK = 5*ILO*(1/ETA-1)
R_DRIVER = 1.10  # ohm hot screening value: 0.68 max at25C x ~1.6 typical curve
I_DRIVER = .010  # TI maximum operating supply current at12V
OTHER = .10  # reserve not included in 5V current budget
results = []
for box in BOXES:
    for tc in box['thermal_cases']:
        for ambient in (50.,70.):
            for current, duty in [(.48,1.),(.70,1.),(1.60,1.),(.48,.10)]:
                pdrv = current**2 * R_DRIVER + V*I_DRIVER
                pshunt = current**2*.1
                # All non-mechanical 5V energy ultimately becomes enclosure heat.
                ptotal = 5*ILO/ETA + OTHER + duty*(pdrv+pshunt)
                tair = ambient + ptotal*tc['R_box_K_W']
                tj = {str(theta): tair+pdrv*theta for theta in (41.1,80.,120.)}
                tbuck = {str(theta): tair+PBUCK*theta for theta in (46.,100.,160.)}
                results.append({
                    'box': box['name'], 'R_box_K_W': tc['R_box_K_W'],
                    'external_ambient_C': ambient,'motor_current_A':current,
                    'motor_run_duty_fraction': duty, 'motor_on_driver_loss_W':pdrv,
                    'average_box_heat_W':ptotal,'internal_air_C':tair,
                    'XIAO85C_air_screen_pass': tair<85,
                    'driver_on_steady_upper_Tj_C_by_assumed_Rja':tj,
                    'driver125C_design_screen_pass_at80K_W':tj['80.0']<125,
                    'driver150C_absolute_screen_pass_at80K_W':tj['80.0']<150,
                    'buck_Tj_C_by_assumed_Rja':tbuck,
                    'buck125C_screen_pass_at160K_W':tbuck['160.0']<125,
                })

cables=[]
for cable, od in [('Alpha1172C',.0041656),('candidateAlpha5102C',.0049784)]:
    for ambient in (50.,70.):
        resistance_pair=2*RDC_PER_M*(1+ALPHA_CU*(ambient-20))
        for current in (.48,.70,1.6):
            q=current**2*resistance_pair
            cables.append(dict(cable=cable,ambient_C=ambient,current_A=current,
                pair_loss_W_per_m=q,loop_drop_V_per_m=current*resistance_pair,
                jacket_rise_C_h3=q/(3*math.pi*od),
                jacket_rise_C_h8=q/(8*math.pi*od),
                note='isolated cable in air; h is assumed; internal conductor gradient, bundling, sun and hot contact omitted'))

report={
 'status':'analytical screening only; no physical thermal qualification',
 'motor':{'rated_torque_Nm':TQ,'rated_speed_rpm':14,'no_load_speed_rpm':18.5,
   'rated_current_A':.48,'rated_input_W':V*.48,'rated_output_W':PMECH,
   'rated_motor_plus_gearbox_heat_W':PMOTOR,'stall_input_upper_W':V*1.6,
   'effective_terminal_R20_ohm_assumed':R20,
   'stall_heat_pulse_J':{str(t):V*1.6*t for t in (.3,.65,1.,60.)},
   'rated_heat_rise_C_by_assumed_total_thermal_resistance_K_W':
     {str(theta):PMOTOR*theta for theta in (5,10,20,40)},
   'hot_stall_current_A_resistance_only':
     {str(temp):V/(R20*(1+ALPHA_CU*(temp-20))) for temp in (50,70)},
   'retained_temperature_limit_C':None,
   'reason':'manufacturer has not supplied thermal resistance, duty or winding/gearbox limits'},
 'enclosure_assumptions':{'box_models':BOXES,'logic_5V_total_budget_A':ILO,
   'buck_efficiency_assumed':ETA,'buck_loss_W':PBUCK,
   'hot_driver_path_resistance_ohm_assumed':R_DRIVER,
   'driver_operating_supply_current_A':I_DRIVER,'other_heat_reserve_W':OTHER,
   'direct_solar_heat_W':0,'battery_charging':False,
   'notes':'uniform interior air and heat flow through five faces; no cable/mount heat sinking; no radiation; no board-to-wall heat strap'},
 'enclosure_cases':results,'cable_cases':cables,
 'mechanical_expansion':{
   'assumed_CTE_per_K':{'aluminum':23.6e-6,'steel':12e-6,'stainless_upper':17.3e-6,'iglideQ_at23C':50e-6},
   '20_to70C_19mm_aluminum_steel_diametral_clearance_increase_mm':19*(23.6e-6-12e-6)*50,
   '20_to70C_15mm_aluminum_steel_endplay_change_magnitude_mm':15*(23.6e-6-12e-6)*50,
   '20_to70C_6mm_stainless_steel_clearance_change_mm':6*(12e-6-17.3e-6)*50,
   '20_to70C_3mm_Q_vs10mm_steel_axial_endplay_consumed_mm':3*50e-6*50-10*12e-6*50,
   'nominal_bushing_endplay_mm':.30,
   'remaining_nominal_bushing_endplay_mm':.30-(3*50e-6*50-10*12e-6*50),
   'uniform_temperature_assumed':True,'actual_supplier_tolerances_qualified':False},
 'capacitor':{'part':'EEUFR1E471','max_operating_C':105,'endurance_h_at105C':6000,
   'ripple_A_rms_100kHz_105C':1.29,'impedance_ohm_100kHz_20C_max':.043,
   'assumed_ESR_heat_W_by_ripple_A':{str(i):i*i*.043 for i in (.25,.48,1.6)},
   'heat_note':'20C 100kHz impedance used only as sensitivity ESR; actual spectrum/hot ESR not measured'},
 'supply_candidate':{'part':'GST60A12-P1J','rated_A_at50C':5.,'derated_A_at70C':2.5,
   'input_A_stall_plus_logic_budget_plus_reserve':1.6+(5*ILO/ETA+OTHER)/12,
   'horizontal_in_free_air_required':True},
 'sensors':{'part':'DS18B20+','bridge':'DS2482S-100+',
   'resolution_bits':11,'max_conversion_ms':375,'schedule_ms':500,'stale_ms':1000,
   'bus_speed':'standard only','DS2482_cap_limit_pF':1000,
   'Alpha5103C_ground_cap_pF_per_m':63/.3048,'assumed_other_bus_cap_pF':100,
   'capacitance_only_max_length_m':(1000-100)/(63/.3048),
   'provisional_max_length_m':3.,'qualified_cable_length_m':None},
 'screened_motor_replacement_rejected':{
   'part':'ServoCity638222','primary_temperature_spec_found':False,
   'reseller_temperature_limit_C':60,'stall_torque_Nm':20*KGFCM_NM,
   'fraction_of_stall_at_ES_rated_torque':TQ/(20*KGFCM_NM),
   'linear_estimated_current_A_at_ES_rated_torque':.08+(1.3-.08)*TQ/(20*KGFCM_NM),
   'linear_estimated_speed_rpm_at_ES_rated_torque':20*(1-TQ/(20*KGFCM_NM)),
   'selection':'not selected; rating, duty and geometry not qualified'},
}
assert 1.9 < PMECH < 2.1
assert 3.7 < PMOTOR < 3.9
assert report['supply_candidate']['input_A_stall_plus_logic_budget_plus_reserve'] < 2.5
assert report['mechanical_expansion']['remaining_nominal_bushing_endplay_mm'] > .29
(ROOT/'results.json').write_text(json.dumps(report,indent=2)+'\n')

lines=['# Calculated thermal screening cases', '',
       'Generated by `calculate.py`; assumed transfer coefficients and module thermal resistances are not measured.', '',
       'Values beyond a component limit are heat-budget failures, not predicted physical temperatures: thermal shutdown, changing losses and material damage invalidate such extrapolation. Stall rows deliberately reject indefinite stall; the controller must interrupt it.', '',
       '| Box | Ambient °C | Motor A / duty | Box W | Air °C | Driver Tj °C at 80 / 120 K/W | Buck Tj °C at 160 K/W |',
       '|---|---:|---:|---:|---:|---:|---:|']
for row in results:
    if row['R_box_K_W'] != BOXES[0 if row['box']=='Hammond1591XXEGY' else 1]['thermal_cases'][0]['R_box_K_W']:
        continue
    lines.append(f"| {row['box']} | {row['external_ambient_C']:.0f} | {row['motor_current_A']:.2f} / {row['motor_run_duty_fraction']:.0%} | {row['average_box_heat_W']:.3f} | {row['internal_air_C']:.1f} | {row['driver_on_steady_upper_Tj_C_by_assumed_Rja']['80.0']:.1f} / {row['driver_on_steady_upper_Tj_C_by_assumed_Rja']['120.0']:.1f} | {row['buck_Tj_C_by_assumed_Rja']['160.0']:.1f} |")
(ROOT/'CALCULATIONS.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({'motor_heat_W':PMOTOR,'motor_output_W':PMECH,
  'box_R_K_W':{b['name']:b['thermal_cases'][0]['R_box_K_W'] for b in BOXES},
  'enclosure_case_count':len(results),'analytical_checks':'PASS; physical qualification NOT PASSED'},indent=2))
