        processor 6502
Ends=$80
Left=$93
Right=$a6
Hist0=$b9
Hist1=$be
Joy0=$c3
Joy1=$c4
Phase=$c5
Flags=$c6
Clock=$c7
Seed=$c8
Goods01=$c9
Goods2=$ca
Lives=$cb
Delay=$cc
Score0=$cd
Score1=$cf
FreightClock=$ce       ; 17-frame ticks; former unused high score byte
FreightQueue=$d0       ; outstanding tokens; negative freezes match + encodes winner
HeadX0=$d1
HeadY0=$d2
HeadDir0=$d3
HeadX1=$d4
HeadY1=$d5
HeadDir1=$d6
TouchCount=$d7
EnvCount=$d8
XCoords=$d9
YCoords=$e2
Tmp0=$eb
Tmp1=$ec
Tmp2=$ed
Tmp3=$ee
Row=$d9
Index=$da
Ptr0=$db
Ptr1=$dd
Counter0=$df
Counter1=$e0
From=$e1
Obj=$eb
Mask=$ec
Span=$ed
PosX=$ed
PosY=$ee
Count=$ee
OTimer=$f4
VTimer=$f5
OFlag=$d7
VFlag=$d8
        org $f000
        jmp CoordGate
Coordinates:
        ldx Phase
        bne NotCommit
        jmp ZStart
NotCommit:lda #0
        sta Flags
        lda Lives
        and #$10
        beq Active0
        bit HeadDir0
        bmi BlastKnown0
        lda #16
        sta HeadX0
        lda #128
        sta HeadY0
        lda #$80
        sta HeadDir0
BlastKnown0:
        lda #0
        sta XCoords+0
        sta XCoords+1
        sta XCoords+2
        lda #193
        sta YCoords+0
        sta YCoords+1
        sta YCoords+2
        jmp Done2
Active0:ldx Hist0
        lda Hist0+4
        jsr Compute
        stx HeadX0
        lsr
        sta HeadY0
        sty HeadDir0
        lda Joy0
        and #$18
        cmp #8
        bcc Absent0
        ldx Hist0+1
        lda Hist0+0
        jsr Car0
        sta YCoords+0
        stx XCoords+0
        jmp Done0
Absent0:lda #193
        sta YCoords+0
        lda #0
        sta XCoords+0
Done0:
        lda Joy0
        and #$18
        cmp #16
        bcc Absent1
        ldx Hist0+2
        lda Hist0+1
        jsr Car0
        sta YCoords+1
        stx XCoords+1
        jmp Done1
Absent1:lda #193
        sta YCoords+1
        lda #0
        sta XCoords+1
Done1:
        lda Joy0
        and #$18
        cmp #24
        bcc Absent2
        ldx Hist0+3
        lda Hist0+2
        jsr Car0
        sta YCoords+2
        stx XCoords+2
        jmp Done2
Absent2:lda #193
        sta YCoords+2
        lda #0
        sta XCoords+2
Done2:
        lda Lives
        and #$20
        beq Active1
        bit HeadDir1
        bmi BlastKnown1
        lda #136
        sta HeadX1
        lda #128
        sta HeadY1
        lda #$80
        sta HeadDir1
BlastKnown1:
        lda #0
        sta XCoords+3
        sta XCoords+4
        sta XCoords+5
        lda #193
        sta YCoords+3
        sta YCoords+4
        sta YCoords+5
        jmp Done5
Active1:ldx Hist1
        lda Hist1+4
        jsr Compute
        stx HeadX1
        lsr
        sta HeadY1
        sty HeadDir1
        lda Joy1
        and #$18
        cmp #8
        bcc Absent3
        ldx Hist1+1
        lda Hist1+0
        jsr Car1
        sta YCoords+3
        stx XCoords+3
        jmp Done3
Absent3:lda #193
        sta YCoords+3
        lda #0
        sta XCoords+3
Done3:
        lda Joy1
        and #$18
        cmp #16
        bcc Absent4
        ldx Hist1+2
        lda Hist1+1
        jsr Car1
        sta YCoords+4
        stx XCoords+4
        jmp Done4
Absent4:lda #193
        sta YCoords+4
        lda #0
        sta XCoords+4
Done4:
        lda Joy1
        and #$18
        cmp #24
        bcc Absent5
        ldx Hist1+3
        lda Hist1+2
        jsr Car1
        sta YCoords+5
        stx XCoords+5
        jmp Done5
