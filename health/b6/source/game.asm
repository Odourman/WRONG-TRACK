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
ENAM0=$1D
ENAM1=$1E
HMP0=$20
HMP1=$21
HMOVE=$2A
HMCLR=$2B
SWCHA=$0280
SWCHB=$0282
INPT4=$0C
INTIM=$0284
TIM64T=$0296
REFP0=$0B
AUDC0=$15
AUDC1=$16
AUDF0=$17
AUDF1=$18
AUDV0=$19
AUDV1=$1A
Hud=$90
HudPtr=$8E
GameState=$AE
Bank=$AF
Level=$B0
Delivered=$B1
ScoreHi=$B2
HighLo=$B3
HighHi=$B4
GateLimit=$B5
GateWarn=$B6
Sfx=$B7
SfxTimer=$B8
HudTmp=$B9
HudA=$BA
HudB=$BB
HudReverse=$BC
HeadDir=$BD
LevelGlyph=$BE
HeadWide=$C3
RiskAward=$C4
CrashX=$C5
CrashY=$C6
CrashAnim=$C7
M0Ptr=$86
M1Ptr=$88
M0G=$8A
M1G=$8B
M0X=$8C
M1X=$8D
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
        lda #$A5
        sta Slot
        jsr Init
        lda #0
        sta GameState
        lda #3
        sta Bank
Frame:
        ; F6 banks 0-1 are gameplay layouts; bank 2 is Game Over; bank 3 is title.
        ; The level counter is progression state, never a physical cartridge bank.
        lda GameState
        beq SelectTitleBank
        cmp #2
        beq SelectGameOverBank
        lda Level
        sec
        sbc #1
        and #1
        sta Bank
        jmp SelectFrameBank
SelectTitleBank:
        lda #3
        sta Bank
        jmp SelectFrameBank
SelectGameOverBank:
        lda #2
        sta Bank
SelectFrameBank:
        ldx Bank
        lda $FFF6,x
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
        IF BANK = 2
        jsr PrepareResult
        ELSE
        jsr Render
        ENDIF
        ldx Bank
        jsr CrashColor
        sta COLUP0
        lda WagonColors,x
        sta COLUP1
        lda BoardBG
        sta COLUBK
        lda GameState
        cmp #1
        beq ActiveScene
        lda #0
        sta COLUBK
        jmp NoFlash
ActiveScene:
        lda DeliveryFlash
        beq BGReady
        lda RiskAward
        beq NormalDeliveryFlash
        lda #$E2
        bne SetDeliveryFlashColor
NormalDeliveryFlash:
        lda #$C0
SetDeliveryFlashColor:
        sta COLUBK
BGReady:
        lda #0 ; local explosion replaces whole-background flash
        beq NoFlash
        lda #$40
        sta COLUBK
NoFlash:
        lda #0
        sta GRP0
        sta GRP1
        sta ENAM0
        sta ENAM1
        sta M0G
        sta M1G
        sta G0
        sta G1
        sta PF0
        sta PF1
        sta PF2
        lda #$0E
        sta COLUPF
WaitBlank:
        lda INTIM
        bne WaitBlank
        sta WSYNC
        lda #0
        sta VBLANK
        ldy #0
        ldx #0
        IF BANK = 2
        jmp ResultStart
        ELSE
        jmp DRow
        ENDIF
        IF BANK < 2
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
        lda (M0Ptr),y
        tax
        lda (M1Ptr),y
        sta WSYNC
        stx ENAM0
        sta ENAM1
        lda Rail0,y
        sta PF0
        lda Rail1,y
        sta PF1
        lda Rail2,y
        sta PF2
        bit $80
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        lda Rail5,y
        sta PF2
        iny
        lda (G0Ptr),y
        sta G0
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
        lda (ColorPtr),y
        tax
        bit $80
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        stx COLUPF
        lda ($80),y
        sta COLUPF
        lda Rail5,y
        sta PF2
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
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        lda Rail5,y
        sta PF2
        iny
        lda ($80),y
        sta COLUPF
        cpy #43
        beq EndS
        jmp SRow
        ds $F182-*, $EA
        ELSE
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
        lda (M0Ptr),y
        sta M0G
        lda (M1Ptr),y
        sta M1G
        sta WSYNC
        lda M0G
        sta ENAM0
        lda M1G
        sta ENAM1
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
        lda Rail3,y
        sta PF0
        lda Rail4,y
        sta PF1
        lda Rail5,y
        sta PF2
        iny
        lda (ColorPtr),y
        sta COLUPF
        cpy #43
        beq EndS
        jmp SRow
        ENDIF
