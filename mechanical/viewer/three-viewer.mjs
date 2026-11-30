import * as THREE from './vendor/three.module.min.js';
import {createKinematics} from './kinematics.mjs';
import {createFraming} from './camera-framing.mjs';
import {enclosureVisibility} from './visibility.mjs';

const el = id => document.getElementById(id), cv = el('view');
const script = document.querySelector('script[data-scene]');
const status = el('renderer-status');
let renderer;
try {
  renderer = new THREE.WebGLRenderer({canvas:cv, antialias:true, alpha:false});
} catch (error) {
  status.textContent = 'WebGL2 is unavailable. Enable hardware graphics acceleration and reload.';
  el('diagnostics').open = true;
  throw error;
}
renderer.setClearColor(0xf5f4ee);
renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
const [D, buffer] = await Promise.all([
  fetch(script.dataset.scene).then(r => {if(!r.ok)throw Error('Scene load failed');return r.json();}),
  fetch(script.dataset.buffer).then(r => {if(!r.ok)throw Error('Mesh load failed');return r.arrayBuffer();}),
]);
const P=D.parameters, M=D.parts;
let geometryBuilds=0;
const {solve,body,limitDep,transformPart}=createKinematics(P);
const scene=new THREE.Scene(), root=new THREE.Group();
root.matrixAutoUpdate=false;
scene.add(root);
const camera=new THREE.OrthographicCamera(-1,1,1,-1,.1,10000);
camera.position.z=2000;
// Flat normals are computed by the GPU; indexed positions stay resident.
const materialFor=m=>new THREE.MeshLambertMaterial({
  color:new THREE.Color(...(D.displayColors?.[m.name]||m.color)), side:THREE.DoubleSide, flatShading:true,
  transparent:(m.group==='structure'?.24:m.opacity)<1,
  opacity:m.group==='structure'?.24:m.opacity,
  depthWrite:(m.group==='structure'?.24:m.opacity)>=1,
});
scene.add(new THREE.AmbientLight(0xffffff,1.45));
const light=new THREE.DirectionalLight(0xffffff,2.0);
light.position.set(-.3,.55,.78);scene.add(light);
const meshes=M.map(m=>{
  const g=new THREE.BufferGeometry();
  geometryBuilds++;
  g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(buffer,m.positionOffset,m.vertexCount*3),3));
  const Index=m.indexType==='uint16'?Uint16Array:Uint32Array;
  g.setIndex(new THREE.BufferAttribute(new Index(buffer,m.indexOffset,m.indexCount),1));
  g.computeBoundingBox();g.computeBoundingSphere();
  const mesh=new THREE.Mesh(g,materialFor(m));
  mesh.name=m.name;mesh.userData.part=m;mesh.matrixAutoUpdate=false;
  // CAD winding is retained and rendered double-sided, as in the old viewer.
  root.add(mesh);return mesh;
});
const rodGeometry=new THREE.CylinderGeometry(1,1,1,24);
geometryBuilds++;
const rods=[0,1].map(()=>{
  const mesh=new THREE.Mesh(rodGeometry,new THREE.MeshLambertMaterial({color:0x66756e}));
  root.add(mesh);return mesh;
});
let ay=1.05,ax=.52,zoom=1,panX=0,panY=0,drag=null,pending=false;
let playing=false,last=0,direction=1,poseKey='',frames=0,poseUpdates=0;
let animatedTheta=18;
let width=0,height=0,benchmarking=false;
const framing=createFraming();
let fitNeeded=true,pixelsPerUnit=1;
const v0=new THREE.Vector3(),v1=new THREE.Vector3(),axis=new THREE.Vector3(0,1,0);
const samples=[];
function visible(m){
  const enclosure=enclosureVisibility(m.name,{walls:el('cover').checked,lid:el('lid').checked,structure:el('plates').checked});
  if(enclosure!==null)return enclosure;
  if(!el('plates').checked&&['ASA_Main_tray','ASA_Main_tray_cutaway','ASA_Roof_bridge','ASA_Roof_cutaway','ASA_Front_jaw','ASA_Rear_hanger'].includes(m.name))return false;
  if(m.name==='ASA_Main_tray'&&!el('cover').checked)return false;
  if(m.name==='ASA_Main_tray_cutaway'&&el('cover').checked)return false;
  if(m.name==='ASA_Roof_bridge'&&!el('cover').checked)return false;
  if(m.name==='ASA_Roof_cutaway'&&el('cover').checked)return false;
  if(!el('cover').checked&&(m.name.startsWith('S_printed_')||m.name.startsWith('S_lid_')||m.name.startsWith('T_lid_')))return false;
  if(['axes','glazing','rejected'].includes(m.group))return false;
  if(['structure','pivot','output','arm','limits','limit_actuator','wiring','limit_flex'].includes(m.group))return el('structure').checked;
  if(m.group==='roof')return el('roof').checked;
  if(m.group==='follower')return el('drive').checked;
  if(m.group==='adapter')return el('adapter').checked;
  return true;
}
function corners(bounds){return Array.from({length:8},(_,i)=>[0,1,2].map(k=>bounds[(i>>k)&1][k]));}
// Four evaluations recover an affine part transform, including spring stretch.
// Camera movement never traverses vertices or rebuilds/reuploads geometry.
function partMatrix(mesh,s,theta,release){
  const m=mesh.userData.part, f=p=>transformPart(p,m,s,theta,release);
  const o=f([0,0,0]),x=f([1,0,0]),y=f([0,1,0]),z=f([0,0,1]);
  mesh.matrix.set(x[0]-o[0],y[0]-o[0],z[0]-o[0],o[0],
    x[1]-o[1],y[1]-o[1],z[1]-o[1],o[1],
    x[2]-o[2],y[2]-o[2],z[2]-o[2],o[2],0,0,0,1);
  mesh.matrixWorldNeedsUpdate=true;
}
function rod(mesh,a,b,r){
  v0.fromArray(a);v1.fromArray(b).sub(v0);
  mesh.position.copy(v0).addScaledVector(v1,.5);
  mesh.scale.set(r,v1.length(),r);
  mesh.quaternion.setFromUnitVectors(axis,v1.normalize());
}
function updatePose(theta,release){
  const key=`${theta}/${release}`;
  if(key===poseKey)return;
  poseKey=key;poseUpdates++;
  const s=solve(theta);
  for(const mesh of meshes)partMatrix(mesh,s,theta,release);
  rod(rods[0],[-20,s.B[1],s.B[2]],[20,s.B[1],s.B[2]],5);
  rod(rods[1],body([0,0,P.pulley_width/2],s),s.B,6.35);
  el('angle').textContent=theta.toFixed(1)+'°';
  el('releasevalue').textContent=release+'°';
  el('readout').textContent=`Housing ${(s.phi*180/Math.PI).toFixed(2)}° · A–B ${s.len.toFixed(1)} mm`;
  el('limitstate').textContent=P.limit_switches.map(c=>c.id.replace('LIMIT_','End ')+': '+(limitDep(c,theta)>=3?'TRIPPED':'released')).join(' · ');
}
function draw(){
  pending=false;
  const start=performance.now(),W=cv.clientWidth,H=cv.clientHeight;
  if(!W||!H)return;
  if(width!==W||height!==H){width=W;height=H;renderer.setSize(W,H,false);}
  updatePose(+el('crank').value,+el('release').value);
  const selected=el('part').value;
  for(const mesh of meshes){
    const m=mesh.userData.part;mesh.visible=visible(m);
    mesh.material.color.setRGB(...(selected===m.name?[.84,.55,.25]:(D.displayColors?.[m.name]||m.color)));
  }
  rods.forEach(m=>m.visible=el('structure').checked);
  if(fitNeeded){
    const points=el('detailmode').checked
      ?corners([[-58,-142,-215],[58,20,35]])
      :M.filter(visible).flatMap(m=>corners(m.bounds));
    framing.fit(points,ay,ax,W,H);fitNeeded=false;
  }
  const {center,scale,halfWidth,halfHeight}=framing.project(ay,ax,W,H,zoom);
  pixelsPerUnit=scale;
  root.matrix.set(Math.cos(ay),0,Math.sin(ay),-center[0]+panX,
    Math.sin(ax)*Math.sin(ay),Math.cos(ax),-Math.sin(ax)*Math.cos(ay),-center[1]+panY,
    -Math.cos(ax)*Math.sin(ay),Math.sin(ax),Math.cos(ax)*Math.cos(ay),-center[2],
    0,0,0,1);
  root.matrixWorldNeedsUpdate=true;
  camera.left=-halfWidth;camera.right=halfWidth;
  camera.top=halfHeight;camera.bottom=-halfHeight;camera.updateProjectionMatrix();
  renderer.render(scene,camera);
  el('model-stage').dataset.ready='true';
  document.querySelectorAll('aside input,aside button,aside select').forEach(e=>e.disabled=false);
  frames++;samples.push(performance.now()-start);if(samples.length>120)samples.shift();
  status.textContent=`Three.js · ${renderer.info.render.triangles.toLocaleString()} visible triangles · ${renderer.info.render.calls} draws · ${(samples.reduce((a,b)=>a+b,0)/samples.length).toFixed(1)} ms CPU/frame`;
  status.dataset.frames=frames;status.dataset.poseUpdates=poseUpdates;
  status.dataset.meshes=meshes.length;
  status.dataset.cameraHalfHeight=halfHeight;
  status.dataset.cameraTarget=JSON.stringify(framing.target());
}
function request(){if(!pending&&!benchmarking){pending=true;requestAnimationFrame(draw);}}
for(const id of ['structure','roof','drive','adapter','rejected','crank','release','plates','cover','lid','detailmode']){
  const element=el(id);if(element)element.oninput=()=>{if(id==='detailmode')fitNeeded=true;if((id==='cover'||id==='lid')&&element.checked)el('plates').checked=true;request();};
}
el('part').append(new Option('None',''));
M.filter(m=>m.group!=='rejected').forEach(m=>el('part').append(new Option(m.name.replaceAll('_',' '),m.name)));
el('part').onchange=()=>{el('note').textContent=M.find(m=>m.name===el('part').value)?.note||'Measured model; physical stopping margins require installation checks.';request();};
function preset(y,x,detail){ay=y;ax=x;zoom=1;panX=panY=0;el('detailmode').checked=detail;fitNeeded=true;request();}
el('detail').onclick=()=>preset(1.05,.52,true);
el('iso').onclick=()=>preset(1.05,.52,false);
el('side').onclick=()=>preset(Math.PI/2,0,el('detailmode').checked);
el('end').onclick=()=>preset(0,0,el('detailmode').checked);
el('endA').onclick=()=>{el('crank').value=-68;request();};
el('endB').onclick=()=>{el('crank').value=48;request();};
function stop(){playing=false;el('play').textContent='Animate';}
el('play').onclick=()=>{if(playing){stop();return;}animatedTheta=+el('crank').value;playing=true;el('play').textContent='Pause';last=performance.now();requestAnimationFrame(tick);};
function tick(now){
  if(!playing)return;
  // Clamp long delays after backgrounding so the mechanism doesn't jump.
  let value=animatedTheta+direction*Math.min(now-last,100)*.014;last=now;
  if(value>=48){value=48;direction=-1;}else if(value<=-68){value=-68;direction=1;}
  animatedTheta=value;el('crank').value=value;request();requestAnimationFrame(tick);
}
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,e.shiftKey||e.button===2];cv.setPointerCapture(e.pointerId);};
cv.onpointermove=e=>{
  if(!drag)return;
  if(drag[2]){panX+=(e.clientX-drag[0])/pixelsPerUnit;panY-=(e.clientY-drag[1])/pixelsPerUnit;}
  else {ay+=(e.clientX-drag[0])*.008;ax+=(e.clientY-drag[1])*.008;}
  drag=[e.clientX,e.clientY,drag[2]];request();
};
cv.onpointerup=cv.onpointercancel=()=>drag=null;
cv.oncontextmenu=e=>e.preventDefault();
cv.onwheel=e=>{e.preventDefault();zoom=Math.max(.35,Math.min(4,zoom*Math.exp(-e.deltaY*.001)));request();};
new ResizeObserver(request).observe(cv);
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();stop();el('model-stage').dataset.ready='false';el('model-message').textContent='Graphics interrupted. Model image shown; reload to restore 3D.';status.textContent='Graphics context lost; reload the preview to restore it.';el('diagnostics').open=true;});
el('benchmarkRun').onclick=()=>{
  stop();benchmarking=true;
  const times=[],intervals=[],saved=ay,oldPose=poseUpdates,oldGeometry=geometryBuilds;let previous=0;
  el('benchmarkResult').textContent='Measuring 60 orbit frames…';
  function measure(now){
    if(previous)intervals.push(now-previous);previous=now;
    ay+=.025;const start=performance.now();draw();times.push(performance.now()-start);
    if(times.length<60)requestAnimationFrame(measure);
    else {
      ay=saved;benchmarking=false;request();
      el('benchmarkResult').textContent=JSON.stringify({renderer:'Three.js r180',frames:times.length,
        mean_ms:times.reduce((a,b)=>a+b,0)/times.length,max_ms:Math.max(...times),
        mean_frame_interval_ms:intervals.reduce((a,b)=>a+b,0)/intervals.length,
        pose_updates_during_orbit:poseUpdates-oldPose,geometry_rebuilt_during_orbit:geometryBuilds-oldGeometry,
        parts:meshes.length,geometry_triangles:M.reduce((n,m)=>n+m.indexCount/3,0)},null,2);
    }
  }
  requestAnimationFrame(measure);
};
request();
