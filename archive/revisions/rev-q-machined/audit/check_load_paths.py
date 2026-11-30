"""Q15 correlated rigid-body reactions and CAD gross-section screens.
No FEA, fatigue, certified hot allowable, purchased-joint capacity or installed-load proof.
All forces N, positions mm, moments Nmm. The cover carries no credited mechanism load.
"""
from pathlib import Path
import sys,json,math,hashlib,itertools
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part
import numpy as np
R=Path(__file__).resolve().parents[1];PR=R.parents[1];V=A.Vector
sys.path.insert(0,str(PR/'revisions/rev-f-direct/cad'));from kinematics import solve
sys.path.insert(0,str(R/'cad'));from spring_geometry import SEAT
P=json.loads((R/'cad/parameters.json').read_text());native=R/'cad/transom_machined_rev_q.FCStd'
p=solve(P,18);a=V(*p['A']);rot=A.Rotation(V(1,0,0),p['housing_angle_deg']);nom=A.Placement(a-rot.multVec(a),rot)
d=A.openDocument(str(native));shapes={}
for o in d.Objects:
 if 'Role' not in o.PropertiesList:continue
 s=o.Shape.copy()
 if o.Role in ('housing','adapter','follower','spring'):s.Placement=nom.inverse().multiply(s.Placement)
 shapes[o.Label.replace(' ','_')]=s
S=np.array([18.,-54.,0]);zs=np.array(P['hinge_stations_z_mm'])+10.675;span=zs[1]-zs[0]
def rotate(xy,deg):
 t=math.radians(deg);x,y=np.array(xy)-S[:2];return S[:2]+[x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t)]
def load(point,force,moment=(0,0,0)):return (np.array(point,dtype=float),np.array(force,dtype=float),np.array(moment,dtype=float))
def wrench(loads,origin):
 f=sum((q[1] for q in loads),np.zeros(3));m=sum((np.cross(q[0]-origin,q[1])+q[2] for q in loads),np.zeros(3));return f,m
