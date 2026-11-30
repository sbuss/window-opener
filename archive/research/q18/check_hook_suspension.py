"""Static feasibility of the proposed rear hook + ONE front spring.

No CAD generator is run: Q17 remains the current dimensional model. This is
a proposed suspension's rigid-body assessment, not a new machining release.
The wide rear seat transmits Fy/Fz at two separated contacts, plus Fx at a
side cheek. Pitch about X is free. A single freely swivelling point hook has
only three reaction forces and cannot carry the reported My/Mz demand.
Units: N, mm. Standard library only; prints/saves its own assumptions.
"""
import hashlib
import itertools
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
NATIVE = ROOT / 'revisions/rev-q-machined/cad/transom_machined_rev_q.FCStd'
PARAMS = ROOT / 'revisions/rev-q-machined/cad/parameters.json'
Q17_SHA = '489b6992067eeeb82872c6e004d7a3962fc7863dad5090d45edee0a495b0513d'


def add(a, b): return tuple(x+y for x, y in zip(a, b))
def sub(a, b): return tuple(x-y for x, y in zip(a, b))
def mul(a, k): return tuple(x*k for x in a)
def cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y*w-z*v, z*u-x*w, x*v-y*u)
def norm(a): return math.sqrt(sum(x*x for x in a))
def total(vs):
    v = (0., 0., 0.)
    for w in vs: v = add(v, w)
    return v


P = json.loads(PARAMS.read_text())
# New rear seat datum is conceptual, not an established clamp/crossbar part.
rear = (0., -45., -155.)
fixed = (*P['spring_fixed_xy_mm'], -26.5)
moving = (*P['spring_moving_xy_mm'], -26.5)
contact = (0., P['roller_center_y_mm']+25.4, 0.)
spring_direction = mul(sub(fixed, moving), 1/norm(sub(fixed, moving)))


def solve(normal, tangent, axial, mass=1.6, cg=(0., -90., -95.),
          gravity_angle=0., half_span=22.):
    ang = math.radians(gravity_angle)
    weight = (0., -mass*9.80665*math.cos(ang), mass*9.80665*math.sin(ang))
    tire = (tangent, -normal, axial)
    mw = cross(sub(cg, rear), weight)
    mt = cross(sub(contact, rear), tire)
    spring_moment_per_N = cross(sub(moving, rear), spring_direction)
    force = -(mw[0]+mt[0])/spring_moment_per_N[0]
    assert force > 0, 'This case would need compression, not a tension spring'
    spring = mul(spring_direction, force)
    rear_force = mul(total((weight, tire, spring)), -1)
    rear_moment = mul(total((mw, mt, cross(sub(moving, rear), spring))), -1)
    assert abs(rear_moment[0]) < 1e-8
    # Equal Fx sharing is one possible distribution. Geometric cheeks, NOT
    # friction against a round pin, must carry Fx. The seat is bidirectional.
    left = (rear_force[0]/2,
            rear_force[1]/2-rear_moment[2]/(2*half_span),
            rear_force[2]/2+rear_moment[1]/(2*half_span))
    right = (rear_force[0]/2,
             rear_force[1]/2+rear_moment[2]/(2*half_span),
             rear_force[2]/2-rear_moment[1]/(2*half_span))
    force_error = norm(total((weight, tire, spring, left, right)))
    moment_error = norm(total((mw, mt, cross(sub(moving, rear), spring),
                               cross((-half_span, 0, 0), left),
                               cross((half_span, 0, 0), right))))
    assert force_error < 1e-8 and moment_error < 1e-7
    return dict(normal_N=normal, tangent_N=tangent, axial_N=axial,
                mass_kg=mass, cg_mm=cg, gravity_angle_deg=gravity_angle,
                rear_contact_span_mm=2*half_span, spring_N=force,
                rear_force_N=rear_force, rear_required_moment_Nmm=rear_moment,
                rear_contacts_N=[left, right], force_error_N=force_error,
                moment_error_Nmm=moment_error,
                point_hook_unbalanced_moment_Nmm=norm(rear_moment),
                rear_contact_needs_keeper=left[1] < 0 or right[1] < 0)