EndS:
        ldx #0
BottomFirst:
        sta WSYNC
        stx GRP0
        stx GRP1
        stx ENAM0
        stx ENAM1
        stx PF0
BottomPF1:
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
        ora LevelGlyph,x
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
        ora LevelGlyph,x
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
        ora LevelGlyph,x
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
        ora LevelGlyph,x
        sta PF1
        lda Rail5,y
        sta PF2
        iny
        inx
        cpy #48
        beq BottomEnd
        jmp BottomRow
BottomEnd:
        jmp VisibleEnd
BottomRow:
        sta WSYNC
        ; All five lower rail colors are the same fixed NTSC brown.
        lda #$0A
        sta COLUPF
        lda Rail0,y
        sta PF0
        jmp BottomPF1
DRow:
        sta WSYNC
        lda G0
        sta GRP0
        lda G1
        sta GRP1
        lda Hud+0,x
        sta PF0
        lda Hud+5,x
        sta PF1
        lda Hud+10,x
        sta PF2
        nop
        lda Hud+15,x
        sta PF0
        lda Hud+20,x
        sta PF1
        lda Hud+25,x
        sta PF2
        lda (M0Ptr),y
        sta M0G
        lda (M1Ptr),y
        sta M1G
        sta WSYNC
        lda M0G
        sta ENAM0
        lda M1G
        sta ENAM1
        lda Hud+0,x
        sta PF0
        lda Hud+5,x
        sta PF1
        lda Hud+10,x
        sta PF2
        nop
        lda Hud+15,x
        sta PF0
        lda Hud+20,x
        sta PF1
        lda Hud+25,x
        sta PF2
        iny
        lda (G0Ptr),y
        sta G0
        dey
        sta WSYNC
        lda #$0E
        sta COLUPF
        lda Hud+0,x
        sta PF0
        lda Hud+5,x
        sta PF1
        lda Hud+10,x
        sta PF2
        nop
        nop
        nop
        nop
        lda Hud+15,x
        sta PF0
        lda Hud+20,x
        sta PF1
        lda Hud+25,x
        sta PF2
        iny
        lda (G1Ptr),y
        sta G1
        dey
        sta WSYNC
        lda Hud+0,x
        sta PF0
        lda Hud+5,x
        sta PF1
        lda Hud+10,x
        sta PF2
        nop
        nop
        nop
        nop
        nop
        lda Hud+15,x
        sta PF0
        lda Hud+20,x
        sta PF1
        lda Hud+25,x
        sta PF2
        iny
        inx
        cpy #5
        beq EndD
        jmp DRow
        IF BANK < 2
EndD:
        lda ($80),y
        sta COLUPF
        jmp SRow
        ELSE
EndD:
        lda (ColorPtr),y
        sta COLUPF
        jmp SRow
        ENDIF
VisibleEnd:
        sta WSYNC
        lda #2
        sta VBLANK
        lda #35
        sta TIM64T
        jsr Update
        IF BANK < 2
        jsr HudFast
        ELSE
        jsr MakeHud
        ENDIF
        jsr AudioTick
WaitOver:
        lda INTIM
        bne WaitOver
        sta WSYNC
        sta WSYNC
        jmp Frame
Init:
        lda #1
        sta GameState
        sta Level
        lda #0
        sta Bank
        sta ScoreHi
        sta Delivered
        sta Sfx
        sta SfxTimer
        lda #128
        sta GateLimit
        lda #128
        sta GateWarn
        lda #3
        sta Lives
        lda #0
        sta Cargo
        sta Score
        sta Armed
        sta FirePrev
        sta Clock
        sta Flash
        jmp ClearPresentation
InitResume:
        nop
        sta RiskAward
        jmp InitPath
InitPath:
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
        lda #0
        sta Phase
        sta Armed
        rts
Update:
        lda SWCHB
        and #1
        bne CheckScreen
        jsr Init
        lda #0
        sta GameState
        lda #3
        sta Bank
        lda #1
        sta FirePrev
        rts
