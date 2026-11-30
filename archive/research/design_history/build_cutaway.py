"""18-second cover-free evolution, reusing archived CAD and one fixed camera."""
from pathlib import Path
import hashlib,json,math,struct,subprocess
import numpy as np
from PIL import Image,ImageDraw
import build_video as b
ROOT=b.ROOT;OUT=ROOT/'output/design_history/cutaway';WORK=Path('/tmp/transom-design-history-cutaway')
OUT.mkdir(parents=True,exist_ok=True);WORK.mkdir(exist_ok=True);b.WORK=WORK
LABELS={'a':'First friction drive','b':'Compact packaging','c':'Real mounting constraints','d':'Housing pivot corrected','e':'Offset belt drive','f':'Simpler direct drive','i':'Stock hardware','j':'Custom cut plates','l':'Stock clamps','m':'Covered chassis structure','n':'Internal suspension','p':'Bolted panel chassis','q':'Machined chassis','r':'Stock hinge and axle','s':'Formed metal base','t':'Current simplified mechanism'}
STORY=[dict(s,site=False,cutaway=False) for s in b.STORY if s['id'] in LABELS]
CAMERA=json.loads((ROOT/'output/design_history/static/manifest.json').read_text())['camera']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source_bytes=b.source_bytes

def prepare(s):
 raw=source_bytes(s['source']);data=json.loads(raw);parts=data if isinstance(data,list) else data['parts'];kept=[];hidden=[];replacement=None
 for p in parts:
  n=p['name']
  remove=(n.startswith(('Shell_','Underside_cover_','Enclosure_roof','Joint_M4_roof_','Joint_nut_rail_roof_','Enclosure_side_','Enclosure_wrap','Enclosure_rear','Enclosure_front','Enclosure_nose','Machined_cover','Q_cover_','R_cover_','S_printed_','S_shell_','S_lid_')))
  if n in ('Machined_body','Custom_spring_wall','Custom_front_baffle'):remove=True
  if n in ('Q_body_cutaway','R_body_cutaway'):
   # Actual saved CAD section, including its capped section faces.
   replacement=n;p=dict(p,name='Sectioned_machined_body')
  if remove:hidden.append(n)
  else:kept.append(p)
 filtered=kept if isinstance(data,list) else dict(data,parts=kept)
 b.source_bytes=lambda spec:json.dumps(filtered).encode()
 try:m=b.load(s)
 finally:b.source_bytes=source_bytes
 m.update(CAMERA);m['source_sha256']=hashlib.sha256(raw).hexdigest()
 m['hidden_cover_parts']=hidden;m['archived_cutaway_part']=replacement
 assert not any(n.startswith(('Shell_','S_printed_','Machined_cover','Enclosure_roof','Enclosure_wrap','Enclosure_side_')) for n in m['selected_parts'])
 return m

