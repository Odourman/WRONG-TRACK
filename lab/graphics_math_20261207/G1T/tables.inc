        IF BANK = 0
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
RailColorWarning:
        .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$26
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
HudCargoRows:
        sta Hud+3
        ldx Cargo
        lda HudCargo,x
        sta Hud+15
        lsr
        and #$30
        jmp HudCargoEnd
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
RailColorWarningArmed:
        .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$f8,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$26
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
HudCargoEnd:
        sta Hud+17
        lsr
        and #$10
        sta Hud+19
        lda #0
        sta Hud+16
        sta Hud+18
        jmp HudCountersDone
        align 256
Rail0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
Rail1:
        .byte $00,$00,$00,$00,$00,$06,$ff,$99
        .byte $99,$99,$ff,$99,$99,$99,$99,$99
        .byte $f9,$99,$9f,$99,$99,$99,$9f,$90
        .byte $90,$f0,$90,$90,$f0,$90,$90,$90
        .byte $90,$f0,$90,$90,$f0,$90,$ff,$94
        .byte $94,$94,$ff,$00,$00,$00,$00,$00
Rail2:
        .byte $00,$00,$00,$00,$00,$00,$ff,$00
        .byte $00,$00,$ff,$00,$00,$00,$00,$00
        .byte $00,$60,$ff,$96,$96,$90,$ff,$90
        .byte $90,$f0,$90,$90,$90,$90,$f0,$90
        .byte $90,$90,$f0,$00,$00,$00,$ff,$2a
        .byte $2a,$2a,$ff,$51,$51,$51,$51,$27
Rail3:
        .byte $00,$00,$00,$00,$00,$60,$f0,$90
        .byte $90,$90,$f0,$90,$90,$f0,$90,$90
        .byte $90,$90,$f0,$90,$90,$90,$f0,$00
        .byte $00,$00,$00,$00,$00,$00,$f0,$f0
        .byte $90,$00,$f0,$00,$00,$00,$f0,$20
        .byte $20,$20,$f0,$10,$10,$10,$10,$70
CrashRender:
        lda CrashAnim
        beq RenderNormal
        lda CrashX
        sta HeadX
        lda #$35
        sta NUSIZ0
        lda #1
        sta HeadWide
        lda CrashAnim
        cmp #12
        bcc RenderParticles
        lda #>ExplosionA
        sta G0Ptr+1
        lda #<ExplosionA
        bne ExplosionPointer
RenderParticles:
        lda #>ExplosionB
        sta G0Ptr+1
        lda #<ExplosionB
ExplosionPointer:
        sec
        sbc CrashY
        sta G0Ptr
        jmp Position
RenderNormal:
        lda Dest
        sec
        sbc Hist
        jmp RenderActiveContinue
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$f8,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$4a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$f8,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$4a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
CaptureCrash:
        txa
        lsr
        clc
        adc #1
        sta CrashKind
        jsr Coord
        lda ObjX
        sta CrashX
        lda ObjY
        sta CrashY
        lda #24
        sta CrashAnim
        rts
ClearPresentation:
        sta CrashKind
        sta DeliveryFlash
        sta CrashAnim
        rts
MotorAllowed:
        lda CrashAnim
        bne MotorReturn
        lda GameState
        cmp #1
MotorReturn:
        rts
        align 256
Rail4:
        .byte $00,$00,$00,$00,$00,$00,$ff,$f2
        .byte $02,$02,$ff,$02,$02,$03,$02,$02
        .byte $03,$3e,$ff,$02,$02,$02,$ff,$3e
        .byte $02,$03,$02,$02,$03,$0f,$ff,$82
        .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
        .byte $52,$52,$ff,$00,$00,$00,$00,$00
Rail5:
        .byte $00,$00,$00,$00,$00,$00,$03,$02
        .byte $02,$02,$03,$02,$02,$03,$02,$02
        .byte $03,$02,$03,$02,$02,$02,$03,$02
        .byte $02,$03,$02,$02,$03,$02,$03,$02
        .byte $02,$02,$03,$02,$03,$02,$03,$02
        .byte $02,$02,$03,$00,$00,$00,$00,$00
HudLives:
        .byte $00,$10,$30,$70
HudCargo:
        .byte $00,$10,$30,$70
Points:
        .byte $00,$10,$40,$90
RiskPoints:
        .byte $00,$20,$60,$20
RiskHundreds:
        .byte $00,$00,$00,$01
CopyModes:
        .byte $00,$00,$01,$03
GateLimits:
        .byte $80,$80,$78,$74,$70,$68,$64,$5C,$54,$4C
SfxType:
        .byte $00,$04,$04,$04,$08,$06
SfxPitch:
        .byte $00,$04,$00,$0b,$00,$07
BoardBG:
        .byte $00
DigOffset:
        .byte $00,$05,$0a,$0f,$14,$19,$1e,$23,$28,$2d
FontHigh:
        .byte $e0,$a0,$a0,$a0,$e0,$40,$c0,$40,$40,$e0,$c0,$20,$e0,$80,$e0,$c0
        .byte $20,$60,$20,$c0,$a0,$a0,$e0,$20,$20,$e0,$80,$c0,$20,$c0,$60,$80
        .byte $e0,$a0,$e0,$e0,$20,$40,$40,$40,$e0,$a0,$e0,$a0,$e0,$e0,$a0,$e0
        .byte $20,$c0
