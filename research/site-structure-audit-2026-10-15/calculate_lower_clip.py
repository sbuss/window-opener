"""Q8 ideal support and local-jaw bending screen;not an old-yoke or assembly rating."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent;p=json.loads((R.parents[1]/'revisions/rev-q-machined/cad/parameters.json').read_text())
f=p['front_capture_z_mm'];r=p['clamp_centres_z_mm'][0];span=f-r;ratio=-r/span;w=p['existing_yoke_strip_width_mm'];a=p['keeper_bolt_x_mm'];b=22;d=p['lower_gap_finger_thickness_mm'];rows=[]
for label,radial,torque in [('5lb estimate with assumedmu0.4',None,5*4.448221615*.0254),('150N axle-screen sensitivity;not mount duty',150,1.35)]:
 ft=torque/.0254;normal=ft/.4 if radial is None else math.sqrt(radial*radial-ft*ft);radial=math.hypot(normal,ft);front=ratio*radial;rear=(ratio-1)*radial
 roll=abs(p['roller_center_y_mm'])/1000*ft+torque
 # Uniform half-pad resultants at +/-W/4;static triangle-bound rolling couple.
 pad1=front/2+roll/(w/2/1000);pad2=front/2-roll/(w/2/1000)
 rb=(pad1*(a-w/4)+pad2*(a+w/4))/(2*a);ra=front-rb
 moments=[ra*(x+a)-sum(P*(x-xp) for xp,P in [(-w/4,pad1),(w/4,pad2)] if xp<x) for x in [-a,-w/4,w/4,a]]
 stress=max(abs(m) for m in moments)/(b*d*d/6)
 rows.append(dict(label=label,radial_N=radial,front_support_N=front,rear_opposing_N=rear,rolling_couple_triangle_bound_Nm=roll,half_pad_forces_N=[pad1,pad2],ideal_screw_reactions_N=[ra,rb],maximum_jaw_gross_bending_MPa=stress,with_assumed_K2_MPa=stress*2,land_area_each_face_mm2=w*b,physical_validation=False))
out=dict(front_z_mm=f,rear_z_mm=r,span_mm=span,front_reaction_per_N=ratio,rear_opposing_per_N=ratio-1,strip_width_mm=w,strip_width_user_confirmed=True,rows=rows,scope='Ideal beam at bolt axes with assumed half-pad contact resultants. Omits actual old-strip bending/material,preload,thread stripping,slip,fatigue and contact irregularity. K2 is an engineering assumption;no mount load rating.',qualified=False)
(R/'lower_clip_loads.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
