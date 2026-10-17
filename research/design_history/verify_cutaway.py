"""Check the cover-free rapid edit and immutable source geometry."""
import hashlib,json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[2];out=root/'output/design_history/cutaway'
m=json.loads((out/'manifest.json').read_text());v=out/m['video'];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(v)==m['video_sha256']
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-show_chapters','-of','json',str(v)]))
assert len(p['chapters'])==len(m['chapters'])==16
assert abs(float(p['format']['duration'])-18)<.1
assert not any(s['codec_type']=='audio' for s in p['streams'])
assert v.stat().st_size<10*1024**2
assert all(q['camera']==m['camera'] for q in m['chapters'])
for q in m['chapters']:
 raw=subprocess.check_output(['git','show',q['source'][4:]],cwd=root) if q['source'].startswith('git:') else (root/q['source']).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==q['source_sha256']
 assert not any(n.startswith(('Shell_','S_printed_','Machined_cover','Enclosure_roof','Enclosure_wrap','Enclosure_side_','Enclosure_rear','Enclosure_front','Enclosure_nose')) or n in ('Machined_body','Custom_spring_wall','Custom_front_baffle') for n in q['selected_parts'])
 if q['id'] in ('q','r'):assert q['archived_cutaway_part'] and 'Sectioned_machined_body' in q['selected_parts']
for name,digest in m['source_native_hashes'].items():assert sha(root/name)==digest
subprocess.run(['ffmpeg','-v','error','-i',str(v),'-f','null','-'],check=True)
for q in m['chapters']:
 images=[]
 for offset in (.2,.8):
  images.append(subprocess.check_output(['ffmpeg','-v','error','-ss',str(q['start_seconds']+offset),'-i',str(v),'-frames:v','1','-vf','scale=320:180','-f','rawvideo','-pix_fmt','rgb24','pipe:1']))
 assert len(images[0])==len(images[1])==320*180*3
 assert sum(abs(a-b) for a,b in zip(*images))/len(images[0])<.6
report=dict(pass_all=True,duration_seconds=float(p['format']['duration']),file_bytes=v.stat().st_size,video_sha256=sha(v),stages=16,fixed_camera_and_scale=True,all_covers_hidden=True,archived_machined_section_meshes_used=True,static_frame_pairs_checked=16,full_decode=True,native_CAD_unchanged=True,native_files_checked=len(m['source_native_hashes']),audio='none')
(out/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
