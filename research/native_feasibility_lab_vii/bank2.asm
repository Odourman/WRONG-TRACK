        processor 6502
Ends=$80
L1=$8d
L2=$9a
R1=$a7
R2=$b4
Hist0=$c1
Next0=$c4
Hist1=$c5
Next1=$c8
Joy0=$c9
Joy1=$ca
Phase=$cb
Audio=$cc
Timer=$cd
OverTimer=$ce
Count=$cf
InsertVal=$d0
Obj=$d1
Stop=$d2
StartY=$ee
Seed=$d3
Delay=$f4
Hits=$f5
XVal=$d4
HeadX0=$d5
HeadY0=$d6
HeadDir0=$d7
HeadX1=$d8
HeadY1=$d9
HeadDir1=$da
XCoords=$df
YCoords=$e5
From=$eb
To=$ec
PosX=$ed
PosY=$ee
Ptr0=$df
Ptr1=$e1
Counter0=$e3
Counter1=$e4
Row=$e5
ScheduleIndex=$e6
TouchCount=$db
EnvCount=$dc
DXIndex=$eb
DYBit=$ec
ContactPtr=$ed
Flags=$cc
SpawnA=$cd
SpawnB=$ce
Clock=$cf
Score=$dd
Goods=$de
        org $f000
        cpx #0
        beq ContactImpl
        jmp Rules
ContactImpl:
        lda #0
        sta TouchCount
        sta EnvCount
        sta ContactPtr
        lda Phase
        bne RegularContact
        jmp GridContact
RegularContact: lda HeadY1
        sec
        sbc HeadY0
        cmp #36
        bcc CheckTrainX
        cmp #221
        bcs CheckTrainX
        jmp ReturnBank
CheckTrainX: lda HeadX1
        sec
        sbc HeadX0
        cmp #60
        bcc CheckPairs
        cmp #197
        bcs CheckPairs
        jmp ReturnBank
CheckPairs:
P00:
        lda HeadX1
        sec
        sbc HeadX0
        cmp #8
        bcc XOK00
        cmp #249
        bcc Skip00
XOK00: clc
        adc #7
        sta DXIndex
        lda HeadY1
        sec
        sbc HeadY0
        cmp #4
        bcc YOK00
        cmp #253
        bcc Skip00
YOK00: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda HeadDir0
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy HeadDir1
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip00
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip00:
P01:
        lda YCoords+2
        cmp #193
        bcs Skip01
        lda XCoords+2
        asl
        asl
        sec
        sbc HeadX0
        cmp #8
        bcc XOK01
        cmp #249
        bcc Skip01
XOK01: clc
        adc #7
        sta DXIndex
        lda YCoords+2
        lsr
        sec
        sbc HeadY0
        cmp #4
        bcc YOK01
        cmp #253
        bcc Skip01
YOK01: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda HeadDir0
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy #4
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip01
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip01:
P02:
        lda YCoords+3
        cmp #193
        bcs Skip02
        lda XCoords+3
        asl
        asl
        sec
        sbc HeadX0
        cmp #8
        bcc XOK02
        cmp #249
        bcc Skip02
XOK02: clc
        adc #7
        sta DXIndex
        lda YCoords+3
        lsr
        sec
        sbc HeadY0
        cmp #4
        bcc YOK02
        cmp #253
        bcc Skip02
YOK02: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda HeadDir0
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy #4
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip02
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip02:
P10:
        lda YCoords+0
        cmp #193
        bcs Skip10
        lda XCoords
        asl
        asl
        sta DXIndex
        lda HeadX1
        sec
        sbc DXIndex
        cmp #8
        bcc XOK10
        cmp #249
        bcc Skip10
XOK10: clc
        adc #7
        sta DXIndex
        lda YCoords
        lsr
        sta DYBit
        lda HeadY1
        sec
        sbc DYBit
        cmp #4
        bcc YOK10
        cmp #253
        bcc Skip10
YOK10: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda #4
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy HeadDir1
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip10
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip10:
P11:
        lda YCoords+0
        cmp #193
        bcs Skip11
        lda YCoords+2
        cmp #193
        bcs Skip11
        lda XCoords+2
        sec
        sbc XCoords
        asl
        asl
        cmp #8
        bcc XOK11
        cmp #249
        bcc Skip11
XOK11: clc
        adc #7
        sta DXIndex
        lda YCoords
        lsr
        sta DYBit
        lda YCoords+2
        lsr
        sec
        sbc DYBit
        cmp #4
        bcc YOK11
        cmp #253
        bcc Skip11
