/* Self-contained WebGL display viewer. Native CAD/print geometry is untouched. */
const root=document.getElementById('transom-t161-mobile');
const el=id=>root.querySelector('#'+id);
const canvas=el('model'),status=el('status');
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const sub=(a,b)=>a.map((v,i)=>v-b[i]);
const corners=b=>Array.from({length:8},(_,j)=>[0,1,2].map(k=>b[(j>>k)&1][k]));
function cameraBasis(yaw,pitch){
 return [[Math.cos(yaw),0,Math.sin(yaw)],
 [Math.sin(pitch)*Math.sin(yaw),Math.cos(pitch),-Math.sin(pitch)*Math.cos(yaw)],
 [-Math.cos(pitch)*Math.sin(yaw),Math.sin(pitch),Math.cos(pitch)*Math.cos(yaw)]];
}
function affine(m,s,t){
 const f=p=>K.transformPart(p,m,s,t,0),o=f([0,0,0]);
 const axes=[[1,0,0],[0,1,0],[0,0,1]].map(p=>sub(f(p),o));
 return new Float32Array([...axes[0],0,...axes[1],0,...axes[2],0,...o,1]);
}
let K,gl,program,uniforms,parts=[],rods=[],poseKey=null,currentSolve;
let yaw=1.05,pitch=.56,zoom=1,panX=0,panY=0,target=[0,0,0],viewHeight=280;
let pending=false,ready=false,frameCount=0;
const contextGroups=new Set(['structure','pivot','output','arm','limits','limit_actuator','wiring','limit_flex','roof']);
function visible(m){
 if(contextGroups.has(m.group))return el('context').checked;
 const cut=el('cutaway').checked;
 if(m.name==='ASA_Roof_bridge')return el('lid').checked;
 if(m.name==='ASA_Roof_cutaway')return false;
 if(m.name==='ASA_Main_tray')return !cut;
 if(m.name==='ASA_Main_tray_cutaway')return cut;
 return true;
}
function request(){if(ready&&!pending){pending=true;requestAnimationFrame(draw);}}
function makeBuffer(positions,indices,type){
 const vbo=gl.createBuffer(),ibo=gl.createBuffer();
 gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bufferData(gl.ARRAY_BUFFER,positions,gl.STATIC_DRAW);
 gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ibo);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,indices,gl.STATIC_DRAW);
 return{vbo,ibo,type,count:indices.length};
}
function makeRod(){
 const v=[],i=[],N=24;
 for(let z=0;z<=1;z++)for(let j=0;j<N;j++)v.push(Math.cos(j*2*Math.PI/N),Math.sin(j*2*Math.PI/N),z);
 for(let j=0;j<N;j++){const k=(j+1)%N;i.push(j,k,N+k,j,N+k,N+j);}
 for(let j=1;j<N-1;j++)i.push(0,j+1,j,N,N+j,N+j+1);
 return{...makeBuffer(new Float32Array(v),new Uint16Array(i),gl.FLOAT),minimum:[0,0,0],step:[1,1,1],color:[.64,.66,.66]};
}
function rodMatrix(a,b,r){
 const z=sub(b,a),len=Math.hypot(...z),unit=z.map(v=>v/len);
 let u=cross(unit,Math.abs(unit[0])<.8?[1,0,0]:[0,1,0]);const ul=Math.hypot(...u);u=u.map(v=>v/ul);
 const v=cross(unit,u);
 return new Float32Array([...u.map(x=>x*r),0,...v.map(x=>x*r),0,...z,0,...a,1]);
}
function pose(){
 const theta=+el('travel').value;if(theta===poseKey)return;
 poseKey=theta;const s=K.solve(theta);currentSolve=s;
 for(const m of parts)m.matrix=affine(m,s,theta);
 rods[0].matrix=rodMatrix([-20,s.B[1],s.B[2]],[20,s.B[1],s.B[2]],5);
 rods[1].matrix=rodMatrix(K.body([0,0,SCENE.parameters.pulley_width/2],s),s.B,6.35);
 el('angle').textContent=theta.toFixed(0)+'°';
}
function fit(points){
 const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
 for(const p of points)for(let i=0;i<3;i++){lo[i]=Math.min(lo[i],p[i]);hi[i]=Math.max(hi[i],p[i]);}
 target=lo.map((v,i)=>(v+hi[i])/2);const [u,v]=cameraBasis(yaw,pitch);let width=0,height=0;
 for(const p of points){const q=sub(p,target);width=Math.max(width,Math.abs(dot(q,u))*2);height=Math.max(height,Math.abs(dot(q,v))*2);}
 const W=canvas.clientWidth||360,H=canvas.clientHeight||420;
 viewHeight=Math.max(height*1.2,width*H/W*1.2,1);zoom=1;panX=0;panY=0;
}
function preset(kind){
 selectedView=kind;for(const b of root.querySelectorAll('[data-view]'))b.setAttribute?.('aria-pressed',String(b.dataset.view===kind));
 pose();let bounds,points;
 if(kind==='limits'){
  el('context').checked=true;yaw=.6;pitch=.4;
  const P=SCENE.parameters;bounds=[[-65,P.cross_shaft_y-80,P.cross_shaft_z-85],[65,P.cross_shaft_y+60,P.cross_shaft_z+85]];
  points=corners(bounds);
 }else if(kind==='place'){
  el('context').checked=true;yaw=1.05;pitch=.56;
  points=parts.filter(visible).flatMap(m=>corners(m.bounds).map(p=>K.transformPart(p,m,currentSolve,+el('travel').value,0)));
 }else{
  el('context').checked=false;
  if(kind==='front'){yaw=-.85;pitch=.48;bounds=[[-42,-82,-58],[42,22,-10]];}
  else if(kind==='rear'){yaw=.85;pitch=.35;bounds=[[-44,-80,-200],[44,22,-130]];}
  else{yaw=1.05;pitch=.56;bounds=[[-58,-142,-215],[58,25,35]];}
  points=corners(bounds).map(p=>K.body(p,currentSolve));
 }
 fit(points);request();
}
function draw(){
 pending=false;const W=canvas.clientWidth,H=canvas.clientHeight;if(!W||!H)return;
 const dpr=Math.min(devicePixelRatio||1,1.5),w=Math.round(W*dpr),h=Math.round(H*dpr);
 if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}
 gl.viewport(0,0,w,h);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.useProgram(program);pose();
 const [u,v,d]=cameraBasis(yaw,pitch),halfH=viewHeight/2/zoom;
 gl.uniform3fv(uniforms.u,u);gl.uniform3fv(uniforms.v,v);gl.uniform3fv(uniforms.d,d);
 gl.uniform3fv(uniforms.target,target);gl.uniform2f(uniforms.pan,panX,panY);
 gl.uniform2f(uniforms.halfSize,halfH*W/H,halfH);
 for(const m of [...parts.filter(visible),...(el('context').checked?rods:[])]){
  gl.bindBuffer(gl.ARRAY_BUFFER,m.vbo);gl.vertexAttribPointer(uniforms.position,3,m.type,false,0,0);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.ibo);gl.uniform3fv(uniforms.minimum,m.minimum);gl.uniform3fv(uniforms.step,m.step);
  gl.uniform3fv(uniforms.color,m.themeColor||m.color);gl.uniformMatrix4fv(uniforms.world,false,m.matrix);
  gl.drawElements(gl.TRIANGLES,m.count,gl.UNSIGNED_SHORT,0);
 }
 frameCount++;canvas.dataset.ready='true';
}
let selectedView='device';
const pointers=new Map();let lastOne=null,lastPair=null;
const pair=()=>{const [a,b]=[...pointers.values()];return{distance:Math.hypot(a.x-b.x,a.y-b.y),x:(a.x+b.x)/2,y:(a.y+b.y)/2};};
canvas.addEventListener('pointerdown',e=>{
 if(!ready)return;canvas.setPointerCapture(e.pointerId);pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
 if(pointers.size===1)lastOne={x:e.clientX,y:e.clientY};else if(pointers.size===2)lastPair=pair();
});
canvas.addEventListener('pointermove',e=>{
 if(!pointers.has(e.pointerId))return;const now={x:e.clientX,y:e.clientY};pointers.set(e.pointerId,now);
 if(pointers.size===1&&lastOne){
  yaw+=(now.x-lastOne.x)*.008;pitch=Math.max(-1.5,Math.min(1.5,pitch+(now.y-lastOne.y)*.008));lastOne=now;
 }else if(pointers.size===2){
  const cur=pair();if(lastPair){zoom=Math.max(.2,Math.min(15,zoom*cur.distance/Math.max(1,lastPair.distance)));
   const units=viewHeight/zoom/Math.max(1,canvas.clientHeight);panX+=(cur.x-lastPair.x)*units;panY-=(cur.y-lastPair.y)*units;}
  lastPair=cur;
 }
 request();
});
function pointerEnd(e){pointers.delete(e.pointerId);lastPair=null;lastOne=pointers.size===1?[...pointers.values()][0]:null;remember();}
for(const event of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(event,pointerEnd);
canvas.addEventListener('wheel',e=>{e.preventDefault();zoom=Math.max(.2,Math.min(15,zoom*Math.exp(-e.deltaY*.001)));request();},{passive:false});
canvas.addEventListener('dblclick',()=>{preset('device');remember();});
for(const button of root.querySelectorAll('[data-view]'))button.onclick=()=>{preset(button.dataset.view);remember();};
el('plus').onclick=()=>{zoom=Math.min(15,zoom*1.25);request();remember();};
el('minus').onclick=()=>{zoom=Math.max(.2,zoom/1.25);request();remember();};
el('cutaway').onchange=()=>{request();remember();};el('lid').onchange=()=>{request();remember();};el('context').onchange=()=>{request();remember();};el('travel').oninput=()=>{request();remember();};
new ResizeObserver(request).observe(canvas);

function remember(){
 if(!ready||!window.openai?.setWidgetState)return;
 window.openai.setWidgetState({modelContent:{revision:'T16.1',view:selectedView,cutaway:el('cutaway').checked,lid:el('lid').checked,surroundings:el('context').checked,angle:+el('travel').value},privateContent:{camera:{yaw,pitch,zoom,panX,panY,target:target.slice(),viewHeight}}}).catch(()=>{});
}
function restore(state){
 if(!ready||state?.modelContent?.revision!=='T16.1')return;
 const m=state.modelContent,c=state.privateContent?.camera;
 el('cutaway').checked=m.cutaway!==false;el('lid').checked=!!m.lid;el('context').checked=!!m.surroundings;
 if(Number.isFinite(m.angle))el('travel').value=Math.max(-68,Math.min(48,m.angle));
 if(c&&[c.yaw,c.pitch,c.zoom,c.panX,c.panY,c.viewHeight,...(c.target||[])].every(Number.isFinite)&&c.target?.length===3){
  yaw=c.yaw;pitch=Math.max(-1.5,Math.min(1.5,c.pitch));zoom=Math.max(.2,Math.min(15,c.zoom));panX=c.panX;panY=c.panY;target=c.target.slice();viewHeight=Math.max(1,c.viewHeight);
 }
 request();
}
function applyTheme(){
 if(!ready||!document.createElement||typeof getComputedStyle!=='function')return;
 const probe=document.createElement('span');probe.hidden=true;root.appendChild(probe);
 const pixel=document.createElement('canvas');pixel.width=pixel.height=1;const ctx=pixel.getContext('2d');
 const rgb=token=>{probe.style.color='var('+token+')';ctx.clearRect(0,0,1,1);ctx.fillStyle=getComputedStyle(probe).color;ctx.fillRect(0,0,1,1);return [...ctx.getImageData(0,0,1,1).data].slice(0,3).map(x=>x/255);};
 const fg=rgb('--foreground'),bg=rgb('--background'),blue=rgb('--blue'),orange=rgb('--orange');probe.remove();
 const blend=(a,b,t)=>a.map((x,i)=>x*t+b[i]*(1-t));
 for(const m of parts){
  m.themeColor=m.name.startsWith('ASA_Main')||m.name.startsWith('ASA_Roof')||m.name.startsWith('LIMIT_collar')?blend(blue,bg,.82):m.name.startsWith('Existing_')||m.name==='Operator_tube'?blend(orange,bg,.58):m.name==='Stealth_tire'||m.name==='PM37_motor_envelope'?blend(fg,bg,.82):blend(fg,bg,.34);
 }
 for(const m of rods)m.themeColor=blend(fg,bg,.34);request();
}
window.addEventListener?.('openai:set_globals',e=>{applyTheme();restore(e.detail?.globals?.widgetState);});
if(typeof MutationObserver!=='undefined')new MutationObserver(applyTheme).observe(document.documentElement,{attributes:true,attributeFilter:['class','style','data-theme']});
if(typeof matchMedia==='function')matchMedia('(prefers-color-scheme: dark)').addEventListener?.('change',applyTheme);

async function main(){
 const raw=Uint8Array.from(atob(COMPRESSED),c=>c.charCodeAt(0));
 const bytes=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
 gl=canvas.getContext('webgl',{alpha:true,antialias:true,powerPreference:'low-power'});if(!gl)throw Error('WebGL is unavailable in this browser.');
 const derivatives=gl.getExtension('OES_standard_derivatives');
 const vs='attribute vec3 position;uniform vec3 minimum,step,u,v,d,target;uniform vec2 pan,halfSize;uniform mat4 world;varying vec3 viewPosition;void main(){vec3 p=(world*vec4(minimum+position*step,1.)).xyz-target;viewPosition=vec3(dot(p,u)+pan.x,dot(p,v)+pan.y,dot(p,d));gl_Position=vec4(viewPosition.xy/halfSize,-viewPosition.z/3000.,1.);}';
 const fs=(derivatives?'#extension GL_OES_standard_derivatives : enable\n':'')+'precision highp float;uniform vec3 color;varying vec3 viewPosition;void main(){float light='+
  (derivatives?'(.45+.50*abs(dot(normalize(cross(dFdx(viewPosition),dFdy(viewPosition))),normalize(vec3(-.35,.55,.76)))))':'0.9')+';gl_FragColor=vec4(color*light,1.);}';
 function shader(type,src){const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s;}
 program=gl.createProgram();gl.attachShader(program,shader(gl.VERTEX_SHADER,vs));gl.attachShader(program,shader(gl.FRAGMENT_SHADER,fs));gl.linkProgram(program);
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
 uniforms={};for(const name of ['minimum','step','u','v','d','target','pan','halfSize','world','color'])uniforms[name]=gl.getUniformLocation(program,name);
 uniforms.position=gl.getAttribLocation(program,'position');gl.enableVertexAttribArray(uniforms.position);
 gl.clearColor(0,0,0,0);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);
 for(const m of SCENE.parts){
  const Position=m.positionType==='float32'?Float32Array:Uint16Array;
  const positions=new Position(bytes,m.positionOffset,m.vertexCount*3),indices=new Uint16Array(bytes,m.indexOffset,m.indexCount);
  parts.push({...m,bounds:m.bounds||[m.minimum,m.maximum],...makeBuffer(positions,indices,m.positionType==='float32'?gl.FLOAT:gl.UNSIGNED_SHORT)});
 }
 rods=[makeRod(),makeRod()];K=createKinematics(SCENE.parameters);ready=true;
 root.querySelectorAll('button,input').forEach(e=>e.disabled=false);
 status.textContent='T16.1 · Full CAD detail';applyTheme();preset('device');restore(window.openai?.widgetState);
 window.__cadPreview={get frameCount(){return frameCount;},get camera(){return {yaw,pitch,zoom,target:target.slice(),viewHeight,panX,panY};},preset,visible,SCENE,parts,cameraBasis,affine};
}
window.__cadReady=main().catch(e=>{status.textContent='The 3D view could not start: '+e.message;status.dataset.error='true';console.error(e);});
