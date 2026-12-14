from pathlib import Path
import subprocess, concurrent.futures, json
R=Path(__file__).parent; out=Path('/mnt/data/rail_delivery');
def go(n):
 d=R/n; frames=(d/'frames.raw').stat().st_size//145920; video=frames/60; audio=(d/'pcm.raw').stat().st_size/352800; ratio=audio/video
 dest=out/(n+'_TIA_corrected.mp4')
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','bgra','-video_size','160x228','-framerate','60','-i',str(d/'frames.raw'),'-f','f32le','-ar','44100','-ac','2','-i',str(d/'pcm.raw'),'-vf','scale=640:456:flags=neighbor,setsar=1','-af',f'atempo={ratio:.10f},apad','-t',str(video),'-c:v','libx264','-threads','2','-preset','ultrafast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(dest)]
 subprocess.run(cmd,check=True); return n,{'frames':frames,'video_seconds':video,'source_audio_seconds':audio,'tempo_factor':ratio,'source_format':'SDL 0x8120 F32LE stereo 44100','output':dest.name,'command':cmd}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e: res=dict(e.map(go,['baseline','single','phase']))
(R/'media_corrected.json').write_text(json.dumps(res,indent=2)); print(json.dumps(res,indent=2))
