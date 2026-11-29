        processor 6502
VSYNC=$00
VBLANK=$01
WSYNC=$02
COLUPF=$08
COLUBK=$09
CTRLPF=$0A
PF0=$0D
PF1=$0E
PF2=$0F
SWCHA=$0280
SWCHB=$0282
INPT4=$0C
INTIM=$0284
TIM64T=$0296
Buf=$80
Hist=$C8
Cargo=$CC
Score=$CD
Lives=$CE
Tick=$CF
Armed=$D0
FirePrev=$D1
Flash=$D2
Node=$D3
Row=$D4
Mask=$D5
Idx=$D6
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
        jsr Update
        jsr Render
        lda Armed
        beq NotArmed
        lda #$82
        bne SetBG
NotArmed:
        lda #$02
SetBG:
        ldx Flash
        beq NoFlash
        lda #$42
NoFlash:
        sta COLUBK
        lda #$08
        sta COLUPF
WaitBlank:
        lda INTIM
        bne WaitBlank
        sta WSYNC
        lda #0
        sta VBLANK
        ldy #0
TopSetup:
        ldx #3
Top:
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
        dex
        bne Top
        lda MarkColor,y
        sta COLUPF
        ldx #3
Upper:
        sta WSYNC
        lda MarkA0,y
        sta PF0
        lda MarkA1,y
        sta PF1
        lda MarkA2,y
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda MarkA3,y
        sta PF0
        lda MarkA4,y
        sta PF1
        lda MarkA5,y
        sta PF2
        dex
        bne Upper
        lda #$1E
        sta COLUPF
        ldx #4
Body:
        sta WSYNC
        lda Buf+0,y
        sta PF0
        lda Buf+12,y
        sta PF1
        lda Buf+24,y
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda Buf+36,y
        sta PF0
        lda Buf+48,y
        sta PF1
        lda Buf+60,y
        sta PF2
        dex
        bne Body
        lda #$C8
        sta COLUPF
        ldx #3
Lower:
        sta WSYNC
        lda MarkB0,y
        sta PF0
        lda MarkB1,y
        sta PF1
        lda MarkB2,y
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda MarkB3,y
        sta PF0
        lda MarkB4,y
        sta PF1
        lda MarkB5,y
        sta PF2
        dex
        bne Lower
        lda #$08
        sta COLUPF
        ldx #3
Bottom:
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
        dex
        bne Bottom
        iny
        cpy #12
        beq VisibleEnd
        jmp TopSetup
VisibleEnd:
        sta WSYNC
        lda #2
        sta VBLANK
        ldx #29
Overscan:
        sta WSYNC
        dex
        bne Overscan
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
        lda #3
        sta Lives
        lda #0
        sta Cargo
        sta Score
        sta Armed
        sta Tick
        sta Flash
        sta FirePrev
        rts
Update:
        lda SWCHB
        and #1
        bne NoReset
        jsr Init
NoReset:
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
        bne InputDone
        lda #1
        sta FirePrev
        lda Armed
        eor #1
        sta Armed
        jmp InputDone
FireOff:
        lda #0
        sta FirePrev
InputDone:
        inc Tick
        lda Tick
        cmp #8
        bcc UpdateDone
        lda #0
        sta Tick
        ldx Hist
        lda Alt,x
        cmp #$FF
        beq Straight
        lda Armed
        beq Straight
        lda #0
        sta Armed
        lda Alt,x
        jmp Advance
Straight:
        lda Next,x
Advance:
        sta Node
        lda Hist+2
        sta Hist+3
        lda Hist+1
        sta Hist+2
        lda Hist
        sta Hist+1
        lda Node
        sta Hist
        cmp #$28
        beq Pickup
        cmp #$56
        beq Pickup
        cmp #$8B
        beq Deliver
        cmp #$2C
        beq Crash
UpdateDone:
        rts
Pickup:
        lda Cargo
        cmp #3
        bcs UpdateDone
        inc Cargo
        rts
Deliver:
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
        rts
Crash:
        lda #0
        sta Cargo
        lda #25
        sta Flash
        dec Lives
        bne UpdateDone
        lda #3
        sta Lives
        lda #0
        sta Score
        rts

Render:
        ldy #11
