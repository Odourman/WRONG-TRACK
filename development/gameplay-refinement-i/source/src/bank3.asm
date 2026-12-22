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
FreightQueue=$d0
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
        jmp MarkSort
        jmp MotionEntry
        jmp MarkEarly
MarkSort:
        lda Flags
        cmp #3
        bne *+5
        jmp SortBounds
        cmp #2
        beq FinishMark
        jsr EarlyCore
FinishMark:jsr MarkLate
        jmp SortBounds
MarkEarly:
        jsr EarlyCore
        lda Flags
        cmp #3
        bne MarkReturn
        jsr MarkLate
MarkReturn:jmp ReturnBank
EarlyCore:
        lda #0
        sta Left+0
        sta Left+1
        sta Left+2
        sta Left+3
        sta Left+4
        sta Left+5
        sta Left+6
        sta Left+7
        sta Left+8
        sta Left+9
        sta Left+10
        sta Left+11
        sta Left+12
        ldy YCoords+0
        cpy #193
        bcs MarkSkip0
        ldx Bucket,y
        lda BoundLo8,y
        sta Left,x
        lda BoundHi8,y
        sta Left+1,x
MarkSkip0:
        ldy YCoords+1
        cpy #193
        bcs MarkSkip1
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip1:
        ldy YCoords+2
        cpy #193
        bcs MarkSkip2
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip2:
        ldy YCoords+3
        cpy #193
        bcs MarkSkip3
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip3:
        rts
MarkLate:
        ldy YCoords+4
        cpy #193
        bcs MarkSkip4
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip4:
        ldy YCoords+5
        cpy #193
        bcs MarkSkip5
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip5:
        ldy YCoords+6
        cpy #193
        bcs MarkSkip6
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip6:
        ldy YCoords+7
        cpy #193
        bcs MarkSkip7
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip7:
        ldy YCoords+8
        cpy #193
        bcs MarkSkip8
        ldx Bucket,y
        lda Left,x
        ora BoundLo8,y
        sta Left,x
        lda Left+1,x
        ora BoundHi8,y
        sta Left+1,x
MarkSkip8:
        rts
SortBounds:ldx #0
        stx Right+0
        ldy Left+0
        beq BucketDone0
Extract0:lda LSB,y
        ora #0
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract0
BucketDone0:
        stx Right+1
        ldy Left+1
        beq BucketDone1
Extract1:lda LSB,y
        ora #16
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract1
BucketDone1:
        stx Right+2
        ldy Left+2
        beq BucketDone2
Extract2:lda LSB,y
        ora #32
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract2
BucketDone2:
        stx Right+3
        ldy Left+3
        beq BucketDone3
Extract3:lda LSB,y
        ora #48
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract3
BucketDone3:
        stx Right+4
        ldy Left+4
        beq BucketDone4
Extract4:lda LSB,y
        ora #64
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract4
BucketDone4:
        stx Right+5
        ldy Left+5
        beq BucketDone5
Extract5:lda LSB,y
        ora #80
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract5
BucketDone5:
        stx Right+6
        ldy Left+6
        beq BucketDone6
Extract6:lda LSB,y
        ora #96
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract6
BucketDone6:
        stx Right+7
        ldy Left+7
        beq BucketDone7
Extract7:lda LSB,y
        ora #112
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract7
BucketDone7:
        stx Right+8
        ldy Left+8
        beq BucketDone8
Extract8:lda LSB,y
        ora #128
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract8
BucketDone8:
        stx Right+9
        ldy Left+9
        beq BucketDone9
Extract9:lda LSB,y
        ora #144
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract9
BucketDone9:
        stx Right+10
        ldy Left+10
        beq BucketDone10
Extract10:lda LSB,y
        ora #160
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract10
BucketDone10:
        stx Right+11
        ldy Left+11
        beq BucketDone11
Extract11:lda LSB,y
        ora #176
        sta Ends,x
        inx
        lda ClearLow,y
        tay
        bne Extract11
BucketDone11:
        stx Ends+18
        lda #193
        sta Ends,x
        jmp Paint
Paint:  ldx #8
RankObj:stx Obj
        lda YCoords,x
        cmp #193
        bcs RankSkip
        tay
        ldx Bucket,y
        and #15
        tay
        lda Left,x
        and Inclusive,y
        tay
        lda Pop,y
        adc Right,x           ; C=0 from the accepted CMP #193
        ldx Obj
        sta YCoords,x
RankSkip:dex
        bpl RankObj
        lda #0
        sta Left+0
        sta Left+1
        sta Left+2
        sta Left+3
        sta Left+4
        sta Left+5
        sta Left+6
        sta Left+7
        sta Left+8
        sta Left+9
        sta Left+10
        sta Left+11
        sta Left+12
        sta Left+13
        sta Left+14
        sta Left+15
        sta Left+16
        sta Left+17
        sta Left+18
        sta Left+19
        sta Left+20
        sta Left+21
        sta Left+22
        sta Left+23
        sta Left+24
        sta Left+25
        sta Left+26
        sta Left+27
        sta Left+28
        sta Left+29
        sta Left+30
        sta Left+31
        sta Left+32
        sta Left+33
        sta Left+34
        sta Left+35
        sta Left+36
        sta Left+37
        lda #8
        sta Obj
PaintObj:ldy Obj
        lda YCoords,y
        cmp #193
        bcs Painted
        tax
        lda Ends-1,x
        adc #8                ; C=0 from the accepted CMP #193
        sta Span
        lda XCoords,y
        tay
        cpy #8
        lda SlotMask,y
        tay
        bcs PaintR
