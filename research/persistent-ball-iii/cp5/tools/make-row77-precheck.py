from pathlib import Path
import shutil,re
P=Path(__file__).resolve().parents[1]
src=P/'III_ALL6_INLINE'; dst=P/'III_SEAM_ROW77_PRECHECK'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def swap(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
a,b=t.split('        org $f61c\n',1);tab,c=b.split('GlyphLow:\n',1)
n=[int(x,16) for x in re.findall(r'\$([a-f0-9]{2})',tab)]
assert len(n)==136
for i in range(1,len(n),2): n[i]={77:0x82,85:0x80}.get(28+i,0)
t=a+'        org $f61c\n'+''.join('        .byte '+','.join(f'${d:02x}' for d in n[i:i+16])+'\n' for i in range(0,len(n),16))+'GlyphLow:\n'+c
p.write_text(t)
for i in (1,2):
 p=dst/'src'/f'bank{i}.asm';t=p.read_text()
 t=swap(t,'        lda #11\n        sta $ef','        lda #59\n        sta $ef')
 if i==1:
  t=swap(t,'        lda YCoords,y\n        cmp #29','        lda YCoords,y\n        cmp #77')
  t=swap(t,'        lda YCoords,x\n        cmp #37\n        bcc BallTopUnsafe','        lda YCoords,x\n        sec\n        sbc #77\n        clc\n        adc #7\n        cmp #15\n        bcc BallTopUnsafe')
 p.write_text(t)
p=dst/'src/bank3.asm';t=p.read_text()
t=swap(t,'''BallElig1:
        lda Ends
        cmp #29
        bne ReturnBank
        lda Ends+1
        cmp #37
        bne ReturnBank
        jmp BallElig2
MotionMixFail:
        lda #0
        rts''','''BallElig1:
        ldy #255
        lda #77
BallFind77:
        iny
        cmp Ends,y
        bcc ReturnBank
        bne BallFind77
        jmp BallSpan77
MotionMixFail:
        lda #0
        rts''')
t=swap(t,'BoundLo8:\n        .byte $11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40,$40,$80,$80','''BoundLo8 = $f400
BallSpan77:
        lda Ends+1,y
        cmp #85
        beq BallExtent77
        jmp ReturnBank
BallExtent77:
        jmp BallExt77Tail
        org $f40d
        .byte $40,$80,$80''')
t=swap(t,'        org $f6c1','''        org $f6b8
BallExt77Tail:
        tya
        clc
        adc $f2
        sta $f2
        jmp BallElig2
        org $f6c1''')
t=swap(t,'BallMask:\n        and #$7f\n        sta $14,x\n        jmp ReturnBank','BallMask:\n        and #$7f\n        sta $14,x\nBallBack:\n        jmp ReturnBank')
t=swap(t,'BallElig2:\n        ldx $f2\n        lda $14,x','BallElig2:\n        ldx $f2\n        bpl BallBack\n        lda $14,x')
t=swap(t,'        org $f80b\n        .byte $00,$00,$00,$00,$00','        org $f80d\n        .byte $00,$00,$00')
t=swap(t,'MotionExit:\n        jmp BallElig1','MotionExit:\n        jmp BallExitGate')
t=swap(t,'        bcc MotionNext\n        jmp BallElig1','        bcc MotionNext\n        bcs MotionExit')
t=swap(t,'        org $f503\n        .byte $00,$00,$00,$00,$00,$01,$01,$02,$02,$04,$04,$08,$08','''        org $f503
BallExitGate:
        lda $f2
        bpl BallExitNoOwner
        jmp BallElig1
BallExitNoOwner:
        jmp ReturnBank
        org $f50d
        .byte $04,$08,$08''')
p.write_text(t)
