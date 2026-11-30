"""Targeted fit checks beyond the retained Rev D full-site motion scan."""
static=[q for q in items if q['group'] in ('housing','adapter') or (q['group']=='follower' and not q['spring_moving'])]
sprung=[q for q in items if q['spring_moving']]
contacts=[];mins=[]
ignore=('Compression_spring_reference','Pivot_M6','Pivot_spacer','Spring_lower_seat')
for release in (0,2,4,6,8):
 for q in sprung:
  s=q['base'].copy();s.rotate(V(44,cy,0),V(0,0,1),release)
  for e in static:
   if e['name'].startswith(ignore):continue
   if q['name'].startswith('Silicone_tire') and e['name']=='Existing_pulley':continue
   overlap=s.common(e['base']).Volume if s.BoundBox.intersect(e['base'].BoundBox) else 0
   if overlap>.1:contacts.append({'release_deg':release,'moving':q['name'],'fixed':e['name'],'overlap_mm3':round(overlap,3)})
 # A rigid-body rotation of both centers must preserve center distance and belt length.
 rot=App.Rotation(V(0,0,1),release);v=rot.multVec(V(mx,my-cy,0))
 assert abs(v.Length-C)<1e-9
# Check new motor/belt/cassette against fixed trunnion stubs at combinations of motions.
combined=[]
for angle in angles:
 for release in (0,8):
  _,sh=pose_shapes(angle,release)
  for q in sprung:
   for e in [t for t in items if t['group'] in ('pivot','structure','roof','output')]:
    ov=sh[q['name']].common(sh[e['name']]).Volume if sh[q['name']].BoundBox.intersect(sh[e['name']].BoundBox) else 0
    if ov>.1:combined.append({'crank_deg':angle,'release_deg':release,'moving':q['name'],'fixed':e['name'],'overlap_mm3':round(ov,3)})
new_prefix=('Timing_','Input_','Belt_','Offset_','Motor_tie','Cradle_','Roller_shaft')
new_internal=[]
for i,a in enumerate(sprung):
 for b in sprung[i+1:]:
  if not(a['name'].startswith(new_prefix) or b['name'].startswith(new_prefix)):continue
  if not a['base'].BoundBox.intersect(b['base'].BoundBox):continue
  v=a['base'].common(b['base']).Volume
  if v>.1:new_internal.append([a['name'],b['name'],round(v,3)])
report['new_transmission_internal_overlaps']=new_internal
F=30;L=67;E=68950;I=12*3**3/12
report.update(offset_drive={'motor_center_radial_mm':round(math.hypot(mx,my),3),'old_motor_center_radial_mm':round(abs(cy),3),'center_distance_mm':C,'belt_pitch_length_mm':2*C+2*math.pi*rp,'ratio':1,'teeth_in_mesh_nominal':10,'motor_rearward_shift_mm':P['offset_motor_rear_shift_mm'],'belt_tension_difference_at_0_847Nm_N':round(.847/(rp/1000),2),'pulley_geometry':'Smooth envelopes; teeth, set screws, hub lengths and torque rating not validated.'},bracket_screen={'force_N_assumed_not_measured':F,'aluminum_E_N_per_mm2_assumed':E,'old_strap_length_mm':L,'old_strap_I_mm4':I,'equal_share_deflection_mm':round((F/2)*L**3/(3*E*I),3),'scope':'Ideal isolated cantilever under weak-axis load; ignores rail coupling, joints and clamp compliance. No whole-assembly stiffness prediction or strength certification.'},spring_motion_internal_interferences=contacts,combined_site_interferences=combined,spring_release_samples=5,combined_site_poses=len(angles)*2)
report['scope']='Layout study. Sampled housing/crank motion and 0–8 degree release clearance for new assembly; teeth, threads, real endpoints, detailed joints, bearing retention, spring compression shape and structural strength are not validated. Spring contact and tire compression excluded from collision failure.'
(ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'internal_interferences':contacts,'combined_interferences':combined},indent=2))
assert not contacts and not combined and not new_internal,'Resolve new motion interferences.'
