"""Replays every recorded fallback and its two neighboring frames in native Stella."""
from pathlib import Path
import json, os, sys
p=Path(__file__).parent
route=Path(sys.argv[3]).stem
cases=json.loads((p.parent/'evidence/REAL_451_FALLBACK_COVERAGE.json').read_text())['raw_cases']
span=sorted({n+j for r,n,*_ in cases if r==route for j in (-1,0,1)})
assert span
ranges=[]
for n in span:
 if ranges and n==ranges[-1][1]: ranges[-1][1]+=1
 else: ranges.append([n,n+1])
os.environ['WT_WINDOWS']=','.join(f'{a}:{b}' for a,b in ranges)
src=(p/'stella-window.py').read_text()
# One consolidated output stream instead of 2 descriptors per individual window.
src=src.replace('ranges=[]','ranges=[]\nflat=(out/"fallback.bgra").open("wb")\n(out/"fallback-frames.json").write_text('+repr(json.dumps(span))+')')
src=src.replace('raw=(out/f"{i}-{j}.bgra").open("wb")','raw=flat')
src=src.replace('audio=wave.open(str(out/f"{i}-{j}.wav"),"wb")\n audio.setparams((2,2,round(av.rate),0,"NONE","not compressed"))','audio=silent')
src=src.replace('for _,_,r,a in ranges:r.close();a.close()','flat.close()')
exec(compile(src,str(p/'stella-window.py'),'exec'))
