from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'III_INLINE_COUNT';dst=root/'III_ALL6_INLINE'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank1.asm';t=p.read_text()
a=t.index('TopBallPlan:');b=t.index('        align 256\nWest0:',a)
t=t[:a]+'''TopBallPlan:
        lda #6
        sta $f3
        lda #108
        sta $f2
        ldy #5
BallFindTop:
        lda YCoords,y
        cmp #29
        bne BallNextSlot
        lda XCoords,y
        cmp #7
        beq BallEligibleSlot
        cmp #8
        bne BallNextSlot
BallEligibleSlot:
        jmp BallTryLink
BallNextSlot:
        dey
        bpl BallFindTop
        jmp BallTopFinish
BallRearIndex: .byte 1,2,3,6,7,8
BallSideTable: .byte 128,147
'''+t[b:]
a=t.index('BallTopGeometry:');b=t.index('        align 256\nEast1:',a)
t=t[:a]+'''BallTryLink:
        sty Tmp2
        ldx BallRearIndex,y
        lda Hist0-1,x
        sec
        sbc Hist0,x
        cmp #1
        beq BallLinkSign
        cmp #255
        bne BallTryPrevious
BallLinkSign:
        sta Tmp0
        lda Hist0,x
        tax
        lda XCoords,y
        sta Tmp1
        sec
        sbc #7
        tay
        lda BallSideTable,y
        sta $f2
        ldy Tmp2
        cpy #3
        bne BallNoSkipSeat1
        sty $f3
BallNoSkipSeat1:
        jmp BallTopCheck
BallTryPrevious:
        jmp BallNextSlot
'''+t[b:]
a='''        ldy Phase
        lda NodeX,x
        clc
        adc DX,y
        sta $f1
        ldx #5'''
b='''        ldy Phase
        jmp BallFineHorizontal
BallFineStore:
        sta $f1
        ldx #5'''
assert t.count(a)==1;t=t.replace(a,b)
a='        align 256\nWest1:';assert t.count(a)==1
t=t.replace(a,'''        org $f8eb
BallFineHorizontal:
        lda NodeX,x
        bit Tmp0
        bpl BallFineEast
        sec
        sbc DX,y
        bcs BallFineStoreJump
BallFineEast:
        clc
        adc DX,y
BallFineStoreJump:
        jmp BallFineStore
        align 256
West1:''')
p.write_text(t)
