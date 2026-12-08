import csv, json, hashlib, random, re
from pathlib import Path
R=Path(__file__).parent
banks={v:(R/'native'/v/'rom.bin').read_bytes() for v in ['B5','B6']}
def symbols(v,b):
 return {m[1]:int(m[2],16) for line in (R/'native'/v/f'bank{b}.sym').read_text().splitlines() if (m:=re.match(r'^(\w+)\s+([0-9a-fA-F]{4})\b',line))}
# Minimal independently written NMOS-6502 subset. Decimal mode not used by these routines.
# Direct RAM model, no TIA or RIOT, one bank, instruction cycles only.
class CPU:
 def __init__(self,rom,pc,a=0,x=0,y=0,seed=0):
  self.m=bytearray(random.Random(seed).randbytes(65536));self.m[0xf000:]=rom;self.pc=pc;self.a=a;self.x=x;self.y=y;self.c=0;self.z=0;self.n=0;self.sp=253;self.cy=0;self.reads=[];self.writes=[];self.depth=0
 def b(self):v=self.m[self.pc];self.pc+=1;return v
 def w(self):return self.b()|(self.b()<<8)
 def nz(self,v):v&=255;self.z=v==0;self.n=bool(v&128);return v
 def read(self,a):self.reads.append(a);return self.m[a]
 def put(self,a,v):self.writes.append(a);self.m[a]=v&255
 def idx(self,a,i):self.cy+=int((a&255)+i>255);return (a+i)&65535
 def ind(self):a=self.b();return self.m[a]|self.m[(a+1)&255]<<8
 def compare(self,a,b):self.c=a>=b;self.nz(a-b)
 def push(self,v):self.m[0x100+self.sp]=v;self.sp=(self.sp-1)&255
 def pull(self):self.sp=(self.sp+1)&255;return self.m[0x100+self.sp]
 def step(self):
  pc=self.pc;o=self.b();self.cy+=2
  if o==0xaa:self.x=self.nz(self.a)
  elif o==0xa8:self.y=self.nz(self.a)
  elif o==0x8a:self.a=self.nz(self.x)
  elif o==0x98:self.a=self.nz(self.y)
  elif o==0x4a:self.c=self.a&1;self.a=self.nz(self.a>>1)
  elif o==0x18:self.c=0
  elif o==0x38:self.c=1
  elif o==0xe8:self.x=self.nz(self.x+1)
  elif o==0xc8:self.y=self.nz(self.y+1)
  elif o==0xca:self.x=self.nz(self.x-1)
  elif o==0xea:pass
  elif o==0xa9:self.a=self.nz(self.b())
  elif o==0xa2:self.x=self.nz(self.b())
  elif o==0xa0:self.y=self.nz(self.b())
  elif o==0xa5:self.a=self.nz(self.read(self.b()));self.cy+=1
  elif o==0xa6:self.x=self.nz(self.read(self.b()));self.cy+=1
  elif o==0xa4:self.y=self.nz(self.read(self.b()));self.cy+=1
  elif o==0xb5:self.a=self.nz(self.read((self.b()+self.x)&255));self.cy+=2
  elif o==0xbd:self.a=self.nz(self.read(self.idx(self.w(),self.x)));self.cy+=2
  elif o==0xb9:self.a=self.nz(self.read(self.idx(self.w(),self.y)));self.cy+=2
  elif o==0x85:self.put(self.b(),self.a);self.cy+=1
  elif o==0x86:self.put(self.b(),self.x);self.cy+=1
  elif o==0x95:self.put((self.b()+self.x)&255,self.a);self.cy+=2
  elif o==0x91:self.put((self.ind()+self.y)&65535,self.a);self.cy+=4
  elif o==0x29:self.a=self.nz(self.a&self.b())
  elif o==0x1d:self.a=self.nz(self.a|self.read(self.idx(self.w(),self.x)));self.cy+=2
  elif o==0x11:self.a=self.nz(self.a|self.read(self.idx(self.ind(),self.y)));self.cy+=3
  elif o in (0x69,0x79):
   v=self.b() if o==0x69 else self.read(self.idx(self.w(),self.y));self.cy+=0 if o==0x69 else 2
   t=self.a+v+self.c;self.c=t>255;self.a=self.nz(t)
  elif o==0xc9:self.compare(self.a,self.b())
  elif o==0xc0:self.compare(self.y,self.b())
  elif o==0xe0:self.compare(self.x,self.b())
  elif o==0xe6:a=self.b();self.put(a,self.nz(self.read(a)+1));self.cy+=3
  elif o in (0x90,0xb0,0xf0,0xd0,0x10,0x30):
   d=self.b();d=d if d<128 else d-256
   if {0x90:not self.c,0xb0:self.c,0xf0:self.z,0xd0:not self.z,0x10:not self.n,0x30:self.n}[o]:
    p=self.pc;self.pc=(p+d)&65535;self.cy+=1+int(p>>8!=self.pc>>8)
  elif o==0x4c:self.pc=self.w();self.cy+=1
  elif o==0x20:a=self.w();r=self.pc-1;self.push(r>>8);self.push(r&255);self.pc=a;self.cy+=4;self.depth+=1
  elif o==0x60:
   self.cy+=4
   if self.depth==0:return False
   self.pc=((self.pull()|(self.pull()<<8))+1)&65535;self.depth-=1
  else:raise ValueError(f'unsupported {o:02x} at {pc:04x}')
  return True
 def run(self,stop=None):
  for i in range(500):
   if self.pc==stop:return
   if not self.step():return
  raise ValueError('timeout')
