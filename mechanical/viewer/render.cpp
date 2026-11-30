// Deterministic depth-tested renderer of the project's saved CAD triangles.
// Input is little-endian uint32 triangle count, followed by 12 float32 values
// per triangle (three xyz vertices and RGB). No CAD or source mesh is modified.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
struct Tri {float p[9],rgb[3];};
int main(int argc,char**argv){
 if(argc!=11){std::cerr<<"mesh width height frames yaw pitch scale cx cy cz\n";return 2;}
 std::ifstream in(argv[1],std::ios::binary);uint32_t count;in.read((char*)&count,4);
 if(!in||count>3000000)return 3;std::vector<Tri> ts(count);in.read((char*)ts.data(),count*sizeof(Tri));if(!in)return 4;
 int W=atoi(argv[2]),H=atoi(argv[3]),N=atoi(argv[4]);float yaw=atof(argv[5]),pitch=atof(argv[6]),sc=atof(argv[7]);
 float center[3]={float(atof(argv[8])),float(atof(argv[9])),float(atof(argv[10]))};
 for(auto&t:ts)for(int j=0;j<9;j++)t.p[j]-=center[j%3];
 std::vector<unsigned char> image(W*H*3);std::vector<float> depth(W*H);
 for(int f=0;f<N;f++){
  float u=N==1?.5f:float(f)/(N-1),a=yaw+(u-.5f)*.24f;
  float cy=cos(a),sy=sin(a),cx=cos(pitch),sx=sin(pitch);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float sh=5*exp(-pow((x-W*.5f)/(W*.27f),2)-pow((y-H*.774f)/(H*.032f),2));
   int i=y*W+x;image[i*3]=std::lround(245-sh);image[i*3+1]=std::lround(244-sh);image[i*3+2]=std::lround(238-sh);depth[i]=-1e30f;
  }
  for(const auto&t:ts){
   float p[3][3],world[3][3];
   for(int k=0;k<3;k++){
    float x=t.p[k*3],y=t.p[k*3+1],z=t.p[k*3+2];
    world[k][0]=cy*x+sy*z;world[k][1]=sx*sy*x+cx*y-sx*cy*z;world[k][2]=-cx*sy*x+sx*y+cx*cy*z;
    p[k][0]=W*.5f+world[k][0]*sc;p[k][1]=H*.491f-world[k][1]*sc;p[k][2]=world[k][2];
   }
   int x0=std::max(0,int(floor(std::min({p[0][0],p[1][0],p[2][0]})))),x1=std::min(W-1,int(ceil(std::max({p[0][0],p[1][0],p[2][0]}))));
   int y0=std::max(int(H*.195),int(floor(std::min({p[0][1],p[1][1],p[2][1]})))),y1=std::min(int(H*.795),int(ceil(std::max({p[0][1],p[1][1],p[2][1]}))));
   if(x0>x1||y0>y1)continue;
   float den=(p[1][1]-p[2][1])*(p[0][0]-p[2][0])+(p[2][0]-p[1][0])*(p[0][1]-p[2][1]);if(fabs(den)<1e-7)continue;
   float Ux=(p[1][1]-p[2][1])/den,Uy=(p[2][0]-p[1][0])/den,Vx=(p[2][1]-p[0][1])/den,Vy=(p[0][0]-p[2][0])/den;
   float e[3],g[3],n[3];for(int j=0;j<3;j++){e[j]=world[1][j]-world[0][j];g[j]=world[2][j]-world[0][j];}
   n[0]=e[1]*g[2]-e[2]*g[1];n[1]=e[2]*g[0]-e[0]*g[2];n[2]=e[0]*g[1]-e[1]*g[0];
   float norm=sqrt(n[0]*n[0]+n[1]*n[1]+n[2]*n[2])+1e-12;
   float light=.48f+.48f*fabs((n[0]*-.35f+n[1]*.55f+n[2]*.76f)/norm);
   unsigned char col[3];for(int j=0;j<3;j++)col[j]=std::min(255.f,t.rgb[j]*255*light+5.f);
   for(int y=y0;y<=y1;y++){
    float U=Ux*(x0+.5f-p[2][0])+Uy*(y+.5f-p[2][1]);
    float V=Vx*(x0+.5f-p[2][0])+Vy*(y+.5f-p[2][1]);
    for(int x=x0;x<=x1;x++,U+=Ux,V+=Vx){
     if(U<-.00001f||V<-.00001f||U+V>1.00001f)continue;
     float z=U*p[0][2]+V*p[1][2]+(1-U-V)*p[2][2];int i=y*W+x;
     if(z>depth[i]){depth[i]=z;image[i*3]=col[0];image[i*3+1]=col[1];image[i*3+2]=col[2];}
    }
   }
  }
  for(int y=int(H*.195);y<int(H*.795);y++)for(int x=1;x<W-1;x++){
   int i=y*W+x;if(depth[i]<-1e20)continue;
   bool edge=depth[i-1]<-1e20||depth[i+1]<-1e20||depth[i-W]<-1e20||depth[i+W]<-1e20;
   bool seam=!edge&&(depth[i]-depth[i-1]>4||depth[i]-depth[i-W]>4);
   if(edge||seam)for(int c=0;c<3;c++)image[i*3+c]*=edge?.77f:.86f;
  }
  if(fwrite(image.data(),1,image.size(),stdout)!=image.size())return 5;
 }
 return 0;
}
