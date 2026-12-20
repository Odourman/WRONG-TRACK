"""Passive Stella checker of three-wagon trains and nearby fourth full-footprint runs.
No RAM changes. A possible extra is not a proven ghost unless unmatched after identity/pose review.
"""
from pathlib import Path
import numpy as np
from collections import Counter
import json
def score(native, previous, c, findings, frame):
 if not native or previous is None:return
 h=previous; live=h[0x4b]; phase=h[0x45]
 if not (live&3 and live&12) or phase>16:return
 lengths=[(h[0x43]>>3)&3,(h[0x44]>>3)&3]
 if max(lengths)<3:return
 c['frames_with_three']+=1
 cargo=[]
 for j in range(9):
  x,y=h[89+j],h[98+j]
  if not 0<=x<16 or y>=193:continue
  if y<19:
   if not y or h[y-1]>=193:continue
   y=h[y-1]  # Ranked coordinates must be inverted through native Ends.
  if y<19 or y>169:continue
  base=16+8*x if x<8 else 84+8*(x-8)
  cls='free' if j>=6 else 'owner'+str(j//3)
  hi=57+5*(j//3)+j%3
  hist=list(h[hi:hi+2]) if j<6 else []
  cargo.append(dict(slot=j,x=x,y=y+14,base=base,cls=cls,hist=hist))
 rgb=np.frombuffer(native,dtype=np.uint8).reshape((228,160,4))
 for owner in (0,1):
  if lengths[owner]!=3:continue
  tow=[v for v in cargo if v['cls']=='owner'+str(owner)]
  if len(tow)!=3:continue
  c[f'owner{owner}.three_distinct_slots']+=1
  for y in {v['y'] for v in tow}:
   same=[v for v in tow if v['y']==y]
   if len(same)!=3:continue
   if len({v['base'] for v in same})<3:continue
   c[f'owner{owner}.three_same_lane']+=1
   ox=sorted(v['base'] for v in same);lo=max(0,ox[0]-12);hi=min(160,ox[-1]+16)
   a=(rgb[y:y+7:2,lo:hi,:3]==[74,175,205]).all(-1).all(0)
   s=np.flatnonzero(np.diff(np.r_[False,a,False])); spans=[(int(u+lo),int(v+lo)) for u,v in zip(s[::2],s[1::2]) if v-u>=3 and (u>0 or lo==0) and (v<hi-lo or hi==160)]
   if len(spans)<4:continue
   c[f'owner{owner}.four_nearby_runs']+=1
   permitted=[v for v in cargo if abs(v['y']-y)<=2 and lo-12<=v['base']<=hi+8]
   links=[[v['slot'] for v in permitted if l-12<=v['base']<=r+12] for l,r in spans]
   seen={}
   def match(i,visited):
    for j in links[i]:
     if j in visited:continue
     visited.add(j)
     if j not in seen or match(seen[j],visited):seen[j]=i;return True
    return False
   total=sum(match(i,set()) for i in range(len(links)))
   kind='matched_distinct_real_cargo' if total==len(spans) else 'needs_native_review'
   c[kind]+=1
   if len(findings)<400 and (kind=='needs_native_review' or len(findings)<150):
    findings.append(dict(frame=frame,owner=owner,phase=phase,y=y,spans=spans,expected=permitted,match=seen,kind=kind))
p=Path(__file__).with_name('stella-window.py')
src=p.read_text()
src=src.replace('with (out/"ram.tsv").open("w") as log:', 'c=Counter(); findings=[]; prev=None\nwith open(os.devnull,"w") as log:')
src=src.replace('  if active:\n','  if n>=5:score(last,prev,c,findings,n)\n  prev=b\n  if active:\n')
src += '\n(out/"ghost.json").write_text(json.dumps({"counts":dict(c),"findings":findings},indent=2))\n'
exec(compile(src,str(p),'exec'))
