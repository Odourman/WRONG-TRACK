from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'III_DIRECT_PREP_GATE'
for tag,guard in [('III_INLINE_COUNT',22),('III_INLINE_COUNT_G21',21),('III_INLINE_COUNT_G20',20)]:
 dst=root/tag
 shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
 p=dst/'src/bank3.asm';t=p.read_text()
 a='''BucketDone11:
        stx Count
        lda #193
        sta Ends,x
        jmp Paint'''
 b='''BucketDone11:
        stx Ends+18
        lda #193
        sta Ends,x
        jmp Paint'''
 assert t.count(a)==1;t=t.replace(a,b)
 a='''        ldx #0
MotionCount:
        lda Ends,x
        cmp #193
        beq MotionSized
        inx
        cpx #14
        bne MotionCount
MotionExit:'''
 b='''        lda Ends+18
        cmp #14
        bcc MotionSized
MotionExit:'''
 assert t.count(a)==1;t=t.replace(a,b)
 if guard!=22:
  a='        cmp #22\n        bcc MotionExit';assert t.count(a)==1;t=t.replace(a,'        cmp #'+str(guard)+'\n        bcc MotionExit')
 p.write_text(t)
