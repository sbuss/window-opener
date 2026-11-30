"""Render a narrated history from immutable, saved CAD meshes. No CAD is regenerated.
Run with the bundled Python (numpy + Pillow), a C++ compiler, ffmpeg and macOS say.
Working frames/audio/executables stay in /tmp; final deliverables are versioned.
"""
from pathlib import Path
import hashlib,json,math,subprocess,sys,time,os,struct,html,textwrap
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2];SRC=Path(__file__).resolve().parent
OUT=ROOT/'output/design_history';WORK=Path('/tmp/transom-design-history');OUT.mkdir(exist_ok=True,parents=True);WORK.mkdir(exist_ok=True)
W,H,FPS=1920,1080,24
STORY=json.loads((SRC/'storyboard.json').read_text());FONT='/System/Library/Fonts/Avenir Next.ttc'
BG=(245,244,238);INK=(28,54,65);MUTED=(89,108,113);ACCENT=(191,108,48)
font=lambda size:ImageFont.truetype(FONT,size)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
run=lambda args,**kw:subprocess.run(list(map(str,args)),check=True,**kw)
def ffprobe(path):
 return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)],text=True))
def source_bytes(spec):
 if spec.startswith('git:'):
  return subprocess.check_output(['git','show',spec[4:]],cwd=ROOT)
 return (ROOT/spec).read_bytes()
def load(scene):
 raw=source_bytes(scene['source']);data=json.loads(raw);parts=data if isinstance(data,list) else data['parts'];selected=[]
 for p in parts:
  name=p['name'];group=p.get('group','')
  if group in ('glazing','roof','keepout','access','axes','rejected','limits','guard','dynamic','output'):continue
  if group in ('structure','pivot','linkage') and not scene.get('site'):continue
  if name.startswith('Adjacent_frame') or 'cutaway' in name.lower():continue
  if group=='context' and 'screw' in name.lower():continue
  if name.startswith('EXISTING_screw'):continue
  if scene.get('cutaway') and name.startswith('S_printed_'):continue
  vv=np.asarray(p['vertices'],dtype=np.float32);ff=np.asarray(p['faces'],dtype=np.int32)
  if len(vv)==0 or len(ff)==0:continue
  col=np.asarray(p.get('color',[.67,.7,.72]),dtype=np.float32)
  selected.append((name,vv,ff,col))
 assert selected
 v=np.concatenate([q[1] for q in selected]);lo=v.min(0);hi=v.max(0);center=(lo+hi)/2
 yaw=1.12;pitch=.34
 if scene['id']=='c':yaw=.98;pitch=.30
 span=[]
 for a in [yaw-.12,yaw,yaw+.12]:
  cy,sy,cx,sx=math.cos(a),math.sin(a),math.cos(pitch),math.sin(pitch)
  rot=np.array([[cy,0,sy],[sx*sy,cx,-sx*cy],[-cx*sy,sx,cx*cy]])
  q=(v-center)@rot.T;span.append(np.ptp(q,axis=0))
 # Center the actual projected CAD bounds,not the rotated 3D bounding box.
 cy,sy,cx,sx=math.cos(yaw),math.sin(yaw),math.cos(pitch),math.sin(pitch)
 rot=np.array([[cy,0,sy],[sx*sy,cx,-sx*cy],[-cx*sy,sx,cx*cy]])
 projected=(v-center)@rot.T;projected_mid=(projected.min(0)+projected.max(0))/2
 center=center+rot.T@projected_mid
 extent=np.max(span,axis=0);scale=min(1600/extent[0],590/extent[1])
 # Check the entire camera sweep stays inside the unclipped model viewport.
 for a in np.linspace(yaw-.12,yaw+.12,9):
  cy,sy=math.cos(a),math.sin(a)
  rr=np.array([[cy,0,sy],[sx*sy,cx,-sx*cy],[-cx*sy,sx,cx*cy]])
  projected=(v-center)@rr.T;yy=H*.491-projected[:,1]*scale;xx=W*.5+projected[:,0]*scale
  assert yy.min()>H*.195 and yy.max()<H*.795,(scene['id'],yy.min(),yy.max())
  assert xx.min()>50 and xx.max()<W-50
 triangles=[]
 for _,vv,ff,col in selected:
  coords=vv[ff].reshape(-1,9);colors=np.tile(col,(len(ff),1));triangles.append(np.concatenate([coords,colors],axis=1))
 tri=np.concatenate(triangles).astype('<f4');mesh=WORK/(scene['id']+'.bin')
 with mesh.open('wb') as f:f.write(struct.pack('<I',len(tri)));f.write(tri.tobytes())
 return dict(mesh=mesh,yaw=yaw,pitch=pitch,scale=float(scale),center=list(map(float,center)),triangle_count=len(tri),source_sha256=hashlib.sha256(raw).hexdigest(),selected_parts=[q[0] for q in selected])
