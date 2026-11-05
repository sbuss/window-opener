const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert');
const root=__dirname;
const data=JSON.parse(fs.readFileSync(path.join(root,'data/gate-playground.json'),'utf8'));
const model=vm.runInNewContext(fs.readFileSync(path.join(root,'gate-playground-model.js'),'utf8')+'\n({computeGatePlayground,clipGateRay})');
const clone=x=>JSON.parse(JSON.stringify(x));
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
      assert.equal(holes.rayPath,m.rayPath);assert.equal(holes.nodePath,m.nodePath);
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
const view={...data.defaults,count:484,zoom:1,rotation:0};
const original=model.computeGatePlayground(data,view);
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
assert.equal(a.frameHits,449);assert.equal(a.n,1000);
assert.equal(model.computeGatePlayground(data,{...data.defaults,zoom:1}).frameHits,0);
assert.equal(model.computeGatePlayground(data,{...data.defaults,zoom:3}).frameHits,881);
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
assert.equal(el('pg-count').value,'1000');assert(el('pg-result').textContent.startsWith('449 '));
el('pg-subject').value='nearby';el('pg-subject').events.change();
assert.equal(el('pg-count').value,'61');assert.equal(el('pg-count').max,'61');
el('pg-subject').value='wedding';el('pg-subject').events.change();
assert.equal(el('pg-count').value,'1000');assert.equal(el('pg-count').max,'2000');
el('pg-mode').value='holes';el('pg-mode').events.change();
assert.equal(el('pg-retained-bg').attrs.fill,'white');assert.equal(el('pg-hole-material').style.display,'');
assert.equal(el('pg-ray-material').style.display,'none');assert.equal(el('pg-guard').value,'0');
assert.equal(el('pg-cut-rays-use').style.display,'none');assert.equal(el('pg-width-field').hidden,true);
el('pg-mode').value='rayholes';el('pg-mode').events.change();
assert.equal(el('pg-retained-bg').attrs.fill,'white');assert.equal(el('pg-cut-rays-use').style.display,'');
assert.equal(el('pg-hole-material').style.display,'');assert.equal(el('pg-ray-material').style.display,'none');
assert.equal(el('pg-width-field').hidden,false);assert.equal(el('pg-guard').value,'220');
assert(el('pg-result').textContent.startsWith('449 of 1,000 ray cutouts'));
el('pg-width').value='8';el('pg-width').events.input();
assert.equal(el('pg-cut-rays-use').attrs['stroke-width'],'8');
el('pg-guard').value='150';el('pg-guard').events.input();el('pg-guard').events.change();
assert.equal(JSON.parse(stored).guards.rayholes,150);
el('pg-mode').value='rays';el('pg-mode').events.change();
assert.equal(el('pg-guard').value,'220');assert.equal(el('pg-retained-bg').attrs.fill,'black');
assert.equal(el('pg-cut-rays-use').style.display,'none');
el('pg-width').value='4';el('pg-width').events.input();
el('pg-zoom').value='3';el('pg-zoom').events.input();
assert(el('pg-result').textContent.startsWith('881 '));assert.equal(el('pg-rays-use').attrs['stroke-width'],'4');
el('pg-zoom').events.change();assert(stored&&saved.modelContent.zoom===3);
el('pg-reset').events.click();assert.equal(el('pg-count').value,'1000');
assert.equal(el('pg-zoom').value,'1.45');
el('pg-count').value='484';el('pg-count').events.input();
el('pg-align-vertical').events.click();
assert(el('pg-rotation-help').textContent.includes('points vertically up'));
assert(Math.abs(JSON.parse(stored).rotation+3.7661808640326346)<1e-8);
el('pg-rotation').value='10';el('pg-rotation').events.input();el('pg-rotation').events.change();
assert.equal(saved.modelContent.rotation,10);assert(el('pg-rotation-help').textContent.includes('13.8° right'));
el('pg-reset').events.click();assert.equal(el('pg-rotation').value,'0');
fs.writeFileSync(path.join(root,'data/gate-playground-checks.json'),JSON.stringify({status:'PASS',geometryCases:geometry,defaultFrameHits:449,unzoomedFrameHits:0,zoom3FrameHits:881,
  clipping:'All endpoints stop at the source star or outer gate boundary; frame-touch boundary included.',
  rotation:'First selected ray aligns vertically for all eight maps at minimum/full counts; rigid distances, clipping, slider, persistence and reset pass.',
  controls:'Catalog-count clamping regression, all three styles, independent material sizes, zoom, per-style guards, persistence and reset pass.'},null,2)+'\n');
console.log('PASS: 8 maps × 5 zooms × 3 styles; exact star/frame clipping, fixed material sizes and unified controls.');
