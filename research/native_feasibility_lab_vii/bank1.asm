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
Flags=$cc
SpawnA=$cd
SpawnB=$ce
Clock=$cf
Score=$dd
Goods=$de
TouchCount=$db
EnvCount=$dc
        org $f000
        jmp Init
        jmp Update
Init:   ldx Seed
        lda JumpInit,x
        sta Seed
        tax
        lda Initial,x
        sta Goods
        lda #$35
        sta Hist0
        lda #$34
        sta Hist0+1
        lda #$33
        sta Hist0+2
        lda #$36
        sta Next0
        lda #$55
        sta Hist1
        lda #$56
        sta Hist1+1
        lda #$57
        sta Hist1+2
        lda #$54
        sta Next1
        lda #7
        sta Joy0
        sta Joy1
        jmp Coordinates
Update: bit Joy1
        bpl NotTitle
        jmp Coordinates
NotTitle: bit Delay
        bpl Moving
        jmp Coordinates
Moving: lda Flags
        and #$20
        beq Running
        jmp Coordinates
Running: lda Flags
        and #$40
        beq JoyOneDone
        lda $280
        and #$0f
        jsr ReadDir
        cpy #4
        bcs JoyOneDone
        tya
        sta From
        lda Joy1
        and #$f8
        ora From
        sta Joy1
JoyOneDone:
        lda $280
        lsr
        lsr
        lsr
        lsr
        jsr ReadDir
        cpy #4
        bcs JoyZeroDone
        tya
        sta From
        lda Joy0
        and #$f8
        ora From
        sta Joy0
JoyZeroDone:
        inc Phase
        lda Phase
        cmp #17
        bcc Coordinates
        lda #0
        sta Phase
        lda Hist0+1
        sta Hist0+2
        lda Hist0
        sta Hist0+1
        lda Next0
        sta Hist0
        tax
        lda Hist0+1
        sta From
        lda HeadDir0
        sta To
        lda Joy0
        and #7
        tay
        jsr Choose
        sta Next0
        bcc KeepJoy0
        lda Joy0
        ora #7
        sta Joy0
KeepJoy0:
        lda Hist1+1
        sta Hist1+2
        lda Hist1
        sta Hist1+1
        lda Next1
        sta Hist1
        tax
        lda Hist1+1
        sta From
        lda HeadDir1
        sta To
        lda Joy1
        and #7
        tay
        jsr Choose
        sta Next1
        bcc KeepJoy1
        lda Joy1
        ora #7
        sta Joy1
KeepJoy1:
Coordinates:
        lda Phase
        bne Ready
        jsr GateGuard
Ready:
        ldx Hist0
        lda Next0
        jsr Compute
        stx HeadX0
        lsr
        sta HeadY0
        sty HeadDir0
        ldx Hist1
        lda Next1
        jsr Compute
        stx HeadX1
        lsr
        sta HeadY1
        sty HeadDir1
        lda Joy0
        and #$18
        cmp #8
        bcc Absent0
        ldx Hist0+1
        lda Hist0
        jsr Compute
        clc
        adc #1
        sta YCoords+0
        txa
        clc
        adc #1
        cpy #0
        bne Quant0
        clc
        adc #1
Quant0: lsr
        lsr
        sta XCoords+0
        jmp WagonDone0
Absent0: lda #193
        sta YCoords+0
        lda #0
        sta XCoords+0
WagonDone0:
        lda Joy0
        and #$18
        cmp #16
        bcc Absent1
        ldx Hist0+2
        lda Hist0+1
        jsr Compute
        clc
        adc #1
        sta YCoords+1
        txa
        clc
        adc #1
        cpy #0
        bne Quant1
        clc
        adc #1
Quant1: lsr
        lsr
        sta XCoords+1
        jmp WagonDone1
Absent1: lda #193
        sta YCoords+1
        lda #0
        sta XCoords+1
WagonDone1:
        lda Joy1
        and #$18
        cmp #8
        bcc Absent2
        ldx Hist1+1
        lda Hist1
        jsr Compute
        clc
        adc #1
        sta YCoords+2
        txa
        clc
        adc #1
        cpy #0
        bne Quant2
        clc
        adc #1
Quant2: lsr
        lsr
        sta XCoords+2
        jmp WagonDone2
Absent2: lda #193
        sta YCoords+2
        lda #0
        sta XCoords+2
WagonDone2:
        lda Joy1
        and #$18
        cmp #16
        bcc Absent3
        ldx Hist1+2
        lda Hist1+1
        jsr Compute
        clc
        adc #1
        sta YCoords+3
        txa
        clc
        adc #1
        cpy #0
        bne Quant3
        clc
        adc #1
Quant3: lsr
        lsr
        sta XCoords+3
        jmp WagonDone3
Absent3: lda #193
        sta YCoords+3
        lda #0
        sta XCoords+3
WagonDone3:
        lda Goods
        and #15
        tax
        lda GoodX,x
        sta XCoords+4
        lda GoodY,x
        sta YCoords+4
        lda Goods
        lsr
        lsr
        lsr
        lsr
        tax
        lda GoodX,x
        sta XCoords+5
        lda GoodY,x
        sta YCoords+5
        jmp ReturnBank
