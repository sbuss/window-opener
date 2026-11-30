"""Standalone review: real CAD tessellation, depth-tested renders, field dimensions."""
from pathlib import Path
import json, math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parent
M=json.loads((ROOT/'output/model_mesh.json').read_text());report=json.loads((ROOT/'output/verification.json').read_text())
font='/System/Library/Fonts/Supplemental/Arial.ttf'
f1=ImageFont.truetype(font,37);f2=ImageFont.truetype(font,22);f3=ImageFont.truetype(font,18)
def render(parts,w,h,ay=.65,ax=-.45):
 cy,sy,cx,sx=math.cos(ay),math.sin(ay),math.cos(ax),math.sin(ax)
 rot=np.array([[cy,0,sy],[sx*sy,cx,-sx*cy],[-cx*sy,sx,cx*cy]])
 data=[(m,np.array(m['vertices'])@rot.T) for m in parts]
 allv=np.concatenate([v for _,v in data]);lo=allv.min(0);hi=allv.max(0);mid=(lo+hi)/2
 sc=min((w-40)/(hi[0]-lo[0]),(h-40)/(hi[1]-lo[1]))
 rgb=np.full((h,w,3),[245,244,238],dtype=np.uint8);dep=np.full((h,w),-np.inf)
 for m,v in data:
  v[:,0]=(v[:,0]-mid[0])*sc+w/2;v[:,1]=h/2-(v[:,1]-mid[1])*sc
  for face in m['faces']:
   a,b,c=v[face];xmin=max(0,int(min(a[0],b[0],c[0])));xmax=min(w-1,int(max(a[0],b[0],c[0]))+1);ymin=max(0,int(min(a[1],b[1],c[1])));ymax=min(h-1,int(max(a[1],b[1],c[1]))+1)
   if xmin>xmax or ymin>ymax:continue
   den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
   if abs(den)<1e-8:continue
   yy,xx=np.mgrid[ymin:ymax+1,xmin:xmax+1];xx=xx+.5;yy=yy+.5
   u=((b[1]-c[1])*(xx-c[0])+(c[0]-b[0])*(yy-c[1]))/den
   vv=((c[1]-a[1])*(xx-c[0])+(a[0]-c[0])*(yy-c[1]))/den
   ww=1-u-vv;z=u*a[2]+vv*b[2]+ww*c[2]
   ds=dep[ymin:ymax+1,xmin:xmax+1];mask=(u>=0)&(vv>=0)&(ww>=0)&(z>ds)
   n=np.cross(b-a,c-a);n[2]*=sc;nn=np.linalg.norm(n) or 1;light=.57+.43*abs(np.dot(n/nn,[-.3,-.55,.78]))
   col=np.minimum(255,np.array(m['color'])*255*light).astype(np.uint8)
   rgb[ymin:ymax+1,xmin:xmax+1][mask]=col;ds[mask]=z[mask]
 return Image.fromarray(rgb)
# Full local environment: crop long roof/shaft only for presentation, never CAD/checks.
local=[]
for m in M:
 if m['group'] in ('keepout','access','glazing'):continue
 if m['name'].startswith('Adjacent_frame'):continue
 q=dict(m);q['vertices']=[list(v) for v in m['vertices']]
 if m['name']=='Cross_shaft':
  for v in q['vertices']:v[0]=max(-210,min(210,v[0]))
 if m['name']=='Roof_rail_envelope':
  for v in q['vertices']:v[2]=max(-250,min(240,v[2]))
 local.append(q)
im=Image.new('RGB',(1800,1200),'#f5f4ee');d=ImageDraw.Draw(im)
d.text((52,35),'REV C  /  DESIGN FROM THE MOUNT OUT',font=f1,fill='#263c43')
d.text((53,91),'Existing carrier, roof attachment and linkage now constrain the installation.',font=f2,fill='#586e74')
im.paste(render(local,1690,845), (55,135));d=ImageDraw.Draw(im)
d.text((55,1000),'Tube side: motor + compact drive     |     Two carrier clamps + lower saddle     |     Crank side: reserved travel',font=f2,fill='#263c43')
d.text((55,1046),'Exposed metal concept. New mount spans the carrier; the free-standing module dimensions no longer describe the installation.',font=f3,fill='#586e74')
d.text((55,1081),'All site dimensions remain estimates. No existing screw removal is assumed. Clamp capacity and roof attachment are unverified.',font=f3,fill='#586e74')
d.text((55,1115),'Grey geometry is an envelope reconstructed from photos, not a measured as-built model.',font=f3,fill='#586e74')
im.save(ROOT/'output/site_overview.png')
im=Image.new('RGB',(1800,1100),'#f5f4ee');d=ImageDraw.Draw(im)
d.text((50,28),'INSTALLATION / END AND SIDE VIEWS',font=f1,fill='#263c43')
im.paste(render(local,830,730,0,0),(40,105));im.paste(render(local,850,730,math.pi/2,0),(910,105))
d=ImageDraw.Draw(im);d.text((60,850),'END / looking along the pulley axis',font=f2,fill='#263c43');d.text((940,850),'SIDE / tube to the left, crank to the right',font=f2,fill='#263c43')
d.text((60,917),'Measure the carrier width, flange depth/gauge and pulley-to-carrier offset before sizing the saddle.',font=f2,fill='#586e74')
d.text((60,962),'Record the crank and screw at both window endpoints; the model’s movement reservation is provisional.',font=f2,fill='#586e74')
im.save(ROOT/'output/site_views.png')
template=(ROOT/'viewer_template.html').read_text().replace('__MESH__',json.dumps(M,separators=(',',':'))).replace('__REPORT__',json.dumps(report))
(ROOT/'output/site_review.html').write_text(template)
print('Saved depth-tested overview, orthographic views and self-contained review.')
