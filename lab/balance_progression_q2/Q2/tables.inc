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
        .byte $08,$08,$08,$08,$08,$8a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$2a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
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
        .byte $08,$08,$08,$08,$08,$1a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$2a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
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
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$8a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$1a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$8a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$46
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$1a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$46
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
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

; Contract experiment: first two levels count deliveries; afterwards load size
; plus one for risk advances a level-specific credit quota. Compare before RTS.
ContractCredit:
        lda Level
        cmp #3
        bcc CreditOne
        lda Cargo
        clc
        adc RiskAward
        bne AddCredit
CreditOne:
        lda #1
AddCredit:
        clc
        adc Delivered
        sta Delivered
        lda #0
        sta Cargo
        ldx Level
        lda Delivered
        cmp ContractQuota,x
        rts
ContractQuota:
        .byte 3,3,3,5,5,6,7,8,9,10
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
        .byte $08,$08,$08,$08,$08,$8a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$2a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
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
        .byte $08,$08,$08,$08,$08,$1a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$2a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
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
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$8a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$1a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$8a
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$8a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$46
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$1a,$08,$46,$08,$08,$08,$08,$08,$08,$08,$08
        .byte $08,$1a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$46
        .byte $08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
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

; Contract experiment: first two levels count deliveries; afterwards load size
; plus one for risk advances a level-specific credit quota. Compare before RTS.
ContractCredit:
        lda Level
        cmp #3
        bcc CreditOne
        lda Cargo
        clc
        adc RiskAward
        bne AddCredit
CreditOne:
        lda #1
AddCredit:
        clc
        adc Delivered
        sta Delivered
        lda #0
        sta Cargo
        ldx Level
        lda Delivered
        cmp ContractQuota,x
        rts
ContractQuota:
        .byte 3,3,3,5,5,6,7,8,9,10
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
        ENDIF
        IF BANK = 2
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
        .byte $08,$08,$08,$08,$08,$08,$08,$08,$46,$46,$46,$46,$46,$08,$08,$46
        .byte $46,$46,$46,$46,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$08,$08
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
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
        .byte $08,$08,$08,$08,$08,$08,$08,$08,$46,$46,$46,$46,$46,$08,$08,$46
        .byte $46,$46,$46,$46,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$08,$08
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
        align 256
Rail0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
Rail1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$01,$02,$02,$02,$01,$00,$00,$01
        .byte $02,$02,$02,$01,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$03,$02,$03,$02,$02,$00
Rail2:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$33,$48,$7b,$4a,$4b,$00,$00,$49
        .byte $4a,$4a,$32,$31,$00,$00,$00,$00,$73,$15,$33,$15,$73,$00,$00,$00
        .byte $00,$00,$00,$77,$21,$23,$21,$71,$00,$00,$dc,$85,$8c,$85,$9d,$00
Rail3:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$90,$f0,$f0,$90,$90,$00,$00,$f0
        .byte $10,$70,$10,$f0,$00,$00,$00,$00,$60,$10,$20,$40,$30,$00,$00,$00
        .byte $00,$00,$00,$30,$50,$30,$50,$50,$00,$00,$d0,$40,$c0,$40,$40,$00
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$08,$08,$08,$46,$46,$46,$46,$46,$08,$08,$46
        .byte $46,$46,$46,$46,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$08,$08
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$08,$08,$08,$46,$46,$46,$46,$46,$08,$08,$46
        .byte $46,$46,$46,$46,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$08,$08
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$08,$08,$08,$46,$46,$46,$46,$46,$08,$08,$46
        .byte $46,$46,$46,$46,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$08,$08
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$08,$08,$08,$46,$46,$46,$46,$46,$08,$08,$46
        .byte $46,$46,$46,$46,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$08,$08
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
        align 256
Rail4:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$78,$40,$70,$40,$78,$00,$00,$70
        .byte $48,$70,$50,$48,$00,$00,$00,$00,$e0,$40,$40,$40,$40,$00,$00,$00
        .byte $00,$00,$00,$e0,$80,$c0,$80,$e0,$00,$00,$28,$a8,$10,$90,$90,$00
Rail5:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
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