cases=[]
for crank,mass,cgx,cgz in itertools.product((-68,18,48),(1.2,1.6),(-10,10),(-125,-60)):
 theta=math.radians(solve(P,crank)['housing_angle_deg']);gravity=np.array([0,-mass*9.80665*math.cos(theta),mass*9.80665*math.sin(theta)])
 for mode,release,tangent,axial,share,axial_at in itertools.product(('drive','static','released'),(0,),(22.2411080763,-22.2411080763,1350/25.4,-1350/25.4),(-10,10),(0,.5,1),(0,1)):
  # Drive equilibrium has no stop force. Released endpoint has no tire contact.
  if mode=='drive' and (share!=.5 or axial_at!=1):continue
  if mode=='released' and (abs(tangent)!=1350/25.4 or tangent<0 or axial!=10):continue
  release=8.9 if mode=='released' else 0
  springs=[];fixed_springs=[]
  for z,off in zip(P['hinge_stations_z_mm'],P['spring_eye_plane_offsets_mm']):
   aa=np.array(P['spring_fixed_xy_mm']);bb=rotate(P['spring_moving_xy_mm'],release);u=aa-bb;length=float(np.linalg.norm(u));force=(5.49+.98*(length-2*SEAT+10-50))*u/length
   springs.append(load([*bb,z+off],[*force,0]));fixed_springs.append(load([*aa,z+off],[*-force,0]))
  cg=[*rotate((cgx,-90),release),cgz];g=load(cg,gravity);wc=rotate((0,P['roller_center_y_mm']),release)
  n=wc/np.linalg.norm(wc);t=np.array([-n[1],n[0]]);contact=wc-25.4*n
  if mode=='released':normal=0;tangent=0;axial=0
  elif mode=='static':normal=math.sqrt(150**2-tangent**2)
  else:
   base=springs+[g,load([*contact,0],[*(tangent*t),0])]
   normal=-wrench(base,S)[1][2]/np.cross(np.r_[contact-S[:2],0],np.r_[n,0])[2]
   assert normal>0
  tire=load([*contact,0],[*(normal*n+tangent*t),0]);ax=load([*wc,0],[0,0,axial])
  ext=springs+[g,tire,ax];momentz=wrench(ext,S)[1][2]
  stop_direction=np.array([17.,4.,0])/math.hypot(17,4)
  stop_force=0 if mode=='drive' else -momentz/math.hypot(17,4)
  stops=[load([22,-71,z],stop_direction*stop_force*fraction) for z,fraction in zip(zs,(1-share,share))]
  ext+=stops
  origin=np.array([18,-54,zs[0]]);total,moment=wrench(ext,origin)
  rear=np.array([0.,0.,0.]);front=np.array([-moment[1]/span,moment[0]/span,0.])
  front[2]=-total[2] if axial_at==1 else 0;rear[2]=-total[2]-front[2];rear[:2]=-total[:2]-front[:2]
  pivots=[load([18,-54,z],force) for z,force in zip(zs,(rear,front))]
  residual=wrench(ext+pivots,S)
  assert np.linalg.norm(residual[0])<1e-8 and np.linalg.norm(residual[1])<1e-7,(mode,residual)
  # Replace tire contact by exact bearing-force distribution plus motor torque.
  # This preserves the full wrench but follows where the load enters Q01.
  bearing_z=P['stock_bearing_centres_z_mm'];bearing_span=bearing_z[1]-bearing_z[0];rad=tire[1]
  bearing_forces=[rad*(bearing_z[1]/bearing_span),rad*(1-bearing_z[1]/bearing_span)]
  bearing_loads=[load([*wc,z],f) for z,f in zip(bearing_z,bearing_forces)]
  bearing_loads.append(load([*wc,bearing_z[1]],ax[1]))
  motor_torque=load([*wc,-85.85],[0,0,0],[0,0,-25.4*tangent])
  wb=wrench(bearing_loads+[motor_torque],S);wt=wrench([tire,ax],S)
  assert np.linalg.norm(wb[0]-wt[0])<1e-7 and np.linalg.norm(wb[1]-wt[1])<1e-6
  body_loads=springs+[g]+stops+pivots+bearing_loads+[motor_torque]
  mounts=[]
  for i,z in enumerate(P['hinge_stations_z_mm']):
   mounts.append([load(pivots[i][0],-pivots[i][1]),load(stops[i][0],-stops[i][1]),fixed_springs[i]])
  cases.append(dict(mode=mode,crank_deg=crank,mass_kg=mass,cg_xz_mm=[cgx,cgz],release_deg=release,tangent_N=tangent,normal_N=normal,axial_N=axial,stop_share_front=share,axial_locator=axial_at,pivot_forces_N=[rear.tolist(),front.tolist()],stop_forces_N=[s[1].tolist() for s in stops],mounts=mounts,body_loads=body_loads,bearing_reactions_N=[float(np.linalg.norm(x)) for x in bearing_forces],spring_forces_N=[float(np.linalg.norm(x[1])) for x in springs]))
def face2(axis,coord,rect):
 x0,x1,y0,y1=rect
 pts=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
 return Part.Face(Part.makePolygon([V(x,coord,y) if axis=='Y' else V(x,y,coord) for x,y in pts]))
def properties(shape,axis,coord,rect):
 sec=shape.common(face2(axis,coord,rect));vs,fs=sec.tessellate(.01);points=np.array([[v.x,v.z if axis=='Y' else v.y] for v in vs]);origin=points.mean(axis=0);q=points-origin
 ar=su=sv=uu=vv=uv=0.
 for tri in fs:
  x=q[list(tri),0];y=q[list(tri),1];area=abs(np.cross(q[tri[1]]-q[tri[0]],q[tri[2]]-q[tri[0]]))/2
  ar+=area;su+=area*x.sum()/3;sv+=area*y.sum()/3
  uu+=area*(sum(x*x)+x[0]*x[1]+x[1]*x[2]+x[2]*x[0])/6
  vv+=area*(sum(y*y)+y[0]*y[1]+y[1]*y[2]+y[2]*y[0])/6
  uv+=area*(x.sum()*y.sum()+sum(x*y))/12
 assert abs(ar-sec.Area)/sec.Area<.003
 cu,cv=su/ar,sv/ar;uu-=ar*cu*cu;vv-=ar*cv*cv;uv-=ar*cu*cv
 center=origin+[cu,cv];xyz=np.array([center[0],coord,center[1]]) if axis=='Y' else np.array([center[0],center[1],coord])
 return sec,ar,uu,vv,uv,points-center,xyz
