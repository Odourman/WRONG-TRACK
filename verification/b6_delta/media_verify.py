import csv, subprocess, hashlib, json
from pathlib import Path
R=Path(__file__).parent; p=R/'balance-expert/B6'; raw=p/'capture.rgb'; pcm=p/'audio.u8'; w,h=160,224; framebytes=w*h*3;frames=raw.stat().st_size//framebytes
assert raw.stat().st_size==frames*framebytes
hashes=[x['sha256'] for x in csv.DictReader((p/'rgb-sha256.csv').open())]; assert len(hashes)==frames
with raw.open('rb') as f:
 for expect in hashes:assert hashlib.sha256(f.read(framebytes)).hexdigest()==expect
 assert not f.read(1)
trim=pcm.stat().st_size-524*frames; assert 0<=trim<=7000
aligned=R/'expert-aligned.u8';aligned.write_bytes(pcm.read_bytes()[trim:]); video=R/'B6_independent_expert_lossless.mkv'
subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','160x224','-framerate','60','-i',str(raw),'-f','u8','-ar','31440','-ac','1','-i',str(aligned),'-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','2','-c:a','pcm_u8','-shortest',str(video)],check=True)
# Actual decoded pixels and PCM verified against captured byte streams.
proc=subprocess.Popen(['ffmpeg','-v','error','-i',str(video),'-map','0:v:0','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
for i,expect in enumerate(hashes):
 block=proc.stdout.read(framebytes);assert len(block)==framebytes and hashlib.sha256(block).hexdigest()==expect,i
assert not proc.stdout.read(1); assert proc.wait()==0
x=subprocess.check_output(['ffmpeg','-v','error','-i',str(video),'-map','0:a:0','-f','u8','-']);assert x==aligned.read_bytes()
j={'frames':frames,'duration_seconds':frames/60,'raw_rgb_bytes':raw.stat().st_size,'raw_audio_samples':pcm.stat().st_size,'trim_samples':trim,'aligned_samples':len(x),'decoded_rgb_frame_hash_equal':frames,'decoded_pcm_equal':True,'video_sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'audio_sha256':hashlib.sha256(x).hexdigest(),'sha256_rgb':hashlib.file_digest(raw.open('rb'),'sha256').hexdigest()}
(R/'media-verify.json').write_text(json.dumps(j,indent=2));print(json.dumps(j,indent=2));aligned.unlink()
