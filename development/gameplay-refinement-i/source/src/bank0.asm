        processor 6502
        include "palette.inc"
Ends=$80
Left=$93
Right=$a6
Hist0=$b9
Hist1=$be
Joy0=$c3
Joy1=$c4
Phase=$c5
Flags=$c6
Clock=$c7
Seed=$c8
Goods01=$c9
Goods2=$ca
Lives=$cb
Delay=$cc
Score0=$cd
Score1=$cf
FreightClock=$ce       ; 17-frame ticks; former unused high score byte
FreightQueue=$d0       ; outstanding tokens; negative freezes match + encodes winner
HeadX0=$d1
HeadY0=$d2
HeadDir0=$d3
HeadX1=$d4
HeadY1=$d5
HeadDir1=$d6
TouchCount=$d7
EnvCount=$d8
XCoords=$d9
YCoords=$e2
Tmp0=$eb
Tmp1=$ec
Tmp2=$ed
Tmp3=$ee
Row=$d9
Index=$da
Ptr0=$db
Ptr1=$dd
Counter0=$df
Counter1=$e0
From=$e1
Obj=$eb
Mask=$ec
Span=$ed
PosX=$ed
PosY=$ee
Count=$ee
GateSide=$f6              ; 0=A, $20=B; low pointer byte in the gate render
OTimer=$f4
VTimer=$f5
OFlag=$d7
VFlag=$d8
        org $f000
Reset:
MixedPrep:
        lda (Ptr0),y
        sta $02
        sta $1b
        sta $1c
        sta $0f
        lda #$44
        sta $08
        lda Left,x
        lsr
        lsr
        ora #$08
        sta $0e
        lda #$fa
        bit Index
        sta $08
        lda Right,x
        lsr
        ror
        ora #$08
        sta $0e
        lda #$44
        sta $08
        iny
        iny
        sty Row
        dey
        lda #$fa
        sta $08
        lda #0
        sta $02
        sta $1b
        jmp NeutralEvenPost
ResultMenuWait:
        lda $284
        bne ResultMenuWait
        jmp ReadyStart
        org $f045
InitMatch:
        ldx #54
        stx Hist0+4
        dex
        stx Hist0+0
        dex
        stx Hist0+1
        dex
        stx Hist0+2
        dex
        stx Hist0+3
        ldx #84
        stx Hist1+4
        inx
        stx Hist1+0
        inx
        stx Hist1+1
        inx
        stx Hist1+2
        inx
        stx Hist1+3          ; InitialFillBank guaranteed nonempty path sets its own X
        lda Joy0
        and #$80
        sta Joy0
        lda #2
        sta Joy1
        lda Lives
        and #$80
        ora #$4f
        sta Lives
        lda #0
        sta GateSide
        sta Phase
        sta Clock
        sta Delay
        sta FreightClock
        sta FreightQueue
        sta Goods01
        lda #3
        sta Score0
        sta Score1
        lda #$70
        sta Goods2
        lda #$9f
        sta $f4
        lda #$f9
        sta $f5
        jsr InitialFillBank
        lda #0
        sta $f5
        jsr CoordBank
        lda #2
        sta Flags
        jsr MarkBank
        bit Joy0
        bpl ColdInitBridge
        jmp WarmWait
Frame:  lda #2
        sta $01
        sta $00
        sta $02
        lda #$f9
        sta $f7
        sta $02
        sta $02
        lda #0
        sta $00
        lda $282
        and #3
        cmp #3
        beq SelectReleased
        bit Joy0
        bmi SelectDone
        jmp ResultSelectFrame
SelectReleased:
        asl Joy0
        lsr Joy0
SelectDone:
        lda #44
        sta $296
        lda Flags
        bne BuildDirty
        lda Phase
        cmp #16
        beq MaskReady
        lda $f5
        cmp #$40
        bcs MaskReady
        jsr PrepareBank
        jmp MotionLoad
ColdInitBridge: jmp ColdInitDone
BuildDirty:jsr EndsBank
MaskReady:
        jmp MotionBefore
MotionX0:
        ldx #0
        ldy HeadDir0
        jsr CenterX
        ldx #1
        lda HeadX1
        ldy HeadDir1
        jsr CenterX
        sta $02
        sta $2a
        ldx #0
        stx From
        ldy HeadDir0
        lda HeadY0
        jsr ArtPtr
        sta $0b
        ldx #2
        ldy HeadDir1
        lda HeadY1
        jsr ArtPtr
        sta $0c
        lda #>Rail1
        bit Lives
        bvc SetRail
        ldx GateSide
        stx From
        bne SetRail
        lda #>Closed
