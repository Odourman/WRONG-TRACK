        processor 6502
VSYNC=$00
VBLANK=$01
WSYNC=$02
NUSIZ0=$04
NUSIZ1=$05
COLUP0=$06
COLUP1=$07
COLUPF=$08
COLUBK=$09
CTRLPF=$0A
PF0=$0D
PF1=$0E
PF2=$0F
RESP0=$10
RESP1=$11
GRP0=$1B
GRP1=$1C
HMP0=$20
HMP1=$21
HMOVE=$2A
HMCLR=$2B
SWCHA=$0280
SWCHB=$0282
INPT4=$0C
INTIM=$0284
TIM64T=$0296
Map=$80
Dyn=$B0
Hist=$D4
Dest=$DB
Phase=$DC
Cargo=$DD
Score=$DE
Lives=$DF
Armed=$E0
FirePrev=$E1
Flash=$E2
Clock=$E3
CrashKind=$E4
Mode=$E5
G0Ptr=$E6
G1Ptr=$E8
G0=$EA
G1=$EB
ObjX=$EC
ObjY=$ED
Idx=$EE
Slots=$EF
Cell=$F0
Tmp=$F1
Tmp2=$F2
Row=$F3
DeliveryFlash=$F8
Slot=$F9
        IFCONST PFONLY
STRIDE=6
        ELSE
STRIDE=5
        ENDIF
ColorPtr=$F4
HeadX=$F6
CarX=$F7
        org $F000
Reset:
        sei
        cld
        ldx #$FF
        txs
        lda #0
        ldx #$2C
ClearTIA:
        sta $00,x
        dex
        bpl ClearTIA
        ldx #$7F
ClearRAM:
        sta $80,x
        dex
        bpl ClearRAM
        jsr Init
Frame:
        lda #2
        sta VBLANK
        sta VSYNC
        sta WSYNC
        sta WSYNC
        sta WSYNC
        lda #0
        sta VSYNC
        lda #43
        sta TIM64T
        jsr Render
        lda #$1E
        sta COLUP0
        lda #$C8
        sta COLUP1
        lda #0
        sta COLUBK
        lda DeliveryFlash
        beq BGReady
        lda #$C2
        sta COLUBK
BGReady:
        lda Flash
        beq NoFlash
        lda #$42
        sta COLUBK
NoFlash:
        lda #0
        sta GRP0
        sta GRP1
        sta G0
        sta G1
        sta PF0
        sta PF1
        sta PF2
        lda #$08
        sta COLUPF
WaitBlank:
        lda INTIM
        bne WaitBlank
        sta WSYNC
        lda #0
        sta VBLANK
        ldy #0
        ldx Map,y
        bmi BeginStatic
        jmp DRow
BeginStatic:
        jmp SRow
SRow:
        sta WSYNC
        lda G0
        sta GRP0
        lda G1
        sta GRP1
        lda Rail0,y
        sta PF0
        lda Rail1,y
        sta PF1
        lda Rail2,y
        sta PF2
        nop
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        lda Rail5,y
        sta PF2
        sta WSYNC
        lda (ColorPtr),y
        sta COLUPF
        lda Rail0,y
        sta PF0
        lda Rail1,y
        sta PF1
        lda Rail2,y
        sta PF2
        nop
        nop
        nop
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        lda Rail5,y
        sta PF2
        iny
        lda (G0Ptr),y
        sta G0
        dey
        sta WSYNC
        lda Rail0,y
        sta PF0
        lda Rail1,y
        sta PF1
        lda Rail2,y
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        lda Rail5,y
        sta PF2
        iny
        lda (G1Ptr),y
        sta G1
        dey
        sta WSYNC
        lda Rail0,y
        sta PF0
        lda Rail1,y
        sta PF1
        lda Rail2,y
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        lda Rail5,y
        sta PF2
        iny
        cpy #48
        beq EndVisibleS
        ldx Map,y
        bpl ToDynamic
        jmp SRow
ToDynamic:
        jmp DRow
EndVisibleS:
        jmp VisibleEnd

