#!/usr/bin/env python3
"""Integrated research-only B1 and Q4-soft; build from prior pinned generators."""
from pathlib import Path
import sys
p=Path(sys.argv[2]); a=(p/'game.asm').read_text(); t=(p/'tables.inc').read_text()
def once(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
def cond(n,o):return '        IF BANK < 2\n'+n+'        ELSE\n'+o+'        ENDIF\n'
helpers=''
if sys.argv[1]=='B1':
 a=once(a,'        jsr ClearPresentation\n','        jmp ClearPresentation\nInitResume:\n')
 a=once(a,'        jsr CaptureCrash\n','        jmp CaptureCrash\nCrashResume:\n')
 old='        sta CrashAnim\n        rts\nClearPresentation:\n        sta CrashKind\n        sta DeliveryFlash\n        sta CrashAnim\n        rts\nMotorAllowed:'
 new='        sta CrashAnim\n        jmp CrashResume\nClearPresentation:\n        sta CrashKind\n        sta DeliveryFlash\n        sta CrashAnim\n        jmp InitResume\nMotorAllowed:'
 assert t.count(old)==4;t=t.replace(old,new)
 a=once(a,'        jsr MakeHud\n',cond('        jsr HudFast\n','        jsr MakeHud\n'))
 start=a.index('HudPairLoop:\n');end=a.index('AudioTick:\n',start);old=a[start:end]
 a=a[:start]+cond('        jmp HudPairHoist\n        ds $F78F-*, $EA\n',old)+a[end:]
 helpers+='''HudPairHoist:
        lda HudReverse
        bne HudPairRev
HudPairNorm:
        ldx HudA
        lda FontHigh,x
        ldx HudB
        ora FontLow,x
        sta (HudPtr),y
        inc HudA
        inc HudB
        iny
        cpy #5
        bne HudPairNorm
        rts
HudPairRev:
        ldx HudA
        lda FontRevLow,x
        ldx HudB
        ora FontRevHigh,x
        sta (HudPtr),y
        inc HudA
        inc HudB
        iny
        cpy #5
        bne HudPairRev
        rts
HudFast:
        lda GameState
        cmp #1
        bne HudRebuild
        lda Phase
        beq HudRebuild
        lda CrashAnim
        cmp #24
        beq HudRebuild
        rts
HudRebuild:
        jmp MakeHud
'''
old='        lda #0\n        sta Cargo\n        inc Delivered\n        lda Delivered\n        cmp #3\n'
a=once(a,old+'        bcc CheckCollision',cond('        jsr Q4Progress\n'+'        nop\n'*7,old)+'        bcc CheckCollision')
helpers+='''Q4Progress:
        lda Level
        cmp #3
        bcc Q4Early
        lda Delivered
        clc
        adc Cargo
        sta Delivered
        ldx Level
        cmp Q4Quota,x
        jmp Q4Clear
Q4Early:
        inc Delivered
        lda Delivered
        cmp #3
Q4Clear:
        lda #0
        sta Cargo
        rts
Q4Quota:
        .byte 0,3,3,3,4,4,5,5,6,6
'''
for b in [0,1]:
 start=t.index(f'        IF BANK = {b}\n');end=t.index('        ENDIF',start)
 blk=once(t[start:end],'        .byte $80,$80,$78,$74,$70,$68,$64,$5C,$54,$4C','        .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54')
 t=t[:start]+blk+t[end:]
assert t.count('        ds $F9C0-*,0\n')==2
t=t.replace('        ds $F9C0-*,0\n',helpers+'        ds $F9C0-*,0\n')
(p/'game.asm').write_text(a);(p/'tables.inc').write_text(t)
