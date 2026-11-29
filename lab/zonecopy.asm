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
PF0=$0D
PF1=$0E
PF2=$0F
RESP0=$10
RESP1=$11
GRP0=$1B
GRP1=$1C
        org $F000
Reset:
        sei
        cld
        ldx #$FF
        txs
        lda #0
        ldx #$2C
Clear:
        sta $00,x
        dex
        bpl Clear
        lda #$0E
        sta COLUP0
        lda #$1E
        sta COLUP1
        lda #$08
        sta COLUPF
Frame:
        lda #2
        sta VBLANK
        sta VSYNC
        sta WSYNC
        sta WSYNC
        sta WSYNC
        lda #0
        sta VSYNC
        ldx #36
VB:
        sta WSYNC
        dex
        bne VB
        sta WSYNC
        lda #3
        sta NUSIZ1
        lda #0
        sta NUSIZ0
        REPEAT 14
        nop
        REPEND
        sta RESP1
        REPEAT 6
        nop
        REPEND
        sta RESP0
        lda #0
        sta VBLANK
; C: one locomotive, three equally spaced wagons via NUSIZ.
        ldx #20
        jsr Wait
        jsr Rail
        ldy #0
CShape:
        sta WSYNC
        lda Engine,y
        sta GRP0
        lda Wagon,y
        sta GRP1
        iny
        cpy #8
        bne CShape
        lda #0
        sta GRP0
        sta GRP1
        jsr Rail
        ldx #20
        jsr Wait
; B: 4 objects in separate raster zones with the same P1.
        lda #0
        sta NUSIZ1
        sta WSYNC
        REPEAT 14
        nop
        REPEND
        sta RESP1
        ldx #8
        jsr Wait
        jsr Rail
        ldy #0
Z0:
        sta WSYNC
        lda Engine,y
        sta GRP1
        iny
        cpy #8
        bne Z0
        lda #0
        sta GRP1
        jsr Rail
        sta WSYNC
        REPEAT 20
        nop
        REPEND
        sta RESP1
        ldx #8
        jsr Wait
        jsr Rail
        ldy #0
Z1:
        sta WSYNC
        lda Wagon,y
        sta GRP1
        iny
        cpy #8
        bne Z1
        lda #0
        sta GRP1
        jsr Rail
        sta WSYNC
        REPEAT 26
        nop
        REPEND
        sta RESP1
        ldx #8
        jsr Wait
        jsr Rail
        ldy #0
Z2:
        sta WSYNC
        lda Wagon,y
        sta GRP1
        iny
        cpy #8
        bne Z2
        lda #0
        sta GRP1
        jsr Rail
        sta WSYNC
        REPEAT 28
        nop
        REPEND
        sta RESP1
        ldx #8
        jsr Wait
        jsr Rail
        ldy #0
Z3:
        sta WSYNC
        lda Wagon,y
        sta GRP1
        iny
        cpy #8
        bne Z3
        lda #0
        sta GRP1
        jsr Rail

        ldx #56
        jsr Wait
        sta WSYNC
        lda #2
        sta VBLANK
        ldx #29
        jsr Wait
        jmp Frame
Wait:
        sta WSYNC
        dex
        bne Wait
        rts
Rail:
        sta WSYNC
        lda #$FF
        sta PF0
        sta PF1
        sta PF2
        sta WSYNC
        lda #0
        sta PF0
        sta PF1
        sta PF2
        rts
Engine:
        .byte $30,$70,$FC,$FE,$FE,$AA,$44,$44
Wagon:
        .byte $00,$7E,$7E,$7E,$7E,$42,$24,$24
        org $FFF5
        .byte 0
        org $FFFC
        .word Reset
        .word Reset