DRow:
        sta WSYNC
        lda G0
        sta GRP0
        lda G1
        sta GRP1
        lda Dyn+0*STRIDE,x
        sta PF0
        lda Dyn+1*STRIDE,x
        sta PF1
        lda Dyn+2*STRIDE,x
        sta PF2
        nop
        lda Dyn+3*STRIDE,x
        sta PF0
        lda Dyn+4*STRIDE,x
        sta PF1
        lda Dyn+5*STRIDE,x
        sta PF2
        sta WSYNC
        lda #$CA
        sta COLUPF
        lda Dyn+0*STRIDE,x
        sta PF0
        lda Dyn+1*STRIDE,x
        sta PF1
        lda Dyn+2*STRIDE,x
        sta PF2
        nop
        nop
        nop
        nop
        lda Dyn+3*STRIDE,x
        sta PF0
        lda Dyn+4*STRIDE,x
        sta PF1
        lda Dyn+5*STRIDE,x
        sta PF2
        iny
        lda (G0Ptr),y
        sta G0
        dey
        sta WSYNC
        lda Dyn+0*STRIDE,x
        sta PF0
        lda Dyn+1*STRIDE,x
        sta PF1
        lda Dyn+2*STRIDE,x
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda Dyn+3*STRIDE,x
        sta PF0
        lda Dyn+4*STRIDE,x
        sta PF1
        lda Dyn+5*STRIDE,x
        sta PF2
        iny
        lda (G1Ptr),y
        sta G1
        dey
        sta WSYNC
        lda Dyn+0*STRIDE,x
        sta PF0
        lda Dyn+1*STRIDE,x
        sta PF1
        lda Dyn+2*STRIDE,x
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda Dyn+3*STRIDE,x
        sta PF0
        lda Dyn+4*STRIDE,x
        sta PF1
        lda Dyn+5*STRIDE,x
        sta PF2
        iny
        cpy #48
        beq EndVisibleD
        ldx Map,y
        bmi ToStatic
        jmp DRow
ToStatic:
        jmp SRow
EndVisibleD:
        jmp VisibleEnd

VisibleEnd:
        sta WSYNC
        lda #2
        sta VBLANK
        lda #35
        sta TIM64T
        jsr Update
WaitOver:
        lda INTIM
        bne WaitOver
        sta WSYNC
        jmp Frame
Init:
        lda #$23
        sta Hist
        lda #$22
        sta Hist+1
        lda #$32
        sta Hist+2
        lda #$42
        sta Hist+3
        lda #$52
        sta Hist+4
        lda #$62
        sta Hist+5
        lda #$72
        sta Hist+6
        lda #$24
        sta Dest
        lda #3
        sta Lives
        lda #0
        sta Cargo
        sta Score
        sta Phase
        sta Armed
        sta FirePrev
        sta Clock
        sta Flash
        sta CrashKind
        sta DeliveryFlash
        rts
Update:
        lda SWCHB
        and #1
        bne NoReset
        jmp Init
NoReset:
        inc Clock
        lda DeliveryFlash
        beq NoDeliveryDec
        dec DeliveryFlash
NoDeliveryDec:
        lda Flash
        beq NoDec
        dec Flash
NoDec:
        lda SWCHA
        and #$10
        bne NoUp
        lda #0
        sta Armed
NoUp:
        lda SWCHA
        and #$20
        bne NoDown
        lda #1
        sta Armed
NoDown:
        lda INPT4
        bmi FireOff
        lda FirePrev
        bne AdvancePhase
        lda #1
        sta FirePrev
        lda Armed
        eor #1
        sta Armed
        jmp AdvancePhase
FireOff:
        lda #0
        sta FirePrev
AdvancePhase:
        inc Phase
        lda Phase
        cmp #8
        bcc CheckCollision
        lda #0
        sta Phase
        ldx #5
Shift:
        lda Hist,x
        sta Hist+1,x
        dex
        bpl Shift
        lda Dest
        sta Hist
        tax
        lda Next,x
        sta Dest
        lda Alt,x
        cmp #$FF
        beq NodeEvents
        ldy Armed
        beq NodeEvents
        sta Dest
        lda #0
        sta Armed
NodeEvents:
        lda Hist
        cmp #$56
        beq Pickup
        cmp #$89
        beq Pickup
        cmp #$8B
        beq Pickup
        cmp #$5D
        beq Deliver
        cmp #$8E
        bne CheckCollision
