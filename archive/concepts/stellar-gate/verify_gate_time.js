// A time change must move actual sky positions, not rotate the gate artwork.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const root=__dirname,data=JSON.parse(fs.readFileSync(root+'/data/gate-playground.json','utf8'));
const api=vm.runInNewContext(fs.readFileSync(root+'/gate-playground-model.js','utf8')+'\n({computeGatePlayground,gateSkyProject})');
const state={...data.defaults,mode:'holes',count:2000,spread:null,zoom:1.1};
assert.equal(data.defaults.timeOffset,-22,'official wedding time is 22 minutes before the retained 6 p.m. coordinate reference');
const base=api.computeGatePlayground(data,state);
const later=api.computeGatePlayground(data,{...state,timeOffset:218});
assert.equal(new Date(Date.parse(data.timeSky.utc)+base.timeOffset*60000).toISOString(),'2024-04-28T00:38:00.000Z');
assert.notEqual(base.nodePath,api.computeGatePlayground(data,{...state,timeOffset:0}).nodePath,'official time must update the sky, not just the label');
assert.notEqual(later.nodePath,base.nodePath,'four hours later must show a different sky');
assert.notEqual(later.milkyWayPath,base.milkyWayPath,'Milky Way must move with the sky');
assert.equal(api.computeGatePlayground(data,{...state,timeOffset:-22}).nodePath,base.nodePath,'returning to wedding time restores the official sky');
// Hand-derived equatorial observer: a zenith star moves west after three
// sidereal hours, and a star 30 degrees below the eastern horizon rises.
const equator={latitude_deg:0,lmst_hours:0};
const zenith=['z','zenith',1,0,0,0];
const atNoon=api.gateSkyProject(zenith,equator,0,'full');
assert.equal(atNoon.x,465);assert.equal(atNoon.y,900);assert.equal(atNoon.altitude,90);
const west=api.gateSkyProject(zenith,equator,180/1.0027379,'full');
assert(Math.abs(west.x-618.259018078)<1e-6);assert(Math.abs(west.altitude-45)<1e-8);
assert.equal(api.gateSkyProject(zenith,equator,720/1.0027379,'full'),null);
const rising=['r','rising',-.5,Math.sqrt(3)/2,0,0];
assert.equal(api.gateSkyProject(rising,equator,0,'full'),null);
assert(Math.abs(api.gateSkyProject(rising,equator,240/1.0027379,'full').altitude-30)<1e-8);
// Projection at zero must agree with saved, independently Python-generated
// wedding charts for actual stars, including the nonlinear fan projection.
const lookup=new Map(data.timeSky.foreground.map(r=>[r[0],r]));
for(const map of data.maps.filter(m=>m.subject==='wedding')){
  let checked=0;
  for(const row of map.points){
    const source=lookup.get(row[0]);if(!source)continue;
    const p=api.gateSkyProject(source,data.timeSky,0,map.milkyWayLayer);
    assert(p&&Math.hypot(p.x-row[2],p.y-row[3])<.0001,map.id+' wedding projection mismatch');
    if(++checked===20)break;
  }
  assert.equal(checked,20);
  for(const timeOffset of [-742,-262,218,698]){
    const moved=api.computeGatePlayground(data,{...state,mapId:map.id,timeOffset});
    assert(moved.points.length&&moved.points.every(p=>Number.isFinite(p.x)&&Number.isFinite(p.y)));
    assert.equal(moved.timeOffset,timeOffset);
  }
}
const nearby={...state,mapId:'nearby-dense'};
assert.equal(api.computeGatePlayground(data,{...nearby,timeOffset:240}).nodePath,api.computeGatePlayground(data,nearby).nodePath);
console.log('PASS: wedding clock changes both sky layers and restores the wedding view.');
