from pathlib import Path
import sys,json,subprocess
p=Path(sys.argv[1]); rgb=p/'capture.rgb'; a=p/'audio.u8'
n=rgb.stat().st_size//(160*224*3)
assert rgb.stat().st_size==n*160*224*3
data=a.read_bytes(); excess=len(data)-524*n
assert 0<=excess<=7000,(n,len(data),excess)
aligned=p/'aligned.u8';aligned.write_bytes(data[excess:])
(p/'alignment.json').write_text(json.dumps({'frames':n,'samples':len(data),'trim_samples':excess,'sample_rate':31440},indent=2))
def ff(args):subprocess.run(['ffmpeg','-v','error','-y']+args,check=True)
raw=['-f','rawvideo','-pixel_format','rgb24','-video_size','160x224','-framerate','60','-i',str(rgb)]
ff(raw+['-f','framemd5',str(p/'frames.md5')])
ff(raw+['-f','u8','-ar','31440','-ac','1','-i',str(aligned),'-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','2','-c:a','pcm_u8','-shortest',str(p/'raw-lossless.mkv')])
ff(raw+['-f','u8','-ar','31440','-ac','1','-i',str(aligned),'-vf','scale=480:672:flags=neighbor','-c:v','libx264','-preset','ultrafast','-crf','17','-threads','2','-pix_fmt','yuv420p','-af','highpass=f=40,volume=0.65','-c:a','aac','-b:a','96k','-shortest',str(p/'longplay.mp4')])
ff(['-i',str(p/'raw-lossless.mkv'),'-map','0:v:0','-pix_fmt','rgb24','-f','framemd5',str(p/'decoded-lossless.md5')])
ff(['-i',str(p/'raw-lossless.mkv'),'-map','0:a:0','-f','u8',str(p/'decoded-lossless.u8')])
ff(['-i',str(p/'longplay.mp4'),'-map','0:v:0','-f','framemd5',str(p/'decoded-video.md5')])
ff(['-i',str(p/'longplay.mp4'),'-map','0:a:0','-f','s16le',str(p/'decoded-audio.s16le')])
def hashes(p):return [x.split(',')[-1].strip() for x in p.read_text().splitlines() if not x.startswith('#')]
assert hashes(p/'frames.md5')==hashes(p/'decoded-lossless.md5')
assert aligned.read_bytes()==(p/'decoded-lossless.u8').read_bytes()
assert len(hashes(p/'decoded-video.md5'))==n
with (p/'ffprobe.json').open('w') as f:subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p/'longplay.mp4')],stdout=f,check=True)
rgb.unlink();aligned.unlink();(p/'decoded-lossless.u8').unlink()