YOK11: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda #4
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy #4
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip11
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip11:
P12:
        lda YCoords+0
        cmp #193
        bcs Skip12
        lda YCoords+3
        cmp #193
        bcs Skip12
        lda XCoords+3
        sec
        sbc XCoords
        asl
        asl
        cmp #8
        bcc XOK12
        cmp #249
        bcc Skip12
XOK12: clc
        adc #7
        sta DXIndex
        lda YCoords
        lsr
        sta DYBit
        lda YCoords+3
        lsr
        sec
        sbc DYBit
        cmp #4
        bcc YOK12
        cmp #253
        bcc Skip12
YOK12: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda #4
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy #4
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip12
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip12:
P20:
        lda YCoords+1
        cmp #193
        bcs Skip20
        lda XCoords+1
        asl
        asl
        sta DXIndex
        lda HeadX1
        sec
        sbc DXIndex
        cmp #8
        bcc XOK20
        cmp #249
        bcc Skip20
XOK20: clc
        adc #7
        sta DXIndex
        lda YCoords+1
        lsr
        sta DYBit
        lda HeadY1
        sec
        sbc DYBit
        cmp #4
        bcc YOK20
        cmp #253
        bcc Skip20
YOK20: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda #4
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy HeadDir1
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip20
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip20:
P21:
        lda YCoords+1
        cmp #193
        bcs Skip21
        lda YCoords+2
        cmp #193
        bcs Skip21
        lda XCoords+2
        sec
        sbc XCoords+1
        asl
        asl
        cmp #8
        bcc XOK21
        cmp #249
        bcc Skip21
XOK21: clc
        adc #7
        sta DXIndex
        lda YCoords+1
        lsr
        sta DYBit
        lda YCoords+2
        lsr
        sec
        sbc DYBit
        cmp #4
        bcc YOK21
        cmp #253
        bcc Skip21
YOK21: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda #4
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy #4
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip21
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip21:
P22:
        lda YCoords+1
        cmp #193
        bcs Skip22
        lda YCoords+3
        cmp #193
        bcs Skip22
        lda XCoords+3
        sec
        sbc XCoords+1
        asl
        asl
        cmp #8
        bcc XOK22
        cmp #249
        bcc Skip22
XOK22: clc
        adc #7
        sta DXIndex
        lda YCoords+1
        lsr
        sta DYBit
        lda YCoords+3
        lsr
        sec
        sbc DYBit
        cmp #4
        bcc YOK22
        cmp #253
        bcc Skip22
YOK22: clc
        adc #3
        tay
        lda BitMask,y
        sta DYBit
        lda #1
        sta EnvCount
        lda #4
        clc
        adc #>Contact0
        sta ContactPtr+1
        ldy #4
        lda Offset15,y
        clc
        adc DXIndex
        tay
        lda (ContactPtr),y
        and DYBit
        beq Skip22
        lda #1
        sta TouchCount
        jmp ReturnBank
Skip22:
        jmp ReturnBank
BitMask: .byte 1,2,4,8,16,32,64
Offset15: .byte 0,15,30,45,60
        align 256
Contact0:
        .byte $00,$0c,$1e,$3e,$3f,$3f,$7e,$7f,$3f,$7e,$7e,$3e,$3c,$18,$00
        .byte $00,$00,$0e,$1f,$3f,$7f,$7e,$3f,$7f,$7f,$3e,$3e,$1e,$0c,$00
        .byte $00,$00,$1c,$3e,$7f,$3f,$3f,$7e,$3e,$3e,$7c,$3c,$3c,$18,$10
        .byte $00,$00,$38,$7c,$7e,$3f,$7f,$7f,$7e,$3e,$7e,$7c,$38,$30,$00
        .byte $00,$3e,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7e,$3e,$3c
        align 256
Contact1:
        .byte $00,$18,$3c,$3e,$3e,$7f,$7f,$7e,$3f,$7f,$7e,$7c,$38,$00,$00
        .byte $00,$00,$1c,$3e,$7f,$7f,$7f,$3e,$7f,$7f,$7f,$3e,$1c,$00,$00
        .byte $00,$00,$38,$7c,$7e,$3f,$7f,$7f,$7e,$3e,$7e,$7c,$38,$30,$00
        .byte $00,$00,$70,$78,$7c,$3e,$7f,$7f,$7f,$3e,$7c,$78,$70,$00,$00
        .byte $00,$7c,$7e,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7c,$00
        align 256
