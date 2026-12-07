from independent_model import *
import multiprocessing as mp,itertools
ORIG=json.loads((R/'convergence/B1/production/graphs.json').read_text())
CURVES=['F2','Q2','Q3','Q4','Q5','B5'];PROFILES=['safe','informed','novice','risk_always'];SEEDS=range(120701,120707)
def run(args):
 c,p,seed=args;g=G if c=='B5' else ORIG;curve='Q4' if c=='B5' else c;rng=random.Random(seed);s={k:0 for k in ADDR};init(s);s.update(guard=165);maxl=1;t9=None;cr=0;cap=None;de=0;decision=0;wit={};trace=[]
 for t in range(24000):
  if s['state']==2:break
  bankid=(s['level']-1)%2;b=g[bankid];x=s['dest'];ph=s['phase'];code=0
  if ph==0 and b['alt'][x]!=255:
   main=x==(0x20+b['A']);third=x==(0x20+b['B']);gate=x==(0x50+b['C']);
   if main or third:decision=int(p!='novice' or rng.random() < (.84 if main else .77))
   elif gate:
    arrival=(s['clock']+(0x5e-x)*8)&127
    clear=s['gate']==128 or arrival+24<s['gate']
    decision=int(p=='risk_always' or p=='informed' and clear or p=='novice' and rng.random()<.30)
   else:decision=0
  if b['alt'][x]!=255:code=decision
  old=s;s=tick(s,code,curve,g);trace.append(code);de+=score(s)>score(old)
  if s['lives']<old['lives']:
   cr+=1;idx=s['kind']-1;key=f'{bankid}/{s[f"h{2*idx}"]:02x}/{idx}';wit.setdefault(key,{'t':t+1,'level':s['level'],'clock':s['clock'],'gate':s['gate'],'phase':s['phase']})
  maxl=max(maxl,s['level']);
  if maxl==9 and t9 is None:t9=t+1
  if score(s)==9999 and cap is None:cap=t+1
 if c=='B5' and any(k.endswith('/8a/0') for k in wit):
  # State-only witness, not actual emulator unless independently replayed.
  (D/f'gate_witness_{p}_{seed}.bin').write_bytes(bytes(trace))
 return dict(curve=c,profile=p,seed=seed,frames=t+1,level=maxl,t9=t9,crashes=cr,score=score(s),cap=cap,deliveries=de,witnesses=wit)
if __name__=='__main__':
 with mp.Pool(6) as pool:rs=list(pool.imap(run,itertools.product(CURVES,PROFILES,SEEDS),chunksize=2))
 (D/'holdout_independent.json').write_text(json.dumps(rs,indent=2));su=[]
 for c,p in itertools.product(CURVES,PROFILES):
  a=[r for r in rs if (r['curve'],r['profile'])==(c,p)];ts=[r['t9'] for r in a if r['t9']];su.append(dict(curve=c,profile=p,n=len(a),L9=len(ts),median_t9=statistics.median(ts) if ts else None,median_score=statistics.median(r['score'] for r in a),median_crashes=statistics.median(r['crashes'] for r in a)))
 (D/'holdout_summary.json').write_text(json.dumps(su,indent=2));print(json.dumps(su,indent=2));print('B5 witnesses',[(r['profile'],r['seed'],r['witnesses']) for r in rs if r['curve']=='B5' and any(k.endswith('/8a/0') for k in r['witnesses'])])
