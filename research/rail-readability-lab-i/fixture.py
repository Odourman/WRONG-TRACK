from pathlib import Path
import subprocess,os,concurrent.futures,hashlib
R=Path(__file__).parent.resolve(); K=R.parent/'kit/kit'; src=R.parent/'wt_dotted/capture_no_input.c'; subprocess.run(['gcc','-shared','-fPIC','-O2','-o',str(R/'fixtures/capture.so'),str(src),'-ldl'],check=True)
def run(n):
 d=R/'fixtures'/n;d.mkdir(exist_ok=True);old=(R/n/'game.bin').read_bytes();off=0xd8f;patch=bytes.fromhex('a98f85cba900850960');rom=old[:off]+patch+old[off+len(patch):];(d/'game.bin').write_bytes(rom)
 env={**os.environ,'SDL_VIDEODRIVER':'dummy','SDL_AUDIODRIVER':'dummy','HOME':str(d),'LD_PRELOAD':str(R/'fixtures/capture.so'),'N':'480'}
 with (d/'capture.log').open('wb') as f:subprocess.run([str(K/'bin/stella'),'-video','software','-vsync','0','-autopause','0','-audio.enabled','0','-turbo','1','-bs','F6','-format','NTSC','-uimessages','0',str(d/'game.bin')],cwd=d,env=env,stdout=f,stderr=f,check=True,timeout=60)
 print(n,hashlib.sha256(rom).hexdigest(),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:list(e.map(run,['baseline','single','phase']))