Absent5:lda #193
        sta YCoords+5
        lda #0
        sta XCoords+5
Done5:
        lda Goods01
        and #15
        tax
        lda FreeSlot,x
        sta XCoords+6
        lda FreeY,x
        sta YCoords+6
        lda Goods01
        lsr
        lsr
        lsr
        lsr
        tax
        lda FreeSlot,x
        sta XCoords+7
        lda FreeY,x
        sta YCoords+7
        lda Goods2
        and #15
        tax
        lda FreeSlot,x
        sta XCoords+8
        lda FreeY,x
        sta YCoords+8
CoordExit: jmp HideWaiting
Compute: stx Tmp0
        sec
        sbc Tmp0
        cmp #1
        beq ComputeEast
        cmp #16
        beq ComputeSouth
        cmp #255
        beq ComputeWest
ComputeNorth: ldy Phase
        lda NodeY,x
        sec
        sbc DY,y
        sta PosY
        lda NodeX,x
        tax
        lda PosY
        ldy #3
        rts
ComputeEast: ldy Phase
        lda NodeX,x
        clc
        adc DX,y
        sta PosX
        lda NodeY,x
        ldx PosX
        ldy #0
        rts
ComputeSouth: ldy Phase
        lda NodeY,x
        clc
        adc DY,y
        sta PosY
        lda NodeX,x
        tax
        lda PosY
        ldy #1
        rts
ComputeWest: ldy Phase
        lda NodeX,x
        sec
        sbc DX,y
        sta PosX
        lda NodeY,x
        ldx PosX
        ldy #2
        rts
Car0: stx Tmp0
        sec
        sbc Tmp0
        cmp #1
        beq CarEast0
        cmp #255
        beq CarWest0
        cmp #16
        beq CarSouth0
CarNorth0:ldy Phase
        lda NodeY,x
        sec
        sbc DY,y
        jmp CarVert0
CarSouth0:ldy Phase
        lda NodeY,x
        clc
        adc DY,y
CarVert0:ora #1
        tay
        lda Phase
        and #1
        bne VertClean0
        lda #1
        sta Flags
VertClean0:lda Vert0,x
        tax
        tya
        rts
CarEast0:lda NodeOffset,x
        clc
        adc Phase
        tay
        lda NodeY,x
        ora #1
        pha
        lda East0,y
        tax
        lda Flags
        bne EastClean0
        txa
        cmp East0-1,y
        beq EastClean0
        inc Flags
EastClean0:
        pla
        rts
CarWest0:lda NodeOffset,x
        clc
        adc Phase
        tay
        lda NodeY,x
        ora #1
        pha
        lda West0,y
        tax
        lda Flags
        bne WestClean0
        txa
        cmp West0-1,y
        beq WestClean0
        inc Flags
WestClean0:
        pla
        rts
Car1: stx Tmp0
        sec
        sbc Tmp0
        cmp #1
        beq CarEast1
        cmp #255
        beq CarWest1
        cmp #16
        beq CarSouth1
CarNorth1:ldy Phase
        lda NodeY,x
        sec
        sbc DY,y
        jmp CarVert1
CarSouth1:ldy Phase
        lda NodeY,x
        clc
        adc DY,y
CarVert1:ora #1
        tay
        lda Phase
        and #1
        bne VertClean1
        lda #1
        sta Flags
VertClean1:lda Vert1,x
        tax
        tya
        rts
CarEast1:lda NodeOffset,x
        clc
        adc Phase
        tay
        lda NodeY,x
        ora #1
        pha
        lda East1,y
        tax
        lda Flags
        bne EastClean1
        txa
        cmp East1-1,y
        beq EastClean1
        inc Flags
EastClean1:
        pla
        rts
CarWest1:lda NodeOffset,x
        clc
        adc Phase
        tay
        lda NodeY,x
        ora #1
        pha
        lda West1,y
        tax
        lda Flags
        bne WestClean1
        txa
        cmp West1-1,y
        beq WestClean1
        inc Flags
WestClean1:
        pla
        rts
NodeOffset:
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa,$bb,$cc,$dd,$ee,$ff
        .byte $00,$11,$22,$33,$44,$55,$66,$77,$88,$99,$aa
ZStart: lda #1
        sta Flags
        lda Lives
        and #$10
        beq ZActive0
        bit HeadDir0
        bmi ZBlastKnown0
        lda #16
        sta HeadX0
        lda #128
        sta HeadY0
        lda #$80
        sta HeadDir0