SetRail:sta From+1
        jmp FairRailHook
ArtPtr: cpy #$80
        bcc ArtActive
        beq ArtHidden
        adc #95              ; CPY #$80 gives C=1 on the active special path
        ldy #4
        bne ArtActive
ArtHidden: lda #14
        ldy #5
ArtActive: asl
        sta Counter0
        lda ArtLo,y
        sec
        sbc Counter0
        sta Ptr0,x
        lda ArtHi,y
        sbc #0
        sta Ptr0+1,x
        lda ArtReflect,y
        rts
        org $f162
Wait:
        lda $284
        bne Wait
        nop                    ; INTIM read already returned zero; preserve timing
        sta $01
HUDTop:
        sta $02
        lda Score0
        sec
        sbc #3
        sta $e9
        lda #0
        sbc #0
        sta $ea
        bcs HPos0
        lda #0
        sec
        sbc $e9
        sta $e9
        lda #0
        sta $ea
HPos0: lda #0
        sta $e3
        sta $e4
        sta $e5
        sta $02
        lda Score1
        sec
        sbc #3
        sta $eb
        lda #0
        sbc #0
        sta $ec
        bcs HPos1
        lda #0
        sec
        sbc $eb
        sta $eb
        lda #0
        sta $ec
HPos1: lda #0
        sta $e6
        sta $e7
        sta $e8
        ldx #16
        sed
HConvert:
        sta $02
        asl $e9
        rol $ea
        lda $e3
        adc $e3
        sta $e3
        lda $e4
        adc $e4
        sta $e4
        rol $e5
        asl $eb
        rol $ec
        lda $e6
        adc $e6
        sta $e6
        lda $e7
        adc $e7
        sta $e7
        rol $e8
        dex
        bne HConvert
        sta $02
        cld
        jmp HUnpack
; Only D3 of REFP is decoded by TIA. Reuse an existing native byte sequence.
ArtReflect = $f49d
ArmSpanFirst:
        stx Tmp3              ; actual first span, HUD revalidates geometry
ArmSpan:
        lda Left,x
        ora Right,x
        bne ArmQuiet
        lda Ends,x
        cmp #100
        bcc ArmMore
ArmKeepRed:
        lda #$44
        sta Counter1
        jmp GateInkMask
ArmMore:
        inx
        bne ArmSpan
ArmQuiet:
        jmp Wait
        org $f200
EvenPre: lda (Ptr0),y
Even:   sta $02
        sta $1b
RegularEvenTail:
        lda (Ptr1),y
        sta $1c
        lda #$94
        sta $08
        lda Closed,y
        sta $0e
        lda Rail2,y
        sta $0f
        lda ($ef),y
        sta $1f            ; constant-cycle physical enable stream
        iny
        sty Row
        tya
        cmp Ends,x
        bne OddPre
        inx
OddPre: lda (Ptr1),y
        sta Counter0
        lda (Ptr0),y
        ldy Counter0
Odd:    sta $02
        sta $1b
        sty $1c
        lda #$fa
        sta $08
        ldy Left,x
        lda P,y
        sta $0e
        lda Q,y
        sta $0f
        ldy Right,x
        lda P,y
        sta $0e
        lda Q,y
        sta.w $000f
        ldy Row
        iny
        cpy Counter1
        beq GateFirst
        cpy #164
        bcc EvenPre
Finish: jmp BottomSync
GateFirst:
        bit $f7
        bpl GateSpecial
GateGeneral:
        jmp GEPre
GateSpecial:
        jmp GateSplitEntry
        org $f269
FinishAfter: sta $02
        lda #2
        sta $01
        lda #0
        sta $1b
        sta $1c
        sta $0e
        sta $0f
        lda #37
        sta $296
        lda FreightQueue
        bpl LiveContinue
FreezeJump:
        jmp Frozen
LiveContinue:
        inc Phase
        ldx Phase
        cpx #5
        beq GateTick         ; close after five visible neutral frames
        cpx #17
        bcc NoCommit
        ldx #0
        stx Phase
        jsr CommitBank
        lda Lives
        and #$30
        beq GateTick
        jsr ReleaseBank
GateTick:jsr GateAdvance
NoCommit:jsr CoordBank
        jsr ContactBank
        jsr UpdateEvents
        lda Phase
        cmp #16
        bne NoSettle
        jsr GoodsBank
NoSettle:bit $285
        bmi Expired
        lda $284
        cmp #6
        bcc NoEarly
        cmp #38
        bcs Expired
        ldx Flags
        beq NoEarly
        inc Flags
        cmp #9
        bcc PartialMark
        inc Flags