PaintL: tya
        ora Left,x
        sta Left,x
        lda Ends,x
        cmp Span
        bcs Painted
        inx
        bne PaintL
PaintR: tya
        ora Right,x
        sta Right,x
        lda Ends,x
        cmp Span
        bcs Painted
        inx
        bne PaintR
Painted:dec Obj
        bpl PaintObj
        jmp ReturnBank
SlotMask:
        .byte $01,$02,$04,$08,$10,$20,$40,$80,$80,$40,$20,$10,$08,$04,$02,$01
; Rendering only. Joy1 D7 is unused by steering, wagons and collisions.
; InitMatch clears D7; all later Joy1 paths mask it or preserve it.
FairEntry:
        lda HeadX0
        cmp HeadX1
        bne FairNoLive
        jmp FairCheckLive
FairNoLive:
        jmp ReturnBank
MotionKey:
        .byte $13,$13,$26,$24,$24,$00,$24,$24,$15,$13,$13,$31,$31,$51,$42,$42
        .byte $00,$42,$42,$62,$31,$31
ReadyTailBody:
        sta $02
        lda #0
        jmp TitleTailClear
        align 256
Inclusive:
        .byte $01,$01,$03,$03,$07,$07,$0f,$0f,$1f,$1f,$3f,$3f,$7f,$7f,$ff,$ff
FairNeutralSelector:
        lda $284
        cmp #7
        bcc FairSelectorDone      ; low must leave before other phase work
        cmp #45
        bcs FairSelectorDone
        bvc FairNeutralGuard
        jmp FairOuterHead
FairOuterHead:
        lda HeadY0
        bpl FairHeadZeroNormal
        adc #96                ; encoded blast HeadY-96; C is zero on admitted closed path
FairHeadZeroNormal:
        sbc #42
        cmp #8
        bcc FairSelectorDone
        ldy #95                  ; preserves entry carry for the exact closed selector
        bcs FairCommon           ; prior not-taken BCC establishes C=1
FairNeutralGuard:
        jmp NeutralBudgetProof
        nop
NeutralBudgetPass:
        lda Ptr1
        cmp #255
        bcs FairSelectorDone
        ldy #91
FairCommon:
        lda HeadY1
        bpl FairHeadOneNormal
        adc #96                ; closed path C=1, allow one extra line in the rejection below
FairHeadOneNormal:
        sbc #41
        cmp #8                       ; y100 start is after the last special odd line
        bcc FairSelectorDone
        tya
        ldx #$ff
FairSeek:
        inx
        cmp Ends,x
        bcs FairSeek
        cpy #95
        bne FairNeutralSpan
        jmp FairOuterMasks
FairNeutralSpan:
        stx $f8
        jmp PureMaskPair
FairNeutralAccept:
        lda #$76
        jmp DefaultGateVector
FairSelectInk:
        sta $f7
FairSelectorDone:
        jmp (FairEntryVec)
HudGateReturn:
        sta $02
HudDirectResume:
        lda #2
        jmp HudDirectBank0
        org $f36e
OuterEndInk:
        .byte $44,$fa
        org $f372
OuterVisibleRest:
        lda #$98
        pha                    ; ReturnBank RTS goes directly to GEven PF2 reload
        ldx $da
        sta $12                ; c67 y94; HMM0 compensates extra coarse step
        nop                    ; compensate taken BVC (+1) so HMOVE remains c73
        sta $2a                ; c73: late HMOVE; next instruction straddles the boundary
        lda #$30
        sta $04
        lda #2
        sta $1d
        lda #$44
        sta $06
        sta $08
        lda $f7
        and #2
        eor #$fa
        sta $0e
        sty $0f
        lda #$fa
        nop
        sta $08
        lda #$f8
        sta $0e
        lda #$44
        sta $08
        ldy Right,x
        lda OuterEndInk,y
        ldy #2
OuterHold:
        dey
        bne OuterHold
        sta $08
        ldy #96
        sty $1d
        lda #$36
        sta $06               ; c1 y96: deterministic boundary, no extra WSYNC
        lda #$18
        sta $0e
        lda #$94
        sta $08
        jmp ReturnBank
        org $f3c1
TitleBits2:
        .byte $c7,$28,$27,$22,$c4,$00,$e3,$14,$f3,$11,$12,$00,$13,$15,$13,$11,$71,$00,$13,$15,$13,$11,$71
TitleBits1:
        .byte $45,$45,$55,$55,$29,$00,$fb,$22,$23,$22,$22,$00,$40,$c0,$40,$40,$e0,$00,$e0,$20,$40,$80,$e0
FairDirection:
        lda HeadDir0
        bmi FairNoDir
        cmp HeadDir1
        bne FairNoDir
        jmp FairPositionY
FairNoDir:
        jmp ReturnBank
        org $f3fd
MotionHist: .byte 1,0,0,6
BoundLo8 = $f400
BallSpan77:
        adc #7             ; carry set by start comparison
        cmp Ends+1,x
        bne FairNoDir
        ldy $f3
        jmp BallExt77Tail
        org $f40d
TopHist:
        lda Hist1+1
        cmp #5
        bne TopHistNo
        lda Hist1
        cmp #6
        bne TopHistNo
        jmp TopGeom
TopHistNo: rts
        org $f41d
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40,$80,$80,$11,$11,$22,$22,$44,$44,$88,$88,$10,$10,$20,$20,$40
        .byte $40