def summary(case):return {k:v for k,v in case.items() if k not in ('mounts','body_loads')}
screens={};limit=200
for index,name,root in [(0,'Machined_rear_drop',-30.45),(1,'Machined_front_drop',-36)]:
 worst=(0,None);samples=[]
 for y in [root-.01]+np.linspace(root-.15,-47.35,25).tolist():
  sec,ar,xx,zz,xz,points,origin=properties(shapes[name],'Y',y,(-1,35,-180,-35));det=xx*zz-xz*xz
  candidates=[(12.3,min(20.,sec.BoundBox.XMax-.35),sec.BoundBox.ZMin+.04,sec.BoundBox.ZMax-.04)] if index==0 else [(2.5,24.5,sec.BoundBox.ZMin+.04,sec.BoundBox.ZMax-.04)]
  if index==0:candidates.append((12.3,sec.BoundBox.XMax-.05,-154.475,-148.350))
  mods=[]
  for rect in candidates:
   f=face2('Y',y,rect)
   if abs(sec.common(f).Area-f.Area)<.002:
    aa,bb=sorted((rect[1]-rect[0],rect[3]-rect[2]),reverse=True);mods.append(.208*aa*bb*bb)
  assert mods;mod=max(mods)
  forces=[];moments=[]
  for c in cases:
   f,m=wrench(c['mounts'][index][:2],origin);forces.append(f);moments.append(m)
  ff=np.array(forces);mm=np.array(moments);bx=(mm[:,2]*zz+mm[:,0]*xz)/det;bz=(-mm[:,0]*xx-mm[:,2]*xz)/det
  normals=np.max(abs(ff[:,1,None]/ar+bx[:,None]*points[:,0]+bz[:,None]*points[:,1]),axis=1)
  torsion=abs(mm[:,1])/mod;shear=1.5*np.linalg.norm(ff[:,[0,2]],axis=1)/ar;stress=2*np.sqrt(normals**2+3*(torsion+shear)**2)
  j=int(stress.argmax());samples.append(dict(y_mm=y,area_mm2=ar,K2_screen_MPa=float(stress[j]),case=summary(cases[j])))
  if stress[j]>worst[0]:worst=(float(stress[j]),samples[-1])
 screens[name]=dict(worst=worst[1],samples=samples,pass_comparison=worst[0]<limit)
 print(name,worst[0],flush=True)
# Check actual Q01 net sections. Distributed bearing forces and stator torque
# enter at their stations;the lid is absent from the stiffness model.
F=P['roller_center_y_mm']-27;body_samples=[]
for z in (-140,-125,-118,-105,-95,-85.85,-75,-65,-43,-35):
 sec,ar,xx,yy,xy,points,origin=properties(shapes['Machined_body'],'Z',z,(-40,35,F-6,-20));det=xx*yy-xy*xy
 # Three contained equal-depth floor strips;parallel rigid-twist idealization.
 # No torsional credit for the tall sidewalls or lid. Not a3D local stress solution.
 strips=[(-30,-20.5),(-12.5,12.5),(20.5,28)]
 modulus=0
 for xl,xh in strips:
  rect=face2('Z',z,(xl,xh,F-3.9,F-.1));assert abs(sec.common(rect).Area-rect.Area)<.002,(z,xl)
  modulus+=.208*(xh-xl)*3.8**2
 ff=[];mm=[]
 for c in cases:
  f,m=wrench([q for q in c['body_loads'] if q[0][2]>z],origin);ff.append(f);mm.append(m)
 ff=np.array(ff);mm=np.array(mm);bx=(-mm[:,1]*yy-mm[:,0]*xy)/det;by=(mm[:,0]*xx+mm[:,1]*xy)/det
 normal=np.max(abs(ff[:,2,None]/ar+bx[:,None]*points[:,0]+by[:,None]*points[:,1]),axis=1)
 torsion=abs(mm[:,2])/modulus;shear=1.5*np.linalg.norm(ff[:,:2],axis=1)/ar;stress=2*np.sqrt(normal**2+3*(torsion+shear)**2);j=int(stress.argmax())
 body_samples.append(dict(z_mm=z,area_mm2=ar,K2_screen_MPa=float(stress[j]),case=summary(cases[j])))
