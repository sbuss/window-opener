const fs=require('fs'),vm=require('vm'),assert=require('assert');
const root=__dirname,data=JSON.parse(fs.readFileSync(root+'/data/gate-playground.json','utf8'));
const api=vm.runInNewContext(fs.readFileSync(root+'/gate-playground-model.js','utf8')+fs.readFileSync(root+'/gate-sheet.js','utf8')+';({computeGatePlayground,GateSheet})',{SheetClipper:require('./vendor/clipper.js')});
const s={...data.defaults,mode:'holes',count:2000,zoom:1.1,spread:180,showConstellations:true,constellationFilter:'all'};
const on=api.computeGatePlayground(data,s),off=api.computeGatePlayground(data,{...s,showConstellations:false});
assert(on.constellationPath&&on.constellationPath.length>100,'enabled guides must draw conventional star connections');
assert.equal(off.constellationPath,'');
assert.equal(on.nodePath,off.nodePath);assert.equal(on.rayPath,off.rayPath);assert.equal(on.milkyWayPath,off.milkyWayPath);
assert(on.constellationCuts&&on.constellationCuts.length>0,'constellation connections must be real cutout shapes');
const baseOn=api.GateSheet.base(data,on,s),baseOff=api.GateSheet.base(data,off,{...s,showConstellations:false});
assert(api.GateSheet.area(baseOn.material)<api.GateSheet.area(baseOff.material),'connection holes must remove steel');
const dots=api.computeGatePlayground(data,{...s,constellationLength:0});
assert(dots.constellationCuts.length&&dots.constellationCuts.every(c=>Math.hypot(c.b[0]-c.a[0],c.b[1]-c.a[1])<1e-8),'zero length produces round holes');
const zoomed=api.computeGatePlayground(data,{...s,zoom:2});
assert(zoomed.constellationCuts.every(c=>c.width===on.constellationWidth&&Math.abs(Math.hypot(c.b[0]-c.a[0],c.b[1]-c.a[1])-(Math.max(on.constellationWidth,on.constellationLength)-on.constellationWidth))<1e-7),'zoom must preserve physical cut dimensions');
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
console.log('PASS: physical constellation cuts remove steel, support dots/dashes, preserve width/length under zoom and follow selected transformed stars.');