Contact2:
        .byte $04,$0c,$1e,$1e,$1f,$3e,$3e,$3f,$7e,$7e,$7f,$3e,$1c,$00,$00
        .byte $00,$06,$0e,$1f,$3f,$3e,$3f,$7f,$7f,$7e,$3f,$1f,$0e,$00,$00
        .byte $00,$0c,$1e,$3e,$3f,$3f,$7e,$7f,$3f,$7e,$7e,$3e,$3c,$18,$00
        .byte $00,$18,$3c,$3e,$3e,$7f,$7f,$7e,$3f,$7f,$7e,$7c,$38,$00,$00
        .byte $1e,$3e,$3f,$3f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3e,$00
        align 256
Contact3:
        .byte $00,$06,$0e,$1f,$3f,$3e,$3f,$7f,$7f,$7e,$3f,$1f,$0e,$00,$00
        .byte $00,$00,$07,$0f,$1f,$3e,$7f,$7f,$7f,$3e,$1f,$0f,$07,$00,$00
        .byte $00,$00,$0e,$1f,$3f,$7f,$7e,$3f,$7f,$7f,$3e,$3e,$1e,$0c,$00
        .byte $00,$00,$1c,$3e,$7f,$7f,$7f,$3e,$7f,$7f,$7f,$3e,$1c,$00,$00
        .byte $00,$1f,$3f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3f,$1f,$00
        align 256
Contact4:
        .byte $1e,$3e,$3f,$3f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3e,$00
        .byte $00,$1f,$3f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3f,$1f,$00
        .byte $00,$3e,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7e,$3e,$3c
        .byte $00,$7c,$7e,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7c,$00
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f
Rules:  lda Phase
        cmp #12
        bne RegularRules
        bit Joy0
        bmi RegularRules
        lda Clock
        and #15
        cmp #13
        bcc RegularRules
        jsr GateDamage
RegularRules:
        lda EnvCount
        bne EnvPresent
        lda Flags
        and #$f7
        sta Flags
EnvPresent: lda TouchCount
        beq Endpoint
        lda Flags
        and #8
        bne Endpoint
        lda Flags
        ora #$18
        sta Flags
        lda #$82
        sta TouchCount
        lda #9
        sta Delay
        inc Hits
        lda Joy0
        and #$18
        beq Endpoint
        lda Joy1
        and #$18
        beq Endpoint
        lda Joy0
        sec
        sbc #8
        sta Joy0
        lda Joy1
        sec
        sbc #8
        sta Joy1
Endpoint: lda Phase
        cmp #16
        beq AtEnd
        jmp ReturnBank
AtEnd:  jsr Deliver
        lda Flags
        and #$18
        beq *+5
        jmp NoClaims
        lda Next0
        cmp Next1
        bne *+5
        jmp NoClaims
        lda Goods
        and #15
        tax
        lda GameSites,x
        sta From
        lda Goods
        lsr
        lsr
        lsr
        lsr
        tax
        lda GameSites,x
        sta To
        lda #0
        sta Obj
        lda Next0
        cmp From
        bne Claim0High
        lda #1
        bne Claim0
Claim0High: cmp To
        bne Try1
        lda #2
Claim0: tax
        lda Joy0
        jsr CanQueue
        bcs Try1
        sta Joy0
        stx Obj
Try1:   lda Next1
        cmp From
        bne Claim1High
        lda #1
        bne Claim1
Claim1High: cmp To
        bne Refill
        lda #2
Claim1: tax
        lda Joy1
        jsr CanQueue
        bcs Refill
        sta Joy1
        txa
        ora Obj
        sta Obj
Refill: lda Obj
        beq NoClaims
        lda #$81
        sta TouchCount
        lda Obj
        and #1
        beq HighRefill
        lda SpawnA
        and #15
        sta XVal
        lda Goods
        and #$f0
        ora XVal
        sta Goods
HighRefill: lda Obj
        and #2
        beq NoClaims
        lda SpawnA
        ldx Obj
        cpx #3
        bne OneHigh
        lda SpawnB
OneHigh: asl
        asl
        asl
        asl
        sta XVal
        lda Goods
        and #15
        ora XVal
        sta Goods
NoClaims: lda Joy0
        ora Joy1
        and #$60
        bne *+5
        jmp ClockTick
; Determine both prospective safe attachments against both current endpoint bodies.
        lda #$ff
        sta From
        sta To
        lda Joy0
        and #$60
        beq NoProposal0
        lda Joy0
        and #$18
        beq Tail00
        lda Hist0+1
        jmp Proposal0
Tail00: lda Hist0
Proposal0: sta From
NoProposal0:
        lda Joy1
        and #$60
        beq NoProposal1
        lda Joy1
        and #$18
        beq Tail01
        lda Hist1+1
        jmp Proposal1