def lines(draw,text,f,maxw):
 result=[]
 for paragraph in text.split('\n'):
  current=''
  for word in paragraph.split():
   test=(current+' '+word).strip()
   if current and draw.textlength(test,font=f)>maxw:result.append(current);current=word
   else:current=test
  if current:result.append(current)
 return result

def overlay(scene,index):
 im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
 d.text((78,40),'TRANSOM OPENER  /  DESIGN HISTORY',font=font(21),fill=(*MUTED,255))
 label=scene['rev'];d.text((W-80-d.textlength(label,font=font(23)),39),label,font=font(23),fill=(*ACCENT,255))
 titlefont=font(54)
 while d.textlength(scene['title'],font=titlefont)>W-160:titlefont=font(titlefont.size-1)
 d.text((76,89),scene['title'],font=titlefont,fill=(*INK,255))
 d.line((80,177,W-80,177),fill=(205,212,208,255),width=2)
 yy=888
 for line in lines(d,scene['caption'],font(29),W-180):
  d.text((80,yy),line,font=font(29),fill=(*INK,255));yy+=43
 d.text((80,1007),'Actual saved CAD · Views fitted independently · Historical concepts are not built hardware',font=font(18),fill=(*MUTED,255))
 # One discrete step per chapter;no unsupported dimensional comparison.
 gap=6;barw=(W-160-gap*(len(STORY)-1))/len(STORY)
 for j in range(len(STORY)):
  xx=80+j*(barw+gap);d.rounded_rectangle((xx,1050,xx+barw,1055),radius=2,fill=(*ACCENT,255) if j==index else ((105,130,135,255) if j<index else (210,216,211,255)))
 p=WORK/(scene['id']+'-overlay.png');im.save(p);return p

def render_cmd(meta,frames):
 return [WORK/'render',meta['mesh'],W,H,frames,meta['yaw'],meta['pitch'],meta['scale'],*meta['center']]
def still(scene,meta,ov):
 raw=subprocess.check_output(list(map(str,render_cmd(meta,1))))
 assert len(raw)==W*H*3
 im=Image.frombytes('RGB',(W,H),raw).convert('RGBA');im.alpha_composite(Image.open(ov));return im.convert('RGB')
