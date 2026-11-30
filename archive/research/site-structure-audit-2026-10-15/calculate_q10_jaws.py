"""Q10 ideal jaw/stem bending sensitivity;no installed strength or preload rating."""
from pathlib import Path
import json,math,hashlib
R=Path(__file__).resolve().parent;Q=R.parents[1]/'revisions/rev-q-machined'
p=json.loads((Q/'cad/parameters.json').read_text());f=p['front_capture_z_mm'];r=p['clamp_centres_z_mm'][0];ratio=-r/(f-r)
w=p['existing_yoke_strip_width_mm'];a=p['keeper_bolt_x_mm'];rows=[]
for label,radial,torque in [('5lbf estimate,assumedmu0.4',None,5*4.448221615*.0254),('150N axle sensitivity,not mount duty',150,1.35)]:
 ft=torque/.0254;normal=ft/.4 if radial is None else math.sqrt(radial**2-ft**2);radial=math.hypot(normal,ft)
 front=ratio*radial;roll=abs(p['roller_center_y_mm'])/1000*ft+torque
 pads=[front/2+roll/(w/2/1000),front/2-roll/(w/2/1000)]
 rb=(pads[0]*(a-w/4)+pads[1]*(a+w/4))/(2*a);ra=front-rb
 moments=[ra*(x+a)-sum(P*(x-xp) for xp,P in zip([-w/4,w/4],pads) if xp<x) for x in [-a,-w/4,w/4,a]]
 M=max(abs(m) for m in moments)
 rows.append(dict(case=label,radial_N=radial,front_resultant_N=front,rolling_couple_triangle_bound_Nm=roll,half_pad_forces_N=pads,
 upper4mm_dynamic_bending_K2_MPa=2*M/(22*4**2/6),lower6mm_dynamic_bending_K2_MPa=2*M/(22*6**2/6),
 lower37x6_stem_bending_K2_MPa=2*front*23/(37*6**2/6)))
out=dict(native_sha256=hashlib.sha256((Q/'cad/transom_machined_rev_q.FCStd').read_bytes()).hexdigest(),rows=rows,
 scope='Ideal gross beam sensitivities at bolt axes with assumed half-pad resultants. Stem uses23mm contact-centre-to-web arm. K2 is an engineering assumption. Does not include bolt preload,old-yoke compliance,3D notch effects,web torsion,clamp slip,fatigue or thermal strength;not an assembly rating.',physical_validation=False)
(R/'q10_jaw_loads.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
