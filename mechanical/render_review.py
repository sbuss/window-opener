"""Offline depth-tested render of actual saved CAD triangles; no browser needed."""
from pathlib import Path
import json,subprocess,struct,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent;ROOT=R.parent
D=json.loads((R/'output/model_data.json').read_text());P=D['parameters']
display_colors=json.loads((R/'output/scene.json').read_text()).get('displayColors',{})
a=math.radians(P['nominal_crank_angle_deg']);dy=P['cross_shaft_y']-P['crank_radius']*math.cos(a);dz=P['cross_shaft_z']+P['crank_radius']*math.sin(a)-P['housing_pivot_z'];phi=-math.atan2(dy,dz)
source=(R/'viewer/render.cpp').read_text().replace('int y0=std::max(int(H*.195),','int y0=std::max(0,').replace('std::min(int(H*.795),','std::min(H-1,').replace('for(int y=int(H*.195);y<int(H*.795);y++)','for(int y=1;y<H-1;y++)')
cpp=R/'output/raster_tmp.cpp';exe=R/'output/raster_tmp';cpp.write_text(source)
subprocess.run(['clang++','-O3','-std=c++17',str(cpp),'-o',str(exe)],check=True)
def render(mode,W,H,dest,title=''):
 out=[];points=[];selected=[];yaw=-.75 if mode=='clamp'else(-1.0 if mode=='sensor'else 1.05);pitch=.8 if mode=='lid_service'else .56
 if mode=='lid_service':yaw=-1.05
 if mode=='sensor_front':yaw=math.pi;pitch=0
 for q in D['parts']:
  n=q['name'];g=q['group']
  if g not in('housing','adapter','follower','spring'):continue
  if mode.startswith('sensor')and n not in ['Spring_bolt','Spring_guide_sleeve','Spring_base_washer','Spring_head_washer','Front_compression_spring','Hall_sensor_body','Hall_PCB','Hall_components_keepout','Hall_mount_screw','Hall_mount_spacer','Hall_mount_washer_top','Hall_mount_washer_bottom','Hall_mount_nut','Stock_spring_crossbar_upper','Stock_spring_crossbar','Stock_bearing_floor_clamp','N801_magnet','N801_magnet_1','N801_magnet_2','N801_magnet_3','N801_magnet_4','N801_magnet_5','N801_magnet_6','N801_magnet_7']:continue
  if mode=='clamp'and not n.startswith(('Strap_','Spring_','Anchor_','Bearing_' ))and n not in ['Stock_front_plate','Stock_front_straight','Front_compression_spring','Stock_spring_crossbar','Stock_spring_crossbar_upper','Stock_bearing_floor_clamp','Stock_bearing_cartridge','Stock_6mm_D_shaft','Front_inner_race_spacer','Rear_inner_race_spacer','Existing_cover_flange_-1','Existing_yoke_front_return']:continue
  if n in ['Housing_trunnion_boss_left','Housing_trunnion_boss_right','Fixed_trunnion_stub_left','Fixed_trunnion_stub_right']:continue
  if mode=='cutaway'and n in['ASA_Main_tray','ASA_Roof_bridge','ASA_Roof_cutaway']:continue
  if mode in('assembled','lid_service')and n.endswith('_cutaway'):continue
  v=np.array(q['vertices'],dtype=np.float64)
  if mode=='lid_service'and n=='ASA_Roof_bridge':v[:,0]+=60;v[:,1]+=5
  yy=v[:,1].copy();zz=v[:,2]-P['housing_pivot_z'];v[:,1]=yy*np.cos(phi)-zz*np.sin(phi);v[:,2]=P['housing_pivot_z']+yy*np.sin(phi)+zz*np.cos(phi)
  rgb=q['color']
  if n in display_colors:rgb=display_colors[n]
  if mode.startswith('sensor')and n=='Hall_sensor_body':rgb=[.96,.49,.08]
  if n.startswith(('Existing_cover','Existing_yoke','Existing_worm')):rgb=[.58,.51,.36]
  f=np.array(q['faces'],dtype=np.int32);coords=v[f].reshape(-1,9);out.append(np.c_[coords,np.tile(rgb,(len(f),1))]);points.append(v);selected.append(n)
 pts=np.concatenate(points);center=(pts.min(0)+pts.max(0))/2
 centered=pts-center;u=np.cos(yaw)*centered[:,0]+np.sin(yaw)*centered[:,2];dep=-np.sin(yaw)*centered[:,0]+np.cos(yaw)*centered[:,2];vv=np.cos(pitch)*centered[:,1]-np.sin(pitch)*dep
 if mode=='clamp'or mode.startswith('sensor'):
  center+=np.array([np.cos(yaw),0,np.sin(yaw)])*(u.max()+u.min())/2+np.array([np.sin(pitch)*np.sin(yaw),np.cos(pitch),-np.sin(pitch)*np.cos(yaw)])*(vv.max()+vv.min())/2
 scale=min((W-32)/(u.max()-u.min()),(H-70)/(vv.max()-vv.min()))*.94
 if mode.startswith('sensor'):center=np.array([-4.,-59.,-25.]);scale=18.5
 tri=np.concatenate(out).astype('<f4');mesh=R/'output/scene_raster_tmp.bin';mesh.write_bytes(struct.pack('<I',len(tri))+tri.tobytes())
 raw=subprocess.check_output([str(exe),str(mesh),str(W),str(H),'1',str(yaw),str(pitch),str(scale),*[str(x)for x in center]])
 image=Image.frombytes('RGB',(W,H),raw)
 if title:
  draw=ImageDraw.Draw(image);font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',24 if W>600 else 16)
  draw.text((22,18),title,fill='#263c43',font=font)
 image.save(dest)
 return dict(mode=mode,width=W,height=H,triangles=len(tri),parts=selected)
reports=[]
reports.append(render('lid_service',1200,850,R/'output/lid_service.png','T18 · Plain recessed lid · Lift, then withdraw'))
reports.append(render('assembled',1200,850,R/'output/assembled.png','T18 · Controller inside the ASA housing'))
reports.append(render('cutaway',1200,850,R/'output/cutaway.png','T18 · Controller, local wiring and stock power inlet'))
reports.append(render('cutaway',390,420,R/'output/mobile_poster.png'))
reports.append(render('clamp',1000,750,R/'output/clamp_detail.png','T18 · Metal spring anchor · Actual stock parts'))
reports.append(render('sensor',1100,800,R/'output/sensor_detail.png','T18.2 · Hall pickup beside spring pin · Pulley hidden'))
reports.append(render('sensor_front',1100,800,R/'output/sensor_front.png','T18.2 · From pulley side · Orange: Hall sensing element'))
(R/'output/render_manifest.json').write_text(json.dumps(dict(renderer='Offline depth-tested CAD mesh rasterizer',browser_tested=False,views=reports),indent=2)+'\n')
for p in[cpp,exe,R/'output/scene_raster_tmp.bin']:p.unlink(missing_ok=True)
