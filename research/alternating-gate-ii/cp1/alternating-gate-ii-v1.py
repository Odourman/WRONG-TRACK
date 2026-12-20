"""Experimental four-phase gate port from the qualified CP7 full-game freeze.
Keep audio/RIOT timers unmodified; no timing verdict without native evidence.
"""
from pathlib import Path
import sys
D=Path(sys.argv[1]); S=D/'src'
p=S/'bank0.asm';t=p.read_text()
t=t.replace('OTimer=$f4','GateSide=$f6              ; 0=A, $20=B; low pointer byte in the gate render\nOTimer=$f4',1)
t=t.replace('        lda #0\n        sta Phase\n        sta Clock','        lda #0\n        jsr GateInitA\n        sta Clock',1)
t=t.replace('        lda #0\n        sta From\n        ldx #0','        ldx #0\n        stx From',1)
a=t.index('        lda Lives\n        and #$40\n',t.index('MotionX0:'));b=t.index('ArtPtr:',a)
t=t[:a]+'''        lda #>Rail1
        bit Lives
        bvc SetRail
        ldx GateSide
        stx From
        bne SetRail
        lda #>Closed
SetRail:sta From+1
        jmp FairRailHook
'''+t[b:]
a=t.index('GateInkMask:');b=t.index('GlyphHigh:',a)
preamble=t[:a]; post=t[b:]
# Every sampled odd byte must still carry the original TIA enable bit D1.
# Address sets are deliberately split between even offsets, preserving other live read owners.
def fixed(org,src):return f'        org ${org:04x}\n'+src
new=fixed(0xf565,'''GateInkMask:
        lda #$f9             ; quiet in either gate-side offset
        bit Counter1
        bmi GateInkStore
        lda From+1           ; red uses exactly the active open/A/B bank-zero mask
GateInkStore:
        sta $f7
        jmp Wait
''')
new+=fixed(0xf572,'''GateLow: .byte 66,0
GateHigh: .byte 72
GateInitA:
        sta GateSide
        sta Phase
        rts
GateOuter: .byte $08,$08,$8a,$08,$fb,$f8,$fb,$08,$cb,$08
''')
# GateAdvance reaches the wrap only after a real three-tick closure: an occupied
# phase 12 holds on exactly 12. Valid gameplay never has open ticks 13..15.
new+=fixed(0xf584,'''GateOpenBody:
        clv                  ; pad: keep sampled odd control bits quiescent
        lda GateSide
        eor #$20
        sta GateSide
        lda Lives
        and #$bf
        sta Lives
        rts
''')
new+=fixed(0xf592,'''        .byte 64,0,74,0
GateHoldBody:
        lda Delay
        sbc #8               ; both gate equality exits guarantee Carry=1
        sta Delay
        rts
        .byte $02,$00,$02,$95,$02,$00,$02
''')
t=preamble+new+post
# Existing UpdateEvents owner and score logic remains unchanged, only the node test.
a=t.index('UEGateTest:');b=t.index('UEFresh:',a)
sect=t[a:b].replace('        lda Lives\n        and #$40\n        beq UEFresh','        bit Lives\n        bvc UEFresh\n        ldy GateSide').replace('cmp #66','cmp GateLow,y').replace('cmp #72','cmp GateHigh,y').replace('bne UEGateDone','bne UEFresh').replace('UEGate1:lda Tmp0\n        ora #2\n        sta Tmp0\nUEGateDone: jmp UEFresh','UEGate1:inc Tmp0\n        inc Tmp0')
t=t[:a]+sect+t[b:]
t=t.replace('        org $fd00\nGateAdvance:', '        org $fcfc\nCenterDeltaL: .byte 2,4,2,4\n        org $fd00\nGateAdvance:',1)
a=t.index('GateAdvance:');b=t.index('; Cold ready screen:',a)
sect=t[a:b]
i=sect.index('        cmp #104');j=sect.index('GateSeat0:',i)
sect=sect[:i]+'''        cmp #104
        bne GateBad
GateGuard:
        ldx GateSide
        lda GateLow,x
        sta Tmp2
        lda GateHigh,x
        sta Tmp3
'''+sect[j:]
sect=sect.replace('cmp #66','cmp Tmp2').replace('cmp #72','cmp Tmp3')
sect=sect.replace('GateBlocked:rts','''GateBad:rts
GateOpen:jmp GateOpenBody
GateBlocked:jmp GateHoldBody''')
t=t[:a]+sect+t[b:]
t=t.replace('        org $fd7b\n','        org $fd7f\n',1)
t=t.replace('CenterDeltaL: .byte 2,4,2,4\n        org $fd8f','        org $fd8f')
p.write_text(t)
p=S/'bank3.asm';t=p.read_text()
a=t.index('CanAttach:');b=t.index('CGCheck0:',a)
t=t[:a]+'''CanAttach:sta CGNode
        bit Lives
        bvc CGCheck0
        ldy $f6
        beq CGGateA
        eor #2
CGGateA:cmp #66
        beq CGBlocked
        cmp #72
        beq CGBlocked
'''+t[b:]
# CanAttach already returned set Carry on accepted paths, and neither BCC nor LDA alters it.
t=t.replace('        lda Joy0\n        sec\n        sbc #24','        lda Joy0\n        sbc #24',1)
t=t.replace('        lda Joy1\n        sec\n        sbc #24','        lda Joy1\n        sbc #24',1)
p.write_text(t)
