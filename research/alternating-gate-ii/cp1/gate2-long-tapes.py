"""Reproducible 1,000,000 mature-frame native stress across eight real-input replays."""
from pathlib import Path
import random,json,hashlib,sys
D=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
stock=['1-271-2-0','2-419-1-1','2-641-2-3','2-917-3-3']
read={x:(D/(x+'.tape')).read_bytes() for x in stock}
# Reset/restart events are physical panel & joystick inputs. Later blocks
# splice only controller samples, never alter RAM, save states, or timebase.
m=[]
for i in range(8):
 rng=random.Random(6324190+i); mode=i%2
 choices=['1-271-2-0'] if not mode else stock[1:]
 full=bytearray(); segments=[]
 for j in range(5):
  k=choices[(i//2+j)%len(choices)]
  a=bytearray(read[k])
  if j>=1:
   for _ in range(6):
    k2=rng.choice(choices); p=rng.randrange(400,24850);to=rng.randrange(400,24850)
    n=rng.randrange(12,115);a[2*to:2*(to+n)]=read[k2][2*p:2*(p+n)]
    segments.append((j,k2,p,to,n))
  full.extend(a)
 full+=bytes(10)
 p=out/f'AG2-{i:02}.tape'; p.write_bytes(full)
 assert len(full)==125005*2
 m.append(dict(case=p.name,frames=125005,prng_seed=6324190+i,mode_group=mode,splices=segments,sha256=hashlib.sha256(full).hexdigest()))
(out/'MANIFEST.json').write_text(json.dumps(m,indent=2))
