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
AIChoice=$dd
SpawnCount=$de
PtrA=$eb
PtrB=$ed
Flags=$cc
SpawnA=$cd
SpawnB=$ce
Clock=$cf
Score=$dd
Goods=$de
TouchCount=$db
EnvCount=$dc
        org $f000
RouteImpl: lda Phase
        cmp #16
        beq ChooseAI
        jmp PreSpawn
ChooseAI: lda Flags
        and #$40
        beq SoloAI
        jmp ReturnBank
SoloAI: ldx Hist1
        ldy HeadDir1
        jsr RowForDir
        tax
        lda Successor1,x
        cmp #$ff
        beq ForcedAI
        sta Stop
        lda Successor0,x
        sta Obj
        jsr CostRow
        sta XVal
        lda Stop
        jsr CostRow
        cmp XVal
        bcs PickFirst
        lda Stop
        jmp PickRow
PickFirst: lda Obj
PickRow: tax
        lda RowDirection,x
        sta Obj
        lda Joy1
        and #$f8
        ora Obj
        sta Joy1
ForcedAI: jmp ReturnBank
CostRow: lda Clock
        and #15
        cmp #12
        bcc Goal
        cmp #15
        beq Goal
        bit Joy0
        bmi Goal
        lda GateCost,x
        bne CostDone
Goal:   lda Joy1
        and #$18
        beq Seek
        lda StationCost,x
        rts
Seek:   jsr PointerA
        lda Goods
        and #15
        tay
        lda (PtrA),y
        sta InsertVal
        lda Goods
        lsr
        lsr
        lsr
        lsr
        tay
        lda (PtrA),y
        cmp InsertVal
        bcc CostDone
        lda InsertVal
CostDone: rts
PreSpawn: lda Phase
        bne SpawnContinue
        ldx Seed
        lda Jump,x
        sta Seed
        lda #$ff
        sta SpawnA
        sta SpawnB
SpawnContinue: lda Seed
        eor Phase
        and #15
        sta Obj
        lda Goods
        and #15
        cmp Obj
        bne *+5
        jmp RejectSite
        lda Goods
        lsr
        lsr
        lsr
        lsr
        cmp Obj
        bne *+5
        jmp RejectSite
        ldy Obj
        lda Sites,y
        cmp Next0
        bne *+5
        jmp RejectSite
        cmp Next1
        bne *+5
        jmp RejectSite
        cmp Hist0
        bne *+5
        jmp RejectSite
        cmp Hist0+1
        bne *+5
        jmp RejectSite
        cmp Hist1
        bne *+5
        jmp RejectSite
        cmp Hist1+1
        bne *+5
        jmp RejectSite
        ldx Hist0
        ldy HeadDir0
        jsr RowForDir
        jsr PointerA
        ldy Obj
        lda (PtrA),y
        cmp #2
        bcs *+5
        jmp RejectSite
        sta InsertVal
        ldx Hist1
        ldy HeadDir1
        jsr RowForDir
        jsr PointerA
        ldy Obj
        lda (PtrA),y
        cmp #2
        bcs *+5
        jmp RejectSite
        sta XVal
        lda #$20
        sta Stop
        lda InsertVal
        cmp #13
        bcc FairRange
        lda XVal
        cmp #13
        bcs RankSite
FairRange: lda InsertVal
        sec
        sbc XVal
        cmp #7
        bcc Fair
        cmp #250
        bcc RankSite
Fair:   lda #$10
        sta Stop
        ldy Obj
        lda SpaceLo,y
        sta PtrA
        lda SpaceHi,y
        sta PtrA+1
        lda Goods
        and #15
        tay
        jsr SpaceTest
        beq RankSite
        lda Goods
        lsr
        lsr
        lsr
        lsr
        tay
        jsr SpaceTest
        beq RankSite
        lda #0
        sta Stop
RankSite: lda SpawnA
        and #$f0
        cmp Stop
        bcc TrySecond
        beq TrySecond
        lda SpawnA
        sta SpawnB
        lda Stop
        ora Obj
        sta SpawnA
        jmp ReturnBank
