from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'B_PTR_PREWSYNC';dst=root/'D_RIGHT_MIXED_PROBE'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
for n,old,new in [
 (0,'BallPose2:\n        lda #70','BallPose2:\n        lda #74'),
 (1,'        lda #$80\n        sta Left+1\n        lda #11','        lda #$c0\n        sta Right+1\n        lda #11'),
 (3,'BallElig2:\n        lda Left+1\n        cmp #$80','BallElig2:\n        lda Right+1\n        cmp #$c0'),
 (3,'BallMask:\n        lda #0\n        sta Left+1','BallMask:\n        lda #$40\n        sta Right+1')
]:
 p=dst/'src'/f'bank{n}.asm';t=p.read_text();assert t.count(old)==1,old;p.write_text(t.replace(old,new))