; Raw car Y <= $9D: South requires a legal NodeY+16 edge, which cannot start at the last row.
        org $f49e
HudLegacyApply:
        sta $f7
        lda #$44
        sta Counter1
        lda #2
        jmp HudDirectBank0
        org $f4a9
FairOuterMasks:
        lda $f6
        bne FairOuterRightOnly
        lda Left,x
        ora Right,x
        lsr                    ; Z iff both packed masks are 00/01 (exact simple PF1/PF2 class)
        jmp FairInnerColor
FairOuterRightOnly:
        lda Right,x
        lsr
        ora $ef
        bne FairOuterMaskFail
        lda Left,x
        bcs OuterCheck
        eor #8
OuterCheck:
        bne FairOuterMaskFail
        stx $da
        jmp FairOuterGood
FairOuterMaskFail:
        jmp FairEntry
        org $f4cc
TitleBits0:
        .byte 0,0,0,0,0,0,0,0,0,0,0,0
; The next eleven bytes contain exactly the needed marker when ANDed with $20/$40.
TitleBits3:
        .byte $90,$a0,$a0,$a0,$90,$00,$80,$50,$50,$50,$90,$00,$20,$50,$70,$50,$50,$00,$20,$50,$70,$50,$50
OuterVisibleSetup:
        lda #$80
        sta $20               ; late HMOVE neutral P0
        sta $21               ; late HMOVE neutral P1
        lda #$00              ; trial c68 RESM0 compensation (native pixels required)
        sta $22
        lda #$fb
        pha
        jmp OuterVisibleRest
        align 256
; Raw input lower bound is 13 even for a north departure from NodeY=28:
; it subtracts at most DY=16 and ORs the result with 1. No rank passed here.
BoundHi8 = $f500
BallPrepareArrival:
BallLaneGate:
        lda $284
        cmp #18
        bcc BallBudgetFail
        jmp BallElig1
BallBudgetFail:
        jmp BallFastBudget
        org $f50d
TopPhase:
        ldx Phase
        dex
        dex
        cpx #2
        bcs TopPhaseNo
        jsr TopHist
TopPhaseNo: jmp ReturnBank
TopIndex: .byte 0,19
        org $f51d
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04,$08,$08,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04
        .byte $04
; Raw car Y <= $9D: South requires a legal NodeY+16 edge, which cannot start at the last row.
        org $f59e
HudLatePost:
        sbc #84              ; carry is set by the qualified CMP #1 before WSYNC
        cmp #16
        bcc HudLateExit
HudLateCommit:
        lda #$76
        sta $f7
        lda #$bf
        sta $f8
        lda #$fc
        sta $f9
HudLateExit:
        lda #2
        jmp HudDirectBank0
FairOuterEarlyFail:
        jmp FairEntry
FairInnerColor:
        bne FairOuterEarlyFail
        lda #$59
        jmp DefaultGateVector
        org $f5c1
TitleBits4:
        .byte $13,$94,$55,$34,$13,$00,$e8,$09,$0e,$09,$e8,$00,$ae,$a8,$4c,$48,$4e,$00,$ae,$a8,$4c,$48,$4e
TitleBits5:
        .byte $01,$00,$03,$02,$01,$00,$11,$10,$10,$00,$11,$00,$03,$05,$03,$05,$05,$00,$73,$15,$33,$45,$75
FairCheckLive:
        .byte $a7,Lives     ; NMOS LAX zp, preserving full life mask in X
        and #3
        beq FairNoX
        txa
        and #12
        beq FairNoX
        jmp FairDirection
FairNoX:
        jmp ReturnBank
        align 256
; Only unused coarse masks with seven bits are aliases; decode exactly.
MotionEntry:
        bit $285
        bmi MotionExit
        lda $284
        cmp #18
        bcc MotionExit
        lda Ends+18
        cmp #14
        bcc MotionSized
MotionExit:
        ldx $f2
        bpl FairNoX
        jmp BallLaneGate
MotionSized:
        lda Right+18
        beq MotionFresh
        ldx Right+17
        ldy Right+16
        bmi MotionRestoreRight
MotionRestoreLeft:
        sta Left,x
        dex
        cpx Right+16
        bne MotionRestoreLeft
        beq MotionRestoreDone
MotionRestoreRight:
        tya
        and #$7f
        sta Mask
        lda Right+18
MotionRestoreRLoop:
        sta Right,x
        dex
        cpx Mask
        bne MotionRestoreRLoop
MotionRestoreDone:
        lda #0
        sta Right+18
MotionFresh:
        ldy Phase
        beq MotionExit
        cpy #16
        bcs MotionExit
        lda #0
        sta Obj
MotionNext:
        bit $285
        bmi MotionExit
        lda $284
        cmp #22
        bcc MotionExit
        jsr MotionOne
        lda Right+18
        bne MotionExit
        lda Obj
        clc
        adc #3
        sta Obj
        cmp #6
        bcc MotionNext
        bcs MotionExit
MotionOne:
        ldy Obj
        lda YCoords,y
        cmp #193
        beq MotionOneExit
        lda XCoords,y
        cmp #16
        bcs MotionOneExit
        sta Tmp3
        ldx MotionHist,y
        lda Hist0-1,x
        sec
        sbc Hist0,x
        cmp #1
        beq MotionEast
        cmp #255
        bne MotionOneExit
        lda #11
        bne MotionDirection
MotionEast:
        lda #0
MotionDirection:
        sta Mask
        lda Hist0,x
        and #$0f
        clc
        adc Mask
        cpy #3
        bcc MotionSeat0
        adc #21