FontLow:
        .byte $0e,$0a,$0a,$0a,$0e,$04,$0c,$04,$04,$0e,$0c,$02,$0e,$08,$0e,$0c
        .byte $02,$06,$02,$0c,$0a,$0a,$0e,$02,$02,$0e,$08,$0c,$02,$0c,$06,$08
        .byte $0e,$0a,$0e,$0e,$02,$04,$04,$04,$0e,$0a,$0e,$0a,$0e,$0e,$0a,$0e
        .byte $02,$0c
FontRevLow:
        .byte $07,$05,$05,$05,$07,$02,$03,$02,$02,$07,$03,$04,$07,$01,$07,$03
        .byte $04,$06,$04,$03,$05,$05,$07,$04,$04,$07,$01,$03,$04,$03,$06,$01
        .byte $07,$05,$07,$07,$04,$02,$02,$02,$07,$05,$07,$05,$07,$07,$05,$07
        .byte $04,$03
FontRevHigh:
        .byte $70,$50,$50,$50,$70,$20,$30,$20,$20,$70,$30,$40,$70,$10,$70,$30
        .byte $40,$60,$40,$30,$50,$50,$70,$40,$40,$70,$10,$30,$40,$30,$60,$10
        .byte $70,$50,$70,$70,$40,$20,$20,$20,$70,$50,$70,$50,$70,$70,$50,$70
        .byte $40,$30

; Balance experiment: while approaching the risk junction, the signal forecasts
; the entire train's clearance. Elsewhere it reflects the actual gate clock.
; All code is outside the visible kernel; preserves X/Y and all original table addresses.
GateSignalClock:
        lda Dest
        cmp #$55
        bcc CurrentGateClock
        cmp #$59
        bcs CurrentGateClock
        cmp #$58
        bne GateApproach
        lda Bank
        bne CurrentGateClock
GateApproach:
        lda GateLimit
        bmi TrainingGate
        lda #$5E
        sec
        sbc Dest
        asl
        asl
        asl
        sec
        sbc Phase
        clc
        adc Clock
        and #$7F
        clc
        adc #23
        cmp GateLimit
        bcs ForecastClosed
        clc
        adc #8
        cmp GateLimit
        bcs ForecastWarning
TrainingGate:
        lda #0
        rts
ForecastClosed:
        lda GateLimit
        rts
ForecastWarning:
        lda GateWarn
        rts
CurrentGateClock:
        lda Clock
        and #$7F
        rts
ActiveDispatch:
        lda CrashAnim
        beq RunGameTick
        dec CrashAnim
        bne PauseReturn
        lda Lives
        bne PauseReturn
        lda #2
        sta GameState
        sta Bank
        lda #1
        sta FirePrev
PauseReturn:
        rts
RunGameTick:
        inc Clock
        lda DeliveryFlash
        jmp ActiveAfterClock
CrashColor:
        lda CrashAnim
        beq NormalEngineColor
        cmp #19
        bcs BlastYellow
        cmp #12
        bcs BlastOrange
        cmp #5
        bcs BlastRed
        lda #$6C
        rts
BlastRed:
        lda #$4E
        rts
BlastOrange:
        lda #$2c
        rts
BlastYellow:
        lda #$1e
        rts
NormalEngineColor:
        lda EngineColors,x
        rts
EffectDispatch:
        cpx #4
        bne NormalEffect
        lda #8
        sta AUDC1
        lda SfxTimer
        eor #31
        sta AUDF1
        lda SfxTimer
        lsr
        clc
        adc #1
        sta AUDV1
        rts
NormalEffect:
        lda SfxType,x
        jmp EffectStore
        align 256
Shape0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $C4,$EE,$FF,$AA,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
Shape0V:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $18,$3C,$7E,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ExplosionA:
        .byte $24,$5a,$ff,$7e,$24
        ds 47,0
        align 256
Shape1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $7E,$42,$42,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ShapeM:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $02,$02,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00
ExplosionB:
        .byte $81,$24,$42,$18,$81
        ds 40,0
        ENDIF
        IF BANK = 1
Next:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$23,$24,$25,$26,$27,$28,$29,$2a,$2b,$2c,$2d,$2e,$2f,$3f
        .byte $ff,$ff,$22,$ff,$ff,$45,$ff,$ff,$ff,$ff,$ff,$4b,$ff,$ff,$ff,$4f
        .byte $ff,$ff,$32,$ff,$ff,$55,$ff,$ff,$ff,$ff,$ff,$5b,$ff,$ff,$ff,$5f
        .byte $ff,$ff,$42,$ff,$ff,$56,$57,$58,$59,$5a,$5b,$5c,$5d,$5e,$5f,$6f
        .byte $ff,$ff,$52,$ff,$ff,$ff,$ff,$77,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$7f
        .byte $ff,$ff,$62,$ff,$ff,$ff,$ff,$87,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$8f
        .byte $ff,$ff,$72,$ff,$ff,$ff,$ff,$88,$89,$8a,$8b,$8c,$8d,$8e,$8f,$9f
        .byte $ff,$ff,$82,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$af
        .byte $ff,$ff,$92,$a2,$a3,$a4,$a5,$a6,$a7,$a8,$a9,$aa,$ab,$ac,$ad,$ae
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
RailColorWarning:
        .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$26
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
HudCargoRows:
        sta Hud+3
        ldx Cargo
        lda HudCargo,x
        sta Hud+15
        lsr
        and #$30
        jmp HudCargoEnd
        align 256