; Contract experiment: first two levels count deliveries; afterwards load size
; plus one for risk advances a level-specific credit quota. Compare before RTS.
ContractCredit:
        lda Level
        cmp #3
        bcc CreditOne
        lda Cargo
        clc
        adc RiskAward
        bne AddCredit
CreditOne:
        lda #1
AddCredit:
        clc
        adc Delivered
        sta Delivered
        lda #0
        sta Cargo
        ldx Level
        lda Delivered
        cmp ContractQuota,x
        rts
ContractQuota:
        .byte 3,3,3,5,5,6,7,8,9,10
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
        .byte $1a,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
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
        .byte $1a,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
        align 256
Rail0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$c0,$40,$40,$40,$c0
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
Rail1:
        .byte $00,$00,$00,$00,$00,$00,$09,$09,$09,$0f,$06,$00,$7b,$32,$33,$32
        .byte $32,$00,$00,$00,$00,$2b,$2a,$2b,$2a,$3a,$00,$3a,$aa,$aa,$ab,$3a
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$3b,$12,$12,$12,$13,$00
Rail2:
        .byte $00,$00,$00,$00,$00,$00,$8e,$52,$4e,$4a,$92,$00,$31,$4a,$79,$49
        .byte $4a,$00,$00,$00,$00,$40,$c1,$c0,$40,$40,$00,$15,$1d,$1d,$1d,$15
        .byte $00,$00,$00,$77,$21,$23,$21,$71,$00,$00,$c1,$41,$c1,$41,$41,$00
Rail3:
        .byte $00,$00,$00,$00,$00,$00,$90,$a0,$a0,$a0,$90,$00,$e0,$10,$10,$10
        .byte $e0,$00,$00,$00,$00,$90,$50,$d0,$50,$50,$00,$c0,$80,$80,$80,$80
        .byte $00,$00,$00,$30,$50,$30,$50,$50,$00,$00,$40,$50,$40,$40,$c0,$00
        align 256
RailColor:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
RailColorArmed:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
RailColorClosed:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
RailColorClosedArmed:
        .byte $08,$08,$08,$08,$08,$08,$1a,$1a,$1a,$1a,$1a,$08,$1a,$1a,$1a,$1a
        .byte $1a,$08,$08,$08,$08,$8e,$8e,$8e,$8e,$8e,$08,$8e,$8e,$8e,$8e,$8e
        .byte $08,$08,$08,$ce,$ce,$ce,$ce,$ce,$08,$08,$ce,$ce,$ce,$ce,$ce,$08
ColorOffsets:
        .byte <RailColor,<RailColorArmed,<RailColorWarning,<RailColorWarningArmed,<RailColorClosed,<RailColorClosedArmed
ColorHigh:
        .byte >RailColor,>RailColorArmed,>RailColorWarning,>RailColorWarningArmed,>RailColorClosed,>RailColorClosedArmed
        align 256
Rail4:
        .byte $00,$00,$00,$00,$00,$00,$27,$a8,$6b,$29,$27,$00,$49,$51,$61,$50
        .byte $49,$00,$00,$00,$00,$3a,$93,$93,$93,$ba,$00,$ab,$2a,$2b,$2a,$3a
        .byte $00,$00,$00,$e0,$80,$c0,$80,$e0,$00,$00,$12,$2a,$39,$29,$a9,$00
Rail5:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$01,$00
        .byte $01,$00,$00,$00,$00,$01,$01,$01,$01,$01,$00,$14,$1d,$1c,$1d,$15
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$00,$00,$00,$00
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

; Contract experiment: first two levels count deliveries; afterwards load size
; plus one for risk advances a level-specific credit quota. Compare before RTS.
ContractCredit:
        lda Level
        cmp #3
        bcc CreditOne
        lda Cargo
        clc
        adc RiskAward
        bne AddCredit
CreditOne:
        lda #1
AddCredit:
        clc
        adc Delivered
        sta Delivered
        lda #0
        sta Cargo
        ldx Level
        lda Delivered
        cmp ContractQuota,x
        rts
ContractQuota:
        .byte 3,3,3,5,5,6,7,8,9,10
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
        ENDIF