MotionSeat0:
        jmp MotionKeyTest
MotionOneExit:
        rts
MotionBits:
        .byte $00,$e0,$00,$06,$38,$3e,$06,$00,$00,$00,$07,$38,$c0,$c0,$f8,$00
        org $f6b5
FairOuterHeadVec: .word FairOuterHead
        org $f6b8
BallExt77Tail:
        txa
        clc
        adc $f2
        sta $f2
        jmp BallElig2
        org $f6c1
ReadyArtBank3:
        lda #$20
        bit Lives
        bpl TitleMask
        asl
TitleMask:
        sta TouchCount          ; overwritten before every InitMatch
        ldx #45
ReadyTop:
        sta $02
        dex
        bne ReadyTop
        ldy #0
        jmp ReadyRow
        org $f6d6
HudTripleSwitchBridge:
        jmp HudTripleEnterBank3
        org $f6d9
OuterVisible:
        lda #$18
        sta $0e
        ldy #0
        sty $1b
        sty $1c
        lda #$94
        sta $08
        lda #$fe
        sta $0f
        jmp OuterVisibleSetup
        org $f6ee
MotionEncode:
        sta Tmp3
        cmp SlotMask,y
        beq MotionSingle
        jmp MotionMix
MotionSingle:
        eor #$ff
        cmp #$7f           ; return Z on the unsafe seam alias: caller keeps its coarse mask
MotionHave:
        sta Right+15
        rts
        align 256
MotionKeyTest:
        lsr
        tax
        lda MotionKey,x
        bcc MotionLowDigit
        lsr
        lsr
        lsr
        lsr
MotionLowDigit:
        and #7
        ldy Phase
        cpy #8
        bcc MotionLowByte
        ora #8
MotionLowByte:
        tax
        lda MotionBits,x
        sta Tmp2
        tya
        and #7
        tax
        lda SlotMask,x
        and Tmp2
        beq MotionBad
MotionEligible:
        ldy Obj
        ldx MotionHist,y
        lda Hist0,x
        and #$f0
        clc
        adc #29
        sta Tmp2
        ldy #8
MotionOther:
        cpy Obj
        beq MotionOtherNext
        lda XCoords,y
        cmp Tmp3
        bne MotionOtherNext
        lda YCoords,y
        cmp #193
        bcs MotionOtherNext
        cmp #19
        bcs MotionRawY
        tax
        lda Ends-1,x
MotionRawY:
        sec
        sbc Tmp2
        clc
        adc #7
        cmp #15
        bcc MotionBad
MotionOtherNext:
        dey
        bpl MotionOther
        lda Tmp2
        ldx #0
MotionFind:
        cmp Ends,x
        beq MotionStart
        inx
        cpx #14
        bcc MotionFind
MotionBad:
        rts
MotionStart:
        clc
        adc #8
        sta Span
        stx Mask
        ldy Tmp3
        inx
        cpy #8
        bcs MotionReadRight
        lda Left,x
        jsr MotionEncode
        beq MotionBad
        bne MotionCheckLeft
MotionReadRight:
        lda Right,x
        jsr MotionEncode
        beq MotionBad
        bne MotionCheckRight
MotionCheckLeft:
        lda Left,x
        cmp Tmp3
        bne MotionBad
        lda Ends,x
        cmp Span
        bcs MotionWriteLeft
        inx
        bne MotionCheckLeft
MotionWriteLeft:
        jsr MotionStoreMeta
MotionLeftLoop:
        sta Left,x
        dex
        cpx Mask
        bne MotionLeftLoop
        rts
MotionCheckRight:
        lda Right,x
        cmp Tmp3
        bne MotionBad
        lda Ends,x
        cmp Span
        bcs MotionWriteRight
        inx
        bne MotionCheckRight
MotionWriteRight:
        jsr MotionStoreMeta
MotionRightLoop:
        sta Right,x
        dex
        cpx Mask
        bne MotionRightLoop
        rts
BallSet:
        sty $ef
        bne BallMask
        org $f7c2
FairEntryVec: .word FairEntry
        org $f7c5
FairPositionY:
        lda HeadY0
        cmp HeadY1
        bne FairNoY
        ; Toggle only on complete same-direction overlap, including Phase 16 -> 0.
        ldx #0
        lda Joy1
        eor #$80
        sta Joy1
        bmi FairHide
        ldx #2
FairHide:
        ; Bank 0 ArtBlank is FA20. Render Y is 28..163.
        lda #$04
        sta Ptr0,x
        lda #$fa
        sta Ptr0+1,x
FairNoY:
        jmp ReturnBank
        org $f7e3
        jmp ReadyArtBank3
        lda $fff6
MotionMetaLeft:
        sta Right+16
        lda Tmp3
        sta Right+18
        lda Right+15
        rts
        org $f7f3
        jmp HudTripleStack3
        org $f7f6
        jmp FairNeutralSelector
BallMask:
        and #$7f
        sta $14,x
BallBack:
        jmp ReturnBank
        align 256
; Bucket inputs are raw car rows before rank encoding. NodeY >=28, DY<=16
; and car rows are odd, so even a north edge from the top cannot read <13.
Bucket = $f800
BallFastBudget:
        cmp #15                ; bounded fixed-span fast path; generic path still needs #18
        bcc BallBack
        lda $f3
        ldx #6                ; never scan: one probe and same exact end/mask proof 
        cmp Ends,x
        bne BallBack
        jmp BallSpan77