Alt:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$35,$ff,$ff,$ff,$ff,$ff,$3b,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$67,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
RailColorWarningArmed:
        .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$f8,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$26
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
HudCargoEnd:
        sta Hud+17
        lsr
        and #$10
        sta Hud+19
        lda #0
        sta Hud+16
        sta Hud+18
        jmp HudCountersDone
        align 256
Rail0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
Rail1:
        .byte $00,$00,$00,$00,$00,$01,$ff,$92
        .byte $92,$92,$ff,$92,$92,$f3,$92,$92
        .byte $f2,$92,$93,$92,$92,$f2,$93,$90
        .byte $90,$f0,$90,$90,$f0,$90,$90,$90
        .byte $90,$f0,$90,$90,$f0,$90,$ff,$94
        .byte $94,$94,$ff,$00,$00,$00,$00,$00
Rail2:
        .byte $00,$00,$00,$00,$00,$01,$ff,$02
        .byte $02,$02,$ff,$02,$02,$03,$02,$02
        .byte $02,$1a,$ff,$26,$26,$26,$ff,$24
        .byte $24,$3c,$24,$24,$24,$24,$fc,$a4
        .byte $a4,$24,$fc,$00,$00,$00,$ff,$2a
        .byte $2a,$2a,$ff,$51,$51,$51,$51,$27
Rail3:
        .byte $00,$00,$00,$00,$00,$80,$f0,$40
        .byte $40,$40,$f0,$40,$40,$c0,$40,$40
        .byte $40,$40,$f0,$40,$40,$40,$f0,$00
        .byte $00,$00,$00,$00,$00,$00,$f0,$f0
        .byte $90,$00,$f0,$00,$00,$00,$f0,$20
        .byte $20,$20,$f0,$10,$10,$10,$10,$70
CrashRender:
        lda CrashAnim
        beq RenderNormal
        lda CrashX
        sta HeadX
        lda #$35
        sta NUSIZ0
        lda #1
        sta HeadWide
        lda CrashAnim
        cmp #12
        bcc RenderParticles
        lda #>ExplosionA
        sta G0Ptr+1
        lda #<ExplosionA
        bne ExplosionPointer
RenderParticles:
        lda #>ExplosionB
        sta G0Ptr+1
        lda #<ExplosionB
ExplosionPointer:
        sec
        sbc CrashY
        sta G0Ptr
        jmp Position
RenderNormal:
        lda Dest
        sec
        sbc Hist
        jmp RenderActiveContinue
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$f8,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$4a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$f8,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$4a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
CaptureCrash:
        txa
        lsr
        clc
        adc #1
        sta CrashKind
        jsr Coord
        lda ObjX
        sta CrashX
        lda ObjY
        sta CrashY
        lda #24
        sta CrashAnim
        rts
ClearPresentation:
        sta CrashKind
        sta DeliveryFlash
        sta CrashAnim
        rts
MotorAllowed:
        lda CrashAnim
        bne MotorReturn
        lda GameState
        cmp #1
MotorReturn:
        rts
        align 256
Rail4:
        .byte $00,$00,$00,$00,$00,$80,$ff,$f2
        .byte $42,$42,$ff,$42,$42,$c3,$42,$42
        .byte $43,$7e,$ff,$42,$42,$42,$ff,$3e
        .byte $02,$03,$02,$02,$03,$0f,$ff,$82
        .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
        .byte $52,$52,$ff,$00,$00,$00,$00,$00
Rail5:
        .byte $00,$00,$00,$00,$00,$00,$03,$02
        .byte $02,$02,$03,$02,$02,$03,$02,$02
        .byte $03,$02,$03,$02,$02,$02,$03,$02
        .byte $02,$03,$02,$02,$03,$02,$03,$02
        .byte $02,$02,$03,$02,$03,$02,$03,$02
        .byte $02,$02,$03,$00,$00,$00,$00,$00
HudLives:
        .byte $00,$10,$30,$70
HudCargo:
        .byte $00,$10,$30,$70
Points:
        .byte $00,$10,$40,$90
RiskPoints:
        .byte $00,$20,$60,$20
RiskHundreds:
        .byte $00,$00,$00,$01
CopyModes:
        .byte $00,$00,$01,$03
GateLimits:
        .byte $80,$80,$78,$74,$70,$68,$64,$5C,$54,$4C
SfxType:
        .byte $00,$04,$04,$04,$08,$06
SfxPitch:
        .byte $00,$04,$00,$0b,$00,$07
BoardBG:
        .byte $20
DigOffset:
        .byte $00,$05,$0a,$0f,$14,$19,$1e,$23,$28,$2d
FontHigh:
        .byte $e0,$a0,$a0,$a0,$e0,$40,$c0,$40,$40,$e0,$c0,$20,$e0,$80,$e0,$c0
        .byte $20,$60,$20,$c0,$a0,$a0,$e0,$20,$20,$e0,$80,$c0,$20,$c0,$60,$80
        .byte $e0,$a0,$e0,$e0,$20,$40,$40,$40,$e0,$a0,$e0,$a0,$e0,$e0,$a0,$e0
        .byte $20,$c0
FontLow:
        .byte $0e,$0a,$0a,$0a,$0e,$04,$0c,$04,$04,$0e,$0c,$02,$0e,$08,$0e,$0c
        .byte $02,$06,$02,$0c,$0a,$0a,$0e,$02,$02,$0e,$08,$0c,$02,$0c,$06,$08
        .byte $0e,$0a,$0e,$0e,$02,$04,$04,$04,$0e,$0a,$0e,$0a,$0e,$0e,$0a,$0e
        .byte $02,$0c
