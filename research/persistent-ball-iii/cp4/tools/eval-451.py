from pathlib import Path
from collections import Counter
import gzip,zipfile,json,sys
z=zipfile.ZipFile('../wt-motion-v/delivery/WRONG_TRACK_RALS_V_EVIDENS.zip')
original=json.loads(Path('evidence/REAL_451_FALLBACK_COVERAGE.json').read_text())['raw_cases']
def motions(lines):
 out={}
 for row in lines:
  p=row.split()
  if p[0]=='MOTION':
   out[int(p[1])]=tuple(map(bytes.fromhex,p[5:8]))
 return out
R={}
for route in {s[0] for s in original}:
 f=f'native-reference/H_SMAL_RYTM_DIREKT.{route}.gopher.log.gz'
 R[route]=motions(gzip.decompress(z.read(f)).decode().splitlines())
for path in sys.argv[1:]:
 root=Path(path);new={}
 for f in root.glob('*.log'):
  if f.name.endswith('.stella.log'):continue
  new[f.stem]=motions(f.read_text().splitlines())
 cats=Counter();details=[]
 for route,frame,side,top,bot,mask,oldbounded in original:
  if route not in new or frame not in new[route]:
   cats['not_observed']+=1; continue
  a,l,r=R[route][frame];b,ll,rr=new[route][frame]
  q=r[16:19];qq=rr[16:19]
  st=q[0]&127;bt=q[1];s=q[0]>>7
  restore=q==qq and a[:a.index(193)+1]==b[:b.index(193)+1] and (l if s==0 else r)[st+1:bt+1]==(ll if s==0 else rr)[st+1:bt+1]
  mode='exact_H_fine_plan_restored' if restore else 'different_fine_plan' if b.index(193)<14 and qq[2]!=0 else 'still_coarse_or_Ball_not_credited'
  cats[mode]+=1
  details.append((route,frame,mode,side,top,bot,mask))
 assert sum(cats.values())==451
 out={'variant':root.name,'definition':'Same decoded slot, exact plan metadata and span table and P/Q codes as H; disjoint from any credited Ball improvement.','classifications':dict(cats),'cases':details}
 Path('cp4/'+root.name+'-451.json').write_text(json.dumps(out,indent=2))
 print(out['variant'],out['classifications'])
