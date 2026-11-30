// The retained GPU matrix must give the same poses as the old vertex path.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createKinematics} from './kinematics.mjs';
import {Matrix4,Vector3} from './vendor/three.module.min.js';
const D=JSON.parse(fs.readFileSync(new URL('../output/model_data.json',import.meta.url)));
const {solve,transformPart,limitDep}=createKinematics(D.parameters);
let tested=0,maxError=0;
for(const theta of [-68,-40,0,18,48])for(const release of [-.2,0,.3]){
  const s=solve(theta);
  for(const m of D.parts){
    const f=p=>transformPart(p,m,s,theta,release),o=f([0,0,0]);
    const [x,y,z]=[[1,0,0],[0,1,0],[0,0,1]].map(f);
    const matrix=new Matrix4().set(
      x[0]-o[0],y[0]-o[0],z[0]-o[0],o[0],
      x[1]-o[1],y[1]-o[1],z[1]-o[1],o[1],
      x[2]-o[2],y[2]-o[2],z[2]-o[2],o[2],0,0,0,1);
    for(const i of [0,Math.floor(m.vertices.length/2),m.vertices.length-1]){
      const p=m.vertices[i],gpu=new Vector3(...p).applyMatrix4(matrix).toArray(),expected=f(p);
      const error=Math.max(...gpu.map((n,i)=>Math.abs(n-expected[i])));
      maxError=Math.max(maxError,error);assert(error<1e-8,`${m.name} ${theta}/${release}`);tested++;
    }
  }
}
const [a,b]=D.parameters.limit_switches;
assert(limitDep(a,-68)>=3 && limitDep(b,-68)<3);
assert(limitDep(b,48)>=3 && limitDep(a,48)<3);
assert(limitDep(a,18)<3 && limitDep(b,18)<3);
const result={passed:true,vertex_pose_checks:tested,max_matrix_error_mm:maxError,endpoint_states_pass:true};
fs.writeFileSync(new URL('../output/viewer_motion_verification.json',import.meta.url),JSON.stringify(result,null,2)+'\n');
console.log(result);