BallElig2:
        ldx $f2
        bpl BallBack
        lda $14,x
        and #$be
        cmp #$80
        jmp BallGuardResult
        org $f81c
        .byte $01,$01,$01,$01,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02,$02
        .byte $02,$02,$02,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03,$03
        .byte $03,$03,$03,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
        .byte $04,$04,$04,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05
        .byte $05,$05,$05,$06,$06,$06,$06,$06,$06,$06,$06,$06,$06,$06,$06,$06
        .byte $06,$06,$06,$07,$07,$07,$07,$07,$07,$07,$07,$07,$07,$07,$07,$07
        .byte $07,$07,$07,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$08,$08,$09,$09,$09,$09,$09,$09,$09,$09,$09,$09,$09,$09,$09
        .byte $09
; Raw car Y <= $9D: South requires a legal NodeY+16 edge, which cannot start at the last row.
        org $f89e
HudGateProof:
        bit Lives
        bvs HudGateReject
        ldx Tmp3
        dex
        cpx #16
        bcs HudGateReject
        lda #91
        cmp Ends,x
        bcc HudGateReject
        lda Ends+2,x
        cmp #100
        bcc HudGateReject
        lda Left+1,x
        ora Right+1,x
        ora Left+2,x
        jmp HudLateMaskTail
HudGateReject:
        jmp HudLegacyEarly
        org $f8c1
ReadyRow:
        ldx #4
ReadyArtLine:
        sta $02
        lda TitleBits0,y
        and TouchCount
        sta $0d
        lda TitleBits1,y
        sta $0e
        lda TitleBits2,y
        sta $0f
        REPEAT 5
        nop
        REPEND
        lda TitleBits3,y
        sta $0d
        lda TitleBits4,y
        sta $0e
        lda TitleBits5,y
        sta $0f
        dex
        bne ReadyArtLine
        iny
        cpy #23
        bne ReadyRow
        jmp ReadyTailBody
BallGuardResult:
        bne BallReject2
        lda $14,x
        jmp TopBallSet
BallReject2:
        jmp ReturnBank
        align 256
LSB:
        .byte $00,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01
        .byte $09,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01
        .byte $0b,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03
NeutralBudgetLimit:
        tax
        lda NeutralSpanLimit-7,x
        tax
        jmp NeutralBudgetCheck
HudTripleRejectBank3:
        jmp HudGateProof
HudTriplePassBank3:
        jmp HudLateCommit
HudTripleEnterBank3:
        lda $fff8
        org $f940
        .byte $0d,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01
        .byte $09,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01
        .byte $0b,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03
NeutralBudgetCheck:
        cpx Ends+18
        bcs NeutralBudgetGo
        lda Ends,x
        cmp #100
        bcs NeutralBudgetGo
NeutralBudgetReject:
        jmp FairSelectorDone
NeutralBudgetLow:
        jmp NeutralBudgetLimit
        org $f980
        .byte $0f,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01
        .byte $09,$01,$03,$01,$05,$01
MixedVeryLowTail:
        lda Ends,x
        cmp #100
        bcc NeutralBudgetReject
        jmp MixedAfterThreshold
        org $f9a0
        .byte $0b,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03
NeutralBudgetProof:
        sta $f9              ; live only as a guard until the final gate vector is installed
        cmp #11
        bcc NeutralBudgetLow
        bne NeutralBudgetGo
        ldx Ends+18
        cpx #15
        bcs NeutralBudgetReject
NeutralBudgetGo:
        jmp NeutralBudgetPass
        org $f9c0
        .byte $0d,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01
        .byte $09,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01
        .byte $0b,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03
DefaultGateVector:
        sta $f7
        lsr                    ; pure 76 → C=0, inner 59 → C=1
        lda #$bf
        adc #0
        sta $f8
        lda #$fc
        sta $f9
        jmp FairSelectorDone
        org $fa00
        align 256
ClearLow:
        .byte $00,$00,$00,$02,$00,$04,$04,$06,$00,$08,$08,$0a,$08,$0c,$0c,$0e
        .byte $00,$10,$10,$12,$10,$14,$14,$16,$10,$18,$18,$1a,$18,$1c,$1c,$1e
        .byte $00,$20,$20,$22,$20,$24,$24,$26,$20,$28,$28,$2a,$28,$2c,$2c
MixedAfterThreshold:
        lda $ef
        bne MixedThresholdReject
        lda HeadY0
        bmi MixedThresholdReject      ; don't admit a blast pseudo-Y here
        sbc #42                      ; threshold CMP #11 supplied C=1
        cmp #9
        bcc MixedThresholdReject     ; true P0 rows may touch the gate only in [42,50]
        jmp MixedHeads
        org $fa40
        .byte $00,$40,$40,$42,$40,$44,$44,$46,$40,$48,$48,$4a,$48,$4c,$4c,$4e
        .byte $40,$50,$50,$52,$50,$54,$54,$56,$50,$58,$58,$5a,$58,$5c,$5c,$5e
        .byte $40,$60,$60,$62,$60,$64,$64,$66,$60,$68,$68,$6a,$68,$6c,$6c
MixedSelect:
        lda #$76
        sta $f7
        lda #$00
        sta $f8
        lda #$f0
        sta $f9
        jmp FairSelectorDone
        org $fa80
        .byte $00,$80,$80,$82,$80,$84,$84,$86,$80,$88,$88,$8a,$88,$8c,$8c,$8e
        .byte $80,$90,$90,$92,$90,$94
MixedThresholdReject:
        jmp FairSelectorDone
HudPreReject:
        jmp HudGateReturn