Deliver:
        lda Cargo
        beq CheckCollision
        lda #12
        sta DeliveryFlash
        ldx Cargo
        lda Points,x
        clc
        adc Score
        bcc ScoreOK
        lda #255
ScoreOK:
        sta Score
        lda #0
        sta Cargo
        jmp CheckCollision
Pickup:
        lda Cargo
        cmp #3
        bcs CheckCollision
        inc Cargo
CheckCollision:
        lda Flash
        bne UpdateDone
        lda Cargo
        asl
        sta Tmp
        ldx #0
CheckEach:
        lda Hist,x
        cmp #$2C
        beq Crash
        cmp #$8A
        bne NextCheck
        lda Clock
        and #$7F
        cmp #112
        bcs Crash
NextCheck:
        inx
        inx
        cpx Tmp
        bcc CheckEach
        beq CheckEach
UpdateDone:
        rts
Crash:
        txa
        lsr
        clc
        adc #1
        sta CrashKind
        lda #0
        sta Cargo
        lda #24
        sta Flash
        dec Lives
        bne UpdateDone
        lda #3
        sta Lives
        lda #0
        sta Score
        rts

; X = 0,2,4,6; interpolate along the actual committed segment.
Coord:
        lda Hist,x
        sta Tmp
        cpx #0
        bne CarDest
        lda Dest
        jmp HaveDest
CarDest:
        lda Hist-1,x
HaveDest:
        sec
        sbc Tmp
        sta Tmp2
        lda Tmp
        and #$0F
        asl
        asl
        asl
        clc
        adc #4
        sta ObjX
        lda Tmp
        lsr
        lsr
        and #$3C
        sec
        sbc #1
        sta ObjY
        lda Tmp2
        cmp #1
        bne NotEast
        lda ObjX
        clc
        adc Phase
        sta ObjX
        rts
NotEast:
        cmp #$FF
        bne NotWest
        lda ObjX
        sec
        sbc Phase
        sta ObjX
        rts
NotWest:
        cmp #$10
        bne North
        lda Phase
        lsr
        clc
        adc ObjY
        sta ObjY
        rts
North:
        lda Phase
        lsr
        sta Tmp2
        lda ObjY
        sec
        sbc Tmp2
        sta ObjY
        rts

Render:
        ldx #47
        lda #$FF
ClearMap:
        sta Map,x
        dex
        bpl ClearMap
        lda #0
        sta Slots
        sta Mode
        sta G1Ptr
        sta NUSIZ0
        sta NUSIZ1
        lda #>RailColor
        sta ColorPtr+1
        ldx Armed
        lda Clock
        and #$7F
        cmp #112
        bcc GateOpen
        inx
        inx
GateOpen:
        lda ColorOffsets,x
        sta ColorPtr
        IFNCONST PFONLY
        jsr MakeHud
        ENDIF
        lda #>Shape0
        sta G0Ptr+1
        lda #>Shape1
        sta G1Ptr+1
        ldx #0
        jsr Coord
        lda ObjX
        sta HeadX
        lda #48
        sec
        sbc ObjY
        sta G0Ptr
        lda Cargo
        bne HasCars
        jmp Position
HasCars:
        IFCONST PFONLY
        jmp Fallback
        ENDIF
        ; Every occupied segment must share exactly the same horizontal direction.
        lda Dest
        sec
        sbc Hist
        cmp #1
        beq DirOK
        cmp #$FF
        bne Fallback
DirOK:
        sta Tmp2
        lda Cargo
        asl
        tax
StraightCheck:
        lda Hist-1,x
        sec
        sbc Hist,x
        cmp Tmp2
        bne Fallback
        dex
        bne StraightCheck
        lda Cargo
        sta Mode
        tax
        lda CopyModes,x
        sta NUSIZ1
        lda Tmp2
        cmp #1
        bne CopyWest
        lda Cargo
        asl
        tax
        jmp CopyCoord
CopyWest:
        ldx #2
CopyCoord:
        jsr Coord
        lda ObjX
        sta CarX
        lda #48
        sec
        sbc ObjY
        sta G1Ptr
        jmp Position
