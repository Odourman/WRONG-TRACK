from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'D_DUAL_EARLY_PREP';dst=root/'D_DUAL_SELECTIVE'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def sw(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank1.asm';t=p.read_text()
t=sw(t,'TopBallPlan:\n        lda #70','TopBallPlan:\n        lda #6\n        sta $f3\n        lda #70')
t=sw(t,'        ldy #3\n        lda Hist1+1','        ldy #3\n        sty $f3\n        lda Hist1+1')
t=sw(t,'BallTopAbort2:\n        jmp ReturnBank','BallTopAbort2:\n        jmp BallTopFinish')
a=t.index('        align 256',t.index('ZDone2:'))
t=t[:a]+'''        org $f3eb
BallTopFinish:
        lda $f2
        bmi BallTopFinished
        lda #6
        sta $f3
BallTopFinished:
        jmp ReturnBank
'''+t[a:]
p.write_text(t)
p=dst/'src/bank2.asm';t=p.read_text()
p.write_text(t)
p=dst/'src/bank3.asm';t=p.read_text()
t=sw(t,'        lda Right+18\n        beq MotionPlanObject','        lda Right+18\n        beq MotionFresh')
t=sw(t,'''        sta Right+18
MotionPlanObject:
        sta Obj
MotionFresh:
        ldx $f2
        bmi MotionExit
        lda Phase
        and #15
        beq MotionExit
MotionNext:''','''        sta Right+18
MotionFresh:
        ldy Phase
        beq MotionExit
        cpy #16
        bcs MotionExit
        lda #0
        sta Obj
MotionNext:''')
t=sw(t,'        sta Obj\n        cmp #6\n        bcc MotionNext','        sta Obj\n        cmp $f3\n        bcc MotionNext')
p.write_text(t)
