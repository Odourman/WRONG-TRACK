from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'A_WIDTH_CLEAR_DISABLED'
for name,move in [('A_POSE_NOHMOVE',False),('A_POSE_HMOVE',True)]:
 dst=root/name
 shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
 p=dst/'src/bank0.asm';t=p.read_text()
 def swap(old,new):
  global t
  assert t.count(old)==1,old
  t=t.replace(old,new)
 swap('        jmp ReadyStart\n        org $f200','''        jmp ReadyStart
BallPose0:
        sta $2b
        jmp BallPose1
        org $f200''')
 swap('        jmp ArmSpan\n        org $f700','''        jmp ArmSpan
BallPose1:
        ldx #4
        bne BallPose2
        org $f700''')
 swap('        jmp ArmProof\n        org $f71c','''        jmp ArmProof
BallPose2:
        lda #75
        jmp Position
        org $f71c''')
 swap('        sta $e6\n        sta $02\n        sta $02\n        jmp HShow1','''        sta $e6
        jsr BallPose0
        sta $02
        bcs HShow1''') # final Position ASL leaves high nibble bit 0 set in C for all inputs 0..159
 if move:
  swap('ArmInkReturn: lda #0\n        sta $0e\n        sta $0f\n        sta $1f','''ArmInkReturn: lda #0
        sta $2a
        sta $0e
        sta $0f''')
 p.write_text(t)
