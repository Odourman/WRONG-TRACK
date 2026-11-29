        processor 6502

; WRONG TRACK! - compact F6-compatible four-route arcade game.
; The four identical banks keep execution safe while the cartridge uses F6.

VSYNC   = $00
VBLANK  = $01
WSYNC   = $02
NUSIZ0  = $04
NUSIZ1  = $05
COLUP0  = $06
COLUP1  = $07
COLUPF  = $08
COLUBK  = $09
PF1     = $0E
PF2     = $0F
PF0     = $0D
RESP0   = $10
RESP1   = $11
AUDC0   = $15
AUDF0   = $17
AUDV0   = $19
GRP0    = $1B
GRP1    = $1C
HMOVE   = $2A
HMCLR   = $2B
SWCHA   = $0280
SWCHB   = $0282
INPT4   = $000C
RESBL   = $14
ENABL   = $1F

        IFNCONST NTSC
NTSC    = 1
        ENDIF
        IF NTSC
VBLANK_LINES = 37
OVERSCAN_LINES = 26
        ELSE
VBLANK_LINES = 87
OVERSCAN_LINES = 26
        ENDIF

MODE    = $80
LANE    = $81
SWLANE  = $82
SWITCH  = $83
JOYWAIT = $84
LASTFIRE = $85
TICK    = $86
TARGET  = $87
HAZARD  = $88
LIVES   = $89
SCORELO = $8A
SCOREHI = $8B
DELIVER = $8C
ROUND   = $8D
RNG     = $8E
SFX     = $8F
TEMP    = $90
PTR0    = $91
PTR0H   = $92
PTR1    = $93
PTR1H   = $94
PTR2    = $95
PTR2H   = $96
EXTRALINES = $97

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
        lda #$36
        sta COLUP0
        lda #$1C
        sta COLUP1
        lda #$0E
        sta COLUPF
        lda #$00
        sta COLUBK
        lda #$03
        sta NUSIZ0
        lda #$00
        sta NUSIZ1
        lda #$03
        sta AUDC0
        lda #$10
        sta AUDF0
        lda #0
        sta AUDV0
        lda #0
        sta MODE
        lda #3
        sta LIVES
        lda #$5D
        sta RNG
        lda #1
        sta TARGET
        lda #3
        sta HAZARD
        lda #$2D
        sta TICK
        jmp Frame

NewGame:
        lda #1
        sta MODE
        lda #0
        sta LANE
        sta SWLANE
        sta SWITCH
        sta JOYWAIT
        sta SCORELO
        sta SCOREHI
        sta DELIVER
        sta ROUND
        lda #3
        sta LIVES
        lda #$2D
        sta TICK
        lda #$5D
        sta RNG
        lda #1
        sta TARGET
        lda #3
        sta HAZARD
        rts

Frame:
        lda #2
        sta VSYNC
        sta WSYNC
        sta WSYNC
        sta WSYNC
        lda #0
        sta VSYNC
        lda #2
        sta VBLANK
        lda MODE
        cmp #1
        beq FrameColor
        cmp #2
        beq OverColor
        lda #$84
        bne SetFrameColor
OverColor:
        lda #$42
        bne SetFrameColor
FrameColor:
        lda #$00
SetFrameColor:
        sta COLUBK
        jsr UpdateGame
        lda #VBLANK_LINES
        sec
        sbc EXTRALINES
        tax
WaitVBlank:
        sta WSYNC
        dex
        bne WaitVBlank
        jsr PositionSprites
        lda #0
        sta VBLANK
        ldy #0
DrawLine:
        sta WSYNC
        lda TrackLines,y
        sta PF1
        sta PF2
        and #$F0
        sta PF0
        lda (PTR0),y
        sta GRP0
        lda (PTR1),y
        sta GRP1
        lda (PTR2),y
        sta ENABL
        iny
        cpy #192
        bne DrawLine
        lda #2
        sta VBLANK
        ldx #OVERSCAN_LINES
WaitOverscan:
        sta WSYNC
        dex
        bne WaitOverscan
        jmp Frame

; Position the two player objects in fixed columns.  Their vertical positions
; select the locomotive route and the next cargo/hazard route.
PositionSprites:
        lda SWITCH
        bne ArmedColor
        lda LIVES
        cmp #3
        bcs LocoColor
        cmp #2
        beq TwoLivesColor
        lda #$46
        bne SetLocoColor
TwoLivesColor:
        lda #$16
        bne SetLocoColor
LocoColor:
        lda #$36
        bne SetLocoColor
ArmedColor:
        lda #$C6