TrySecond: lda SpawnB
        and #$f0
        cmp Stop
        bcs *+5
        jmp RejectSite
        bne *+5
        jmp RejectSite
        lda Stop
        ora Obj
        sta SpawnB
RejectSite: jmp ReturnBank
SpaceTest: lda SiteBit,y
        cpy #8
        bcs SpaceHiTest
        and PtrA
        rts
SpaceHiTest: and PtrA+1
        rts
RowForDir: cpy #0
        bne RS
        lda RouteE,x
        rts
RS:     cpy #1
        bne RW
        lda RouteS,x
        rts
RW:     cpy #2
        bne RN
        lda RouteW,x
        rts
RN:     lda RouteN,x
        rts
PointerA: pha
        asl
        asl
        asl
        asl
        sta PtrA
        pla
        lsr
        lsr
        lsr
        lsr
        clc
        adc #>Distance
        sta PtrA+1
        rts
PointerB: pha
        asl
        asl
        asl
        asl
        sta PtrB
        pla
        lsr
        lsr
        lsr
        lsr
        clc
        adc #>Distance
        sta PtrB+1
        rts
Sites:
        .byte $00,$04,$06,$09,$31,$33,$36,$3a,$50,$54,$57,$59,$81,$84,$86,$8a
SiteBit:
        .byte $01,$02,$04,$08,$10,$20,$40,$80,$01,$02,$04,$08,$10,$20,$40,$80
SpaceLo:
        .byte $fe,$f9,$b1,$f3,$cf,$8f,$9b,$7f,$ef,$df,$bf,$7f,$ff,$ff,$ff,$ff
SpaceHi:
        .byte $ff,$ff,$ff,$ff,$fe,$fd,$fb,$f7,$fe,$d9,$f1,$f3,$cf,$8d,$9f,$7f
Successor0:
        .byte $16,$02,$04,$00,$06,$03,$08,$05,$0a,$07,$0c,$09,$0e,$0b,$10,$0d
        .byte $12,$0f,$14,$11,$18,$13,$1a,$01,$1c,$15,$1e,$17,$35,$19,$21,$38
        .byte $21,$23,$1f,$26,$3a,$26,$28,$24,$2a,$27,$2c,$29,$2e,$2b,$30,$2d
        .byte $33,$3c,$33,$36,$31,$3e,$3e,$34,$40,$20,$45,$25,$52,$32,$57,$37
        .byte $43,$5a,$43,$46,$41,$48,$48,$44,$4a,$47,$4c,$49,$4e,$4b,$50,$4d
        .byte $53,$4f,$55,$55,$51,$58,$54,$5c,$5c,$56,$5e,$42,$60,$59,$62,$5b
        .byte $76,$5d,$64,$5f,$66,$63,$68,$65,$6a,$67,$6c,$69,$6e,$6b,$70,$6d
        .byte $72,$6f,$74,$71,$77,$73,$75,$61
Successor1:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$38,$1b
        .byte $1b,$ff,$ff,$3a,$22,$22,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $3c,$2f,$2f,$ff,$ff,$34,$1d,$1d,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $5a,$39,$39,$ff,$ff,$44,$3b,$3b,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$51,$3d,$3d,$ff,$ff,$56,$3f,$3f,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
RowDirection:
        .byte $02,$03,$00,$02,$00,$02,$00,$02,$00,$02,$00,$02,$00,$02,$00,$02
        .byte $00,$02,$00,$02,$00,$03,$01,$03,$01,$03,$01,$03,$01,$03,$01,$02
        .byte $03,$00,$02,$00,$02,$03,$00,$02,$00,$02,$00,$02,$00,$02,$00,$02
        .byte $00,$02,$03,$00,$02,$01,$00,$03,$01,$03,$01,$03,$01,$03,$01,$03
        .byte $01,$02,$03,$00,$02,$01,$00,$02,$00,$02,$00,$02,$00,$02,$00,$02
        .byte $00,$02,$01,$00,$02,$00,$02,$01,$00,$03,$01,$03,$01,$03,$01,$03
        .byte $01,$03,$01,$02,$00,$02,$00,$02,$00,$02,$00,$02,$00,$02,$00,$02
        .byte $00,$02,$00,$02,$00,$02,$01,$00