ZBlastKnown0:
        lda #0
        sta XCoords+0
        sta XCoords+1
        sta XCoords+2
        lda #193
        sta YCoords+0
        sta YCoords+1
        sta YCoords+2
        jmp ZDone2
ZActive0:ldx Hist0
        stx Tmp0
        lda NodeX,x
        sta HeadX0
        lda NodeY,x
        lsr
        sta HeadY0
        lda Hist0+4
        sec
        sbc Tmp0
        ldy #0
        cmp #1
        beq ZH0
        iny
        cmp #16
        beq ZH0
        iny
        cmp #255
        beq ZH0
        iny
ZH0:   sty HeadDir0
        lda Joy0
        and #$18
        cmp #8
        bcc ZAbsent0
        ldx Hist0+1
        lda Hist0+0
        jsr ZCar0
        sta YCoords+0
        stx XCoords+0
        jmp ZDone0
ZAbsent0:lda #193
        sta YCoords+0
        lda #0
        sta XCoords+0
ZDone0:
        lda Joy0
        and #$18
        cmp #16
        bcc ZAbsent1
        ldx Hist0+2
        lda Hist0+1
        jsr ZCar0
        sta YCoords+1
        stx XCoords+1
        jmp ZDone1
ZAbsent1:lda #193
        sta YCoords+1
        lda #0
        sta XCoords+1
ZDone1:
        lda Joy0
        and #$18
        cmp #24
        bcc ZAbsent2
        ldx Hist0+3
        lda Hist0+2
        jsr ZCar0
        sta YCoords+2
        stx XCoords+2
        jmp ZDone2
ZAbsent2:lda #193
        sta YCoords+2
        lda #0
        sta XCoords+2
ZDone2: jmp ZTrain1
        org $f3eb
BallTopFinish:
        lda $f2
        bmi BallTopFinished
        lda #6
        sta $f3
BallTopFinished:
        jmp ReturnBank
        align 256
Vert0:
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f,$11,$12,$14,$15,$17
        .byte $00,$02,$03,$05,$06,$08,$09,$0b,$0c,$0e,$0f
ZTrain1:
        lda Lives
        and #$20
        beq ZActive1
        bit HeadDir1
        bmi ZBlastKnown1
        lda #136
        sta HeadX1
        lda #128
        sta HeadY1
        lda #$80
        sta HeadDir1
ZBlastKnown1:
        lda #0
        sta XCoords+3
        sta XCoords+4
        sta XCoords+5
        lda #193
        sta YCoords+3
        sta YCoords+4
        sta YCoords+5
        jmp ZDone5
ZActive1:ldx Hist1
        stx Tmp0
        lda NodeX,x
        sta HeadX1
        lda NodeY,x
        lsr
        sta HeadY1
        lda Hist1+4
        sec
        sbc Tmp0
        ldy #0
        cmp #1
        beq ZH1
        iny
        cmp #16
        beq ZH1
        iny
        cmp #255
        beq ZH1
        iny
ZH1:   sty HeadDir1
        lda Joy1
        and #$18
        cmp #8
        bcc ZAbsent3
        ldx Hist1+1
        lda Hist1+0
        jsr ZCar1
        sta YCoords+3
        stx XCoords+3
        jmp ZDone3
ZAbsent3:lda #193
        sta YCoords+3
        lda #0
        sta XCoords+3
        jmp ZDone3
        align 256
East0:
        .byte $00,$00,$00,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$02,$02
        .byte $02,$02,$02,$02,$02,$02,$02,$02,$02,$03,$03,$03,$03,$03,$03,$03
        .byte $03,$03,$03,$03,$03,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
        .byte $05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$06,$06,$06,$06,$06
        .byte $06,$06,$06,$06,$06,$06,$06,$07,$07,$07,$07,$07,$07,$07,$07,$07
        .byte $07,$07,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$09,$09,$09
        .byte $09,$09,$09,$09,$09,$09,$09,$09,$09,$0a,$0a,$0a,$0a,$0a,$0a,$0a
        .byte $0a,$0a,$0a,$0a,$0b,$0b,$0b,$0b,$0b,$0b,$0b,$0b,$0b,$0b,$0b,$0c
        .byte $0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0d,$0d,$0d,$0d,$0d
        .byte $0d,$0d,$0d,$0d,$0d,$0d,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$10,$10,$10
        .byte $10,$10,$10,$10,$10,$10,$10,$10,$11,$11,$11
        org $f5bb
