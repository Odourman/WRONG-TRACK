from pathlib import Path
import subprocess,concurrent.futures,sys,re,json
R=Path(__file__).parent.resolve(); K=Path(sys.argv[1]).resolve(); P=Path(sys.argv[2]).resolve(); N=int(sys.argv[3]); names=['baseline','single'];cases=['route6','worst_duo','solo']
def go(t):
 name,case=t;d=R/name/'test';d.mkdir(exist_ok=True);p=(P/'ledger'/f'{case}.cmd').read_text();i=p.index('BREAK PC 0xf003 & BANK 1\nRUN\nCLEAR BREAKS\nTV');prefix=p[:i];block=p[i:p.index('BREAK PC 0xf003 & BANK 1\nRUN\nCLEAR BREAKS\nTV',i+1)]; # ledger exact six checkpoints
 block+='STEP FRAME\nTV FRAME\n'; cmd=d/f'{case}.cmd';cmd.write_text(prefix+block*N+'QUIT\n');
 with cmd.with_suffix('.log').open('wb') as f: r=subprocess.run([str(K/'bin/gopher2600'),'DEBUG','-term','PLAIN','-tv','NTSC','-mapping','F6','-fpscap=false','-script',str(cmd),str(R/name/'game.bin')],cwd=d,stdout=f,stderr=subprocess.STDOUT,timeout=240)
 print(name,case,r.returncode,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:list(e.map(go,[(n,c) for c in cases for n in names]))