CheckScreen:
        lda GameState
        cmp #1
        beq ActiveUpdate
        lda INPT4
        bmi IdleRelease
        lda FirePrev
        bne IdleDone
        jsr Init
        lda #1
        sta FirePrev
IdleDone:
        rts
IdleRelease:
        lda #0
        sta FirePrev
        rts
ActiveUpdate:
        jmp ActiveDispatch
        nop
ActiveAfterClock:
        beq NoDeliveryDec
        dec DeliveryFlash
        bne NoDeliveryDec
        lda #0
        sta RiskAward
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
        lda #3
        sta Sfx
        lda #5
        sta SfxTimer
        jmp AdvancePhase
FireOff:
        lda #0
        sta FirePrev
AdvancePhase:
        inc Phase
        lda Phase
        cmp #8
        bcs AdvanceNode
        jmp CheckCollision
AdvanceNode:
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
        IF BANK < 2
        jsr NextAltPacked
        jmp DecodeDone
        ds 2,$EA
DecodeDone:
        ELSE
        lda Next,x
        sta Dest
        lda Alt,x
        ENDIF
        cmp #$FF
        beq NodeEvents
        ldy Armed
        beq NodeEvents
        sta Dest
        lda #0
        sta Armed
        lda #3
        sta Sfx
        lda #5
        sta SfxTimer
NodeEvents:
        lda Hist
        cmp #$56
        beq PickupEvent
        cmp #$89
        beq PickupEvent
        cmp #$8B
        beq PickupEvent
        cmp #$5D
        beq DeliveryEvent
        cmp #$8E
        beq DeliveryEvent
        jmp CheckCollision
PickupEvent:
        jmp Pickup
DeliveryEvent:
        jmp Deliver
Deliver:
        lda Cargo
        bne HasDelivery
        jmp CheckCollision
HasDelivery:
        lda #12
        sta DeliveryFlash
        lda Hist
        cmp #$8E
        beq RiskDelivery
        lda #0
        sta RiskAward
        jmp DeliveryClassReady
RiskDelivery:
        lda #1
        sta RiskAward
        lda #18
        sta DeliveryFlash
DeliveryClassReady:
        lda RiskAward
        beq SafeDeliverySound
        lda #5
        bne DeliverySoundReady
SafeDeliverySound:
        lda #2
DeliverySoundReady:
        sta Sfx
        lda #20
        sta SfxTimer
        ldx Cargo
        lda RiskAward
        beq BaseDeliveryPoints
        lda RiskPoints,x
        bne DeliveryPointsReady
BaseDeliveryPoints:
        lda Points,x
DeliveryPointsReady:
        sed
        clc
        adc Score
        sta Score
        ldx Cargo
        lda RiskAward
        beq BaseDeliveryHundreds
        lda RiskHundreds,x
        bne DeliveryHundredsReady
BaseDeliveryHundreds:
        lda #0
DeliveryHundredsReady:
        adc ScoreHi
        bcc ScoreOK
        lda #$99
        sta Score
ScoreOK:
        sta ScoreHi
        cld
        lda ScoreHi
        cmp HighHi
        bcc HighDone
        bne NewHigh
        lda Score
        cmp HighLo
        bcc HighDone
NewHigh:
        lda Score
        sta HighLo
        lda ScoreHi
        sta HighHi
HighDone:
        IF BANK < 2
        jsr Q4Progress
        bcc CheckCollision
        lda #6
        sta Sfx
        nop
        nop
        nop
        ELSE
        lda #0
        sta Cargo
        inc Delivered
        lda Delivered
        cmp #3
        bcc CheckCollision
        ENDIF
        lda #0
        sta Delivered
        lda Level
        cmp #9
        bcs LevelCap
        inc Level
LevelCap:
        ldx Level
        lda GateLimits,x
        sta GateLimit
        sec
        sbc #32
        sta GateWarn
        ; Bank is derived from state + level at the next frame dispatch.
        jsr InitPath
        rts
Pickup:
        lda Cargo
        cmp #3
        bcs CheckCollision
        inc Cargo
        lda #1
        sta Sfx
        lda #10
        sta SfxTimer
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
        cmp GateLimit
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
        jmp CaptureCrash
