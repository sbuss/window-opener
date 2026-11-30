/* Motion equations retained from the T12 CAD review. */
export function createKinematics(P){
function solve(theta){let t=theta*Math.PI/180,A=[0,P.housing_pivot_y,P.housing_pivot_z],C=[0,P.cross_shaft_y,P.cross_shaft_z],B=[0,C[1]-P.crank_radius*Math.cos(t),C[2]+P.crank_radius*Math.sin(t)],dy=B[1]-A[1],dz=B[2]-A[2],len=Math.hypot(dy,dz),phi=Math.asin(-A[1]/len)-Math.atan2(dy,dz);return{A,B,C,phi,len}}
function body(p,s){let[x,y,z]=p,dy=y-s.A[1],dz=z-s.A[2];return[x,s.A[1]+dy*Math.cos(s.phi)-dz*Math.sin(s.phi),s.A[2]+dy*Math.sin(s.phi)+dz*Math.cos(s.phi)]}
function spring(p,m,releaseDegrees){let t=releaseDegrees*Math.PI/180,H=P.rear_hinge_axis_mm;
 if(m.name==='Front_compression_spring'){
  const base=P.spring_base_y_mm,L0=P.spring_nominal_length_mm,z=P.drawbolt_xz_mm[1],dy=base+L0-H[1],dz=z-H[2],ty=H[1]+dy*Math.cos(t)-dz*Math.sin(t),tz=H[2]+dy*Math.sin(t)+dz*Math.cos(t),ay=ty-base,az=tz-z,len=Math.hypot(ay,az),u=(p[1]-base)/L0,rz=p[2]-z;
  return[p[0],base+u*ay-rz*az/len,z+u*az+rz*ay/len];
 }
 if(m.name==='Spring_guide_sleeve'){
  const g=P.spring_base_y_mm+.05,yy=H[1]+(g-H[1])*Math.cos(t)-(P.drawbolt_xz_mm[1]-H[2])*Math.sin(t),delta=g-yy;
  return[p[0],H[1]+(p[1]-H[1])*Math.cos(t)-(p[2]-H[2])*Math.sin(t)+delta,H[2]+(p[1]-H[1])*Math.sin(t)+(p[2]-H[2])*Math.cos(t)+delta*Math.tan(t)];
 }
 if(!m.spring_moving)return p;
 return[p[0],H[1]+(p[1]-H[1])*Math.cos(t)-(p[2]-H[2])*Math.sin(t),H[2]+(p[1]-H[1])*Math.sin(t)+(p[2]-H[2])*Math.cos(t)];}
function limitDep(c,theta){
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const U=c.U,N=c.normal,W=c.W,h=c.origin.map((x,i)=>x+12.15*U[i]-12.4*N[i]),t=-theta*Math.PI/180;
 const Y=p=>P.cross_shaft_y+(p[1]-P.cross_shaft_y)*Math.cos(t)-(p[2]-P.cross_shaft_z)*Math.sin(t);
 function gap(dep){const height=7.95-dep,reach=Math.sqrt(400-height*height),tip=h.map((x,i)=>x-U[i]*reach-N[i]*height),delta=tip.map((x,i)=>x-h[i]),perp=cross(W,delta).map(x=>x/20),support=.15*Math.abs(perp[1]*Math.cos(t)-perp[2]*Math.sin(t))+1.7*Math.abs(W[1]*Math.cos(t)-W[2]*Math.sin(t));return P.limit_roof_underside_y_mm-Math.max(Y(h),Y(tip))-support;}
 if(gap(0)>=0)return 0;let lo=0,hi=4.5;if(gap(hi)<0)return 4.5;
 for(let i=0;i<28;i++){const m=(lo+hi)/2;if(gap(m)<0)lo=m;else hi=m;}return hi;
}
function transformPart(p,m,s,theta,releaseDegrees=0){
 if(['housing','follower','adapter','spring'].includes(m.group))return body(spring(p,m,releaseDegrees),s);
 const rotate=p=>{const t=-theta*Math.PI/180,dy=p[1]-s.C[1],dz=p[2]-s.C[2];return[p[0],s.C[1]+dy*Math.cos(t)-dz*Math.sin(t),s.C[2]+dy*Math.sin(t)+dz*Math.cos(t)];};
 if(m.group==='limit_actuator'){
  const c=P.limit_switches.find(c=>m.name.startsWith(c.id)),dep=limitDep(c,theta),reach=Math.sqrt(400-(7.95-dep)**2),h=c.origin.map((x,i)=>x+12.15*c.U[i]-12.4*c.normal[i]),r=p.map((x,i)=>x-h[i]),dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),a=-dot(r,c.U),b=-dot(r,c.normal),w=dot(r,c.W),d=Math.atan2(7.95-dep,reach)-Math.atan2(7.95,Math.sqrt(400-7.95**2)),aa=a*Math.cos(d)-b*Math.sin(d),bb=a*Math.sin(d)+b*Math.cos(d);
  return rotate(h.map((x,i)=>x-c.U[i]*aa-c.normal[i]*bb+c.W[i]*w));
 }
 if(m.group==='limit_flex'){
  const points=P.limit_service_loop_points,lengths=points.slice(1).map((p,i)=>Math.hypot(...p.map((x,j)=>x-points[i][j]))),total=lengths.reduce((a,b)=>a+b,0),i=m.flex_index;
  function posed(p,along){const u=along/total,w=1-u*u*(3-2*u),t=-theta*w*Math.PI/180,dy=p[1]-s.C[1],dz=p[2]-s.C[2];return[p[0],s.C[1]+dy*Math.cos(t)-dz*Math.sin(t),s.C[2]+dy*Math.sin(t)+dz*Math.cos(t)];}
  const offset=lengths.slice(0,i).reduce((a,b)=>a+b,0),a=points[i],b=points[i+1],aa=posed(a,offset),bb=posed(b,offset+lengths[i]),d=b.map((x,j)=>(x-a[j])/lengths[i]),v=bb.map((x,j)=>x-aa[j]),len=Math.hypot(...v),u=v.map(x=>x/len),dot=(a,b)=>a.reduce((n,x,j)=>n+x*b[j],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],r=p.map((x,j)=>x-a[j]),long=dot(r,d),radial=r.map((x,j)=>x-long*d[j]),k=cross(d,u),c=dot(d,u);
  let out;
  if(c>-.999999){const kr=cross(k,radial),kkr=cross(k,kr);out=radial.map((x,j)=>x+kr[j]+kkr[j]/(1+c));}
  else{let axis=cross(d,Math.abs(d[0])<.8?[1,0,0]:[0,1,0]),l=Math.hypot(...axis);axis=axis.map(x=>x/l);out=radial.map((x,j)=>2*axis[j]*dot(axis,radial)-x);}
  return aa.map((x,j)=>x+out[j]+u[j]*long*len/lengths[i]);
 }
 if(m.arm_moving)return rotate(p);
 return p;
}
return {solve,body,spring,limitDep,transformPart};
}
