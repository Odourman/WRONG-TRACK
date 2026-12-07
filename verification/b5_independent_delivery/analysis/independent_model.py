"""Independent rules oracle, from frozen B5 source and documented Q4, not the research model.
Input bit0=down (else up), bit1=fire, bit2=console reset. No TIA simulation.
"""
from pathlib import Path
from collections import Counter,deque
import json,csv,sys,random,statistics
D=Path(__file__).parent;R=D.parent
G=json.loads((D/'build/production/graphs.json').read_text())
QUOTA=(0,3,3,3,4,4,5,5,6,6);GATE=(0,128,124,120,116,112,108,100,92,84)
H0=[35,34,50,66,82,98,114]
ADDR={'state':0xae,'bank':0xaf,'level':0xb0,'delivered':0xb1,'score_hi':0xb2,'best_lo':0xb3,'best_hi':0xb4,'gate':0xb5,'warn':0xb6,'sfx':0xb7,'timer':0xb8,'risk':0xc4,'crash_x':0xc5,'crash_y':0xc6,'anim':0xc7,**{f'h{i}':0xd4+i for i in range(7)},'dest':0xdb,'phase':0xdc,'cargo':0xdd,'score_lo':0xde,'lives':0xdf,'armed':0xe0,'fireprev':0xe1,'flash':0xe2,'clock':0xe3,'kind':0xe4,'deliveryflash':0xf8,'guard':0xf9}
FONT=[[7,5,5,5,7],[2,6,2,2,7],[6,1,7,4,7],[6,1,3,1,6],[5,5,7,1,1],[7,4,6,1,6],[3,4,7,5,7],[7,1,2,2,2],[7,5,7,5,7],[7,5,7,1,6]]
def dec(x):return 10*(x>>4)+(x&15)
def bc(x):return (x//10)<<4|(x%10)
def path(s):
 for i,h in enumerate(H0):s[f'h{i}']=h
 s.update(dest=36,phase=0,armed=0)
def init(s,state=1):
 s.update(state=state,level=1,delivered=0,score_hi=0,score_lo=0,gate=128,warn=128,sfx=0,timer=0,risk=0,anim=0,cargo=0,lives=3,fireprev=0,flash=0,clock=0,kind=0,deliveryflash=0);path(s)
def score(s):return 100*dec(s['score_hi'])+dec(s['score_lo'])
def best(s):return 100*dec(s['best_hi'])+dec(s['best_lo'])
def putscore(s,v):s.update(score_hi=bc(v//100),score_lo=bc(v%100))
def putbest(s,v):s.update(best_hi=bc(v//100),best_lo=bc(v%100))
def bank(s):return 3 if s['state']==0 else 2 if s['state']==2 else (s['level']-1)%2

def coord(s,i):
 h=s[f'h{i}'];d=s['dest'] if i==0 else s[f'h{i-1}'];x=(h&15)*8+4;y=(h>>4)*4-1;ph=s['phase'];delta=(d-h)&255
 if delta==1:x+=ph
 elif delta==255:x-=ph
 elif delta==16:y+=ph//2
 else:y-=ph//2
 return x%256,y%256

def tick(old,code,curve='Q4',graphs=G):
 s=old.copy();l=s['level']; b=bank(s);s['bank']=b;fire=bool(code&2)
 if code&4:
  init(s,0);s.update(fireprev=1,bank=3)
 elif s['state']!=1:
  if not fire:s['fireprev']=0
  elif not s['fireprev']:init(s);s.update(fireprev=1,bank=0)
 elif s['anim']:
  s['anim']-=1
  if not s['anim'] and not s['lives']:s.update(state=2,bank=2,fireprev=1)
 else:
  s['clock']=(s['clock']+1)&255
  if s['deliveryflash']:
   s['deliveryflash']-=1
   if not s['deliveryflash']:s['risk']=0
  s['flash']=max(0,s['flash']-1)
  s['armed']=int(bool(code&1))
  if fire and not s['fireprev']:s['armed']^=1;s.update(sfx=3,timer=5)
  s['fireprev']=int(fire)
  s['phase']=(s['phase']+1)%8
  advanced=False
  if not s['phase']:
   for i in range(6,0,-1):s[f'h{i}']=s[f'h{i-1}']
   x=s['dest'];s['h0']=x;g=graphs[b];assert 0<=x<192
   n,a=g['next'][x],g['alt'][x];s['dest']=n
   if a!=255 and s['armed']:s.update(dest=a,armed=0,sfx=3,timer=5)
   if x in (86,137,139) and s['cargo']<3:s['cargo']+=1;s.update(sfx=1,timer=10)
   if x in (93,142) and s['cargo']:
    c=s['cargo'];risk=int(x==142);s.update(cargo=0,risk=risk,deliveryflash=18 if risk else 12,sfx=5 if risk else 2,timer=20)
    v=min(9999,score(s)+10*c*c+10*c*risk);putscore(s,v);putbest(s,max(best(s),v))
    quota=3;credit=1
    if l>=3:
     if curve=='Q4':quota=QUOTA[l];credit=c
     elif curve=='Q5':quota=(0,0,0,3,3,4,4,5,5,6)[l];credit=c
     elif curve=='Q3':quota=(0,0,0,4,4,5,5,6,6,7)[l];credit=c
     elif curve=='Q2':quota=(0,0,0,5,5,6,7,8,9,10)[l];credit=c+risk
    s['delivered']+=credit
    if s['delivered']>=quota:
     advanced=True;nl=min(9,l+1);gt=(GATE if curve in ('Q4','Q5') else (0,128,120,116,112,104,100,92,84,76))[nl]
     s.update(delivered=0,level=nl,gate=gt,warn=gt-32,sfx=6);path(s)
  if not advanced and not s['flash']:
   for i in range(0,s['cargo']*2+1,2):
    x=s[f'h{i}']
    if x==44 or (x==138 and (s['clock']&127)>=s['gate']):
     xx,yy=coord(s,i);s.update(kind=i//2+1,crash_x=xx,crash_y=yy,anim=24,cargo=0,flash=24,sfx=4,timer=28,lives=s['lives']-1)
     if s['lives']==0:s['fireprev']=1
     break
 if s['timer']:s['timer']-=1
 # Frame trigger follows next physical F6 dispatch. Other registers excluded where video timing matters.
 s['bank']=bank(s);s['mapped_bank']=bank(s)
 return s

def parse(p):return [{k:int(v) for k,v in x.items()} for x in csv.DictReader(p.open())]
def audit_trace(folder,policy):
 p=Path(folder)/policy;rs=parse(p/'pv-state.csv');inputs=(p/(policy+'.inputs.bin')).read_bytes();assert len(rs)==len(inputs)
 checks=0;bad=Counter();first={};events=Counter();collisions=Counter();branches=Counter();mins={};validfields=[k for k in ADDR if k!='bank']+['mapped_bank'];witness={}
 for i,(a,b) in enumerate(zip(rs,rs[1:])):
  exp=tick(a,inputs[i]);
  for k in validfields:
   checks+=1
   if exp[k]!=b[k]:bad[k]+=1;first.setdefault(k,[a['frame'],exp[k],b[k]])
  if a['state']!=1 and b['state']==1:events['start']+=1
  if a['state']==1 and b['state']==2:events['gameover']+=1
  if b['level']>a['level']:events['level_up']+=1
  if a['phase']==7 and b['phase']==0 and a['cargo'] and a['dest'] in (93,142):events[f'delivery_{a["dest"]:02x}_cargo{a["cargo"]}']+=1
  if b['anim']==24 and a['anim']!=24:
   ii=b['kind']-1;key=f'{b["mapped_bank"]}/{b[f"h{2*ii}"]:02x}/{ii}';collisions[key]+=1;witness.setdefault(key,{'frame':b['frame'],'clock':b['clock'],'gate':b['gate'],'phase':b['phase']})
  if a['state']==1 and not a['anim'] and a['phase']==7:
   g=G[(a['level']-1)%2];x=a['dest'];
   if g['alt'][x]!=255:branches[f'{(a["level"]-1)%2}/{x:02x}/{b["dest"]:02x}']+=1
 return dict(policy=policy,frames=len(rs),transitions=len(rs)-1,checks=checks,mismatches=dict(bad),first=first,events=dict(events),collisions=dict(collisions),witnesses=witness,branches=dict(branches),maxscore=max(score(x) for x in rs),levels=sorted({x['level'] for x in rs if x['state']==1}))

def graph_geometry():
 rom=(D/'build/production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();out=[]
 for b,g in enumerate(G):
  m=rom[b*4096:b*4096+4096];codes=[(m[0x800+i//2]>>(4*(i%2)))&15 for i in range(192)];edges={(i,x) for i in range(192) for x in (g['next'][i],g['alt'][i]) if x!=255};assert all(0<=x<192 and abs(x-i) in (1,16) for i,x in edges)
  seen={35};q=deque(seen)
  while q:
   n=q.popleft()
   for x in (g['next'][n],g['alt'][n]):
    if x!=255 and x not in seen:seen.add(x);q.append(x)
  # Verify every reachable node has outgoing edge and every reachable edge stays in domain.
  assert all(g['next'][n]!=255 for n in seen)
  pf=set();offs=(0xa00,0xa30,0xa60,0xa90,0xc00,0xc30)
  for y in range(5,43):
   for x in range(40):
    k=x%20;sub,bit=(0,4+k) if k<4 else (1,11-k) if k<12 else (2,k-12)
    if m[offs[(x//20)*3+sub]+y]&(1<<bit):pf.add((x,y))
  track=set();link=set()
  for n,t in edges:
   a=(2*(n%16)+1,4*(n//16)-1);z=(2*(t%16)+1,4*(t//16)-1);dx=(z[0]>a[0])-(z[0]<a[0]);dy=(z[1]>a[1])-(z[1]<a[1]);track.add(a)
   while a!=z:
    nx=(a[0]+dx,a[1]+dy);link.add(tuple(sorted((a,nx))));track.add(nx);a=nx
  adj={tuple(sorted(((x,y),(x+dx,y+dy)))) for x,y in track for dx,dy in [(1,0),(0,1)] if (x+dx,y+dy) in track}
  extras=pf-track;attached=[x for x in extras if any((x[0]+dx,x[1]+dy) in track for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])]
  out.append(dict(bank=b,reachable_nodes=len(seen),directed_edges=len(edges),track_cells=len(track),track_edges=len(link),missing_track=sorted(track-pf),spurious_track_edges=sorted(adj-link),extra_pf_cells=len(extras),extra_adjacent_to_rail=sorted(attached),extra_pf=sorted(extras),all_events_reachable=all(x in seen for x in [86,137,139,93,142,44,138]),codes=sorted(set(codes))))
 return out

def reachability():
 # Abstract state (history, destination, substep, cargo, immunity). Every active step admits
 # arbitrary switch and gate, independent of clock and level. Optional reset at each loaded delivery.
 out=[]
 for b,g in enumerate(G):
  start=(tuple(H0),36,0,0,0);seen={start};todo=deque([start]);hits=set();edges=0
  while todo:
   h,n,p,c,im=todo.popleft();p=(p+1)%8;im=max(im-1,0);nexts=[n]
   if p==0:
    h=(n,)+h[:6];nexts=[g['next'][n]]+([g['alt'][n]] if g['alt'][n]!=255 else [])
    if n in (86,137,139):c=min(3,c+1)
    if n in (93,142) and c:
     c=0;edges+=1
   for dest in nexts:
    for gateclosed in (False,True) if im==0 and 138 in h[0:2*c+1:2] else (False,):
     hit=next(((j,x) for j,x in enumerate(h[0:2*c+1:2]) if not im and (x==44 or x==138 and gateclosed)),None)
     if hit is None:z=(h,dest,p,c,im)
     else:hits.add((hit[1],hit[0]));z=(h,dest,p,0,24)
     edges+=1
     if z not in seen:seen.add(z);todo.append(z)
  out.append(dict(bank=b,states=len(seen),edges=edges,possible=sorted([f'{x:02x}/{i}' for x,i in hits]),impossible=sorted([f'{x:02x}/{i}' for x in [44,138] for i in range(4) if (x,i) not in hits]),domain_closed=all(0<=s[1]<192 for s in seen)))
 return out
if __name__=='__main__':
 out={'geometry':graph_geometry(),'reachability':reachability(),'traces':[audit_trace(R/'convergence/CI_B5',p) for p in ['pv-nine','strategic']]}
 (D/'independent_oracle.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