CrashResume:
        nop
        nop
        nop
        nop
        lda #0
        sta Cargo
        lda #24
        sta Flash
        lda #4
        sta Sfx
        lda #28
        sta SfxTimer
        dec Lives
        bne UpdateDone
        nop
        nop
        nop
        nop
        nop
        nop
        lda #1
        sta FirePrev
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
        lda #0
        sta Mode
        sta Slots
        sta G1Ptr
        lda #<ShapeM
        sta M0Ptr
        sta M1Ptr
        lda #0
        sta M0X
        sta M1X
        lda #>ShapeM
        sta M0Ptr+1
        sta M1Ptr+1
        lda #$30
        sta NUSIZ0
        sta NUSIZ1
        ldx Armed
        jsr GateSignalClock
        nop
        cmp GateWarn
        bcc GateOpen
        inx
        inx
        cmp GateLimit
        bcc GateOpen
        inx
        inx
GateOpen:
        IF BANK < 2
        jmp SetColorPtrs
        ds 7,$EA
        ELSE
        lda ColorOffsets,x
        sta ColorPtr
        lda ColorHigh,x
        sta ColorPtr+1
        ENDIF
ColorPtrsReady:
        lda #>Shape0
        sta G0Ptr+1
        lda #>Shape1
        sta G1Ptr+1
        lda #0
        sta REFP0
        sta HeadDir
        sta HeadWide
        lda GameState
        cmp #1
        beq RenderActive
        lda #0
        sta G0Ptr
        sta HeadX
        sta CarX
        jmp Position
RenderActive:
        jmp CrashRender
        nop
        nop
RenderActiveContinue:
        cmp #1
        beq WideHead
        cmp #$FF
        bne HeadCoord
        lda #8
        sta REFP0
        sta HeadDir
WideHead:
        lda #1
        sta HeadWide
        ; Keep one clean locomotive instead of tiled duplicate copies.
        lda #$35
        sta NUSIZ0
HeadCoord:
        ldx #0
        jsr Coord
        lda ObjX
        sta HeadX
        lda HeadWide
        beq VerticalHead
        lda #48
        bne HeadPointer
VerticalHead:
        lda #<Shape0V+48
HeadPointer:
        sec
        sbc ObjY
        sta G0Ptr
        lda Cargo
        bne HasCars
        jmp Position
HasCars:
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
        ora #$30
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
        lda #$80
        sta Mode
        IF BANK < 2
        lda #$20
        sta NUSIZ1
        ENDIF
        ldx #2
        jsr Coord
        lda ObjX
        sta CarX
        lda #48
        sec
        sbc ObjY
        sta G1Ptr
        lda Cargo
        cmp #2
        bcc Position
        ldx #4
        jsr Coord
        lda ObjX
        sta M0X
        lda #<ShapeM+48
        sec
        sbc ObjY
        sta M0Ptr
        lda Cargo
        cmp #3
        bcc Position
        ldx #6
        jsr Coord
        lda ObjX
        sta M1X
        lda #<ShapeM+48
        sec
        sbc ObjY
        sta M1Ptr
Position:
        lda HeadWide
        beq NormalHeadX
        lda HeadX
        sec
        sbc #3
        jmp HeadPosition
NormalHeadX:
        lda HeadX
HeadPosition:
        ldx #0
        jsr PositionX
        lda CarX
        ldx #1
        jsr PositionX
        lda M0X
        ldx #2
        jsr PositionX
        lda M1X
        ldx #3
        jsr PositionX
        sta WSYNC
        sta HMOVE
        rts
MakeHud:
        ldx Lives
        lda HudLives,x
        sta Hud
        lsr
        and #$30
        sta Hud+2
        lsr
        and #$10
        sta Hud+4
        lda #0
        sta Hud+1
        jmp HudCargoRows
HudCountersDone:
        lda #0
        sta HudReverse
        lda #<Hud+5
        sta HudPtr
        lda ScoreHi
        jsr HudPair
        lda #<Hud+20
        sta HudPtr
        lda HighHi
        jsr HudPair
        lda #1
        sta HudReverse
        lda #<Hud+10
        sta HudPtr
        lda Score
        jsr HudPair
        lda #<Hud+25
        sta HudPtr
        lda HighLo
        jsr HudPair
        lda GameState
        cmp #1
        beq LevelVisible
        lda #0
        ldx #4
