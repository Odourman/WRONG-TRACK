from pathlib import Path
import subprocess,concurrent.futures,sys,csv
root=Path(sys.argv[1]); exe=sys.argv[2]; dest=Path(sys.argv[3]); N=36000
seeds=[347927,834251,991337,402301,719983,560723,878777,130073,618271,237007]
tasks=[(v,p,s) for v in ['A1','F2'] for p in range(16) for s in seeds]
roms={'A1':root/'WRONG_TRACK_RAIL_A1_NTSC.bin','F2':root/'WRONG_TRACK_BALANCED_F2_NTSC.bin'}
def run(t):
 v,p,s=t
 return v+','+subprocess.check_output([exe,str(roms[v]),str(p),str(N),str(s)],text=True).strip()
header='version,profile,seed,ticks,active,high,maxlevel,first9,firstgo,firstloss,cap,deliveries,risk,attempts,crashes,gameovers,gatecrash,outercrash,unknowncrash,missed,firstlevel,firstscore,hudchecks,'+','.join('l'+str(i) for i in range(1,10))
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 with dest.open('w') as f:
  f.write(header+'\n')
  for line in pool.map(run,tasks): f.write(line+'\n');f.flush()
print(len(tasks),len(tasks)*N)
