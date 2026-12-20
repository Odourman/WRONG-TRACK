"""Observations only: compare authentic Stella rasters at all recorded P/Q fallback cases."""
from pathlib import Path
from collections import Counter
import json,numpy as np,sys
D=Path(sys.argv[1]); table=json.loads((Path(__file__).parent.parent/'evidence/REAL_451_FALLBACK_COVERAGE.json').read_text())['raw_cases']
W={}
for route in sorted({c[0] for c in table}):
 for v in ('G','C'):
  root=D/route/v
  frames=json.loads((root/'fallback-frames.json').read_text()); idx={f:i for i,f in enumerate(frames)}
  a=np.memmap(root/'fallback.bgra',dtype='uint8',mode='r').reshape(-1,228,160,4)
  assert len(a)==len(frames),(root,len(a),len(frames))
  W[route,v]=idx,a
def get(r,v,f):
 i,data=W[r,v];return data[i[f],:,:,:3]
def spans(z):
 boundaries=np.flatnonzero(np.diff(np.r_[False,z,False]));return list(zip(boundaries[::2].tolist(),boundaries[1::2].tolist()))
out=[]; count=Counter()
for r,f,s,y,e,mask,b in table:
 sample={}
 for v in ('G','C'):
  for delta in (-1,0,1):
   a=get(r,v,f+delta)
   # Palette exact; require ochre on all four freight lines, not disconnected rail pixels.
   lo=y+14
   tile=a[lo:lo+8:2]
   vis=(tile==[74,175,205]).all(axis=-1).all(axis=0)
   sample[v,delta]=spans(vis)
 a=get(r,'G',f); q=get(r,'C',f); d=(a!=q).any(axis=-1); yd,xd=np.where(d)
 ref=sample['G',0]; new=sample['C',0]
 whole='same_frame' if not len(xd) else 'changed_frame'
 registered='same_four_row_spans' if ref==new else 'changed_four_row_spans'
 count[whole]+=1;count[registered]+=1
 out.append(dict(route=r,frame=f,side=s,y=y,end=e,raw_mask=mask,H_was_fine=b,center_line_y=y+14,
                 raster=whole,span_observation=registered,
                 changed_screen_pixels=len(xd),changed_in_freight_span=int(d[y+13:y+21].sum()),
                 changed_bbox=[int(xd.min()),int(yd.min()),int(xd.max()),int(yd.max())] if len(xd) else None,
                 reference={i:sample['G',i] for i in (-1,0,1)},candidate={i:sample['C',i] for i in (-1,0,1)}))
assert len(out)==451
obj=dict(counts=dict(count),caveat="Four-row ochre projection and pixel comparisons identify display differences, not unique car ownership; neighboring legitimate freight and objects can overlap. A changed span does not alone imply improved motion.",cases=out)
Path(sys.argv[2]).write_text(json.dumps(obj,indent=2)); print(json.dumps(obj['counts']))
