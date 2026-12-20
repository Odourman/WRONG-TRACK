from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'D_DUAL_COORD_PLAN'
def sw(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
for name,prepare in [('D_DUAL_EARLY',False),('D_DUAL_EARLY_PREP',True)]:
 dst=root/name
 shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
 p=dst/'src/bank1.asm';t=p.read_text()
 t=sw(t,'lda #93             ; ineligible: X then points to $f1 (always <128)','lda #108            ; ineligible: indexed $14 points to Ends[0]=29')
 t=sw(t,'BallSideTable: .byte 0,19','BallSideTable: .byte 128,147')
 t=sw(t,'        ldx $f2\n        lda Left+1,x\n        ora #$80\n        sta Left+1,x','        ldx $f2\n        lda $14,x\n        ora #$80\n        sta $14,x')
 p.write_text(t)
 p=dst/'src/bank2.asm';t=p.read_text()
 t=sw(t,'        lda #93\n        sta $f2','        lda #108\n        sta $f2')
 if prepare:
  t=sw(t,'PrepKeepEligibility:\n        jmp ReturnBank','PrepKeepEligibility:\n        jmp BallPrepareTail')
  i=t.index('        align 256',t.index('BallInit:'))
  t=t[:i]+'''BallPrepareTail:
        ldx $f2
        bpl BallPrepareReturn
        jmp PaintBank
BallPrepareReturn:
        jmp ReturnBank
'''+t[i:]
 p.write_text(t)
 p=dst/'src/bank3.asm';t=p.read_text()
 t=sw(t,'        lda Left+1,x\n        bpl BallReject2','        lda $14,x\n        bpl BallReject2')
 t=sw(t,'        and #$7f\n        sta Left+1,x','        and #$7f\n        sta $14,x')
 t=sw(t,'        lda Right+18\n        beq MotionFresh','        lda Right+18\n        beq MotionPlanObject')
 t=sw(t,'''        sta Right+18
MotionFresh:
        ldy Phase
        beq MotionExit
        cpy #16
        bcs MotionExit
        lda #0
        sta Obj
MotionNext:''','''        sta Right+18
MotionPlanObject:
        sta Obj
MotionFresh:
        ldx $f2
        bmi MotionExit
        lda Phase
        and #15
        beq MotionExit
MotionNext:''')
 p.write_text(t)