; Four active-low buttons; up/down/left/right priority in an ambiguous diagonal.
ReadDir: ldy #3
        lsr
        bcc DirDone
        ldy #1
        lsr
        bcc DirDone
        ldy #2
        lsr
        bcc DirDone
        ldy #0
        lsr
        bcc DirDone
        ldy #$ff
DirDone: rts
; Choose legal nonreversing edge. Carry set only when buffered direction consumed.
Choose: cpy #4
        bcs Default
        jsr Neighbor
        cmp #$ff
        beq Default
        cmp From
        beq Default
        sec
        rts
Default: ldy To
        cpy #0
        bne DS
        lda DefaultE,x
        clc
        rts
DS:     cpy #1
        bne DW
        lda DefaultS,x
        clc
        rts
DW:     cpy #2
        bne DN
        lda DefaultW,x
        clc
        rts
DN:     lda DefaultN,x
        clc
        rts
Neighbor: cpy #0
        bne NS
        lda East,x
        rts
NS:     cpy #1
        bne NW
        lda South,x
        rts
NW:     cpy #2
        bne NN
        lda West,x
        rts
NN:     lda North,x
        rts
; Return X physical x, A physical y, Y orientation. Delta is packed node offset.
Compute: stx From
        sec
        sbc From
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
Direction: ldy #0
        cmp #1
        beq DirectionDone
        ldy #1
        cmp #16
        beq DirectionDone
        ldy #2
        cmp #255
        beq DirectionDone
        ldy #3
DirectionDone: rts
BaseX:
        .byte $10,$1c,$28,$34,$40,$4c,$58,$64,$70,$7c,$88
DX:
        .byte $00,$00,$01,$02,$03,$03,$04,$05,$06,$06,$07,$08,$09,$09,$0a,$0b
        .byte $0c
DY:
        .byte $00,$00,$02,$02,$04,$04,$06,$06,$08,$08,$0a,$0a,$0c,$0c,$0e,$0e
        .byte $10
        align 256
East:
        .byte $01,$02,$03,$04,$05,$06,$07,$08,$09,$0a,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $31,$32,$33,$34,$35,$36,$37,$38,$39,$3a,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $51,$52,$53,$54,$55,$56,$57,$58,$59,$5a,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $81,$82,$83,$84,$85,$86,$87,$88,$89,$8a,$ff
        align 256
South:
        .byte $10,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$1a,$ff,$ff,$ff,$ff,$ff
        .byte $20,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$2a,$ff,$ff,$ff,$ff,$ff
        .byte $30,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$3a,$ff,$ff,$ff,$ff,$ff
        .byte $40,$ff,$42,$ff,$ff,$ff,$ff,$ff,$48,$ff,$4a,$ff,$ff,$ff,$ff,$ff
        .byte $50,$ff,$52,$ff,$ff,$ff,$ff,$ff,$58,$ff,$5a,$ff,$ff,$ff,$ff,$ff
        .byte $60,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$6a,$ff,$ff,$ff,$ff,$ff
        .byte $70,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$7a,$ff,$ff,$ff,$ff,$ff
        .byte $80,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$8a,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        align 256
West:
        .byte $ff,$00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$30,$31,$32,$33,$34,$35,$36,$37,$38,$39,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$50,$51,$52,$53,$54,$55,$56,$57,$58,$59,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$80,$81,$82,$83,$84,$85,$86,$87,$88,$89
        align 256
North:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $00,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$0a,$ff,$ff,$ff,$ff,$ff
        .byte $10,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$1a,$ff,$ff,$ff,$ff,$ff
        .byte $20,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$2a,$ff,$ff,$ff,$ff,$ff
        .byte $30,$ff,$32,$ff,$ff,$ff,$ff,$ff,$38,$ff,$3a,$ff,$ff,$ff,$ff,$ff
        .byte $40,$ff,$42,$ff,$ff,$ff,$ff,$ff,$48,$ff,$4a,$ff,$ff,$ff,$ff,$ff
        .byte $50,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$5a,$ff,$ff,$ff,$ff,$ff
        .byte $60,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$6a,$ff,$ff,$ff,$ff,$ff
        .byte $70,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$7a
        align 256
DefaultE:
        .byte $ff,$02,$03,$04,$05,$06,$07,$08,$09,$0a,$1a,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$32,$33,$34,$35,$36,$37,$38,$39,$3a,$4a,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$52,$53,$54,$55,$56,$57,$58,$59,$5a,$6a,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$82,$83,$84,$85,$86,$87,$88,$89,$8a,$7a
        align 256
DefaultS:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $20,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$2a,$ff,$ff,$ff,$ff,$ff
        .byte $30,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$3a,$ff,$ff,$ff,$ff,$ff
        .byte $40,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$4a,$ff,$ff,$ff,$ff,$ff
        .byte $50,$ff,$52,$ff,$ff,$ff,$ff,$ff,$58,$ff,$5a,$ff,$ff,$ff,$ff,$ff
        .byte $60,$ff,$51,$ff,$ff,$ff,$ff,$ff,$57,$ff,$6a,$ff,$ff,$ff,$ff,$ff
        .byte $70,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$7a,$ff,$ff,$ff,$ff,$ff
        .byte $80,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$8a,$ff,$ff,$ff,$ff,$ff
        .byte $81,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$89
        align 256
