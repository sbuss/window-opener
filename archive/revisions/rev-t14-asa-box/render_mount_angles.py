"""Phone-readable front-mount views from saved CAD meshes;no CAD regeneration."""
from pathlib import Path
import hashlib,json,math,struct,subprocess,tempfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont

R=Path(__file__).resolve().parent;ROOT=R.parents[1];OUT=R/'output/mount_closeups'
OUT.mkdir(exist_ok=True)
D=json.loads((R/'output/model_data.json').read_text())
colors=json.loads((R/'output/scene.json').read_text())['displayColors']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected=[R/'cad/transom_asa_t14.FCStd',R/'cad/transom_asa_t14.step',R/'output/model_data.json',*sorted((R/'print').glob('*.stl'))]
before={str(p.relative_to(R)):sha(p)for p in protected}
core={'ASA_Front_jaw','ASA_yoke_crosspin','ASA_crosspin_nut','Front_drawbolt',
      'Front_slot_top_washer','Front_slot_bottom_washer','Front_slot_jamnut'}
context={'Operator_tube','Existing_worm_head_casting','Existing_cover_flange_-1',
         'Existing_cover_flange_1','Existing_yoke_front_return',
         'Existing_cover_bolt_-1_-55','Existing_cover_bolt_1_-55'}

def geometry(detail):
    result=[];names=[]
    for q in D['parts']:
        n=q['name'];metal=n.startswith(('ASA_metal_eye_','ASA_eye_washer_','ASA_eye_nut_'))
        keep=n in core or metal or (n=='Existing_cover_flange_-1'if detail else n in context)
        if not keep:continue
        if detail and n.startswith('Front_'):continue
        rgb=colors.get(n,q['color'])
        if n.startswith('Existing_'):rgb=[.62,.55,.39]
        v=np.array(q['vertices'],dtype=float);f=np.array(q['faces'],dtype=int)
        result.extend(np.c_[v[f].reshape(-1,9),np.tile(rgb,(len(f),1))])
        names.append(n)
    return np.asarray(result,dtype='<f4'),names

source=(ROOT/'research/design_history/render.cpp').read_text()
source=source.replace('int y0=std::max(int(H*.195),','int y0=std::max(0,').replace('std::min(int(H*.795),','std::min(H-1,').replace('for(int y=int(H*.195);y<int(H*.795);y++)','for(int y=1;y<H-1;y++)')
views=[('01_front_quarter',-.85,.48,False,'Front quarter — collar and yoke in place'),
       ('02_opposite_side',2.30,.35,False,'Opposite side — collar and yoke in place'),
       ('03_underside',-.85,-.85,False,'Underside — metal stems, washers and nuts'),
       ('04_pin_contact',-.35,.30,True,'Pin contact — collar and upper yoke hidden')]
reports=[]
with tempfile.TemporaryDirectory(prefix='t14-mount-views-')as tmp:
    tmp=Path(tmp);cpp=tmp/'render.cpp';exe=tmp/'render';cpp.write_text(source)
    subprocess.run(['clang++','-O3','-std=c++17',str(cpp),'-o',str(exe)],check=True)
    for name,yaw,pitch,detail,title in views:
        tri,names=geometry(detail)
        bounds=((-27,27),(-50,-16),(-53,-22))if detail else((-42,42),(-53,33),(-78,-16))
        points=np.array([[x,y,z]for x in bounds[0]for y in bounds[1]for z in bounds[2]],dtype=float)
        center=(points.min(0)+points.max(0))/2
        u=np.array([math.cos(yaw),0,math.sin(yaw)])
        v=np.array([math.sin(pitch)*math.sin(yaw),math.cos(pitch),-math.sin(pitch)*math.cos(yaw)])
        pu=(points-center)@u;pv=(points-center)@v
        center+=u*(pu.min()+pu.max())/2+v*(pv.min()+pv.max())/2
        W,H=1100,900;scale=min((W-90)/(pu.max()-pu.min()),(H-170)/(pv.max()-pv.min()))*.94
        binary=tmp/'scene.bin';binary.write_bytes(struct.pack('<I',len(tri))+tri.tobytes())
        raw=subprocess.check_output([str(exe),str(binary),str(W),str(H),'1',str(yaw),str(pitch),str(scale),*[str(x)for x in center]])
        img=Image.frombytes('RGB',(W,H),raw);draw=ImageDraw.Draw(img)
        font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',28)
        small=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',21)
        draw.rectangle((0,0,W,68),fill=(246,245,239));draw.rectangle((0,H-66,W,H),fill=(246,245,239))
        draw.text((26,22),title,fill='#263c43',font=font)
        draw.text((26,H-48),'Blue: printed ASA   Dark gray eyes + silver pin/fasteners: stock steel',fill='#263c43',font=small)
        dest=OUT/(name+'.png');img.save(dest)
        assert img.size==(W,H)and np.asarray(img).std()>20
        reports.append(dict(file=dest.name,sha256=sha(dest),width=W,height=H,yaw_rad=yaw,pitch_rad=pitch,triangles=len(tri),parts=names,collar_hidden=detail))
assert all(sha(R/p)==digest for p,digest in before.items())
report=dict(passed=True,renderer='Depth-tested saved CAD meshes',cad_geometry_changed=False,protected_files_unchanged=before,views=reports,
            scope='Camera-cropped display views;triangles retained intact,no uncapped manufacturing sections. Housing and Hall bracket omitted for access visibility;fourth view additionally hides collar and upper yoke. No exploded offsets.',physical_validation=False)
(OUT/'render_manifest.json').write_text(json.dumps(report,indent=2)+'\n')
print('Rendered',len(reports),'views;native/assembly/meshes and all8STLs unchanged.')
