// Run actual viewer logic with a recording GPU/DOM harness;not a browser render test.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import crypto from 'node:crypto';
import zlib from 'node:zlib';
import {createKinematics} from '../kinematics.mjs';
const base=new URL('../../output/mobile_private/',import.meta.url);
const S=JSON.parse(fs.readFileSync(new URL('scene.json',base)));
const D=JSON.parse(fs.readFileSync(new URL('../../output/model_data.json',import.meta.url)));
S.parameters.pulley_width=D.parameters.pulley_width;
const compressed=fs.readFileSync(new URL('scene.bin.gz',base));
const bytes=zlib.gunzipSync(compressed);
let triangles=0;
for(const m of S.parts){
 assert(m.vertexCount<65536&&m.positionOffset%2===0&&m.indexOffset%2===0);
 const i=new Uint16Array(bytes.buffer,bytes.byteOffset+m.indexOffset,m.indexCount);
 assert(i.every(n=>n<m.vertexCount),m.name+' invalid index');triangles+=i.length/3;
}
const elements=new Map();
function element(id){
 if(!elements.has(id))elements.set(id,{id,checked:false,disabled:true,value:18,textContent:'',dataset:{},listeners:{},addEventListener(e,f){this.listeners[e]=f;}});
 return elements.get(id);
}
element('cutaway').checked=true;
const root=element('transom-t161-mobile');root.querySelector=q=>element(q.slice(1));root.querySelectorAll=q=>q==='[data-view]'?presets:[...elements.values(),...presets];
const canvas=element('model');Object.assign(canvas,{clientWidth:390,clientHeight:420,setPointerCapture(){}});
const calls=[];let shaderCount=0;
const gl={ARRAY_BUFFER:34962,ELEMENT_ARRAY_BUFFER:34963,STATIC_DRAW:35044,FLOAT:5126,UNSIGNED_SHORT:5123,TRIANGLES:4,VERTEX_SHADER:35633,FRAGMENT_SHADER:35632,COMPILE_STATUS:35713,LINK_STATUS:35714,DEPTH_TEST:2929,LEQUAL:515,COLOR_BUFFER_BIT:16384,DEPTH_BUFFER_BIT:256,
 createBuffer:()=>({}),bindBuffer(){},bufferData(){},createShader:t=>({type:t}),shaderSource(s,src){s.source=src;},
 compileShader(s){const stack=[];for(const c of s.source){if('([{'.includes(c))stack.push(c);if(')]}'.includes(c))assert.equal(stack.pop(),{')':'(',']':'[','}':'{'}[c]);}assert.equal(stack.length,0,'unbalanced shader');shaderCount++;},getShaderParameter:()=>true,getShaderInfoLog:()=>'',
 createProgram:()=>({}),attachShader(){},linkProgram(){},getProgramParameter:()=>true,getProgramInfoLog:()=>'',getExtension:()=>({}),getUniformLocation:(p,n)=>n,getAttribLocation:()=>0,enableVertexAttribArray(){},clearColor(){},enable(){},depthFunc(){},viewport(){},clear(){},useProgram(){},
 uniform3fv(n,v){assert([...v].every(Number.isFinite),n);},uniform2f(n,...v){assert(v.every(Number.isFinite),n);},
 uniformMatrix4fv(n,t,v){assert([...v].every(Number.isFinite),n);},bindBuffer(){},vertexAttribPointer(){},drawElements(...x){calls.push(x);}};