FontRevLow:
        .byte $07,$05,$05,$05,$07,$02,$03,$02,$02,$07,$03,$04,$07,$01,$07,$03
        .byte $04,$06,$04,$03,$05,$05,$07,$04,$04,$07,$01,$03,$04,$03,$06,$01
        .byte $07,$05,$07,$07,$04,$02,$02,$02,$07,$05,$07,$05,$07,$07,$05,$07
        .byte $04,$03
FontRevHigh:
        .byte $70,$50,$50,$50,$70,$20,$30,$20,$20,$70,$30,$40,$70,$10,$70,$30
        .byte $40,$60,$40,$30,$50,$50,$70,$40,$40,$70,$10,$30,$40,$30,$60,$10
        .byte $70,$50,$70,$70,$40,$20,$20,$20,$70,$50,$70,$50,$70,$70,$50,$70
        .byte $40,$30

; Balance experiment: while approaching the risk junction, the signal forecasts
; the entire train's clearance. Elsewhere it reflects the actual gate clock.
; All code is outside the visible kernel; preserves X/Y and all original table addresses.
GateSignalClock:
        lda Dest
        cmp #$55
        bcc CurrentGateClock
        cmp #$59
        bcs CurrentGateClock
        cmp #$58
        bne GateApproach
        lda Bank
        bne CurrentGateClock
GateApproach:
        lda GateLimit
        bmi TrainingGate
        lda #$5E
        sec
        sbc Dest
        asl
        asl
        asl
        sec
        sbc Phase
        clc
        adc Clock
        and #$7F
        clc
        adc #23
        cmp GateLimit
        bcs ForecastClosed
        clc
        adc #8
        cmp GateLimit
        bcs ForecastWarning
TrainingGate:
        lda #0
        rts
ForecastClosed:
        lda GateLimit
        rts
ForecastWarning:
        lda GateWarn
        rts
CurrentGateClock:
        lda Clock
        and #$7F
        rts
ActiveDispatch:
        lda CrashAnim
        beq RunGameTick
        dec CrashAnim
        bne PauseReturn
        lda Lives
        bne PauseReturn
        lda #2
        sta GameState
        sta Bank
        lda #1
        sta FirePrev
PauseReturn:
        rts
RunGameTick:
        inc Clock
        lda DeliveryFlash
        jmp ActiveAfterClock
CrashColor:
        lda CrashAnim
        beq NormalEngineColor
        cmp #19
        bcs BlastYellow
        cmp #12
        bcs BlastOrange
        cmp #5
        bcs BlastRed
        lda #$6C
        rts
BlastRed:
        lda #$4E
        rts
BlastOrange:
        lda #$2c
        rts
BlastYellow:
        lda #$1e
        rts
NormalEngineColor:
        lda EngineColors,x
        rts
EffectDispatch:
        cpx #4
        bne NormalEffect
        lda #8
        sta AUDC1
        lda SfxTimer
        eor #31
        sta AUDF1
        lda SfxTimer
        lsr
        clc
        adc #1
        sta AUDV1
        rts
NormalEffect:
        lda SfxType,x
        jmp EffectStore
        align 256
Shape0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $C4,$EE,$FF,$AA,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
Shape0V:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $18,$3C,$7E,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ExplosionA:
        .byte $24,$5a,$ff,$7e,$24
        ds 47,0
        align 256
Shape1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $7E,$42,$42,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ShapeM:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $02,$02,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00
ExplosionB:
        .byte $81,$24,$42,$18,$81
        ds 40,0
        ENDIF
        IF BANK = 2
Next:
ResultStart:
        ldx #4
ResultStartLine:
        sta WSYNC
        lda RailColor,y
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
        dex
        bne ResultStartLine
        iny
        cpy #18
        bne ResultStart
ResultScore:
        ldx #4
ResultScoreLine:
        sta WSYNC
        lda #$1e
        sta COLUPF
        lda #0
        sta PF0
        sta PF1
        lda Hud-18,y
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        lda Hud-13,y
        sta PF0
        lda Hud-8,y
        sta PF1
        lda #0
        sta PF2
        dex
        bne ResultScoreLine
        iny
        cpy #23
        bne ResultScore
ResultMiddle:
        ldx #4
ResultMiddleLine:
        sta WSYNC
        lda RailColor,y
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
        dex
        bne ResultMiddleLine
        iny
        cpy #34
        bne ResultMiddle
ResultBest:
        ldx #4
ResultBestLine:
        sta WSYNC
        lda #$2e
        sta COLUPF
        lda #0
        sta PF0
        sta PF1
        lda Hud-19,y
        sta PF2
        nop
        nop
        nop
        nop
        nop
        nop
        lda Hud-14,y
        sta PF0
        lda Hud-9,y
        sta PF1
        lda #0
        sta PF2
        dex
        bne ResultBestLine
        iny
        cpy #39
        bne ResultBest
ResultEnd:
        ldx #4
ResultEndLine:
        sta WSYNC
        lda RailColor,y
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
        dex
        bne ResultEndLine
        iny
        cpy #48
        bne ResultEnd
        jmp VisibleEnd
RailColorWarning = RailColor
        align 256
Alt:
PrepareResult:
        lda ScoreHi
        ldx Score
        ldy #0
        jsr ResultMake
        lda HighHi
        ldx HighLo
        ldy #15
        jsr ResultMake
        jmp Render