PartialMark:jsr MarkBank
        bit $285
        bmi Expired
        lda $284
        cmp #38
        bcc NoEarly
Expired:lda #0
NoEarly: jmp LateNoEarly
Position:
        sta $02
        sec
PosLoop: sbc #15
        bcs PosLoop
        eor #7
        asl
        asl
        asl
        asl
        sta $20,x
        sta $10,x
        rts
        align 256
P:
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$00
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$48,$24,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$08,$2a,$00
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$00
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$aa
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$00
        .byte $00,$80,$20,$a0,$08,$88,$28,$a8,$02,$82,$22,$a2,$0a,$8a,$2a,$00
        .byte $00,$80,$20,$a0,$08,$88,$28,$01,$02,$82,$22,$04,$0a,$10,$40,$aa
        align 256
Q:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
        .byte $04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04,$04
        .byte $05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05,$05
        .byte $10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10
        .byte $11,$11,$11,$11,$11,$11,$11,$11,$11,$11,$11,$11,$11,$11,$11,$11
        .byte $14,$14,$14,$14,$14,$14,$14,$14,$14,$14,$14,$14,$14,$14,$14,$14
        .byte $15,$15,$15,$15,$15,$15,$15,$15,$15,$15,$15,$15,$15,$15,$15,$80
        .byte $40,$40,$40,$40,$40,$40,$40,$40,$40,$40,$40,$40,$40,$40,$40,$40
        .byte $41,$41,$00,$00,$41,$41,$41,$41,$41,$41,$41,$41,$41,$80,$41,$48
        .byte $44,$44,$44,$44,$44,$44,$44,$44,$44,$44,$44,$44,$44,$44,$44,$44
        .byte $45,$45,$45,$45,$45,$45,$45,$45,$45,$45,$45,$45,$45,$45,$45,$20
        .byte $50,$50,$50,$50,$50,$50,$50,$50,$50,$50,$50,$50,$50,$50,$50,$50
        .byte $51,$51,$51,$51,$51,$51,$51,$51,$51,$51,$51,$51,$51,$51,$51,$08
        .byte $54,$54,$54,$54,$54,$54,$54,$54,$54,$54,$54,$54,$54,$54,$54,$02
        .byte $55,$55,$55,$55,$55,$55,$55,$00,$55,$55,$55,$00,$55,$00,$00,$55
        align 256
        org $f500
Rail1:
BandInit:
        lda #90
        bit Lives
        bvc BandReady
        lda #94
BandReady:
        sta Counter1
        jmp EvenPre
ArmInkPrepare:
        lda Counter1
        sta Tmp3
        sta $02
        sta $2a
        rts
FairRailHook:
        jsr FairBank
        jmp BoardInk
        org $f51c
        .byte $80,$00,$00,$00,$95
BallPointerFrame:
        lda $ef
        beq HudGateJumpEarly ; branch displacement $52 retains D1 of old $22
        clc
        ldx #1
        clc
        ldy #$f6
        cmp #77
        beq BallPointerStore
        dey
        cmp #157
        clc
        beq BallPointerStore
        cmp #109
        beq BallPointer109
        ldy #$f7
        bne BallPointerStore
BallPointer109:
        ldy #$f9
        clc
        ldx #$25
BallPointerStore:
        txa
        sta $ef
        sty $f0
BallPointerDone:
        lda $f1
        clc
        jmp BallPose2
        org $f54d
BallHUDExit:
        lda $f0
        cmp #$f4
        beq BallHUDNoBall
BallHUDAligned:
        clc
        jmp HShow1
BallHUDNoBall:
        jmp HudGateWait
        org $f55a
        .byte $08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$8a
        org $f565
GateInkMask:
        lda From+1
        cpy #95              ; ArmProof already selected neutral y91 or closed y95
        beq GateInkStore
        lda #$f6            ; one neutral mask for either persistent GateSide
GateInkStore:
        sta $f7
        jmp Wait
        org $f572
GateLow: .byte 66,0
GateHigh: .byte 72
HudGateWait:
        sta $02
HudGateJumpEarly:
        jmp (HudGateVector)
; Pivot cell stays fixed; the one-line outer arm spans its fifth cell.
GateOuter: .byte $08,$08,$8a,$08,$18,$f8,$18,$08,$08,$08
        org $f584
GateOpenBody:
        clv                  ; pad: keep sampled odd control bits quiescent
        lda GateSide
        eor #$20
        sta GateSide
        lda Lives
        and #$bf
        sta Lives
        rts
        org $f592
        .byte 64,0,74,0
