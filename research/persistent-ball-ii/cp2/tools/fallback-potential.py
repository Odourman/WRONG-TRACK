from pathlib import Path
import gzip,json
from collections import Counter
T=Path('/tmp/wt-motion-v-native');H=Path('/tmp/wt-motion-v-reference/native')
def motion(f):
 for line in f:
  s=line.split()
  if len(s)!=8 or s[0]!='MOTION':continue
  yield int(s[1]),tuple(bytes.fromhex(t) for t in s[5:8])
by={};rows=[]
for p in sorted(T.glob('G_MITT_GL_KNUT.*.gopher.log')):
 route=p.name.split('.')[1];ref=H/f'H_SMAL_RYTM_DIREKT.{route}.gopher.log.gz';n=Counter()
 for (f,(a,l,r)),(g,(b,ll,rr)) in zip(motion(gzip.open(ref,'rt')),motion(p.open()),strict=True):
  assert f==g
  nr=a.index(193);ng=b.index(193)
  if nr>=14 or not r[18] or (ng<14 and rr[18]):continue
  side=r[16]>>7;start=r[16]&127;last=r[17]
  n['lost_total']+=1;n['side_right' if side else 'side_left']+=1
  top=a[start]; n['top_y_29']+=top==29
  n['same_exact_B_span_and_left_mask']+=b[:2]==bytes((29,37)) and ll[1]==128
  would_replace = not side and start==0 and last==1 and top==29 and b[:2]==bytes((29,37)) and ll[1]==128 and r[18]==128
  n['same_wagon_as_B_only']+=would_replace
  n['mask_is_singleton']+=r[18].bit_count()==1
  rows.append([route,f,side,top,a[last],r[18],would_replace])
 by[route]=dict(n)
total=sum((Counter(d) for d in by.values()),Counter())
assert total['lost_total']==451,total
Path('evidence/REAL_451_FALLBACK_COVERAGE.json').write_text(json.dumps({'counts':dict(total),'routes':by,'raw_cases':rows},indent=2))
print(dict(total))
