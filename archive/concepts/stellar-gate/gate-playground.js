const data=JSON.parse(document.getElementById('pg-data').textContent);
const byId=id=>document.getElementById(id);
const weddingAnchor=data.wedding.reference_offset_minutes;
const ui={};
for(const name of ['mode','subject','map','count','zoom','spread','rotation','width','size','guard','highlight','supports','bridgeWidth','minWeb','supportSpacing','showSupports','milkyWay','milkyWayDensity','timeOffset','showConstellations','constellationFilter','constellationWidth','constellationLength','constellationGap'])ui[name]=byId('pg-'+name);
let state=JSON.parse(JSON.stringify(data.defaults));
let counts={};
let sheetWorker=null,sheetTimer=null,sheetJob=0,sheetActiveKey='',lastSheet=null;
let rangeDragging=false,rangePreview=false;
const sheetCache=new Map();
const sheetKey=s=>JSON.stringify([s.mode,s.mapId,s.count,s.zoom,s.spread,s.rotation,s.width,s.size,s.guards[s.mode],s.bridgeWidth,s.minWeb,s.supportSpacing,s.milkyWay,s.milkyWayDensity,s.timeOffset,s.showConstellations,s.constellationFilter,s.constellationWidth,s.constellationLength,s.constellationGap]);
try{
  const initial=JSON.parse(byId('pg-initial-sheet').textContent);
  sheetCache.set(sheetKey(data.defaults),{...initial.stats,materialPath:byId('pg-sheet-material').getAttribute('d'),supportPath:initial.supportPath});
}catch(e){/* Initial material is optional in non-browser control checks. */}
function normalize(value){
  if(!value||typeof value!=='object')return;
  if(['rays','holes','rayholes'].includes(value.mode))state.mode=value.mode;
  if(data.maps.some(m=>m.id===value.mapId)){state.mapId=value.mapId;state.subject=data.maps.find(m=>m.id===value.mapId).subject;}
  for(const [key,min,max] of [['count',1,2000],['zoom',.5,3],['rotation',-180,180],['width',2,12],['size',.5,2.5],['bridgeWidth',6,24],['minWeb',2,8],['supportSpacing',60,240],['milkyWayDensity',0,100]]){
    if(Number.isFinite(value[key]))state[key]=Math.max(min,Math.min(max,value[key]));
  }
  // Older saved rotations came from the mistaken one-edge alignment control.
  if(!Object.prototype.hasOwnProperty.call(value,'spread'))state.rotation=0;
  if(value.spread===null)state.spread=null;
  else if(Number.isFinite(value.spread))state.spread=Math.max(90,Math.min(210,value.spread));
  for(const key of ['supports','showSupports','milkyWay','showConstellations'])if(typeof value[key]==='boolean')state[key]=value[key];
  if(value.constellationFilter==='all'||data.constellations.groups.some(g=>g.id===value.constellationFilter))state.constellationFilter=value.constellationFilter;
  for(const [key,min,max] of [['constellationWidth',2.5,10],['constellationLength',0,24],['constellationGap',4,30]])if(Number.isFinite(value[key]))state[key]=Math.max(min,Math.min(max,value[key]));
  if(Number.isFinite(value.timeOffset))state.timeOffset=gateTimeOffset(value.timeOffset,weddingAnchor);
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
function cancelSheet(){
  if(sheetTimer!==null)clearTimeout(sheetTimer);sheetTimer=null;
  if(sheetWorker)sheetWorker.terminate();sheetWorker=null;sheetActiveKey='';sheetJob++;
}
function showRawSheet(){
  byId('pg-base-material').style.display='';byId('pg-sheet-mask').style.display='none';
  setAttribute('pg-review-supports','d','');byId('pg-scene').style.opacity='1';lastSheet=null;
  byId('pg-export-cut').disabled=true;
}
function paintSheet(sheet){
  lastSheet=sheet;
  setAttribute('pg-sheet-material','d',sheet.materialPath);
  byId('pg-base-material').style.display='none';byId('pg-sheet-mask').style.display='';
  setAttribute('pg-review-supports','d',state.showSupports?sheet.supportPath:'');
  byId('pg-scene').style.opacity='1';byId('pg-export').disabled=!sheet.ok;byId('pg-export-cut').disabled=!sheet.ok;
  byId('pg-sheet-result').textContent=sheet.ok?sheet.piecesBefore+' original steel pieces → 1 connected piece · '+sheet.tabs+' local tabs · '+sheet.rings+' curved ribs':'Support repair needs review: '+sheet.pieces+' steel pieces; '+sheet.corePieces+' width cores';
  byId('pg-sheet-note').textContent=sheet.minWeb+' mm minimum-web core checked in the 2D outline; '+sheet.bridgeWidth+' mm bridges. Fragile slivers are opened up and undersized retained rays widened. Assumed 3 mm sheet; strength, kerf and final dimensions require fabricator review.';
}
function updateSheet(model,previewOnly=false){
  if(!state.supports){
    cancelSheet();showRawSheet();byId('pg-export').disabled=false;
    byId('pg-sheet-result').textContent='Supports off — original geometry';
    byId('pg-sheet-note').textContent='Original view can contain floating pieces, narrow webs and unsupported tips.';return;
  }
  if(previewOnly){
    cancelSheet();showRawSheet();byId('pg-export').disabled=true;
    byId('pg-sheet-result').textContent='Live preview — release the slider to apply sheet supports';
    byId('pg-sheet-note').textContent='Showing the original star pattern while you adjust it.';return;
  }
  const key=sheetKey(state),cached=sheetCache.get(key);
  if(cached){
    cancelSheet();
    paintSheet(cached);return;
  }
  if(key===sheetActiveKey)return;
  cancelSheet();
  const job=sheetJob;sheetActiveKey=key;
  showRawSheet();byId('pg-export').disabled=true;
  byId('pg-sheet-result').textContent='Updating supports and checking steel connectivity…';
  byId('pg-sheet-note').textContent='The live pattern stays visible until its supported outline is ready.';
  if(typeof Worker==='undefined'){byId('pg-sheet-result').textContent='Support checking requires browser worker support.';sheetActiveKey='';return;}
  sheetTimer=setTimeout(()=>{
    sheetTimer=null;
    const source=JSON.parse(byId('pg-sheet-code').textContent),url=URL.createObjectURL(new Blob([source],{type:'text/javascript'}));
    sheetWorker=new Worker(url);URL.revokeObjectURL(url);
    sheetWorker.onmessage=event=>{
      if(job!==sheetJob)return;
      sheetWorker.terminate();sheetWorker=null;sheetActiveKey='';
      if(event.data.error){byId('pg-sheet-result').textContent='Support check failed. Adjust the pattern or switch supports off to compare.';return;}
      const result=event.data.sheet;sheetCache.set(key,result);
      if(sheetCache.size>4)sheetCache.delete(sheetCache.keys().next().value);
      paintSheet(result);
    };
    sheetWorker.onerror=()=>{if(job===sheetJob){sheetActiveKey='';byId('pg-sheet-result').textContent='Support check could not finish. Adjust the pattern or switch supports off to compare.';}};
    sheetWorker.postMessage({data,state:JSON.parse(JSON.stringify(state))});
  },0);
}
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
  state.count=model.requestedCount;
  byId('pg-clock-field').hidden=!model.timeEligible;
  const weddingOffset=state.timeOffset-weddingAnchor;
  ui.timeOffset.value=String(weddingOffset);
  const clockDate=new Date(Date.parse(data.timeSky.utc)+state.timeOffset*60000);
  const clockTime=new Intl.DateTimeFormat('en-US',{timeZone:data.event.time_zone,hour:'numeric',minute:'2-digit',timeZoneName:'short'}).format(clockDate);
  byId('pg-clock-time').textContent=clockTime;
  byId('pg-clock-date').textContent=new Intl.DateTimeFormat('en-US',{timeZone:data.event.time_zone,weekday:'short',month:'short',day:'numeric',year:'numeric'}).format(clockDate)+' · San Francisco';
  const minutes=Math.abs(weddingOffset),hours=Math.floor(minutes/60),remainder=minutes%60;
  byId('pg-clock-offset').textContent=minutes?(hours?hours+'h ':'')+(remainder?remainder+'m ':'')+(weddingOffset<0?'before':'after')+' wedding time':'Wedding time · 5:38 p.m.';
  ui.timeOffset.setAttribute('aria-valuetext',clockTime+', '+byId('pg-clock-offset').textContent);
  setAttribute('pg-clock-hand','transform','rotate('+((1080+state.timeOffset)/4)+' 90 90)');
  setAttribute('pg-clock-wedding-marker','transform','rotate('+(weddingAnchor/4)+' 90 90)');
  byId('pg-clock-back').disabled=weddingOffset<=-720;byId('pg-clock-forward').disabled=weddingOffset>=720;
  state.minWeb=Math.min(state.minWeb,state.bridgeWidth-3);
  ui.minWeb.max=String(Math.min(8,state.bridgeWidth-3));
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
  for(const key of ['bridgeWidth','minWeb','supportSpacing']){ui[key].value=String(state[key]);byId('pg-'+key+'-value').textContent=state[key]+' mm';ui[key].disabled=!state.supports;}
  ui.supports.checked=state.supports;ui.showSupports.checked=state.showSupports;ui.showSupports.disabled=!state.supports;
  byId('pg-milkyWay-field').hidden=!model.milkyWayEligible;
  ui.milkyWay.checked=state.milkyWay;ui.milkyWayDensity.value=String(state.milkyWayDensity);ui.milkyWayDensity.disabled=!state.milkyWay;
  byId('pg-milkyWayDensity-value').textContent=state.milkyWayDensity+'%';
  byId('pg-milkyWay-note').hidden=!model.milkyWayEnabled;
  byId('pg-milkyWay-note').textContent='Milky Way background: '+model.milkyWayCount.toLocaleString()+' additional faint catalog stars near the Galactic plane, shown as 3 mm perforations before support cleanup. Density is stylized; this is not a daylight visibility or photographic brightness map.';
  const rays=state.mode==='rays';
  const rayholes=state.mode==='rayholes';
  byId('pg-width-field').hidden=state.mode==='holes';
  byId('pg-size-label').textContent=rays?'Star marker size':'Star-hole size';
  byId('pg-size-help').textContent=model.brightnessSizing?'Overall scale; individual hole sizes follow apparent sky brightness.':'Zoom changes positions; this changes marker or hole size.';
  byId('pg-brightness-note').hidden=!model.brightnessSizing;
  if(model.brightnessSizing){
    const diameters=model.points.filter(p=>p.inside).map(p=>2*p.r);
    byId('pg-brightness-note').textContent='Brighter stars → larger holes. Apparent-brightness scaling is compressed so faint stars stay visible.'+(diameters.length?' Current hole diameters: '+Math.min(...diameters).toFixed(1)+'–'+Math.max(...diameters).toFixed(1)+' mm before sheet-support cleanup.':'');
  }
  byId('pg-zoom-help').textContent=model.map.distanceBased?(30*model.zoom).toFixed(1)+' mm per light-year. Positions scale from the handle.':'Scales sky positions from the handle. Metal widths stay fixed.';
  setAttribute('pg-ray-geometry','d',model.rayPath);setAttribute('pg-node-geometry','d',model.nodePath);
  setAttribute('pg-milkyWay-geometry','d',model.milkyWayPath);
  byId('pg-constellation-field').hidden=model.map.subject!=='wedding';
  ui.showConstellations.checked=state.showConstellations;
  ui.constellationFilter.value=state.constellationFilter;ui.constellationFilter.disabled=!state.showConstellations;
  for(const key of ['constellationWidth','constellationLength','constellationGap']){ui[key].value=String(state[key]);ui[key].disabled=!state.showConstellations;byId('pg-'+key+'-value').textContent=state[key]+' mm';}
  setAttribute('pg-constellation-lines','d',model.constellationCutPath);
  byId('pg-constellation-note').hidden=!state.showConstellations||model.map.subject!=='wedding';
  byId('pg-constellation-note').textContent=model.constellationFigures.length+' constellation '+(model.constellationFigures.length===1?'figure':'figures')+' · '+model.constellationCuts.length.toLocaleString()+' connection '+(model.constellationLength===0?'holes':'dashes')+' before support cleanup. Connections are cut through the steel and included in SVG exports. Supports may alter small details.';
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
  byId('pg-chart-title').textContent=(rays?'Retained rays':rayholes?'Ray cutouts':'Star cutouts')+', '+model.n+' stars, zoom '+model.zoom.toFixed(2)+', spread '+model.spread.toFixed(1)+'°, rotation '+model.rotation.toFixed(1)+'°'+(model.timeEligible?', '+clockTime+', '+byId('pg-clock-date').textContent:'');
  // Exposed only as local DOM values for inspection/export, not an external API.
  byId('pg-scene').dataset.frameHits=String(model.frameHits);byId('pg-scene').dataset.count=String(model.n);
  updateSheet(model,rangeDragging||rangePreview);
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
function finishRange(){
  if(!rangeDragging&&!rangePreview)return;
  rangeDragging=false;rangePreview=false;render();save();
}
const ranges=['count','zoom','rotation','width','size','bridgeWidth','minWeb','supportSpacing','spread','guard','milkyWayDensity','timeOffset','constellationWidth','constellationLength','constellationGap'];
for(const key of ranges){
  ui[key].addEventListener('pointerdown',()=>{rangeDragging=true;rangePreview=true;render();});
  ui[key].addEventListener('input',()=>{
    if(key==='guard')state.guards[state.mode]=Number(ui.guard.value);
    else{state[key]=key==='timeOffset'?gateTimeOffset(Number(ui[key].value)+weddingAnchor,weddingAnchor):Number(ui[key].value);if(key==='spread')state.rotation=0;}
    rangePreview=true;render();
  });
  // Native range change commits keyboard/accessibility edits. During a
  // pointer drag, wait for pointerup even if change fires first.
  ui[key].addEventListener('change',()=>{if(!rangeDragging)finishRange();});
}
window.addEventListener('pointerup',finishRange);
window.addEventListener('pointercancel',finishRange);
window.addEventListener('blur',finishRange);
const dial=byId('pg-clock-dial');let dialPointer=null,dialLastAngle=0,dialMinutes=0;
function dialAngle(event){const rect=dial.getBoundingClientRect();return (Math.atan2(event.clientX-rect.left-rect.width/2,rect.top+rect.height/2-event.clientY)+Math.PI*2)%(Math.PI*2);}
dial.addEventListener('pointerdown',event=>{
  if(event.button!==0)return;event.preventDefault();dialPointer=event.pointerId;dial.setPointerCapture(event.pointerId);
  dialLastAngle=dialAngle(event);
  const offset=dialLastAngle/(Math.PI*2)*1440-1080;
  dialMinutes=offset+1440*Math.round((state.timeOffset-offset)/1440);
  state.timeOffset=gateTimeOffset(dialMinutes,weddingAnchor);rangeDragging=true;rangePreview=true;render();
});
dial.addEventListener('pointermove',event=>{
  if(event.pointerId!==dialPointer)return;
  const angle=dialAngle(event);let delta=angle-dialLastAngle;
  if(delta>Math.PI)delta-=2*Math.PI;if(delta<-Math.PI)delta+=2*Math.PI;
  dialLastAngle=angle;dialMinutes=Math.max(weddingAnchor-720,Math.min(weddingAnchor+720,dialMinutes+delta/(2*Math.PI)*1440));
  const next=gateTimeOffset(dialMinutes,weddingAnchor);if(next===state.timeOffset)return;
  state.timeOffset=next;rangePreview=true;render();
});
for(const name of ['pointerup','pointercancel','lostpointercapture'])dial.addEventListener(name,event=>{
  if(event.pointerId!==dialPointer)return;dialPointer=null;finishRange();
});
for(const [id,step] of [['back',-15],['forward',15],['return',null]])byId('pg-clock-'+id).addEventListener('click',()=>{
  rangeDragging=false;rangePreview=false;state.timeOffset=step===null?weddingAnchor:gateTimeOffset(state.timeOffset+step,weddingAnchor);render();save();
});
for(const key of ['supports','showSupports','milkyWay','showConstellations'])ui[key].addEventListener('change',()=>{state[key]=ui[key].checked;render();save();});
ui.constellationFilter.addEventListener('change',()=>{state.constellationFilter=ui.constellationFilter.value;render();save();});
byId('pg-fit-spread').addEventListener('click',()=>{
  state.spread=180;state.rotation=0;render();save();
});
byId('pg-original-spread').addEventListener('click',()=>{state.spread=null;state.rotation=0;render();save();});
ui.highlight.addEventListener('change',()=>{state.highlight=ui.highlight.value;render();save();});
byId('pg-reset').addEventListener('click',()=>{rangeDragging=false;rangePreview=false;state=JSON.parse(JSON.stringify(data.defaults));counts={};render();save();});
byId('pg-export').addEventListener('click',()=>{
  const svg=byId('pg-scene').querySelector('svg').cloneNode(true);svg.querySelector('[data-review]').remove();
  const blob=new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'});
  const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;
  a.download='gate-'+state.mode+'-'+state.count+'-zoom-'+state.zoom.toFixed(2)+'-spread-'+(state.spread===null?'original':state.spread.toFixed(1))+'-rotation-'+state.rotation.toFixed(2)+'-wedding-offset-'+(state.timeOffset-weddingAnchor)+'min.svg';a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
});
byId('pg-export-cut').addEventListener('click',()=>{
  if(!state.supports||!lastSheet||!lastSheet.ok)return;
  const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');
  svg.setAttribute('xmlns',ns);svg.setAttribute('width',data.dimensions.width+'mm');svg.setAttribute('height',data.dimensions.height+'mm');
  svg.setAttribute('viewBox','0 0 '+data.dimensions.width+' '+data.dimensions.height);
  const title=document.createElementNS(ns,'title');title.textContent='Gate cut-outline design study — assumed dimensions; fabricator preflight required';svg.appendChild(title);
  const desc=document.createElementNS(ns,'desc');desc.textContent='3 mm steel assumed. 2D connectivity checked; no kerf compensation, hardware holes or strength validation. '+JSON.stringify(state);svg.appendChild(desc);
  const outline=document.createElementNS(ns,'path');outline.setAttribute('d',lastSheet.materialPath);outline.setAttribute('fill','none');outline.setAttribute('stroke','black');outline.setAttribute('stroke-width','0.2');svg.appendChild(outline);
  const url=URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'}));
  const a=document.createElement('a');a.href=url;a.download='gate-cut-outline-'+state.mode+'-'+state.count+'-wedding-offset-'+(state.timeOffset-weddingAnchor)+'min.svg';a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
});
window.addEventListener('openai:set_globals',event=>{
  const saved=event.detail&&event.detail.globals&&event.detail.globals.widgetState;
  if(saved&&saved.modelContent&&saved.modelContent.concept==='stellar-gate-g'){normalize(saved.modelContent);render();}
});
render();
