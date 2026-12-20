from pathlib import Path
import shutil
P=Path(__file__).resolve().parents[1]
src=P/'III_SEAM_BOTH_29_77'; dst=P/'III_GATE_EVEN'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def swap(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
a=t.index('ArmEmpty:\n');b=t.index('        org $fbeb',a)
arm=t[a:b];t=t[:a]+t[b:]
a='''ArmInkPrepare:
        lda Counter1
        sta Tmp3
        sta $02
        sta $2a
        rts'''
b='''ArmInkPrepare:
        jmp ArmInkCapture
        .byte 0,0,0,0,0,0'''
t=swap(t,a,b)
a='''        .byte $00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00
        .byte $80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00
        .byte $00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00'''
b='''ArmInkCapture:             ; open rail line data 33..59 unused by gate window
        lda $ef
        sta $f3
        lda Counter1
        sta Tmp3
        sta $02
        sta $2a
        rts
'''+arm+'''        org $f54c'''
t=swap(t,a,b)
t=swap(t,'''        lda (From),y
        sta $0e
        lda Rail2,y
        sta $0f
        iny''','''        lda (From),y
        sta $0e
        lda Rail2,y
        sta $0f
        lda #62
        sta $ef
        iny''')
p.write_text(t)
p=dst/'src/bank1.asm';t=p.read_text()
t=swap(t,'BallRestoreCommon:\n        lda $ef','BallRestoreCommon:\n        lda $f3\n        sta $ef')
p.write_text(t)