GateHoldBody:
        lda Delay
        sbc #8               ; both gate equality exits guarantee Carry=1
        sta Delay
        rts
        .byte $02,$00,$02,$95,$02,$00
        org $f5a3
LateNoEarly:
        tax                  ; same N/Z, X/Y dead here; D1 matches the old ENABL byte
        beq OverExpired
WaitOver:
        lda $284
        bne WaitOver
OverExpired:
        jmp Frame
        org $f5af
GateSplitEntry:
        sta $02
        bvc OuterBandBranch
NeutralEntry:
        lda (Ptr0),y
        sta $1b
NeutralEvenPost:
        lda (Ptr1),y
        sta $1c
        lda (From),y
        sta $0e
        lda #$94
        sta $08
        lda Rail2,y
        sta $0f
        iny
        tya
        cmp Ends,x
        bne NeutralPre
        inx
NeutralPre:
        cpy #101
        bcs NeutralAfter
        jmp ($f8)             ; transient gate vector; does not alias Ball
NeutralAfter:
        jmp OddPre
OuterBandBranch:
        jmp OuterVisibleBank
        org $f5de
HudGateVector:
        .word HudGateBank
        org $f5e0
ColdPrepare:
        lda #32
        sta $296
        lda Lives
        pha             ; cold title state only, restored before input
        lda Seed
        sta TouchCount
        lsr
        bcc ColdSeed
        eor #$b8
ColdSeed:sta Seed
        lda #$0f
        sta Lives
        jmp InitMatch
        org $f5fa
ArtHi: .byte >ArtE,>ArtS,>ArtE,>ArtN,>ArtBlast,>ArtBlank
        org $f600
Rail2:
LengthSum: .byte 0,1,2,3,1,2,3,4,2,3,4,5,3,4,5,6
ColdAccept:
        sta Lives
        stx Seed
        ; ReadyArt already set COLUBK=0. 15 actual frames, before phase16.
        lda #$ce
        sta Clock
        jmp Frame
        org $f61c
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$aa,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$82,$00,$02,$00,$02,$00,$02,$aa,$80,$80,$00,$c0,$00,$e0,$08
        .byte $f0,$08,$fe,$08,$fe,$08,$b6,$08,$b6,$00,$7e,$00,$7e,$00,$7e,$00
        .byte $ff,$00,$00,$00,$00,$00,$00,$00,$aa,$00,$00,$00,$00,$00,$00,$08
        .byte $00,$08,$00,$08,$00,$08,$00,$08,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
GlyphLow:
        .byte $0e,$0a,$0a,$0a,$0e,$04,$0c,$04,$04,$0e,$0e,$02,$0e,$08,$0e,$0e
        .byte $02,$0e,$02,$0e,$0a,$0a,$0e,$02,$02,$0e,$08,$0e,$02,$0e,$0e,$08
        .byte $0e,$0a,$0e,$0e,$02,$02,$02,$02,$0e,$0a,$0e,$0a,$0e,$0e,$0a,$0e
        .byte $02,$0e
OuterVisibleBank:
        lda $fff9
        .byte 0,0,0,0,0,0,0        ; blank score glyph indices $35..$39 remain zero
        org $f6e0
TitleStartMatch:
        and #$80
        ora #$4f
        jmp ColdAccept
LegacyPens:
        lda #$1e
        ldy #$9c
        jmp LegacyAlign
ArmFind:
        bit $284           ; A=$7e: reject modeled INTIM 0/1 without changing the timer
        bne ArmSeek
        jmp ArmQuiet
ArmSeek:
        tya
        ldx #$ff
ASearch:
        inx
        cmp Ends,x
        bcs ASearch
        jmp ArmSpanFirst
Closed = $f700
        org $f701
BoardInk:
        lda Lives
        and #3
        beq LegacyPens
        lda Lives
        and #12
        beq LegacyPens
        lda #LOCO_RED
        ldy #LOCO_TURQUOISE
InkOut: sta $06
        sty $07
        jmp ArmProof
LegacyAlign:
        nop
        jmp InkOut
        org $f71c
        .byte $00,$02,$00,$02,$00,$02,$00,$02,$55,$00,$00,$00,$80,$00,$00,$00
        .byte $80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00
        .byte $00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00
        .byte $00,$00,$00,$00,$80,$00,$00,$00,$55,$00,$00,$00,$00,$00,$00,$00
        .byte $82,$00,$0c,$0f,$0c,$08,$08,$08,$8a,$00,$00,$00,$00,$00,$82,$00
        .byte $00,$00,$00,$00,$82,$00,$00,$00,$55,$00,$00,$00,$80,$00,$00,$00
        .byte $80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00
        .byte $00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00
        .byte $00,$00,$80,$00,$00,$00,$00,$00
