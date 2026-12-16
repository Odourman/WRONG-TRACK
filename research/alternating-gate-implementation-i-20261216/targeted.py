from pathlib import Path
import sys,collections,json,re,itertools,concurrent.futures,hashlib
from run_native import run,R,B,E,analyze
ROM=(B/'W2d/game.bin').read_bytes()
def syms(bank):
 return {x.split()[0]:int(x.split()[1],16) for x in (B/'W2d'/f'bank{bank}.sym').read_text().splitlines() if len(x.split())>=2 and re.fullmatch('[0-9a-f]{4}',x.split()[1])}
def tab(bank,label,n):
 p=4096*bank+syms(bank)[label]-0xf000;return ROM[p:p+n]
M=tab(2,'NeighborMask',139);D=(1,16,-1,-16);nodes={i for i,v in enumerate(M) if v};adj={i:[i+d for j,d in enumerate(D) if M[i]&(1<<j)] for i in nodes}
G=({66,72},{64,74}); assert len(nodes)==56 and sum(map(len,adj.values()))==120

def history(head,dest,avoid=()):
 def rec(path):
  if len(path)==4:return path+[dest]
  for n in adj[path[-1]]:
   if n not in set(path)|{dest}|set(avoid):
    p=rec(path+[n]);
    if p:return p
 return rec([head])
def far_history(avoid=(),gatefree=False):
 for n in sorted(nodes):
  if n in avoid:continue
  for d in adj[n]:
   if d in avoid:continue
   h=history(n,d,avoid)
   if h and not set(h)&set(avoid) and (not gatefree or not set(h)&(G[0]|G[1])):return h
 raise RuntimeError('no path')
def poke(addr,bs):return 'POKE '+hex(addr)+' '+' '.join(hex(x) for x in bs)+'\n'
init=(B/'runs/W2d/gate66-owner0-open/run.cmd').read_text().split('POKE 0xb9')[0]
setup_end='CPU SET PC 0xf09d\nBREAK PC 0xf0a7 & BANK 0\nRUN\nCLEAR BREAKS\nCPU SET PC 0xf0ae\n'

def event_script(node,owner,dir,side,closed,loaded,mode=1):
 h=history(node-dir,node);assert h
 other=far_history(h,True)
 H=[h,other] if owner==0 else [other,h]
 j=[0x18,0x18];j[owner]=0x18 if loaded else 0;j[1]|=side*128
 life=15+128*mode+64*closed;delay=104 if closed else 0
 # All selected histories are legal contiguous paths; non-reversal, unique within each train.
 return init+poke(0xb9,H[0]+H[1])+poke(0xc3,j+[11,0,0,18,16,2,life,delay,3,0,3,0])+setup_end+'STEP FRAME\n'*4+'QUIT\n',{'h':H,'side':side,'closed':closed,'owner':owner,'node':node,'direction':dir,'loaded':loaded,'mode':mode}

def guard_model(s):
 side,c,closed,low,fill,wait,h,j=s
 if fill:return side,c,closed,low,fill
 nxt=(c+1)%16
 if nxt==0:return side^int(closed),0,False,low,fill
 if nxt==13:
  hit=False
  for i in range(2):
   if wait&(16<<i):continue
   n=((j[i]>>3)&3)+((j[i]>>5)&3)
   hit|=bool(set(h[i][:n+1]+[h[i][4]])&G[side])
  return side,12 if hit else 13,not hit,low,fill
 return side,nxt,closed,low,fill

def guard_cases():
 # Exact guard at natural GateTick after Commit/Release; repeatedly call ONLY routine with injected state.
 # No claim of full frame timing for this isolated native routine harness.
 cases=[]; free=far_history(G[0]|G[1]);free1=far_history(set(free)|G[0]|G[1]);
 for side in range(2):
  for mode in range(2):
   for count in (0,11,12,13,14,15):
    for low in (0,7):
     cases.append({'tag':f'count-{side}-{mode}-{count}-{low}','side':side,'count':count,'closed':count>=13,'low':low,'fill':False,'wait':0,'h':[free,free1],'j':[24,24|side*128],'mode':mode})
   # Every active target, owner and reserved/occupied history index with attached+pending lengths 0..3.
   for node in sorted(G[side]):
    for own in range(2):
     for ix in range(5):
      # generate legal graph paths (5 nodes) containing gate exactly at selected history/destination index
      def search():
       for head in sorted(nodes):
        for dest in adj[head]:
         def rec(path):
          if len(path)==4:
           q=path+[dest]
           return q if q[ix]==node and not (set(q)-{node})&G[side] else None
          for n in adj[path[-1]]:
           if n in path or n==dest:continue
           v=rec(path+[n]);
           if v:return v
         h=rec([head]);
         if h:return h
      h=search();assert h
      other=far_history(set(h)|G[side]);hh=[h,other] if own==0 else [other,h]
      for attach,pending in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]:
       j=[0x18,0x18];j[own]=(attach<<3)|(pending<<5);j[1]|=side*128
       cases.append({'tag':f'guard-{side}-{mode}-{node}-{own}-{ix}-{attach}-{pending}','side':side,'count':12,'closed':False,'low':7,'fill':False,'wait':0,'h':hh,'j':j,'mode':mode})
      j=[24,24|side*128];cases.append({'tag':f'wait-{side}-{mode}-{node}-{own}-{ix}','side':side,'count':12,'closed':False,'low':0,'fill':False,'wait':16<<own,'h':hh,'j':j,'mode':mode})
   for cnt in (12,15):cases.append({'tag':f'fill-{side}-{mode}-{cnt}','side':side,'count':cnt,'closed':cnt==15,'low':7,'fill':True,'wait':0,'h':[free,free1],'j':[24,24|side*128],'mode':mode})
   # Opposite pair must not block closure, including all history positions in legal maximum train.
   for node in G[1-side]:
    h=history(node-16,node);other=far_history(set(h)|G[side]);cases.append({'tag':f'opposite-{side}-{mode}-{node}','side':side,'count':12,'closed':False,'low':3,'fill':False,'wait':0,'h':[h,other],'j':[24,24|side*128],'mode':mode})
 return cases

