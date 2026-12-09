"""WRONG TRACK R1 discrete physical graph and prospective route oracle.
No external libraries. Every step traverses exactly one adjacent physical cell.
"""
from collections import defaultdict, Counter
from itertools import product
import json, pathlib
ROOT=pathlib.Path(__file__).parent
RECTS=[(4,35,4,21),(9,30,7,18),(14,25,10,15)]
MID_X=20; MID_Y=12; SPACING=3; TRAIN=10

def loop(rect):
    l,r,t,b=rect
    return ([(x,b) for x in range(MID_X,l,-1)]+[(l,y) for y in range(b,t,-1)]+[(x,t) for x in range(l,r)]+[(r,y) for y in range(t,b)]+[(x,b) for x in range(r,MID_X,-1)])

def graph(n):
    loops=[loop(r) for r in RECTS[:n]]; xy=[]; nxt=[]; outer=[]; inner=[]; station=[]; arm=[]; lanes=[]; ids=[]
    def add(p,la):
        i=len(xy); xy.append(p); nxt.append(255);outer.append(255);inner.append(255);station.append(0);arm.append(0);lanes.append(la);return i
    for k,path in enumerate(loops):
        ids.append([add(p,k) for p in path]);
        for i,j in enumerate(ids[-1]):nxt[j]=ids[-1][(i+1)%len(path)]
        station[ids[-1][0]]=1;arm[ids[-1][path.index((MID_X,RECTS[k][2]))]]=1
    switches=[]
    for side in range(4):
        row=[]
        for k,(l,r,t,b) in enumerate(RECTS[:n]):
            p=[(MID_X,b),(l,MID_Y),(MID_X,t),(r,MID_Y)][side]; row.append(ids[k][loops[k].index(p)])
        switches.append(row)
        for k in range(n-1):
            for a,b,alt in [(row[k],row[k+1],inner),(row[k+1],row[k],outer)]:
                x,y=xy[a];tx,ty=xy[b];dx=(tx>x)-(tx<x);dy=(ty>y)-(ty<y);chain=[]
                while (x+dx,y+dy)!=(tx,ty):
                    x+=dx;y+=dy;chain.append(add((x,y),-1))
                alt[a]=chain[0] if chain else b
                for i,j in enumerate(chain):nxt[j]=chain[i+1] if i+1<len(chain) else b
    assert len(xy)<255 and all(v!=255 for v in nxt)
    for i in range(len(xy)):
        for j in (nxt[i],outer[i],inner[i]):
            if j!=255:assert sum(abs(a-b) for a,b in zip(xy[i],xy[j]))==1
    return dict(xy=xy,nxt=nxt,outer=outer,inner=inner,station=station,arm=arm,lanes=lanes,ids=ids,switches=switches)

def hazards(n,pattern):
    # Permanent barriers far from junctions. Alternate patterns investigated.
    candidates=[[(12,4),(27,21),(16,7)],[(4,8),(30,14),(23,10)],[(28,4),(9,15),(14,13)]]
    return [p for p in candidates[pattern] if any(p in loop(r) for r in RECTS[:n])]

def choices(g,h):return set([g['nxt'][h]]+[v for v in [g['outer'][h],g['inner'][h]] if v!=255])

def safe_route(g,blocks,phase,lane=0,enemy_lane=1,max_steps=180,start_history=None):
    """BFS across actual cell occupancy, time, previous trail and lap arm.
    Same step clock for both trains; reverse enemy, no hidden lane switch.
    First station arrival after passing top. Conservative enemy width (+/-1 x).
    """
    ids=g['ids']; xy=g['xy']; eids=ids[enemy_lane]; ep=[xy[i] for i in eids]; E=len(ep)
    if start_history is None: start_history=tuple(ids[lane][-i%len(ids[lane])] for i in range(TRAIN))
    blocks=set(blocks)
    def safe(hist,t):
        ex,ey=ep[(phase-t)%E]
        return all((x,y) not in blocks and not(y==ey and abs(x-ex)<=1) for x,y in map(xy.__getitem__,hist))
    if not safe(start_history,0):return None
    states={(start_history,False):''}
    for t in range(1,max_steps+1):
        ns={}
        for (h,armed),route in states.items():
            for a in choices(g,h[0]):
                nh=(a,)+h[:-1]
                if not safe(nh,t):continue
                na=armed or bool(g['arm'][a]); cmd='o' if a==g['outer'][h[0]] else 'i' if a==g['inner'][h[0]] else '.'
                if na and g['station'][a]:return t,route+cmd,nh
                ns.setdefault((nh,na),route+cmd)
        states=ns
        if not states:return None
    return None

def run():
    result=[]
    for n in (2,3):
        g=graph(n); E=len(g['ids'][1]); print('nodes',n,len(g['xy']),'enemy period',E,flush=True)
        for p in range(3):
            B=hazards(n,p); ok=bad=invalid=0; lengths=[]; witnesses=[]
            for lane,phase in product(range(n),range(E)):
                h=tuple(g['ids'][lane][-i%len(g['ids'][lane])] for i in range(TRAIN)); ex,ey=g['xy'][g['ids'][1][phase]]
                if any(g['xy'][i] in B or (g['xy'][i][1]==ey and abs(g['xy'][i][0]-ex)<=1) for i in h):invalid+=1;continue
                sol=safe_route(g,B,phase,lane)
                if sol:ok+=1;lengths.append(sol[0]);witnesses.append([lane,phase,sol[0],sol[1]])
                else:bad+=1
            rec=dict(lanes=n,pattern=p,barriers=B,safe=ok,dead=bad,invalid=invalid,min_steps=min(lengths,default=None),max_steps=max(lengths,default=None),witnesses=witnesses);result.append(rec);print({k:v for k,v in rec.items() if k!='witnesses'},flush=True)
    (ROOT/'fairness.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run()
