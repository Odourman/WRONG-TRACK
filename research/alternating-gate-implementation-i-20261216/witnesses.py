from run_native import *
def job(p,side):
 s=(p/'run.cmd').read_text();ls=s.splitlines()
 for i,l in enumerate(ls):
  if l.startswith('POKE 0xc0 '):
   t=l.split();v=[int(x,16) for x in t[2:]];v[4]=(v[4]&127)|(side<<7);v[11]&=191;v[12]=(v[12]&7)|96;ls[i]='POKE 0xc0 '+' '.join(hex(x) for x in v);break
 return run('AG1-M',p.name+f'-side{side}','\n'.join(ls)+'\n',cap=200,detail=100,timeout=35)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as p:list(p.map(lambda k:job(*k),[(s,a) for s in sorted((B/'verify/independent').glob('physical*')) for a in range(2)]))