TopBallPlan:
        lda #6
        sta $f3
        lda #108
        sta $f2
        ldy #0
BallFindTop:
        lda XCoords,y
        cmp #7
        bcc BallNextSlot
        cmp #9
        bcs BallNextSlot
        lda YCoords,y
        cmp #29
        beq BallEligibleSlot
        cmp #77
        beq BallEligibleSlot
        cmp #109
        beq BallEligibleSlot
        cmp #157
        bne BallNextSlot
BallEligibleSlot:
        jmp BallTryLink
BallNextSlot:
        iny
        cpy #6
        bcc BallFindTop
        jmp BallTopFinish
BallRearIndex: .byte 1,2,3,6,7,8
BallSideTable: .byte 128,147
BallAddressReset:
        lda #0
        sta $ef
        lda #$f4
        sta $f0
        rts
        align 256
West0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$02,$02,$02,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$00
        .byte $00,$00,$03,$03,$03,$03,$03,$03,$03,$03,$02,$02,$02,$02,$02,$02
        .byte $02,$02,$02,$05,$05,$05,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
        .byte $04,$03,$03,$03,$06,$06,$06,$06,$06,$06,$06,$06,$05,$05,$05,$05
        .byte $05,$05,$05,$05,$05,$08,$08,$08,$07,$07,$07,$07,$07,$07,$07,$07
        .byte $07,$07,$07,$06,$06,$06,$09,$09,$09,$09,$09,$09,$09,$09,$08,$08
        .byte $08,$08,$08,$08,$08,$08,$08,$0b,$0b,$0b,$0a,$0a,$0a,$0a,$0a,$0a
        .byte $0a,$0a,$0a,$0a,$0a,$09,$09,$09,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c
        .byte $0b,$0b,$0b,$0b,$0b,$0b,$0b,$0b,$0b,$0e,$0e,$0e,$0d,$0d,$0d,$0d
        .byte $0d,$0d,$0d,$0d,$0d,$0d,$0d,$0c,$0c,$0c,$0f,$0f,$0f,$0f,$0f,$0f
        .byte $0f,$0f,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
ZCar0: stx Tmp0
        sec
        sbc Tmp0
        cmp #1
        beq ZCE0
        cmp #255
        beq ZCW0
        ldy NodeY,x
        lda Vert0,x
        tax
        tya
        ora #1
        rts
ZCE0:  ldy NodeOffset,x
        lda NodeY,x
        ora #1
        ldx East0,y
        rts
ZCW0:  ldy NodeOffset,x
        lda NodeY,x
        ora #1
        ldx West0,y
        rts
        org $f6eb
BallRestoreCommon:
        lda $e8
        bne BallRestoreRTS    ; result renders no Ball; do not restore stale band metadata into score digits
        lda $ef
        beq BallRestoreRTS
        ldx $f2
        lda $14,x
        ora #$80
        sta $14,x
        jmp BallAddressReset
BallRestoreRTS:
        rts
        align 256
Vert1:
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f,$10,$12,$13,$15,$16
        .byte $00,$01,$03,$04,$06,$07,$09,$0a,$0c,$0d,$0f
ZDone3:
        lda Joy1
        and #$18
        cmp #16
        bcc ZAbsent4
        ldx Hist1+2
        lda Hist1+1
        jsr ZCar1
        sta YCoords+4
        stx XCoords+4
        jmp ZDone4
ZAbsent4:lda #193
        sta YCoords+4
        lda #0
        sta XCoords+4
ZDone4:
        lda Joy1
        and #$18
        cmp #24
        bcc ZAbsent5
        ldx Hist1+3
        lda Hist1+2
        jsr ZCar1
        sta YCoords+5
        stx XCoords+5
        jmp ZDone5
ZAbsent5:lda #193
        sta YCoords+5
        lda #0
        sta XCoords+5
ZDone5: jmp Done5
        org $f7ca
BallTryLink:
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
        jmp BallTopCheck
BallTryPrevious:
        jmp BallNextSlot
EnqueueFreight:
        clc
        adc FreightQueue
        ldy FreightQueue
        sta FreightQueue
        jmp EnqueueFinish
        align 256