Fallback:
        IFCONST PFONLY
        lda #2
        sta Idx
        ELSE
        ; Independent first wagon on P1 when geometry cannot use NUSIZ.
        lda #$80
        sta Mode
        ldx #2
        jsr Coord
        lda ObjX
        sta CarX
        lda #48
        sec
        sbc ObjY
        sta G1Ptr
        lda #4
        sta Idx
        lda Cargo
        cmp #2
        bcs CarLoop
        jmp Position
        ENDIF
CarLoop:
        ldx Idx
        jsr Coord
        lda ObjX
        lsr
        lsr
        sta Cell
        lda ObjY
        sta Row
        jsr DrawCarRow
        inc Row
        jsr DrawCarRow
        inc Idx
        inc Idx
        lda Cargo
        asl
        cmp Idx
        bcs CarLoop
Position:
        lda HeadX
        ldx #0
        jsr PositionX
        lda CarX
        ldx #1
        jsr PositionX
        sta WSYNC
        sta HMOVE
        rts
MakeHud:
        lda #0
        sta Map
        sta Map+1
        ldx Lives
        lda HudLives,x
        sta Dyn
        lda #0
        sta Dyn+STRIDE
        lda Score
        lsr
        lsr
        lsr
        lsr
        lsr
        tax
        lda HudBars,x
        sta Dyn+2*STRIDE
        lda #0
        sta Dyn+3*STRIDE
        sta Dyn+4*STRIDE
        ldx Cargo
        lda HudCargo,x
        sta Dyn+5*STRIDE
        lda #1
        sta Slots
        rts
PositionX:
        sta WSYNC
        sec
PosLoop:
        sbc #15
        bcs PosLoop
        eor #$7F
        asl
        asl
        asl
        asl
        sta HMP0,x
        sta RESP0,x
        rts
DrawCarRow:
        ldy Row
        ldx Map,y
        bpl GotSlot
        ldx Slots
        stx Slot
        txa
        sta Map,y
        inc Slots
        lda Rail0,y
        sta Dyn+0*STRIDE,x
        lda Rail1,y
        sta Dyn+1*STRIDE,x
        lda Rail2,y
        sta Dyn+2*STRIDE,x
        lda Rail3,y
        sta Dyn+3*STRIDE,x
        lda Rail4,y
        sta Dyn+4*STRIDE,x
        lda Rail5,y
        sta Dyn+5*STRIDE,x
GotSlot:
        stx Slot
        ldy Cell
        lda CellCol,y
        clc
        adc Slot
        tax
        lda Dyn,x
        ora CellMask,y
        sta Dyn,x
        iny
        lda CellCol,y
        clc
        adc Slot
        tax
        lda Dyn,x
        ora CellMask,y
        sta Dyn,x
        rts
        align 256
Next:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$23,$24,$25,$26,$27,$28,$29,$2a,$2b,$2c,$2d,$2e,$2f,$3f
        .byte $ff,$ff,$22,$ff,$44,$ff,$ff,$ff,$ff,$ff,$4a,$ff,$ff,$ff,$ff,$4f
        .byte $ff,$ff,$32,$ff,$54,$ff,$ff,$ff,$ff,$ff,$5a,$ff,$ff,$ff,$ff,$5f
        .byte $ff,$ff,$42,$ff,$55,$56,$57,$58,$59,$5a,$5b,$5c,$5d,$5e,$5f,$6f
        .byte $ff,$ff,$52,$ff,$ff,$ff,$ff,$ff,$78,$ff,$ff,$ff,$ff,$ff,$ff,$7f
        .byte $ff,$ff,$62,$ff,$ff,$ff,$ff,$ff,$88,$ff,$ff,$ff,$ff,$ff,$ff,$8f
        .byte $ff,$ff,$72,$ff,$ff,$ff,$ff,$ff,$89,$8a,$8b,$8c,$8d,$8e,$8f,$9f
        .byte $ff,$ff,$82,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$af
        .byte $ff,$ff,$92,$a2,$a3,$a4,$a5,$a6,$a7,$a8,$a9,$aa,$ab,$ac,$ad,$ae
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        align 256
Alt:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$34,$ff,$ff,$ff,$ff,$ff,$3a,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$68,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        align 256
Rail0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
Rail1:
        .byte $00,$00,$00,$00,$00,$06,$ff,$99,$99,$99,$ff,$99,$99,$99,$99,$99
        .byte $99,$99,$9f,$99,$99,$99,$9f,$90,$90,$90,$90,$90,$90,$90,$90,$90
        .byte $90,$90,$90,$90,$90,$90,$ff,$90,$90,$90,$ff,$00,$00,$00,$00,$00
