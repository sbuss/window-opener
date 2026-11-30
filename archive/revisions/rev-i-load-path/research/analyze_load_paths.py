"""Quasistatic rigid-body load screen, N / mm / N-mm. Not FEA or a rating.

Whole carriage: tire contact + spring + weight + two hinge reactions.
Motor torque is internal to that free body and must not be added again.
Front eye locates axially; rear eye floats. Elastic estimates isolate members.
"""
import json, math, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
sys.path.insert(0, str(PROJECT / 'revisions/rev-f-direct/cad'))
from kinematics import solve

G = 9.80665
LB = 4.4482216152605
SPRING_MAX = 8 * G

def geometry(rev):
    folder = ROOT if rev == 'I' else PROJECT / 'revisions/rev-h-clamp'
    p = json.loads((folder / 'cad/parameters.json').read_text())
    s = np.array([p['hinge_x'], p['hinge_y'], 0.])
    ang = math.radians(p['engagement_angle_deg'])
    rot = np.array([[math.cos(ang), -math.sin(ang), 0], [math.sin(ang), math.cos(ang), 0], [0, 0, 1]])
    swing = lambda q: s + rot @ (np.array(q) - s)
    cy = p['roller_base_center_y_mm']; floor = cy - 27
    c = swing([0, cy, 0]); n = c / np.linalg.norm(c)
    tangent = np.array([-n[1], n[0], 0.])
    ma = swing([-29, floor + 5.5, -72])
    fa = np.array(p.get('spring_fixed_eye_mm', [-46, -56, -82.8]))
    u = (fa - ma) / np.linalg.norm(fa - ma)
    return dict(p=p, s=s, c=c, n=n, t=tangent, ma=ma, fa=fa, u=u,
                cg=swing([0, floor + 14.5, -85]),
                rear=s+np.array([0, 0, p['clamp_centres_z_mm'][0]]),
                front=s+np.array([0, 0, p['clamp_centres_z_mm'][1]]),
                thickness=6 if rev == 'I' else 2.5)

def evaluate(rev, pull_lbf, mu, mass_kg=1.2, crank=18, contact_z=0, spring_N=None):
    a = geometry(rev); p=a['p']; s=a['s']; n=a['n']; t=a['t']
    phi = math.radians(solve(p, crank)['housing_angle_deg'])
    w = mass_kg * G * np.array([0, -math.cos(phi), math.sin(phi)])
    r = p['pulley_od']/2
    cp = r*n + np.array([0,0,contact_z])
    traction = pull_lbf*LB*(395/(2*math.pi))/r
    mz = lambda position, force: np.cross(position-s, force)[2]
    mn, mt, ms, mg = mz(cp,n), mz(cp,t), mz(a['ma'],a['u']), mz(a['cg'],w)
    need = [-(traction/mu*mn + direction*traction*mt + mg)/ms for direction in (-1,1)]
    fs = max(need) if spring_N is None else spring_N
    results=[]
    for direction in (-1, 1):
        normal = -(fs*ms + direction*traction*mt + mg)/mn
        tire = normal*n + direction*traction*t
        spring = fs*a['u']
        loads = [(cp,tire), (a['ma'],spring), (a['cg'],w)]
        total = sum(f for q,f in loads)
        moment = sum(np.cross(q-a['rear'],f) for q,f in loads)
        span = a['front'][2]-a['rear'][2]
        front = np.array([-moment[1]/span, moment[0]/span, -total[2]])
        rear = -total-front
        fb = np.linalg.norm(total+front+rear)
        mb = np.linalg.norm(moment+np.cross(a['front']-a['rear'],front))
        assert fb < 1e-9 and mb < 1e-8, (fb,mb)
        if spring_N is None: assert mu*normal >= traction-1e-8
        rods=[]
        for reaction in (rear,front):
            radial=s/np.linalg.norm(s)
            axial=abs(np.dot(reaction,radial)); transverse=np.linalg.norm(reaction-np.dot(reaction,radial)*radial)
            length=np.linalg.norm(s)-p['clamp_boss_radius_assumed_mm']
            diameter=7.7  # assumed equivalent thread-root diameter, not supplier tolerance
            inertia=math.pi*diameter**4/64
            rods.append(dict(transverse_N=transverse,exposed_length_mm=length,
                bending_moment_Nm=transverse*length/1000,
                nominal_combined_stress_MPa=32*transverse*length/(math.pi*diameter**3)+4*axial/(math.pi*diameter**2),
                isolated_tip_deflection_mm=transverse*length**3/(3*200000*inertia)))
        # Two mounting-foot loads at +/-16 mm; 24 mm foot-to-bore offset.
        uppers=[abs((16*f[0]-24*f[1])/32) for f in (rear,front)]
        inertia=.5*40*a['thickness']**3/12  # screening assumption: 50% of a solid strip
        plate_def=[f*32**3/(3*69000*inertia) for f in uppers]
        # Forces ON the fixed eyes are opposite to the reactions on the carriage.
        clamp_torques=[float(np.cross(s,-f)[2]/1000) for f in (rear,front)]
        spring_torque=float(np.cross(a['fa'],-spring)[2]/1000)
        clamp_torques.append(spring_torque)
        net=float(np.cross(cp,tire)[2]/1000+np.cross(a['cg'],w)[2]/1000)
        assert abs(sum(clamp_torques)-net)<1e-8
        # Equal and opposite tire force acts on the old pulley: do NOT apply
        # the entire clamp resultant again as an added old-trunnion load.
        results.append(dict(direction=direction,normal_N=normal,traction_N=traction,
            spring_N=fs,rear_reaction_N=rear.tolist(),front_reaction_N=front.tolist(),
            max_eye_reaction_N=max(np.linalg.norm(rear),np.linalg.norm(front)),
            rod_screens=rods,isolated_plate_tip_deflection_mm=plate_def,
            individual_pipe_clamp_torque_Nm=clamp_torques,net_mount_torque_Nm=net,
            required_clamp_normal_N_at_mu_point3=[abs(q)/(.3*p['tube_od']/2000) for q in clamp_torques],
            force_balance_error_N=fb,moment_balance_error_Nmm=mb))
    return dict(revision=rev,pull_lbf=pull_lbf,mu=mu,mass_kg=mass_kg,crank_deg=crank,contact_z_mm=contact_z,
        housing_angle_deg=math.degrees(phi),required_spring_N=max(need),selected_spring_N=fs,
        spring_within_published_max=bool(fs<=SPRING_MAX),
        moment_arms_mm=dict(normal=mn,tangential=mt,spring=ms),directions=results)

