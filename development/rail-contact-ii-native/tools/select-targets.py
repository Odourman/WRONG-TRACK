from pathlib import Path
import collections as C,json
board=(16,40,116,140)
cases={};samples=C.defaultdict(set)
for p in sorted(Path('native').glob('GO-A-*.tsv')):
 name=p.stem[5:]
 hist=[]
 for l in p.open():
  if not l.endswith('\n'):continue
  s=l.split()
  if len(s)!=3:continue
  n,lines,h=s;r=bytes.fromhex(h);n=int(n)
  if len(r)!=128:continue
  hist.append(r)
 for i in range(132,len(hist)-2):
  r=hist[i-1]
  if not ((r[75]&3) and (r[75]&12)):continue
  gg=(r[75]&0x60)>>5
  poss=[tuple(r[o:o+3]) for o in (81,84)]
  labels=[f'gate-{gg}']
  for j,(x,y,d) in enumerate(poss):
   if d in (1,3) and 24<y<81:
    lane=min(board,key=lambda l:abs(x-l))
    if abs(x-lane)<=4:labels.append(f'{j+1}:{"N" if d==3 else "S"}:{lane}')
   if d<4 and abs(x-poss[1-j][0])<8 and abs(y-poss[1-j][1])<4:
    if x==poss[1-j][0] and y==poss[1-j][1]:
     if d==poss[1-j][2]:labels.append('same-direction')
     else:labels.append('opposite-direction')
    else:labels.append('partial')
  free=3-((r[74]>>4)&7).bit_count()
  if (r[67]&24)//8+(r[68]&24)//8+free==9:labels.append('nine')
  for tag in labels:
   if len(cases.setdefault(tag,[]))>=4: continue
   if any(m==name and abs(n-i)<10 for m,n,*_ in cases[tag]):continue
   cases[tag].append((name,i,*poss,gg))
   samples[name].add(i)
   if tag in ('same-direction','opposite-direction','partial'):
    samples[name].update(range(i-2,i+3))
for n,p in samples.items():
 Path(f'native/targets/{n}.txt').write_text(' '.join(map(str,sorted(p)))+'\n')
Path('native/targets/witness.json').write_text(json.dumps(cases,indent=2))
for k,v in cases.items():print(k,len(v),v[0][:2])