RevHigh:
        .byte $70,$50,$50,$50,$70,$20,$30,$20,$20,$70,$70,$40,$70,$10,$70,$70
        .byte $40,$70,$40,$70,$50,$50,$70,$40,$40,$70,$10,$70,$40,$70,$70,$10
        .byte $70,$50,$70,$70,$40,$40,$40,$40,$70,$50,$70,$50,$70,$70,$50,$70
        .byte $40,$70,$00,$00,$70,$00,$00,$00,$00,$00,$00,$00
        org $f7e0
TitleBankOut: lda $fff9
ArtLo: .byte <ArtE,<ArtS,<ArtE,<ArtN,<ArtBlast,<ArtBlank
        org $f7e9
        jmp ReadyAfterVisible
CenterDeltaL: .byte 2,2,2,6
HudGateBank:
        lda $fff9
FairBank: lda $fff9
        org $f7f7
        ds 9,0                 ; preserve blank sprite-fetch padding
        org $f800
        ds 120,0
ArtE: .byte $e0,$a0,$a4,$a6,$fe,$ff,$ab,$54
        ds 128,0
ArtS: .byte $7f,$b1,$7f,$b0,$70,$bc,$78,$60
        ds 128,0
ArtN: .byte $06,$1e,$3d,$0e,$0d,$fe,$bd,$fe
        ds 128,0
; Move the preceding sprite tables together so each keeps its padding.
; The blast grows four rows in both directions around its render anchor.
        .byte $01,$10,$40,$24
ArtBlast: .byte $09,$62,$3c,$ff,$7e,$18,$66,$81
        .byte $24,$10,$02,$40
ArtBlank:
        ds 136,0
BottomSync:
        sta $02
HUDBottom:
        ; display last rail at y164. DF restored by AudioReturnTail.
        lda #0
        sta $1b
        sta $1c
        sta $1f
        lda #$94
        sta $08
        lda #$55
        sta $0e
        lda #$aa
        sta $0f             ; c26
        jsr AudioBank
        lda #HUD_INK
        sta $08
        ldx #2
        stx $0a
HNext:  sta $02
        stx $01
        ldy $e5
        lda RevHigh,y
        sta $d9
        ldy $ea
        lda GlyphLow,y
        asl
        asl
        asl
        asl
        ldy $ed
        inc $ed
        ora GlyphLow,y
        sta $da
        ldy $ec
        lda RevHigh,y
        lsr
        lsr
        lsr
        lsr
        ldy $e4
        inc $e4
        ora RevHigh,y
        sta $db
        sta $02
        ldy $e3
        lda RevHigh,y
        sta $dc
        ldy $e9
        lda GlyphLow,y
        asl
        asl
        asl
        asl
        ldy $e7
        inc $e7
        ora GlyphLow,y
        sta $dd
        ldy $eb
        lda RevHigh,y
        lsr
        lsr
        lsr
        lsr
        ldy $e6
        inc $e6
        ora RevHigh,y
        sta $de
        ldx #2
HDraw:  sta $02
        lda #0
        sta $01
        lda $d9
        sta $0d
        lda $da
        sta $0e
        lda $db
        sta $0f
        inc $e8,x
        inc $ea,x
        lda $dc
        sta $0d
        lda $dd
        sta $0e
        lda $de
        sta $0f
        cpx #2
        bne HDrawSkip
        inc $e5
        inc $e3
        dex
        bne HDraw
HDrawSkip:
        dec $df
        beq HEnd
        ldx #2
        jmp HNext
HEnd:   ldx #0
        sta $02
        stx $0d
        stx $0e
        stx $0f
        lda #1
        sta $0a
        jmp TickBlasts
DigitBase: .byte 0,5,10,15,20,25,30,35,40,45,50,53
LifeBars: .byte $00,$80,$a0,$a8
ReadyArt:
        lda #0
        sta $09
        sta $0a                 ; one palette colour, two distinct PF halves
        jmp $f7e0
GEPre: lda (Ptr0),y
GEven:   sta $02
GEvenPost:
        sta $1b
        lda (Ptr1),y
        sta $1c
        lda #$94
        sta $08
        lda (From),y
        sta $0e
        lda Rail2,y
        sta $0f
GEvenRows:
        iny
        sty Row
        tya
        cmp Ends,x
        bne GPrepare
        inx
GPrepare: lda ($f6),y        ; same 5 cycles and non-crossing address
        sta Index
        lda (Ptr1),y
        sta Counter0
        lda (Ptr0),y
        ldy Counter0
