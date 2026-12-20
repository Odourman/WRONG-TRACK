from pathlib import Path
import shutil
P=Path(__file__).resolve().parents[1]
src=P/'III_SEAM_ROW77_PRECHECK'; dst=P/'III_SEAM_BOTH_29_77'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def swap(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
t=swap(t,'BallPose2:\n        lda $f1\n        jmp Position','BallPose2:\n        lda $f1\n        jmp BallPoseLane')
t=swap(t,'        org $f51c\n        .byte $80,$00,$00,$00,$95,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00','''        org $f51c
BallPoseLane:               ; open Rail1 data read only in gate kernel y90..99
        and #$7f           ; F1 sign denotes vertical lane, not X
        jmp Position
        .byte $00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00''')
p.write_text(t)
p=dst/'src/bank1.asm';t=p.read_text()
t=swap(t,'        lda YCoords,y\n        cmp #77\n        bne BallNextSlot\n        lda XCoords,y','        lda YCoords,y\n        cmp #29\n        beq BallScanLane\n        cmp #77\n        bne BallNextSlot\nBallScanLane:\n        lda XCoords,y')
t=swap(t,'        lda $ef\n        cmp #1\n        bne BallRestoreRTS','        lda $ef\n        cmp #59\n        beq BallRestoreRTS')
t=swap(t,'BallFineStoreJump:\n        jmp BallFineStore','BallFineStoreJump:\n        jmp BallFineTagged')
t=swap(t,'BallFineStore:\n        sta $f1\n        ldx #5','BallFineStore:\n        ldx #5')
t=swap(t,'        sbc #77\n        clc','        sbc Tmp0\n        clc')
t=swap(t,'BallSideTable: .byte 128,147\n        align 256','''BallSideTable: .byte 128,147
BallFineTagged:
        sta $f1
        ldy Tmp2
        lda YCoords,y
        sta Tmp0             ; sign no longer live after X calculation
        and #64
        asl
        ora $f1
        sta $f1
        jmp BallFineStore
        align 256''')
p.write_text(t)
p=dst/'src/bank3.asm';t=p.read_text()
a=t.index('BallPrepareArrival:'); b=t.index('        org $f50d',a)
t=t[:a]+'''BallPrepareArrival:
BallLaneGate:
        lda #29
        bit $f1
        bpl BallLaneEntry
        lda #77
BallLaneEntry:
        jmp BallElig1
'''+t[b:]
t=swap(t,'MotionExit:\n        jmp BallExitGate','''MotionExit:
        ldx $f2
        bpl FairNoX
        jmp BallLaneGate''')
t=swap(t,'MotionHist: .byte 1,2,3,6,7,8\n','')
t=swap(t,'        align 256\n; Raw input lower bound','        align 256\n; Raw input lower bound')
t=swap(t,'FairNoDir:\n        jmp ReturnBank\n        align 256','FairNoDir:\n        jmp ReturnBank')
a=t.index('BoundLo8 = $f400');b=t.index('        org $f40d',a)
t=t[:a]+'''        org $f3fd
MotionHist: .byte 1,0,0,6
BoundLo8 = $f400
BallSpan77:                 ; A holds expected exclusive bottom edge
        cmp Ends+1,x
        bne FairNoDir
        eor #$ff
        adc #86             ; equality CMP carries: Y=86-bottom (49 or 1)
        tay
        jmp BallExt77Tail
'''+t[b:]
t=swap(t,'BallExt77Tail:\n        tya','BallExt77Tail:\n        txa')
t=swap(t,'BallSet:\n        ldy #1\n        sty $ef','BallSet:\n        sty $ef')
a=t.index('BallElig1:\n');b=t.index('MotionMixFail:',a)
t=t[:a]+'''BallElig1:
        ldx #255
BallFind77:
        inx
        cmp Ends,x
        bcc ReturnBank
        bne BallFind77
        adc #7             ; carry from equality -> bottom edge
        jmp BallSpan77
'''+t[b:]
p.write_text(t)
