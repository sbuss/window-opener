// Polygon operations use integer hundredths of a millimetre. Circular edges
// are polygonized to at most 0.12 mm sagitta; this is a design-study tolerance.
const GateSheet=(()=>{
  const C=SheetClipper,S=100,tol=.12;
  const pt=(x,y)=>({X:Math.round(x*S),Y:Math.round(y*S)});
  const rect=(x,y,w,h)=>[pt(x,y),pt(x+w,y),pt(x+w,y+h),pt(x,y+h)];
  function circle(x,y,r){
    if(r<=0)return [];
    const n=Math.max(16,Math.ceil(Math.PI/Math.acos(Math.max(-1,1-tol/r))));
    return Array.from({length:n},(_,i)=>pt(x+r*Math.cos(i*2*Math.PI/n),y+r*Math.sin(i*2*Math.PI/n)));
  }
  function boolean(a,b=[],op=C.ClipType.ctUnion,tree=false){
    const clip=new C.Clipper(C.Clipper.ioStrictlySimple);
    clip.AddPaths(a.filter(p=>p.length>=3),C.PolyType.ptSubject,true);
    if(b.length)clip.AddPaths(b.filter(p=>p.length>=3),C.PolyType.ptClip,true);
    const out=tree?new C.PolyTree():[];
    clip.Execute(op,out,C.PolyFillType.pftNonZero,C.PolyFillType.pftNonZero);
    return out;
  }
  const union=a=>boolean(a),diff=(a,b)=>boolean(a,b,C.ClipType.ctDifference),intersect=(a,b)=>boolean(a,b,C.ClipType.ctIntersection);
  function offset(paths,amount,open=false){
    if(!paths.length)return [];
    const o=new C.ClipperOffset(2,tol*S),out=[];
    o.AddPaths(paths,C.JoinType.jtRound,open?C.EndType.etOpenRound:C.EndType.etClosedPolygon);
    o.Execute(out,amount*S);return out;
  }
  function segment(a,b,width){
    const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);
    if(l<1e-8)return [];
    const nx=-dy*width/(2*l),ny=dx*width/(2*l);
    return [pt(a[0]+nx,a[1]+ny),pt(a[0]-nx,a[1]-ny),pt(b[0]-nx,b[1]-ny),pt(b[0]+nx,b[1]+ny)];
  }
  function components(paths){
    const tree=boolean(paths,[],C.ClipType.ctUnion,true),out=[];
    function walk(node){
      for(const child of node.Childs()){
        if(!child.IsHole())out.push({outer:child.Contour(),paths:[child.Contour(),...child.Childs().filter(c=>c.IsHole()).map(c=>c.Contour())]});
        walk(child);
      }
    }
    walk(tree);return out;
  }
  const area=paths=>Math.abs(paths.reduce((a,p)=>a+C.Clipper.Area(p),0))/(S*S);
  // Offset round trips can leave sub-tolerance numerical core specks. This
  // simplification is applied only to the width audit, never to steel-piece
  // counting. Every separate piece of actual steel still counts.
  const auditCore=(material,minWeb)=>C.Clipper.CleanPolygons(offset(material,-minWeb/2),tol*S).filter(p=>p.length>=3&&Math.abs(C.Clipper.Area(p))>=tol*tol*S*S);
  function path(paths){
    return paths.map(p=>'M'+p.map(v=>(v.X/S)+' '+(v.Y/S)).join('L')+'Z').join('');
  }
  function base(data,model,state,minWeb=0){
    const d=data.dimensions,[ox,oy]=d.origin,W=d.width,H=d.height,f=d.frame;
    const outer=[rect(0,0,W,H)],frame=diff(outer,[rect(f,f,W-2*f,H-2*f)]);
    const guard=model.guard>0?[circle(ox,oy,model.guard)]:[];
    const shapes=[];
    for(const p of model.points){
      if(state.mode!=='holes'){
        const width=state.mode==='rays'&&minWeb?Math.max(model.width,minWeb+2):model.width;
        const dx=p.tip[0]-ox,dy=p.tip[1]-oy,l=Math.hypot(dx,dy);
        // The solid handle guard already covers this portion. Avoid the
        // enormous coincident intersection at the common origin.
        const start=Math.max(0,model.guard-width);
        if(l>start)shapes.push(segment([ox+dx*start/l,oy+dy*start/l],p.tip,width));
      }
      if(p.x+p.r>=0&&p.x-p.r<=W&&p.y+p.r>=0&&p.y-p.r<=H&&Math.hypot(p.x-ox,p.y-oy)+p.r>model.guard)shapes.push(circle(p.x,p.y,p.r));
    }
    for(const p of model.milkyWayPoints||[])shapes.push(circle(p.x,p.y,p.r));
    let material;
    if(state.mode==='rays')material=union([...shapes,...frame,...guard,rect(0,0,80,H)]);
    else{
      const cuts=intersect(union(shapes),[rect(f,f,W-2*f,H-2*f)]);
      material=union([...diff(outer,cuts),...guard]);
    }
    const connectionCuts=[];
    for(const c of model.constellationCuts||[]){
      const r=c.width/2;
      connectionCuts.push(circle(...c.a,r),circle(...c.b,r));
      if(Math.hypot(c.a[0]-c.b[0],c.a[1]-c.b[1])>1e-8)connectionCuts.push(segment(c.a,c.b,c.width));
    }
    if(connectionCuts.length){
      const cuts=intersect(union(connectionCuts),[rect(f,f,W-2*f,H-2*f)]);
      material=union([...diff(material,cuts),...guard]);
    }
    return {material:intersect(material,outer),outer,frame,guard};
  }
  // Join each eroded-core island to the growing connected component by a short
  // local tab. Core tabs are widened on reconstruction to the chosen width.
  function joinCores(core,width){
    const parts=components(core);
    if(parts.length<2)return {core,links:[]};
    parts.sort((a,b)=>area(b.paths)-area(a.paths));
    const anchor=parts.shift(),links=[],tabs=[];
    function edges(paths){
      const segs=paths.flatMap(p=>p.map((v,i)=>[v,p[(i+1)%p.length]]));
      function tree(items){
        const box={minX:Infinity,minY:Infinity,maxX:-Infinity,maxY:-Infinity};
        for(const e of items)for(const p of e){box.minX=Math.min(box.minX,p.X);box.minY=Math.min(box.minY,p.Y);box.maxX=Math.max(box.maxX,p.X);box.maxY=Math.max(box.maxY,p.Y);}
        if(items.length<=8)return {...box,items};
        const axis=box.maxX-box.minX>box.maxY-box.minY?'X':'Y';
        items.sort((a,b)=>(a[0][axis]+a[1][axis])-(b[0][axis]+b[1][axis]));
        const mid=Math.floor(items.length/2);
        return {...box,left:tree(items.slice(0,mid)),right:tree(items.slice(mid))};
      }
      return tree(segs);
    }
    function nearest(part,tree,prior=null){
      let best=prior||{distance:Infinity};
      const bound=(a,t)=>Math.max(t.minX-a.X,0,a.X-t.maxX)**2+Math.max(t.minY-a.Y,0,a.Y-t.maxY)**2;
      function visit(a,node){
        if(bound(a,node)>=best.distance)return;
        if(!node.items){
          let first=node.left,second=node.right;
          if(bound(a,first)>bound(a,second))[first,second]=[second,first];
          visit(a,first);visit(a,second);return;
        }
        for(const [v,w] of node.items){
          const dx=w.X-v.X,dy=w.Y-v.Y,den=dx*dx+dy*dy;
          const t=den?Math.max(0,Math.min(1,((a.X-v.X)*dx+(a.Y-v.Y)*dy)/den)):0;
          const b={X:Math.round(v.X+t*dx),Y:Math.round(v.Y+t*dy)};
          const distance=(a.X-b.X)**2+(a.Y-b.Y)**2;
          if(distance<best.distance)best={distance,a,b};
        }
      }
      // Sampling only selects tab locations, never the topology audit.
      const stride=Math.max(1,Math.ceil(part.outer.length/160));
      for(let i=0;i<part.outer.length;i+=stride){
        visit(part.outer[i],tree);
      }
      return best;
    }
    const firstEdges=edges(anchor.paths);
    for(const p of parts)p.nearest=nearest(p,firstEdges);
    while(parts.length){
      parts.sort((a,b)=>a.nearest.distance-b.nearest.distance);
      const p=parts.shift(),{a,b}=p.nearest;
      const tab=offset([[a,b]],width/2,true);
      tabs.push(...tab);links.push([[a.X/S,a.Y/S],[b.X/S,b.Y/S]]);
      const newEdges=edges([...p.paths,...tab]);
      for(const q of parts)q.nearest=nearest(q,newEdges,q.nearest);
    }
    return {core:union([...core,...tabs]),links};
  }
  function reinforce(data,model,state){
    if(!state.supports)return null;
    const width=Math.max(6,Math.min(24,Number(state.bridgeWidth)||10));
    const minWeb=Math.max(2,Math.min(width-3,Number(state.minWeb)||3));
    const spacing=Math.max(60,Math.min(240,Number(state.supportSpacing)||120));
    const raw=base(data,model,state),prepared=state.mode==='rays'?base(data,model,state,minWeb):raw;
    const before=components(raw.material).length;
    const [ox,oy]=data.dimensions.origin;
    const W=data.dimensions.width,H=data.dimensions.height;
    const limit=Math.max(...[[0,0],[0,H],[W,0],[W,H]].map(p=>Math.hypot(p[0]-ox,p[1]-oy)))+width;
    const rings=[];let ringCount=0;
    for(let r=Math.max(model.guard,40)+spacing;r<limit;r+=spacing){
      rings.push(...diff([circle(ox,oy,r+width/2)],[circle(ox,oy,r-width/2)]));ringCount++;
    }
    const ribbed=intersect(union([...prepared.material,...rings]),raw.outer);
    // Opening removes fragile slivers and necks that cannot retain a core
    // at the selected minimum width. The surviving pieces are then bridged.
    // 1 mm extra diameter provides clearance for polygon approximation and
    // integer-offset round trips; the audit still uses the requested width.
    const radius=minWeb/2+.5;
    let core=offset(ribbed,-radius);
    const cleanupArea=Math.max(0,area(ribbed)-area(offset(core,radius)));
    const initialCorePieces=components(core).length,links=[];
    const joined=joinCores(core,Math.max(2,width-2*radius));core=joined.core;links.push(...joined.links);
    let material=intersect(union([...offset(core,radius),...raw.frame,...raw.guard]),raw.outer);
    // Audit the actual final outline, including nested solid islands. Repair
    // once more if integer rounding/offsetting introduced another core split.
    for(let i=0;i<2;i++){
      const audited=auditCore(material,minWeb);
      if(components(audited).length<=1)break;
      const repair=joinCores(audited,Math.max(2,width-minWeb));
      links.push(...repair.links);
      const repairTabs=repair.links.flatMap(([a,b])=>offset([[pt(...a),pt(...b)]],width/2,true));
      material=intersect(union([...material,...repairTabs]),raw.outer);
    }
    const pieces=components(material).length,corePieces=components(auditCore(material,minWeb)).length;
    const tabs=links.flatMap(([a,b])=>offset([[pt(...a),pt(...b)]],width/2,true));
    return {materialPath:path(material),supportPath:path([...rings,...tabs]),
      piecesBefore:before,pieces,corePieces,initialCorePieces,tabs:links.length,rings:ringCount,
      bridgeWidth:width,minWeb,spacing,cleanupArea,
      steelArea:area(material),ok:pieces===1&&corePieces===1,
      tolerance:tol,coreSpeckAreaThreshold:tol*tol,thicknessAssumed:3,links};
  }
  return {reinforce,base,components,area,path,offset,union,diff,intersect,rect,circle,joinCores,auditCore};
})();
