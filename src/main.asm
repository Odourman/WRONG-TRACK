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
HMP0    = $20
HMP1    = $21
HMBL    = $23
CTRLPF  = $0A

        IFNCONST NTSC
NTSC    = 1
        ENDIF
        IFNCONST BANK
BANK    = 0
        ENDIF
        IF BANK = 0
BANKBG  = $C2
        ENDIF
        IF BANK = 1
BANKBG  = $34
        ENDIF
        IF BANK = 2
BANKBG  = $82
        ENDIF
        IF BANK = 3
BANKBG  = $46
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
HISCORELO = $B9
HISCOREHI = $BA
HAZSTART = $BB
HAZEND   = $BC
STREAK   = $BD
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
XPOS    = $98
CARS    = $99
WAGSHIFT = $9A
HUD0    = $9B
HUD1    = $9C
HUD2    = $9D
HUD3    = $9E
HUD4    = $A9
HUDPF0  = $AA
HUDPF1  = $AF
HUDPF2  = $B4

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
        lda #$F4
        sta COLUP0
        lda #$0E
        sta COLUP1
        lda #$0E
        sta COLUPF
        lda #$C2
        sta COLUBK
        lda #$20
        sta CTRLPF
        lda #$05
        sta NUSIZ0
        lda #$05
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
        lda #0
        sta XPOS
        sta CARS
        sta WAGSHIFT
        sta STREAK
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
        sta XPOS
        sta CARS
        sta WAGSHIFT
        sta STREAK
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
        lda #BANKBG
SetFrameColor:
        sta COLUBK
        jsr UpdateGame
        jsr UpdateHud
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
        cpy #10
        bcs DrawTrackRow
        jsr DrawHudRow
        jmp DrawLineTail
DrawTrackRow:
        lda TrackLines,y
        sta PF1
        sta PF2
        and #$F0
        sta PF0
        lda TrackColors,y
        cpy HAZSTART
        bcc HazardColorDone
        cpy HAZEND
        bcs HazardColorDone
        lda #$46
HazardColorDone:
        sta COLUPF
        lda (PTR0),y
        sta GRP0
        lda (PTR1),y
        sta GRP1
        lda (PTR2),y
        sta ENABL
DrawLineTail:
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

; Four-digit decimal score or the WRONG title, drawn in the playfield strip.
UpdateHud:
        lda MODE
        bne HudScore
        lda #10
        sta HUD0
        lda #11
        sta HUD1
        lda #12
        sta HUD2
        lda #13
        sta HUD3
        lda #14
        sta HUD4
        jmp HudBuild
HudScore:
        lda MODE
        cmp #2
        bne HudLiveScore
        lda HISCOREHI
        lsr
        lsr
        lsr
        lsr
        sta HUD0
        lda HISCOREHI
        and #$0F
        sta HUD1
        lda HISCORELO
        lsr
        lsr
        lsr
        lsr
        sta HUD2
        lda HISCORELO
        and #$0F
        sta HUD3
        lda #0
        sta HUD4
        jmp HudBuild
HudLiveScore:
        lda SCOREHI
        lsr
        lsr
        lsr
        lsr
        sta HUD0
        lda SCOREHI
        and #$0F
        sta HUD1
        lda SCORELO
        lsr
        lsr
        lsr
        lsr
        sta HUD2
        lda SCORELO
        and #$0F
        sta HUD3
        lda TICK
        and #$20
        beq HudSelectedLane
        lda STREAK
        jmp HudIndicator
HudSelectedLane:
        lda SWLANE
        clc
        adc #1
HudIndicator:
        sta HUD4
HudBuild:
        ldy #0
HudBuildRow:
        ldx HUD0
        lda FontBaseLo,x
        clc
        adc HudRows,y
        tax
        lda FontRows,x
        asl
        asl
        asl
        asl
        sta HUDPF0,y
        ldx HUD1
        lda FontBaseLo,x
        clc
        adc HudRows,y
        tax
        lda FontRows,x
        asl
        asl
        asl
        asl
        sta TEMP
        ldx HUD2
        lda FontBaseLo,x
        clc
        adc HudRows,y
        tax
        lda FontRows,x
        ora TEMP
        sta HUDPF1,y
        ldx HUD3
        lda FontBaseLo,x
        clc
        adc HudRows,y
        tax
        lda FontRows,x
        asl
        asl
        asl
        asl
        sta TEMP
        ldx HUD4
        lda FontBaseLo,x
        clc
        adc HudRows,y
        tax
        lda FontRows,x
        ora TEMP
        sta HUDPF2,y
        iny
        cpy #5
        bne HudBuildRow
        rts

