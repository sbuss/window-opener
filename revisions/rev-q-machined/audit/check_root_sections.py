"""Q14 local web-root audit. Excludes the separate spring tab from section integrals.
Conditional beam/rectangle-torsion screen,not3D FEA,fatigue or installed-load proof.
Rectangular torsion coefficient basis:MIT1.050Chapter8,Tablek2,0.208squareto1/3slender.
https://live.ocw.mit.edu/courses/1-050-solid-mechanics-fall-2004/8c30fdf15d9d50c02f4215903c847d7f_emech8_04.pdf
"""
from pathlib import Path
import sys,json,math,hashlib
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
P=json.loads((R/'cad/parameters.json').read_text());p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
def read(path):
 d=A.openDocument(str(path));q={}
 for o in d.Objects:
  if 'Role' not in o.PropertiesList:continue
  s=o.Shape.copy()
  if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
  q[o.Label.replace(' ','_')]=s
 A.closeDocument(d.Name);return q
native=R/'cad/transom_machined_rev_q.FCStd';new=read(native);old=read(R/'reference/q13.FCStd')
def plane(y,x0=-1,x1=35,z0=-180,z1=-35):
 return Part.Face(Part.makePolygon([V(x0,y,z0),V(x1,y,z0),V(x1,y,z1),V(x0,y,z1),V(x0,y,z0)]))
def section(sh,y,rear,current=False,load_xy=(18,-54)):
 sec=sh.common(plane(y));assert len(sec.Faces)==1,(y,len(sec.Faces))
 verts,faces=sec.tessellate(.005)
 # Work near the section so raw second moments do not subtract hugeZ offsets.
 origin=sec.CenterOfMass;points=[(v.x-origin.x,v.z-origin.z) for v in verts]
 ar=sx=sz=xx=zz=xz=0
 for tri in faces:
  pts=[points[i] for i in tri];xs=[v[0] for v in pts];zs=[v[1] for v in pts]
  area=abs((xs[1]-xs[0])*(zs[2]-zs[0])-(xs[2]-xs[0])*(zs[1]-zs[0]))/2
  ar+=area;sx+=area*sum(xs)/3;sz+=area*sum(zs)/3
  xx+=area*(sum(v*v for v in xs)+xs[0]*xs[1]+xs[1]*xs[2]+xs[2]*xs[0])/6
  zz+=area*(sum(v*v for v in zs)+zs[0]*zs[1]+zs[1]*zs[2]+zs[2]*zs[0])/6
  xz+=area*(sum(xs)*sum(zs)+sum(x*z for x,z in pts))/12
 assert abs(ar-sec.Area)/sec.Area<.002,(ar,sec.Area)
 cx=sx/ar;cz=sz/ar;xx-=ar*cx*cx;zz-=ar*cz*cz;xz-=ar*cx*cz
 cx+=origin.x;cz+=origin.z;det=xx*zz-xz*xz;assert det>0
 # Load acts at the moving bushing,not at the fixed threaded register.
 # Bushing frontmostZ=web datum+10.175;add0.5mm permitted axial movement.
 pivot=(*load_xy,(-151.5 if rear else -54)+10.675)
 dx,dy,dz=pivot[0]-cx,pivot[1]-y,pivot[2]-cz
 coeff=[]
 for fx,fy,fz in [(1,0,0),(0,1,0),(0,0,1)]:
  mx=dy*fz-dz*fy;mz=dx*fy-dy*fx
  bx=(mz*zz+mx*xz)/det;bz=(-mx*xx-mz*xz)/det
  coeff.append([fy/ar+bx*(vx-cx)+bz*(vz-cz) for vx,vz in [(v.x,v.z) for v in verts]])
 # Worst normal stress over all150N force-vector directions,not three separate claims.
 normal=150*max(math.sqrt(sum(coeff[j][i]**2 for j in range(3))) for i in range(len(verts)))
 # Assign all root-axis torsion to a verified inscribed rectangular sub-section.
 # beta0.208 is the conservative square-section coefficient for a>=b rectangles.
 # This deliberately omits stiffness credit for the surrounding metal;not a3D stress solution.
 candidates=[(12.3,min(20.0,sec.BoundBox.XMax-.35),sec.BoundBox.ZMin+.04,sec.BoundBox.ZMax-.04)] if rear else [(2.5,24.5,sec.BoundBox.ZMin+.04,sec.BoundBox.ZMax-.04)]
 if rear:
  oldsec=old['Machined_rear_drop'].common(plane(y))
  candidates.append((12.3,oldsec.BoundBox.XMax-.05,-154.475 if current else -151.475,-148.350))
 contained=[]
 for xl,xh,zl,zh in candidates:
  rect=plane(y,xl,xh,zl,zh)
  if abs(sec.common(rect).Area-rect.Area)<.002:
   aa,bb=sorted((xh-xl,zh-zl),reverse=True);contained.append((.208*aa*bb*bb,aa,bb,[xl,xh,zl,zh]))
 assert contained,(y,'no contained torsion rectangle')
 modulus,aa,bb,rectangle=max(contained)
 torsion=150*math.hypot(dx,dz)/(.208*aa*bb*bb)
 direct=1.5*150/ar
 vm=2*math.sqrt(normal**2+3*(torsion+direct)**2)
 return dict(y_mm=y,load_point_xy_mm=list(load_xy),area_mm2=sec.Area,centroid_xz_mm=[cx,cz],I_xx_mm4=zz,I_zz_mm4=xx,I_xz_mm4=xz,normal_stress_bound_MPa=normal,rectangle_torsion_screen_MPa=torsion,direct_shear_screen_MPa=direct,torsion_rectangle_xz_mm=rectangle,K2_combined_screen_MPa=vm)
