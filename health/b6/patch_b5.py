from pathlib import Path
import sys
p=Path(sys.argv[1])
a=(p/'game.asm').read_text(); t=(p/'tables.inc').read_text()
old=a[a.index('HudPair:\n')+len('HudPair:\n'):a.index('        IF BANK < 2\n        jmp HudPairHoist')]
new='''        tay
        ldx #0
        stx HudPtr+1
        and #$0f
        tax
        lda DigOffset,x
        clc
        ldx HudReverse
        bne HudLowRev
        adc #<FontLow
        ldx #>FontLow
        bne HudLowReady
HudLowRev:
        adc #<FontRevHigh
        ldx #>FontRevHigh
HudLowReady:
        sta HudTmp
        stx HudA
'''
x='HudPair:\n'+old+'        IF BANK < 2\n        jmp HudPairHoist\n'
assert a.count(x)==1
a=a.replace(x,'HudPair:\n        IF BANK < 2\n'+new+'        jmp HudPairHoist\n        ELSE\n'+old+'        ENDIF\n        IF BANK < 2\n',1)
x='        jsr NextAltPacked\n'+'        nop\n'*5
assert a.count(x)==1
a=a.replace(x,'        jsr NextAltPacked\n        jmp DecodeDone\n        ds 2,$EA\nDecodeDone:\n',1)
assert t.count('NextAltPacked:\n')==2
t=t.replace('NextAltPacked:\n','NextAltPacked:\n        cpx #192\n        bcs PackedInvalid\n')
old=t[t.index('HudPairHoist:\n'):t.index('HudFast:\n')]
new='''HudPairHoist:
        tya
        lsr
        lsr
        lsr
        lsr
        tax
        lda DigOffset,x
        tax
        ldy #0
        lda HudReverse
        bne HudPairRev
HudPairNorm:
        lda FontHigh,x
        ora (HudTmp),y
        sta (HudPtr),y
        inx
        iny
        cpy #5
        bne HudPairNorm
        rts
HudPairRev:
        lda FontRevLow,x
        ora (HudTmp),y
        sta (HudPtr),y
        inx
        iny
        cpy #5
        bne HudPairRev
        rts
        ds $F97B-*, $EA
'''
assert t.count(old)==2;t=t.replace(old,new)
(p/'game.asm').write_text(a);(p/'tables.inc').write_text(t)
