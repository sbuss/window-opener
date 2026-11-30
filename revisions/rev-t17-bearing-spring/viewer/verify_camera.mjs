import assert from 'node:assert/strict';
import fs from 'node:fs';
import {createFraming} from './camera-framing.mjs';

// An asymmetric model reproduces the breathing caused by fitting its rotated AABB.
const points=Array.from({length:8},(_,i)=>[i&1?190:-25,i&2?80:-10,i&4?50:-20]);
const framing=createFraming();
framing.fit(points,1.05,.52,1000,700);
const initial=framing.project(1.05,.52,1000,700,1);
let poses=0;
for(let y=-3;y<=3;y+=.2)for(const x of [-1,0,.52,1]){
  const p=framing.project(y,x,1000,700,1);
  assert.equal(p.halfHeight,initial.halfHeight);
  assert.equal(p.halfWidth,initial.halfWidth);
  // The fixed world target always projects to the viewport center during orbit.
  const target=framing.target();
  const u=Math.cos(y)*target[0]+Math.sin(y)*target[2];
  const d=-Math.sin(y)*target[0]+Math.cos(y)*target[2];
  assert(Math.abs(u-p.center[0])<1e-9);
  assert(Math.abs(Math.cos(x)*target[1]-Math.sin(x)*d-p.center[1])<1e-9);
  poses++;
}
assert.equal(framing.project(0,0,1000,700,2).halfHeight,initial.halfHeight/2);
assert.equal(framing.project(0,0,700,1000,1).halfHeight,initial.halfHeight);
framing.fit([[0,0,0],[10,10,10]],0,0,1000,700);
assert(framing.project(0,0,1000,700,1).halfHeight<initial.halfHeight);
const result={passed:true,orbit_poses:poses,constant_zoom_during_orbit:true,
  fixed_world_orbit_target:true,scroll_zoom:true,resize_preserves_vertical_scale:true,
  explicit_preset_can_refit:true};
fs.writeFileSync(new URL('../output/camera_verification.json',import.meta.url),JSON.stringify(result,null,2)+'\n');
console.log(result);
