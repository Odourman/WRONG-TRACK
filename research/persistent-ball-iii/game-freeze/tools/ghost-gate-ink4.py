"""Remove the shared ochre gate-arm ink without changing wagon masks or violet/red gate geometry."""
from pathlib import Path
import sys
S=Path(sys.argv[1])/'src'; p=S/'bank0.asm';t=p.read_text()
# Keep HMOVE and the visible leading line unchanged; prepare before polling VBLANK.
t=t.replace('        jmp Wait\n','        jmp GateInkMask\n')
t=t.replace('GPrepare: lda (From),y\n        sta Index','GPrepare: lda ($f6),y        ; same 5 cycles and non-crossing address\n        sta Index')
code=[
('GateInkMask','lda #0',[0xa9,0]),('', 'sta $f6',[0x85,0xf6]),
('', 'lda #$f8',[0xa9,0xf8]),('', 'bit Counter1',[0x24,0xe0]),('', 'bmi GateInkStore',[0x30,None]),('', 'lda From+1',[0xa5,0xe2]),
('GateInkStore','sta $f7',[0x85,0xf7]),('', 'jmp Wait',[0x4c,0x5d,0xf1])]
best=None
for start in (0xf564,0xf565):
 def search(i,pc,ins,loc,rels,count):
  global best
  if pc>0xf59d or (best and count>=best[0]):return
  if i==len(code):
   for j,l in rels:
    d=loc[l]-j-1
    if not -128<=d<=127 or ((j&1) and (d&2)):return
   best=(count,start,pc,ins);return
  lb,s,raw=code[i]
  for n in (0,1,2):
   if i==0 and n:continue
   j=pc+n
   if any(v is not None and (j+k)&1 and v&2 for k,v in enumerate(raw)):continue
   search(i+1,j+len(raw),ins+[(lb,n,s)],dict(loc,**({lb:pc} if lb else {})),rels+([(j+1,s.split()[-1])] if raw[-1] is None else []),count+n)
 search(0,start,[],{},[],0)
assert best
pads,start,end,ins=best
print('parity',pads,hex(start),hex(end))
ref=Path('/tmp/III_FOUR_OS16/build/bank0.bin').read_bytes()
def raw(a,b):
 return ''.join('        .byte '+','.join(f'${n:02x}' for n in ref[i-0xf000:min(i+16,b)-0xf000])+'\n' for i in range(a,b,16))
a=t.index('        org $f55a\n');b=t.index('GlyphHigh:',a)
q='        org $f55a\n'+raw(0xf55a,start)
for lb,n,s in ins:
 if lb:q+=lb+':\n'
 q+='        clv\n'*n+'        '+s+'\n'
q+=raw(end,0xf5a4)
p.write_text(t[:a]+q+t[b:])