ResultMake:
        sta HudTmp
        stx HudReverse
        sty Row
        tya
        clc
        adc #5
        sta Tmp
        lda HudTmp
        lsr
        lsr
        lsr
        lsr
        tax
        lda DigOffset,x
        sta HudA
        lda HudTmp
        and #$0f
        tax
        lda DigOffset,x
        sta HudB
        lda HudReverse
        lsr
        lsr
        lsr
        lsr
        tax
        lda DigOffset,x
        sta HudTmp
        lda HudReverse
        and #$0f
        tax
        lda DigOffset,x
        sta HudReverse
        ldx Row
ResultGlyphLoop:
        ldy HudA
        lda FontRevLow,y
        ldy HudB
        ora FontRevHigh,y
        sta Hud,x
        ldy HudTmp
        lda FontRevHigh,y
        sta Hud+5,x
        ldy HudReverse
        lda FontHigh,y
        sta Hud+10,x
        inc HudA
        inc HudB
        inc HudTmp
        inc HudReverse
        inx
        cpx Tmp
        bne ResultGlyphLoop
        rts
RailColorWarningArmed = RailColor
HudCargoRows:
        sta Hud+3
        ldx Cargo
        lda HudCargo,x
        sta Hud+15
        lsr
        and #$30
        jmp HudCargoEnd
HudCargoEnd:
        sta Hud+17
        lsr
        and #$10
        sta Hud+19
        lda #0
        sta Hud+16
        sta Hud+18
        jmp HudCountersDone
        align 256
Rail0:
        .byte $00,$00,$c0,$40,$40,$40,$c0,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
Rail1:
        .byte $00,$00,$92,$2b,$bb,$aa,$aa,$00
        .byte $00,$00,$00,$03,$02,$03,$00,$03
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$ee,$84,$c4,$84,$8e,$00
Rail2:
        .byte $00,$00,$1d,$05,$0d,$05,$1d,$00
        .byte $00,$00,$00,$dd,$44,$45,$45,$dd
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$73,$15,$33,$15,$73
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$73,$15,$33,$15,$75,$00
Rail3:
        .byte $00,$00,$c0,$40,$40,$40,$c0,$00
        .byte $00,$00,$00,$d0,$50,$d0,$50,$50
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$70,$10,$70,$40,$70
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$20,$00,$20,$00,$00
CrashRender:
        lda CrashAnim
        beq RenderNormal
        lda CrashX
        sta HeadX
        lda #$35
        sta NUSIZ0
        lda #1
        sta HeadWide
        lda CrashAnim
        cmp #12
        bcc RenderParticles
        lda #>ExplosionA
        sta G0Ptr+1
        lda #<ExplosionA
        bne ExplosionPointer
RenderParticles:
        lda #>ExplosionB
        sta G0Ptr+1
        lda #<ExplosionB
ExplosionPointer:
        sec
        sbc CrashY
        sta G0Ptr
        jmp Position
RenderNormal:
        lda Dest
        sec
        sbc Hist
        jmp RenderActiveContinue
        align 256
RailColor:
        .byte $0e,$0e,$48,$48,$48,$48,$48,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0c,$0c,$0c,$0c,$0c,$0e
RailColorArmed:
        .byte $0e,$0e,$48,$48,$48,$48,$48,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0c,$0c,$0c,$0c,$0c,$0e
RailColorClosed:
        .byte $0e,$0e,$48,$48,$48,$48,$48,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0c,$0c,$0c,$0c,$0c,$0e
RailColorClosedArmed:
        .byte $0e,$0e,$48,$48,$48,$48,$48,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0e,$0e,$0e,$0e,$0e,$0e
        .byte $0e,$0e,$0c,$0c,$0c,$0c,$0c,$0e
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
CaptureCrash:
        txa
        lsr
        clc
        adc #1
        sta CrashKind
        jsr Coord
        lda ObjX
        sta CrashX
        lda ObjY
        sta CrashY
        lda #24
        sta CrashAnim
        rts
ClearPresentation:
        sta CrashKind
        sta DeliveryFlash
        sta CrashAnim
        rts
MotorAllowed:
        lda CrashAnim
        bne MotorReturn
        lda GameState
        cmp #1
MotorReturn:
        rts
        align 256
Rail4:
        .byte $00,$00,$ab,$aa,$ab,$aa,$93,$00
        .byte $00,$00,$00,$38,$a0,$30,$a0,$b8
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$e0,$40,$40,$40,$40
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$0e,$08,$0a,$0a,$0e,$00
Rail5:
        .byte $00,$00,$0d,$14,$0c,$14,$15,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$07,$05,$05,$05,$07,$00
HudLives:
        .byte $00,$10,$30,$70
HudCargo:
        .byte $00,$10,$30,$70
Points:
        .byte $00,$10,$40,$90
RiskPoints:
        .byte $00,$20,$60,$20
RiskHundreds:
        .byte $00,$00,$00,$01
CopyModes:
        .byte $00,$00,$01,$03
GateLimits:
        .byte $80,$80,$78,$74,$70,$68,$64,$5C,$54,$4C
SfxType:
        .byte $00,$04,$04,$04,$08,$06
SfxPitch:
        .byte $00,$04,$00,$0b,$00,$07
BoardBG:
        .byte $C2
DigOffset:
        .byte $00,$05,$0a,$0f,$14,$19,$1e,$23,$28,$2d
