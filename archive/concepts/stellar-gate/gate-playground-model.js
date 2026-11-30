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
function gateSlotPath(a,b,width){
  const dx=b[0]-a[0],dy=b[1]-a[1],length=Math.hypot(dx,dy),r=width/2;
  if(length<1e-8)return gateCirclePath(a[0],a[1],r);
  const nx=-dy/length*r,ny=dx/length*r,f=v=>Number(v.toFixed(4));
  return `M${f(a[0]+nx)} ${f(a[1]+ny)}L${f(b[0]+nx)} ${f(b[1]+ny)}a${f(r)} ${f(r)} 0 0 0 ${f(-2*nx)} ${f(-2*ny)}L${f(a[0]-nx)} ${f(a[1]-ny)}a${f(r)} ${f(r)} 0 0 0 ${f(2*nx)} ${f(2*ny)}Z`;
}
function gateBrightnessHoleRadius(magnitude){
  // Apparent flux relative to V=0 is 10^(-0.4*m). Compress its
  // dynamic range by a square root, then map area above a 1.5 mm
  // radius floor to that value. Overall hole scale is applied later.
  return Math.sqrt(1.5**2+8**2*10**(-.2*magnitude));
}
function gateTimeOffset(value,anchor=0){return Number.isFinite(value)?Math.max(anchor-720,Math.min(anchor+720,Math.round(value))):anchor;}
function gateSkyProjector(sky,minutes,kind){
  const rad=Math.PI/180,delta=minutes/60*15*1.0027379*rad;
  const c=Math.cos(delta),s=Math.sin(delta),lst=sky.lmst_hours*15*rad,phi=sky.latitude_deg*rad;
  const cl=Math.cos(lst),sl=Math.sin(lst),cp=Math.cos(phi),sp=Math.sin(phi);
  const w=sky.window,cr=w?Math.cos(w.rotation_rad):0,sr=w?Math.sin(w.rotation_rad):0;
  const roll=sky.fan_roll_deg*rad,rc=Math.cos(roll),rs=Math.sin(roll);
  return row=>{
  const [key,name,vx,vy,vz,mag]=row;
  // Express today's direction in the wedding-time equatorial reference:
  // rotating around the pole keeps the projection fixed to the local sky.
  const x=vx*c+vy*s,y=vy*c-vx*s,z=vz;
  const meridian=x*cl+y*sl;
  const east=-x*sl+y*cl;
  const north=z*cp-meridian*sp;
  const up=z*sp+meridian*cp;
  if(up<=0)return null;
  let px,py;
  if(kind==='window'){
    const dot=a=>a[0]*x+a[1]*y+a[2]*z;
    const denominator=1+dot(w.center_equatorial_of_date);
    if(denominator<1e-8)return null;
    const a=dot(w.east)/denominator,b=dot(w.north)/denominator;
    px=w.center_mm[0]+w.scale_mm*(a*cr-b*sr);py=w.center_mm[1]-w.scale_mm*(a*sr+b*cr);
  }else{
    // Stereographic zenith disk; tan(zenith_distance/2) components.
    const wx=-east/(1+up),wy=north/(1+up);
    if(kind==='full'){px=465+370*wx;py=900-370*wy;}
    else{
      // Existing conformal disk -> half-disk fan, with its original roll.
      const wr=wx*rc-wy*rs,wi=wx*rs+wy*rc;
      const den=(1-wr)**2+wi**2;
      if(den<1e-16)return null;
      const tr=2*wi/den,ti=-(1-wr*wr-wi*wi)/den,tabs=Math.hypot(tr,ti);
      const mr=Math.sqrt(Math.max(0,(tabs+tr)/2)),mi=-Math.sqrt(Math.max(0,(tabs-tr)/2));
      const md=(mr+1)**2+mi*mi;
      px=80+760*(-2*mi/md);py=900-760*((mr*mr+mi*mi-1)/md);
    }
  }
  return {key,name,x:px,y:py,mag,altitude:Math.asin(Math.max(-1,Math.min(1,up)))/rad};
  };
}
function gateSkyProject(row,sky,minutes,kind){return gateSkyProjector(sky,minutes,kind)(row);}
function gateTimeRows(data,map,minutes){
  const sky=data.timeSky,kind=map.milkyWayLayer;
  const project=gateSkyProjector(sky,minutes,kind);
  const rows=[],bright=map.id.includes('bright'),limit=map.points.length;
  for(const row of sky.foreground){
    if(bright&&row[5]>4.5)break;
    const p=project(row);if(!p)continue;
    if(map.id==='wedding-window'){
      const [left,top,right,bottom]=sky.window_bounds_mm;
      if(p.x<=left||p.x>=right||p.y<=top||p.y>=bottom)continue;
    }
    const radius=bright?Math.max(3,5.4-1.25*p.mag):Math.max(2.4,Math.min(8,7-1.2*p.mag));
    rows.push([p.key,p.name,p.x,p.y,radius,p.mag]);if(rows.length>=limit)break;
  }
  return rows;
}
function gateConstellationGuides(data,state,points,map){
  const figures=[],cuts=[];let path='',cutPath='';
  const width=Math.max(2.5,Math.min(10,Number(state.constellationWidth)||4));
  const dashLength=Number.isFinite(state.constellationLength)?Math.max(0,Math.min(24,state.constellationLength)):8;
  const gap=Math.max(4,Math.min(30,Number(state.constellationGap)||12));
  if(!state.showConstellations||map.subject!=='wedding'||!data.constellations)return {path,figures,cuts,cutPath,width,dashLength,gap};
  const stars=new Map(points.map(p=>[p.key,p])),d=data.dimensions;
  const f=v=>Number(v.toFixed(4));
  for(const group of data.constellations.groups){
    if(state.constellationFilter&&state.constellationFilter!=='all'&&state.constellationFilter!==group.id)continue;
    const segments=[];let figurePath='';
    for(const [hipA,hipB] of group.segments){
      const a=stars.get('hip-'+hipA),b=stars.get('hip-'+hipB);if(!a||!b)continue;
      const dx=b.x-a.x,dy=b.y-a.y,length=Math.hypot(dx,dy);
      const clearance=Math.max(3,Number(state.minWeb)||3)+width/2;
      let lo=(a.r+clearance)/length,hi=1-(b.r+clearance)/length;if(!Number.isFinite(lo)||lo>=hi)continue;
      // Liang-Barsky clipping: annotate only inside the steel perimeter.
      let valid=true;
      for(const [p,q] of [[-dx,a.x-d.frame],[dx,d.width-d.frame-a.x],[-dy,a.y-d.frame],[dy,d.height-d.frame-a.y]]){
        if(Math.abs(p)<1e-12){if(q<0){valid=false;break;}continue;}
        const t=q/p;if(p<0)lo=Math.max(lo,t);else hi=Math.min(hi,t);
        if(lo>=hi){valid=false;break;}
      }
      if(!valid)continue;
      const start=[a.x+lo*dx,a.y+lo*dy],end=[a.x+hi*dx,a.y+hi*dy];
      figurePath+=`M${f(start[0])} ${f(start[1])}L${f(end[0])} ${f(end[1])}`;
      segments.push({from:a.key,to:b.key,a:start,b:end});
      const span=(hi-lo)*length,total=Math.max(width,dashLength),count=Math.floor((span+gap)/(total+gap));
      if(count>0){
        const occupied=count*total+(count-1)*gap,padding=(span-occupied)/2,ux=dx/length,uy=dy/length;
        for(let i=0;i<count;i++){
          const offset=padding+i*(total+gap)+width/2,centerLength=total-width;
          const ca=[start[0]+ux*offset,start[1]+uy*offset],cb=[ca[0]+ux*centerLength,ca[1]+uy*centerLength];
          cuts.push({a:ca,b:cb,width,from:a.key,to:b.key});cutPath+=gateSlotPath(ca,cb,width);
        }
      }
    }
    if(segments.length){figures.push({id:group.id,name:group.name,path:figurePath,segments});path+=figurePath;}
  }
  return {path,figures,cuts,cutPath,width,dashLength,gap};
}
function computeGatePlayground(data,state){
  const map=data.maps.find(m=>m.id===state.mapId)||data.maps[0];
  const timeEligible=map.subject==='wedding'&&Boolean(data.timeSky)&&Boolean(map.milkyWayLayer);
  const timeOffset=timeEligible?gateTimeOffset(state.timeOffset,data.wedding?data.wedding.reference_offset_minutes:0):0;
  const timePoints=timeOffset!==0?gateTimeRows(data,map,timeOffset):map.points;
  const requestedCount=Math.max(1,Math.min(map.points.length,Math.round(Number(state.count)||map.defaultCount)));
  const n=Math.min(timePoints.length,requestedCount);
  const zoom=Math.max(.5,Math.min(3,Number(state.zoom)||1));
  const size=Math.max(.5,Math.min(2.5,Number(state.size)||1));
  const d=data.dimensions,[ox,oy]=d.origin;
  const rotation=Math.max(-180,Math.min(180,Number(state.rotation)||0));
  const angle=rotation*Math.PI/180,c=Math.cos(angle),s=Math.sin(angle);
  const rows=timePoints.slice(0,n);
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
  const background=data.milkyWay;
  let layer=background&&background.layers[map.milkyWayLayer];
  if(timeOffset!==0&&layer&&brightnessSizing&&state.milkyWay!==false){
    // Keep the original candidate order where possible for smooth scrubbing;
    // add stars that were below the wedding-time horizon as they rise.
    const byKey=new Map(data.timeSky.background.map(p=>[p[0],p]));
    const ordered=layer.map(p=>byKey.get(p[0])).filter(Boolean),seen=new Set(ordered.map(p=>p[0]));
    for(const row of data.timeSky.background)if(!seen.has(row[0]))ordered.push(row);
    layer=[];
    const project=gateSkyProjector(data.timeSky,timeOffset,map.milkyWayLayer);
    for(const row of ordered){const p=project(row);if(p)layer.push([p.key,p.x,p.y]);}
  }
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
  const guides=gateConstellationGuides(data,state,points,map);
  return {map,n,requestedCount,timeEligible,timeOffset,zoom,rotation,startAngle,endAngle,nativeSpan,spread,fitted,brightnessSizing,
    constellationPath:guides.path,constellationFigures:guides.figures,
    constellationCuts:guides.cuts,constellationCutPath:guides.cutPath,constellationWidth:guides.width,constellationLength:guides.dashLength,constellationGap:guides.gap,
    milkyWayEligible,milkyWayEnabled,milkyWayDensity,milkyWayPoints,milkyWayPath,milkyWayCount:milkyWayPoints.length,
    guard,rayPath,nodePath,reviewLine,reviewDots,frameHits,free:n-frameHits,
    visible,guarded,faintest,points,width:Math.max(2,Math.min(12,Number(state.width)||4))};
}
