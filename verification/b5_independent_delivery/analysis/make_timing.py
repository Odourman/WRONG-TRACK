from pathlib import Path
import subprocess,struct,csv,json,itertools,hashlib,sys
from independent_model import *
# Reuse restricted instruction interpreter core from previous research, not its expectations or vectors.
s=(R/'convergence/logic_ext.c').read_text();s=s[:s.index('int main(')]
s+=r'''
int main(int argc,char **argv){assert(argc==5);FILE*f=fopen(argv[1],"rb");assert(f&&fread(rom,1,16384,f)==16384);fclose(f);FILE*i=fopen(argv[2],"rb"),*o=fopen(argv[3],"wb");assert(i&&o);int makehud=strtol(argv[4],0,16);int c;unsigned long long max=0;int sp=255;while(fread(ram,1,128,i)==128&&(c=fgetc(i))!=EOF){
 swcha=255;swchb=255;inpt4=255;if(c&1)swcha&=~0x20;else swcha&=~0x10;if(c&2)inpt4=0;if(c&4)swchb&=~1;
 A=X=Y=P=0;SP=255;minsp=255;cy=0;bank=M(0xae)==0?3:M(0xae)==2?2:(M(0xb0)-1)&1;M(0xaf)=bank;
 call(0xf36a);uint32_t u=cy+6;cy=0;call(bank<2?0xf97b:makehud);uint32_t h=cy+6;cy=0;call(0xf78f);uint32_t a=cy+6;assert(SP==255&&M(0xf9)==0xa5);uint32_t v[4]={u,h,a,minsp};fwrite(v,4,4,o);fwrite(ram,1,128,o);}
 fclose(i);fclose(o);return 0;}
'''
(D/'timing_harness.c').write_text(s);subprocess.run(['gcc','-O2',str(D/'timing_harness.c'),'-o',str(D/'timing_harness')],check=True)
def statebytes(s):
 r=bytearray(128)
 for k,a in ADDR.items():r[a-128]=s.get(k,0)
 return r

def run_cases(cases,name,rom,addr,graphs=G,curve='Q4'):
 inp=D/(name+'.input.bin');out=D/(name+'.out.bin');inp.write_bytes(b''.join(statebytes(s)+bytes([c]) for s,c,label in cases));subprocess.run([str(D/'timing_harness'),str(rom),str(inp),str(out),addr],check=True)
 b=out.read_bytes();assert len(b)==144*len(cases);mx=0;bad=Counter();first={};mins=255;hist=Counter();top=[];glyphchecks=0;glyphbad=0;glyph_bad_cases=[]
 for i,(s,c,label) in enumerate(cases):
  u,h,a,sp=struct.unpack_from('<IIII',b,i*144);rb=b[i*144+16:(i+1)*144];total=u+h+a;mins=min(mins,sp);hist[total]+=1
  if total>mx:mx=total;top=[dict(label=label,cycles=total,update=u,hud=h,audio=a,sp=sp,state=s,input=c)]
  if total==mx and len(top)<8:top.append(dict(label=label,cycles=total,update=u,hud=h,audio=a,sp=sp,state=s,input=c))
  want=tick(s,c,curve,graphs)
  for k,ad in ADDR.items():
   if k=='bank':continue
   if rb[ad-128]!=want[k]:bad[k]+=1;first.setdefault(k,(label,rb[ad-128],want[k]))
  # The independent HUD oracle checks only calls that rebuild; no initial stale glyph seeded for skipped path.
  if name.startswith('B5') and h>100 and want['state']==1:
   v=bytes((FONT[want['level']][j]<<5)|(FONT[QUOTA[want['level']]-want['delivered']][j]<<1) for j in range(5));got=rb[0xbe-128:0xc3-128];glyphchecks+=5
   if v!=got:glyphbad+=sum(x!=y for x,y in zip(v,got));glyph_bad_cases.append((label,got.hex(),v.hex()))
 result={'cases':len(cases),'field_checks':len(cases)*(len(ADDR)-1),'field_errors':dict(bad),'first':first,'max_cycles':mx,'min_sp':mins,'glyph_checks':glyphchecks,'glyph_errors':glyphbad,'glyph_bad_cases':glyph_bad_cases[:10],'top':top,'histogram':dict(hist)}
 (D/(name+'.json')).write_text(json.dumps(result,indent=2));print(name, {k:v for k,v in result.items() if k not in ('top','histogram','glyph_bad_cases')},flush=True);return result
if __name__=='__main__':
 for v in ('B5','B1'):
  cases=[];g=json.loads((R/f'convergence/{v}/production/graphs.json').read_text())
  for p in ('pv-nine','strategic'):
   folder=R/f'convergence/CI_{v}'/p;rs=parse(folder/'pv-state.csv');ins=(folder/(p+'.inputs.bin')).read_bytes();cases += [(s,ins[i],f'{p}/{i+1}') for i,s in enumerate(rs[:-1])]
  run_cases(cases,v+'_trace_cycles',R/f'convergence/{v}.bin','f6e5',g)
 # Deliberately overapproximate independent simultaneous-event boundary cases. Injected states, not proof of natural reachability.
 base={k:0 for k in ADDR};init(base);base.update(guard=165,best_hi=0,best_lo=0)
 cases=[]
 for l,risk,c,d,n,inp,fl in itertools.product(range(1,10),range(2),range(1,4),range(6),(0,89,999,9899,9998,9999),(0,1,2,3),(0,1)):
  if d>=QUOTA[l]:continue
  s=base.copy();s.update(level=l,gate=GATE[l],warn=GATE[l]-32,delivered=d,cargo=c,phase=7,dest=142 if risk else 93,clock=127,deliveryflash=1,risk=1,flash=fl,fireprev=0,armed=0);putscore(s,n);putbest(s,n);cases.append((s,inp,f'delivery/L{l}/risk{risk}/c{c}/d{d}/score{n}/in{inp}/flash{fl}'))
 for l,i,h,c,ph,inp in itertools.product(range(1,10),range(4),(44,138),range(1,4),range(7),(0,1,2,3)):
  if i>c:continue
  s=base.copy();s.update(level=l,gate=GATE[l],warn=GATE[l]-32,cargo=c,phase=ph,clock=127-1,flash=1,deliveryflash=1,risk=1,score_hi=0x99,score_lo=0x99,best_hi=0x99,best_lo=0x99);s[f'h{2*i}']=h
  if h==138 and GATE[l]==128:continue
  cases.append((s,inp,f'collision/L{l}/i{i}/h{h:02x}/c{c}/ph{ph}/in{inp}'))
 run_cases(cases,'B5_stress_cycles',R/'convergence/B5.bin','f6e5')
