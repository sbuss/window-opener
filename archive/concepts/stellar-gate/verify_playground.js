const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert');
const root=__dirname;
const data=JSON.parse(fs.readFileSync(path.join(root,'data/gate-playground.json'),'utf8'));
const model=vm.runInNewContext(fs.readFileSync(path.join(root,'gate-playground-model.js'),'utf8')+'\n({computeGatePlayground,clipGateRay})');
const clone=x=>JSON.parse(JSON.stringify(x));
// Equal apparent magnitudes get equal apertures regardless of legacy
// marker size; faint magnitudes must remain distinct rather than plateau.
const photometry=clone(data);
photometry.maps=[{id:'photometry',subject:'wedding',defaultCount:6,points:[
  ['zero','zero',400,400,2,0],['same','same',400,600,20,0],
  ['five','five',400,800,2.4,5],['six','six',400,1000,2.4,6],
  ['seven','seven',400,1200,2.4,7],['missing','missing',400,1400,4,null]
]}];
const photometryState={...data.defaults,mapId:'photometry',mode:'holes',count:6,zoom:1,size:1,timeOffset:0};
const measured=model.computeGatePlayground(photometry,photometryState);
assert.equal(measured.points[0].r,measured.points[1].r,'same sky brightness must produce equal hole sizes');
assert(measured.points[2].r>measured.points[3].r&&measured.points[3].r>measured.points[4].r,'faint-star hole sizes must keep decreasing with magnitude');
assert(Math.abs((measured.points[0].r**2-2.25)/(measured.points[2].r**2-2.25)-10)<1e-8,'five magnitudes should give ten times the area above the floor on the compressed scale');
assert.equal(measured.points[5].r,4,'missing magnitude must preserve its source marker');
const doubleHoles=model.computeGatePlayground(photometry,{...photometryState,size:2});
assert.equal(doubleHoles.points[0].r,2*measured.points[0].r);
const zoomHoles=model.computeGatePlayground(photometry,{...photometryState,zoom:2});
assert.equal(zoomHoles.points[0].r,measured.points[0].r);
assert.equal(model.computeGatePlayground(photometry,{...photometryState,count:1}).points[0].r,measured.points[0].r);
const bandData=clone(photometry);bandData.maps[0].milkyWayLayer='test';
bandData.milkyWay={selection:{max_visible_background:2000,hole_diameter_mm:3},layers:{test:[
  ['a',600,450],['b',600,700],['c',600,1000],['overlap',400,401],['outside',10,900]
]}};
const bandState={...photometryState,milkyWay:true,milkyWayDensity:100};
const band=model.computeGatePlayground(bandData,bandState);
assert(Array.isArray(band.milkyWayPoints),'Milky Way must add a separate background layer');
assert.deepEqual(Array.from(band.milkyWayPoints,p=>p.key),['a','b','c']);
assert.equal(band.nodePath,measured.nodePath,'background must not move or resize foreground stars');
assert(band.milkyWayPath&&band.milkyWayPoints.every(p=>p.r===1.5));
assert.equal(model.computeGatePlayground(bandData,{...bandState,milkyWayDensity:0}).milkyWayPoints.length,0);
assert.equal(model.computeGatePlayground(bandData,{...bandState,milkyWay:false}).milkyWayPoints.length,0);
assert.equal(model.computeGatePlayground(bandData,{...bandState,mode:'rays'}).milkyWayPoints.length,0);
const zoomBand=model.computeGatePlayground(bandData,{...bandState,zoom:.5}).milkyWayPoints.find(p=>p.key==='a');
assert.equal(zoomBand.x,340);assert.equal(zoomBand.y,675);assert.equal(zoomBand.r,1.5);
assert.equal(data.maps.length,8);
const geometry=[];
for(const map of data.maps){
  assert.equal(new Set(map.points.map(p=>p[0])).size,map.points.length);
  let previous=-1;
  for(const zoom of [.5,1,1.45,2,3]){
    const s={...clone(data.defaults),mapId:map.id,count:map.points.length,zoom};
    const m=model.computeGatePlayground(data,s);
    assert(m.frameHits>=previous);previous=m.frameHits;
    assert.equal(m.frameHits+m.free,m.n);
    for(const p of m.points){
      const [x,y]=p.tip,dx=p.x-80,dy=p.y-900;
      assert(x>=-1e-7&&x<=900+1e-7&&y>=-1e-7&&y<=1800+1e-7);
      assert(Math.abs((x-80)*dy-(y-900)*dx)<1e-6);
      if(p.x>=0&&p.x<=900&&p.y>=0&&p.y<=1800){assert(Math.abs(x-p.x)<1e-7&&Math.abs(y-p.y)<1e-7);}
      else assert(Math.min(Math.abs(x),Math.abs(x-900),Math.abs(y),Math.abs(y-1800))<1e-7);
      assert(Math.hypot(x-80,y-900)<=Math.hypot(dx,dy)+1e-7);
      assert.equal(p.frameContact,p.x<=40||p.x>=860||p.y<=40||p.y>=1760);
    }
    for(const mode of ['holes','rayholes']){
      const holes=model.computeGatePlayground(data,{...s,mode});
      assert.equal(holes.rayPath,m.rayPath);
      if(mode!=='holes'||map.subject!=='wedding')assert.equal(holes.nodePath,m.nodePath);
      assert.equal(holes.points[0].x,m.points[0].x);assert.equal(holes.points[0].y,m.points[0].y);
    }
    geometry.push({map:map.id,zoom,count:m.n,frameHits:m.frameHits});
  }
}
for(const [end,expected] of [[[1000,900],[900,900]],[[-100,900],[0,900]],[[80,2000],[80,1800]],[[80,-100],[80,0]],[[80,900],[80,900]]]){
  assert.deepEqual(Array.from(model.clipGateRay(80,900,...end,900,1800)),expected);
}
const a=model.computeGatePlayground(data,data.defaults);
// Rotation must preserve the map and distances, while aligning the first
// selected direction exactly to the upward vertical when requested.
const view={...data.defaults,count:484,zoom:1,rotation:0,timeOffset:0};
const original=model.computeGatePlayground(data,view);
const spread=model.computeGatePlayground(data,{...view,spread:180});
const up=spread.points.reduce((a,b)=>Math.atan2(a.x-80,900-a.y)<Math.atan2(b.x-80,900-b.y)?a:b);
const down=spread.points.reduce((a,b)=>Math.atan2(a.x-80,900-a.y)>Math.atan2(b.x-80,900-b.y)?a:b);
assert(Math.abs(up.x-80)<1e-7&&up.y<900,'spread must put the first ray vertically up');
assert(Math.abs(down.x-80)<1e-7&&down.y>900,'spread must put the last ray vertically down');
for(let i=0;i<original.n;i++)assert(Math.abs(Math.hypot(original.points[i].x-80,original.points[i].y-900)-Math.hypot(spread.points[i].x-80,spread.points[i].y-900))<1e-7);
const aligned=model.computeGatePlayground(data,{...view,rotation:-3.7661808640326346});
const first=aligned.points.reduce((a,b)=>Math.atan2(a.x-80,900-a.y)<Math.atan2(b.x-80,900-b.y)?a:b);
assert(Math.abs(first.x-80)<1e-7&&first.y<900,'first selected ray should point vertically up');
assert(Math.abs(original.startAngle-3.7661808640326346)<1e-8);
for(let i=0;i<original.n;i++){
  assert(Math.abs(Math.hypot(original.points[i].x-80,original.points[i].y-900)-Math.hypot(aligned.points[i].x-80,aligned.points[i].y-900))<1e-7);
  assert(Math.abs(Math.hypot(original.points[i].x-original.points[0].x,original.points[i].y-original.points[0].y)-Math.hypot(aligned.points[i].x-aligned.points[0].x,aligned.points[i].y-aligned.points[0].y))<1e-7);
}
const spinData=clone(data);spinData.maps=[{id:'spin',points:[['up','up',80,800,3,null]],defaultCount:1}];
const spun=model.computeGatePlayground(spinData,{...data.defaults,mapId:'spin',count:1,zoom:1,rotation:90});
assert(Math.abs(spun.points[0].x-180)<1e-7&&Math.abs(spun.points[0].y-900)<1e-7);
for(const map of data.maps)for(const count of [1,map.points.length]){
  const s={...data.defaults,mapId:map.id,count,zoom:3};
  const unrotated=model.computeGatePlayground(data,s);
  const m=model.computeGatePlayground(data,{...s,rotation:-unrotated.startAngle});
  assert(Math.min(...m.points.map(p=>Math.abs(p.x-80)))<1e-6);
  for(const p of m.points){
    assert(Math.abs((p.tip[0]-80)*(p.y-900)-(p.tip[1]-900)*(p.x-80))<1e-6);
    assert(Math.hypot(p.tip[0]-80,p.tip[1]-900)<=Math.hypot(p.x-80,p.y-900)+1e-7);
  }
}
const fanData=clone(data);fanData.maps=[{id:'fan',points:[['a','a',180,800,3,null],['b','b',180,900,3,null],['c','c',180,1000,3,null]],defaultCount:3}];
const fan=model.computeGatePlayground(fanData,{...data.defaults,mapId:'fan',count:3,zoom:1,spread:180});
assert(Math.abs(fan.points[0].x-80)<1e-7&&Math.abs(fan.points[0].y-758.57864376269)<1e-7);
assert(Math.abs(fan.points[1].x-180)<1e-7&&Math.abs(fan.points[1].y-900)<1e-7);
assert(Math.abs(fan.points[2].x-80)<1e-7&&Math.abs(fan.points[2].y-1041.42135623731)<1e-7);
for(const map of data.maps)for(const count of [2,map.points.length])for(const mode of ['rays','holes','rayholes']){
  const m=model.computeGatePlayground(data,{...data.defaults,mapId:map.id,count,mode,spread:180,zoom:3});
  // A downward vertical may be reported as -180 when its x coordinate
  // differs from the origin by negative floating-point roundoff.
  const angles=m.points.map(p=>{const a=Math.atan2(p.x-80,900-p.y)*180/Math.PI;return Math.abs(a+180)<1e-6?180:a;});
  assert(Math.abs(Math.min(...angles))<1e-6&&Math.abs(Math.max(...angles)-180)<1e-6);
  for(const p of m.points){
    assert(p.tip[0]>=-1e-7&&p.tip[0]<=900+1e-7&&p.tip[1]>=-1e-7&&p.tip[1]<=1800+1e-7);
    assert(Math.abs((p.tip[0]-80)*(p.y-900)-(p.tip[1]-900)*(p.x-80))<1e-6);
    assert(Math.hypot(p.tip[0]-80,p.tip[1]-900)<=Math.hypot(p.x-80,p.y-900)+1e-7);
  }
}
const single=model.computeGatePlayground(data,{...data.defaults,count:1,spread:180});
assert(!single.fitted&&single.points.every(p=>Number.isFinite(p.x)&&Number.isFinite(p.y)));
assert.equal(a.frameHits,432);assert.equal(a.n,1000);
assert.equal(model.computeGatePlayground(data,{...data.defaults,zoom:1}).frameHits,0);
assert.equal(model.computeGatePlayground(data,{...data.defaults,zoom:3}).frameHits,882);
const sized=model.computeGatePlayground(data,{...data.defaults,size:2,width:12});
assert.equal(sized.rayPath,a.rayPath);assert.equal(sized.width,12);
assert.equal(sized.points[0].r,a.points[0].r*2);
const touchData=clone(data);touchData.maps=[{id:'touch',points:[['touch','touch',860,900,3,null]],defaultCount:1}];
assert.equal(model.computeGatePlayground(touchData,{...data.defaults,mapId:'touch',count:1,zoom:1}).frameHits,1);

