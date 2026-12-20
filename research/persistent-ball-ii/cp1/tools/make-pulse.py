from pathlib import Path
import shutil,re
root=Path(__file__).resolve().parents[1]
src=root/'A_POSE_NOHMOVE'
for name,on in [('A_PULSE_OFF',False),('PERSISTENT_OVERLAY_NOT_REPLACEMENT',True)]:
 dst=root/name
 shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
 p=dst/'src/bank0.asm';t=p.read_text()
 def swap(old,new):
  global t
  assert t.count(old)==1,old
  t=t.replace(old,new)
 swap('ArtReflect: .byte 0,0,8,0,0,0','''; Only D3 of REFP is decoded by TIA. Reuse an existing native byte sequence.
ArtReflect = $f6d6
Finish: sta $02
        jmp HUDBottom
        nop''')
 swap('        ldy Row\n        iny\n        cpy #164\n        beq Finish','        ldy Row\n        iny\n        cpy #164\n        beq Finish')
 swap('        jmp GEPre\nFinish: sta $02\n        jmp HUDBottom\n        org $f261','        jmp GEPre\n        org $f261')
 swap('        lda Rail2,y\n        sta $0f\n        iny','''        lda Rail2,y
        sta $0f
        lda Rail2+1,y
        beq BallHold
        sta $1f            ; value 2 sets, 4 clears: no writes on intermediate rows
BallHold:
        iny'''.replace('BallHold:', f'BallHold{0}:').replace('beq BallHold','beq BallHold0'),) if False else None
 i=t.index('EvenPre:');k=t.index('OddPre:',i)
 c=t[i:k]
 assert c.count('        sta $0f\n        iny')==1
 t=t[:i]+c.replace('        sta $0f\n        iny','''        sta $0f
        lda Rail2+1,y
        beq BallHold
        sta $1f            ; value 2 sets, 4 clears: no writes on intermediate rows
BallHold:
        iny''')+t[k:]
 org='        org $f61c\n'
 a,b=t.split(org,1);table,c=b.split('GlyphLow:\n',1)
 data=[int(v,16) for v in re.findall(r'\$([a-f0-9]{2})',table)]
 assert len(data)==136
 for i in range(1,len(data),2):
  y=i+28
  data[i]=({29:2,37:4}.get(y,0) if on else 0)
 s=''.join('        .byte '+','.join(f'${n:02x}' for n in data[i:i+16])+'\n' for i in range(0,len(data),16))
 t=a+org+s+'GlyphLow:\n'+c
 p.write_text(t)