DrawHudRow:
        ldx HudDisplayY,y
        lda HUDPF0,x
        sta PF0
        lda HUDPF1,x
        sta PF1
        lda HUDPF2,x
        sta PF2
        lda MODE
        bne HudScoreColor
        lda #$F4
        bne HudColor
HudScoreColor:
        lda MODE
        cmp #1
        bne HudNeutralColor
        lda SWITCH
        beq HudNeutralColor
        lda #$C6
        bne HudColor
HudNeutralColor:
        lda #$0E
HudColor:
        sta COLUPF
        rts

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
        lda #$F4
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
        lda CARS
        beq CargoTarget
        ldx LANE
        jmp CargoPtr
CargoTarget:
        ldx TARGET
CargoPtr:
        lda CargoPtrLo,x
        sta PTR1
        lda CargoPtrHi,x
        sta PTR1H
        ldx HAZARD
        lda HazardStart,x
        sta HAZSTART
        clc
        adc #8
        sta HAZEND
        lda HazardPtrLo,x
        sta PTR2
        lda HazardPtrHi,x
        sta PTR2H
        ; Reset the locomotive at the left edge only at the start of a run.
        lda XPOS
        bne KeepTrainPosition
        lda #0
        sta WSYNC
        REPEAT 13
        nop
        REPEND
        sta RESP0
KeepTrainPosition:
        ; A red ball marks the hazard near the center of the route.
        lda #0
        sta WSYNC
        REPEAT 37
        nop
        REPEND
        sta RESBL
        ; The freight marker sits at the station end. Once collected, P1
        ; keeps its position and shares the locomotive's motion as a wagon.
        lda CARS
        bne WagonMotion
        lda #0
        sta HMP1
        sta WSYNC
        REPEAT 31
        nop
        REPEND
        sta RESP1
        jmp SetTrainMotion
WagonMotion:
        lda WAGSHIFT
        beq FollowTrain
        ; The locomotive runs left-to-right. Nudge the new wagon left once so
        ; it visibly trails the engine instead of overlapping it.
        lda #$80
        sta HMP1
        dec WAGSHIFT
        jmp SetTrainMotion
FollowTrain:
        lda #$F0
        ldx ROUND
        cpx #2
        bcc WagonSpeedReady
        lda #$E0
WagonSpeedReady:
        sta HMP1
SetTrainMotion:
        ; Positive horizontal motion carries the engine across the full board
        ; from the left entry to the station on the right.
        lda #$F0
        ldx ROUND
        cpx #2
        bcc TrainSpeedReady
        lda #$E0
TrainSpeedReady:
        sta HMP0
        lda #0
        sta HMBL
        sta WSYNC
        sta HMOVE
        rts

; One route decision every fixed interval.  Up/down selects the switch branch;
; FIRE arms the next junction.  A successful cargo pickup advances the round.
UpdateGame:
        inc TICK
        lda #11
        sta EXTRALINES
        lda #0
        sta AUDV0
        lda MODE
        cmp #1
        beq GameInput
        lda #16
        sta EXTRALINES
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
        bne AdvanceTrain
        lda #1
        sta LASTFIRE
        lda SWITCH
        eor #1
        sta SWITCH
        lda #$0C
        sta AUDF0
        lda #8
        sta AUDV0
        jmp AdvanceTrain
FireReleased:
        lda #0
        sta LASTFIRE
AdvanceTrain:
        inc XPOS
        lda ROUND
        cmp #2
        bcc RouteSpeedReady
        inc XPOS
RouteSpeedReady:
        lda XPOS
        cmp #50
        beq SwitchPoint
        cmp #76
        beq HazardPoint
        cmp #110
        beq FreightPoint
        cmp #124
        beq DepotPoint
        cmp #130
        bne RouteNotDone
        jmp EndRoute
RouteNotDone:
        rts
SwitchPoint:
        lda SWITCH
        bne SwitchSelected
        rts
SwitchSelected:
        lda SWLANE
        sta LANE
        lda #0
        sta SWITCH
        lda #$0A
        sta AUDF0
        lda #8
        sta AUDV0
        rts
HazardPoint:
        lda LANE
        cmp HAZARD
        bne HazardSafe
        jmp Crash
HazardSafe:
        rts
FreightPoint:
        lda CARS
        beq FreightEmpty
        rts
FreightEmpty:
        lda LANE
        cmp TARGET
        beq FreightMatch
        rts
FreightMatch:
        lda #1
        sta CARS
        lda #1
        sta WAGSHIFT
        lda #$08
        sta AUDF0
        lda #$0C
        sta AUDV0
        rts
DepotPoint:
        lda CARS
        bne DepotHasCargo
        lda #0
        sta STREAK
        rts
