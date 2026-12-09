"""Deterministic model of fixed-lane policy, using actual contact masks and station rule."""
import json
from model import graph,TRAIN
G=graph(3); B=json.load(open('graph.json'))['barrier_mask']; XY=G['xy']; E=G['ids'][1]
def contacts(h,p,c):
 ex,ey=XY[E[p]]; m=0
 for j in h[:3*c+1]:
  x,y=XY[j];m|=B[j]
  if y==ey and abs(x-ex)<=1:m|=128
 return m
rows=[]
for lane in range(3):
 for phase in range(64):
  loop=G['ids'][lane]; h=tuple(loop[-i%len(loop)] for i in range(TRAIN));p=phase;c=3;armed=False;last=0;laps=0;score=0;first=0
  for t in range(1,len(loop)*40+1):
   h=(G['nxt'][h[0]],)+h[:-1];p=(p-1)%64;m=contacts(h,p,c)
   if m&~last:
    c-=1
    if not first:first=t
   last=m
   if c==0:break
   armed|=bool(G['arm'][h[0]])
   if armed and G['station'][h[0]]:
    laps+=1;score+=[0,100,200,500][c];c=3;armed=False;last=contacts(h,p,c)
  rows.append(dict(lane=lane,phase=phase,laps=laps,score=score,dead=c==0,steps=t,first_hit=first))
summary=[]
for lane in range(3):
 a=[r for r in rows if r['lane']==lane];summary.append(dict(lane=lane,dead=sum(r['dead'] for r in a),survived_40=sum(not r['dead'] for r in a),max_laps=max(r['laps'] for r in a)))
print(summary);json.dump(dict(summary=summary,rows=rows),open('balance.json','w'),indent=2)
