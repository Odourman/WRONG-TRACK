from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'III_INLINE_COUNT';dst=root/'III_SPAN_EVENTS_TOP'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def sw(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
t=sw(t,'''        lda ($ef),y
        bpl BallHold
        sta $1f            ; value 2 sets, 4 clears: no writes on intermediate rows
BallHold:
        iny''','        iny')
t=sw(t,'''        cmp Ends,x
        bne OddPre
        inx
OddPre:''','''        cmp Ends,x
        bne OddPre
        inx
        txa
        sbc $ef           ; equality CMP carries through INX/TXA
        lsr                ; only offsets 0 and 1 retain Z=1
        bne OddPre
        adc #3             ; C=0 -> 3/enable, C=1 -> 4/disable
        sta $1f
OddPre:''')
t=sw(t,'''        org $f261
FinishAfter: sta $02
        lda #2
        sta $01
        lda #0
        sta $1b
        sta $1c
        sta $0e
        sta $0f
        lda #37
        sta $296''','''        org $f263
FinishAfter: sta $02
        lda #2
        sta $01
        lda #0
        sta $1b,x          ; X=0 from the final two-row HUD loop
        sta $1c,x
        sta $0e,x          ; PF2 is already cleared by HEnd
        lda #37
        sta $296''')
p.write_text(t)
for i in (1,2):
 p=dst/'src'/f'bank{i}.asm';t=p.read_text()
 t=sw(t,'        lda #11\n        sta $ef','        lda #255\n        sta $ef')
 p.write_text(t)
