"""Current Q7 support reaction and gross keeper section sensitivity, not casting qualification."""
from pathlib import Path
import json, math
R=Path(__file__).resolve().parent
p=json.loads((R.parents[1]/'revisions/rev-q-machined/cad/parameters.json').read_text())
front=p['front_capture_z_mm'];rear=p['clamp_centres_z_mm'][0];span=front-rear
assert span>0
ratio=-rear/span
cases=[]
for label,radial,torque in [('5lb pull with assumed mu0.4',None,5*4.448221615*.0254),('axle static sensitivity only',150,1.35)]:
 ft=torque/.0254
 normal=ft/.4 if radial is None else math.sqrt(radial**2-ft**2)
 radial=math.hypot(normal,ft)
 # Triangle inequality upper bound at axle; conservative couple allowance, not double-counted equilibrium.
 roll_bound=abs(p['roller_center_y_mm'])/1000*ft+torque
 front_force=ratio*radial; rear_force=(ratio-1)*radial
 pad_delta=roll_bound/.036
 # All front radial reaction concentrated centrally on the keeper is a conservative gross beam load case.
 gross_stress=front_force*56/4/(16*3.9**2/6)
 cases.append(dict(label=label,radial_N=radial,tangential_N=ft,normal_N=normal,torque_Nm=torque,front_resultant_N=front_force,rear_opposing_N=rear_force,roll_moment_upper_bound_Nm=roll_bound,conditional_pad_compression_upper_N=front_force/2+pad_delta,conditional_keeper_pullaway_upper_N=max(0,pad_delta-front_force/2),nominal_land_area_each_mm2=128,gross_contact_pressure_upper_MPa=(front_force/2+pad_delta)/128,keeper_gross_bending_MPa=gross_stress))
out=dict(scope='Ideal transverse supports at wheel-plane force application; gross static bounds. Omits body weight, assembly preload, casting strength, stress concentrations, fatigue and verified grip. Not an assembly load rating.',front_z_mm=front,rear_z_mm=rear,support_span_mm=span,front_reaction_per_N=ratio,rear_opposing_reaction_per_N=ratio-1,cases=cases,qualified=False)
assert ratio<1.6
(R/'front_capture_loads.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
