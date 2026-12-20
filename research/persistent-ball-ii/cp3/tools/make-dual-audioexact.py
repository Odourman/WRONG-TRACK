from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'D_DUAL_SPLITAUDIO';dst=root/'D_DUAL_AUDIOEXACT'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank1.asm';t=p.read_text()
a=t.index('BallSilentTail:');b=t.index('        align 256\nVert1:',a)
t=t[:a]+'''BallRestoreCommon:
        lda $ef
        cmp #1
        bne BallRestoreRTS
        ldx $f2
        lda $14,x
        ora #$80
        sta $14,x
        lda #11
        sta $ef
BallRestoreRTS:
        rts
'''+t[b:]
a=t.index('        sta $df ; NOTE df is HUD row count, restore before return\n')+len('        sta $df ; NOTE df is HUD row count, restore before return\n')
b=t.index('        sta $02\n        lda $ee',a)
t=t[:a]+'        jsr BallRestoreCommon\n'+t[b:]
i=t.index('        org $ff80')
t=t[:i]+'''BallSilentTail:
        jsr BallRestoreCommon
        jmp AudioNext
'''+t[i:]
p.write_text(t)
