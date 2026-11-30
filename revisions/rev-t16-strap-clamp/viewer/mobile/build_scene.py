"""Generate display-only mobile meshes;never regenerate CAD/print masters."""
from pathlib import Path
import array,gzip,hashlib,json,re,struct,sys,tempfile
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD,Mesh

R=Path(__file__).resolve().parents[2];OUT=R/'output/mobile_private';OUT.mkdir(exist_ok=True)
D=json.loads((R/'output/model_data.json').read_text())
colors=json.loads((R/'output/scene.json').read_text())['displayColors']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected=[R/'cad/transom_t16.FCStd',R/'cad/transom_t16.step',R/'output/model_data.json',*sorted((R/'print').glob('*.stl'))]
before={str(p.relative_to(R)):sha(p)for p in protected}
kinematics=(R/'viewer/kinematics.mjs').read_text()
keys=set(re.findall(r'P\.([A-Za-z_][A-Za-z_0-9]*)',kinematics))
P={k:D['parameters'][k]for k in sorted(keys)}
exact={'ASA_Main_tray','ASA_Main_tray_cutaway','ASA_Roof_bridge','ASA_Roof_cutaway','ASA_Front_jaw','ASA_Rear_hanger','Hall_carrier_ASA','LIMIT_collar_half_A','LIMIT_collar_half_B','Stock_front_plate','Stock_front_straight','Stock_spring_crossbar'}
parts=[];binary=bytearray();audit=[];original_triangles=0
with tempfile.TemporaryDirectory(prefix='t161-mobile-mesh-')as tmp:
    for q in D['parts']:
        name=q['name']
        if q['group']in('axes','glazing','rejected'):continue
        if name.startswith('Magnet_capsule')or name=='ASA_Roof_cutaway':continue # omitted from current print order
        vertices=q['vertices'];faces=q['faces'];original_triangles+=len(faces)
        if name not in exact and len(faces)>400:
            p=Path(tmp)/'part.stl'
            with p.open('wb')as f:
                f.write(bytes(80));f.write(struct.pack('<I',len(faces)))
                for ids in faces:f.write(struct.pack('<12fH',0,0,0,*[c for i in ids for c in vertices[i]],0))
            mesh=Mesh.Mesh(str(p));mesh.decimate(.12,.97)
            vv,ff=mesh.Topology;vertices=[list(v)for v in vv];faces=[list(f)for f in ff]
            audit.append(dict(name=name,before_triangles=len(q['faces']),after_triangles=len(faces),requested_max_error_mm=.12))
            print('LOD',name,len(q['faces']),'->',len(faces),flush=True)
        lo=[min(v[i]for v in vertices)for i in range(3)];hi=[max(v[i]for v in vertices)for i in range(3)]
        scale=[max((hi[i]-lo[i])/65535,.01)if hi[i]>lo[i]else 1 for i in range(3)]
        quant=array.array('H',(round((v[i]-lo[i])/scale[i])for v in vertices for i in range(3)))
        assert len(vertices)<65536,(name,len(vertices))
        indices=array.array('H',(i for f in faces for i in f))
        maxerr=max(abs(lo[i]+quant[j*3+i]*scale[i]-v[i])for j,v in enumerate(vertices)for i in range(3))
        assert maxerr<.005001,(name,maxerr)
        m={k:q[k]for k in('name','group','spring_moving','arm_moving','flex_index')if k in q}
        m.update(color=colors.get(name,q['color']),minimum=lo,step=scale,maximum=hi,vertexCount=len(vertices),indexCount=len(indices),positionOffset=len(binary))
        binary.extend(quant.tobytes());m['indexOffset']=len(binary);binary.extend(indices.tobytes());parts.append(m)
manifest=dict(parameters=P,parts=parts)
(OUT/'scene.json').write_text(json.dumps(manifest,separators=(',',':')))
(OUT/'scene.bin.gz').write_bytes(gzip.compress(binary,compresslevel=9,mtime=0))
assert all(sha(R/p)==h for p,h in before.items())
report=dict(passed=True,display_only=True,source_mesh_sha256=sha(R/'output/model_data.json'),native_sha256=sha(R/'cad/transom_t16.FCStd'),protected_files_unchanged=before,original_triangle_count=original_triangles,display_triangle_count=sum(p['indexCount']//3 for p in parts),quantization_max_error_mm=.005,LOD=audit,compressed_bytes=(OUT/'scene.bin.gz').stat().st_size,raw_bytes=len(binary),omitted='Axes,glazing,rejected reference geometry and unused lid section mesh;full current lid remains available. All factory-hole plates and printed current parts retain full display topology.')
(OUT/'mesh_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print('MOBILE_SCENE',report['display_triangle_count'],'triangles;',report['compressed_bytes'],'compressed bytes',flush=True)
