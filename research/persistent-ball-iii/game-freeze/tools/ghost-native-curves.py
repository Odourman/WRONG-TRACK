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
  # Inspect all occupied lanes in a single spatial neighborhood, including turns.
  # Merge duplicate detections of the same pixels on overlapping 8-row windows.
  ox=sorted(v['base'] for v in tow);lo=max(0,ox[0]-12);hi=min(160,ox[-1]+16)
  if ox[-1]-ox[0]>56:continue
  rows=sorted({v['y'] for v in tow}); mode='same_lane' if len(rows)==1 else 'split_lanes'
  c[f'owner{owner}.eligible_{mode}']+=1
  spans=[]
  for y in rows:
   a=(rgb[y:y+7:2,lo:hi,:3]==[74,175,205]).all(-1).all(0)
   s=np.flatnonzero(np.diff(np.r_[False,a,False]))
   for u,v in zip(s[::2],s[1::2]):
    if v-u<3 or (u==0 and lo>0) or (v==hi-lo and hi<160):continue
    q=(int(u+lo),int(v+lo),y)
    if any(w[:2]==q[:2] and abs(w[2]-y)<=6 for w in spans):continue
    if not any(abs(e['y']-y)<=6 and q[0]-12<=e['base']<=q[1]+12 for e in tow):continue
    spans.append(q)
  if 1:
   if len(spans)<4:continue
   c[f'owner{owner}.four_nearby_runs']+=1
   permitted=[v for v in cargo if any(abs(v['y']-y)<=3 for y in rows) and lo-12<=v['base']<=hi+8]
   from functools import lru_cache
   links=[[(v['slot'],abs(v['base']-l)+2*abs(v['y']-z)) for v in permitted if l-12<=v['base']<=r+12 and abs(v['y']-z)<=3] for l,r,z in spans]
   @lru_cache(None)
   def solve(i,assigned):
    if i==len(links):return (0,0,())
    m,w,his=solve(i+1,assigned); best=(m,w,his)
    for o,d in links[i]:
     if assigned>>o&1:continue
     m,w,his=solve(i+1,assigned|1<<o); q=(m+1,w-d,his+((o,i),))
     if q>best:best=q
    return best
   total,_,h=solve(0,0);seen=dict(h)
   kind='matched_distinct_real_cargo' if total==len(spans) else 'needs_native_review'
   c[kind]+=1; c[mode+'.'+kind]+=1
   if len(findings)<400 and (kind=='needs_native_review' or len(findings)<150):
    findings.append(dict(frame=frame,owner=owner,phase=phase,rows=rows,mode=mode,spans=spans,expected=permitted,match=seen,kind=kind))
p=Path(__file__).with_name('stella-window.py')
src=p.read_text()
src=src.replace('with (out/"ram.tsv").open("w") as log:', 'c=Counter(); findings=[]; prev=None\nwith open(os.devnull,"w") as log:')
src=src.replace('  if active:\n','  if n>=5:score(last,prev,c,findings,n)\n  prev=b\n  if active:\n')
src += '\n(out/"ghost.json").write_text(json.dumps({"counts":dict(c),"findings":findings},indent=2))\n'
exec(compile(src,str(p),'exec'))