RouteE:
        .byte $02,$04,$06,$08,$0a,$0c,$0e,$10,$12,$14,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $21,$23,$26,$28,$2a,$2c,$2e,$30,$33,$36,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $43,$46,$48,$4a,$4c,$4e,$50,$53,$55,$58,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $64,$66,$68,$6a,$6c,$6e,$70,$72,$74,$77,$ff
RouteS:
        .byte $16,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$18,$ff,$ff,$ff,$ff,$ff
        .byte $1a,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$1c,$ff,$ff,$ff,$ff,$ff
        .byte $1e,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$35,$ff,$ff,$ff,$ff,$ff
        .byte $38,$ff,$3a,$ff,$ff,$ff,$ff,$ff,$3c,$ff,$3e,$ff,$ff,$ff,$ff,$ff
        .byte $40,$ff,$45,$ff,$ff,$ff,$ff,$ff,$52,$ff,$57,$ff,$ff,$ff,$ff,$ff
        .byte $5a,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$5c,$ff,$ff,$ff,$ff,$ff
        .byte $5e,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$60,$ff,$ff,$ff,$ff,$ff
        .byte $62,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$76,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
RouteW:
        .byte $ff,$00,$03,$05,$07,$09,$0b,$0d,$0f,$11,$13,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$1f,$22,$24,$27,$29,$2b,$2d,$2f,$31,$34,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$41,$44,$47,$49,$4b,$4d,$4f,$51,$54,$56,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$63,$65,$67,$69,$6b,$6d,$6f,$71,$73,$75
RouteN:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $01,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$15,$ff,$ff,$ff,$ff,$ff
        .byte $17,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$19,$ff,$ff,$ff,$ff,$ff
        .byte $1b,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$1d,$ff,$ff,$ff,$ff,$ff
        .byte $20,$ff,$25,$ff,$ff,$ff,$ff,$ff,$32,$ff,$37,$ff,$ff,$ff,$ff,$ff
        .byte $39,$ff,$3b,$ff,$ff,$ff,$ff,$ff,$3d,$ff,$3f,$ff,$ff,$ff,$ff,$ff
        .byte $42,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$59,$ff,$ff,$ff,$ff,$ff
        .byte $5b,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$5d,$ff,$ff,$ff,$ff,$ff
        .byte $5f,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$61
        align 256
