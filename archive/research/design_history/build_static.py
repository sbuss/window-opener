"""Short fixed-camera edit. Saved CAD only; preserves the original movie."""
from pathlib import Path
import hashlib, json, math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
import build_video as b

ROOT=b.ROOT
OUT=ROOT/'output/design_history/static'
WORK=Path('/tmp/transom-design-history-static')
OUT.mkdir(parents=True,exist_ok=True);WORK.mkdir(exist_ok=True)
b.WORK=WORK
VOICE={
'a':'First: a spring loaded friction drive.',
'b':'Then, a more compact enclosure.',
'c':'The real mounting structure became critical.',
'd':'The motor must follow the housing pivot.',
'e':'An offset belt drive added complexity.',
'f':'Direct drive simplified the mechanism.',
'i':'Stock hardware clarified the load paths.',
'j':'Custom cut plates replaced bulky channels.',
'l':'Purchased clamps kept fabrication simple.',
'm':'The first enclosure was too bulky.',
'n':'Internal springs made the package smaller.',
'p':'Flat panels made fabrication more practical.',
'q':'Machining looked clean, but cost too much.',
'r':'A stock hinge and axle simplified assembly.',
's':'A metal base with a printed cover.',
't':'Fewer fasteners, stock supports, one cable entry.',
'cutaway':'Inside: metal carries the loads. Plastic protects.'}
STORY=[dict(s,voice=VOICE[s['id']],site=False) for s in b.STORY if s['id'] in VOICE]
b.STORY=STORY
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def main():
 baseline={str(p.relative_to(ROOT)):sha(p) for p in ROOT.rglob('*.FCStd')}
 b.run(['clang++','-O3','-std=c++17',b.SRC/'render.cpp','-o',WORK/'render'])
 metas=[b.load(s) for s in STORY]
 # Every archived mesh uses the same pulley-origin, tube-along-Z frame.
 # Project the union ONCE. All revisions retain identical camera and scale.
 yaw,pitch=1.12,.34
 cy,sy,cx,sx=math.cos(yaw),math.sin(yaw),math.cos(pitch),math.sin(pitch)
 rot=np.array([[cy,0,sy],[sx*sy,cx,-sx*cy],[-cx*sy,sx,cx*cy]])
 bounds=[]
 for m in metas:
  tri=np.frombuffer(m['mesh'].read_bytes(),dtype='<f4',offset=4).reshape(-1,12)
  v=tri[:,:9].reshape(-1,3);q=v@rot.T
  bounds.append((q.min(0),q.max(0)))
 lo=np.min([x[0] for x in bounds],axis=0);hi=np.max([x[1] for x in bounds],axis=0)
 center=rot.T@((lo+hi)/2);scale=float(min(1660/(hi-lo)[0],600/(hi-lo)[1]))
 camera=dict(yaw=yaw,pitch=pitch,center=center.tolist(),scale=scale)
 clips=[];manifest=[];pics=[];elapsed=0
 for i,(s,m) in enumerate(zip(STORY,metas)):
  m.update(camera)
  low,high=bounds[i];xx=960+(np.array([low[0],high[0]])-(lo[0]+hi[0])/2)*scale
  yy=1080*.491-(np.array([low[1],high[1]])-(lo[1]+hi[1])/2)*scale
  assert xx.min()>50 and xx.max()<1870 and yy.min()>1080*.195 and yy.max()<1080*.795
  # Render exactly one stationary model frame per revision, no orbit or zoom.
  raw=subprocess.check_output(list(map(str,b.render_cmd(m,1))))
  pic=Image.frombytes('RGB',(1920,1080),raw)
  d=ImageDraw.Draw(pic)
  d.text((78,42),'TRANSOM OPENER / DESIGN EVOLUTION',font=b.font(22),fill=b.MUTED)
  label=s['rev'];d.text((1840-d.textlength(label,font=b.font(23)),42),label,font=b.font(23),fill=b.ACCENT)
  titlefont=b.font(50)
  while d.textlength(s['title'],font=titlefont)>1760:titlefont=b.font(titlefont.size-1)
  d.text((78,93),s['title'],font=titlefont,fill=b.INK)
  d.line((80,177,1840,177),fill=(205,212,208),width=2)
  # One brief line makes the faster edit readable without long pauses.
  d.text((80,899),s['voice'],font=b.font(34),fill=b.INK)
  d.text((80,1004),'Saved CAD concepts · Fixed camera and scale · Original estimated dimensions retained',font=b.font(20),fill=b.MUTED)
  for j in range(len(STORY)):
   x=80+j*104;d.rectangle((x,1050,x+96,1055),fill=b.ACCENT if i==j else (205,212,208))
  still=WORK/(s['id']+'.png');pic.save(still);pics.append(pic)
  txt=WORK/(s['id']+'.txt');txt.write_text(s['voice']);audio=WORK/(s['id']+'.aiff')
  b.run(['/usr/bin/say','-v','Samantha','-r','215','-f',txt,'-o',audio])
  ad=float(b.ffprobe(audio)['format'].get('duration',0));assert ad>1
  dur=math.ceil(max(2.5,ad+.3)*24)/24
  clip=WORK/(s['id']+'.mp4');clips.append(clip)
  b.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-framerate','24','-i',still,'-i',audio,
   '-filter_complex',f'[1:a]loudnorm=I=-18:TP=-2:LRA=8,adelay=100:all=1,apad,atrim=duration={dur}[a]',
   '-map','0:v','-map','[a]','-t',dur,'-c:v','libx264','-tune','stillimage','-preset','fast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-ar','48000','-threads','2',clip])
  manifest.append(dict(id=s['id'],revision=s['rev'],source=s['source'],source_sha256=m['source_sha256'],title=s['title'],narration=s['voice'],start_seconds=elapsed,duration_seconds=dur,camera=camera,static_source_sha256=sha(still)))
  elapsed+=dur
  print(f'{i+1}/{len(STORY)} {s["rev"]}: {dur:.2f}s',flush=True)
 if '--stills' in sys.argv:return
 concat=WORK/'concat.txt';concat.write_text(''.join("file '"+str(p)+"'\n" for p in clips))
 metadata=WORK/'chapters.ffmeta';metadata.write_text(';FFMETADATA1\ntitle=Transom opener design evolution fixed camera\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(q["start_seconds"]*1000)}\nEND={round((q["start_seconds"]+q["duration_seconds"])*1000)}\ntitle={q["revision"]}\n' for q in manifest))
 video=OUT/'transom_design_evolution_static.mp4'
 b.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',concat,'-i',metadata,'-map_metadata','1','-map_chapters','1','-c','copy','-movflags','+faststart',video])
 b.run(['ffmpeg','-v','error','-i',video,'-f','null','-'])
 assert baseline=={str(p.relative_to(ROOT)):sha(p) for p in ROOT.rglob('*.FCStd')}
 assert video.stat().st_size<10*1024**2
 info=b.ffprobe(video)
 assert abs(float(info['format']['duration'])-elapsed)<.15
 report=dict(duration_seconds=float(info['format']['duration']),file_bytes=video.stat().st_size,video_sha256=sha(video),resolution=[1920,1080],fps=24,camera=camera,shared_coordinate_frame='Pulley center origin, tube along Z; all original dimensions retained',rendering='One static source image per chapter, hard cuts; no camera motion or fades',native_CAD_unchanged=True,source_native_hashes=baseline,complete_decode=True,chapters=manifest)
 (OUT/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
 vtt='WEBVTT\n\n'+''.join(f'{i+1}\n{b.stamp(q["start_seconds"])} --> {b.stamp(q["start_seconds"]+q["duration_seconds"])}\n{q["narration"]}\n\n' for i,q in enumerate(manifest))
 (OUT/'captions.vtt').write_text(vtt.rstrip()+'\n')
 grid=Image.new('RGB',(1920,math.ceil(len(pics)/4)*270),b.BG)
 for i,p in enumerate(pics):grid.paste(p.resize((480,270)),((i%4)*480,(i//4)*270))
 grid.save(OUT/'contact_sheet.jpg',quality=94)
 pics[0].save(OUT/'poster.jpg',quality=94)
 (OUT/'index.html').write_text('<!doctype html><meta name="viewport" content="width=device-width"><title>Transom design evolution</title><style>body{margin:24px;background:#f5f4ee;font:18px system-ui;color:#1c3641}video{width:100%;max-width:1200px}a{color:#286c7c}</style><h1>Transom design evolution</h1><p>Short edit · Fixed camera and scale</p><video controls poster="poster.jpg"><source src="transom_design_evolution_static.mp4" type="video/mp4"><track kind="captions" src="captions.vtt" srclang="en" label="English"></video><p><a href="transom_design_evolution_static.mp4" download>Download MP4</a></p>')
 print(f'COMPLETE {elapsed:.2f}s {video.stat().st_size:,} bytes',flush=True)
if __name__=='__main__':main()
