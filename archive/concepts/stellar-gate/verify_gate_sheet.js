const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const root=__dirname;
const context={SheetClipper:require('./vendor/clipper.js')};
vm.createContext(context);
vm.runInContext(fs.readFileSync(path.join(root,'gate-playground-model.js'),'utf8')+fs.readFileSync(path.join(root,'gate-sheet.js'),'utf8')+';this.api={computeGatePlayground,GateSheet};',context);
const {GateSheet:G,computeGatePlayground:compute}=context.api;
// A hole is not a steel piece; a nested solid island is. A 1 mm neck
// fails a 3 mm core test even when the un-eroded steel is connected.
const frame=G.diff([G.rect(0,0,100,100)],[G.rect(10,10,80,80)]);
const island=G.rect(40,40,20,20);
assert.equal(G.components([...frame,island]).length,2);
const joined=G.joinCores([...frame,island],7);
assert.equal(G.components(joined.core).length,1);assert.equal(joined.links.length,1);
const dumbbell=G.union([G.rect(0,0,20,20),G.rect(40,0,20,20),G.rect(20,9.5,20,1)]);
assert.equal(G.components(dumbbell).length,1);
assert.equal(G.components(G.offset(dumbbell,-1.5)).length,2);
assert.equal(G.components(G.offset(G.joinCores(G.offset(dumbbell,-1.6),6.8).core,1.6)).length,1);
const data=JSON.parse(fs.readFileSync(path.join(root,'data/gate-playground.json'),'utf8'));
const cases=[
  {mode:'rayholes',count:484,zoom:1.1,spread:180,width:2,size:2.5},
  {mode:'rays',count:1000,zoom:1.45,width:2},
  {mode:'rays',count:1000,zoom:1.45,spread:180,width:4},
  {mode:'rayholes',count:818,zoom:1.15,spread:184.8,width:2,size:1.5},
  {mode:'holes',count:1000,zoom:1.45,size:2.5},
  {mode:'holes',count:2000,zoom:1.1,spread:180,milkyWay:true,milkyWayDensity:100},
  {mode:'holes',count:2000,zoom:1.1,spread:180,showConstellations:true,constellationLength:0},
  {mode:'holes',count:2000,zoom:1.1,spread:180,timeOffset:360},
  {mode:'rays',count:1000,zoom:1.45,spread:180,timeOffset:-360},
  {mode:'rayholes',count:1000,zoom:1.1,spread:180,timeOffset:720},
  {mode:'rayholes',count:2000,zoom:3,spread:180},
  {mode:'rayholes',count:1,zoom:.5,guards:{rays:0,holes:0,rayholes:0}}
];
const results=[];
for(const map of data.maps)for(const mode of ['rays','holes','rayholes'])cases.push({mapId:map.id,mode,count:map.defaultCount,zoom:1.45,spread:180});
for(const test of cases){
  const state={...data.defaults,...test,supports:true,bridgeWidth:10,minWeb:3,supportSpacing:120};
  const m=compute(data,state),r=G.reinforce(data,m,state);
  assert(r.ok,JSON.stringify({...test,pieces:r.pieces,corePieces:r.corePieces}));
  assert.equal(r.pieces,1);assert.equal(r.corePieces,1);
  assert(r.materialPath&&r.supportPath&&r.steelArea>0);
  assert.equal(r.bridgeWidth,10);assert.equal(r.minWeb,3);
  results.push({...test,piecesBefore:r.piecesBefore,pieces:r.pieces,corePieces:r.corePieces,tabs:r.tabs,rings:r.rings,cleanupArea:r.cleanupArea});
}
function parseOutline(d){return d.split('Z').filter(Boolean).map(p=>{const n=p.match(/-?[\d.]+/g).map(Number),out=[];for(let i=0;i<n.length;i+=2)out.push({X:Math.round(n[i]*100),Y:Math.round(n[i+1]*100)});return out;});}
for(const name of ['playground-supported-rays','playground-supported-cutouts','playground-supported-current','playground-brightness-holes','playground-milky-way','playground-clock-midnight','playground-constellations-supported']){
  const review=fs.readFileSync(path.join(root,name+'.svg'),'utf8');
  const tag=review.match(/<path[^>]*id="pg-sheet-material"[^>]*>/)[0];
  const outline=fs.readFileSync(path.join(root,name+'-cut-outline.svg'),'utf8');
  const d=tag.match(/\bd="([^"]+)"/)[1];
  assert(outline.includes('width="900mm"')&&outline.includes('height="1800mm"'));
  assert(outline.includes('d="'+d+'"'));
  const polygons=parseOutline(d);
  assert.equal(G.components(polygons).length,1);
  assert.equal(G.components(G.auditCore(polygons,3)).length,1);
}
const actual=path.join(root,'playground-browser-cut-outline.svg');
if(fs.existsSync(actual)){
  const svg=fs.readFileSync(actual,'utf8');
  assert(!svg.includes('<mask')&&!svg.includes('data-review'));
  const d=svg.match(/<path[^>]*\bd="([^"]+)"/)[1],polygons=parseOutline(d);
  assert.equal(G.components(polygons).length,1);assert.equal(G.components(G.auditCore(polygons,3)).length,1);
}
assert.equal(G.reinforce(data,compute(data,data.defaults),{...data.defaults,supports:false}),null);
fs.writeFileSync(path.join(root,'data/gate-sheet-checks.json'),JSON.stringify({status:'PASS',coordinateQuantum_mm:.01,circleSagitta_mm:.12,cases:results,limitations:'2D polygon connectivity and minimum-width core only. Thickness, kerf, unsupported spans, deflection, impact and security require physical design review.'},null,2)+'\n');
console.log('PASS: nested islands, thin necks, '+results.length+' supported cases and exported outlines have one steel piece and one minimum-width core.');
