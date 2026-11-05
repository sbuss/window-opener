const data=JSON.parse(document.getElementById('pg-data').textContent);
const byId=id=>document.getElementById(id);
const ui={};
for(const name of ['mode','subject','map','count','zoom','spread','rotation','width','size','guard','highlight'])ui[name]=byId('pg-'+name);
let state=JSON.parse(JSON.stringify(data.defaults));
let counts={};
function normalize(value){
  if(!value||typeof value!=='object')return;
  if(['rays','holes','rayholes'].includes(value.mode))state.mode=value.mode;
  if(data.maps.some(m=>m.id===value.mapId)){state.mapId=value.mapId;state.subject=data.maps.find(m=>m.id===value.mapId).subject;}
  for(const [key,min,max] of [['count',1,2000],['zoom',.5,3],['rotation',-180,180],['width',2,12],['size',.5,2.5]]){
    if(Number.isFinite(value[key]))state[key]=Math.max(min,Math.min(max,value[key]));
  }
  // Older saved rotations came from the mistaken one-edge alignment control.
  if(!Object.prototype.hasOwnProperty.call(value,'spread'))state.rotation=0;
  if(value.spread===null)state.spread=null;
  else if(Number.isFinite(value.spread))state.spread=Math.max(90,Math.min(210,value.spread));
  if(value.guards)for(const mode of ['rays','holes','rayholes'])if(Number.isFinite(value.guards[mode]))state.guards[mode]=Math.max(0,Math.min(300,value.guards[mode]));
  if(['none','Rigel','Orion','Big Dipper'].includes(value.highlight))state.highlight=value.highlight;
}
try{
  const saved=JSON.parse(localStorage.getItem('stellar-gate-playground-v1')||'null');normalize(saved);
}catch(e){/* File previews may not expose storage. */}
try{
  const saved=window.openai&&window.openai.widgetState;
  if(saved&&saved.modelContent&&saved.modelContent.concept==='stellar-gate-g')normalize(saved.modelContent);
}catch(e){/* Optional host state. */}
function setAttribute(id,name,value){byId(id).setAttribute(name,String(value));}
function updateMapOptions(){
  const options=Array.from(ui.map.options);
  for(const option of options){
    const map=data.maps.find(m=>m.id===option.value);
    option.hidden=map.subject!==state.subject;
    option.disabled=option.hidden;
  }
  if(!data.maps.some(m=>m.id===state.mapId&&m.subject===state.subject))state.mapId=data.maps.find(m=>m.subject===state.subject).id;
}
function render(){
  updateMapOptions();
  const model=computeGatePlayground(data,state);
  state.count=model.n;
  ui.count.max=String(model.map.points.length);
  for(const key of ['mode','subject','count','zoom','rotation','width','size','highlight'])ui[key].value=String(state[key]);
  ui.map.value=state.mapId;ui.guard.value=String(model.guard);
  byId('pg-count-value').textContent=model.n.toLocaleString()+' / '+model.map.points.length.toLocaleString();
  byId('pg-zoom-value').textContent=model.zoom.toFixed(2)+'×';
  byId('pg-rotation-value').textContent=model.rotation.toFixed(1)+'°';
  ui.spread.value=String(Math.max(90,Math.min(210,model.spread)));
  ui.spread.disabled=model.nativeSpan<1e-8;
  byId('pg-fit-spread').disabled=ui.spread.disabled;
  byId('pg-spread-value').textContent=model.spread.toFixed(1)+'°';
  byId('pg-spread-help').textContent=model.nativeSpan<1e-8?'Choose at least two distinct ray directions.':!model.fitted?'Original angular spacing. Fit to 180° to make both end rays vertical.':Math.abs(model.spread-180)<1e-7&&Math.abs(model.rotation)<1e-7?'First ray straight up; last ray straight down. Distances from the handle stay fixed.':'Angles are spread evenly across the fan. Distances from the handle stay fixed.';
  byId('pg-width-value').textContent=model.width+' mm';byId('pg-size-value').textContent=Number(state.size).toFixed(2)+'×';
  byId('pg-guard-value').textContent=model.guard+' mm';
  const rays=state.mode==='rays';
  const rayholes=state.mode==='rayholes';
  byId('pg-width-field').hidden=state.mode==='holes';
  byId('pg-size-label').textContent=rays?'Star marker size':'Star-hole size';
  byId('pg-zoom-help').textContent=model.map.distanceBased?(30*model.zoom).toFixed(1)+' mm per light-year. Positions scale from the handle.':'Scales sky positions from the handle. Metal widths stay fixed.';
  setAttribute('pg-ray-geometry','d',model.rayPath);setAttribute('pg-node-geometry','d',model.nodePath);
  setAttribute('pg-retained-bg','fill',rays?'black':'white');
  byId('pg-ray-material').style.display=rays?'':'none';byId('pg-hole-material').style.display=rays?'none':'';
  byId('pg-cut-rays-use').style.display=rayholes?'':'none';
  byId('pg-latch-stile').style.display=rays?'':'none';setAttribute('pg-handle-guard','r',model.guard);
  setAttribute('pg-rays-use','stroke-width',model.width);
  setAttribute('pg-cut-rays-use','stroke-width',model.width);
  setAttribute('pg-review-line','d',model.reviewLine);setAttribute('pg-review-line','stroke-width',model.width+1);
  setAttribute('pg-review-dots','d',model.reviewDots);
  byId('pg-result').textContent=rays?model.frameHits.toLocaleString()+' of '+model.n.toLocaleString()+' rays reach the frame':rayholes?model.frameHits.toLocaleString()+' of '+model.n.toLocaleString()+' ray cutouts meet the frame boundary':model.visible.toLocaleString()+' star centers on the panel; '+(model.n-model.visible).toLocaleString()+' clipped outside';
  byId('pg-result-note').textContent=rays?model.free.toLocaleString()+' rays end inside the panel. Frame contacts count centerline intersections, including merged rays; this is not a strength check.':rayholes?'Ray and star openings stop at the solid perimeter frame and handle guard. Remaining steel webs and isolated pieces need fabrication review.':(model.guarded?model.guarded+' centers fall within the solid handle area. ':'')+'Round openings are clipped to keep the perimeter frame solid.';
  byId('pg-source-note').textContent=model.faintest!==null?'Faintest selected star: V '+model.faintest.toFixed(2)+'. Catalog brightness does not imply actual visibility at the ceremony.':'Nearby-system sample from RECONS 2012. This is a historical catalog selection.';
  byId('pg-chart-title').textContent=(rays?'Retained rays':rayholes?'Ray cutouts':'Star cutouts')+', '+model.n+' stars, zoom '+model.zoom.toFixed(2)+', spread '+model.spread.toFixed(1)+'°, rotation '+model.rotation.toFixed(1)+'°';
  // Exposed only as local DOM values for inspection/export, not an external API.
  byId('pg-scene').dataset.frameHits=String(model.frameHits);byId('pg-scene').dataset.count=String(model.n);
}
function save(){
  try{localStorage.setItem('stellar-gate-playground-v1',JSON.stringify(state));}catch(e){}
  try{if(window.openai&&window.openai.setWidgetState)Promise.resolve(window.openai.setWidgetState({modelContent:{concept:'stellar-gate-g',...state},privateContent:null})).catch(()=>{});}catch(e){}
}
function chooseMap(){
  counts[state.mapId]=state.count;state.mapId=ui.map.value;
  const map=data.maps.find(m=>m.id===state.mapId);state.subject=map.subject;state.count=counts[state.mapId]||map.defaultCount;
  render();save();
}
ui.map.addEventListener('change',chooseMap);
ui.subject.addEventListener('change',()=>{
  counts[state.mapId]=state.count;state.subject=ui.subject.value;
  state.mapId=data.maps.find(m=>m.subject===state.subject).id;
  const map=data.maps.find(m=>m.id===state.mapId);state.count=counts[state.mapId]||map.defaultCount;render();save();
});
ui.mode.addEventListener('change',()=>{state.mode=ui.mode.value;render();save();});
for(const key of ['count','zoom','rotation','width','size']){
  ui[key].addEventListener('input',()=>{state[key]=Number(ui[key].value);render();});
  ui[key].addEventListener('change',save);
}
ui.spread.addEventListener('input',()=>{state.spread=Number(ui.spread.value);state.rotation=0;render();});
ui.spread.addEventListener('change',save);
byId('pg-fit-spread').addEventListener('click',()=>{
  state.spread=180;state.rotation=0;render();save();
});
byId('pg-original-spread').addEventListener('click',()=>{state.spread=null;state.rotation=0;render();save();});
ui.guard.addEventListener('input',()=>{state.guards[state.mode]=Number(ui.guard.value);render();});ui.guard.addEventListener('change',save);
ui.highlight.addEventListener('change',()=>{state.highlight=ui.highlight.value;render();save();});
byId('pg-reset').addEventListener('click',()=>{state=JSON.parse(JSON.stringify(data.defaults));counts={};render();save();});
byId('pg-export').addEventListener('click',()=>{
  const svg=byId('pg-scene').querySelector('svg').cloneNode(true);svg.querySelector('[data-review]').remove();
  const blob=new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'});
  const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;
  a.download='gate-'+state.mode+'-'+state.count+'-zoom-'+state.zoom.toFixed(2)+'-spread-'+(state.spread===null?'original':state.spread.toFixed(1))+'-rotation-'+state.rotation.toFixed(2)+'.svg';a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
});
window.addEventListener('openai:set_globals',event=>{
  const saved=event.detail&&event.detail.globals&&event.detail.globals.widgetState;
  if(saved&&saved.modelContent&&saved.modelContent.concept==='stellar-gate-g'){normalize(saved.modelContent);render();}
});
render();
