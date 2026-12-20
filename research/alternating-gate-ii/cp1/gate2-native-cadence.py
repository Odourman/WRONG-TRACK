"""Measure exact real phase transitions and hold retries from native full RAM records.
Does not certify pre-commit occupancy; use the PC-state witness separately.
"""
import json,sys
from pathlib import Path
from collections import Counter
def sample(f):
 for i,line in enumerate(f.read_text().splitlines()):
  tok=line.split()
  if len(tok)!=3 or len(tok[2])!=256:continue
  n,rows=int(tok[0]),int(tok[1]); r=bytes.fromhex(tok[2]); lives=r[0x4b]; d=r[0x4c]
  if lives&3 and lives&12 and r[0x76] in (0,32):
   side=int(r[0x76]==32);ch=int(bool(lives&64))
   yield n,rows,2*side+ch,(d&0x78)//8,r[0x45],bool(d&0x80)
obj={}
for f in sorted(Path(sys.argv[1]).glob('*.tsv')):
 stats=Counter(); events=[]; prev=None; start=None
 for fr,rows,k,count,phase,failed in sample(f):
  stats['active']+=1;stats['raster_bad']+=rows!=262
  stats[f'phase{k}']+=1
  if prev:
   pf,pk,pc,pd,ff=prev
   if fr==pf+1 and not (failed or ff):
    if k!=pk:
     stats[f'{pk}->{k}']+=1
     if k!=(pk+1)%4:stats['out_of_order']+=1
     if phase!=0:stats['out_of_epoch']+=1
     if k&1 and count!=13:stats['bad_closed_entry_count']+=1
     if not k&1 and count!=0:stats['bad_open_entry_count']+=1
     if start is not None and not start[1]:
      if pk&1 and fr-start[0]!=51:stats['bad_closed_duration']+=1
      if not pk&1 and fr-start[0]<221:stats['bad_open_duration']+=1
      stats[f'phase{pk}.{fr-start[0]}frames']+=1
     start=(fr,False)
     if len(events)<120:events.append((fr,pk,k,count))
    elif not k&1 and pc==count==12 and phase==0 and pd==16:
     stats[f'hold_phase{k}']+=1
   elif start is not None:start=(fr,True)
  prev=fr,k,count,phase,failed
 obj[f.stem]=dict(counts=dict(stats),examples=events)
print(json.dumps(obj,indent=2))
