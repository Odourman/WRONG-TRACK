from pathlib import Path
import shutil,re
root=Path(__file__).resolve().parents[1]
src=root/'PULSE_EARLY_71'
def swap(t,old,new):
 assert t.count(old)==1,old
 return t.replace(old,new)
for tag,live in [('B_PTR_OFF',False),('B_PTR_REPLACE',True)]:
 dst=root/tag
 shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
 p=dst/'src/bank0.asm';t=p.read_text()
 t=swap(t,'BallPose2:\n        lda #71','BallPose2:\n        lda #70')
 t=swap(t,'        lda Rail2+1,y\n        beq BallHold','        lda ($ef),y\n        bpl BallHold')
 if live:
  t=swap(t,'        .byte $00,$02,$00,$00,$aa,$00,$00,$00,$00,$04,$00,$00,$00,$00,$00,$00','        .byte $00,$82,$00,$00,$aa,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$00')
 else:
  t=swap(t,'        .byte $00,$02,$00,$00,$aa,$00,$00,$00,$00,$04,$00,$00,$00,$00,$00,$00','        .byte $00,$00,$00,$00,$aa,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00')
 p.write_text(t)
 p=dst/'src/bank3.asm';t=p.read_text()
 i=t.index('MotionEntry:');j=t.index('MotionOne:',i)
 t=t[:i]+t[i:j].replace('jmp ReturnBank','jmp BallElig1')+t[j:]
 t=swap(t,'MixAlias: .byte 146,0,147,0,0,159,0,0,0,0,159,0,0,147,0,146','''BallElig1:
        lda Ends
        cmp #29
        bne ReturnBank
        lda Ends+1
        cmp #37
        bne ReturnBank
        jmp BallElig2
MotionMixFail:
        lda #0
        rts''')
 t=swap(t,'''        lda MixAlias,y
        jmp MotionHave
MotionMixFail:
        lda #0
        rts''','''        cmp #0
        beq MotionMixHave
        bmi MotionMixHigh
        adc #140
        bne MotionMixHave
MotionMixHigh:
        lda #159
MotionMixHave:
        jmp MotionHave''')
 t=swap(t,'        rts\n        org $f7c5\nFairPositionY:', '''        rts
BallSet:
        ldy #1
        sty $ef
        bne BallMask
        org $f7c5
FairPositionY:''')
 t=swap(t,'        jmp FairEntry\n        align 256','''        jmp FairEntry
BallMask:
        lda #0
        '''+('sta' if live else 'bit')+''' Left+1
        jmp ReturnBank
        align 256''')
 old='''        jmp ReadyTailBody
        align 256
LSB:
        .byte $00,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01'''
 new='''        jmp ReadyTailBody
BallElig2:
        lda Left+1
        cmp #$80
        bne BallReject2
        jmp BallSet
BallReject2:
        jmp ReturnBank
; LSB[0] is never read: every Extract* entry is BEQ-gated and repeats only on nonzero.
LSB = $f900
        org $f901
        .byte $01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01'''
 t=swap(t,old,new)
 p.write_text(t)
 p=dst/'src/bank1.asm';t=p.read_text()
 # The existing bank-1 continuation after F6 CoordBank begins at $FFC9.
 t=swap(t,'''CoordBank: lda $fff7
        jmp $f000''','''CoordBank: lda $fff7
        jmp BallRestore''')
 # Known empty page tail after the local train renderer; no changes to sprite-addressable bytes.
 i=t.index('        align 256',t.index('ZDone5:'))
 t=t[:i]+'''        org $f7ca
BallRestore:
        lda $ef
        cmp #1
        bne BallDefault
        lda #$80
        sta Left+1
BallDefault:
        lda #11
        sta $ef
        lda #$f6
        sta $f0
        jmp $f000
'''+t[i:]
 p.write_text(t)