FontHigh:
        .byte $e0,$a0,$a0,$a0,$e0,$40,$c0,$40,$40,$e0,$c0,$20,$e0,$80,$e0,$c0
        .byte $20,$60,$20,$c0,$a0,$a0,$e0,$20,$20,$e0,$80,$c0,$20,$c0,$60,$80
        .byte $e0,$a0,$e0,$e0,$20,$40,$40,$40,$e0,$a0,$e0,$a0,$e0,$e0,$a0,$e0
        .byte $20,$c0
FontLow:
        .byte $0e,$0a,$0a,$0a,$0e,$04,$0c,$04,$04,$0e,$0c,$02,$0e,$08,$0e,$0c
        .byte $02,$06,$02,$0c,$0a,$0a,$0e,$02,$02,$0e,$08,$0c,$02,$0c,$06,$08
        .byte $0e,$0a,$0e,$0e,$02,$04,$04,$04,$0e,$0a,$0e,$0a,$0e,$0e,$0a,$0e
        .byte $02,$0c
FontRevLow:
        .byte $07,$05,$05,$05,$07,$02,$03,$02,$02,$07,$03,$04,$07,$01,$07,$03
        .byte $04,$06,$04,$03,$05,$05,$07,$04,$04,$07,$01,$03,$04,$03,$06,$01
        .byte $07,$05,$07,$07,$04,$02,$02,$02,$07,$05,$07,$05,$07,$07,$05,$07
        .byte $04,$03
FontRevHigh:
        .byte $70,$50,$50,$50,$70,$20,$30,$20,$20,$70,$30,$40,$70,$10,$70,$30
        .byte $40,$60,$40,$30,$50,$50,$70,$40,$40,$70,$10,$30,$40,$30,$60,$10
        .byte $70,$50,$70,$70,$40,$20,$20,$20,$70,$50,$70,$50,$70,$70,$50,$70
        .byte $40,$30

; Balance experiment: while approaching the risk junction, the signal forecasts
; the entire train's clearance. Elsewhere it reflects the actual gate clock.
; All code is outside the visible kernel; preserves X/Y and all original table addresses.
GateSignalClock:
        lda Dest
        cmp #$55
        bcc CurrentGateClock
        cmp #$59
        bcs CurrentGateClock
        cmp #$58
        bne GateApproach
        lda Bank
        bne CurrentGateClock
GateApproach:
        lda GateLimit
        bmi TrainingGate
        lda #$5E
        sec
        sbc Dest
        asl
        asl
        asl
        sec
        sbc Phase
        clc
        adc Clock
        and #$7F
        clc
        adc #23
        cmp GateLimit
        bcs ForecastClosed
        clc
        adc #8
        cmp GateLimit
        bcs ForecastWarning
TrainingGate:
        lda #0
        rts
ForecastClosed:
        lda GateLimit
        rts
ForecastWarning:
        lda GateWarn
        rts
CurrentGateClock:
        lda Clock
        and #$7F
        rts
ActiveDispatch:
        lda CrashAnim
        beq RunGameTick
        dec CrashAnim
        bne PauseReturn
        lda Lives
        bne PauseReturn
        lda #2
        sta GameState
        sta Bank
        lda #1
        sta FirePrev
PauseReturn:
        rts
RunGameTick:
        inc Clock
        lda DeliveryFlash
        jmp ActiveAfterClock
CrashColor:
        lda CrashAnim
        beq NormalEngineColor
        cmp #19
        bcs BlastYellow
        cmp #12
        bcs BlastOrange
        cmp #5
        bcs BlastRed
        lda #$6C
        rts
BlastRed:
        lda #$4E
        rts
BlastOrange:
        lda #$2c
        rts
BlastYellow:
        lda #$1e
        rts
NormalEngineColor:
        lda EngineColors,x
        rts
EffectDispatch:
        cpx #4
        bne NormalEffect
        lda #8
        sta AUDC1
        lda SfxTimer
        eor #31
        sta AUDF1
        lda SfxTimer
        lsr
        clc
        adc #1
        sta AUDV1
        rts
NormalEffect:
        lda SfxType,x
        jmp EffectStore
        align 256
Shape0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $C4,$EE,$FF,$AA,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
Shape0V:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $18,$3C,$7E,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ExplosionA:
        .byte $24,$5a,$ff,$7e,$24
        ds 47,0
        align 256
Shape1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $7E,$42,$42,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ShapeM:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $02,$02,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00
ExplosionB:
        .byte $81,$24,$42,$18,$81
        ds 40,0
        ENDIF
        IF BANK = 3
Next:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$23,$24,$25,$26,$27,$28,$29,$2a,$2b,$2c,$2d,$2e,$2f,$3f
        .byte $ff,$ff,$22,$ff,$ff,$45,$ff,$ff,$ff,$ff,$ff,$4b,$ff,$ff,$ff,$4f
        .byte $ff,$ff,$32,$ff,$ff,$55,$ff,$ff,$ff,$ff,$ff,$5b,$ff,$ff,$ff,$5f
        .byte $ff,$ff,$42,$ff,$ff,$56,$57,$58,$59,$5a,$5b,$5c,$5d,$5e,$5f,$6f
        .byte $ff,$ff,$52,$ff,$ff,$ff,$ff,$77,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$7f
        .byte $ff,$ff,$62,$ff,$ff,$ff,$ff,$87,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$8f
        .byte $ff,$ff,$72,$ff,$ff,$ff,$ff,$88,$89,$8a,$8b,$8c,$8d,$8e,$8f,$9f
        .byte $ff,$ff,$82,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$af
        .byte $ff,$ff,$92,$a2,$a3,$a4,$a5,$a6,$a7,$a8,$a9,$aa,$ab,$ac,$ad,$ae
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
RailColorWarning:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$ce,$ce,$ce,$ce,$ce,$08,$ce,$ce,$ce,$ce,$ce,$08,$8e,$8e
        .byte $8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e,$08,$0e,$0e,$0e,$0e,$0e,$08