NeutralSpanLimit:
        .byte 6,8,10,10
        org $faa0
        .byte $80,$a0,$a0,$a2,$a0,$a4,$a4,$a6,$a0,$a8,$a8,$aa,$a8,$ac,$ac
MixedSpanNext:
        lda Ends,x
        cmp #100
        bcs MixedSelect
        inx
        bne MixedMaskPair
MixedReject:
        jmp FairSelectorDone
FairOuterGood:
        adc #$19
        jmp FairSelectInk
        org $fac0
        .byte $80,$c0,$c0,$c2,$c0,$c4,$c4,$c6,$c0,$c8,$c8,$ca,$c8,$cc,$cc,$ce
        .byte $c0,$d0,$d0,$d2,$d0,$d4
HudLateMaskTail:
        ora Right+2,x
        cmp #1
        bne HudPreReject
        jmp HudPreHead
        org $fae0
        .byte $c0,$e0,$e0,$e2,$e0,$e4,$e4,$e6,$e0,$e8,$e8,$ea,$e8,$ec,$ec
MixedMaskPair:
        lda Left,x
        and #$f7
        bne MixedReject
        lda Right,x
        cmp #2
        bcs MixedReject
        jmp MixedSpanNext
        org $fb00
        align 256
Pop:
        .byte $00,$01,$01,$02,$01,$02,$02,$03,$01,$02,$02,$03,$02,$03,$03,$04
        .byte $01,$02,$02,$03,$02,$03,$03,$04,$02,$03,$03,$04,$03,$04,$04,$05
        .byte $01,$02,$02,$03,$02,$03,$03,$04,$02,$03,$03,$04,$03,$04,$04
MixedThresholdEntry:
        lda $f9
        cmp #11
        bcc MixedThresholdLow
        jmp MixedAfterThreshold
MixedThresholdLow:
        cmp #9
        bcs MixedLowCheck
        jmp MixedVeryLow
        org $fb40
        .byte $01,$02,$02,$03,$02,$03,$03,$04,$02,$03,$03,$04,$03,$04,$04,$05
        .byte $02,$03,$03,$04,$03,$04,$04,$05,$03,$04,$04,$05,$04,$05,$05,$06
        .byte $02,$03,$03,$04,$03,$04,$04,$05,$03,$04,$04,$05,$04,$05,$05
MixedHeads:
        lda HeadY1
        cmp #42
        bcs MixedHeadsReject
        ldx $f8
        jmp MixedMaskPair
MixedHeadsReject:
        jmp FairSelectorDone
        org $fb80
        .byte $01,$02,$02,$03,$02,$03,$03,$04,$02,$03,$03,$04,$03,$04,$04,$05
        .byte $02,$03,$03,$04,$03,$04
MixedLowCheck:
        lda Ends+9
        cmp #100
        bcc MixedThresholdExit
        jmp MixedAfterThreshold
        org $fba0
        .byte $02,$03,$03,$04,$03,$04,$04,$05,$03,$04,$04,$05,$04,$05,$05
PureSpanNext:
        inx
        bne PureMaskPair
MixedStart:
        jmp MixedThresholdEntry
HudPreHead:
        lda $df              ; P1 ArtPtr's normalized raster start
        sta $02
        jmp HudLatePost
MixedThresholdExit:
        jmp FairSelectorDone
        org $fbc0
        .byte $02,$03,$03,$04,$03,$04,$04,$05,$03,$04,$04,$05,$04,$05,$05,$06
        .byte $03,$04,$04,$05,$04,$05
MixedVeryLow:
        tax
        lda VeryLowBounds-7,x
        tax
        jmp MixedVeryLowTail
VeryLowBounds:
        .byte 2,8
        org $fbe0
        .byte $03,$04,$04,$05,$04,$05,$05,$06,$04,$05,$05,$06,$05,$06,$06
PureMaskPair:
        lda Left,x
        ora Right,x
        cmp #2
        bcs MixedStart
        lda Ends,x
        cmp #100
        bcc PureSpanNext
        jmp FairNeutralAccept
        org $fc00
CGFree=$eb
CGP0=$ee
CGP1=$f4
CGNode=$f5
        org $fc00
ClaimAttach:
        jsr CGUnpack
CGFreightsReady:
        lda FreightQueue
        bpl CGSame
        jmp CGDone
CGSame: lda Lives
        and #$30
        bne CGClaim0
        lda Hist0+4
        cmp Hist1+4
        bne CGClaim0
        jmp CGPending
CGClaim0:lda Lives
        and #16
        bne CGClaim1
        lda Delay
        and #2
        bne CGClaim1
        lda Joy0
        and #$78
        lsr
        lsr
        lsr
        tax
        lda CGCountLUT,x
        cmp #2
        bcs CGClaim1
        ldx Hist0+4
        lda CGSiteID,x
        bmi CGClaim1
        ldx #2
CGFind0:cmp CGFree,x
        bne CGNext0
        lda #$ff
        sta CGFree,x
        lda Joy0
        clc
        adc #32
        sta Joy0
        jmp CGClaim1
CGNext0:dex
        bpl CGFind0
CGClaim1:lda Lives
        and #32
        bne CGPending
        lda Delay
        and #4
        bne CGPending
        lda Joy1
        and #$78
        lsr
        lsr
        lsr
        tax
        lda CGCountLUT,x
        cmp #2
        bcs CGPending
        ldx Hist1+4
        lda CGSiteID,x
        bmi CGPending
        ldx #2