const html=fs.readFileSync(path.join(root,'gate-playground.html'),'utf8');
const bundledData=JSON.parse(html.match(/<script type="application\/json" id="pg-data">([\s\S]*?)<\/script>/)[1]);
const script=html.match(/<script>\(function\(\)\{([\s\S]*?)\}\)\(\);<\/script>/)[1];
assert.deepEqual(bundledData,data);
assert(!html.match(/__[A-Z_]+__/));
assert.equal(html,fs.readFileSync(path.join(root,'finite-wedding-rays-fixed.html'),'utf8'));
// Simulate native range clamping to catch the catalog-switch regression:
// max must be updated before setting a larger count value.
const e={};let stored=null;let saved=null;
function el(id){
  if(e[id])return e[id];
  const o={textContent:'',hidden:false,style:{},dataset:{},attrs:{},events:{},options:[],
    addEventListener(t,f){this.events[t]=f;},setAttribute(k,v){this.attrs[k]=v;}};
  let value='',max='2000';
  Object.defineProperty(o,'value',{get(){return value;},set(v){value=id==='pg-count'?String(Math.max(1,Math.min(Number(max),Number(v)))):String(v);}});
  Object.defineProperty(o,'max',{get(){return max;},set(v){max=String(v);if(id==='pg-count'&&value)value=String(Math.min(Number(max),Number(value)));}});
  return e[id]=o;
}
el('pg-data').textContent=JSON.stringify(data);
el('pg-map').options=data.maps.map(m=>({value:m.id,hidden:false,disabled:false}));
const sandbox={console,JSON,Math,Number,String,Array,Set,Promise,Blob,URL,setTimeout,
  document:{getElementById:el},
  localStorage:{getItem(){return null;},setItem(k,v){stored=v;}},
  window:{addEventListener(){},openai:{setWidgetState(v){saved=v;return Promise.resolve();}}}};