East1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$01,$01,$01,$01,$01,$01
        .byte $01,$01,$01,$01,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$03
        .byte $03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$04,$04,$04,$04,$04,$04
        .byte $04,$04,$04,$04,$04,$04,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05
        .byte $05,$06,$06,$06,$06,$06,$06,$06,$06,$06,$06,$06,$07,$07,$07,$07
        .byte $07,$07,$07,$07,$07,$07,$07,$07,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$08,$08,$09,$09,$09,$09,$09,$09,$09,$09,$09,$09,$09,$0a,$0a
        .byte $0a,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0b,$0b,$0b,$0b,$0b,$0b
        .byte $0b,$0b,$0b,$0b,$0b,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c
        .byte $0d,$0d,$0d,$0d,$0d,$0d,$0d,$0d,$0d,$0d,$0d,$0d,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f,$0f
        .byte $0f,$0f,$10,$10,$10,$10,$10,$10,$10,$10,$10
ZCar1: stx Tmp0
        sec
        sbc Tmp0
        cmp #1
        beq ZCE1
        cmp #255
        beq ZCW1
        ldy NodeY,x
        lda Vert1,x
        tax
        tya
        ora #1
        rts
ZCE1:  ldy NodeOffset,x
        lda NodeY,x
        ora #1
        ldx East1,y
        rts
ZCW1:  ldy NodeOffset,x
        lda NodeY,x
        ora #1
        ldx West1,y
        rts
        org $f8eb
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
        jmp BallFineTagged
        align 256
West1:
        .byte $00,$00,$00,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$fe,$fe
        .byte $fe,$01,$01,$01,$01,$01,$01,$01,$01,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$03,$03,$03,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
        .byte $01,$01,$01,$04,$04,$04,$04,$04,$04,$04,$04,$03,$03,$03,$03,$03
        .byte $03,$03,$03,$03,$06,$06,$06,$05,$05,$05,$05,$05,$05,$05,$05,$05
        .byte $05,$05,$04,$04,$04,$07,$07,$07,$07,$07,$07,$07,$07,$06,$06,$06
        .byte $06,$06,$06,$06,$06,$06,$09,$09,$09,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$08,$08,$08,$07,$07,$07,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$0a,$09
        .byte $09,$09,$09,$09,$09,$09,$09,$09,$0c,$0c,$0c,$0b,$0b,$0b,$0b,$0b
        .byte $0b,$0b,$0b,$0b,$0b,$0b,$0a,$0a,$0a,$0d,$0d,$0d,$0d,$0d,$0d,$0d
        .byte $0d,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0c,$0f,$0f,$0f,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e,$0d,$0d,$0d
FreeSlot:
        .byte $00,$06,$09,$0d,$02,$05,$09,$0f,$00,$06,$0a,$0d,$02,$06,$09,$0f
FreeY:
        ; Lift the bottom anchors by one two-line cell so TALL does not clip.
        .byte $1f,$1f,$1f,$1f,$4f,$4f,$4f,$4f,$6f,$6f,$6f,$6f,$9d,$9d,$9d,$9d
DX:
        .byte $00,$00,$01,$02,$03,$03,$04,$05,$06,$06,$07,$08,$09,$09,$0a,$0b
        .byte $0c
DY:
        .byte $00,$00,$02,$02,$04,$04,$06,$06,$08,$08,$0a,$0a,$0c,$0c,$0e,$0e
        .byte $10
        align 256
NodeX:
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88,$94,$a0,$ac,$b8,$c4
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88
CaptureBlast:
        txa
        asl
        sta Tmp3
        txa
        clc
        adc Tmp3
        tay
        lda HeadY0,y
        sec
        sbc #96
        sta HeadY0,y
        lda #$88
        sta HeadDir0,y
        rts
DeferredPickup:
        lda Goods2
        ora #$80
        sta Goods2
        jmp AudioDecode
QueuedPickup:
        lda Phase
        cmp #5
        bne PickupVoice
        lda Goods2
        and #$7f
        sta Goods2
        lda #5
PickupVoice:
        ldx #4
        stx $15
        clc
        adc #6
        sta $17
        lda #5
        jmp AudioMotorVol
        org $fac8
BallTopCheck:
        bit $285
        bmi BallTopUnsafe
        lda $284
        cmp #16
        bcc BallTopUnsafe
        ldy Phase
        jmp BallFineHorizontal
BallFineStore:
        ldx #5
BallTopOther:
        cpx Tmp2
        beq BallTopNext
        lda XCoords,x
        cmp Tmp1
        bne BallTopNext
        lda YCoords,x
        sec
        sbc Tmp0
        clc
        adc #7
        cmp #15
        bcc BallTopUnsafe
BallTopNext:
        dex
        bpl BallTopOther
        jmp BallTopFinish