Distance:
        .byte $00,$12,$14,$11,$04,$06,$09,$0d,$05,$09,$0c,$0e,$09,$0c,$0e,$12
        .byte $00,$04,$06,$09,$16,$14,$11,$0d,$19,$15,$12,$10,$1b,$18,$16,$12
        .byte $19,$03,$05,$08,$15,$13,$10,$0c,$18,$14,$11,$0f,$1a,$17,$15,$11
        .byte $01,$13,$15,$12,$05,$07,$0a,$0e,$06,$0a,$0d,$0f,$0a,$0d,$0f,$13
        .byte $18,$02,$04,$07,$14,$12,$0f,$0b,$17,$13,$10,$0e,$19,$16,$14,$10
        .byte $02,$14,$16,$13,$06,$08,$0b,$0f,$07,$0b,$0e,$10,$0b,$0e,$10,$14
        .byte $17,$01,$03,$06,$13,$11,$0e,$0a,$16,$12,$0f,$0d,$18,$15,$13,$0f
        .byte $03,$15,$17,$14,$07,$09,$0c,$10,$08,$0c,$0f,$11,$0c,$0f,$11,$15
        .byte $16,$00,$02,$05,$12,$10,$0d,$09,$15,$11,$0e,$0c,$17,$14,$12,$0e
        .byte $04,$00,$18,$15,$08,$0a,$0d,$11,$09,$0d,$10,$12,$0d,$10,$12,$16
        .byte $15,$19,$01,$04,$11,$0f,$0c,$08,$14,$10,$0d,$0b,$16,$13,$11,$0d
        .byte $05,$01,$19,$16,$09,$0b,$0e,$12,$0a,$0e,$11,$13,$0e,$11,$13,$17
        .byte $14,$18,$00,$03,$10,$0e,$0b,$07,$13,$0f,$0c,$0a,$15,$12,$10,$0c
        .byte $06,$02,$00,$17,$0a,$0c,$0f,$13,$0b,$0f,$12,$14,$0f,$12,$14,$18
        .byte $13,$17,$15,$02,$0f,$0d,$0a,$06,$12,$0e,$0b,$09,$14,$11,$0f,$0b
        .byte $07,$03,$01,$18,$0b,$0d,$10,$14,$0c,$10,$13,$15,$10,$13,$15,$19
        .byte $12,$16,$14,$01,$0e,$0c,$09,$05,$11,$0d,$0a,$08,$13,$10,$0e,$0a
        .byte $08,$04,$02,$19,$0c,$0e,$11,$15,$0d,$11,$14,$16,$11,$14,$16,$1a
        .byte $11,$15,$13,$00,$0d,$0b,$08,$04,$10,$0c,$09,$07,$12,$0f,$0d,$09
        .byte $09,$05,$03,$00,$0d,$0f,$12,$16,$0e,$12,$15,$17,$12,$15,$17,$1b
        .byte $10,$14,$12,$0f,$0c,$0a,$07,$03,$0f,$0b,$08,$06,$11,$0e,$0c,$08
        .byte $0a,$06,$04,$01,$0e,$10,$13,$17,$0f,$13,$16,$18,$13,$16,$18,$1c
        .byte $0d,$11,$13,$10,$03,$05,$08,$0c,$04,$08,$0b,$0d,$08,$0b,$0d,$11
        .byte $01,$05,$07,$0a,$17,$15,$12,$0e,$1a,$16,$13,$11,$1c,$19,$17,$13
        .byte $0f,$13,$11,$0e,$0b,$09,$06,$02,$0e,$0a,$07,$05,$10,$0d,$0b,$07
        .byte $0b,$07,$05,$02,$0f,$11,$14,$18,$10,$14,$17,$19,$14,$17,$19,$1d
        .byte $0c,$10,$12,$0f,$02,$04,$07,$0b,$03,$07,$0a,$0c,$07,$0a,$0c,$10
        .byte $02,$06,$08,$0b,$18,$16,$13,$0f,$1b,$17,$14,$12,$1d,$1a,$18,$14
        .byte $0e,$12,$10,$0d,$0a,$08,$05,$01,$0d,$09,$06,$04,$0f,$0c,$0a,$06
        .byte $0c,$08,$06,$03,$10,$12,$15,$19,$11,$15,$18,$1a,$15,$18,$1a,$1e
        .byte $0b,$0f,$11,$0e,$01,$03,$06,$0a,$02,$06,$09,$0b,$06,$09,$0b,$0f
        .byte $03,$07,$09,$0c,$07,$07,$0a,$0e,$02,$06,$09,$0b,$06,$09,$0b,$0f
        .byte $03,$07,$09,$0c,$01,$03,$06,$0a,$06,$06,$09,$0b,$0a,$0d,$0f,$0f
        .byte $0a,$0e,$10,$0d,$00,$02,$05,$09,$05,$05,$08,$0a,$09,$0c,$0e,$0e
        .byte $04,$08,$0a,$0d,$00,$08,$0b,$0f,$03,$07,$0a,$0c,$07,$0a,$0c,$10
        .byte $09,$0d,$0f,$0c,$07,$01,$04,$08,$04,$04,$07,$09,$08,$0b,$0d,$0d
        .byte $05,$09,$0b,$0e,$01,$09,$0c,$0c,$04,$04,$07,$09,$08,$0b,$0d,$0d
        .byte $05,$09,$0b,$0c,$01,$01,$04,$08,$04,$08,$09,$09,$08,$0b,$0d,$0d
        .byte $14,$10,$0e,$0b,$10,$00,$03,$07,$0f,$0b,$08,$08,$13,$12,$10,$0c
        .byte $06,$0a,$0c,$0f,$02,$00,$0d,$0d,$05,$05,$08,$0a,$09,$0c,$0e,$0e
        .byte $13,$0f,$0d,$0a,$0f,$0f,$02,$06,$0e,$0a,$07,$07,$12,$11,$0f,$0b
        .byte $07,$0b,$0d,$10,$03,$01,$0e,$0e,$06,$06,$09,$0b,$0a,$0d,$0f,$0f
        .byte $12,$0e,$0c,$09,$0e,$0e,$01,$05,$0d,$09,$06,$06,$11,$10,$0e,$0a
        .byte $08,$0c,$0e,$11,$04,$02,$0f,$0f,$07,$07,$0a,$0c,$0b,$0e,$10,$10
        .byte $11,$0d,$0b,$08,$0d,$0d,$00,$04,$0c,$08,$05,$05,$10,$0f,$0d,$09
        .byte $09,$0d,$0f,$12,$05,$03,$00,$10,$08,$08,$0b,$0d,$0c,$0f,$11,$11
        .byte $10,$0c,$0a,$07,$0c,$0c,$0b,$03,$0b,$07,$04,$04,$0f,$0e,$0c,$08
        .byte $0a,$0e,$10,$13,$06,$04,$01,$11,$09,$09,$0c,$0e,$0d,$10,$12,$12
        .byte $0f,$0b,$09,$06,$0b,$0b,$0a,$02,$0a,$06,$03,$03,$0e,$0d,$0b,$07
        .byte $0b,$0f,$0d,$0a,$07,$05,$02,$06,$0a,$06,$03,$03,$0e,$0d,$0b,$07
        .byte $0b,$0b,$09,$06,$07,$05,$02,$02,$0a,$0a,$07,$05,$0e,$0d,$0b,$07
        .byte $0e,$0a,$08,$05,$0e,$0c,$09,$01,$0d,$09,$06,$04,$0f,$0c,$0a,$06
        .byte $0c,$10,$0e,$0b,$08,$06,$03,$07,$0b,$07,$04,$04,$0f,$0e,$0c,$08
        .byte $0d,$11,$0f,$0c,$09,$07,$04,$00,$0c,$08,$05,$03,$0e,$0b,$09,$05
        .byte $0d,$09,$07,$04,$0d,$0b,$08,$00,$0c,$08,$05,$03,$0e,$0b,$09,$05
        .byte $0d,$09,$07,$04,$09,$07,$04,$00,$0c,$08,$05,$05,$10,$0f,$0d,$09
        .byte $0a,$0e,$10,$11,$06,$06,$09,$0d,$01,$05,$08,$0a,$05,$08,$0a,$0e
        .byte $04,$08,$0a,$0d,$02,$04,$07,$0b,$07,$07,$0a,$0c,$0b,$0e,$10,$10
        .byte $08,$0c,$0e,$0f,$06,$08,$0b,$0b,$03,$03,$06,$08,$07,$0a,$0c,$0c
        .byte $06,$0a,$0c,$0d,$02,$02,$05,$09,$05,$09,$0a,$0a,$09,$0c,$0e,$0e
        .byte $0e,$0e,$0c,$09,$0a,$0a,$09,$05,$09,$05,$02,$02,$0d,$0c,$0a,$06
        .byte $0c,$0c,$0a,$07,$08,$06,$03,$03,$0b,$0b,$08,$06,$0f,$0e,$0c,$08
        .byte $10,$10,$0e,$0b,$0c,$0a,$07,$07,$0b,$07,$04,$02,$0d,$0a,$08,$04
        .byte $0e,$0a,$08,$05,$0a,$08,$05,$01,$0d,$09,$06,$06,$11,$10,$0e,$0a
        .byte $09,$0d,$0f,$10,$05,$05,$08,$0c,$00,$04,$07,$09,$04,$07,$09,$0d
        .byte $05,$09,$0b,$0e,$03,$05,$08,$0c,$00,$08,$0b,$0d,$04,$07,$09,$0d
        .byte $05,$09,$0b,$0e,$03,$05,$08,$0c,$00,$04,$07,$09,$0c,$0f,$11,$0d
        .byte $08,$0c,$0e,$0f,$04,$04,$07,$0b,$07,$03,$06,$08,$0b,$0e,$10,$0c
        .byte $06,$0a,$0c,$0f,$04,$06,$09,$0d,$01,$09,$0c,$0e,$05,$08,$0a,$0e
        .byte $07,$0b,$0d,$0e,$05,$07,$0a,$0a,$02,$02,$05,$07,$06,$09,$0b,$0b
        .byte $07,$0b,$0d,$0e,$03,$03,$06,$0a,$06,$02,$05,$07,$0a,$0d,$0f,$0b
        .byte $07,$0b,$0d,$0e,$03,$03,$06,$0a,$02,$0a,$0b,$0b,$06,$09,$0b,$0f
        .byte $12,$12,$10,$0d,$0e,$0c,$09,$09,$11,$01,$04,$06,$13,$10,$0e,$0a
        .byte $08,$0c,$0e,$0f,$04,$04,$07,$0b,$03,$0b,$0c,$0c,$07,$0a,$0c,$10
        .byte $11,$11,$0f,$0c,$0d,$0b,$08,$08,$10,$00,$03,$05,$12,$0f,$0d,$09
        .byte $09,$0d,$0f,$10,$05,$05,$08,$0c,$04,$00,$0d,$0d,$08,$0b,$0d,$11
        .byte $10,$10,$0e,$0b,$0c,$0a,$07,$07,$0f,$0f,$02,$04,$11,$0e,$0c,$08
        .byte $0a,$0e,$10,$11,$06,$06,$09,$0d,$05,$01,$0e,$0e,$09,$0c,$0e,$12
        .byte $0f,$0f,$0d,$0a,$0b,$09,$06,$06,$0e,$0e,$01,$03,$10,$0d,$0b,$07
        .byte $0b,$0f,$11,$12,$07,$07,$0a,$0e,$06,$02,$0f,$0f,$0a,$0d,$0f,$13
        .byte $0e,$0e,$0c,$09,$0a,$08,$05,$05,$0d,$0d,$00,$02,$0f,$0c,$0a,$06
        .byte $0c,$10,$12,$13,$08,$08,$0b,$0f,$07,$03,$00,$10,$0b,$0e,$10,$14
        .byte $0d,$0d,$0b,$08,$09,$09,$08,$04,$08,$04,$01,$01,$0c,$0b,$09,$05
        .byte $0d,$0d,$0b,$08,$09,$07,$04,$04,$0c,$0c,$09,$01,$0e,$0b,$09,$05
        .byte $0d,$0d,$0b,$08,$09,$07,$04,$04,$08,$04,$01,$07,$0c,$0f,$0d,$09
        .byte $10,$0c,$0a,$07,$0c,$0a,$07,$03,$0f,$0b,$08,$00,$0d,$0a,$08,$04
        .byte $0e,$0e,$0c,$09,$0a,$08,$05,$05,$09,$05,$02,$00,$0d,$10,$0e,$0a
        .byte $0f,$0f,$0d,$0a,$0b,$09,$06,$06,$0a,$06,$03,$01,$0c,$09,$07,$03
        .byte $0f,$0b,$09,$06,$0b,$09,$06,$02,$0e,$0a,$07,$07,$0c,$09,$07,$03
        .byte $0f,$0b,$09,$06,$0b,$09,$06,$02,$0a,$06,$03,$01,$0e,$11,$0f,$0b
        .byte $1e,$1a,$18,$15,$1a,$18,$15,$11,$19,$15,$12,$10,$03,$06,$08,$0c
        .byte $06,$0a,$0c,$0f,$04,$06,$09,$0d,$01,$05,$08,$0a,$0d,$10,$12,$0e
        .byte $14,$18,$1a,$1d,$12,$14,$17,$1b,$0f,$13,$16,$18,$0b,$08,$06,$02
        .byte $10,$0c,$0a,$07,$0c,$0a,$07,$03,$0b,$07,$04,$02,$0f,$12,$10,$0c
        .byte $1d,$19,$17,$14,$19,$17,$14,$10,$18,$14,$11,$0f,$02,$05,$07,$0b
        .byte $07,$0b,$0d,$10,$05,$07,$0a,$0e,$02,$06,$09,$0b,$0e,$11,$13,$0f
        .byte $13,$17,$19,$1c,$11,$13,$16,$1a,$0e,$12,$15,$17,$0a,$07,$05,$01
        .byte $11,$0d,$0b,$08,$0d,$0b,$08,$04,$0c,$08,$05,$03,$10,$13,$11,$0d
        .byte $1c,$18,$16,$13,$18,$16,$13,$0f,$17,$13,$10,$0e,$01,$04,$06,$0a
        .byte $08,$0c,$0e,$11,$06,$08,$0b,$0f,$03,$07,$0a,$0c,$0f,$12,$14,$10
        .byte $1b,$17,$15,$12,$17,$15,$12,$0e,$16,$12,$0f,$0d,$00,$03,$05,$09
        .byte $09,$0d,$0f,$12,$07,$09,$0c,$10,$04,$08,$0b,$0d,$00,$13,$15,$11
        .byte $1a,$16,$14,$11,$16,$14,$11,$0d,$15,$11,$0e,$0c,$19,$02,$04,$08
        .byte $0a,$0e,$10,$13,$08,$0a,$0d,$11,$05,$09,$0c,$0e,$01,$14,$16,$12
        .byte $19,$15,$13,$10,$15,$13,$10,$0c,$14,$10,$0d,$0b,$18,$01,$03,$07
        .byte $0b,$0f,$11,$14,$09,$0b,$0e,$12,$06,$0a,$0d,$0f,$02,$15,$17,$13
        .byte $18,$14,$12,$0f,$14,$12,$0f,$0b,$13,$0f,$0c,$0a,$17,$00,$02,$06
        .byte $0c,$10,$12,$15,$0a,$0c,$0f,$13,$07,$0b,$0e,$10,$03,$00,$18,$14
        .byte $17,$13,$11,$0e,$13,$11,$0e,$0a,$12,$0e,$0b,$09,$16,$19,$01,$05
        .byte $0d,$11,$13,$16,$0b,$0d,$10,$14,$08,$0c,$0f,$11,$04,$01,$19,$15
        .byte $16,$12,$10,$0d,$12,$10,$0d,$09,$11,$0d,$0a,$08,$15,$18,$00,$04
        .byte $0e,$12,$14,$17,$0c,$0e,$11,$15,$09,$0d,$10,$12,$05,$02,$00,$16
        .byte $15,$11,$0f,$0c,$11,$0f,$0c,$08,$10,$0c,$09,$07,$14,$17,$15,$03
        .byte $0f,$13,$15,$18,$0d,$0f,$12,$16,$0a,$0e,$11,$13,$06,$03,$01,$17
        .byte $14,$10,$0e,$0b,$10,$0e,$0b,$07,$0f,$0b,$08,$06,$13,$16,$14,$02
        .byte $10,$14,$16,$19,$0e,$10,$13,$17,$0b,$0f,$12,$14,$07,$04,$02,$18
        .byte $13,$0f,$0d,$0a,$0f,$0d,$0a,$06,$0e,$0a,$07,$05,$12,$15,$13,$01
        .byte $11,$15,$17,$1a,$0f,$11,$14,$18,$0c,$10,$13,$15,$08,$05,$03,$19
        .byte $12,$16,$18,$1b,$10,$12,$15,$19,$0d,$11,$14,$16,$09,$06,$04,$00
        .byte $12,$0e,$0c,$09,$0e,$0c,$09,$05,$0d,$09,$06,$04,$11,$14,$12,$00
