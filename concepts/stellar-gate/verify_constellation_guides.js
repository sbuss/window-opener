const fs=require('fs'),vm=require('vm'),assert=require('assert');
const root=__dirname,data=JSON.parse(fs.readFileSync(root+'/data/gate-playground.json','utf8'));
const api=vm.runInNewContext(fs.readFileSync(root+'/gate-playground-model.js','utf8')+fs.readFileSync(root+'/gate-sheet.js','utf8')+';({computeGatePlayground,GateSheet})',{SheetClipper:require('./vendor/clipper.js')});
const s={...data.defaults,mode:'holes',count:2000,zoom:1.1,spread:180,showConstellations:true,constellationFilter:'all'};
const on=api.computeGatePlayground(data,s),off=api.computeGatePlayground(data,{...s,showConstellations:false});
assert(on.constellationPath&&on.constellationPath.length>100,'enabled guides must draw conventional star connections');
assert.equal(off.constellationPath,'');
assert.equal(on.nodePath,off.nodePath);assert.equal(on.rayPath,off.rayPath);assert.equal(on.milkyWayPath,off.milkyWayPath);
assert.equal(JSON.stringify(api.GateSheet.base(data,on,s)),JSON.stringify(api.GateSheet.base(data,off,{...s,showConstellations:false})),'dotted guides cannot enter the steel polygon pass');
assert(on.constellationFigures.some(g=>g.id==='Ori'));
const orion=api.computeGatePlayground(data,{...s,constellationFilter:'Ori'});
assert.equal(orion.constellationFigures.length,1);assert.equal(orion.constellationFigures[0].id,'Ori');
assert(orion.constellationPath.length<on.constellationPath.length);
assert.notEqual(api.computeGatePlayground(data,{...s,timeOffset:218}).constellationPath,on.constellationPath);
assert.notEqual(api.computeGatePlayground(data,{...s,zoom:2}).constellationPath,on.constellationPath);
assert.equal(api.computeGatePlayground(data,{...s,mapId:'nearby-dense'}).constellationPath,'');
const lookup=new Map(on.points.map(p=>[p.key,p]));
for(const g of on.constellationFigures)for(const line of g.segments){
  assert(lookup.has(line.from)&&lookup.has(line.to),'a guide cannot invent an unplotted star');
  const a=lookup.get(line.from),b=lookup.get(line.to),dx=b.x-a.x,dy=b.y-a.y;
  for(const [x,y] of [line.a,line.b]){
    assert(x>=40-1e-7&&x<=860+1e-7&&y>=40-1e-7&&y<=1760+1e-7,'guides must clip inside the frame');
    assert(Math.abs((x-a.x)*dy-(y-a.y)*dx)<1e-5,'guides must follow transformed stars');
  }
}
console.log('PASS: constellation guides use selected stars, clip to the panel, follow time/zoom, filter individually and leave material paths unchanged.');