SetLocoColor:
        sta COLUP0
        ldx LANE
        lda TrainPtrLo,x
        sta PTR0
        lda TrainPtrHi,x
        sta PTR0H
        ldx TARGET
        lda CargoPtrLo,x
        sta PTR1
        lda CargoPtrHi,x
        sta PTR1H
        ldx HAZARD
        lda HazardPtrLo,x
        sta PTR2
        lda HazardPtrHi,x
        sta PTR2H
        lda #0
        sta WSYNC
        REPEAT 24
        nop
        REPEND
        sta RESP0
        sta RESBL
        REPEAT 4
        nop
        REPEND
        sta RESP1
        sta WSYNC
        sta HMOVE
        sta RESBL
        rts

; One route decision every fixed interval.  Up/down selects the switch branch;
; FIRE arms the next junction.  A successful cargo pickup advances the round.
UpdateGame:
        lda #0
        sta EXTRALINES
        lda #0
        sta AUDV0
        lda MODE
        cmp #1
        beq GameInput
        jmp MenuInput
GameInput:
        lda JOYWAIT
        beq ReadJoystick
        dec JOYWAIT
        jmp CheckFire
ReadJoystick:
        lda SWCHA
        and #$10
        beq UpRoute
        lda SWCHA
        and #$20
        beq DownRoute
        jmp CheckFire
UpRoute:
        lda SWLANE
        beq CheckFire
        dec SWLANE
        jmp RouteChanged
DownRoute:
        lda SWLANE
        cmp #3
        bcs CheckFire
        inc SWLANE
RouteChanged:
        lda #8
        sta JOYWAIT
        lda #$18
        sta AUDF0
        lda #8
        sta AUDV0
CheckFire:
        lda INPT4
        bmi FireReleased
        lda LASTFIRE
        bne TickLogic
        lda #1
        sta LASTFIRE
        lda SWITCH
        eor #1
        sta SWITCH
        jmp TickLogic
FireReleased:
        lda #0
        sta LASTFIRE
TickLogic:
        lda TICK
        beq Junction
        dec TICK
        rts
Junction:
        lda #2
        sta EXTRALINES
        lda ROUND
        cmp #$1D
        bcs FastRound
        lda #$2D
        sec
        sbc ROUND
        jmp TickReset
FastRound:
        lda #$20
TickReset:
        sta TICK
        lda SWITCH
        beq StraightRoute
        lda SWLANE
        sta LANE
StraightRoute:
        lda #0
        sta SWITCH
        lda LANE
        cmp HAZARD
        beq Crash
        cmp TARGET
        bne MakeNext
        inc DELIVER
        clc
        lda SCORELO
        adc #$05
        sta SCORELO
        lda SCOREHI
        adc #0
        sta SCOREHI
        lda #$08
        sta AUDF0
        lda #$0C
        sta AUDV0
        lda DELIVER
        cmp #4
        bcc MakeNext
        lda #0
        sta DELIVER
        inc ROUND
        lda ROUND
        and #3
        bne MakeNext
        lda LIVES
        cmp #5
        bcs MakeNext
        inc LIVES
MakeNext:
        jsr NextPattern
        rts
Crash:
        dec LIVES
        lda #$03
        sta AUDC0
        lda #$04
        sta AUDF0
        lda #$0F
        sta AUDV0
        lda LIVES
        bne MakeNext
        lda #2
        sta MODE
        rts
MenuInput:
        lda INPT4
        bmi MenuResetFire
        lda LASTFIRE
        bne MenuDone
        lda #1
        sta LASTFIRE
        jsr NewGame
        rts
MenuResetFire:
        lda #0
        sta LASTFIRE
MenuDone:
        lda SWCHA
        sta JOYWAIT
        rts

NextPattern:
        lda RNG
        asl
        bcc NoXor
        eor #$1D
NoXor:
        sta RNG
        and #3
        sta TARGET
        lda RNG
        and #1
        clc
        adc TARGET
        clc
        adc #1
        and #3
        sta HAZARD
        rts

; Static four-line railway board, repeated over the visible area.
TrackLines:
        ; Filled to exactly 192 scanline entries by the generator below.
        include "src/tracklines.inc"
TrainPtrLo: .byte <TrainRaster0,<TrainRaster1,<TrainRaster2,<TrainRaster3
TrainPtrHi: .byte >TrainRaster0,>TrainRaster1,>TrainRaster2,>TrainRaster3
CargoPtrLo: .byte <CargoRaster0,<CargoRaster1,<CargoRaster2,<CargoRaster3
CargoPtrHi: .byte >CargoRaster0,>CargoRaster1,>CargoRaster2,>CargoRaster3
HazardPtrLo: .byte <HazardRaster0,<HazardRaster1,<HazardRaster2,<HazardRaster3
HazardPtrHi: .byte >HazardRaster0,>HazardRaster1,>HazardRaster2,>HazardRaster3
        include "src/spriterasters.inc"

        org $FFFC
        .word Reset
        .word Reset

