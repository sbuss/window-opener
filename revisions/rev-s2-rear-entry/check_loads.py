"""S correlated static loads,assembly tolerance and hot dimensional screens.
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
for z,deg,crank,mass,cgx,cgz,tangent,axial,hot in itertools.product((-59,-56,-53),(P['release_range_deg'][0],0,P['release_range_deg'][1]),(-68,-39,-10,19,48),(1.2,1.6),(-10,10),(-125,-60),(-53.1496063,-22.2411081,22.2411081,53.1496063),(-10,10),(1.,.85)):
 angle=math.radians(solve(P,crank)['housing_angle_deg']);G=(0,-mass*9.80665*math.cos(angle),mass*9.80665*math.sin(angle))
 cg=moved((cgx,-90,cgz),deg);C=moved((0,P['roller_center_y_mm']+25.4,0),deg)
 L=span(deg);S=(x,L+P['spring_bottom_y_mm'],z);Fs=(P['compression_spring_free_mm']-L)*P['compression_spring_rate_N_per_mm']*hot;sf=(0,Fs,0)
 N=-(cross(sub(cg,H),G)[0]+cross(sub(S,H),sf)[0]+cross(sub(C,H),(tangent,0,axial))[0])/(C[2]-H[2])
 tf=(tangent,-N,axial);RF=mul(total((G,sf,tf)),-1);RM=mul(total((cross(sub(cg,H),G),cross(sub(S,H),sf),cross(sub(C,H),tf))),-1)
 # Two equivalent knuckle reactions40mm apart plus axial pin retention.
 a=20.;left=(RF[0]/2,RF[1]/2-RM[2]/(2*a),RF[2]/2+RM[1]/(2*a));right=(RF[0]/2,RF[1]/2+RM[2]/(2*a),RF[2]/2-RM[1]/(2*a))
 ferr=norm(total((G,sf,tf,left,right)));merr=norm(total((cross(sub(cg,H),G),cross(sub(S,H),sf),cross(sub(C,H),tf),cross((-a,0,0),left),cross((a,0,0),right))))
 assert ferr<1e-8 and merr<1e-7
 cases.append(dict(spring_z_mm=z,pitch_deg=deg,crank_deg=crank,mass_kg=mass,cg_xz_mm=[cgx,cgz],tangent_N=tangent,axial_N=axial,hot_rate_multiplier=hot,spring_length_mm=L,spring_N=Fs,contact_or_manual_hold_N=N,rear_force_N=RF,rear_moment_Nmm=RM,knuckle_max_N=max(norm(left),norm(right)),force_residual_N=ferr,moment_residual_Nmm=merr))
z=P['drawbolt_xz_mm'][1]
op=[q for q in cases if q['pitch_deg']==0];five=[q for q in op if abs(q['tangent_N'])<23];mx=lambda k:max(q[k] for q in cases)
spring_nom=(33-span(0))*P['compression_spring_rate_N_per_mm'];spring_stop=(33-20)*P['compression_spring_rate_N_per_mm']
# Gross,deliberately conservative comparisons. No supplier hot yield or FEA.
knuckle=mx('knuckle_max_N');pinM=knuckle*20/4;pin_bend=32*pinM/(math.pi*6**3)
cover_force=209.1;cover_span=22;strip=30;th=P['base_thickness_mm']
cover_sigma=cover_force*cover_span/(strip*th**2/6);cover_deflection=cover_force*cover_span**3/(3*69000*(strip*th**3/12))
rear_moment=max(norm(q['rear_moment_Nmm']) for q in cases)
hinge_leaf_demand=max(abs(q['rear_moment_Nmm'][1]) for q in cases)
# 6mm leaf;conservative15mm screw-to-pin lever and one25mm tributary strip.
bolt_z=max(abs(q['rear_force_N'][2])/2+abs(q['rear_moment_Nmm'][1])/30 for q in cases)
leaf_sigma=2*bolt_z*15/(25*6**2/6)
# Front plate:13mm transverse overhang from old strip edge to draw-bolt,
# with25mm effective width. Actual draw-bolt center is10mm outside strip.
front_sigma=2*cover_force*13/(19*3.175**2/6)
skin_torsion=2*max(abs(q['rear_moment_Nmm'][2]) for q in cases)/(2*50*8) # gross in-plane rear-wall couple screen
# Carry the complete hinge wrench through 13 centerline sections of the
# new rear bend. Uniform rectangular strip;conservative torsion coefficient
# 0.30 for the width/thickness ratio. K2 is a comparison allowance,not a
# certified safety factor or a local curved-beam/bolt-hole stress solution.
wt=P['rear_hanger_width_mm'];st=P['sheet_thickness_mm'];tilt=math.radians(3);turn=math.radians(93)
ym=-P['tube_od']/2-st/2;zc=H[2]+(-.5+st/2-(ym-H[1])*math.sin(tilt))/math.cos(tilt)
rm=3.81+st/2;cz=zc+rm*math.tan(turn/2);cy=ym-rm;hanger_worst={"K2_MPa":0}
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
for temp in (20,50,(150-32)*5/9,70):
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
 hinge_lower_M6_projection_min_mm=16-.2-(6+.2)-(P['base_thickness_mm']+.127)-(3.2+.15),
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
report=dict(native_sha256=hashlib.sha256((R/'cad/transom_hybrid_rev_s2.FCStd').read_bytes()).hexdigest(),case_count=len(cases),
 physical_validation=False,manufacturer_hinge_moment_capacity_confirmed=False,installed_clamp_grip_confirmed=False,
 assumptions=dict(moving_mass_kg=[1.2,1.6],CG_not_measured=True,contact_normal_solved=True,sun_temperature_sensitivity_C=[20,50,70],hot_spring_rate_sensitivity=.85,receipt_free_length_mm=[32.5,33.5],receipt_rate_multiplier=[.9,1.1],receipt_stop_length_mm=[19.9,20.1],comparison_allowable_MPa=200,conduit_force_not_included=True),
 nominal_spring_N=spring_nom,nominal_spring_length_mm=span(0),spring_at_stop_N=spring_stop,
 operating_normal_range_N=[min(q['contact_or_manual_hold_N'] for q in op),max(q['contact_or_manual_hold_N'] for q in op)],
 five_lbf_max_required_mu=max(abs(q['tangent_N'])/q['contact_or_manual_hold_N'] for q in five),
 max_rear_knuckle_reaction_N=knuckle,max_rear_moment_Nmm=rear_moment,
 gross_screens=dict(pin_bending_K2_MPa=pin_bend*2,hinge_leaf_K2_MPa=leaf_sigma,front_plate_K2_MPa=front_sigma,cover_K2_MPa=cover_sigma*2,cover_linear_deflection_mm=cover_deflection,rear_wall_gross_MPa=skin_torsion,rear_hanger_bend_K2_MPa=hanger_worst['K2_MPa']),
 rear_hanger_bend_screen=dict(section_count=13,width_mm=wt,thickness_mm=st,method='Uniform rectangular gross sections;combined bending,axial,shear,torsion;K2 comparison. No local bend/bolt-hole or fatigue qualification.',worst=hanger_worst),
 cover_load_path='Spring ->15mm washer ->formed aluminum return ->side flange/floor ->stock bearing and motor mounts. Shell/lid carry no drive or spring load.',
 thermal_sensitivity=thermal,tolerance_budget=tol,checks=checks,pass_all=all(checks.values()),
 scope='Calculated static demands and gross sections/thermal dimensions. No hinge catalog moment rating,hot yield,FEM,fatigue,friction,coil buckling/end-contact,clamp grip or physical operation proof.',
 worst_cases={k:max(cases,key=lambda q:abs(q[k]) if isinstance(q[k],(float,int)) else norm(q[k])) for k in ('spring_N','rear_moment_Nmm','knuckle_max_N')})
# New base rear flange/bend:carry the complete correlated hinge wrench.
bt=P['base_thickness_mm'];br=P['base_inside_radius_mm'];w=76-2*(br+bt)
base_worst=0.;worst_base=None
for ii in range(13):
 theta=math.pi+math.pi/2*ii/12;rm=br+bt/2
 point=(0,P['floor_inside_y_mm']+br+rm*math.sin(theta),-165.5+br+bt+rm*math.cos(theta))
 axis=(0,-math.cos(theta),math.sin(theta));thaxis=(0,-axis[2],axis[1])
 for q in cases:
  f=q['rear_force_N'];m=add(q['rear_moment_Nmm'],cross(sub(H,point),f));axial=dot(f,axis);T=dot(m,axis)
  sig=abs(axial)/(w*bt)+abs(m[0])/(w*bt**2/6)+abs(dot(m,thaxis))/(bt*w*w/6)
  tau=abs(T)/(.30*w*bt**2)+1.5*math.sqrt(max(0,norm(f)**2-axial**2))/(w*bt)
  vm=2*math.sqrt(sig*sig+3*tau*tau)
  if vm>base_worst:base_worst=vm;worst_base=dict(section_mm=point,case=q,sigma_MPa=sig,tau_MPa=tau)
# Low open U-section floor/side flanges;omit bend material conservatively.
floorw=w;sideh=-82-(P['floor_inside_y_mm']+br)
rects=[(floorw*bt,-bt/2,floorw*bt**3/12,bt*floorw**3/12,0),
       (sideh*bt,br+sideh/2,bt*sideh**3/12,sideh*bt**3/12,-38),
       (sideh*bt,br+sideh/2,bt*sideh**3/12,sideh*bt**3/12,34)]
area=sum(q[0] for q in rects);ybar=sum(q[0]*q[1] for q in rects)/area;xbar=sum(q[0]*q[4] for q in rects)/area
Ixx=sum(q[2]+q[0]*(q[1]-ybar)**2 for q in rects);Iyy=sum(q[3]+q[0]*(q[4]-xbar)**2 for q in rects)
J=(floorw+2*sideh)*bt**3/3;beam_stress=0.;twist=0.
for q in cases:
 angle=math.radians(solve(P,q['crank_deg'])['housing_angle_deg']);G=(0,-q['mass_kg']*9.80665*math.cos(angle),q['mass_kg']*9.80665*math.sin(angle))
 cg=moved((q['cg_xz_mm'][0],-90,q['cg_xz_mm'][1]),q['pitch_deg']);contact=moved((0,P['roller_center_y_mm']+25.4,0),q['pitch_deg'])
 forces=[(cg,G),(contact,(q['tangent_N'],-q['contact_or_manual_hold_N'],q['axial_N'])),((x,q['spring_length_mm']+P['spring_bottom_y_mm'],q['spring_z_mm']),(0,q['spring_N'],0))]
 for zz in (-140,-100,-85,-60,-40,-20):
  section=(xbar,P['floor_inside_y_mm']+ybar,zz);loads=[(p,f) for p,f in forces if p[2]>=zz]
  ff=total([f for p,f in loads]);mm=total([cross(sub(p,section),f) for p,f in loads])
  sig=abs(ff[2])/area+abs(mm[0])*max(abs(-bt-ybar),abs(br+sideh-ybar))/Ixx+abs(mm[1])*40/Iyy
  tau=abs(mm[2])*bt/J+1.5*math.sqrt(ff[0]**2+ff[1]**2)/area
  beam_stress=max(beam_stress,2*math.sqrt(sig**2+3*tau**2));twist=max(twist,math.degrees(abs(mm[2])*56.15/(26000*J)))
# Assembly dimensions:these are receipt/fit budgets,not supplier lot guarantees.
newtol=[]
for label,L,h,usable in [('motor',20,10,7.1),('bearing',14,3,6.5)]:
 nominal=L-bt-.8-h;spread=.2+.127+.1+.1
 newtol.append(dict(mount=label,nominal_insertion_mm=nominal,insertion_acceptance_mm=[nominal-spread,nominal+spread],required_usable_thread_mm=usable,tip_reserve_worst_mm=usable-nominal-spread))
thermal_slots=[]
for temp in (20,50,(150-32)*5/9,70):
 # CTE range is an explicit sensitivity,not a certified ASA formulation value.
 differential=142*max(0,temp-20)*(120e-6-23e-6)
 thermal_slots.append(dict(temperature_C=temp,differential_pitch_mm=differential,slot_length_mm=10,limiter_OD_mm=6,per_end_longitudinal_free_mm=2,assumed_print_position_error_mm=.3,margin_mm=2-differential/2-.3))
report['gross_screens'].update(base_rear_bend_K2_MPa=base_worst,base_open_U_K2_MPa=beam_stress,base_differential_twist_56mm_deg=twist,metal_spring_shelf_K2_MPa=cover_sigma*2,metal_spring_shelf_linear_deflection_mm=cover_deflection)
report['base_rear_bend_screen']=dict(section_count=13,width_mm=w,thickness_mm=bt,worst=worst_base,comparison_MPa=150,comparison_is_not_supplier_hot_yield=True)
report['base_U_section']=dict(area_mm2=area,Ixx_mm4=Ixx,Iyy_mm4=Iyy,J_open_mm4=J,scope='Prismatic low-rail gross screen;omits bends and upper local seat. Not FEA or joint/warping/contact proof.')
report['drive_mount_tolerance_stacks']=newtol;report['shell_thermal_slots']=thermal_slots
report['checks'].update(moving_hinge_thread_projection=tol['hinge_lower_M6_projection_min_mm']>1.,aluminum_base_gross_screen=max(base_worst,beam_stress,cover_sigma*2)<150,drive_thread_tip_reserve=all(q['tip_reserve_worst_mm']>=.5 for q in newtol),thermal_shell_slots=all(q['margin_mm']>0 for q in thermal_slots))
report['physical_heat_test_performed']=False
report['shell_temperature_rating_proven']=False
report['thermal_note']='150F target. ASA HDT/UV data support material selection,not loaded life. Motor,bearing,hinge and spring reactions are carried by metal;shade/light color,actual motor sensor cutoff and hot commissioning remain necessary.'
report['pass_all']=all(report['checks'].values())
(R/'output/load_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='worst_cases'},indent=2));assert report['pass_all']
# New rear M16 port:net flange section through the hole's widest chord.
# Separate from the unchanged gross bend below it. Carry the full correlated
# hinge wrench into two rectangular ligaments;K2 comparison is not a local
# hole/contact/fatigue solution or supplier hot allowable.
left=-40+br+bt;right=36-br-bt;cx=-16.;rad=8.25
ligaments=[(left,cx-rad),(cx+rad,right)]
netw=sum(b-a for a,b in ligaments);A=netw*bt
centroid=sum((b-a)*bt*(a+b)/2 for a,b in ligaments)/A
Iweak=netw*bt**3/12
Istrong=sum(bt*(b-a)**3/12+(b-a)*bt*((a+b)/2-centroid)**2 for a,b in ligaments)
point=(centroid,-94,-165.5+bt/2);net_worst=0.
for q in cases:
 f=q['rear_force_N'];m=add(q['rear_moment_Nmm'],cross(sub(H,point),f))
 sig=abs(f[1])/A+abs(m[0])*bt/2/Iweak+abs(m[2])*max(right-centroid,centroid-left)/Istrong
 tau=abs(m[1])/(.30*netw*bt**2)+1.5*math.hypot(f[0],f[2])/A
 net_worst=max(net_worst,2*math.sqrt(sig**2+3*tau**2))
report['rear_entry_net_flange']=dict(port_diameter_mm=16.5,net_width_mm=netw,ligaments_mm=ligaments,centroid_x_mm=centroid,section_point_mm=point,net_K2_MPa=net_worst,comparison_MPa=150,local_stress_and_fatigue_proven=False)
report['checks']['rear_entry_net_flange']=net_worst<150
report['pass_all']=all(report['checks'].values())
(R/'output/load_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print('Rear entry net flange K2 comparison:',net_worst,'MPa;pass',report['pass_all']);assert report['pass_all']
