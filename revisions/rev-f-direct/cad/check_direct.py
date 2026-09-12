"""Combined motions and mount interfaces for the simpler direct drive."""
sprung=[q for q in items if q['spring_moving']]
static=[q for q in items if q['group'] in ('housing','adapter')]
local=[];combined=[];spring_checks=[]
for release in range(9):
 r=App.Rotation(V(0,0,1),release);pivot=V(P['hinge_x'],cy,0)
 def pt(x,y,z):return pivot+r.multVec(V(x,y,z)-pivot)
 eye=pt(P['spring_moving_x'],cy+P['spring_moving_y_offset'],P['spring_anchor_z']);fixed=V(P['spring_fixed_x'],P['spring_fixed_y'],P['spring_anchor_z'])
 roller=pt(0,cy,0);span=(eye-fixed).Length
 spring_checks.append({'release_deg':release,'spring_eye_spacing_mm':round(span,3),'roller_center_distance_mm':round(math.hypot(roller.x,roller.y),3)})
 for a in sprung:
  sh=a['base'].copy();sh.rotate(pivot,V(0,0,1),release)
  for b in static:
   if a['name'].startswith('Silicone_tire') and b['name']=='Existing_pulley':continue
   if not sh.BoundBox.intersect(b['base'].BoundBox):continue
   ov=sh.common(b['base']).Volume
   if ov>.1:local.append([release,a['name'],b['name'],round(ov,3)])
for theta in angles:
 for release in (0,4,8):
  _,geom=pose_shapes(theta,release)
  for a in [q for q in items if q['group'] in ('follower','adapter')]:
   targets=[q['name'] for q in items if q['group'] in ('pivot','structure','roof','output')]+['Crank_cheek_left','Crank_cheek_right','Crank_pin','Straight_exposed_screw']
   for name in targets:
    aa,bb=geom[a['name']],geom[name]
    if not aa.BoundBox.intersect(bb.BoundBox):continue
    ov=aa.common(bb).Volume
    if ov>.1:combined.append([theta,release,a['name'],name,round(ov,3)])
# All moving-part internal overlaps, excluding source roller set screws which intentionally bite their hub.
internal=[]
for i,a in enumerate(sprung):
 for b in sprung[i+1:]:
  if a['name'].startswith('Roller_set_screw') or b['name'].startswith('Roller_set_screw'):continue
  if not a['base'].BoundBox.intersect(b['base'].BoundBox):continue
  ov=a['base'].common(b['base']).Volume
  if ov>.1:internal.append([a['name'],b['name'],round(ov,3)])
# Contacts in the load path are checked for distance, not silently assumed from appearance.
interface_pairs=[('Housing_collar_lower','Housing_collar_upper'),('Motor_swing_carriage','GM37_motor'),('Motor_swing_carriage','Metal_cheek_front'),('Moving_spring_eye','Motor_swing_carriage')]
distances=[]
for aa,bb in interface_pairs:
 a=next(q for q in items if q['name']==aa)['base'];b=next(q for q in items if q['name']==bb)['base'];distances.append([aa,bb,round(a.distToShape(b)[0],4)])
fa=V(P['spring_fixed_x'],P['spring_fixed_y'],P['spring_anchor_z']);ma=V(P['spring_moving_x'],cy+P['spring_moving_y_offset'],P['spring_anchor_z']);force=(fa-ma).normalize()*P['spring_force_assumed_N'];lever=ma-V(P['hinge_x'],cy,P['spring_anchor_z']);torque=lever.cross(force).z
old=json.loads((PROJECT/'revisions/rev-e-offset/output/model_data.json').read_text())['parts']
old_min=min(v[1] for m in old if m['group'] in ('follower','adapter') for v in m['vertices'])
new_min=min(q['base'].BoundBox.YMin for q in items if q['group'] in ('follower','adapter','spring'))
report.update(local_release_interferences=local,combined_motion_interferences=combined,moving_internal_interferences=internal,release_samples=9,combined_motion_samples=len(angles)*3,spring_spacing=spring_checks,modeled_interfaces=distances,packaging={'old_drive_lowest_y_mm':round(old_min,3),'new_drive_lowest_y_mm':round(new_min,3),'lower_extent_reduction_mm':round(new_min-old_min,3)},preload={'assumed_tension_N':P['spring_force_assumed_N'],'normal_force_before_gravity_N':round(-torque/P['hinge_x'],2),'nominal_tangential_force_moment_arm_mm':0,'scope':'Illustrative static balance at nominal contact. Actual spring, motor weight, contact friction and gravity direction are not commissioned.'})
report['scope']='Assumed site envelope and sampled motion only. No real force/stroke measurements. Pivot fits, spring rating, clamp grip, bent/welded joints, motor heating, shaft retention and installed limit switches remain unverified. Spring coil is nominal only and excluded from release collision checks; tire compression excluded.'
(ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'local':local,'combined':combined,'internal':internal,'interfaces':distances,'packaging':report['packaging'],'spring':spring_checks},indent=2))
assert not local and not combined and not internal,'Resolve the direct-mount interference.'
