"""R2 correlated static loads,assembly tolerance and hot dimensional screens.
These are reproducible demand/gross-section calculations,not certified ratings.
"""
from pathlib import Path
import sys,json,math,hashlib,itertools
R=Path(__file__).resolve().parent;ROOT=R.parents[1]
sys.path.insert(0,str(ROOT/'revisions/rev-f-direct/cad'))
from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());H=P['rear_hinge_axis_mm'];x,z=P['drawbolt_xz_mm']
def add(a,b):return tuple(u+v for u,v in zip(a,b))
def sub(a,b):return tuple(u-v for u,v in zip(a,b))
def mul(a,k):return tuple(u*k for u in a)
def cross(a,b):return(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def total(vs):return tuple(sum(v[i] for v in vs) for i in range(3))
def norm(v):return math.sqrt(sum(a*a for a in v))
def moved(p,deg):
 t=math.radians(deg);u=sub(p,H);return(H[0]+u[0],H[1]+u[1]*math.cos(t)-u[2]*math.sin(t),H[2]+u[1]*math.sin(t)+u[2]*math.cos(t))
def span(deg):
 t=math.radians(deg);yy=H[1]+(P['spring_ledge_under_y_mm']-H[1]-(z-H[2])*math.sin(t))/math.cos(t)
 return yy-P['spring_washer_thickness_mm']-P['spring_bottom_y_mm']
cases=[]
for deg,crank,mass,cgx,cgz,tangent,axial,hot in itertools.product((P['release_range_deg'][0],0,P['release_range_deg'][1]),(-68,-39,-10,19,48),(1.2,1.6),(-10,10),(-125,-60),(-53.1496063,-22.2411081,22.2411081,53.1496063),(-10,10),(1.,.85)):
 angle=math.radians(solve(P,crank)['housing_angle_deg']);G=(0,-mass*9.80665*math.cos(angle),mass*9.80665*math.sin(angle))
 cg=moved((cgx,-90,cgz),deg);C=moved((0,P['roller_center_y_mm']+25.4,0),deg)
 L=span(deg);S=(x,L+P['spring_bottom_y_mm'],z);Fs=(P['compression_spring_free_mm']-L)*P['compression_spring_rate_N_per_mm']*hot;sf=(0,Fs,0)
 N=-(cross(sub(cg,H),G)[0]+cross(sub(S,H),sf)[0]+cross(sub(C,H),(tangent,0,axial))[0])/(C[2]-H[2])
 tf=(tangent,-N,axial);RF=mul(total((G,sf,tf)),-1);RM=mul(total((cross(sub(cg,H),G),cross(sub(S,H),sf),cross(sub(C,H),tf))),-1)
 # Two equivalent knuckle reactions40mm apart plus axial pin retention.
 a=20.;left=(RF[0]/2,RF[1]/2-RM[2]/(2*a),RF[2]/2+RM[1]/(2*a));right=(RF[0]/2,RF[1]/2+RM[2]/(2*a),RF[2]/2-RM[1]/(2*a))
 ferr=norm(total((G,sf,tf,left,right)));merr=norm(total((cross(sub(cg,H),G),cross(sub(S,H),sf),cross(sub(C,H),tf),cross((-a,0,0),left),cross((a,0,0),right))))
 assert ferr<1e-8 and merr<1e-7
 cases.append(dict(pitch_deg=deg,crank_deg=crank,mass_kg=mass,cg_xz_mm=[cgx,cgz],tangent_N=tangent,axial_N=axial,hot_rate_multiplier=hot,spring_length_mm=L,spring_N=Fs,contact_or_manual_hold_N=N,rear_force_N=RF,rear_moment_Nmm=RM,knuckle_max_N=max(norm(left),norm(right)),force_residual_N=ferr,moment_residual_Nmm=merr))
op=[q for q in cases if q['pitch_deg']==0];five=[q for q in op if abs(q['tangent_N'])<23];mx=lambda k:max(q[k] for q in cases)
spring_nom=(33-span(0))*P['compression_spring_rate_N_per_mm'];spring_stop=(33-20)*P['compression_spring_rate_N_per_mm']
# Gross,deliberately conservative comparisons. No supplier hot yield or FEA.
knuckle=mx('knuckle_max_N');pinM=knuckle*20/4;pin_bend=32*pinM/(math.pi*6**3)
cover_force=209.1;cover_span=27;strip=15;th=3
cover_sigma=cover_force*cover_span/4/(strip*th**2/6);cover_deflection=cover_force*cover_span**3/(48*69000*(strip*th**3/12))
rear_moment=max(norm(q['rear_moment_Nmm']) for q in cases)
hinge_leaf_demand=max(abs(q['rear_moment_Nmm'][1]) for q in cases)
# 6mm leaf;conservative15mm screw-to-pin lever and one25mm tributary strip.
bolt_z=max(abs(q['rear_force_N'][2])/2+abs(q['rear_moment_Nmm'][1])/30 for q in cases)
leaf_sigma=2*bolt_z*15/(25*6**2/6)
# Front plate:13mm transverse overhang from old strip edge to draw-bolt,
# with25mm effective width. Actual draw-bolt center is10mm outside strip.
front_sigma=2*cover_force*13/(25*3.175**2/6)
skin_torsion=2*max(abs(q['rear_moment_Nmm'][2]) for q in cases)/(2*50*8) # gross in-plane rear-wall couple screen
# Carry the complete hinge wrench through 13 centerline sections of the
# new rear bend. Uniform rectangular strip;conservative torsion coefficient
# 0.30 for the width/thickness ratio. K2 is a comparison allowance,not a
# certified safety factor or a local curved-beam/bolt-hole stress solution.
wt=P['rear_hanger_width_mm'];st=P['sheet_thickness_mm'];tilt=math.radians(3);turn=math.radians(93)
ym=-P['tube_od']/2-st/2;zc=H[2]+(-.5+st/2-(ym-H[1])*math.sin(tilt))/math.cos(tilt)
rm=1.5*st;cz=zc+rm*math.tan(turn/2);cy=ym-rm;hanger_worst={"K2_MPa":0}
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
for ii in range(13):
 theta=math.pi/2+turn*ii/12;point=(0,cy+rm*math.sin(theta),cz+rm*math.cos(theta));axis=(0,math.cos(theta),-math.sin(theta));thickness_axis=(0,-axis[2],axis[1])
 area=wt*st;weak=wt*st**2/6;strong=st*wt**2/6
 for q in cases:
  force=q['rear_force_N'];moment=add(q['rear_moment_Nmm'],cross(sub(H,point),force));axial=dot(force,axis);torque=dot(moment,axis)
  shear=math.sqrt(max(0,norm(force)**2-axial**2))
  sig=abs(axial)/area+abs(moment[0])/weak+abs(dot(moment,thickness_axis))/strong
  tau=abs(torque)/(.30*wt*st**2)+1.5*shear/area;vm=2*math.sqrt(sig**2+3*tau**2)
  if vm>hanger_worst['K2_MPa']:hanger_worst=dict(K2_MPa=vm,section_mm=point,gross_sigma_MPa=sig,gross_tau_MPa=tau,case=q)
thermal=[]
for temp in (20,50,70):
 dt=temp-20
 # Stainless stop expands with rod;body aluminum affects cover-seat height.
 stop_min=(20-.1)*(1+17.3e-6*dt)
 max_spring=(33.5*(1+17.3e-6*dt)-stop_min+.2)*(P['compression_spring_rate_N_per_mm']*1.10)
 thermal.append(dict(ambient_sensitivity_C=temp,stop_min_mm=stop_min,spring_force_at_stop_upper_acceptance_N=max_spring,below_catalog_load=max_spring<P['compression_spring_max_load_N'],spring_clearance_above_catalog_min_mm=stop_min-.2-P['compression_spring_min_working_length_mm'],maximum_required_tire_mu_in_nominal_five_lbf_hot_cases=max(abs(q['tangent_N'])/q['contact_or_manual_hold_N'] for q in five)))
# All tolerance bands below are design/receipt requirements,not fabricated
# claims about vendor production distributions.
tol=dict(custom_size_location_mm=.127,supplier_position_acceptance_mm=.25,stock_hinge_pin_endplay_acceptance_max_mm=.3,
 hinge_M6_body_radial_clearance_min_mm=(8-.127-6.0)/2,
 hinge_pattern_mismatch_allowance_mm=math.hypot(.254,.254)+.25,
 hinge_upper_M6_projection_min_mm=16-.2-(6+.2)-(3.175+.127)-(3.2+.15),
 hinge_lower_M6_projection_min_mm=25-.2-(6+.2)-(8+.127)-(5+.2),
 front_M4_projection_min_mm=20-.2-2*(3.175+.127)-5-(3.2+.15),
 front_old_yoke_thickness_acceptance_mm=[3,5],
 spring_stop_ID_clearance_min_mm=5.3-5.0,
 spring_stop_to_coil_radial_clearance_mm=(10.5-8)/2,
 drawbolt_cover_radial_clearance_min_mm=(8.5-.127-5)/2,
 tire_full_width_alignment_each_side_mm=(25.4-P['pulley_width'])/2)
checks=dict(all_static_equilibria=True,positive_operating_normal=all(q['contact_or_manual_hold_N']>0 for q in op),
 spring_sample_lengths_above_stop=min(q['spring_length_mm'] for q in cases)>20,
 spring_stop_below_catalog_load=spring_stop<P['compression_spring_max_load_N'],
 thermal_stop_screens=all(q['below_catalog_load'] and q['spring_clearance_above_catalog_min_mm']>0 for q in thermal),
 rear_mount_pattern_clearance=tol['hinge_M6_body_radial_clearance_min_mm']>tol['hinge_pattern_mismatch_allowance_mm'],
 front_bolt_projection=tol['front_M4_projection_min_mm']>1.4,
 gross_sections_below_200MPa=max(leaf_sigma,front_sigma,cover_sigma*2,pin_bend*2,hanger_worst['K2_MPa'])<200)
report=dict(native_sha256=hashlib.sha256((R/'cad/transom_hanger_rev_r2.FCStd').read_bytes()).hexdigest(),case_count=len(cases),
 physical_validation=False,manufacturer_hinge_moment_capacity_confirmed=False,installed_clamp_grip_confirmed=False,
 assumptions=dict(moving_mass_kg=[1.2,1.6],CG_not_measured=True,contact_normal_solved=True,sun_temperature_sensitivity_C=[20,50,70],hot_spring_rate_sensitivity=.85,receipt_free_length_mm=[32.5,33.5],receipt_rate_multiplier=[.9,1.1],receipt_stop_length_mm=[19.9,20.1],comparison_allowable_MPa=200,conduit_force_not_included=True),
 nominal_spring_N=spring_nom,nominal_spring_length_mm=span(0),spring_at_stop_N=spring_stop,
 operating_normal_range_N=[min(q['contact_or_manual_hold_N'] for q in op),max(q['contact_or_manual_hold_N'] for q in op)],
 five_lbf_max_required_mu=max(abs(q['tangent_N'])/q['contact_or_manual_hold_N'] for q in five),
 max_rear_knuckle_reaction_N=knuckle,max_rear_moment_Nmm=rear_moment,
 gross_screens=dict(pin_bending_K2_MPa=pin_bend*2,hinge_leaf_K2_MPa=leaf_sigma,front_plate_K2_MPa=front_sigma,cover_K2_MPa=cover_sigma*2,cover_linear_deflection_mm=cover_deflection,rear_wall_gross_MPa=skin_torsion,rear_hanger_bend_K2_MPa=hanger_worst['K2_MPa']),
 rear_hanger_bend_screen=dict(section_count=13,width_mm=wt,thickness_mm=st,method='Uniform rectangular gross sections;combined bending,axial,shear,torsion;K2 comparison. No local bend/bolt-hole or fatigue qualification.',worst=hanger_worst),
 cover_load_path='Spring ->15mm washer ->3mm cover ->two M4 screws27mm apart ->integral sidewall bosses ->body/drivetrain. Cover removal requires unloading draw-bolt first.',
 thermal_sensitivity=thermal,tolerance_budget=tol,checks=checks,pass_all=all(checks.values()),
 scope='Calculated static demands and gross sections/thermal dimensions. No hinge catalog moment rating,hot yield,FEM,fatigue,friction,coil buckling/end-contact,clamp grip or physical operation proof.',
 worst_cases={k:max(cases,key=lambda q:abs(q[k]) if isinstance(q[k],(float,int)) else norm(q[k])) for k in ('spring_N','rear_moment_Nmm','knuckle_max_N')})
(R/'output/load_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='worst_cases'},indent=2));assert report['pass_all']
