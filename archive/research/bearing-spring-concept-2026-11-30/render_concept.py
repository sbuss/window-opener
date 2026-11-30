"""Depth-tested concept views using the actual supplier clamp mesh."""
from pathlib import Path
import json, math, struct, subprocess, tempfile, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
D=json.loads((HERE/'concept_scene.json').read_text())
source=(ROOT/'research/design_history/render.cpp').read_text()
source=source.replace('int y0=std::max(int(H*.195),','int y0=std::max(0,').replace('std::min(int(H*.795),','std::min(H-1,').replace('for(int y=int(H*.195);y<int(H*.795);y++)','for(int y=1;y<H-1;y++)')
font=lambda size:ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',size)
W,H=1200,1240
reports=[]
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp);cpp=tmp/'render.cpp';exe=tmp/'render';cpp.write_text(source)
    subprocess.run(['clang++','-O3','-std=c++17',str(cpp),'-o',str(exe)],check=True)
    for mode in ('assembled','exploded'):
        yaw=2.35 if mode=='assembled' else 3.02
        pitch=.52 if mode=='assembled' else .62
        u=np.array([math.cos(yaw),0,math.sin(yaw)])
        v=np.array([math.sin(pitch)*math.sin(yaw),math.cos(pitch),-math.sin(pitch)*math.cos(yaw)])
        triangles=[]; points=[]
        for q in D['parts']:
            n=q['name']
            if n=='Existing_cover_flange_-1':continue
            if mode=='exploded' and (n.startswith(('Spring_','Strap_')) or n in ['Stock_front_plate','Stock_front_straight','Front_compression_spring','Tie_extension','Anchor_washer','Anchor_nut']):continue
            vv=np.array(q['vertices'],dtype=float); ff=np.array(q['faces'],dtype=int)
            if mode=='exploded':
                if n=='Proposed_anchor_plate':vv[:,1]+=24
                if n.startswith('Upper_mount_screw_'):vv[:,1]+=40
            triangles.append(np.c_[vv[ff].reshape(-1,9),np.tile(q['color'],(len(ff),1))]);points.append(vv)
        pts=np.concatenate(points)
        centre=(pts.min(0)+pts.max(0))/2
        du=(pts-centre)@u;dv=(pts-centre)@v
        centre+=u*(du.max()+du.min())/2+v*(dv.max()+dv.min())/2
        scale=min(950/(du.max()-du.min()),800/(dv.max()-dv.min()))
        # Place model above legends while keeping the renderer's projection.
        centre-=v*100/scale
        raw=np.concatenate(triangles).astype('<f4');mesh=tmp/'scene.bin'
        mesh.write_bytes(struct.pack('<I',len(raw))+raw.tobytes())
        image=Image.frombytes('RGB',(W,H),subprocess.check_output([str(exe),str(mesh),str(W),str(H),'1',str(yaw),str(pitch),str(scale),*[str(x)for x in centre]]))
        draw=ImageDraw.Draw(image)
        draw.rectangle((0,0,W,100),fill='#f5f4ee')
        draw.text((36,24),'Assembled concept' if mode=='assembled' else 'Exploded: the two attachment screws',font=font(38),fill='#23333e')
        draw.rectangle((0,1005,W,H),fill='#f5f4ee')
        def project(p):
            q=np.array(p)-centre
            return np.array([W*.5+q@u*scale,H*.491-q@v*scale])
        def badge(number, point, offset):
            tip=project(point);pos=tip+np.array(offset)
            draw.line([tuple(pos),tuple(tip)],fill='#23333e',width=3)
            r=23;draw.ellipse((pos[0]-r,pos[1]-r,pos[0]+r,pos[1]+r),fill='#fff9ec',outline='#23333e',width=3)
            draw.text((pos[0],pos[1]),str(number),font=font(28),fill='#23333e',anchor='mm')
        if mode=='assembled':
            badge(1,[-16,-88,-29.7],[-110,-16])
            badge(2,[18,-64,-20],[100,-25])
            badge(3,[0,-69,-16.31],[90,70])
            legends=['1  Stock metal clamp surrounds the bearing cartridge',
                     '2  Proposed metal plate screws onto the clamp',
                     '3  Spring tie goes through plate; retaining nut underneath']
        else:
            badge(1,[-16,-66.55,-29.7],[-95,-10])
            badge(2,[16,-23.55,-29.7],[100,-10])
            badge(3,[0,-41.05,-16.31],[100,10])
            legends=['1  These upper threaded holes are part of the stock clamp',
                     '2  Two screws secure the plate to those holes',
                     '3  This hole carries the spring tie bolt']
        for i,text in enumerate(legends):draw.text((36,1024+i*47),text,font=font(29),fill='#23333e')
        draw.text((36,1186),'Gold plate: concept shape; stock plate fit is not yet verified.',font=font(25),fill='#65553a')
        dest=HERE/(mode+'.png');image.save(dest)
        reports.append(dict(view=mode,file=dest.name,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),width=W,height=H,triangles=len(raw)))
(HERE/'render_manifest.json').write_text(json.dumps(dict(concept_only=True,released_model_changed=False,views=reports),indent=2)+'\n')
print('Rendered assembled and exploded concept views')