canvas.getContext=()=>gl;
const presets=['device','front','rear','limits','place'].map(v=>({dataset:{view:v},disabled:true}));
const queue=[];
const sandbox={SCENE:S,COMPRESSED:compressed.toString('base64'),createKinematics,console,window:{},document:{getElementById:element,querySelectorAll:q=>q==='[data-view]'?presets:[...elements.values(),...presets]},Uint8Array,Uint16Array,Float32Array,Blob,Response,DecompressionStream,atob,devicePixelRatio:3,requestAnimationFrame:f=>queue.push(f),ResizeObserver:class{constructor(f){this.callback=f;}observe(){}},Math,Error,Set,Map};
vm.createContext(sandbox);vm.runInContext(fs.readFileSync(new URL('preview.js',import.meta.url),'utf8'),sandbox);
await sandbox.window.__cadReady;
function flush(){while(queue.length)queue.shift()();}
flush();assert.equal(canvas.dataset.ready,'true',element('status').textContent);assert.equal(shaderCount,2);assert(calls.length>0);
const V=sandbox.window.__cadPreview;
const lookup=n=>V.parts.find(m=>m.name===n);
assert(!V.visible(lookup('ASA_Roof_bridge')));assert(V.visible(lookup('ASA_Main_tray_cutaway')));
element('lid').checked=true;element('lid').onchange();flush();assert(V.visible(lookup('ASA_Roof_bridge')));
element('cutaway').checked=false;element('cutaway').onchange();flush();assert(V.visible(lookup('ASA_Main_tray')));assert(!V.visible(lookup('ASA_Main_tray_cutaway')));
element('lid').checked=false;element('cutaway').checked=true;
for(let i=0;i<120;i++){
 const B=V.cameraBasis(i*.07,-1.4+(i%29)*.1);
 for(let j=0;j<3;j++)for(let k=0;k<3;k++)assert(Math.abs(B[j].reduce((n,x,a)=>n+x*B[k][a],0)-(j===k?1:0))<1e-12);
}
// A reset must fit the entire drive at every orbit angle, without auto-zoom.
V.preset('device');flush();const overview=V.camera;
const fitK=createKinematics(S.parameters),fitSolve=fitK.solve(+element('travel').value);
const fullPoints=V.parts.filter(m=>V.visible(m)).flatMap(m=>{const b=m.bounds;return Array.from({length:8},(_,i)=>fitK.transformPart([0,1,2].map(k=>b[(i>>k)&1][k]),m,fitSolve,+element('travel').value,0));});
for(let a=0;a<24;a++)for(const pitch of [-1.4,0,.56,1.4]){
 const B=V.cameraBasis(a*Math.PI/12,pitch),hh=overview.viewHeight/2,hw=hh*canvas.clientWidth/canvas.clientHeight;
 for(const p of fullPoints){const mPoint=p;const q=mPoint.map((v,i)=>v-overview.target[i]);
  assert(Math.abs(q.reduce((sum,v,i)=>sum+v*B[0][i],0))<=hw,'overview clips hardware during orbit');
  assert(Math.abs(q.reduce((sum,v,i)=>sum+v*B[1][i],0))<=hh,'overview clips hardware during orbit');
 }
}
V.preset('front');flush();const before=V.camera;
canvas.listeners.pointerdown({pointerId:1,clientX:100,clientY:200});canvas.listeners.pointermove({pointerId:1,clientX:170,clientY:240});canvas.listeners.pointerup({pointerId:1});flush();
assert.equal(V.camera.zoom,before.zoom);assert.equal(V.camera.viewHeight,before.viewHeight);assert.deepEqual(V.camera.target,before.target);assert.notEqual(V.camera.yaw,before.yaw);
canvas.listeners.wheel({preventDefault(){},deltaY:-100});flush();assert(V.camera.zoom>before.zoom);
const zoom=V.camera.zoom;
canvas.listeners.pointerdown({pointerId:1,clientX:100,clientY:200});canvas.listeners.pointerdown({pointerId:2,clientX:200,clientY:200});canvas.listeners.pointermove({pointerId:2,clientX:300,clientY:200});flush();assert(V.camera.zoom>zoom*1.9);
canvas.listeners.pointerup({pointerId:1});canvas.listeners.pointerup({pointerId:2});
let poseSamples=0,maxError=0;const exact=createKinematics(S.parameters);
for(const theta of [-68,-40,0,18,48]){
 element('travel').value=theta;element('travel').oninput();flush();const sol=exact.solve(theta);
 for(const m of V.parts){
  const old=D.parts.find(q=>q.name===m.name),p=old.vertices[Math.floor(old.vertices.length/2)],expected=exact.transformPart(p,old,sol,theta,0),a=m.matrix;
  const result=[0,1,2].map(j=>a[j]*p[0]+a[4+j]*p[1]+a[8+j]*p[2]+a[12+j]);
  const err=Math.max(...result.map((x,j)=>Math.abs(x-expected[j])));maxError=Math.max(maxError,err);assert(err<.0001,m.name);poseSamples++;
 }
}
for(const preset of ['device','front','rear','limits','place']){V.preset(preset);flush();assert(V.camera.target.every(Number.isFinite));}
const camera=V.camera;canvas.clientWidth=844;canvas.clientHeight=390;element('cutaway').onchange();flush();assert.equal(V.camera.viewHeight,camera.viewHeight);assert.deepEqual(V.camera.target,camera.target);
const html=fs.readFileSync(new URL('interactive_cad_mobile.html',base),'utf8');assert(!/<script[^>]+src=/.test(html));
const audit=JSON.parse(fs.readFileSync(new URL('mesh_audit.json',base)));
for(const [file,sha]of Object.entries(audit.protected_files_unchanged))assert.equal(crypto.createHash('sha256').update(fs.readFileSync(new URL('../../'+file,import.meta.url))).digest('hex'),sha);
const report={passed:true,logic_harness:true,actual_browser_or_GPU_test:false,shader_structure_checks:shaderCount,camera_basis_samples:120,pose_samples:poseSamples,max_float32_pose_error_mm:maxError,draw_frames:V.frameCount,triangles,touch_orbit_and_pinch_pass:true,orbit_preserves_scale_and_target:true,resize_preserves_vertical_scale:true,html_bytes:Buffer.byteLength(html),independent_lid_and_cutaway:true,manufacturing_files_unchanged:true};
fs.writeFileSync(new URL('interaction_verification.json',base),JSON.stringify(report,null,2)+'\n');console.log(report);
