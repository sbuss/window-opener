"""Reopen delivered files; verify catalog interfaces, sampled motion and site clearance."""
import sys,json,math
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
ROOT=Path(__file__).resolve().parent.parent; PROJECT=ROOT.parents[1];V=A.Vector
sys.path.insert(0,str(PROJECT/'revisions/rev-f-direct/cad'))
from kinematics import solve,alignment_error,body_point
P=json.loads((ROOT/'cad/parameters.json').read_text());R=json.loads((ROOT/'output/verification.json').read_text())
doc=A.openDocument(str(ROOT/'cad/transom_catalog_rev_g.FCStd'))
obs=[o for o in doc.Objects if o.isDerivedFrom('Part::Feature')]
assert all(o.Shape.isValid() and o.Shape.Volume>0 for o in obs)
step=Part.read(str(ROOT/'cad/transom_catalog_rev_g.step'));assert step.isValid()
exp=[o for o in obs if o.Role!='glazing'];vol=sum(o.Shape.Volume for o in exp)
# STEP round-trip may heal vendor surface tolerances. Match every solid by centroid and volume.
ns=[(o.Name,s.CenterOfMass,s.Volume) for o in exp for s in o.Shape.Solids]
ss=[(s.CenterOfMass,s.Volume) for s in step.Solids]
assert len(ns)==len(ss)
unused=set(range(len(ss)));matches=[]
for name,c,v in ns:
 j=min(unused,key=lambda j:(c-ss[j][0]).Length+abs(v-ss[j][1])/(1+v))
 c2,v2=ss[j];unused.remove(j);matches.append(dict(part=name,centroid_delta_mm=(c-c2).Length,volume_delta_mm3=abs(v-v2),volume_relative=abs(v-v2)/max(v,1e-9)))
R['export_check']={'native_shapes':len(obs),'native_all_valid':True,'step_valid':True,'step_solids':len(ss),'native_solids':len(ns),'volume_difference_mm3':abs(vol-step.Volume),'volume_relative_difference':abs(vol-step.Volume)/vol,'max_solid_centroid_shift_mm':max(m['centroid_delta_mm'] for m in matches),'largest_solid_differences':sorted(matches,key=lambda m:m['volume_delta_mm3'],reverse=True)[:5]}
assert R['export_check']['max_solid_centroid_shift_mm']<.01
assert abs(vol-step.Volume)/vol<1e-6
print('Export solids matched; starting carriage release checks',flush=True)
S=V(P['hinge_x'],P['hinge_y'],0);eng=P['engagement_angle_deg']
def bodyplace(theta):
 p=solve(P,theta);a=V(*p['A']);r=A.Rotation(V(1,0,0),p['housing_angle_deg']);return p,A.Placement(a-r.multVec(a),r)
_,nom=bodyplace(P['nominal_crank_angle_deg'])
Q=[]
for o in obs:
 if o.Role=='dynamic':continue
 name=o.Label.replace(' ','_');s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 if o.SpringMoving:s.rotate(S,V(0,0,1),-eng)
 Q.append(dict(name=name,role=o.Role,moving=o.SpringMoving,base=s))
def local(q,release):
 s=q['base'].copy()
 if q['moving']:s.rotate(S,V(0,0,1),eng+release)
 return s
def collision(a,b):
 if not a.BoundBox.intersect(b.BoundBox):return 0
 s=a.common(b);return 0 if s.isNull() else s.Volume
# Clearances between moving and stationary parts are independent of housing swivel.
follow=[q for q in Q if q['moving'] and '_M4_' not in q['name']]
fixed=[q for q in Q if q['role'] in ('adapter','housing') and not q['moving'] and '_M4_' not in q['name']]
R['release_collisions']=[]
for release in range(9):
 for q in follow:
  a=local(q,release)
  for f in fixed:
   if q['name'].startswith('Hinge_') and f['name'].startswith('Hinge_'):continue
   if q['name']=='Stealth_tire' and f['name']=='Existing_pulley' and release==0:continue
   ov=collision(a,f['base'])
   if ov>.1:R['release_collisions'].append({'release_deg':release,'a':q['name'],'b':f['name'],'volume_mm3':round(ov,3)})
R['release_samples']=9
print('Release checks done; checking 90 site poses',flush=True)
# New motor/mount against the old fixed structure and driven linkage at 90 combined poses.
new=[q for q in Q if q['role'] in ('follower','adapter')]
site=[q for q in Q if q['role'] in ('structure','roof','pivot')]
R['site_collisions']=[]
def rod(a,b,r):
 a,b=V(*a),V(*b);v=b-a;return Part.makeCylinder(r,v.Length,a,v.normalize())
for i in range(30):
 theta=P['crank_angle_min_deg']+(P['crank_angle_max_deg']-P['crank_angle_min_deg'])*i/29 if 'crank_angle_min_deg' in P else -68+116*i/29
 pose,bp=bodyplace(theta);b,c=pose['B'],pose['C']
 dyn=[('Crank_'+str(x),rod((x,c[1],c[2]),(x,b[1],b[2]),8)) for x in (-16,16)]
 dyn += [('Crank_pin',rod((-20,b[1],b[2]),(20,b[1],b[2]),5)),('Straight_screw',rod(body_point(P,pose,(0,0,P['pulley_width']/2)),b,6.35))]
 for release in (0,4,8):
  for q in new:
   a=local(q,release);a.Placement=bp.multiply(a.Placement)
   for name,s in [(f['name'],f['base']) for f in site]+dyn:
    ov=collision(a,s)
    if ov>.1:R['site_collisions'].append(dict(crank_deg=theta,release_deg=release,a=q['name'],b=name,volume_mm3=round(ov,3)))
R['combined_site_poses']=90
R['analytic_axis_max_error_mm']=max(alignment_error(P,solve(P,-68+116*i/1000)) for i in range(1001))
R['unintended_nominal_collisions']=[r for r in R['collisions'] if {r['a'],r['b']}!={'Stealth_tire','Existing_pulley'}]
R['fastener_heads']=json.loads((ROOT/'output/fastener_head_verification.json').read_text())
R['cad_fit_pass']=not(R['fastener_heads']['collisions'] or R['fastener_heads'].get('release_fastener_collisions',[]) or R['unintended_nominal_collisions'] or R['release_collisions'] or R['site_collisions'] or R.get('boolean_failures')) and all(c['channel_hole_overlap_mm3']<.01 for c in R['interface_checks'])
R['check_scope']='Native/STEP integrity; nominal pair overlaps excluding listed purchased fit/thread pairs; 22 mounting-hole probes; 22 nominal screw-head clearance checks; nine carriage release samples; 90 combined poses against estimated site and crank/screw. Spring deformation, thread strength, grip, tire contact pressure and continuous physical motion are not validated.'
(ROOT/'output/verification.json').write_text(json.dumps(R,indent=2)+'\n')
print(json.dumps({k:v for k,v in R.items() if k not in ['interface_checks']},indent=2))
