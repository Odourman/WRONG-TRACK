from pathlib import Path
import hashlib,sys,subprocess,re,json
R=Path(__file__).resolve().parent; K=Path(sys.argv[1]).resolve(); S=R/'source'
base=(S/'base_frozen.bin').read_bytes(); assert hashlib.sha256(base).hexdigest()=='4490c9cad98caa62bee56c9f355e537dc5bbf184e9b7e5580b04ed33a27cb636'
original=(S/'bank0.asm').read_text(); prior=(S/'comparator.asm').read_text(); bands=[28,76,108,156]
def vals(s,label):
 m=re.search(r'^'+label+r':\n((?:\s*\.byte [^\n]+\n)+)',s,re.M);return m,[int(x,16) for x in re.findall(r'\$([0-9a-f]{2})',m[1])]
def setvals(s,label,v):
 m,_=vals(s,label);return s[:m.start(1)]+''.join('        .byte '+','.join(f'${x:02x}' for x in v[i:i+16])+'\n' for i in range(0,192,16))+s[m.end(1):]
single=original
for label in ['Rail1','Rail2','Closed']:
 _,v=vals(prior,label);single=setvals(single,label,v)
assert single==prior
# Variant: keep vertical junction cells exactly; reduce central double-dot using phase change on PF2 only and trim outer boundary dot (where not a vertical junction).
alt=single
for label in ['Rail1','Rail2','Closed']:
 _,v=vals(alt,label)
 for a in bands:
  for y in (a+4,a+5):
   if label=='Rail2':v[y]=0x55
   elif a in (28,156):v[y]=0xd4
 alt=setvals(alt,label,v)
res={}
for name,src in [('baseline',original),('single',single),('phase',alt)]:
 d=R/name;d.mkdir(exist_ok=True);(d/'bank0.asm').write_text(src);rom=b''
 for b in range(4):
  if b: (d/f'bank{b}.asm').write_bytes((S/f'bank{b}.asm').read_bytes())
  p=subprocess.run([str(K/'bin/dasm'),f'bank{b}.asm','-f3',f'-obank{b}.bin',f'-lbank{b}.lst',f'-sbank{b}.sym'],cwd=d,capture_output=True,check=True);(d/f'build{b}.log').write_bytes(p.stdout+p.stderr);data=(d/f'bank{b}.bin').read_bytes();assert len(data)==4096;rom+=data
 if name=='baseline':assert rom==base
 diff=[i for i,(a,b) in enumerate(zip(base,rom)) if a!=b];allowed=set()
 sym=(d/'bank0.sym').read_text()
 for label in ['Rail1','Rail2','Closed']:
  addr=int(re.search(r'^'+label+r'\s+([0-9a-f]{4})',sym,re.M)[1],16)-0xf000
  for a in bands:allowed.update(range(addr+a,addr+a+8))
 assert set(diff)<=allowed
 (d/'game.bin').write_bytes(rom);res[name]={'sha256':hashlib.sha256(rom).hexdigest(),'size':len(rom),'delta':len(diff),'per_bank':[sum(i//4096==j for i in diff) for j in range(4)],'offsets':diff}
(R/'build.json').write_text(json.dumps(res,indent=2));print({k:{a:b for a,b in v.items() if a!='offsets'} for k,v in res.items()})
