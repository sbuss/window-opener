function clipGateRay(ox,oy,x,y,width,height){
  const dx=x-ox,dy=y-oy;
  let t=1;
  if(dx>0)t=Math.min(t,(width-ox)/dx);else if(dx<0)t=Math.min(t,-ox/dx);
  if(dy>0)t=Math.min(t,(height-oy)/dy);else if(dy<0)t=Math.min(t,-oy/dy);
  return [ox+t*dx,oy+t*dy];
}
function gateCirclePath(x,y,r){
  const f=v=>Number(v.toFixed(4));
  return `M${f(x+r)} ${f(y)}a${f(r)} ${f(r)} 0 1 0 ${f(-2*r)} 0a${f(r)} ${f(r)} 0 1 0 ${f(2*r)} 0`;
}
function gateBrightnessHoleRadius(magnitude){
  // Apparent flux relative to V=0 is 10^(-0.4*m). Compress its
  // dynamic range by a square root, then map area above a 1.5 mm
  // radius floor to that value. Overall hole scale is applied later.
  return Math.sqrt(1.5**2+8**2*10**(-.2*magnitude));
}
function computeGatePlayground(data,state){
  const map=data.maps.find(m=>m.id===state.mapId)||data.maps[0];
  const n=Math.max(1,Math.min(map.points.length,Math.round(Number(state.count)||map.defaultCount)));
  const zoom=Math.max(.5,Math.min(3,Number(state.zoom)||1));
  const size=Math.max(.5,Math.min(2.5,Number(state.size)||1));
  const d=data.dimensions,[ox,oy]=d.origin;
  const rotation=Math.max(-180,Math.min(180,Number(state.rotation)||0));
  const angle=rotation*Math.PI/180,c=Math.cos(angle),s=Math.sin(angle);
  const rows=map.points.slice(0,n);
  const brightnessSizing=state.mode==='holes'&&map.subject==='wedding';
  const directions=rows.filter(p=>p[2]!==ox||p[3]!==oy).map(p=>Math.atan2(p[2]-ox,oy-p[3])*180/Math.PI);
  const startAngle=directions.length?Math.min(...directions):0;
  const endAngle=directions.length?Math.max(...directions):0;
  const nativeSpan=endAngle-startAngle;
  const fitted=Number.isFinite(state.spread)&&nativeSpan>1e-8;
  const spread=fitted?Math.max(90,Math.min(210,state.spread)):nativeSpan;
  function transform(sx,sy){
    let dx=sx-ox,dy=sy-oy;
    if(fitted){
      const radius=Math.hypot(dx,dy);
      const theta=((180-spread)/2+(Math.atan2(dx,-dy)*180/Math.PI-startAngle)*spread/nativeSpan)*Math.PI/180;
      dx=radius*Math.sin(theta);dy=-radius*Math.cos(theta);
    }
    return [ox+zoom*(dx*c-dy*s),oy+zoom*(dx*s+dy*c)];
  }
  const guard=Math.max(0,Math.min(300,Number(state.guards[state.mode])||0));
  const inside=(x,y)=>x>=d.frame&&x<=d.width-d.frame&&y>=d.frame&&y<=d.height-d.frame;
  let rayPath='',nodePath='',reviewLine='',reviewDots='',frameHits=0,visible=0,guarded=0,faintest=null;
  const points=[];
  for(const row of rows){
    const [key,name,sx,sy,sr,mag]=row;
    const [x,y]=transform(sx,sy);
    const r=(brightnessSizing&&Number.isFinite(mag)?gateBrightnessHoleRadius(mag):sr)*size;
    const tip=clipGateRay(ox,oy,x,y,d.width,d.height);
    const contact=x<=d.frame||x>=d.width-d.frame||y<=d.frame||y>=d.height-d.frame;
    if(contact)frameHits++;
    if(inside(x,y)){visible++;if(Math.hypot(x-ox,y-oy)<guard)guarded++;}
    if(mag!==null)faintest=faintest===null?mag:Math.max(faintest,mag);
    rayPath+=`M${ox} ${oy}L${Number(tip[0].toFixed(4))} ${Number(tip[1].toFixed(4))}`;
    if(x+r>=0&&x-r<=d.width&&y+r>=0&&y-r<=d.height)nodePath+=gateCirclePath(x,y,r);
    const hip=key.startsWith('hip-')?Number(key.slice(4)):null;
    const selected=state.highlight==='Rigel'?key==='hip-24436':(data.groups[state.highlight]||[]).includes(hip);
    if(selected){
      if(state.mode!=='holes'&&state.highlight==='Rigel')reviewLine+=`M${ox} ${oy}L${Number(tip[0].toFixed(4))} ${Number(tip[1].toFixed(4))}`;
      if(inside(x,y))reviewDots+=gateCirclePath(x,y,r+2);
    }
    points.push({key,name,x,y,r,tip,frameContact:contact,inside:inside(x,y)});
  }
  const background=data.milkyWay,layer=background&&background.layers[map.milkyWayLayer];
  const milkyWayEligible=Boolean(brightnessSizing&&layer);
  const milkyWayEnabled=milkyWayEligible&&state.milkyWay!==false;
  const milkyWayDensity=Number.isFinite(state.milkyWayDensity)?Math.max(0,Math.min(100,state.milkyWayDensity)):60;
  const milkyWayPoints=[];let milkyWayPath='';
  if(milkyWayEnabled&&milkyWayDensity>0){
    const target=Math.round(background.selection.max_visible_background*milkyWayDensity/100);
    const r=background.selection.hole_diameter_mm/2,gap=Math.max(2,Number(state.minWeb)||3);
    const grid=new Map(),cell=24;let maxRadius=r;
    function add(p){
      const key=Math.floor(p.x/cell)+','+Math.floor(p.y/cell);
      if(!grid.has(key))grid.set(key,[]);grid.get(key).push(p);maxRadius=Math.max(maxRadius,p.r);
    }
    points.forEach(add);
    for(const [key,sx,sy] of layer){
      const [x,y]=transform(sx,sy);
      if(x-r<d.frame||x+r>d.width-d.frame||y-r<d.frame||y+r>d.height-d.frame||Math.hypot(x-ox,y-oy)<guard+r)continue;
      const gx=Math.floor(x/cell),gy=Math.floor(y/cell),reach=Math.ceil((r+maxRadius+gap)/cell);
      let clear=true;
      for(let a=gx-reach;a<=gx+reach&&clear;a++)for(let b=gy-reach;b<=gy+reach&&clear;b++){
        for(const p of grid.get(a+','+b)||[])if(Math.hypot(x-p.x,y-p.y)<r+p.r+gap){clear=false;break;}
      }
      if(!clear)continue;
      const p={key,x,y,r};milkyWayPoints.push(p);add(p);milkyWayPath+=gateCirclePath(x,y,r);
      if(milkyWayPoints.length>=target)break;
    }
  }
  return {map,n,zoom,rotation,startAngle,endAngle,nativeSpan,spread,fitted,brightnessSizing,
    milkyWayEligible,milkyWayEnabled,milkyWayDensity,milkyWayPoints,milkyWayPath,milkyWayCount:milkyWayPoints.length,
    guard,rayPath,nodePath,reviewLine,reviewDots,frameHits,free:n-frameHits,
    visible,guarded,faintest,points,width:Math.max(2,Math.min(12,Number(state.width)||4))};
}