ClearBuf:
        lda Vertical0,y
        sta Buf+0,y
        lda Vertical1,y
        sta Buf+12,y
        lda Vertical2,y
        sta Buf+24,y
        lda Vertical3,y
        sta Buf+36,y
        lda Vertical4,y
        sta Buf+48,y
        lda Vertical5,y
        sta Buf+60,y
        dey
        bpl ClearBuf
        lda #0
        sta Idx
DrawObject:
        ldx Idx
        lda Hist,x
        sta Node
        and #$0F
        tax
        lda HeadMask,x
        ldy Idx
        beq MaskReady
        lda CarMask,x
MaskReady:
        sta Mask
        lda Node
        lsr
        lsr
        lsr
        lsr
        clc
        adc ColOffset,x
        tax
        lda Buf,x
        ora Mask
        sta Buf,x
        inc Idx
        lda Idx
        cmp #4
        bne DrawObject
        ldx Lives
        lda LifeBar,x
        sta Buf+11
        ldx Cargo
        lda CargoBar,x
        sta Buf+23
        lda Score
        sta Buf+47
        lda Armed
        beq NoArmMark
        lda #$80
        sta Buf+71
NoArmMark:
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
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
Rail1:
        .byte $00,$00,$3f,$33,$33,$33,$30,$30,$30,$30,$3f,$00
Rail2:
        .byte $00,$00,$ff,$00,$00,$ff,$c0,$c0,$c0,$00,$ff,$00
Rail3:
        .byte $00,$00,$f0,$c0,$c0,$f0,$00,$00,$f0,$00,$f0,$00
Rail4:
        .byte $00,$00,$ff,$00,$00,$ff,$00,$00,$ff,$00,$ff,$00
Rail5:
        .byte $00,$00,$03,$03,$03,$03,$03,$03,$03,$03,$03,$00
MarkA0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
MarkA1:
        .byte $00,$00,$33,$33,$33,$33,$30,$30,$30,$30,$30,$00
MarkA2:
        .byte $00,$00,$00,$00,$00,$c0,$c0,$c0,$c0,$00,$00,$00
MarkA3:
        .byte $00,$00,$c0,$c0,$c0,$c0,$00,$00,$80,$00,$00,$00
MarkA4:
        .byte $00,$00,$78,$00,$00,$00,$00,$00,$e0,$00,$00,$00
MarkA5:
        .byte $00,$00,$03,$03,$03,$03,$03,$03,$03,$03,$03,$00
MarkB0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
MarkB1:
        .byte $00,$00,$33,$33,$33,$33,$30,$30,$30,$30,$30,$00
MarkB2:
        .byte $00,$00,$c0,$00,$00,$cc,$c0,$c0,$c0,$00,$00,$00
MarkB3:
        .byte $00,$00,$c0,$c0,$c0,$c0,$00,$00,$00,$00,$00,$00
MarkB4:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
MarkB5:
        .byte $00,$00,$03,$03,$03,$03,$03,$03,$03,$03,$03,$00
        align 256
Vertical0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
Vertical1:
        .byte $00,$00,$33,$33,$33,$33,$30,$30,$30,$30,$30,$00
Vertical2:
        .byte $00,$00,$00,$00,$00,$c0,$c0,$c0,$c0,$00,$00,$00
Vertical3:
        .byte $00,$00,$c0,$c0,$c0,$c0,$00,$00,$00,$00,$00,$00
Vertical4:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
Vertical5:
        .byte $00,$00,$03,$03,$03,$03,$03,$03,$03,$03,$03,$00
ColOffset:
        .byte $00,$0c,$0c,$0c,$0c,$18,$18,$18,$18,$24,$24,$30,$30,$30,$30,$3c
HeadMask:
        .byte $c0,$c0,$30,$0c,$03,$03,$0c,$30,$c0,$30,$c0,$c0,$30,$0c,$03,$03
CarMask:
        .byte $40,$80,$20,$08,$02,$01,$04,$10,$40,$10,$40,$80,$20,$08,$02,$01
MarkColor:
        .byte $08,$08,$46,$08,$08,$08,$08,$08,$86,$08,$08,$08
Points:
        .byte $00,$01,$04,$09
CargoBar:
        .byte $00,$80,$c0,$e0
LifeBar:
        .byte $00,$10,$30,$70
        org $FFF5
        .byte 0
        org $FFFC
        .word Reset
        .word Reset