G=json.loads((R/'native/B6/production/graphs.json').read_text())
fonts=[[7,5,5,5,7],[2,6,2,2,7],[6,1,7,4,7],[6,1,3,1,6],[5,5,7,1,1],[7,4,6,1,6],[3,4,7,5,7],[7,1,2,2,2],[7,5,7,5,7],[7,5,7,1,6]]
def mirror(x):return ((x&1)<<2)|(x&2)|((x&4)>>2)
def glyph(a,rev):
 h,l=a>>4,a&15
 if rev:return bytes(mirror(fonts[h][i]) | (mirror(fonts[l][i])<<4) for i in range(5))
 return bytes((fonts[h][i]<<5)|(fonts[l][i]<<1) for i in range(5))
summary={};delta=[]
for i,(a,b) in enumerate(zip(banks['B5'],banks['B6'])):
 if a!=b:delta.append([i//4096,hex(0xf000+i%4096),a,b])
with (R/'byte_delta.csv').open('w') as f:w=csv.writer(f);w.writerow(['bank','address','B5','B6']);w.writerows(delta)
summary['delta_by_bank']=[sum(r[0]==b for r in delta) for b in range(4)]
rows=[]; hr=[]; caller=[]
for v,rom in banks.items():
 for b in range(2):
  block=rom[b*4096:(b+1)*4096];s=symbols(v,b)
  for n in range(256):
   c=CPU(block,s['NextAltPacked'],x=n,seed=n);c.run();want=(G[b]['next'][n],G[b]['alt'][n]) if n<192 else (255,255)
   rows.append([v,b,n,c.m[s['Dest']],c.a,*want,c.cy,c.m[s['Dest']]==want[0] and c.a==want[1]])
   for armed in range(2):
    c=CPU(block,s['AdvanceNode'],seed=n*2+armed);c.m[s['Dest']]=n;c.m[s['Armed']]=armed;c.m[s['Sfx']]=5;c.m[s['SfxTimer']]=9;c.run(s['NodeEvents']);expected=want[1] if armed and want[1]!=255 else want[0];used=bool(armed and want[1]!=255)
    actual=(c.m[s['Dest']],c.m[s['Armed']],c.m[s['Sfx']],c.m[s['SfxTimer']],c.m[s['Hist']],c.m[s['Phase']],c.sp)
    exp=(expected,0 if used else armed,3 if used else 5,5 if used else 9,n,0,253)
    caller.append([v,b,n,armed,str(actual),str(exp),c.cy,actual==exp])
  for hi in range(10):
   for lo in range(10):
    a=16*hi+lo
    for rev in range(2):
     for ptr in [0x95,0x9a,0xa4,0xa9]:
      c=CPU(block,s['HudPair'],a=a,seed=ptr+rev+a);c.m[s['HudPtr']]=ptr;c.m[s['HudReverse']]=rev;c.run();expected=glyph(a,rev);got=bytes(c.m[ptr:ptr+5]);valid=set(c.writes)<={0x8f,0xb9,0xba,0xbb,*range(ptr,ptr+5)}
      hr.append([v,b,a,rev,ptr,got.hex(),expected.hex(),c.cy,valid and got==expected])
for name,header,data in [('decoder',['rom','bank','node','next','alt','expected_next','expected_alt','cycles','pass'],rows),('caller',['rom','bank','node','armed','actual','expected','cycles','pass'],caller),('hud',['rom','bank','bcd','reverse','target','actual','expected','cycles','pass'],hr)]:
 with (R/(name+'.csv')).open('w') as f:w=csv.writer(f);w.writerow(header);w.writerows(data)
 summary[name]={v:{'cases':len(q:=[r for r in data if r[0]==v]),'fails':sum(not r[-1] for r in q),'cycles':[min(r[-2] for r in q),max(r[-2] for r in q)]} for v in banks}
# Mutate diagnostic copies only: neutralize B6 guard; alter glyph source operand.
neg={}
for b in range(2):
 block=bytearray(banks['B6'][4096*b:4096*(b+1)]);s=symbols('B6',b)
 off=s['NextAltPacked']-0xf000;block[off:off+4]=b'\xea'*4
 count=0
 for n in range(192,256):
  c=CPU(block,s['NextAltPacked'],x=n,seed=n);c.run();count+=(c.m[s['Dest']],c.a)!=(255,255)
 neg[f'guard_b{b}']=count
 block=bytearray(banks['B6'][4096*b:4096*(b+1)]);off=s['HudPairNorm']-0xf000;assert block[off]==0xbd;block[off+1]=(block[off+1]+1)&255
 count=0
 for a in range(100):
  bcd=(a//10)*16+a%10;c=CPU(block,s['HudPair'],a=bcd,seed=a);c.m[0x8e]=0x95;c.m[0xbc]=0;c.run();count+=bytes(c.m[0x95:0x9a])!=glyph(bcd,0)
 neg[f'hud_b{b}']=count
summary['negative']=neg
(R/'delta-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
