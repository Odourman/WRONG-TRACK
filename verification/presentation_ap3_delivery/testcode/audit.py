#!/usr/bin/env python3
"""Independent trace + media oracle; checks real archived/emulated observations.
No ROM mutation. CSV rows are post-update; media uses the previous state.
"""
from pathlib import Path
import csv,gzip,json,sys,hashlib,collections,subprocess
import numpy as np
F=['screen','bank','level','phase','dest','cargo','score','high','lives','clock','flash','crash_kind','delivered','gate']+[f'h{i}' for i in range(7)]
FREEZE=['level','phase','dest','cargo','score','high','lives','clock','flash','crash_kind','delivered','gate','crash_x','crash_y']+[f'h{i}' for i in range(7)]
FONT=((7,5,5,5,7),(2,6,2,2,7),(6,1,7,4,7),(6,1,3,1,6),(5,5,7,1,1),(7,4,6,1,6),(3,4,7,5,7),(7,1,2,2,2),(7,5,7,5,7),(7,5,7,1,6))
# Independently frozen approved design. Literal label pattern, not a readback from test ROM.
LABEL={2:(0xc0,0x92,0x1d,0xc0,0xab,0x0d),3:(0x40,0x2b,0x05,0x40,0xaa,0x14),4:(0x40,0xbb,0x0d,0x40,0xab,0x0c),5:(0x40,0xaa,0x05,0x40,0xaa,0x14),6:(0xc0,0xaa,0x1d,0xc0,0x93,0x15),11:(0,3,0xdd,0xd0,0x38,0),12:(0,2,0x44,0x50,0xa0,0),13:(0,3,0x45,0xd0,0x30,0),14:(0,0,0x45,0x50,0xa0,0),15:(0,3,0xdd,0x50,0xb8,0),27:(0,0,0x73,0x70,0xe0,0),28:(0,0,0x15,0x10,0x40,0),29:(0,0,0x33,0x70,0x40,0),30:(0,0,0x15,0x40,0x40,0),31:(0,0,0x73,0x70,0x40,0),42:(0,0xee,0x73,0,0x0e,7),43:(0,0x84,0x15,0x20,8,5),44:(0,0xc4,0x33,0,0x0a,5),45:(0,0x84,0x15,0x20,0x0a,5),46:(0,0x8e,0x75,0,0x0e,7)}
def rev(x):return ((x&4)>>2)|(x&2)|((x&1)<<2)
def expected(score,best):
 mask=np.zeros((224,160),np.uint8)
 for i in range(48):
  b=LABEL.get(i,(0,)*6);c=1
  if 2<=i<=6:c=2
  if 18<=i<23 or 34<=i<39:
   n=score if i<23 else best;r=i-18 if i<23 else i-34
   a,d,e,f=[FONT[int(x)][r] for x in f'{n:04d}'];b=(0,0,rev(a)|(rev(d)<<4),rev(e)<<4,f<<5,0);c=3 if i<23 else 4
  if 42<=i<=46:c=5
  for x in range(40):
   off=(x//20)*3;q=x%20
   if q<4:bit=b[off]&(1<<(4+q))
   elif q<12:bit=b[off+1]&(1<<(11-q))
   else:bit=b[off+2]&(1<<(q-12))
   if bit:mask[12+i*4:16+i*4,4*x:4*x+4]=c
 return mask

def load(p):
 with gzip.open(p,'rt') as f:return [{k:int(v) for k,v in x.items()} for x in csv.DictReader(f)]
def audit(p,version='AP3'):
 rows=load(p);errors=collections.Counter();counts=collections.Counter();witness=[];levels=set();crashloc=set();cargoes=set()
 def ck(cond,category,i,detail=None):
  counts[category]+=1
  if not cond:
   errors[category]+=1
   if len(witness)<30:witness.append([category,i,detail])
 for a,b in zip(rows,rows[1:]):
  i=b['frame'];ck(b['scanlines']==262,'raster',i);ck(0<=b['score']<=9999 and b['score']<=b['high']<=9999,'score_range',i)
  if b['screen']==1:levels.add(b['level']);cargoes.add(b['cargo'])
  if a['anim']>0:
   ck(b['anim']==a['anim']-1,'pause_countdown',i);ck(all(a[x]==b[x] for x in FREEZE),'pause_freeze',i,[x for x in FREEZE if a[x]!=b[x]])
   expected_state=2 if b['anim']==0 and a['lives']==0 else 1
   ck(b['screen']==expected_state,'pause_transition',i)
   if b['anim']==0:counts['completed_pauses']+=1
   continue
  if a['screen']!=1:
   if b['screen']==1:
    ck((b['score'],b['cargo'],b['level'],b['lives'],b['clock'],b['phase'],b['delivered'])==(0,0,1,3,0,0,0),'restart',i)
   else:ck(a['score']==b['score'],'idle_score',i)
   ck(b['high']==a['high'],'record_retention',i)
   continue
  # Actual active update. Check path/collision/score even on same-frame crash.
  counts['logic_updates']+=1
  ck(b['clock']==(a['clock']+1)%256,'clock',i)
  n=a['cargo'];delivery=a['phase']==7 and a['dest'] in (0x5d,0x8e) and n>0
  award=(10*n*n+(10*n if a['dest']==0x8e else 0)) if delivery else 0
  score=min(9999,a['score']+award)
  ck(b['score']==score,'score_update',i,[a['score'],award,b['score']]);ck(b['high']==max(a['high'],score),'best_update',i)
  levelreset=delivery and a['delivered']==2
  expectedlevel=min(9,a['level']+1) if levelreset else a['level']
  ck(b['level']==expectedlevel and b['delivered']==((a['delivered']+1)%3 if delivery else a['delivered']),'progression',i)
  if levelreset:
   ck(b['h0']==0x23 and b['dest']==0x24 and b['phase']==0 and b['cargo']==0,'level_reset',i);continue
  ck(b['phase']==(a['phase']+1)%8,'phase',i)
  if a['phase']==7:
   ck(b['h0']==a['dest'] and all(b[f'h{x}']==a[f'h{x-1}'] for x in range(1,7)),'path_shift',i)
   if a['dest'] in (0x56,0x89,0x8b):n=min(3,n+1)
   if delivery:n=0
  else:ck(all(a[f'h{x}']==b[f'h{x}'] for x in range(7)) and a['dest']==b['dest'],'path_hold',i)
  hit=0
  if a['flash']<=1:
   for k in range(n+1):
    h=b[f'h{k*2}']
    if h==0x2c or (h==0x8a and (b['clock']&127)>=b['gate']):hit=k+1;break
  ck(b['lives']==a['lives']-bool(hit),'life_loss',i,[hit,a['lives'],b['lives']]);ck(b['cargo']==(0 if hit else n),'cargo_update',i)
  actual=b['flash']==24 and a['flash']!=24
  ck(actual==bool(hit),'collision_event',i)
  if hit:
   counts['natural_crashes']+=1;crashloc.add((b['bank'],hit,b[f'h{(hit-1)*2}']))
   ck(b['crash_kind']==hit,'collision_index',i)
   if version!='F2':
    h=b[f'h{(hit-1)*2}'];d=b['dest'] if hit==1 else b[f'h{(hit-1)*2-1}'];dx=d%16-h%16;dy=d//16-h//16
    x=4+8*(h%16)+dx*b['phase'];y=4*(h//16)-1+dy*(b['phase']//2)
    ck((b['crash_x'],b['crash_y'],b['anim'])==(x,y,24),'crash_origin',i,[hit,h,d,x,y,b['crash_x'],b['crash_y']])
 return dict(rows=len(rows),levels=sorted(levels),cargoes=sorted(cargoes),counts=dict(counts),errors=dict(errors),witness=witness,crash_locations=sorted(crashloc))

def parity(files):
 def norm(p):
  r=load(p);inputs=Path(str(p).replace('.csv.gz','.inputs.bin')).read_bytes();out=[];a=None
  for b in r:
   if a is not None and a['anim']>0:a=b;continue
   d={k:b[k] for k in F};
   # F2 enters GO immediately, AP2/3 after 24 frozen presentations.
   if b['anim']==24 and b['lives']==0:d['screen']=2;d['bank']=2
   d['input']=inputs[b['frame']-2];out.append(d);a=b
  return out
 a=norm(files[0]);out={}
 for f in files[1:]:
  b=norm(f);n=min(len(a),len(b));bad=[(i,{k:(a[i][k],b[i][k]) for k in a[i] if a[i][k]!=b[i][k]}) for i in range(n) if a[i]!=b[i]]
  out[str(f)]={'compared_rows':n,'fields':len(a[0]),'different_rows':len(bad),'first_witnesses':bad[:12],'lengths':[len(a),len(b)]}
 return out

def media(video,trace):
 rows=load(trace);proc=subprocess.Popen(['ffmpeg','-v','error','-i',str(video),'-vf','scale=160:224:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
 n=0;bad=0;lit_bad=0;extra_bad=0;result_frames=0;all_black=0;hist=collections.Counter();witness=[];sz=160*224*3
 # Compressed media oracle: threshold light, not raw exact TIA color. Test colors separately.
 while True:
  raw=proc.stdout.read(sz)
  if not raw:break
  if len(raw)!=sz:raise ValueError('partial frame')
  rgb=np.frombuffer(raw,np.uint8).reshape((224,160,3));n+=1;all_black+=int(rgb.max()<25)
  if n<2 or n>len(rows):continue
  r=rows[n-2]
  if r['screen']!=2:continue
  result_frames+=1;mask=expected(r['score'],r['high']);lit=rgb.max(axis=2)>90
  # central 2x2 pixels in each 4x4 cell avoid H264 edge bleed; full frame analyzed above.
  yy,xx=np.indices(mask.shape);center=(yy%4>=1)&(yy%4<=2)&(xx%4>=1)&(xx%4<=2);m=(mask>0)&center;z=(mask==0)&center
  l=int((m&~lit).sum());e=int((z&lit).sum());lit_bad+=l;extra_bad+=e
  if l+e:bad+=1
  if l+e and len(witness)<10:witness.append([n,r['score'],r['high'],l,e])
  # color-class central medians; channels RGB values are approximate in encoded video
  for c in range(1,6):
   vals=rgb[(mask==c)&center];
   if len(vals):hist[(c,tuple(np.median(vals,axis=0).astype(int)//16))]+=1
 proc.wait();assert proc.returncode==0
 return dict(frames=n,expected_rows=len(rows),all_black=all_black,result_frames=result_frames,result_frames_with_mask_mismatch=bad,missing_lit_center_pixels=lit_bad,extra_lit_center_pixels=extra_bad,witness=witness,color_bins={str(k):v for k,v in hist.items()})

if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--media',type=Path);ap.add_argument('--trace',type=Path);ap.add_argument('--fresh',action='store_true');args=ap.parse_args();d={}
 if args.fresh:
  for v in ['F2','AP2','AP3']:
   for policy in ['pv-nine','strategic']:
    p=args.root/('PV-'+v)/policy/(policy+'.csv.gz');d[v+'-'+policy]=audit(p,v)
  d['parity']={p:parity([args.root/('PV-'+v)/p/(p+'.csv.gz') for v in ('F2','AP2','AP3')]) for p in ['pv-nine','strategic']}
 else:
  for p in sorted(args.root.glob('*/*.csv.gz')):d[p.parent.name]=audit(p,p.parent.name.split('-')[0])
  d['parity']=parity([args.root/(v+'-directed')/'directed.csv.gz' for v in ('F2','AP2','AP3')])
 if args.media:d['media']=media(args.media,args.trace)
 args.out.write_text(json.dumps(d,indent=2));print(json.dumps({k:({x:v[x] for x in ('rows','counts','errors','witness') if x in v} if k not in ('parity','media') else v) for k,v in d.items()},indent=2))
