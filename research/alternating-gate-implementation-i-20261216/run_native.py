from pathlib import Path
import sys,os,subprocess,struct,json,time,concurrent.futures,collections
R=Path(__file__).parent; B=R/'base'; E=R/'evidence'; sys.path.insert(0,str(B/'final/references'));import analyze
G=R/'kit/kit/bin/gopher2600'; OBS=B/'final/references'

def run(version,name,script,cap=150,detail=150,timeout=25):
 d=E/'runs'/version/name;d.mkdir(parents=True,exist_ok=True); p=d/'run.cmd';p.write_text(script)
 rom=(E/version/'game.bin') if version!='W' else E/'rebuild/game.bin'
 env={**os.environ,'HOME':str(d),'XDG_CONFIG_HOME':str(d/'config'),'GODEBUG':'asyncpreemptoff=1','LD_PRELOAD':str(OBS/'observer.v2.so'),'WT_OBSERVER_BLOB':str(OBS/'observer.v2.bin'),'WT_FRAMES':str(cap),'WT_DETAIL':str(detail)}
 cmd=[str(G),'DEBUG','-term','PLAIN','-tv','NTSC','-mapping','F6','-fpscap=false','-script',str(p),str(rom)];t=time.monotonic()
 with (d/'run.log').open('wb') as f:
  try:rc=subprocess.run(cmd,cwd=d,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=timeout).returncode
  except subprocess.TimeoutExpired:rc=124
 out={'exit':rc,'seconds':time.monotonic()-t,'cmd':cmd}
 if (d/'header.bin').exists():
  h=struct.unpack('<15Q',(d/'header.bin').read_bytes()[:120]);
  for file,n in [('frames.bin',h[1]*160),('epochs.bin',h[12]*160),('pixels.bin',min(h[0],h[4])),('audio.bin',h[6]*16),('bus.bin',h[8]*16)]:
   if (d/file).exists():os.truncate(d/file,n)
  out['counts']=h;out['stat']=analyze.stat(d)
 (d/'result.json').write_text(json.dumps(out,indent=2));print(version,name,rc,out.get('stat',{}).get('interval_lengths'),out.get('stat',{}).get('boundary_modes'),flush=True);return out
if __name__=='__main__':
 version=sys.argv[1]; paths=sorted((B/'runs/W2d').glob('*')); filter=sys.argv[2:];paths=[x for x in paths if not filter or x.name in filter]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(lambda p:run(version,p.name,(p/'run.cmd').read_text()),paths))