GateOdd:    sta $02
        sta $1b
        sty $1c
        lda Tmp3
        sta $08
        ldy Left,x
        lda P,y
        ora Index
        sta $0e
        lda Q,y
        sta $0f
        ldy Right,x
        lda P,y
        ora Index
        sta $0e
        lda Q,y
        sta $0f
        ldy Row
        iny
        cpy #100
        bne GEPre
        jmp EvenPre
BallPose0:
        sta $2b
        jmp BallPointerFrame
        org $fbe9
ResultSelectFrame:
        lda FreightQueue
        bpl ResultSelectLive
ResultLeaveForOverscan:
        jmp SelectDone
BallPose2:
        ldx #4
        jmp Position
ResultSelectLive:
        jmp WarmReset
        org $fc00
UpdateEvents:
        lda EnvCount
        bne UEEnv
        lda Delay
        and #$fe
        sta Delay
UEEnv:
        lda #0
        sta Tmp0
        sta Tmp1
        lda Phase
        cmp #16
        bne UEGateTest
        lda Hist0+4
        cmp #53
        beq UEArrival0
        cmp #85
        bne UECheck1
UEArrival0: inc Tmp1
UECheck1:
        lda Hist1+4
        cmp #53
        beq UEArrival1
        cmp #85
        bne UEFresh
UEArrival1: lda Tmp1
        ora #2
        sta Tmp1
        jmp UEFresh
UEGateTest:
        cmp #12
        bne UEContactOnly
        bit Lives
        bvc UEFresh
        ldy GateSide
        lda Hist0+4
        cmp GateLow,y
        beq UEGate0
        cmp GateHigh,y
        bne UEGateCheck1
UEGate0:inc Tmp0
UEGateCheck1:lda Hist1+4
        cmp GateLow,y
        beq UEGate1
        cmp GateHigh,y
        bne UEFresh
UEGate1:inc Tmp0
        inc Tmp0
UEFresh:
        lda Tmp0
        ora Tmp1
        bne UEApply
UEContactOnly: lda TouchCount
        beq UENoEvent
        lda Delay
        and #1
        bne UENoEvent
UEApply:
        jsr RuleBank
        ; Drop absent tails immediately, including full station unload.
        ldx #193
        lda Joy0
        and #$18
        bne UEHide0Second
        stx YCoords
UEHide0Second:
        cmp #$10
        bcs UEHide0Third
        stx YCoords+1
UEHide0Third:
        cmp #$18
        beq UEHide1Start
        stx YCoords+2
UEHide1Start:
        lda Joy1
        and #$18
        bne UEHide1Second
        stx YCoords+3
UEHide1Second:
        cmp #$10
        bcs UEHide1Third
        stx YCoords+4
UEHide1Third:
        cmp #$18
        beq UEChanged
        stx YCoords+5
UEChanged:
        lda #1
        sta Flags
UENoEvent:
UEReturn:
        rts
        org $fc9f
ArmProof:
        lda #$fa
        sta Counter1
        ldy #95
        lda #126
        bit Lives
        bvc ArmFindNeutral
        jmp ArmFind
ArmFindNeutral:
        ldy #91
        jmp ArmFind
MotionBefore:
        jsr PaintBank
MotionLoad:
        lda HeadX0         ; CenterX's CMP establishes carry before its SBCs
        jmp MotionX0
GateHist: .byte Hist0,Hist1
GateWaitMask: .byte $10,$20
        org $fcbf
PureNeutral:
        clv                   ; inner enters at FCC0 and keeps live V=1
        org $fcc0
        org $fcc0
PrepNeutral:
        lda (Ptr0),y
NeutralOddSpecial:
        sta $02
        sta $1b
        lda #$fa
        sta $08
        lda Left,x
        lsr
        ror
        ora (From),y
        sta $0e
        lda #$44
        sta.w $0008           ; one cycle later: protect the last left-hand ochre pixel
        lda #0
        sta $0f
        lda Right,x
        lsr
        ror
        ora (From),y
        sta $0e
        iny
        lda #$fa
        bvs InnerOddReturn
        iny                    ; prime generic odd exit while consuming the same seven pad cycles
        sty Row
        dey                    ; preserve the upcoming even row for its sprite preload
        sta $08
        lda (Ptr0),y
        sta $02
        sta $1b
        jmp NeutralEvenPost
InnerOddReturn:
        nop
        bit Index
        sta $08
        lda #0                 ; outer/inner selector proves no player sprite across y94..96
        jmp GEven             ; y96 resumes before the original WSYNC, then ordinary closed band
        org $fd01
