from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'D_DUAL_OVERLAP';dst=root/'D_DUAL_SPLITAUDIO'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank1.asm';t=p.read_text()
a=t.index('AudioNext:');b=t.index('        sta $02\n        lda $ee',a)
old=t[a+len('AudioNext:\n'):b]
old=old.replace('BallPreWait','BallFxWait')
t=t[:a]+'AudioNext:\n'+t[b:]
a='        sta $df ; NOTE df is HUD row count, restore before return\n        sta $02'
assert t.count(a)==1
t=t.replace(a,'        sta $df ; NOTE df is HUD row count, restore before return\n'+old+'        sta $02')
a='AudioSilent:\n        lda #0\n        sta $1a\n        sta $02\n        jmp AudioNext'
assert t.count(a)==1;t=t.replace(a,a.replace('jmp AudioNext','jmp BallSilentTail'))
a='        align 256\nVert1:';assert t.count(a)==1
t=t.replace(a,'''        org $f6eb
BallSilentTail:
'''+old.replace('BallFxWait','BallSilentWait')+'''        jmp AudioNext
        align 256
Vert1:''')
p.write_text(t)
