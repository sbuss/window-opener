/* Motion equations retained from the T12 CAD review. */
export function createKinematics(P){
function solve(theta){let t=theta*Math.PI/180,A=[0,P.housing_pivot_y,P.housing_pivot_z],C=[0,P.cross_shaft_y,P.cross_shaft_z],B=[0,C[1]-P.crank_radius*Math.cos(t),C[2]+P.crank_radius*Math.sin(t)],dy=B[1]-A[1],dz=B[2]-A[2],len=Math.hypot(dy,dz),phi=Math.asin(-A[1]/len)-Math.atan2(dy,dz);return{A,B,C,phi,len}}
function body(p,s){let[x,y,z]=p,dy=y-s.A[1],dz=z-s.A[2];return[x,s.A[1]+dy*Math.cos(s.phi)-dz*Math.sin(s.phi),s.A[2]+dy*Math.sin(s.phi)+dz*Math.cos(s.phi)]}
function spring(p,m,releaseDegrees){let t=releaseDegrees*Math.PI/180,H=P.rear_hinge_axis_mm;
 let yy=H[1]+(P.spring_ledge_under_y_mm-H[1]-(P.drawbolt_xz_mm[1]-H[2])*Math.sin(t))/Math.cos(t),top=yy-P.spring_washer_thickness_mm,bottom=P.spring_bottom_y_mm,L0=P.spring_nominal_length_mm;
 if(m.name==='Front_compression_spring')return[p[0],bottom+(p[1]-bottom)*(top-bottom)/L0,p[2]];
 if(m.name==='Spring_top_washer')return[p[0],p[1]+top-(bottom+L0),p[2]];
 if(!m.spring_moving)return p;
 return[p[0],H[1]+(p[1]-H[1])*Math.cos(t)-(p[2]-H[2])*Math.sin(t),H[2]+(p[1]-H[1])*Math.sin(t)+(p[2]-H[2])*Math.cos(t)];}
function limitDep(c,theta){let t=theta*Math.PI/180,e=[0,-Math.cos(t),Math.sin(t)],T=[0,c.sign*Math.sin(t),c.sign*Math.cos(t)],C=[0,P.cross_shaft_y,P.cross_shaft_z],dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),h=c.origin.map((x,i)=>x+12.15*c.U[i]-12.4*c.normal[i]);function gap(dep){let height=7.95-dep,reach=Math.sqrt(400-height*height),r=h.map((x,i)=>x-c.U[i]*reach-c.normal[i]*height-C[i]),rad=dot(r,e);if(rad<0||rad>52)return 1;let perp=c.U.map((x,i)=>x*height/20-c.normal[i]*reach/20),support=1.7*Math.abs(dot(c.W,T))+.15*Math.abs(dot(perp,T));return dot(r,T)-(10+support)}if(gap(0)>=0)return 0;let l=0,hv=4.5;for(let i=0;i<30;i++){let m=(l+hv)/2;if(gap(m)<0)l=m;else hv=m}return hv}
function transformPart(p,m,s,theta,releaseDegrees=0){if(['housing','follower','adapter','spring'].includes(m.group))return body(spring(p,m,releaseDegrees),s);if(m.arm_moving){let t=-theta*Math.PI/180,dy=p[1]-s.C[1],dz=p[2]-s.C[2];return[p[0],s.C[1]+dy*Math.cos(t)-dz*Math.sin(t),s.C[2]+dy*Math.sin(t)+dz*Math.cos(t)]}if(m.group==='limit_actuator'){let c=P.limit_switches.find(c=>m.name.startsWith(c.id)),dep=limitDep(c,theta),reach=Math.sqrt(400-(7.95-dep)*(7.95-dep)),hinge=c.origin.map((x,i)=>x+12.15*c.U[i]-12.4*c.normal[i]),r=p.map((x,i)=>x-hinge[i]),dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),a=-dot(r,c.U),b=-dot(r,c.normal),w=dot(r,c.W),d=Math.atan2(7.95-dep,reach)-Math.atan2(7.95,Math.sqrt(400-7.95*7.95)),aa=a*Math.cos(d)-b*Math.sin(d),bb=a*Math.sin(d)+b*Math.cos(d);return hinge.map((x,i)=>x-c.U[i]*aa-c.normal[i]*bb+c.W[i]*w)}return p}
return {solve,body,spring,limitDep,transformPart};
}