nominal=[evaluate(rev,pull,mu) for rev in ('H','I') for pull in (5,10) for mu in (.3,.4,.6)]
# Each row's spring force is the force REQUIRED for its assumptions, not a
# spring magically retuned during operation. Next evaluate fixed preload
# across poses/mass/contact-location sensitivity for each friction/pull pair.
sensitivity=[]
for pull in (5,10):
    for mu in (.3,.4,.6):
        inputs=[(mass,angle,z) for mass in (.8,1.5) for angle in (-68,18,48) for z in (-11,0,11)]
        preload=max(evaluate('I',pull,mu,*v)['required_spring_N'] for v in inputs)
        runs=[evaluate('I',pull,mu,*v,spring_N=preload) for v in inputs]
        ds=[d for c in runs for d in c['directions']]
        sensitivity.append(dict(pull_lbf=pull,mu=mu,fixed_preload_N=preload,
            max_eye_reaction_N=max(d['max_eye_reaction_N'] for d in ds),
            normal_range_N=[min(d['normal_N'] for d in ds),max(d['normal_N'] for d in ds)],
            max_rod_deflection_mm=max(q['isolated_tip_deflection_mm'] for d in ds for q in d['rod_screens']),
            max_individual_clamp_torque_Nm=max(abs(q) for d in ds for q in d['individual_pipe_clamp_torque_Nm']),
            spring_within_published_max=bool(preload<=SPRING_MAX)))

output=dict(status='Conditional static load screen. No physical strength, grip or spring-preload approval.',
    assumptions=dict(pull_lbf=[5,10],pull_status='5 lbf subjective user estimate; 10 lbf chosen 2x sensitivity, not a measured load or established safety factor',
        tire_friction=[.3,.4,.6],friction_status='Assumed scenarios, not measured material coefficients',
        carriage_mass_kg=[.8,1.2,1.5],mass_status='Unweighed; includes moving motor/tray/wheel hardware only',
        cg_base_mm=[0,geometry('I')['p']['roller_base_center_y_mm']-12.5,-85],
        cg_status='Approximate shared comparison point; no density-derived mass model',
        thread_root_mm=7.7,steel_E_MPa=200000,aluminum_E_MPa=69000,plate_effective_solid_fraction=.5,
        member_screen_status='Isolated ideal cantilevers. Ignore joint slip, thread/weld stress concentrations and actual perforation compliance; no yield/fatigue safety factor calculated',
        spring_max_N=SPRING_MAX,rope_radius_mm=395/(2*math.pi),contact_bias_mm=[-11,0,11]),
    cases=nominal,fixed_preload_sensitivity=sensitivity,
    equilibrium_checks_pass=True)
(ROOT/'output/load_path_analysis.json').write_text(json.dumps(output,indent=2)+'\n')
for rev in ('H','I'):
    for pull in (5,10):
        c=next(c for c in nominal if c['revision']==rev and c['pull_lbf']==pull and c['mu']==.4)
        print(rev,pull,'spring',round(c['required_spring_N'],1),'eye',round(max(d['max_eye_reaction_N'] for d in c['directions']),1),
              'plate',round(max(x for d in c['directions'] for x in d['isolated_plate_tip_deflection_mm']),3),
              'rod',round(max(x['isolated_tip_deflection_mm'] for d in c['directions'] for x in d['rod_screens']),3))
print('I fixed-preload sensitivity:',json.dumps(sensitivity,indent=2))
