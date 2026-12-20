from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'B_PTR_PREWSYNC';dst=root/'D_DUAL_COORD_PLAN'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def swap(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
t=swap(t,'BallPose2:\n        lda #70','BallPose2:\n        lda $f1')
p.write_text(t)
p=dst/'src/bank1.asm';t=p.read_text()
t=swap(t,'CoordReturn:\n        jmp ReturnBank','CoordReturn:\n        jmp TopBallPlan')
t=swap(t,'        align 256\nWest0:','''        org $f5bb
TopBallPlan:
        lda #70
        sta $f1
        lda #93             ; ineligible: X then points to $f1 (always <128)
        sta $f2
        lda Joy1
        and #$18
        cmp #8
        bne BallTopSeat0
        lda Lives
        and #$20
        bne BallTopSeat0
        ldy #3
        lda Hist1+1
        ldx Hist1
        jmp BallTopGeometry
BallTopSeat0:
        lda Joy0
        and #$18
        cmp #16
        bcc BallTopAbort1
        lda Lives
        and #$10
        bne BallTopAbort1
        ldy #1
        lda Hist0+2
        ldx Hist0+1
        jmp BallTopGeometry
BallTopAbort1:
        jmp ReturnBank
BallSideTable: .byte 0,19
        align 256
West0:''')
a=t.index('        align 256',t.index('ZDone5:'))
t=t[:a]+'''        org $f7ca
BallTopGeometry:
        cmp #4
        bcc BallTopAbort2
        cmp #6
        bcs BallTopAbort2
        stx Tmp0
        tax
        inx
        cpx Tmp0
        bne BallTopAbort2
        dex
        lda YCoords,y
        cmp #29
        bne BallTopAbort2
        lda XCoords,y
        sec
        sbc #7
        cmp #2
        bcs BallTopAbort2
        tay
        lda BallSideTable,y
        sta $f2
        ldy Phase
        lda NodeX,x
        clc
        adc DX,y
        sta $f1
BallTopAbort2:
        jmp ReturnBank
'''+t[a:]
t=swap(t,'        lda #$80\n        sta Left+1\n        lda #11','''        ldx $f2
        lda Left+1,x
        ora #$80
        sta Left+1,x
        lda #11''')
p.write_text(t)
p=dst/'src/bank2.asm';t=p.read_text()
t=swap(t,'BallInit:\n        lda #11','''BallInit:
        lda #70
        sta $f1
        lda #93
        sta $f2
        lda #11''')
p.write_text(t)
p=dst/'src/bank3.asm';t=p.read_text()
t=swap(t,'BallElig2:\n        lda Left+1\n        cmp #$80\n        bne BallReject2','''BallElig2:
        ldx $f2
        lda Left+1,x
        bpl BallReject2''')
t=swap(t,'BallMask:\n        lda #0\n        sta Left+1','''BallMask:
        and #$7f
        sta Left+1,x''')
p.write_text(t)