BallTopUnsafe:
        lda #108
        sta $f2
        jmp BallTopFinish
        align 256
NodeY:
        .byte $1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c,$1c
        .byte $2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c,$2c
        .byte $3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c,$3c
        .byte $4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c,$4c
        .byte $5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c,$5c
        .byte $6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c,$6c
        .byte $7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c,$7c
        .byte $8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c,$8c
        .byte $9c,$9c,$9c,$9c,$9c,$9c,$9c,$9c,$9c,$9c,$9c
; IX atomic same-phase event module. Native P1 fixture only.
; Lives: low two bits L0, bits2-3 L1; wait bits4-5.
; Joy0/1: bits3-4 attached count, bits5-6 pending count, low3 direction.
; Delay bit0 physical encounter latch, bits1-2 damage this edge.
; Tmp0 gate-hit mask, Tmp1 lawful arrival mask, Tmp2 union, Tmp3 winner.
; Scores biased by +3; score 18 represents match-winning 15.
        include "freight-timing.inc"
; Quiet-only cue after a scheduled phase-0 switch. The Delay
; counter's $80 failure bit also suppresses it; no override of crash
; or delivery. Count 7 yields 8 frames, clear before phase16 delivery.
AudioGateCandidate:
        tax
        bne AudioGateDone
        lda Delay
        and #$f8
        cmp #$38
        bne AudioGateDone
        bit Lives
        bvs AudioGateDone
        lda Clock
        and #$e0
        bne AudioGateDone
        lda #$a7
        sta Clock
AudioGateDone:
        jmp AudioDecode
; Blank only leading zero glyphs. A minus glyph stops suppression.
; Use the already scheduled final audio WSYNC, one score on each side.
CompactScoreLeft:
        ldx #53
ScoreLeftDigits:
        lda $e5
        bne CompactScoreRight
        stx $e5
        lda $ea
        bne CompactScoreRight
        stx $ea
        lda $ed
        bne CompactScoreRight
        stx $ed
        lda $ec
        bne CompactScoreRight
        stx $ec
CompactScoreRight:
        sta $02
ScoreRightDigits:
        lda $e3
        bne ScoreRestore
        stx $e3
        lda $e9
        bne ScoreRestore
        stx $e9
        lda $e7
        bne ScoreRestore
        stx $e7
        lda $eb
        bne ScoreRestore
        stx $eb
ScoreRestore:
        jmp AudioReturnTail
HideWaiting:
        ; A claimed wagon is absent until its replacement arrives.
        lda Goods2
        and #$70
        beq CoordReturn
        ldx #2
HidePending:
        lda Goods2
        and Pending,x
        beq HideKeep
        lda #193
        sta YCoords+6,x
HideKeep:
        dex
        bpl HidePending
CoordReturn:
        jmp TopBallPlan
Pending: .byte $10,$20,$40
        org $fbfa
RailDelay: ldx LengthSum+3 ; c43
        jmp RailLoop
        org $fc00
ResolveEvents:
        lda EnvCount
        bne LatchReady
        lda Delay
        and #$fe
        sta Delay
LatchReady:
        lda Tmp0
        sta Tmp2
        lda TouchCount
        beq EventsReady
        lda Delay
        and #1
        bne EventsReady
        inc Delay
        lda #3
        ora Tmp2
        sta Tmp2
EventsReady:
        ldx #1
SeatLoop:
        lda Lives
        and WaitMask,x
        beq *+5
        jmp NextSeat
        lda Lives
        and LifeMask,x
        bne *+5
        jmp NextSeat
        lda Tmp2
        and SeatMask,x
        beq NoHit
        lda Delay
        ora EdgeMask,x
        sta Delay
        lda Joy0,x
        and #$18
        beq Fatal
        lda Joy0,x
        sec
        sbc #8
        sta Joy0,x
        lda #1
        jsr EnqueueFreight
        jmp NextSeat
Fatal:
        jsr CaptureBlast
        lda #$9c
        sta Clock
        lda Joy0,x
        and #$60              ; claimed but not yet hitched also returns
        beq NoPendingLoss
        lsr
        lsr
        lsr
        lsr
        lsr
        jsr EnqueueFreight
NoPendingLoss:
        lda Joy0,x
        and #$87
        sta Joy0,x
        lda Lives
        sec
        sbc LifeStep,x
        ora WaitMask,x
        sta Lives
        jmp NextSeat
