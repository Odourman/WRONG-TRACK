from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'E_VERTICAL_BOTH_POSES';dst=root/'E_VERTICAL_MIXED_POSE'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank0.asm';t=p.read_text()
a=t.index('HUnpack:\n');b=t.index('HShow1:',a)
u=t[a:b]
for z in ('e3','e6'):
 k='        lda $'+z+'\n        tax';assert u.count(k)==1
 u=u.replace(k,'        .byte $a7,$'+z+'    ; NMOS LAX zp (load A and X)')
x='''        ; Position's final ASL keeps N=1 at x14 and N=0 at x138.
        ; x138's coarse RESP already consumes the extra blank line.
        bpl HShow1'''
y='''        ; Geometry in this probe: x<120 or fixed x138. The latter consumes
        ; the second blank line before it returns from Position.
        bit $f1
        bmi HShow1'''
assert u.count(x)==1
p.write_text(t[:a]+u.replace(x,y)+t[b:])