def main():
 baseline={str(p.relative_to(ROOT)):sha(p) for p in ROOT.rglob('*.FCStd')}
 b.run(['clang++','-O3','-std=c++17',b.SRC/'render.cpp','-o',WORK/'render'])
 clips=[];pics=[];chapters=[];elapsed=0
 for i,s in enumerate(STORY):
  m=prepare(s)
  # Identical framing to the preceding fixed-camera edit; no per-stage fit.
  tri=np.frombuffer(m['mesh'].read_bytes(),dtype='<f4',offset=4).reshape(-1,12);v=tri[:,:9].reshape(-1,3)
  yaw,pitch=m['yaw'],m['pitch'];cy,sy,cx,sx=math.cos(yaw),math.sin(yaw),math.cos(pitch),math.sin(pitch)
  rot=np.array([[cy,0,sy],[sx*sy,cx,-sx*cy],[-cx*sy,sx,cx*cy]])
  q=(v-np.array(m['center']))@rot.T
  x=960+q[:,0]*m['scale'];y=1080*.491-q[:,1]*m['scale']
  assert x.min()>50 and x.max()<1870 and y.min()>1080*.195 and y.max()<1080*.795
  raw=subprocess.check_output(list(map(str,b.render_cmd(m,1))))
  im=Image.frombytes('RGB',(1920,1080),raw);d=ImageDraw.Draw(im)
  d.text((80,40),'TRANSOM OPENER / DESIGN EVOLUTION',font=b.font(22),fill=b.MUTED)
  label=s['rev'];d.text((1840-d.textlength(label,font=b.font(23)),40),label,font=b.font(23),fill=b.ACCENT)
  d.text((80,94),LABELS[s['id']],font=b.font(52),fill=b.INK)
  d.line((80,177,1840,177),fill=(205,212,208),width=2)
  d.text((80,915),'Covers hidden throughout · Fixed camera and scale',font=b.font(30),fill=b.INK)
  d.text((80,1008),'Actual saved CAD concepts · Virtual cutaways · Physical assembly and testing still ahead',font=b.font(19),fill=b.MUTED)
  for j in range(len(STORY)):
   xx=80+j*110;d.rectangle((xx,1050,xx+102,1055),fill=b.ACCENT if j==i else (205,212,208))
  frame=WORK/(s['id']+'.png');im.save(frame);pics.append(im)
  dur=3.0 if s['id']=='t' else 1.0
  clip=WORK/(s['id']+'.mp4');clips.append(clip)
  b.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','24','-i',frame,'-t',dur,'-an','-c:v','libx264','-tune','stillimage','-preset','fast','-crf','20','-pix_fmt','yuv420p','-threads','2',clip])
  chapters.append(dict(id=s['id'],revision=s['rev'],title=LABELS[s['id']],source=s['source'],source_sha256=m['source_sha256'],selected_parts=m['selected_parts'],hidden_cover_parts=m['hidden_cover_parts'],archived_cutaway_part=m['archived_cutaway_part'],camera=CAMERA,start_seconds=elapsed,duration_seconds=dur,static_source_sha256=sha(frame)))
  elapsed+=dur;print(f'{i+1}/{len(STORY)} {s["id"]}: {dur}s',flush=True)
 concat=WORK/'concat.txt';concat.write_text(''.join("file '"+str(p)+"'\n" for p in clips))
 meta=WORK/'chapters.ffmeta';meta.write_text(';FFMETADATA1\ntitle=Transom evolution all cutaway\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(c["start_seconds"]*1000)}\nEND={round((c["start_seconds"]+c["duration_seconds"])*1000)}\ntitle={c["revision"]}\n' for c in chapters))
 video=OUT/'transom_evolution_cutaway.mp4'
 b.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',concat,'-i',meta,'-map_metadata','1','-map_chapters','1','-c','copy','-movflags','+faststart',video])
 b.run(['ffmpeg','-v','error','-i',video,'-f','null','-'])
 assert baseline=={str(p.relative_to(ROOT)):sha(p) for p in ROOT.rglob('*.FCStd')}
 report=dict(video=video.name,duration_seconds=elapsed,file_bytes=video.stat().st_size,video_sha256=sha(video),resolution=[1920,1080],fps=24,audio='None; rapid visual edit',camera=CAMERA,all_covers_hidden=True,rendering='One static saved-CAD rendering per chapter; hard cuts. Machined bodies use archived CAD section meshes.',native_CAD_unchanged=True,source_native_hashes=baseline,full_decode=True,chapters=chapters)
 (OUT/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
 grid=Image.new('RGB',(1920,1080),b.BG)
 for i,p in enumerate(pics):grid.paste(p.resize((480,270)),((i%4)*480,(i//4)*270))
 grid.save(OUT/'contact_sheet.jpg',quality=94);pics[0].save(OUT/'poster.jpg',quality=94)
 (OUT/'index.html').write_text('<!doctype html><meta name="viewport" content="width=device-width"><title>Transom evolution cutaway</title><style>body{background:#f5f4ee;font:18px system-ui;margin:24px}video{width:100%;max-width:1200px}</style><h1>Transom evolution</h1><p>18 seconds · All covers hidden · Fixed camera</p><video controls loop poster="poster.jpg"><source src="transom_evolution_cutaway.mp4" type="video/mp4"></video><p><a href="transom_evolution_cutaway.mp4" download>Download MP4</a></p>')
 print(f'COMPLETE {elapsed}s {video.stat().st_size} bytes',flush=True)
if __name__=='__main__':main()