NoLevel:
        sta LevelGlyph,x
        dex
        bpl NoLevel
        rts
        IF BANK < 2
LevelVisible:
        ldx Level
        ldy DigOffset,x
        ldx #4
LevelLoop:
        lda FontHigh+4,y
        sta LevelGlyph,x
        dey
        dex
        bpl LevelLoop
        jmp QuotaMeter
        ELSE
; Screen-bank MakeHud sees GameState=1 only on Init/restart. Level=1, Delivered=0.
LevelVisible:
        ldx #4
StartQuotaLoop:
        lda StartQuotaGlyph,x
        sta LevelGlyph,x
        dex
        bpl StartQuotaLoop
        rts
StartQuotaGlyph:
        .byte $4c,$c2,$46,$42,$ec
        ds $F74C-*, $EA
        ENDIF
HudPair:
        IF BANK < 2
        tay
        ldx #0
        stx HudPtr+1
        and #$0f
        tax
        lda DigOffset,x
        clc
        ldx HudReverse
        bne HudLowRev
        adc #<FontLow
        ldx #>FontLow
        bne HudLowReady
HudLowRev:
        adc #<FontRevHigh
        ldx #>FontRevHigh
HudLowReady:
        sta HudTmp
        stx HudA
        jmp HudPairHoist
        ELSE
        sta HudTmp
        lda #0
        sta HudPtr+1
        lda HudTmp
        and #$0F
        tax
        lda DigOffset,x
        sta HudB
        lda HudTmp
        lsr
        lsr
        lsr
        lsr
        tax
        lda DigOffset,x
        sta HudA
        ldy #0
        ENDIF
        IF BANK < 2
QuotaMeter:
        ldx Level
        lda Q4Quota,x
        sec
        sbc Delivered
        tax
        ldy DigOffset,x
        ldx #0
QuotaLoop:
        lda FontLow,y
        ora LevelGlyph,x
        sta LevelGlyph,x
        iny
        inx
        cpx #5
        bne QuotaLoop
        rts
        ds $F78F-*, $EA
        ELSE
HudPairLoop:
        ldx HudA
        lda HudReverse
        bne ReversePair
        lda FontHigh,x
        ldx HudB
        ora FontLow,x
        jmp StorePair
ReversePair:
        lda FontRevLow,x
        ldx HudB
        ora FontRevHigh,x
StorePair:
        sta (HudPtr),y
        inc HudA
        inc HudB
        iny
        cpy #5
        bne HudPairLoop
        rts
        ENDIF
AudioTick:
        jsr MotorAllowed
        nop
        bne MuteMotor
        lda #8
        sta AUDC0
        IF BANK < 2
        lda Phase
        ora #16
        sta AUDF0
        and #3
        ELSE
        lda #17
        sta AUDF0
        lda Phase
        and #3
        ENDIF
        beq MotorBeat
        lda #1
        bne MotorVol
MotorBeat:
        lda #3
        bne MotorVol
MuteMotor:
        lda #0
MotorVol:
        sta AUDV0
        lda SfxTimer
        beq MuteEffect
        dec SfxTimer
        ldx Sfx
        jmp EffectDispatch
EffectStore:
        sta AUDC1
        lda SfxPitch,x
        clc
        adc SfxTimer
        and #31
        sta AUDF1
        lda SfxTimer
        lsr
        lsr
        clc
        adc #2
        sta AUDV1
        rts
MuteEffect:
        lda #0
        sta AUDV1
        rts
PositionX:
        cpx #2
        bcc PlayerBias
        IF BANK < 2
        jmp MissileBias
        ELSE
        clc
        adc #1
        ENDIF
PlayerBias:
        cmp #3
        bcs PosClampOK
        lda #3
PosClampOK:
        sec
        sbc #3
        sta WSYNC
        sec
PosLoop:
        sbc #15
        bcs PosLoop
        eor #$07
        asl
        asl
        asl
        asl
        sta HMP0,x
        sta RESP0,x
        rts
EngineColors:
        .byte $1E,$1E,$26,$A8
WagonColors:
        .byte $BA,$BA,$3A,$9A
        align 256
        include "production/tables.inc"
        org $FFF5
        .byte BANK
        org $FFFC
        .word Reset
        .word Reset