GateAdvance:
        lda Phase
        beq GateClockTick
        lda Delay
        and #$f8
        cmp #$38
        beq GateClose       ; same already checked graph segment
        rts
GateClockTick:
        lda Delay
        bmi GateBad
        clc
        adc #8
        and #$3f           ; eight segments per normal change, same event bits
        sta Delay
        and #$38
        cmp #$38
        bne GateBad
GateGuard:
        lda GateSide
        eor #$20
        tax
        lda GateLow,x
        sta Tmp2
        lda GateHigh,x
        sta Tmp3
        ldx #1
GateSeat:
        lda Lives
        and GateWaitMask,x
        bne GateNextSeat
        lda GateHist,x
        sta Ptr0           ; free XCoords scratch before phase-zero CoordBank
        lda #0
        sta Ptr0+1
        ldy #4
GateScan:
        lda (Ptr0),y
        cmp Tmp2
        beq GateBlocked
        cmp Tmp3
        beq GateBlocked
        dey
        bmi GateNextSeat
        cpy #3
        bne GateScan
        lda Joy0,x
        and #$78
        lsr
        lsr
        lsr
        tay
        lda LengthSum,y
        tay
        bpl GateScan       ; at most 3 hitched wagons, max history index 3
GateNextSeat:
        dex
        bpl GateSeat
        jmp GateOpenBody     ; blocked switches are postponed while still closed
GateClose:
        lda Lives
        ora #$40
        sta Lives
GateBad:rts
GateBlocked:jmp GateHoldBody
FireReleased:
        lda Lives
        and #$df
        sta Lives
        jmp ReadyFrame
; Cold ready screen: 3 VSYNC + 37 blank + 192 visible + 30 overscan.
; All waits are WSYNC based; sample fire after the complete ready frame.
        org $fd7f
SelectDown:
        bit Lives
        bvs SelectFinish
        lda Lives
        eor #$80
        ora #$40
        sta Lives
SelectFinish:
        jmp ColdWait
        org $fd8f
ReadyStart:
        lda #2
        sta $01
ReadyFrame:
        lda #2
        sta $00
        sta $02
        sta $02
        sta $02
        lda #0
        sta $00
        ldx #37
ReadyBlank:
        sta $02
        dex
        bne ReadyBlank
        lda #$42
        sta $09
        lda #0
        sta $01
        ldx #192
ReadyVisible:
        jmp ReadyArt
        nop
        nop
ReadyAfterVisible:
        lda #2
        sta $01
        jmp ColdPrepare
        org $fdbe
ColdFinalLine:sta $02
        nop
        nop
        lda Seed
        lsr
        bcc ReadySeed
        eor #$b8
ReadySeed:
        sta Seed
        bit $0c
        bpl FireHeld
        jmp FireReleased
FireHeld:
        lda Lives
        and #$20
        bne TitleStay
        lda Lives
        jmp TitleStartMatch
TitleStay:
        jmp ReadyFrame
        org $fde0
; Warm reset uses one blank frame; no stack or permanent RAM allocation.
WarmReset:
        lda #250
        sta $296
        lda #$80
        sta Joy0
        lda #0
        sta $19
        sta $1a
        lda Seed
        lsr
        bcc WarmSeed
        eor #$b8
WarmSeed:
        sta Seed
        jmp InitMatch
WarmWait:
        lda $284
        bne WarmWait
        ldx #49
WarmLines:
        sta $02
        dex
        bne WarmLines
        jmp Frame
Frozen:
        lda #0
        sta Flags
        sta $19
        lda #$40
        sta $f5
        jmp ResultInput
HUnpack:
        ldy $e5
        lda Score0
        cmp #0                ; preserve HUD spacing of retired signed high-byte guard
        lda Score0
        cmp #3
        bcs HSign0
        ldy #10
HSign0: lda DigitBase,y
        sta $e5
        lda $e4
        and #15
        tay
        lda DigitBase,y
        sta $ed
        lda $e4
        lsr
        lsr
        lsr
        lsr
        tay
        lda DigitBase,y
        sta $ea
        sta $02
        lda $e3
        tax
        and #15
        tay
        lda DigitBase,y
        sta $e4
        txa
        lsr
        lsr
        lsr
        lsr
        tay
        lda DigitBase,y
        sta $ec
        sta $02
        ldy $e8
        lda Score1
        cmp #0                ; preserve HUD spacing of retired signed high-byte guard
        lda Score1
        cmp #3
        bcs HSign1
        ldy #10