rows={}
for name,rear,root in [('Machined_rear_drop',True,-30.45),('Machined_front_drop',False,-36)]:
 group={}
 for label,data in [('Q13',old),('Q15',new)]:
  ys=[root-.01]+[root-.15+i*((-47.35)-(root-.15))/24 for i in range(25)]
  samples=[section(data[name],y,rear,label=='Q15',load_xy) for y in ys for load_xy in [(18,-54),(22,-71)]]
  group[label]=dict(junction=samples[0],worst=max(samples,key=lambda q:q['K2_combined_screen_MPa']),samples=samples)
 rows[name]=group
# Scope the old area-check regression to exactly the web:the adjacent spring tab is excluded.
old_web=old['Machined_rear_drop'].common(plane(-30.6)).Area
old_total=old['Machined_rear_drop'].common(plane(-30.6,-50,50)).Area
assert old_total-old_web>35 and old_web<20 and rows['Machined_rear_drop']['Q15']['junction']['area_mm2']>95
passes=all(rows[n]['Q15']['worst']['K2_combined_screen_MPa']<200 for n in rows)
assert all(rows[n]['Q15']['worst']['K2_combined_screen_MPa']<rows[n]['Q13']['worst']['K2_combined_screen_MPa'] for n in rows)
# Cover rear opening extends4mm backward to clear the reinforced web.
# All other body,shaft,spring-seat and purchased geometry is unchanged.
changed={'Machined_front_drop','Machined_rear_drop','Machined_cover'};errors={}
cover_removed=old['Machined_cover'].cut(new['Machined_cover'])
cover_added=new['Machined_cover'].cut(old['Machined_cover'])
old_channel=Part.makeBox(11.002,120,83.002,V(12.499,-135,-137.001))
assert cover_added.cut(old_channel).Volume<.002
# The shiftedR3 opening corner also removes material in the original corner band.
window=Part.makeBox(64.002,120,7.002,V(-33.001,-135,-156.501))
assert cover_removed.cut(window).Volume<.002
for n in old:
 if n in changed:continue
 err=abs(old[n].Volume-new[n].Volume)
 if err>.002:errors[n]=err
assert not errors,errors
out=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),prior_sha256=hashlib.sha256((R/'reference/q13.FCStd').read_bytes()).hexdigest(),pass_all=passes,physical_validation=False,force_vector_sensitivity_N=150,load_cases="150Nforce-vector envelope at pivot or release stop separately,not simultaneous loads",pivot_load_z_offset_from_web_datum_mm=10.675,K_allowance=2,acceptance_screen_MPa=200,screen_limit_note='Engineering comparison threshold,not certified hot yield or a safety-factor claim.',excluded_old_spring_tab_area_mm2=old_total-old_web,cover_local_relief_removed_mm3=cover_removed.Volume,cover_channel_added_mm3=cover_added.Volume,root_sections=rows,unchanged_component_volume_errors_mm3=errors,scope='Actual local net-section integrals and ideal beam/inscribed-rectangle torsion sensitivity. No FEA,cutting-force,fillet peak stress,fatigue,thermal-strength or installed-load qualification.')
(R/'output/root_section_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({n:{lab:dict(area=g[lab]['junction']['area_mm2'],worst=g[lab]['worst']['K2_combined_screen_MPa'],y=g[lab]['worst']['y_mm']) for lab in g} for n,g in rows.items()},indent=2))

assert passes,"Full pivot-offset root screen exceeds200MPa;inspect root_section_checks.json"
