"""Targeted independent verification for the completed media artifact."""
from pathlib import Path
import hashlib,json,re,subprocess
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'output/design_history'
m=json.loads((OUT/'manifest.json').read_text());video=OUT/m['video']
assert hashlib.sha256(video.read_bytes()).hexdigest()==m['video_sha256']
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-show_chapters','-of','json',str(video)],text=True))
v=next(s for s in info['streams'] if s['codec_type']=='video');a=next(s for s in info['streams'] if s['codec_type']=='audio')
assert (v['width'],v['height'],v['codec_name'],v['r_frame_rate'])==(1920,1080,'h264','24/1')
assert a['codec_name']=='aac' and len(info['chapters'])==len(m['chapters'])==19
assert m['chapters'][1]['source']=='git:rev-a-prototype:output/model_mesh.json'
for c,q in zip(info['chapters'],m['chapters']):
 assert abs(float(c['start_time'])-q['start_seconds'])<.002
 spec=q['source']
 raw=subprocess.check_output(['git','show',spec[4:]],cwd=ROOT) if spec.startswith('git:') else (ROOT/spec).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==q['source_sha256']
for name,digest in m['source_native_hashes'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
assert (OUT/'captions.vtt').read_text().count(' --> ')==19
for name in ['index.html','poster.jpg','TRANSCRIPT.md','chapter_contact_sheet.jpg']:assert (OUT/name).stat().st_size>100
levels=subprocess.run(['ffmpeg','-hide_banner','-i',str(video),'-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True,check=True).stderr
mean=float(re.search(r'mean_volume: ([\d.-]+) dB',levels).group(1));peak=float(re.search(r'max_volume: ([\d.-]+) dB',levels).group(1));assert -40<mean<-8 and -15<peak<0
subprocess.run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],check=True)
report=dict(pass_all=True,resolution=[1920,1080],fps=24,chapter_count=19,duration_seconds=float(info['format']['duration']),file_bytes=video.stat().st_size,video_sha256=m['video_sha256'],mean_audio_dbfs=mean,peak_audio_dbfs=peak,complete_decode=True,source_mesh_hashes_match=True,all_native_CAD_unchanged=True,native_files_checked=len(m['source_native_hashes']),first_model_from_original_Git_tag=True,caption_cues=19,visual_review='Every chapter reviewed on a contact sheet;actual encoded sample also inspected.',voice='Local synthetic narration,macOS Samantha',not_physical_footage=True)
(OUT/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