Rail2:
        .byte $00,$00,$00,$00,$00,$00,$ff,$00,$00,$00,$ff,$00,$00,$00,$00,$00
        .byte $00,$60,$ff,$96,$90,$90,$ff,$90,$90,$90,$90,$90,$90,$90,$f0,$90
        .byte $90,$90,$f0,$00,$00,$00,$ff,$00,$00,$00,$ff,$00,$00,$00,$00,$00
Rail3:
        .byte $00,$00,$00,$00,$00,$60,$f0,$90,$90,$90,$f0,$90,$90,$90,$90,$90
        .byte $90,$90,$f0,$90,$90,$90,$f0,$00,$00,$00,$00,$00,$00,$00,$f0,$f0
        .byte $00,$00,$f0,$00,$00,$00,$f0,$00,$00,$00,$f0,$00,$00,$00,$00,$00
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$08,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$08,$08,$c8,$08,$08,$08,$86,$08,$08,$08,$08,$08,$86,$08,$86
        .byte $08,$08,$08,$86,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$1e,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1e,$08,$c8,$08,$08,$08,$86,$08,$08,$08,$08,$08,$86,$08,$86
        .byte $08,$08,$08,$86,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$08,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$08,$08,$c8,$08,$08,$08,$86,$08,$08,$08,$08,$08,$86,$08,$46
        .byte $08,$08,$08,$86,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$1e,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1e,$08,$c8,$08,$08,$08,$86,$08,$08,$08,$08,$08,$86,$08,$46
        .byte $08,$08,$08,$86,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08,$08
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorClosed,<RailColorClosedArmed
        align 256
Rail4:
        .byte $00,$00,$00,$00,$00,$00,$ff,$f2,$02,$02,$ff,$02,$02,$02,$02,$02
        .byte $02,$3e,$ff,$02,$02,$02,$ff,$3e,$02,$02,$02,$02,$02,$0f,$ff,$82
        .byte $02,$02,$ff,$0f,$02,$02,$ff,$02,$02,$02,$ff,$00,$00,$00,$00,$00
Rail5:
        .byte $00,$00,$00,$00,$00,$00,$03,$02,$02,$02,$03,$02,$02,$02,$02,$02
        .byte $02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$02,$02,$02,$02,$03,$02
        .byte $02,$02,$03,$02,$02,$02,$03,$02,$02,$02,$03,$00,$00,$00,$00,$00
        IFCONST PFONLY
CellCol:
        .byte $00,$00,$00,$00,$06,$06,$06,$06,$06,$06,$06,$06,$0c,$0c,$0c,$0c
        .byte $0c,$0c,$0c,$0c,$12,$12,$12,$12,$18,$18,$18,$18,$18,$18,$18,$18
        .byte $1e,$1e,$1e,$1e,$1e,$1e,$1e,$1e
        ELSE
CellCol:
        .byte $00,$00,$00,$00,$05,$05,$05,$05,$05,$05,$05,$05,$0a,$0a,$0a,$0a
        .byte $0a,$0a,$0a,$0a,$0f,$0f,$0f,$0f,$14,$14,$14,$14,$14,$14,$14,$14
        .byte $19,$19,$19,$19,$19,$19,$19,$19
        ENDIF
CellMask:
        .byte $10,$20,$40,$80,$80,$40,$20,$10,$08,$04,$02,$01,$01,$02,$04,$08
        .byte $10,$20,$40,$80,$10,$20,$40,$80,$80,$40,$20,$10,$08,$04,$02,$01
        .byte $01,$02,$04,$08,$10,$20,$40,$80
HudLives:
        .byte $00,$10,$50,$d0
HudCargo:
        .byte $00,$01,$05,$15
HudBars:
        .byte $00,$01,$03,$07,$0f,$1f,$3f,$7f
Points:
        .byte $00,$01,$04,$09
CopyModes:
        .byte $00,$00,$01,$03
        align 256
Shape0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $30,$fe,$aa,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00
        align 256
Shape1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $7e,$7e,$42,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00

        org $FFF5
        .byte 0
        org $FFFC
        .word Reset
        .word Reset
