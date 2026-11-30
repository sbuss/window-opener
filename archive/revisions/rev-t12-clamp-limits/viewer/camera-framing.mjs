// Fit only on an explicit view change. Orbit keeps the same world target/scale.
const rotate=([x,y,z],ay,ax)=>{
  const u=Math.cos(ay)*x+Math.sin(ay)*z,d=-Math.sin(ay)*x+Math.cos(ay)*z;
  return [u,Math.cos(ax)*y-Math.sin(ax)*d,Math.sin(ax)*y+Math.cos(ax)*d];
};
export function createFraming(){
  let target=[0,0,0],height=1;
  return {
    fit(points,ay,ax,width,viewportHeight){
      const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
      for(const p of points)for(let i=0;i<3;i++){lo[i]=Math.min(lo[i],p[i]);hi[i]=Math.max(hi[i],p[i]);}
      target=lo.map((v,i)=>(v+hi[i])/2);
      const extent=[0,0];
      for(const p of points){
        const q=rotate(p.map((v,i)=>v-target[i]),ay,ax);
        for(let i=0;i<2;i++)extent[i]=Math.max(extent[i],Math.abs(q[i])*2);
      }
      height=Math.max(extent[1]*viewportHeight/Math.max(1,viewportHeight-75),
        extent[0]*viewportHeight/Math.max(1,width-65),1);
    },
    project(ay,ax,width,viewportHeight,zoom){
      const halfHeight=height/2/zoom;
      return {halfHeight,halfWidth:halfHeight*width/viewportHeight,
        center:rotate(target,ay,ax),scale:viewportHeight/height*zoom};
    },
    target:()=>target.slice(),
  };
}
