// Exercise the real bundled controller at its worker/message boundary.
// The geometry engine itself is tested separately with actual polygons.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const root=__dirname,html=fs.readFileSync(path.join(root,'gate-playground.html'),'utf8');
const data=JSON.parse(fs.readFileSync(path.join(root,'data/gate-playground.json'),'utf8'));
const script=html.match(/<script>\(function\(\)\{([\s\S]*?)\}\)\(\);<\/script>/)[1];
const initial=JSON.parse(html.match(/id="pg-initial-sheet">([\s\S]*?)<\/script>/)[1]);
const els={},workers=[],timers=new Map(),windowEvents={};let timer=0,saved=null;
function el(id){
  if(els[id])return els[id];
  return els[id]={value:'',max:'2000',textContent:'',style:{},dataset:{},attrs:{},options:[],
    setAttribute(k,v){this.attrs[k]=v;},getAttribute(k){return this.attrs[k];},
    addEventListener(t,f){(this.events||(this.events={}))[t]=f;}};
}
el('pg-data').textContent=JSON.stringify(data);
el('pg-initial-sheet').textContent=JSON.stringify(initial);
el('pg-sheet-code').textContent=JSON.stringify('self.onmessage=()=>{};');
el('pg-sheet-material').attrs.d=html.match(/<path[^>]*id="pg-sheet-material"[^>]*\bd="([^"]+)"/)[1];
el('pg-map').options=data.maps.map(m=>({value:m.id}));
class WorkerBoundary{
  constructor(){workers.push(this);}
  postMessage(value){this.request=value;}
  terminate(){}
}
vm.runInNewContext(script,{document:{getElementById:el},window:{addEventListener(type,fn){windowEvents[type]=fn;}},
  localStorage:{getItem(){return null;},setItem(k,v){saved=JSON.parse(v);}},
  Worker:WorkerBoundary,Blob,URL,
  setTimeout(fn){const id=++timer;timers.set(id,fn);return id;},clearTimeout(id){timers.delete(id);}});