def stamp(seconds):
 ms=round(seconds*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f'{h:02}:{m:02}:{s:02}.{ms:03}'

def main():
 start=time.time();baseline={str(p.relative_to(ROOT)):sha(p) for p in ROOT.rglob('*.FCStd')}
 run(['clang++','-O3','-std=c++17',SRC/'render.cpp','-o',WORK/'render'])
 metas=[];stills=[]
 for i,scene in enumerate(STORY):
  meta=load(scene);ov=overlay(scene,i);meta['overlay']=ov;metas.append(meta)
  pic=still(scene,meta,ov);pic.resize((960,540)).save(WORK/(scene['id']+'-still.jpg'),quality=92)
  stills.append(pic)
  print(f'Prepared {i+1}/{len(STORY)} {scene["rev"]}: {meta["triangle_count"]} CAD triangles',flush=True)
  if scene['id']=='a':pic.save(OUT/'first-version.jpg',quality=94)
  if scene['id']=='t':pic.save(OUT/'current-version.jpg',quality=94)
 if '--pilot' in sys.argv:
  grid=Image.new('RGB',(1280,720),BG)
  for i,idx in enumerate((1,4,13,17)):grid.paste(stills[idx].resize((640,360)),((i%2)*640,(i//2)*360))
  grid.save(OUT/'pilot.jpg');print('Pilot ready',flush=True);return
 durations=[];clips=[];elapsed=0.;manifest=[]
 for i,(scene,meta) in enumerate(zip(STORY,metas)):
  script=WORK/(scene['id']+'.txt');script.write_text(scene['voice']);audio=WORK/(scene['id']+'.aiff')
  run(['/usr/bin/say','-v','Samantha','-r','182','-f',script,'-o',audio])
  audiodur=float(ffprobe(audio)['format'].get('duration',0));assert audiodur>1,'Speech synthesis produced empty narration';frames=math.ceil(max(5.5,audiodur+1.0)*FPS);dur=frames/FPS;durations.append(dur)
  clip=WORK/(scene['id']+'.mp4');err=WORK/(scene['id']+'-encoder.log');clips.append(clip)
  renderer=subprocess.Popen(list(map(str,render_cmd(meta,frames))),stdout=subprocess.PIPE)
  args=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',FPS,'-i','pipe:0','-i',meta['overlay'],'-i',audio,
   '-filter_complex',f'[0:v][1:v]overlay=0:0,fade=t=in:st=0:d=0.22:color=0xf5f4ee,fade=t=out:st={dur-.22:.6f}:d=0.22:color=0xf5f4ee[v];[2:a]loudnorm=I=-18:TP=-2:LRA=8,adelay=350:all=1,apad,atrim=duration={dur:.6f}[a]',
   '-map','[v]','-map','[a]','-t',dur,'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-threads','2','-c:a','aac','-b:a','128k','-ar','48000','-movflags','+faststart',clip]
  with err.open('w') as log:enc=subprocess.run(list(map(str,args)),stdin=renderer.stdout,stderr=log)
  renderer.stdout.close();rc=renderer.wait()
  if enc.returncode or rc:raise RuntimeError(err.read_text()+f' renderer={rc}')
  manifest.append(dict(id=scene['id'],revision=scene['rev'],title=scene['title'],source=scene['source'],source_sha256=meta['source_sha256'],selected_parts=meta['selected_parts'],triangle_count=meta['triangle_count'],start_seconds=elapsed,duration_seconds=dur,narration=scene['voice'],caption=scene['caption'],virtual_cutaway=scene.get('cutaway',False)))
  elapsed+=dur;print(f'Encoded {i+1}/{len(STORY)} {scene["rev"]}, {dur:.1f}s; elapsed {time.time()-start:.0f}s',flush=True)
 concat=WORK/'concat.txt';concat.write_text(''.join("file '"+str(p)+"'\n" for p in clips))
 metadata=WORK/'chapters.ffmeta';metadata.write_text(';FFMETADATA1\ntitle=Transom opener: design evolution, Rev A to T6\ncomment=Actual saved CAD models. Historical concepts;not footage of built hardware.\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(q["start_seconds"]*1000)}\nEND={round((q["start_seconds"]+q["duration_seconds"])*1000)}\ntitle={q["revision"]} — {q["title"]}\n' for q in manifest))
 video=OUT/'transom_design_evolution.mp4'
 run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',concat,'-i',metadata,'-map_metadata','1','-map_chapters','1','-c','copy','-movflags','+faststart',video])
 vtt='WEBVTT\n\n'+''.join(f'{i+1}\n{stamp(q["start_seconds"]+.25)} --> {stamp(q["start_seconds"]+q["duration_seconds"]-.15)}\n{q["narration"]}\n\n' for i,q in enumerate(manifest))
 (OUT/'captions.vtt').write_text(vtt.rstrip()+'\n')
 transcript='# Transom opener design history\n\nActual saved CAD,from Rev A through T6. Narration:Samantha,macOS local speech synthesis.\n\n'
 for q in manifest:transcript+=f'## {stamp(q["start_seconds"])} — {q["revision"]}: {q["title"]}\n\n{q["narration"]}\n\nSource:`{q["source"]}`\n\n'
 (OUT/'TRANSCRIPT.md').write_text(transcript.rstrip()+'\n')
 # Contact sheet shows every chapter,including the real first archived model.
 thumbw,thumbh=480,270;cols=4;rows=math.ceil(len(stills)/cols)
 contact=Image.new('RGB',(cols*thumbw,rows*(thumbh+42)),BG);dc=ImageDraw.Draw(contact)
 for i,(pic,scene) in enumerate(zip(stills,STORY)):
  x=(i%cols)*thumbw;y=(i//cols)*(thumbh+42);contact.paste(pic.resize((thumbw,thumbh)),(x,y));dc.text((x+12,y+thumbh+7),f'{i+1:02} / {scene["rev"]}',font=font(17),fill=INK)
 contact.save(OUT/'chapter_contact_sheet.jpg',quality=93)
 stills[0].save(OUT/'poster.jpg',quality=94)
 after={str(p.relative_to(ROOT)):sha(p) for p in ROOT.rglob('*.FCStd')};assert after==baseline,'CAD changed during media render'
 info=ffprobe(video);v=next(q for q in info['streams'] if q['codec_type']=='video');a=next(q for q in info['streams'] if q['codec_type']=='audio')
 assert (v['width'],v['height'])==(W,H) and v['codec_name']=='h264' and a['codec_name']=='aac'
 assert abs(float(info['format']['duration'])-elapsed)<.15
 # Complete decode catches truncated packets/encoder or concatenation problems.
 run(['ffmpeg','-v','error','-i',video,'-f','null','-'])
 report=dict(pass_all=True,video=video.name,video_sha256=sha(video),duration_seconds=float(info['format']['duration']),resolution=[W,H],frame_rate=FPS,video_codec=v['codec_name'],audio_codec=a['codec_name'],file_bytes=video.stat().st_size,voice='macOS Samantha,182 words/minute;local synthesis',synthetic_narration=True,rendering='Depth-tested CPU rendering of saved CAD triangles;slow orthographic camera orbit,no geometry generation or morphing',view_scale='Models fitted independently,not a same-scale dimensional comparison',source_native_hashes=baseline,native_CAD_unchanged=True,full_decode_passed=True,chapters=manifest)
 (OUT/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
 links=''.join(f'<button onclick="document.querySelector(\'video\').currentTime={q["start_seconds"]:.4f};document.querySelector(\'video\').play()">{html.escape(q["revision"])} · {html.escape(q["title"])}</button>' for q in manifest)
 (OUT/'index.html').write_text('''<!doctype html><meta charset="utf-8"><title>Transom opener · Design history</title><style>body{max-width:1200px;margin:35px auto;padding:0 24px;background:#f5f4ee;color:#1c3641;font:16px system-ui}video{width:100%;border-radius:8px;background:#f5f4ee}h1{font-size:32px}button{background:white;border:1px solid #ccd2ce;border-radius:5px;padding:10px;text-align:left;color:inherit;cursor:pointer}nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:8px;margin:24px 0}a{color:#286c7c}</style><h1>Transom opener: from Rev A to T6</h1><p>Actual saved CAD · Narrated design history · 1080p</p><video controls preload="metadata" poster="poster.jpg"><source src="transom_design_evolution.mp4" type="video/mp4"><track kind="captions" src="captions.vtt" srclang="en" label="English"></video><p><a href="transom_design_evolution.mp4" download>Download MP4</a> · <a href="TRANSCRIPT.md">Transcript and source revisions</a> · <a href="chapter_contact_sheet.jpg">All chapters</a></p><nav>'''+links+'</nav><p>Earlier stages are design concepts,not footage of constructed hardware. The $99.44 figure is the October16 metal-parts quote,before tax;stock hardware,printing andelectronics are additional.</p>')
 (OUT/'README.md').write_text('# Design-history video\n\n[Watch](index.html) · [MP4](transom_design_evolution.mp4) · [Transcript](TRANSCRIPT.md) · [Source manifest](manifest.json).\n\nGenerated from the actual archived CAD tessellations,starting with the Rev A Git tag and ending with T6. Slow camera orbits,chapter titles,English caption track,local synthetic narration and embedded MP4 chapters. Views are fitted independently;no scale comparison is implied. The final quote refers only to the four custom metal parts. Historical experimental mechanisms are not presented as built or validated hardware. All native CAD hashes were checked unchanged;full H.264/AAC decode and duration/resolution checks passed.\n\nRebuild with the bundled Python and `research/design_history/build_video.py`. Intermediate audio,meshes,raw render buffers and executable stay under`/tmp/transom-design-history`.\n')
 print(f'COMPLETE {elapsed:.1f}s, {video.stat().st_size/1e6:.1f}MB, {time.time()-start:.0f}s build',flush=True)
if __name__=='__main__':main()
