"""Catalog-point screening only: not an installed speed or thermal qualification."""
from pathlib import Path
import hashlib, json
R=Path(__file__).resolve().parent
turns=49
pulley_mm=126
kgf=9.80665
kgfcm_Nm=kgf/100
requirements=json.loads((R/'requirements.json').read_text())

def estimate(tire_mm, litres, free, rated, rated_torque):
    torque=litres*kgf*tire_mm/2000
    rpm=free-(free-rated)*torque/rated_torque
    return dict(differential_water_litres_sensitivity=litres,
                shaft_torque_Nm=torque,estimated_motor_rpm=rpm,
                steady_speed_equivalent_stroke_s=turns*pulley_mm/tire_mm*60/rpm)

compact=[]
for litres in (1,1.2,1.5):
    nominal=estimate(50.8,litres,612,540,2.3*kgfcm_Nm)
    lower=estimate(50.8,litres,551,486,2.3*kgfcm_Nm)
    compact.append(dict(nominal=nominal,lower_catalog_speed_endpoint_sensitivity=lower))
robust=[]
for litres in (1,1.2,1.5,2,3):
    row=estimate(76.2,litres,360,295,31.9*kgfcm_Nm)
    row['estimated_motor_current_A']=1.3+(11-1.3)*row['shaft_torque_Nm']/(31.9*kgfcm_Nm)
    robust.append(row)
report=dict(
    date='2026-10-24',status='screening_only_not_buying_release',
    stroke_time_is_hard_limit=requirements['stroke_time_is_hard_limit'],
    stroke_time_acceptance_basis=requirements['stroke_time_acceptance_basis'],
    preferred_integration_candidate='ServoCity 638284 with existing 50.8 mm tire; timing overrun alone is not a rejection',
    method='Straight-line interpolation/extrapolation from no-load and rated-load catalog points. Not a guaranteed torque-speed curve.',
    assumptions=['49 turns used as conservative observed contact-position travel; powered endpoint must precede contact.',
                 '1 L is a reference below the reported just-over-1 L running load, not an exact value or upper bound.',
                 '1.2 L, 1.5 L, 2 L and 3 L running cases are sensitivities, not new user measurements.',
                 'Constant steady speed; excludes starting, stopping, tire slip, voltage sag and hot performance.',
                 'Both ends of compact motor speed tolerances paired low as a sensitivity, not a guaranteed joint statistical distribution.',
                 'Compact motor running references exceed rated-load torque; short-cycle thermal capability is not established.'],
    compact_638284_50p8mm=compact,
    compact_opening_start_torque_Nm=3*kgf*.0254,
    compact_rated_load_torque_Nm=2.3*kgfcm_Nm,
    compact_catalog_min_stall_torque_Nm=16*kgfcm_Nm,
    compact_ambient_max_C=60,
    compact_body_length_mm=85.6,
    compact_gearbox_diameter_mm=32,
    compact_motor_can_diameter_mm=38,
    compact_shaft_diameter_mm=6,
    compact_shaft_length_mm=18,
    compact_catalog_price_USD=39.99,
    saturn_5303_2402_0051_76p2mm=robust,
    saturn_opening_start_torque_Nm=3*kgf*.0381,
    saturn_rated_load_torque_Nm=31.9*kgfcm_Nm,
    saturn_catalog_price_USD=59.99,
    saturn_heat_status='Performance characterized at 21 C; no 60 C ambient qualification found in cited sheet.',
    new_drivetrain_released=False,geometry_changed=False,
    archived_source_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'sources').glob('*.pdf'))})
(R/'candidate_screen.json').write_text(json.dumps(report,indent=2)+'\n')
print('Wrote candidate_screen.json; screening only, no purchasing release.')