const initialText=el('pg-sheet-result').textContent;
assert(initialText.includes('1 connected piece'));assert.equal(el('pg-export-cut').disabled,false);
const originalMaterial=el('pg-sheet-material').attrs.d,allGuides=el('pg-constellation-lines').attrs.d;
assert(allGuides);
el('pg-showConstellations').checked=false;el('pg-showConstellations').events.change();
assert.equal(el('pg-constellation-lines').attrs.d,'');assert.equal(timers.size,1);
assert.equal(el('pg-export-cut').disabled,true);assert.equal(saved.showConstellations,false);
el('pg-showConstellations').checked=true;el('pg-showConstellations').events.change();
assert.equal(timers.size,0);assert.equal(el('pg-sheet-material').attrs.d,originalMaterial);
el('pg-constellationFilter').value='Ori';el('pg-constellationFilter').events.change();
assert(el('pg-constellation-lines').attrs.d&&el('pg-constellation-lines').attrs.d!==allGuides);
assert.equal(saved.constellationFilter,'Ori');assert.equal(timers.size,1);
el('pg-reset').events.click();assert.equal(el('pg-constellation-lines').attrs.d,allGuides);
el('pg-constellationWidth').events.pointerdown();el('pg-constellationWidth').value='6';el('pg-constellationWidth').events.input();
assert.notEqual(el('pg-constellation-lines').attrs.d,allGuides);assert.equal(timers.size,0);
windowEvents.pointerup();assert.equal(timers.size,1);assert.equal(saved.constellationWidth,6);
el('pg-reset').events.click();assert.equal(timers.size,0);
el('pg-count').events.pointerdown();
el('pg-count').value='818';el('pg-count').events.input();
assert.equal(el('pg-export-cut').disabled,true);
assert.equal(el('pg-base-material').style.display,'','dragging must show the live raw geometry');
assert.equal(el('pg-sheet-mask').style.display,'none','stale filtered geometry must not cover the live view');
assert.equal(el('pg-scene').style.opacity,'1');
assert.equal(timers.size,0,'input events must not schedule sheet filtering');
el('pg-count').events.change();
assert.equal(timers.size,0,'a change event before pointer release must not start filtering');
const livePath=el('pg-ray-geometry').attrs.d;
el('pg-count').value='820';el('pg-count').events.input();
assert.notEqual(el('pg-ray-geometry').attrs.d,livePath,'raw geometry must change immediately during dragging');
assert.equal(workers.length,0);
windowEvents.pointerup();
assert.equal(timers.size,1,'release schedules one support calculation');
el('pg-count').events.change();
assert.equal(timers.size,1,'native change after pointerup must not duplicate the job');
for(const [id,fn] of timers){timers.delete(id);fn();}
const staleWorker=workers[0];
assert.equal(staleWorker.request.state.count,820);
// Returning to the cached default while another job is in flight must
// invalidate that job. A late completion must never replace this view.
el('pg-reset').events.click();
assert.equal(el('pg-sheet-result').textContent,initialText);
staleWorker.onmessage({data:{sheet:{...initial.stats,materialPath:'stale',supportPath:'',piecesBefore:999}}});
assert.equal(el('pg-sheet-result').textContent,initialText);
assert.notEqual(el('pg-sheet-material').attrs.d,'stale');
el('pg-zoom').value='2';el('pg-zoom').events.input();
assert.equal(timers.size,0);
el('pg-zoom').events.change();
assert.equal(timers.size,1,'keyboard/accessibility changes must also commit');
el('pg-reset').events.click();assert.equal(timers.size,0);
el('pg-supports').checked=false;el('pg-supports').events.change();
assert.equal(el('pg-base-material').style.display,'');assert.equal(el('pg-sheet-mask').style.display,'none');
assert.equal(el('pg-export-cut').disabled,true);assert.equal(saved.supports,false);
el('pg-bridgeWidth').value='6';el('pg-bridgeWidth').events.input();
el('pg-minWeb').value='8';el('pg-minWeb').events.input();el('pg-minWeb').events.change();
assert.equal(saved.minWeb,3);assert.equal(el('pg-minWeb').max,'3');
el('pg-mode').value='holes';el('pg-mode').events.change();
assert.equal(el('pg-milkyWay-field').hidden,false);
const foregroundPath=el('pg-node-geometry').attrs.d;
el('pg-milkyWayDensity').events.pointerdown();
el('pg-milkyWayDensity').value='0';el('pg-milkyWayDensity').events.input();
assert.equal(el('pg-milkyWay-geometry').attrs.d,'');assert.equal(timers.size,0);
el('pg-milkyWayDensity').value='100';el('pg-milkyWayDensity').events.input();
assert(el('pg-milkyWay-geometry').attrs.d);assert.equal(el('pg-node-geometry').attrs.d,foregroundPath);
assert.equal(timers.size,0);windowEvents.pointerup();assert.equal(saved.milkyWayDensity,100);
el('pg-milkyWay').checked=false;el('pg-milkyWay').events.change();
assert.equal(el('pg-milkyWay-geometry').attrs.d,'');assert.equal(saved.milkyWay,false);
// Dial gestures must commit through the same release-only boundary. The
// midnight crossing advances the date without jumping backwards twelve hours.
el('pg-reset').events.click();
const weddingPath=el('pg-node-geometry').attrs.d;
assert(el('pg-clock-time').textContent.includes('5:38 PM'));
assert.equal(el('pg-timeOffset').value,'0');
assert.equal(el('pg-clock-wedding-marker').attrs.transform,'rotate(-5.5 90 90)');
const dial=el('pg-clock-dial');dial.getBoundingClientRect=()=>({left:0,top:0,width:180,height:180});dial.setPointerCapture=()=>{};
const pointer=(x,y)=>({button:0,pointerId:7,clientX:x,clientY:y,preventDefault(){}});
dial.events.pointerdown(pointer(17,90));assert.equal(timers.size,0);
dial.events.pointermove(pointer(90,17));
assert.equal(el('pg-timeOffset').value,'382');assert(el('pg-clock-date').textContent.includes('Apr 28'));
assert.notEqual(el('pg-node-geometry').attrs.d,weddingPath);
assert.equal(el('pg-base-material').style.display,'');assert.equal(timers.size,0);
dial.events.pointermove(pointer(163,90));assert.equal(el('pg-timeOffset').value,'720');
dial.events.pointerup(pointer(163,90));assert.equal(timers.size,1);assert.equal(saved.timeOffset,698);
windowEvents.pointerup();assert.equal(timers.size,1,'bubbled release cannot schedule twice');
el('pg-clock-return').events.click();assert.equal(saved.timeOffset,-22);assert.equal(el('pg-node-geometry').attrs.d,weddingPath);assert.equal(timers.size,0);
el('pg-clock-back').events.click();assert.equal(saved.timeOffset,-37);
el('pg-clock-forward').events.click();assert.equal(saved.timeOffset,-22);
el('pg-timeOffset').events.pointerdown();el('pg-timeOffset').value='240';el('pg-timeOffset').events.input();
assert.equal(timers.size,0);el('pg-timeOffset').events.change();assert.equal(timers.size,0);
windowEvents.pointerup();assert.equal(saved.timeOffset,218);assert.equal(timers.size,1);
el('pg-clock-return').events.click();
console.log('PASS: immediate raw preview, no filtering while held, one calculation on release, accessibility commit, stale worker cancellation and export gating.');
