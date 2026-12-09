"""Search 7 permanent barriers, 3 on outer/inner and 1 on middle.
A same-lane train necessarily encounters >=3 distinct barriers (outer/inner)
or 2 opposing-loco encounters and 1 barrier (middle), subject to contact latches.
Finite-state collision-free reachability from reset with actual R1 masks.
"""
from model import *
from collections import deque
import random,time
G=graph(3);XY=G['xy'];E=G['ids'][1];N=len(XY);C=[tuple(choices(G,h)) for h in range(N)]
start=(tuple(G['ids'][0][-i%len(G['ids'][0])] for i in range(TRAIN)),32,False)
E_D=[[y==XY[E[p]][1] and abs(x-XY[E[p]][0])<=1 for x,y in XY] for p in range(64)]
sectors=[]
for l,path in enumerate(G['ids']):
    sw=[path.index(row[l]) for row in G['switches']]+[len(path)];c=[]
    for i in range(4):
        c.append([XY[j] for j in path[sw[i]+2:sw[i+1]-1] if l!=0 or j not in start[0]])
    sectors.append(c)
def analyze(B,full=False):
    B_D=[any(y==by and abs(x-bx)<=1 for bx,by in B) for x,y in XY]
    D=[[a or b for a,b in zip(B_D,e)] for e in E_D]
    if any(D[start[1]][i] for i in start[0]):return None
    q=deque([start]);ix={start:0};states=[start];edges=[];station=set()
    while q:
        h,p,a=q.popleft(); p=(p-1)%64; ne=[]
        for n in C[h[0]]:
            nh=(n,)+h[:-1]
            if any(D[p][j] for j in nh):continue
            na=a or G['arm'][n];arr=bool(na and G['station'][n]);na=bool(na and not arr);z=(nh,p,na)
            if z not in ix:ix[z]=len(states);states.append(z);q.append(z)
            j=ix[z];ne.append((j,arr,n))
            if arr:station.add(j)
        edges.append(ne)
    if not station:return None
    pre=[[] for _ in states];deg=[len(e) for e in edges]
    for i,es in enumerate(edges):
        for j,_,__ in es:pre[j].append(i)
    q=deque(i for i,d in enumerate(deg) if d==0);dead=set(q)
    while q:
        j=q.popleft()
        for i in pre[j]:
            deg[i]-=1
            if deg[i]==0 and i not in dead:dead.add(i);q.append(i)
    if 0 in dead:return None
    V=set(range(len(states)))-dead
    q=deque();dist={};first={}
    for i in V:
        for j,arr,n in edges[i]:
            if arr and j in V:dist[i]=1;first[i]=(j,arr,n);q.append(i);break
    while q:
        j=q.popleft()
        for i in pre[j]:
            if i not in V or i in dist:continue
            dist[i]=dist[j]+1;first[i]=next(e for e in edges[i] if e[0]==j);q.append(i)
    if 0 not in dist:return None
    steps=[];laps=[];i=0
    for k in range(5000):
        if i not in first:break
        j,arr,n=first[i];h,p,a=states[i];d='outer' if n==G['outer'][h[0]] else 'inner' if n==G['inner'][h[0]] else 'none'
        if full:steps.append(dict(step=k+1,action=d,node=n,enemy=states[j][1],arrival=arr,history=states[j][0]))
        i=j
        if arr:laps.append(k+1)
        if len(laps)>=12:break
    if len(laps)<12:return None
    return dict(barriers=B,states=len(states),edges=sum(map(len,edges)),dead=len(dead),viable=len(V),station_states=len(station),station_losing=len(station-V),station_reach_from_viable=len(dist),laps=laps,steps=steps)
def main():
    rng=random.Random(2600);results=[];seen=set();starttime=time.monotonic()
    for it in range(1400):
        B=[]
        for lane in (0,1,2):
            nums=(3,0,2)[lane]
            for s in rng.sample(range(4),nums):B.append(rng.choice(sectors[lane][s]))
        B=tuple(sorted(B))
        if B in seen:continue
        seen.add(B)
        r=analyze(B)
        if r:
            results.append(r)
            if len(results)==1 or r['station_losing']<min(a['station_losing'] for a in results[:-1]):print('new best',it,{k:v for k,v in r.items() if k!='steps'},flush=True)
            if r['station_losing']==0 and r['station_states']>=4:
                print('found zero',it,flush=True);break
    results.sort(key=lambda r:(r['station_losing'],-r['station_states'],-r['viable']))
    print('tested',len(seen),'viable',len(results),'elapsed',time.monotonic()-starttime,flush=True)
    if results:
        print('best',results[0],flush=True);out=analyze(results[0]['barriers'],True);(ROOT/'layout_selected5.json').write_text(json.dumps(out,indent=2)+'\n')
    (ROOT/'layout_search5.json').write_text(json.dumps(dict(tested=len(seen),viable=len(results),ranked=results),indent=2)+'\n')
if __name__=='__main__':main()