def main():
    native_sha = hashlib.sha256(NATIVE.read_bytes()).hexdigest()
    assert native_sha == Q17_SHA, 'Reassess against the actual current model'
    cases = [solve(n, t, a, m, (cx, -90., cz), g, span/2)
             for n, t, a, m, cx, cz, g, span in itertools.product(
                 (60., 90., 120.), (-53.1496063, -22.2411081, 22.2411081, 53.1496063),
                 (-10., 0., 10.), (1.2, 1.6), (-10., 10.), (-125., -60.),
                 (-60., 0., 60.), (44., 52.))]
    nominal = [solve(90., t, 0.) for t in (-22.2411081, 22.2411081)]
    # For small pitch the first-order crown-height difference across the two
    # pulley lips is their axial separation times tan(pitch). Do not assume the
    # 60A tire accommodates this: the loaded tire profile is not measured.
    pitch = []
    for travel in (.5, 1., 2., 3.):
        ang = math.degrees(math.asin(travel/155.))
        pitch.append(dict(wheel_lift_mm=travel, pitch_deg=ang,
                          lip_height_difference_mm=P['pulley_width']*math.tan(math.radians(ang))))
    full_lip_overlap = (25.4-P['pulley_width'])/2
    report = dict(
        scope='Proposed suspension rigid-body feasibility only; no new dimensional CAD release, contact/strength/heat proof or supplier acceptance.',
        source_native_sha256=native_sha,
        analysis_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        geometry_mm=dict(rear_seat=rear, front_spring_fixed=fixed,
                         front_spring_moving=moving, tire_contact=contact),
        case_count=len(cases), nominal_cases=nominal,
        assumptions=dict(normal_N=[60,90,120], tangent_N=[22.2411081,53.1496063],
                         axial_sensitivity_N=10, mass_kg=[1.2,1.6],
                         gravity_angle_sensitivity_deg=[-60,0,60],
                         gravity_angles_are_not_linkage_extrema=True,
                         cg_x_mm=[-10,10], cg_y_mm=-90, cg_z_mm=[-125,-60],
                         rear_contact_span_mm=[44,52],
                         rear_seat_position_is_assumed=True,
                         tire_coefficient_for_comparison_only=.35,
                         conduit_force_included=False,
                         mass_and_CG_not_measured=True),
        results=dict(spring_force_range_N=[min(q['spring_N'] for q in cases), max(q['spring_N'] for q in cases)],
                     worst_rear_contact_N=max(norm(f) for q in cases for f in q['rear_contacts_N']),
                     worst_necessary_keeper_downforce_N=max(-f[1] for q in cases for f in q['rear_contacts_N']),
                     worst_rear_moment_Nmm=max(norm(q['rear_required_moment_Nmm']) for q in cases),
                     keeper_required_case_count=sum(q['rear_contact_needs_keeper'] for q in cases),
                     max_force_residual_N=max(q['force_error_N'] for q in cases),
                     max_moment_residual_Nmm=max(q['moment_error_Nmm'] for q in cases),
                     full_width_tire_alignment_allowance_each_side_mm=full_lip_overlap,
                     five_lbf_mu_required_at_90N=22.2411081/90,
                     rated_torque_mu_required_at_90N=53.1496063/90),
        pitch_sensitivity=pitch,
        conclusion='One freely swivelling point hook is insufficient. A broad captured rear seat with bidirectional contacts, axial/side location and a keeper can replace the two pivot stations without precision joints; a new front spring and fit/motion design are required.',
        dimensional_model_changed=False, manufacturing_release=False,
        equilibrium_checks_pass=True)
    (OUT/'hook_suspension_checks.json').write_text(json.dumps(report, indent=2)+'\n')
    assert hashlib.sha256(NATIVE.read_bytes()).hexdigest() == native_sha
    print(json.dumps(report, indent=2))


if __name__ == '__main__': main()
