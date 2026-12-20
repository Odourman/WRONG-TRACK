from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'B_PTR_REPLACE'; dst=root/'C_TOP_EAST_NODE_HANDOFF'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank0.asm';t=p.read_text()
a='BallPose2:\n        lda #70'
assert t.count(a)==1
p.write_text(t.replace(a,'BallPose2:\n        lda $f1'))
p=dst/'src/bank1.asm';t=p.read_text()
a='''        lda #$f6
        sta $f0
        jmp $f000
        align 256
East1:'''
b='''        lda #$f6
        sta $f0
        jmp BallXPlan
        align 256
East1:'''
assert t.count(a)==1;t=t.replace(a,b)
a='        align 256\nWest0:'
b='''        org $f5bb
BallXPlan:
        lda #70
        sta $f1
        lda Joy1
        and #$18
        cmp #8
        bne BallXDone
        lda Lives
        and #$20
        bne BallXDone
        ldx Hist1+1
        cpx #4
        bcc BallXDone
        cpx #6
        bcs BallXDone
        txa
        clc
        adc #1
        cmp Hist1
        bne BallXDone
        ldy Phase
        lda NodeX,x
        clc
        adc DX,y
        cmp #70
        bcc BallXDone
        sta $f1
BallXDone:
        jmp $f000
        align 256
West0:'''
assert t.count(a)==1;t=t.replace(a,b);p.write_text(t)