vm.runInNewContext(script,sandbox);
assert.equal(el('pg-count').value,'1000');assert(el('pg-result').textContent.startsWith('432 '));
el('pg-subject').value='nearby';el('pg-subject').events.change();
assert.equal(el('pg-count').value,'61');assert.equal(el('pg-count').max,'61');
el('pg-subject').value='wedding';el('pg-subject').events.change();
assert.equal(el('pg-count').value,'1000');assert.equal(el('pg-count').max,'2000');
el('pg-mode').value='holes';el('pg-mode').events.change();
assert.equal(el('pg-brightness-note').hidden,false);assert(el('pg-size-help').textContent.includes('apparent sky brightness'));
assert.equal(el('pg-retained-bg').attrs.fill,'white');assert.equal(el('pg-hole-material').style.display,'');
assert.equal(el('pg-ray-material').style.display,'none');assert.equal(el('pg-guard').value,'0');
assert.equal(el('pg-cut-rays-use').style.display,'none');assert.equal(el('pg-width-field').hidden,true);
el('pg-mode').value='rayholes';el('pg-mode').events.change();
assert.equal(el('pg-brightness-note').hidden,true);
assert.equal(el('pg-retained-bg').attrs.fill,'white');assert.equal(el('pg-cut-rays-use').style.display,'');
assert.equal(el('pg-hole-material').style.display,'');assert.equal(el('pg-ray-material').style.display,'none');
assert.equal(el('pg-width-field').hidden,false);assert.equal(el('pg-guard').value,'220');
assert(el('pg-result').textContent.startsWith('432 of 1,000 ray cutouts'));
el('pg-width').value='8';el('pg-width').events.input();
assert.equal(el('pg-cut-rays-use').attrs['stroke-width'],'8');
el('pg-guard').value='150';el('pg-guard').events.input();el('pg-guard').events.change();
assert.equal(JSON.parse(stored).guards.rayholes,150);
el('pg-mode').value='rays';el('pg-mode').events.change();
assert.equal(el('pg-guard').value,'220');assert.equal(el('pg-retained-bg').attrs.fill,'black');
assert.equal(el('pg-cut-rays-use').style.display,'none');
el('pg-width').value='4';el('pg-width').events.input();
el('pg-zoom').value='3';el('pg-zoom').events.input();
assert(el('pg-result').textContent.startsWith('882 '));assert.equal(el('pg-rays-use').attrs['stroke-width'],'4');
el('pg-zoom').events.change();assert(stored&&saved.modelContent.zoom===3);
el('pg-reset').events.click();assert.equal(el('pg-count').value,'1000');
assert.equal(el('pg-zoom').value,'1.45');
el('pg-count').value='484';el('pg-count').events.input();
el('pg-fit-spread').events.click();
assert(el('pg-spread-help').textContent.includes('First ray straight up; last ray straight down'));
assert.equal(JSON.parse(stored).spread,180);assert.equal(JSON.parse(stored).rotation,0);
el('pg-count').value='800';el('pg-count').events.input();
assert(el('pg-spread-help').textContent.includes('First ray straight up; last ray straight down'));
el('pg-rotation').value='10';el('pg-rotation').events.input();el('pg-rotation').events.change();
assert.equal(saved.modelContent.rotation,10);
el('pg-spread').value='170';el('pg-spread').events.input();el('pg-spread').events.change();
assert.equal(saved.modelContent.spread,170);assert.equal(saved.modelContent.rotation,0);
el('pg-original-spread').events.click();assert.equal(JSON.parse(stored).spread,null);
el('pg-reset').events.click();assert.equal(el('pg-rotation').value,'0');
fs.writeFileSync(path.join(root,'data/gate-playground-checks.json'),JSON.stringify({status:'PASS',geometryCases:geometry,defaultFrameHits:432,unzoomedFrameHits:0,zoom3FrameHits:882,
  clipping:'All endpoints stop at the source star or outer gate boundary; frame-touch boundary included.',
  rotation:'First selected ray aligns vertically for all eight maps at minimum/full counts; rigid distances, clipping, slider, persistence and reset pass.',
  spread:'Both ends vertical across eight maps, three styles, two/full counts; known symmetric fixture, radial distances, single-point handling, count changes, persistence, original spacing and reset pass.',
  brightness:'Wedding star holes use apparent visual magnitude; equal magnitudes match, faint magnitudes stay distinct, compressed area ratio and missing-data fallback pass. Overall scale remains independent of count and zoom.',
  controls:'Catalog-count clamping regression, all three styles, independent material sizes, zoom, per-style guards, persistence and reset pass.'},null,2)+'\n');
console.log('PASS: 8 maps × 5 zooms × 3 styles; exact star/frame clipping, fixed material sizes and unified controls.');
