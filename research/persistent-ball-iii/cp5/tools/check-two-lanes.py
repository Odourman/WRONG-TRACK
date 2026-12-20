from pathlib import Path
import numpy as np,json,sys
D=Path(sys.argv[1]);expected={2155:[78,78,79,80,81,81,82,83],2597:[78,78,79,80,81,81,82,83],5640:[78,78,79,80,81,81,82,83]}
out=[]
for a in sorted((D/'G').glob('*.bgra')):
 b=D/'N'/a.name;i,j=map(int,a.stem.split('-'))
 g,n=(np.memmap(x,dtype='uint8',mode='r').reshape(-1,228,160,4) for x in (a,b))
 assert a.with_suffix('.wav').read_bytes()==b.with_suffix('.wav').read_bytes()
 for f,v in expected.items():
  if i<=f<j:
   for frame,x in enumerate(v,f):
    gg,nn=g[frame-i],n[frame-i]
    d=(gg[:,:,:3]!=nn[:,:,:3]).any(-1);yy,xx=d.nonzero()
    base,cand=(w[:,:,0:3]==[74,175,205] for w in (gg,nn))
    c=np.flatnonzero(cand[91].all(-1))
    base_x=np.flatnonzero(base[91].all(-1))
    assert tuple(c)==tuple(range(x,x+4)) and tuple(base_x)==(84,85,86,87)
    assert (int(yy.min()),int(yy.max()))==(90,97) and int(xx.min())==x and int(xx.max())==87
    assert np.all(cand[91:98:2,x:x+4,:].all(-1))
    out.append({'frame':frame,'pq_left_x':84,'ball_left_x':x,'width':4,'changed_bbox':[int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())],'paired_pcm_equal':True})
assert len(out)==24
print(json.dumps(out,indent=2))