Tail01: lda Hist1
Proposal1: sta To
NoProposal1:
        lda From
        cmp #$ff
        beq AttachSkip0
        cmp To
        beq AttachSkip0
        cmp Next0
        beq AttachSkip0
        cmp Next1
        beq AttachSkip0
        lda Joy0
        and #$18
        beq BodyClear00
        lda From
        cmp Hist0
        beq AttachSkip0
        lda Joy0
        and #$18
        cmp #16
        bne BodyClear00
        lda From
        cmp Hist0+1
        beq AttachSkip0
BodyClear00:
        lda Joy1
        and #$18
        beq BodyClear01
        lda From
        cmp Hist1
        beq AttachSkip0
        lda Joy1
        and #$18
        cmp #16
        bne BodyClear01
        lda From
        cmp Hist1+1
        beq AttachSkip0
BodyClear01:
        lda #1
        bne AttachSet0
AttachSkip0: lda #0
AttachSet0: sta Stop
        lda To
        cmp #$ff
        beq AttachSkip1
        cmp From
        beq AttachSkip1
        cmp Next0
        beq AttachSkip1
        cmp Next1
        beq AttachSkip1
        lda Joy0
        and #$18
        beq BodyClear10
        lda To
        cmp Hist0
        beq AttachSkip1
        lda Joy0
        and #$18
        cmp #16
        bne BodyClear10
        lda To
        cmp Hist0+1
        beq AttachSkip1
BodyClear10:
        lda Joy1
        and #$18
        beq BodyClear11
        lda To
        cmp Hist1
        beq AttachSkip1
        lda Joy1
        and #$18
        cmp #16
        bne BodyClear11
        lda To
        cmp Hist1+1
        beq AttachSkip1
BodyClear11:
        lda #1
        bne AttachSet1
AttachSkip1: lda #0
AttachSet1: sta StartY
        lda Stop
        beq NoAttach0
        lda Joy0
        sec
        sbc #24
        sta Joy0
        lda TouchCount
        ora #$80
        sta TouchCount
NoAttach0:
        lda StartY
        beq NoAttach1
        lda Joy1
        sec
        sbc #24
        sta Joy1
        lda TouchCount
        ora #$80
        sta TouchCount
NoAttach1:
ClockTick: inc Clock
        bne CheckLimit
        lda Flags
        ora #$80
        sta Flags
CheckLimit: lda Score
        and #15
        cmp #10
        bcs EndMatch
        lda Score
        and #$f0
        cmp #$a0
        bcs EndMatch
        ldx Hits
        lda Clock
        sec
        sbc Limit,x
        lda Flags
        and #$80
        sbc HiLimit,x
        bcs EndMatch
EdgeDone: lda Flags
        and #$ef
        sta Flags
        jmp ReturnBank
EndMatch: lda Flags
        ora #$20
        sta Flags
        jmp ReturnBank
Deliver: lda Next0
        jsr IsStation
        bne Second
        lda Joy0
        and #$18
        beq Second
        lsr
        lsr
        lsr
        clc
        adc Score
        sta Score
        lda Joy0
        and #$e7
        sta Joy0
        lda #$83
        sta TouchCount
Second: lda Next1
        jsr IsStation
        bne Delivered
        lda Joy1
        and #$18
        beq Delivered
        asl
        clc
        adc Score
        sta Score
        lda Joy1
        and #$e7
        sta Joy1
        lda #$83
        sta TouchCount
Delivered: rts
IsStation: cmp #$35
        beq Station
        cmp #$55
Station: rts
GateDamage: ldx #1
GateLoop: lda Next0
        cpx #0
        beq CheckGate
        lda Next1
CheckGate: cmp #$42
        beq GateHit
        cmp #$48
        bne GateNext
GateHit: lda Flags
        ora #$10
        sta Flags
        lda Joy0,x
        and #$18
        beq Debit
        lda Joy0,x
        sec
        sbc #8
        sta Joy0,x
        jmp GateNext
Debit:  lda Score
        and MaskScore,x
        beq GateNext
        lda Score
        sec
        sbc Unit,x
        sta Score
GateNext: dex
        bpl GateLoop
        rts
MaskScore: .byte 15,240
Unit: .byte 1,16
CanQueue: sta InsertVal
        and #$18
        lsr
        lsr
        lsr
        sta XVal
        lda InsertVal
        and #$60
        lsr
        lsr
        lsr
        lsr
        lsr
        clc
        adc XVal
        cmp #2
        lda InsertVal
        bcs QueueDone
        clc
        adc #32
