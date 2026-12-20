from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'D_DUAL_MASKGUARD';dst=root/'D_DUAL_OVERLAP'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank1.asm';t=p.read_text()
a='        lda XCoords,y\n        sec\n        sbc #7';assert t.count(a)==1
t=t.replace(a,'        sty Tmp2\n        lda XCoords,y\n        sta Tmp1\n        sec\n        sbc #7')
a='''        sta $f2
        ldy Phase
        lda NodeX,x
        clc
        adc DX,y
        sta $f1
BallTopAbort2:'''
assert t.count(a)==1;t=t.replace(a,'''        sta $f2
        jmp BallTopCheck
BallTopAbort2:''')
a='        align 256\nNodeY:';assert t.count(a)==1
t=t.replace(a,'''        org $fac8
BallTopCheck:
        bit $285
        bmi BallTopUnsafe
        lda $284
        cmp #13
        bcc BallTopUnsafe
        ldy Phase
        lda NodeX,x
        clc
        adc DX,y
        sta $f1
        ldx #5
BallTopOther:
        cpx Tmp2
        beq BallTopNext
        lda XCoords,x
        cmp Tmp1
        bne BallTopNext
        lda YCoords,x
        cmp #37
        bcc BallTopUnsafe
BallTopNext:
        dex
        bpl BallTopOther
        jmp BallTopFinish
BallTopUnsafe:
        lda #108
        sta $f2
        jmp BallTopFinish
        align 256
NodeY:''')
p.write_text(t)