Jump:
        .byte $c8,$c8,$e1,$29,$b3,$7b,$52,$9a,$17,$df,$f6,$3e,$a4,$6c,$45,$8d
        .byte $2e,$e6,$cf,$07,$9d,$55,$7c,$b4,$39,$f1,$d8,$10,$8a,$42,$6b,$a3
        .byte $5c,$94,$bd,$75,$ef,$27,$0e,$c6,$4b,$83,$aa,$62,$f8,$30,$19,$d1
        .byte $72,$ba,$93,$5b,$c1,$09,$20,$e8,$65,$ad,$84,$4c,$d6,$1e,$37,$ff
        .byte $b8,$70,$59,$91,$0b,$c3,$ea,$22,$af,$67,$4e,$86,$1c,$d4,$fd,$35
        .byte $96,$5e,$77,$bf,$25,$ed,$c4,$0c,$81,$49,$60,$a8,$32,$fa,$d3,$1b
        .byte $e4,$2c,$05,$cd,$57,$9f,$b6,$7e,$f3,$3b,$12,$da,$40,$88,$a1,$69
        .byte $ca,$02,$2b,$e3,$79,$b1,$98,$50,$dd,$15,$3c,$f4,$6e,$a6,$8f,$47
        .byte $01,$c9,$e0,$28,$b2,$7a,$53,$9b,$16,$de,$f7,$3f,$a5,$6d,$44,$8c
        .byte $2f,$e7,$ce,$06,$9c,$54,$7d,$b5,$38,$f0,$d9,$11,$8b,$43,$6a,$a2
        .byte $5d,$95,$bc,$74,$ee,$26,$0f,$c7,$4a,$82,$ab,$63,$f9,$31,$18,$d0
        .byte $73,$bb,$92,$5a,$c0,$08,$21,$e9,$64,$ac,$85,$4d,$d7,$1f,$36,$fe
        .byte $b9,$71,$58,$90,$0a,$c2,$eb,$23,$ae,$66,$4f,$87,$1d,$d5,$fc,$34
        .byte $97,$5f,$76,$be,$24,$ec,$c5,$0d,$80,$48,$61,$a9,$33,$fb,$d2,$1a
        .byte $e5,$2d,$04,$cc,$56,$9e,$b7,$7f,$f2,$3a,$13,$db,$41,$89,$a0,$68
        .byte $cb,$03,$2a,$e2,$78,$b0,$99,$51,$dc,$14,$3d,$f5,$6f,$a7,$8e,$46
GateCost:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$7f,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$7f,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$7f,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$7f,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
StationCost:
        .byte $08,$12,$11,$09,$10,$0a,$0f,$0b,$0e,$0c,$0d,$0d,$0c,$0e,$0b,$0f
        .byte $0a,$10,$09,$11,$08,$12,$07,$13,$07,$13,$06,$14,$06,$14,$05,$07
        .byte $05,$04,$08,$03,$05,$03,$02,$06,$01,$07,$00,$00,$07,$01,$06,$02
        .byte $05,$03,$03,$08,$04,$05,$07,$05,$06,$06,$04,$04,$04,$04,$06,$06
        .byte $05,$07,$05,$04,$08,$03,$03,$05,$02,$06,$01,$07,$00,$00,$07,$01
        .byte $06,$02,$03,$05,$03,$08,$04,$05,$07,$05,$14,$06,$14,$06,$13,$07
        .byte $13,$07,$12,$08,$11,$09,$10,$0a,$0f,$0b,$0e,$0c,$0d,$0d,$0c,$0e
        .byte $0b,$0f,$0a,$10,$09,$11,$12,$08
Bank3End:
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