DefaultW:
        .byte $10,$00,$01,$02,$03,$04,$05,$06,$07,$08,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $20,$30,$31,$32,$33,$34,$35,$36,$37,$38,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $40,$50,$51,$52,$53,$54,$55,$56,$57,$58,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $70,$80,$81,$82,$83,$84,$85,$86,$87,$88,$ff
        align 256
DefaultN:
        .byte $01,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$09,$ff,$ff,$ff,$ff,$ff
        .byte $00,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$0a,$ff,$ff,$ff,$ff,$ff
        .byte $10,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$1a,$ff,$ff,$ff,$ff,$ff
        .byte $20,$ff,$33,$ff,$ff,$ff,$ff,$ff,$39,$ff,$2a,$ff,$ff,$ff,$ff,$ff
        .byte $30,$ff,$32,$ff,$ff,$ff,$ff,$ff,$38,$ff,$3a,$ff,$ff,$ff,$ff,$ff
        .byte $40,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$4a,$ff,$ff,$ff,$ff,$ff
        .byte $50,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$5a,$ff,$ff,$ff,$ff,$ff
        .byte $60,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$6a,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
GoodX:
        .byte $04,$10,$16,$1f,$07,$0d,$16,$22,$04,$10,$19,$1f,$07,$10,$16,$22
GoodY:
        .byte $1f,$1f,$1f,$1f,$4f,$4f,$4f,$4f,$6f,$6f,$6f,$6f,$9f,$9f,$9f,$9f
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
GateGuard: lda Clock
        and #15
        cmp #13
        bcc ClearSkip
        beq FullScan
        lda Hist0
        cmp #$42
        beq SkipWindow
        cmp #$48
        beq SkipWindow
        lda Hist1
        cmp #$42
        beq SkipWindow
        cmp #$48
        beq SkipWindow
        rts
FullScan:
        ldx #7
ScanGate: lda Hist0,x
        cmp #$42
        beq SkipWindow
        cmp #$48
        beq SkipWindow
        dex
        bpl ScanGate
ClearSkip: lda Joy0
        and #$7f
        sta Joy0
GuardDone: rts
SkipWindow: lda Joy0
        ora #$80
        sta Joy0
        rts
Initial:
        .byte $00,$e8,$d1,$83,$03,$4b,$72,$f8,$47,$8f,$b0,$7e,$e4,$0c,$03,$8d
        .byte $1e,$47,$4f,$87,$3d,$ed,$ec,$04,$1d,$31,$08,$e0,$17,$72,$1b,$43
        .byte $2c,$c4,$fd,$b1,$8f,$b7,$3e,$2b,$3b,$83,$3b,$b2,$c8,$20,$31,$f1
        .byte $b2,$2c,$23,$8b,$21,$8f,$c0,$28,$2f,$1d,$24,$7c,$82,$be,$87,$3f
        .byte $48,$f0,$e7,$71,$eb,$03,$73,$d2,$0f,$e7,$de,$f3,$7c,$f4,$7d,$8f
        .byte $fd,$3e,$07,$ef,$b7,$ed,$04,$4c,$41,$e7,$40,$e8,$32,$ed,$e3,$0b
        .byte $04,$8c,$4b,$cd,$c7,$2f,$41,$fe,$23,$cb,$f2,$c1,$80,$c8,$41,$cb
        .byte $8f,$12,$2b,$c3,$ed,$b1,$f8,$d0,$bd,$ed,$2c,$84,$1e,$df,$cf,$27
        .byte $81,$41,$e0,$b8,$e2,$2c,$f3,$1b,$ec,$2e,$17,$3f,$3e,$8d,$b4,$ec
        .byte $1f,$f7,$ce,$72,$bc,$74,$fd,$78,$f8,$b0,$f8,$71,$fb,$13,$f2,$c2
        .byte $ed,$74,$7c,$d4,$0e,$3e,$df,$37,$de,$02,$3b,$d3,$d4,$c1,$d8,$70
        .byte $c3,$db,$e2,$40,$c0,$78,$41,$24,$74,$4c,$2c,$4d,$d7,$3f,$c0,$4e
        .byte $4c,$21,$18,$f0,$b0,$82,$2b,$13,$8e,$41,$8f,$b7,$2d,$1c,$fc,$14
        .byte $87,$bf,$f8,$0e,$f4,$1c,$82,$cd,$10,$f8,$c1,$02,$b3,$0b,$82,$08
        .byte $2e,$0d,$34,$dc,$04,$2e,$47,$7f,$b2,$24,$73,$2b,$01,$2e,$d0,$38
        .byte $7b,$83,$3b,$42,$d8,$30,$b0,$e1,$3c,$d4,$ed,$30,$bf,$37,$4e,$73
JumpInit:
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
Bank1End:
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