CGFind1:cmp CGFree,x
        bne CGNext1
        lda #$ff
        sta CGFree,x
        lda Joy1
        clc
        adc #32
        sta Joy1
        jmp CGPending
CGNext1:dex
        bpl CGFind1
CGPending:lda #$ff
        sta CGP0
        sta CGP1
CGPTest0:lda Lives
        and #16
        bne CGPTest1
        lda Joy0
        and #$60
        beq CGPTest1
        lda Joy0
        and #$18
        lsr
        lsr
        lsr
        tax
        lda Hist0,x
        sta CGP0
CGPTest1:lda Lives
        and #32
        bne CGCompare
        lda Joy1
        and #$60
        beq CGCompare
        lda Joy1
        and #$18
        lsr
        lsr
        lsr
        tax
        lda Hist1,x
        sta CGP1
CGCompare:lda CGP0
        cmp CGP1
        beq CGDone
        cmp #$ff
        beq CGAttach1
        jsr CanAttach
        bcc CGAttach1
        lda Joy0
        sbc #24
        sta Joy0
CGAttach1:lda CGP1
        cmp #$ff
        beq CGDone
        jsr CanAttach
        bcc CGDone
        lda Joy1
        sbc #24
        sta Joy1
CGDone: lda Goods2
        and #15
        ldx CGFree
        bpl CGPack1
        ora #$10
CGPack1:ldx CGFree+1
        bpl CGPack2
        ora #$20
CGPack2:ldx CGFree+2
        bpl CGPackDone
        ora #$40
CGPackDone:
        tax
        eor Goods2
        and #$70
        beq CGSaveGoods
        lda Delay
        ora #$40           ; one phase-16 claim cue, not a lingering vacancy
        sta Delay
CGSaveGoods:
        stx Goods2
        ; Eligibility is consumed next phase 0, after phase-16 display.
        ; Its computation now runs in the preceding VBLANK.
CGFinish:lda Delay
        and #$f9
        sta Delay
        jmp ReturnBank
CanAttach:sta CGNode
        bit Lives
        bvc CGCheck0
        ldy $f6
        beq CGGateA
        eor #2
CGGateA:cmp #66
        beq CGBlocked
        cmp #72
        beq CGBlocked
CGCheck0:lda Lives
        and #16
        bne CGCheck1
        lda Hist0+4
        cmp CGNode
        beq CGBlocked
        lda Joy0
        and #$18
        beq CGCheck1
        tax
        lda Hist0
        cmp CGNode
        beq CGBlocked
        cpx #$10
        bcc CGCheck1
        lda Hist0+1
        cmp CGNode
        beq CGBlocked
        cpx #$18
        bcc CGCheck1
        lda Hist0+2
        cmp CGNode
        beq CGBlocked
CGCheck1:lda Lives
        and #32
        bne CGCheckFree
        lda Hist1+4
        cmp CGNode
        beq CGBlocked
        lda Joy1
        and #$18
        beq CGCheckFree
        tax
        lda Hist1
        cmp CGNode
        beq CGBlocked
        cpx #$10
        bcc CGCheckFree
        lda Hist1+1
        cmp CGNode
        beq CGBlocked
        cpx #$18
        bcc CGCheckFree
        lda Hist1+2
        cmp CGNode
        beq CGBlocked
CGCheckFree:ldx #2
CGFreeLoop:ldy CGFree,x
        bmi CGFreeNext
        lda SiteNode,y
        cmp CGNode
        beq CGBlocked
CGFreeNext:dex
        bpl CGFreeLoop
        sec
        rts
CGBlocked:clc
        rts
SiteNode: .byte 0,4,6,9,49,51,54,58,80,84,87,89,129,132,134,138
CGPool: lda #$ff
        sta $f4
        sta $f5
CGPool0:lda Lives
        and #16
        bne CGPool1
        ldy Hist0+4
        lda CGSiteID,y
        bmi CGCount0
        tay
        lda $f4
        and CGClearLo,y
        sta $f4
        lda $f5
        and CGClearHi,y
        sta $f5
CGCount0:lda Joy0
        lsr
        lsr
        lsr
        and #15
        tax
        lda CGCountLUT,x
        tax
CGPoolLoop0:ldy Hist0,x
        lda CGSiteID,y
        bmi CGPoolNext0
        tay
        lda $f4
        and CGClearLo,y
        sta $f4
        lda $f5
        and CGClearHi,y
        sta $f5
CGPoolNext0:dex
        bpl CGPoolLoop0
CGPool1:lda Lives
        and #32
        bne CGPoolFree
        ldy Hist1+4
        lda CGSiteID,y
        bmi CGCount1
        tay
        lda $f4
        and CGClearLo,y
        sta $f4
        lda $f5
        and CGClearHi,y
        sta $f5
CGCount1:lda Joy1
        lsr
        lsr
        lsr
        and #15
        tax
        lda CGCountLUT,x
        tax
CGPoolLoop1:ldy Hist1,x
        lda CGSiteID,y
        bmi CGPoolNext1
        tay
        lda $f4
        and CGClearLo,y
        sta $f4
        lda $f5
        and CGClearHi,y
        sta $f5
CGPoolNext1:dex
        bpl CGPoolLoop1
CGPoolFree:ldx #2
CGPoolFreeLoop:ldy CGFree,x
        bmi CGPoolFreeNext
        lda $f4
        and CGClearLo,y
        sta $f4
        lda $f5
        and CGClearHi,y
        sta $f5
CGPoolFreeNext:dex
        bpl CGPoolFreeLoop
        jmp PoolBank
