"""Independent Q6 axle screening; stdlib only, no CAD/BOM mutations.

Numerical section integration includes the centroid shift of a D-section.
K=2 is a stipulated screening allowance, not a measured stress concentration.
"""
import json
import math
from pathlib import Path


def d_section(diameter, across_flat, divisions=200_000):
    radius = diameter / 2
    flat_y = across_flat - radius
    dy = (flat_y + radius) / divisions
    area = first = raw_ix = iy = 0.0
    for i in range(divisions):
        y = -radius + (i + 0.5) * dy
        half_width = math.sqrt(max(0, radius**2 - y**2))
        strip = 2 * half_width * dy
        area += strip
        first += y * strip
        raw_ix += y**2 * strip
        iy += 2 * half_width**3 * dy / 3
    centroid_y = first / area
    ix = raw_ix - area * centroid_y**2
    # For any boundary point, maximize normal stress over unit bending-moment
    # direction. The expression follows unsymmetric bending in principal axes.
    maximum = 0.0
    for i in range(divisions):
        theta = 2 * math.pi * i / divisions
        x, y = radius * math.cos(theta), radius * math.sin(theta)
        if y <= flat_y:
            maximum = max(maximum, math.hypot((y-centroid_y)/ix, x/iy))
    # Include the two flat/circle intersection points exactly.
    half_flat = math.sqrt(radius**2 - flat_y**2)
    maximum = max(maximum, math.hypot((flat_y-centroid_y)/ix, half_flat/iy))
    return dict(diameter_mm=diameter, across_flat_mm=across_flat,
                area_mm2=area, centroid_y_mm=centroid_y,
                Ixx_mm4=ix, Iyy_mm4=iy,
                worst_rotating_bending_section_modulus_mm3=1/maximum,
                worst_bending_stress_per_Nmm=maximum)


def calculate():
    diameter = 5.983  # minimum proposed 5.985 +/- .002 journal/body
    section = d_section(diameter, 5.425)  # minimum 5.45 +/- .025 flat
    span, overhang, d_start = 12.0, 24.7, 21.2
    torque, elastic_modulus = 1350.0, 190_000.0
    kb = kt = 2.0
    conservative_torsion_core = 4.85
    sy_min, sut_min = 1000.0, 1070.0  # H1025 bar, manufacturer minima at RT
    sy_design = sy_min * 0.9  # explicit assumed hot/environment allowance
    endurance = 538.0 * 0.5  # explicit assumption; NOT certified fatigue strength
    torsion = 16 * torque / (math.pi * conservative_torsion_core**3)
    cases = []
    for force in [50, 60, 75, 100, 150]:
        front, rear = force*(1+overhang/span), force*overhang/span
        sigma_round = 32 * force * overhang / (math.pi * diameter**3)
        tau_round = 16 * torque / (math.pi * diameter**3)
        round_vm = math.sqrt(sigma_round**2 + 3*tau_round**2)
        # Conservatively apply the full D cross-section all the way back to the
        # beginning of its gradual runout; real area there is larger.
        sigma_d = force * d_start * section['worst_bending_stress_per_Nmm']
        d_vm = math.sqrt((kb*sigma_d)**2 + 3*(kt*torsion)**2)
        service_torque = 5 * 4.4482216152605 * 25.4  # 5 lbf traction, N mm
        service_tau = torsion * service_torque / torque
        cases.append(dict(
            radial_load_N=force, front_bearing_N=front, rear_bearing_N=rear,
            bearing_C0_to_max_reaction=89*9.80665/front,
            round_nominal_bending_MPa=sigma_round,
            round_nominal_torsion_MPa=tau_round,
            round_nominal_von_mises_MPa=round_vm,
            round_with_K2_von_mises_MPa=2*round_vm,
            D_nominal_bending_MPa=sigma_d,
            D_conservative_torsion_MPa=torsion,
            D_with_K2_von_mises_MPa=d_vm,
            D_hot_derated_yield_ratio=sy_design/d_vm,
            deflection_upper_mm_if_entire_beam_had_D_Imin=(
                force*overhang**2*(span+overhang)
                /(3*elastic_modulus*min(section['Ixx_mm4'], section['Iyy_mm4']))),
            assumed_Goodman_ratio_at_1p35Nm_mean=(
                1/(kb*sigma_d/endurance + math.sqrt(3)*kt*torsion/sut_min)),
            assumed_fully_reversed_combined_ratio_at_1p35Nm=endurance/d_vm,
            assumed_Goodman_ratio_at_5lbf_traction_torque=(
                1/(kb*sigma_d/endurance + math.sqrt(3)*kt*service_tau/sut_min))))
    pull = 5*4.4482216152605
    normal = pull/.4
    return dict(
        scope='Conditional static axle screen and illustrative fatigue sensitivity, not mechanism or fatigue qualification.',
        material='Specified wrought ASTM A564 Type 630 / UNS S17400, condition H1025; require material and heat-treatment certificates.',
        diameter_min_mm=diameter, across_flat_min_mm=5.425,
        diameter_max_mm=5.987, assumed_bearing_mean_bore_mm=[5.992,6.000],
        resulting_nominal_diametral_clearance_mm=[0.005,0.017],
        bearing_tolerance_note='Only valid if selected SMB order confirms Normal bore 0/-8 um; single-bore variation also requires inspection.',
        D_section=section,
        assumptions=dict(K_bending=kb,K_torsion=kt,torque_Nmm=torque,
                         torsion_core_mm=conservative_torsion_core,
                         bearing_span_mm=span,wheel_overhang_mm=overhang,
                         D_section_arm_mm=d_start,E_MPa=elastic_modulus,
                         room_temperature_yield_min_MPa=sy_min,
                         room_temperature_UTS_min_MPa=sut_min,
                         hot_yield_design_allowance_MPa=sy_design,
                         fatigue_assumed_design_allowance_MPa=endurance,
                         fatigue_note='50% of typical 538 MPa rotating-beam 1e8-cycle result; arbitrary sensitivity allowance, not purchased shaft guarantee.'),
        idealized_5lbf_load=dict(tangential_N=pull,normal_N=normal,
                                combined_radial_N=math.hypot(pull,normal),
                                wheel_torque_Nm=pull*.0254,
                                note='Ignores reversal/preload leverage, installed spring overshoot, friction variation and pulley rope/contact radius difference.'),
        cases=cases,physical_validation=False,fatigue_qualified=False)


if __name__ == '__main__':
    result=calculate()
    Path(__file__).with_name('shaft_calculations.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