HudCargoRows:
        sta Hud+3
        ldx Cargo
        lda HudCargo,x
        sta Hud+15
        lsr
        and #$30
        jmp HudCargoEnd
        align 256
Alt:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$35,$ff,$ff,$ff,$ff,$ff,$3b,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$67,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
RailColorWarningArmed:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$ce,$ce,$ce,$ce,$ce,$08,$ce,$ce,$ce,$ce,$ce,$08,$8e,$8e
        .byte $8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e,$08,$0e,$0e,$0e,$0e,$0e,$08
HudCargoEnd:
        sta Hud+17
        lsr
        and #$10
        sta Hud+19
        lda #0
        sta Hud+16
        sta Hud+18
        jmp HudCountersDone
        align 256
Rail0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$c0,$40,$40,$40
        .byte $c0,$00,$c0,$40,$c0,$40,$40,$00
Rail1:
        .byte $00,$00,$00,$00,$00,$00,$09,$09
        .byte $09,$0f,$06,$00,$7b,$32,$33,$32
        .byte $32,$00,$ee,$88,$ac,$a8,$ee,$00
        .byte $33,$2a,$2b,$2a,$33,$00,$2b,$2a
        .byte $2b,$2a,$3a,$00,$3a,$aa,$ab,$ab
        .byte $3a,$00,$bb,$12,$13,$12,$3a,$00
Rail2:
        .byte $00,$00,$00,$00,$00,$00,$8e,$52
        .byte $4e,$4a,$92,$00,$31,$4a,$79,$49
        .byte $4a,$00,$07,$02,$02,$02,$02,$00
        .byte $c5,$84,$84,$84,$dd,$00,$40,$c1
        .byte $c0,$40,$40,$00,$15,$1d,$1d,$1d
        .byte $15,$00,$1c,$05,$0c,$05,$1d,$00
Rail3:
        .byte $00,$00,$00,$00,$00,$00,$90,$a0
        .byte $a0,$a0,$90,$00,$e0,$10,$10,$10
        .byte $e0,$00,$70,$10,$10,$10,$70,$00
        .byte $50,$40,$40,$40,$90,$00,$90,$50
        .byte $d0,$50,$50,$00,$c0,$80,$80,$80
        .byte $80,$00,$c0,$40,$c0,$40,$40,$00
CrashRender:
        lda CrashAnim
        beq RenderNormal
        lda CrashX
        sta HeadX
        lda #$35
        sta NUSIZ0
        lda #1
        sta HeadWide
        lda CrashAnim
        cmp #12
        bcc RenderParticles
        lda #>ExplosionA
        sta G0Ptr+1
        lda #<ExplosionA
        bne ExplosionPointer
RenderParticles:
        lda #>ExplosionB
        sta G0Ptr+1
        lda #<ExplosionB
ExplosionPointer:
        sec
        sbc CrashY
        sta G0Ptr
        jmp Position
RenderNormal:
        lda Dest
        sec
        sbc Hist
        jmp RenderActiveContinue
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$ce,$ce,$ce,$ce,$ce,$08,$ce,$ce,$ce,$ce,$ce,$08,$8e,$8e
        .byte $8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e,$08,$0e,$0e,$0e,$0e,$0e,$08
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$ce,$ce,$ce,$ce,$ce,$08,$ce,$ce,$ce,$ce,$ce,$08,$8e,$8e
        .byte $8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e,$08,$0e,$0e,$0e,$0e,$0e,$08
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$ce,$ce,$ce,$ce,$ce,$08,$ce,$ce,$ce,$ce,$ce,$08,$8e,$8e
        .byte $8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e,$08,$0e,$0e,$0e,$0e,$0e,$08
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$ce,$ce,$ce,$ce,$ce,$08,$ce,$ce,$ce,$ce,$ce,$08,$8e,$8e
        .byte $8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e,$08,$0e,$0e,$0e,$0e,$0e,$08
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
CaptureCrash:
        txa
        lsr
        clc
        adc #1
        sta CrashKind
        jsr Coord
        lda ObjX
        sta CrashX
        lda ObjY
        sta CrashY
        lda #24
        sta CrashAnim
        rts
ClearPresentation:
        sta CrashKind
        sta DeliveryFlash
        sta CrashAnim
        rts
MotorAllowed:
        lda CrashAnim
        bne MotorReturn
        lda GameState
        cmp #1
MotorReturn:
        rts
        align 256
Rail4:
        .byte $00,$00,$00,$00,$00,$00,$27,$a8
        .byte $6b,$29,$27,$00,$49,$51,$61,$50
        .byte $49,$00,$4c,$aa,$ec,$aa,$aa,$00
        .byte $bb,$a2,$b3,$a2,$3a,$00,$3a,$93
        .byte $93,$93,$ba,$00,$ab,$2a,$2b,$2a
        .byte $3a,$00,$21,$a2,$23,$22,$3a,$00
