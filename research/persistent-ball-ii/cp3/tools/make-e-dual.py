from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'E_VERTICAL_OUTER';dst=root/'E_VERTICAL_BOTH_POSES'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank0.asm';t=p.read_text()
a=t.index('; Screen selection occurs during');b=t.index('HShow1:',a); board=t[a:b]
t=t[:a]+t[b:]
i=t.index('HUnpack:\n');t=t[:i]+board+t[i:]
a='        jsr BallPose0\n        sta $02\n        bcs HShow1\nHShow1:'
b='''        jsr BallPose0
        ; Position's final ASL keeps N=1 at x14 and N=0 at x138.
        ; x138's coarse RESP already consumes the extra blank line.
        bpl HShow1
        sta $02
HShow1:'''
assert t.count(a)==1;p.write_text(t.replace(a,b))