NoHit:
        lda Phase
        cmp #16
        bne NextSeat
        lda Tmp1
        and SeatMask,x
        beq NextSeat
        lda Delay
        and EdgeMask,x
        bne NextSeat
        txa
        asl
        tay
        lda Joy0,x
        and #$18
        lsr
        lsr
        lsr
        beq ClearLoad
        sta Tmp3
        bit Clock
        bmi KeepCrashFx
        lda #$54
        sta Clock
KeepCrashFx:
        lda Tmp3
        clc
        adc Score0,y
        cmp #18
        bcc StoreCapped
        lda #18
StoreCapped:
        sta Score0,y
        lda Tmp3
        jsr EnqueueFreight
ClearLoad:
        lda Joy0,x
        and #$e7
        sta Joy0,x
NextSeat:
        dex
        bmi DoneSeats
        jmp SeatLoop
DoneSeats:
CheckEnd:
        lda Lives
        and #3
        beq Seat0Out
        lda Lives
        and #12
        beq Winner0
        lda Score0
        cmp #18
        bcc CanSeat1Win
        lda Score1
        cmp #18
        bcs TieMatch
Winner0:lda #$81
        bne StoreWinner
CanSeat1Win:
        lda Score1
        cmp #18
        bcc ReturnEvents
        bcs Winner1
Seat0Out:
        lda Lives
        and #12
        beq TieMatch
Winner1:lda #$82
        bne StoreWinner
TieMatch:lda #$83
StoreWinner:
        sta FreightQueue
ReturnEvents:
        jmp ReturnBank
SeatMask: .byte 1,2
EdgeMask: .byte 2,4
LifeMask: .byte 3,12
LifeStep: .byte 1,4
WaitMask: .byte 16,32
EnqueueFinish:
        bne EnqueueReturn
        lda Seed
        and #FreightJitter
        adc #FreightBase
        sta FreightClock
EnqueueReturn:rts
        org $fd19
RailLoop: dex
        bne RailLoop       ; c60
        nop
        jmp RailOff
        org $fd20
Release:
        lda Lives
        and #3
        bne RAlive1
        jmp ReturnBank
RAlive1:lda Lives
        and #12
        bne R0
        jmp ReturnBank
R0:lda Lives
        and #16
        beq R1
        lda Lives
        and #32
        bne Restore0
        ldx Hist1
        lda GuardNode,x
        and #1
        bne R1
        lda Joy1
        and #$78
        lsr
        lsr
        lsr
        tax
        lda LengthSum,x
        tax
Probe0:ldy Hist1,x
        lda GuardNode,y
        and #4
        bne R1
        dex
        bpl Probe0
Restore0:
        lda #53
        sta Hist0+0
        lda #52
        sta Hist0+1
        lda #51
        sta Hist0+2
        lda #50
        sta Hist0+3
        lda #54
        sta Hist0+4
        lda Lives
        and #239
        sta Lives
R1:lda Lives
        and #32
        beq RDone
        lda Lives
        and #16
        bne Restore1
        ldx Hist0
        lda GuardNode,x
        and #2
        bne RDone
        lda Joy0
        and #$78
        lsr
        lsr
        lsr
        tax
        lda LengthSum,x
        tax
Probe1:ldy Hist0,x
        lda GuardNode,y
        and #8
        bne RDone
        dex
        bpl Probe1
Restore1:
        lda #85
        sta Hist1+0
        lda #86
        sta Hist1+1
        lda #87
        sta Hist1+2
        lda #88
        sta Hist1+3
        lda #84
        sta Hist1+4
        lda Lives
        and #223
        sta Lives
RDone: jmp ReturnBank
LengthSum: .byte 0,1,2,3,1,2,3,4,2,3,4,5,3,4,5,6
        org $fdd7
GuardNode:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$01,$01,$05,$05,$05,$01,$01,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$02,$00,$00,$00,$00,$00,$01,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$02,$02,$0a,$0a,$0a,$02,$02,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        org $fe62
AudioKernel:
        sta $02
        lda FreightQueue
        bmi AudioMotorMute
        ; Retain the 14-cycle active motor schedule.
        lda #0
        lda #0
        lda #0
        lda Lives
        bit Goods2
        bpl AudioMotorNormal
        jmp QueuedPickup
AudioMotorNormal:
        lda Lives
        and #$30
        cmp #$30
        beq AudioMotorMute
        lda #8
        sta $15
        lda Phase
        ora #16
        sta $17
        and #3
        beq AudioMotorBeat
        lda #1
        bne AudioMotorVol