Rail5:
        .byte $00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$01,$01,$01,$00
        .byte $01,$00,$07,$01,$07,$04,$07,$00
        .byte $00,$01,$00,$01,$01,$00,$01,$01
        .byte $01,$01,$01,$00,$14,$1d,$1c,$1d
        .byte $15,$00,$14,$15,$09,$09,$09,$00
HudLives:
        .byte $00,$10,$30,$70
HudCargo:
        .byte $00,$10,$30,$70
Points:
        .byte $00,$10,$40,$90
RiskPoints:
        .byte $00,$20,$60,$20
RiskHundreds:
        .byte $00,$00,$00,$01
CopyModes:
        .byte $00,$00,$01,$03
GateLimits:
        .byte $80,$80,$78,$74,$70,$68,$64,$5C,$54,$4C
SfxType:
        .byte $00,$04,$04,$04,$08,$06
SfxPitch:
        .byte $00,$04,$00,$0b,$00,$07
BoardBG:
        .byte $42
DigOffset:
        .byte $00,$05,$0a,$0f,$14,$19,$1e,$23,$28,$2d
FontHigh:
        .byte $e0,$a0,$a0,$a0,$e0,$40,$c0,$40,$40,$e0,$c0,$20,$e0,$80,$e0,$c0
        .byte $20,$60,$20,$c0,$a0,$a0,$e0,$20,$20,$e0,$80,$c0,$20,$c0,$60,$80
        .byte $e0,$a0,$e0,$e0,$20,$40,$40,$40,$e0,$a0,$e0,$a0,$e0,$e0,$a0,$e0
        .byte $20,$c0
FontLow:
        .byte $0e,$0a,$0a,$0a,$0e,$04,$0c,$04,$04,$0e,$0c,$02,$0e,$08,$0e,$0c
        .byte $02,$06,$02,$0c,$0a,$0a,$0e,$02,$02,$0e,$08,$0c,$02,$0c,$06,$08
        .byte $0e,$0a,$0e,$0e,$02,$04,$04,$04,$0e,$0a,$0e,$0a,$0e,$0e,$0a,$0e
        .byte $02,$0c
FontRevLow:
        .byte $07,$05,$05,$05,$07,$02,$03,$02,$02,$07,$03,$04,$07,$01,$07,$03
        .byte $04,$06,$04,$03,$05,$05,$07,$04,$04,$07,$01,$03,$04,$03,$06,$01
        .byte $07,$05,$07,$07,$04,$02,$02,$02,$07,$05,$07,$05,$07,$07,$05,$07
        .byte $04,$03
FontRevHigh:
        .byte $70,$50,$50,$50,$70,$20,$30,$20,$20,$70,$30,$40,$70,$10,$70,$30
        .byte $40,$60,$40,$30,$50,$50,$70,$40,$40,$70,$10,$30,$40,$30,$60,$10
        .byte $70,$50,$70,$70,$40,$20,$20,$20,$70,$50,$70,$50,$70,$70,$50,$70
        .byte $40,$30

; Balance experiment: while approaching the risk junction, the signal forecasts
; the entire train's clearance. Elsewhere it reflects the actual gate clock.
; All code is outside the visible kernel; preserves X/Y and all original table addresses.
GateSignalClock:
        lda Dest
        cmp #$55
        bcc CurrentGateClock
        cmp #$59
        bcs CurrentGateClock
        cmp #$58
        bne GateApproach
        lda Bank
        bne CurrentGateClock
GateApproach:
        lda GateLimit
        bmi TrainingGate
        lda #$5E
        sec
        sbc Dest
        asl
        asl
        asl
        sec
        sbc Phase
        clc
        adc Clock
        and #$7F
        clc
        adc #23
        cmp GateLimit
        bcs ForecastClosed
        clc
        adc #8
        cmp GateLimit
        bcs ForecastWarning
TrainingGate:
        lda #0
        rts
ForecastClosed:
        lda GateLimit
        rts
ForecastWarning:
        lda GateWarn
        rts
CurrentGateClock:
        lda Clock
        and #$7F
        rts
ActiveDispatch:
        lda CrashAnim
        beq RunGameTick
        dec CrashAnim
        bne PauseReturn
        lda Lives
        bne PauseReturn
        lda #2
        sta GameState
        sta Bank
        lda #1
        sta FirePrev
PauseReturn:
        rts
RunGameTick:
        inc Clock
        lda DeliveryFlash
        jmp ActiveAfterClock
CrashColor:
        lda CrashAnim
        beq NormalEngineColor
        cmp #19
        bcs BlastYellow
        cmp #12
        bcs BlastOrange
        cmp #5
        bcs BlastRed
        lda #$6C
        rts
BlastRed:
        lda #$4E
        rts
BlastOrange:
        lda #$2c
        rts
BlastYellow:
        lda #$1e
        rts
NormalEngineColor:
        lda EngineColors,x
        rts
EffectDispatch:
        cpx #4
        bne NormalEffect
        lda #8
        sta AUDC1
        lda SfxTimer
        eor #31
        sta AUDF1
        lda SfxTimer
        lsr
        clc
        adc #1
        sta AUDV1
        rts
NormalEffect:
        lda SfxType,x
        jmp EffectStore
        align 256
Shape0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $C4,$EE,$FF,$AA,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
Shape0V:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $18,$3C,$7E,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ExplosionA:
        .byte $24,$5a,$ff,$7e,$24
        ds 47,0
        align 256
Shape1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $7E,$42,$42,$5A,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00
ShapeM:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $02,$02,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00
ExplosionB:
        .byte $81,$24,$42,$18,$81
        ds 40,0
        ENDIF