DepotHasCargo:
        lda #0
        sta CARS
        inc STREAK
        lda STREAK
        cmp #5
        bcc KeepStreak
        lda #4
        sta STREAK
KeepStreak:
        lda #$05
        ldx STREAK
        cpx #1
        beq SetDeliveryPoints
        lda #$0A
SetDeliveryPoints:
        sta TEMP
        clc
        lda SCORELO
        adc TEMP
        sta SCORELO
        and #$0F
        cmp #$0A
        bcc ScoreUnitsOK
        lda SCORELO
        clc
        adc #$06
        sta SCORELO
ScoreUnitsOK:
        lda SCORELO
        and #$F0
        cmp #$A0
        bcc ScoreBCDOK
        lda SCORELO
        clc
        adc #$60
        sta SCORELO
        inc SCOREHI
        lda SCOREHI
        and #$0F
        cmp #$0A
        bcc ScoreBCDOK
        lda SCOREHI
        clc
        adc #$06
        sta SCOREHI
ScoreBCDOK:
        lda SCOREHI
        cmp HISCOREHI
        bcc KeepHighScore
        bne SaveHighScore
        lda SCORELO
        cmp HISCORELO
        bcc KeepHighScore
        beq KeepHighScore
SaveHighScore:
        lda SCOREHI
        sta HISCOREHI
        lda SCORELO
        sta HISCORELO
KeepHighScore:
        inc DELIVER
        lda #$04
        sta AUDF0
        lda #$0E
        sta AUDV0
        lda DELIVER
        cmp #4
        bcc ContinueRoute
        lda #0
        sta DELIVER
        inc ROUND
        lda ROUND
        and #3
        tax
        lda #0
        sta $FFF6,x
        lda LIVES
        cmp #5
        bcs ContinueRoute
        inc LIVES
        rts
EndRoute:
        lda #0
        sta XPOS
        sta CARS
        sta WAGSHIFT
        lda LANE
        sta SWLANE
        jsr NextPattern
ContinueRoute:
        rts
Crash:
        dec LIVES
        lda #0
        sta STREAK
        lda #$03
        sta AUDC0
        lda #$04
        sta AUDF0
        lda #$0F
        sta AUDV0
        lda LIVES
        beq GameOver
        lda #0
        sta XPOS
        sta CARS
        sta WAGSHIFT
        lda LANE
        sta SWLANE
        jsr NextPattern
        rts
GameOver:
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
FontBaseLo:
        .byte 0,5,10,15,20,25,30,35,40,45,50,55,60,65,70
HudRows:
        .byte 0,1,2,3,4
HudDisplayY:
        .byte 0,0,1,1,2,2,3,3,4,4
FontRows:
        .byte $07,$05,$05,$05,$07,$02,$06,$02,$02,$07,$07,$01,$07,$04,$07,$07,$01,$07,$01,$07,$05,$05,$07,$01,$01
        .byte $07,$04,$07,$01,$07,$07,$04,$07,$05,$07,$07,$01,$01,$01,$01,$07,$05,$07,$05,$07,$07,$05,$07,$01,$07
        .byte $05,$07,$05,$05,$05,$06,$05,$06,$05,$05,$07,$05,$05,$05,$07,$05,$07,$07,$07,$05,$07,$04,$05,$05,$07
TrackLines:
        ; Filled to exactly 192 scanline entries by the generator below.
        include "src/tracklines.inc"
TrackColors:
        IF BANK = 0
        include "src/trackcolors0.inc"
        ENDIF
        IF BANK = 1
        include "src/trackcolors1.inc"
        ENDIF
        IF BANK = 2
        include "src/trackcolors2.inc"
        ENDIF
        IF BANK = 3
        include "src/trackcolors3.inc"
        ENDIF
TrainPtrLo: .byte <TrainRaster0,<TrainRaster1,<TrainRaster2,<TrainRaster3
TrainPtrHi: .byte >TrainRaster0,>TrainRaster1,>TrainRaster2,>TrainRaster3
CargoPtrLo: .byte <CargoRaster0,<CargoRaster1,<CargoRaster2,<CargoRaster3
CargoPtrHi: .byte >CargoRaster0,>CargoRaster1,>CargoRaster2,>CargoRaster3
HazardStart: .byte 36,78,120,162
HazardPtrLo: .byte <HazardRaster0,<HazardRaster1,<HazardRaster2,<HazardRaster3
HazardPtrHi: .byte >HazardRaster0,>HazardRaster1,>HazardRaster2,>HazardRaster3
        include "src/spriterasters.inc"

        org $FFFC
        .word Reset
        .word Reset

