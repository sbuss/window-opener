"""Explicit engineering screens, not measured installed temperatures or ampacity."""
from pathlib import Path
import json, math

R = Path(__file__).resolve().parent
wire_max_mm = .064 * 25.4
conduit_id_mm = 9.8
fill = 10 * (wire_max_mm / conduit_id_mm) ** 2
assert fill < .40
r_pair_70 = 2 * 16.2 / 304.8 * (1 + .00393 * (70 - 20))
wire = dict(wires=10, wire='Alpha3051 stranded22AWG', wire_max_diameter_mm=wire_max_mm,
            conduit='HG-HI13', conduit_id_mm=conduit_id_mm,
            area_fill_percent=100 * fill, maximum_route_m=3,
            nominal_loop_drop_V_at_048A_70C=r_pair_70 * 3 * .48,
            nominal_loop_drop_V_at_16A_70C=r_pair_70 * 3 * 1.6,
            catalog_conduit_min_bend_mm=25, wire_min_bend_mm=wire_max_mm * 10,
            design_loop_radius_mm=75, initial_free_flex_length_mm=400,
            assumed_copper_CTE_resistance_per_K=.00393,
            dynamic_flex_life_qualified=False, stiffness_load_measured=False)
boxes = [('selected1554V2GY', .240, .160, .090), ('small120x90x60_sensitivity', .120, .090, .060)]
heat=[]
for name,l,w,h in boxes:
    area=l*w + 2*h*(l+w)  # wall-mounted back excluded
    for hi,ho in [(2,3),(4,6)]:
        resistance=(1/hi + .003/.2 + 1/ho)/area
        for logic_a in (.25,.35):
            for ambient in (38,50):
                driver_w=.48**2*1.1 + 12*.010
                buck_w=5*logic_a*(1/.85-1)
                heat_w=5*logic_a/.85 + .10 + driver_w + .48**2*.1
                air=ambient+resistance*heat_w
                heat.append(dict(box=name, exterior_mm=[l*1000,w*1000,h*1000],
                    external_ambient_C=ambient, logic_5V_budget_A=logic_a,
                    motor_current_A=.48, motor_duty=1., five_face_area_m2=area,
                    convection_inside_outside_W_m2K=[hi,ho], assumed_box_R_K_W=resistance,
                    total_heat_W=heat_w, predicted_internal_air_C=air,
                    logic_85C_air_screen_pass=air<85,
                    assumed_driver_Rja_K_W=[41.1,80,120],
                    driver_Tj_C=[air+driver_w*t for t in (41.1,80,120)],
                    buck_Tj_C_at_assumed_160K_W=air+buck_w*160))
selected=[x for x in heat if x['box']=='selected1554V2GY' and x['external_ambient_C']==50]
assert all(x['logic_85C_air_screen_pass'] for x in selected)
assert any(not x['logic_85C_air_screen_pass'] for x in heat if x['box'].startswith('small') and x['external_ambient_C']==50)
assert all(x['driver_Tj_C'][1]<125 for x in selected)
out=dict(scope='Calculated packing,voltage drop and steady heat sensitivity only;not physical qualification',
         physical_validated=False, assumptions=dict(no_sun_on_controller=True, wall_k_W_mK=.2,
         wall_m=.003, buck_efficiency=.85, assumed_driver_hot_ohms=1.1,
         logic_power_includes_all_downstream_heat=True, whole_board_thermal_rating_known=False),
         harness=wire, heat_cases=heat)
(R/'sizing_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'Conduit fill {100*fill:.2f}%;selected box worst50C air {max(x["predicted_internal_air_C"] for x in selected):.2f}C')