CGCountLUT:
        .byte $00,$00,$01,$02,$00,$01,$02,$03,$01,$02,$03,$04,$02,$03,$04,$05
CGClearLo:
        .byte $fe,$fd,$fb,$f7,$ef,$df,$bf,$7f,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
CGClearHi:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$fe,$fd,$fb,$f7,$ef,$df,$bf,$7f
        org $fe88 ; fixed route-site table, includes executable negative holes
CGSiteID:
        .byte $00,$ff,$ff,$ff,$01,$ff,$02,$ff,$ff,$03,$ff,$ff
TitleTailClear:
        sta $0d
        sta $0e
        sta $0f
        ldx #54
ReadyTail:
        sta $02
        dex
        bne ReadyTail
TitleTailFinish:
        inx                    ; ReadyTail reaches zero; 2 cycles, same CTRL value
        stx $0a
        jmp $f7e6
        org $fea7
        .byte $ff,$ff
HudLegacyLate:
        lda Left+8
        ora Right+8
        bne HudLegacyLateNo
        lda #$f6
        jmp HudLegacyApply
        .byte $ff
HudDirectBank0:
        sta $fff6           ; all three bytes signed-negative in CGSiteID; resume at $FEB8
        .byte $ff,$04,$ff,$05,$ff,$ff,$06,$ff,$ff,$ff,$07
HudTripleStack3:
        pla                  ; consume the unneeded dummy Ball Position JSR return
        pla
        sta $02              ; first WSYNC precisely as in the schedule-only probe (y58)
        jmp HudTripleSwitchBridge ; bytes at real CG node 40 remain negative
TopFinish:
        lda Joy1
        and #$18
        beq TopFinishNoCargo
        lda #$7f
        sta Left+1,x
        tya
        sta Left+2,x
TopFinishNoCargo: rts
        .byte $08,$ff,$ff,$ff,$09,$ff,$ff,$0a,$ff,$0b,$ff,$ff,$ff
; Overlay only on NeighborMask=0 (indices 5D-5F, 61-69, 6B-6F, 71-79)
; or still-negative bytes at real nodes 6A,70,7A.
HudLegacyNo:
        jmp HudGateReturn
        .byte $ff
        .byte $ff,$ff
HudLegacyEarly:
        bvs HudLegacyNo      ; gate entry BIT Lives is still the last write of V
        lda #90
        cmp Ends+7
        bcc HudLegacyNo
        lda Ends+8
        cmp #100
        bcc HudLegacyNo
        lda Ends+18
        cmp #9
        bcc HudLegacyNo
        sta $02
        jmp HudLegacyLate
HudLegacyLateNo:
        jmp HudDirectResume
        .byte $ff,$ff,$0c,$ff,$ff,$0d,$ff,$0e,$ff,$ff,$ff,$0f
        org $ff13
DeferredPool:
        lda FreightQueue
        bmi DeferredNone
        beq DeferredNone
        lda $ce
        cmp #2
        bcs DeferredNone
        jsr CGUnpack
        jmp CGPool
DeferredNone:
        jmp PoolBank
CGUnpack:
        lda Goods01
        and #15
        sta CGFree
        lda Goods01
        lsr
        lsr
        lsr
        lsr
        sta CGFree+1
        lda Goods2
        and #15
        sta CGFree+2
        ldx #2
DeferredSlot:
        lda Goods2
        and DeferredMask,x
        beq DeferredKeep
        lda #$ff
        sta CGFree,x
DeferredKeep:
        dex
        bpl DeferredSlot
        rts
DeferredMask: .byte $10,$20,$40
MotionStoreMeta:
        stx Right+17
        lda #0
        cpy #8
        ror
        ora Mask
        jmp MotionMetaLeft
MixBase: .byte 5,0,6,0,0,160,0,0,0,0,160,0,0,6,0,5
BallElig1:
        lda $f3
        ldx #255
BallFind77:
        inx
        cmp Ends,x
        bcc ReturnBank
        bne BallFind77
        jmp BallSpan77
MotionMixFail:
        lda #0
        rts
        org $ff80
TopBallSet:
        sty $ef
        and #$7f
        sta $14,x
        cpy #109
        bne ReturnBank
        jmp TopPhase
        org $ff8f
        jmp $fc00
PoolBank: lda $fff7
        jmp DeferredPool
        org $ff98
InitialFillBank: lda $fff8
        jmp DeferredPool
        org $ff9e
TopGeom:
        lda Ends+2
        cmp #37
        bne TopRts
        lda TopIndex,x
        tax
        jmp TopMasks
TopRts: rts
MotionMix:
        cmp MixBase,y
        bne MotionMixFail
        cmp #0
        beq MotionMixHave
        bmi MotionMixHigh
        adc #140
        bne MotionMixHave
MotionMixHigh:
        lda #159
MotionMixHave:
        jmp MotionHave
        org $ffc0
ResetStub: lda $fff8
TopMasks:
        lda Left+1,x
        cmp #$80
        bne TopRts
        lda Left+2,x
        jmp TopSelect
        org $ffcf
EndsBankLanding: jmp $f000
MarkBank: lda $fff9
        jmp $f006
PaintBank: lda $fff9
        jmp $f003
TopSelect:
        ldy #$7f
        cpx #0
        beq TopCompare
        eor #4
        ldy #$9d
TopCompare:
        cmp #$80
        bne TopRts
        jmp TopFinish
        org $fff0
ReturnBank: lda $fff6
        rts
        org $fffa
        .word ResetStub,ResetStub,ResetStub