screens['Machined_body']=dict(worst=max(body_samples,key=lambda x:x['K2_screen_MPa']),samples=body_samples,pass_comparison=max(x['K2_screen_MPa'] for x in body_samples)<limit)
print('Machined_body',screens['Machined_body']['worst']['K2_screen_MPa'],flush=True)
# Joint demands only:friction/preload and old hardware have no qualified capacity.
joint=[]
for i,(name,origin) in enumerate([('rear_clamp',np.array([0,-25.4,-155.])),('front_jaw',np.array([0,-30.,-36.]))]):
 values=[]
 for c in cases:
  f,m=wrench(c['mounts'][i],origin);shear=float(np.linalg.norm(f[[0,2]]))
  if i==0:
   re=(2/3)*(8**3-5**3)/(8**2-5**2);kern=(8**2+5**2)/(4*8)
   lift=abs(f[1])+math.hypot(m[0],m[2])/kern;slip=abs(f[1])+(shear+abs(m[1])/re)/.2
  else:
   lift=abs(f[1])+abs(m[0])/(22/6)+abs(m[2])/(30/6);slip=abs(f[1])+(shear+abs(m[1])/8)/.2
  tube_normal=math.hypot(f[2],m[2]/(P['tube_od']/2))/.2
  values.append(dict(force_N=f.tolist(),moment_Nmm=m.tolist(),no_lift_preload_bound_N=lift,combined_friction_preload_bound_N=slip,tube_wrap_normal_demand_at_mu02_N=tube_normal,case=summary(c)))
 joint.append(dict(joint=name,worst_no_lift=max(values,key=lambda x:x['no_lift_preload_bound_N']),worst_friction=max(values,key=lambda x:x['combined_friction_preload_bound_N']),worst_tube_wrap=max(values,key=lambda x:x['tube_wrap_normal_demand_at_mu02_N']) if i==0 else None,capacity_qualified=False))
output=dict(native_sha256=hashlib.sha256(native.read_bytes()).hexdigest(),physical_validation=False,case_count=len(cases),equilibrium_force_tolerance_N=1e-8,equilibrium_moment_tolerance_Nmm=1e-7,comparison_threshold_MPa=limit,section_screens=screens,joint_demands=joint,max_pivot_N=[max(np.linalg.norm(c['pivot_forces_N'][i]) for c in cases) for i in (0,1)],max_stop_N=[max(np.linalg.norm(c['stop_forces_N'][i]) for c in cases) for i in (0,1)],maximum_bearing_N=max(max(c['bearing_reactions_N']) for c in cases),maximum_spring_N=max(max(c['spring_forces_N']) for c in cases),operating_normal_range_N=[min(c['normal_N'] for c in cases if c['mode']=='drive'),max(c['normal_N'] for c in cases if c['mode']=='drive')],pass_section_comparison=all(x['pass_comparison'] for x in screens.values()),scope='Sampled correlated static reactions and CAD gross-section screens with K2,not FEA,fillet peak stress,fatigue,certified hot material strength or purchased-joint grip proof.',assumptions={'moving_mass_kg':[1.2,1.6],'cg_x_mm':[-10,10],'cg_y_mm':-90,'cg_z_mm':[-125,-60],'crank_deg':[-68,18,48],'axial_wheel_N':[-10,10],'drive_tangent_N':[22.2411080763,1350/25.4],'static_radial_wheel_N':150,'release_deg':[0,8.9],'stop_load_sharing':[0,.5,1],'axial_reaction_at_either_pivot':True,'spring_force':'Catalog reference curve,not certified hot force','friction_for_joint_demand':.2,'contact_normal':'Solved from moment equilibrium in drive cases;150N resultant in stopped static cases','tire_wheel_radius_mm':25.4,'body_torsion':'Verified equal-depth parallel floor strips with rectangular coefficient0.208;no sidewall/lid credit;gross idealization','material_comparison':'200MPa arbitrary engineering screen,not certified allowable or safety factor'})
(R/'output/load_path_checks.json').write_text(json.dumps(output,indent=2)+'\n')
drive=[c for c in cases if c['mode']=='drive' and abs(c['tangent_N'])<23]
output['five_lbf_drive']=dict(normal_range_N=[min(c['normal_N'] for c in drive),max(c['normal_N'] for c in drive)],resultant_radial_range_N=[min(math.hypot(c['normal_N'],c['tangent_N']) for c in drive),max(math.hypot(c['normal_N'],c['tangent_N']) for c in drive)],maximum_required_traction_coefficient=max(abs(c['tangent_N'])/c['normal_N'] for c in drive))
(R/'output/load_path_checks.json').write_text(json.dumps(output,indent=2)+'\n')
print('Cases',len(cases),'pivot',output['max_pivot_N'],'stop',output['max_stop_N'],'pass',output['pass_section_comparison'],flush=True)