AudioMotorBeat: lda #3
        bne AudioMotorVol
AudioMotorMute: lda #0
AudioMotorVol: sta $19
        sta $02
        ; Playback remains at the original rail/audio schedule.
        lda FreightQueue
        bmi AudioTerminal
        lda #0
        lda #0
        lda #0
        lda Lives
        lda #0
        sta $e8
        lda Phase
        cmp #16
        beq AudioPickup
        jmp AudioGateCandidate
AudioPickup:
        bit Delay
        bvc AudioDecode
        nop                  ; same no-claim timing as the old LDA/AND
        lda Clock
        and #$c0
        beq PickupFreeTone
        jmp DeferredPickup
PickupFreeTone:
        lda #$2a
        sta Clock
        bne AudioDecode
AudioTerminal:
        lda #1
        sta $e8
AudioDecode:
        sta $02
        lda Clock
        and #$e0
        sta $ee
        bne AudioEffect
        lda $e8
        beq AudioSilent
        inc Clock
        lda Clock
        and #31
        sta Clock
AudioSilent:
        lda #0
        sta $1a
        sta $02
        jmp BallSilentTail
AudioEffect:
        dec Clock
        lda Clock
        and #31
        sta $df ; NOTE df is HUD row count, restore before return
        jsr BallRestoreCommon
        sta $02
        lda $ee
        cmp #$80
        beq AudioCrash
        lda #4
        ldx $ee
        cpx #$a0
        bne AudioWave
        lda #12
AudioWave:
        sta $16
        lda $df
        cpx #$20
        bne AudioPitchDelivery
        clc
        adc #4
        bne AudioPitchStore
AudioPitchDelivery:
        cpx #$60
        bne AudioPitchStore
        clc
        adc #11
AudioPitchStore:
        and #31
        sta $18
        lda $df
        lsr
        lsr
        clc
        adc #2
        sta $1a
        jmp AudioNext
AudioCrash:
        lda #8
        sta $16
        lda $df
        eor #31
        sta $18
        lda $df
        lsr
        clc
        adc #1
        sta $1a
AudioNext:
        sta $02
        lda $ee
        beq AudioReturn
        lda $df
        bne AudioReturn
        lda $ee
        cmp #$80
        bne AudioClear
        lda $e8
        beq AudioClear
        lda #$6c ; 12-frame B6 switch-derived terminal tone
        bne AudioSet
AudioClear: lda #0
AudioSet: sta Clock
AudioReturn:
        jmp CompactScoreLeft
AudioReturnTail:
        lda #5
        sta $df
        jmp ReturnBank
BallSilentTail:
        jsr BallRestoreCommon
        jmp AudioNext
        org $ff6b
BallFineTagged:
        sta $f1
        ldy Tmp2
        lda YCoords,y
        sta Tmp0
        sta $f3
        jmp BallFineStore
        org $ff79
RailOff: lda #2
        sta $01            ; c70, then WSYNC c76
        jmp $fe62
        org $ff80
RuleBank: lda $fff7
        jmp $fc00
        org $ff86
ReleaseBank: lda $fff7
        jmp $fd20
        org $ff8c
CoordZero: nop
        bit Phase
        jmp ZStart
        org $ff92
PoolBank: lda $fff8
        jmp Coordinates
        org $ff98
InitialFillBank: lda $fff9
        org $ff9b
CoordLate:
        bmi CoordZero
        cpx #3
        beq TopUndo
        jmp NotCommit
        org $ffa7
AudioLanding: jmp RailDelay
        org $ffaa
CoordGate:
        ldx Phase
        dex
        cpx #2
        bcs CoordLate
        lda Goods2
        and #$70
        beq CoordContinue
        txa
        bne PoolBank
        jmp InitialFillBank
CoordContinue:
        jmp Coordinates
        org $ffc0
ResetStub: lda $fff8
        jmp $f8c7
CoordBank: lda $fff7
        jmp $f000
EndsBank: lda $fff9
        jmp $f000
MarkBank: lda $fff9
        jmp $f006
PaintBank: lda $fff9
        jmp $f003
TopUndo:
        lda Right+2
        cmp #$9d
        bne TopUndoDone
        lda #$84
        sta Right+2
        lda #$80
        sta Right+1
TopUndoDone: jmp NotCommit
        org $fff0
ReturnBank: lda $fff6
        rts
        org $fffa
        .word ResetStub,ResetStub,ResetStub