QueueDone: rts
GameSites:
        .byte $00,$04,$06,$09,$31,$33,$36,$3a,$50,$54,$57,$59,$81,$84,$86,$8a
GridContact:
        lda Hist0+0
        cmp Hist1
        beq GridHit
        ldy YCoords+2
        cpy #193
        bcs GridNext0
        cmp Hist1+1
        beq GridHit
        ldy YCoords+3
        cpy #193
        bcs GridNext0
        cmp Hist1+2
        beq GridHit
GridNext0:
        ldy YCoords+0
        cpy #193
        bcs GridNext1
        lda Hist0+1
        cmp Hist1
        beq GridHit
        ldy YCoords+2
        cpy #193
        bcs GridNext1
        cmp Hist1+1
        beq GridHit
        ldy YCoords+3
        cpy #193
        bcs GridNext1
        cmp Hist1+2
        beq GridHit
GridNext1:
        ldy YCoords+1
        cpy #193
        bcs GridNext2
        lda Hist0+2
        cmp Hist1
        beq GridHit
        ldy YCoords+2
        cpy #193
        bcs GridNext2
        cmp Hist1+1
        beq GridHit
        ldy YCoords+3
        cpy #193
        bcs GridNext2
        cmp Hist1+2
        beq GridHit
GridNext2:
        jmp ReturnBank
GridHit: lda #1
        sta TouchCount
        sta EnvCount
        jmp ReturnBank
Limit:
        .byte $2c,$2c,$2b,$2b,$2a,$2a,$29,$29,$28,$28,$27,$27,$26,$26,$25,$25
        .byte $24,$23,$23,$22,$22,$21,$21,$20,$20,$1f,$1f,$1e,$1e,$1d,$1d,$1c
        .byte $1c,$1b,$1a,$1a,$19,$19,$18,$18,$17,$17,$16,$16,$15,$15,$14,$14
        .byte $13,$13,$12,$11,$11,$10,$10,$0f,$0f,$0e,$0e,$0d,$0d,$0c,$0c,$0b
        .byte $0b,$0a,$0a,$09,$08,$08,$07,$07,$06,$06,$05,$05,$04,$04,$03,$03
        .byte $02,$02,$01,$01,$00,$ff,$ff,$fe,$fe,$fd,$fd,$fc,$fc,$fb,$fb,$fa
        .byte $fa,$f9,$f9,$f8,$f8,$f7,$f6,$f6,$f5,$f5,$f4,$f4,$f3,$f3,$f2,$f2
        .byte $f1,$f1,$f0,$f0,$ef,$ef,$ee,$ed,$ed,$ec,$ec,$eb,$eb,$ea,$ea,$e9
        .byte $e9,$e8,$e8,$e7,$e7,$e6,$e6,$e5,$e4,$e4,$e3,$e3,$e2,$e2,$e1,$e1
        .byte $e0,$e0,$df,$df,$de,$de,$dd,$dd,$dc,$db,$db,$da,$da,$d9,$d9,$d8
        .byte $d8,$d7,$d7,$d6,$d6,$d5,$d5,$d4,$d4,$d3,$d2,$d2,$d1,$d1,$d0,$d0
        .byte $cf,$cf,$ce,$ce,$cd,$cd,$cc,$cc,$cb,$cb,$ca,$c9,$c9,$c8,$c8,$c7
        .byte $c7,$c6,$c6,$c5,$c5,$c4,$c4,$c3,$c3,$c2,$c2,$c1,$c0,$c0,$bf,$bf
        .byte $be,$be,$bd,$bd,$bc,$bc,$bb,$bb,$ba,$ba,$b9,$b9,$b8,$b7,$b7,$b6
        .byte $b6,$b5,$b5,$b4,$b4,$b3,$b3,$b2,$b2,$b1,$b1,$b0,$b0,$af,$ae,$ae
        .byte $ad,$ad,$ac,$ac,$ab,$ab,$aa,$aa,$a9,$a9,$a8,$a8,$a7,$a7,$a6,$a5
HiLimit:
        .byte $80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80
        .byte $80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80
        .byte $80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80
        .byte $80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80
        .byte $80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80,$80
        .byte $80,$80,$80,$80,$80,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
Bank2End:
        org $ffd0
ResetStub: lda $fff6
        jmp $f000
InitMotion: lda $fff7
        jmp $f000
Motion: lda $fff7
        jmp $f003
ReturnBank: lda $fff6
        rts
ContactWork: lda $fff8
        jmp $f000
RouteWork: lda $fff9
        jmp $f000
        org $fffa
        .word ResetStub,ResetStub,ResetStub
