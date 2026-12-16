from pathlib import Path
import hashlib,subprocess,re,json,difflib
R=Path(__file__).resolve().parents[1]; P=Path(__file__).resolve().parent; S=R/'old/evidence/AG1-M'; D=R/'kit/kit/bin/dasm'
assert (P/'smoke.exit').read_text().strip()=='0' and 'SMOKE_PASS' in (P/'smoke.log').read_text()
assert hashlib.sha256((S/'game.bin').read_bytes()).hexdigest()=='9e888b49f6f6255c19752b7b9c0929a0837bae6a6e13830603a8cb0acc00b00e'
def build(v,src):
 d=P/'builds'/v;d.mkdir(parents=True,exist_ok=True)
 for i,s in enumerate(src):
  (d/f'bank{i}.asm').write_text(s)
  r=subprocess.run([str(D),f'bank{i}.asm','-f3',f'-obank{i}.bin',f'-lbank{i}.lst',f'-sbank{i}.sym'],cwd=d,capture_output=True,text=True);(d/f'build{i}.log').write_text(r.stdout+r.stderr);assert r.returncode==0,(v,i,r.stdout,r.stderr)
 b=b''.join((d/f'bank{i}.bin').read_bytes() for i in range(4));assert len(b)==16384;(d/'game.bin').write_bytes(b);base=(S/'game.bin').read_bytes(); info={'sha256':hashlib.sha256(b).hexdigest(),'bankdiff':[sum(x!=y for x,y in zip(base[i*4096:(i+1)*4096],b[i*4096:(i+1)*4096])) for i in range(4)]};(d/'identity.json').write_text(json.dumps(info,indent=2));print(v,info)
 (d/'delta.diff').write_text(''.join(''.join(difflib.unified_diff((S/f'bank{i}.asm').read_text().splitlines(True),s.splitlines(True),f'M/bank{i}.asm',f'{v}/bank{i}.asm')) for i,s in enumerate(src)))
 return d
src=[(S/f'bank{i}.asm').read_text() for i in range(4)]
build('M',src);assert (P/'builds/M/game.bin').read_bytes()==(S/'game.bin').read_bytes()
a=src.copy();s=a[0];start=s.index('NoSettle:');end=s.index('Position:',start)
s=s[:start]+'''NoSettle:bit $285
        bmi OverExpired
        lda $284
        beq OverExpired
        cmp #6
        bcc WaitOver
        cmp #38
        bcs OverExpired
        ldx Flags
        beq WaitOver
        inc Flags
        cmp #9
        bcc PartialMark
        inc Flags
PartialMark:jsr MarkBank
        bit $285
        bmi OverExpired
        lda $284
        beq OverExpired
        cmp #38
        bcs OverExpired
WaitOver:lda $284
        bne WaitOver
OverExpired:jmp Frame
        org $f2e8
'''+s[end:];s=s.replace('jmp NoEarly','jmp WaitOver');a[0]=s;build('RA',a)
b=a.copy();s=b[0]
start=s.index('GateAdvance:');end=s.index('GateGuard:',start)
entry=s[start:end].replace('beq GateGuard\n        rts\nGateBad:rts','bne GateBad\n        jmp GateGuard\nGateBad:rts')
s=s[:start]+s[end:];s=s.replace('        org $fc5e', '        org $fc42\n'+entry+'        org $fc5e',1)
start=s.index('GateGuard:');end=s.index('GateClose:',start);g=s[start:end]
for i in range(2):
 for addr,tag in [(f'Hist{i}+4',f'Seat{i}'),(f'Hist{i},x',f'Scan{i}')]:
  old=f'lda {addr}\n        eor Tmp3\n        cmp #66\n        beq GateBlocked\n        cmp #72\n        beq GateBlocked'
  new=f'lda {addr}\n        and #$f5\n        cmp #$40\n        bne BReject{tag}\n        lda {addr}\n        eor Tmp3\n        cmp #66\n        beq GateBlocked\n        cmp #72\n        beq GateBlocked\nBReject{tag}:'
  assert old in g;g=g.replace(old,new)
s=s[:start]+g+s[end:]
start=s.index('GateClose:');end=s.index('GateBlocked:',start);close=s[start:end].replace('GateClose:','GateCloseFar:');s=s[:start]+'GateClose:jmp GateCloseFar\n'+s[end:];s=s.replace('        org $f55a','        org $f548\n'+close+'        org $f55a',1)
b[0]=s
assert [n for n in range(256) if n&0xf5==0x40]==[64,66,72,74]
for side in range(2):
 for n in range(256):assert ((n&0xf5)==0x40 and (n^(2*side)) in (66,72))==((n^(2*side)) in (66,72))
build('RAB',b)
# R3 is conditional: only invoke after measured RAB failure. Full3 only on Z (phase 0) path.
import sys
if '--with-c' in sys.argv:
 c=b.copy();s=c[1]
 def full(owner):
  out=''
  for i in range(3):
   j=3*owner+i
   out+=f'        ldx Hist{owner}+{i+1}\n        lda Hist{owner}+{i}\n        jsr ZCar{owner}\n        sta YCoords+{j}\n        stx XCoords+{j}\n'
  return out
 # Owner0: preserve head/direction code; relocate the old partial block without moving the next table.
 start=s.index('ZH0:');end=s.index('        align 256\nVert0:',start)
 old=s[start:end];partial=old[old.index('        cmp #8'):];partial='ZPartial0:\n'+partial
 new='''ZH0:   sty HeadDir0
        lda Joy0
        and #$18
        cmp #24
        bne ZPartial0Stub
'''+full(0)+'''        jmp ZTrain1
ZPartial0Stub:jmp ZPartial0
'''
 s=s[:start]+new+s[end:]
 # Owner1: relocate only dispatch/active prefix/full3 into existing NodeY tail gap; keep original wait and partial handlers.
 start=s.index('ZTrain1:');end=s.index('        align 256\nEast0:',start);old=s[start:end]
 wait=old[old.index('        bit HeadDir1'):old.index('ZActive1:')];head=old[old.index('ZActive1:'):old.index('        cmp #8')];part1=old[old.index('        cmp #8'):]
 new='ZWait1:\n'+wait+'ZPartial1:\n'+part1
 s=s[:start]+new+s[end:]
 insertion=s.index('        align 256\nNodeY:');s=s[:insertion]+'        org $fa8b\n'+partial+s[insertion:]
 insertion=s.index('        org $fc00');s=s[:insertion]+'''        org $fb8b
ZTrain1:
        lda Lives
        and #$20
        beq ZActive1
        jmp ZWait1
'''+head+'''        cmp #24
        bne ZPartial1Stub
'''+full(1)+'''        jmp Done5
ZPartial1Stub:jmp ZPartial1
'''+s[insertion:]
 c[1]=s;build('RABC',c)
