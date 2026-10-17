"""Targeted verification of the short fixed-camera movie."""
import hashlib,json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[2];out=root/'output/design_history/static'
m=json.loads((out/'manifest.json').read_text());v=out/'transom_design_evolution_static.mp4'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(v)==m['video_sha256']
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-show_chapters','-of','json',str(v)]))
assert len(p['chapters'])==len(m['chapters'])==17
assert 40<float(p['format']['duration'])<55
assert v.stat().st_size<10*1024**2
assert all(q['camera']==m['camera'] for q in m['chapters'])
assert (out/'captions.vtt').read_text().count(' --> ')==17
for q in m['chapters']:
 raw=subprocess.check_output(['git','show',q['source'][4:]],cwd=root) if q['source'].startswith('git:') else (root/q['source']).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==q['source_sha256']
for name,digest in m['source_native_hashes'].items():assert sha(root/name)==digest
subprocess.run(['ffmpeg','-v','error','-i',str(v),'-f','null','-'],check=True)
# Decode two instants within each chapter. Model content must remain stationary;
# tolerate negligible interframe codec rounding, but no orbit, pan or zoom.
for q in m['chapters']:
 imgs=[]
 for offset in (.5,1.5):
  imgs.append(subprocess.check_output(['ffmpeg','-v','error','-ss',str(q['start_seconds']+offset),'-i',str(v),'-frames:v','1','-vf','scale=320:180','-f','rawvideo','-pix_fmt','rgb24','pipe:1']))
 assert len(imgs[0])==len(imgs[1])==320*180*3
 diff=sum(abs(a-b) for a,b in zip(*imgs))/len(imgs[0])
 assert diff<.6,(q['id'],diff)
report=dict(pass_all=True,chapter_count=17,duration_seconds=float(p['format']['duration']),file_bytes=v.stat().st_size,video_sha256=sha(v),same_camera_and_scale=True,stationary_frame_pairs_checked=17,native_CAD_unchanged=True,native_files_checked=len(m['source_native_hashes']),source_hashes_match=True,full_decode=True)
(out/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