HSign1: lda DigitBase,y
        sta $e3
        lda $e7
        tax
        and #15
        tay
        lda DigitBase,y
        sta $e7
        txa
        lsr
        lsr
        lsr
        lsr
        tay
        lda DigitBase,y
        sta $e9
        sta $02
        lda $e6
        tax
        and #15
        tay
        lda DigitBase,y
        sta $e6
        txa
        lsr
        lsr
        lsr
        lsr
        tay
        lda DigitBase,y
        sta $eb
        jsr BallPose0
        jmp BallHUDExit
        nop
; Screen selection occurs during the explicit leading board scanline,
; after all HUD setup writes, before the next row's WSYNC.
BoardOrResult:
        lda FreightQueue
        bmi BoardShowResult
        lda #0
        lda #0
        lda Lives
        and #12
        jmp BandInit
BoardShowResult:
        jmp ResultGateway
HShow1: sta $02
        lda #2
        sta $0a
        lda Lives
        and #3
        tax
        lda LifeBars,x
        sta $e8
        lda Lives
        lsr
        lsr
        and #3
        tax
        lda LifeBars,x
        sta $ee
        ldx #2
HLife:  sta $02
        lda $e8
        sta $0e
        ldy #6
HLifePad:dey
        bne HLifePad
        jmp HLifePadDone
HLifePadDone:
        lda $ee
        sta $0e
        dex
        bne HLife
        jsr ArmInkPrepare
ArmInkReturn: lda #0
        sta $0e
        sta $0f
        sta $1f
        lda #$21
        sta $0a
        ldy #28
        sty Row
        jmp BoardOrResult
ColdInitDone:
        ldx Seed
        lda TouchCount
        sta Seed
        lda #0
        sta TouchCount
        jmp TitleSelect
ColdWait:
        lda $284
        bne ColdWait
        sta $02
        sta $02
        sta $02
        jmp ColdFinalLine
        org $ff19
ResultInput:
        lda $282
        and #3
        cmp #3
        bne ResultMenu
        bit $0c
        bmi ResultArm
        bit EnvCount
        bmi ResultMenu
ResultStill:
        jmp WaitOver
CenterX:
        bpl CenterActive
        ldy #0
CenterActive:
        cmp #80
        bcs CenterRight
        sbc CenterDeltaL,y
        bcs CenterDone
CenterRight:
        sbc CenterDeltaR,y
CenterDone:
        jmp Position
CenterDeltaR: .byte 3,$ff,3,3
        org $ff44
TickBlasts:
        lda HeadDir0
        cmp #$81
        bcc TickBlast1
        bne TickDec0
        lda #128
        sta HeadY0
TickDec0: dec HeadDir0
TickBlast1:
        lda HeadDir1
        cmp #$81
        bcc TickDone
        bne TickDec1
        lda #128
        sta HeadY1
TickDec1: dec HeadDir1
TickDone: jmp FinishAfter
        org $ff63
ResultGateway:
        lda $fff8
ResultArm:
        lda #$80
        sta EnvCount
        bne ResultStill
        org $ff6c
        jmp Finish
        org $ff6f
ResultMenu:
        lda Lives
        and #$80
        ora #$60
        sta Lives
        lda #0
        sta Joy0
        sta EnvCount
        jmp ResultMenuWait
        org $ff80
RuleBank: lda $fff7
        jmp $fc00
        org $ff86
ReleaseBank: lda $fff7
        jmp $fd20
        org $ff8c
GoodsBank: lda $fff9
        jmp $fc00
PoolBank: lda $fff9
        jmp $ff13
        org $ff98
InitialFillBank: lda $fff8
        jmp $ff9e
        org $ff9e
        jsr $f798
        jmp ReturnBank
        org $ffa4
AudioBank: lda $fff7
        jmp $fe62
        org $ffaa
TitleSelect:
        pla
        sta Lives
        lda $282
        and #2
        beq SelectDownBridge
        lda Lives
        and #$bf
        sta Lives
TitleFire:
        jmp ColdWait
SelectDownBridge:
        jmp SelectDown
        org $ffc0
ResetStub: lda $fff8
        jmp $f8c7
CoordBank: lda $fff7
        jmp $f000
EndsBank: lda $fff9
        jmp $f000
MarkBank: lda $fff9
        jmp $f006
PaintBank: lda $fff9
        jmp $f003
ContactBank: lda $fff8
        jmp $f000
CommitBank: lda $fff8
        jmp $f003
PrepareBank: lda $fff8
        jmp $f006
ReturnBank: lda $fff6
        rts
        org $fffa
        .word ResetStub,ResetStub,ResetStub