def guard_script(cases):
 # Get to actual post-Commit GateTick and run repeated native JSR-return loops, no frame qualification.
 pre=init+'BREAK PC 0xf29a & BANK 0\nRUN\nCLEAR BREAKS\n'
 s=pre
 for k in cases:
  s+=poke(0xb9,k['h'][0]+k['h'][1])+poke(0xc3,k['j'])+poke(0xcb,[15+128*k['mode']+64*k['closed']+k['wait'],128*k['fill']+8*k['count']+k['low']])+'CPU SET PC 0xf29a\nBREAK PC 0xf29d & BANK 0\nRUN\nCLEAR BREAKS\nCPU\nRAM\n'
 return s+'QUIT\n'

def parse_ram(log,pc):
 # debugger RAM output format fixed by archived scripts
 pattern=re.compile(r'PC='+pc+r' [^\n]*\n((?:[0-9a-f]{8}[^\n]*\n){8})',re.I)
 res=[]
 for m in pattern.finditer(log):
  bs=bytes.fromhex(' '.join(l.split('|')[0][10:].strip() for l in m[1].splitlines()));assert len(bs)==128;res.append(bs)
 return res

if __name__=='__main__':
 version=sys.argv[1];kind=sys.argv[2]; specs=[]
 if kind=='event':
  for side,group in enumerate(G):
   for node,own,di,closed,load in itertools.product(sorted(group),(0,1),(16,-16),(0,1),(True,False)):
    # only active close/fatal + both open loaded controls; all directions owners
    if not closed and not load:continue
    s,meta=event_script(node,own,di,side,closed,load)
    name=f'event-{node}-{own}-{di}-{side}-{closed}-{int(load)}'; specs.append((name,s,meta))
  # opposite pair free in CLOSED for both owners, both directions, loaded
  for side,own,di in itertools.product((0,1),(0,1),(16,-16)):
   node=sorted(G[1-side])[own];s,meta=event_script(node,own,di,side,True,True);specs.append((f'opposite-event-{node}-{own}-{di}-{side}',s,meta))
  if len(sys.argv)>3:specs=[x for x in specs if x[0].startswith(sys.argv[3])]
  (E/f'{version}_event_spec.json').write_text(json.dumps({a:m for a,s,m in specs},indent=2))
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(lambda x:run(version,x[0],x[1],cap=120,detail=120),specs))
 elif kind=='guard':
  cases=guard_cases();print('cases',len(cases)); chunks=[cases[i:i+100] for i in range(0,len(cases),100)];(E/'guard_spec.json').write_text(json.dumps(cases,indent=2));
  # test batches have injected same-frame repeated routine execution; no normal frame claim
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(lambda x:run(version,f'guard-{x[0]:02d}',guard_script(x[1]),cap=200,detail=0,timeout=25),enumerate(chunks)))
  out=[]
  for i,ch in enumerate(chunks):
   d=E/'runs'/version/f'guard-{i:02d}';ram=parse_ram((d/'run.log').read_text(),'f29d');print(i,len(ch),len(ram))
   for k,r in zip(ch,ram):
    exp=guard_model((k['side'],k['count'],k['closed'],k['low'],k['fill'],k['wait'],k['h'],k['j']));actual=(r[0x44]>>7,(r[0x4c]>>3)&15,bool(r[0x4b]&64),r[0x4c]&7,bool(r[0x4c]&128));out.append({'tag':k['tag'],'expected':exp,'actual':actual,'match':exp==actual,'preserved_j':(r[0x43],r[0x44]&127)==(k['j'][0],k['j'][1]&127),'preserved_lives':r[0x4b]&191==15+128*k['mode']+k['wait'],'preserved_hist':list(r[0x39:0x43])==k['h'][0]+k['h'][1]})
  (E/f'{version}_guard_results.json').write_text(json.dumps(out,indent=2));print('matched',sum(x['match'] for x in out),'/',len(out),'of',len(cases),'preserve',sum(all(x[k] for k in ['preserved_j','preserved_lives','preserved_hist']) for x in out))
