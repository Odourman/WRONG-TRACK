        processor 6502
VSYNC=$00
VBLANK=$01
WSYNC=$02
COLUP0=$06
COLUP1=$07
COLUPF=$08
COLUBK=$09
CTRLPF=$0A
PF0=$0D
PF1=$0E
PF2=$0F
RESP0=$10
GRP0=$1B
GRP1=$1C
HMP0=$20
HMOVE=$2A
AUDC0=$15
AUDC1=$16
AUDF0=$17
AUDF1=$18
AUDV0=$19
AUDV1=$1A
SWCHA=$280
SWCHB=$282
INPT4=$0C
INTIM=$284
TIM64T=$296
Hist=$80
Car=$8A
Phase=$8B
Speed=$8C
EPhase=$8D
Queue=$8E
Armed=$8F
Score=$90
Contact=$91
SfxTimer=$92
State=$93
Lap=$94
EnemyX=$95
EnemyY=$96
PlayerY=$97
G0=$98
G1=$99
Slot=$9A
Tmp=$9B
Tmp2=$9C
FirePrev=$9D
HitMask=$9E
Index=$9F
WRow=$A0
WagMasks=$B8
Hud=$D0
HudCars=$D5
HeadTop=$D6
EnemyTop=$D7
Top0=$D8
Top1=$D9
Sfx=$DA
TailLimit=$DB
PrevEnemyX=$DC
NodeDest=$DD
        MAC STATICPF
        lda {1},y
        sta PF0
        lda {2},y
        sta PF1
        lda {3},y
        sta PF2
        nop
        lda {4},y
        sta PF0
        lda {5},y
        sta PF1
        lda {6},y
        sta PF2
        ENDM
        MAC TRACK
        STATICPF Track0,Track1,Track2,Track3,Track4,Track5
        ENDM
        MAC BARRIER
        IF BANK = 1
        TRACK
        ELSE
        STATICPF Barrier0,Barrier1,Barrier2,Barrier3,Barrier4,Barrier5
        ENDIF
        ENDM
        MAC WAGON
        IF BANK = 1
        TRACK
        ELSE
        lda WagMasks,x
        sta PF0
        lda WagMasks+1,x
        sta PF1
        lda WagMasks+2,x
        sta PF2
        nop
        lda WagMasks+3,x
        sta PF0
        lda WagMasks+4,x
        sta PF1
        lda WagMasks+5,x
        sta PF2
        ENDIF
        ENDM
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
        jsr BuildHud
Frame:
        ldx State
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
        jsr BuildWagons
        jsr SetPositions
        lda #$1E
        sta COLUP0
        lda #$9C
        sta COLUP1
        lda #0
        sta COLUBK
        sta CTRLPF
        sta GRP0
        sta GRP1
        sta PF0
        sta PF1
        sta PF2
WaitBlank:
        lda INTIM
        bne WaitBlank
        sta WSYNC
        lda #0
        sta VBLANK
        lda #$0E
        sta COLUPF
        ldx #3
HudBlank1:
        sta WSYNC
        dex
        bne HudBlank1
        ldy #0
HudLine:
        bit $80
        nop
        lda #0
        sta PF0
        lda Hud,y
        sta PF1
        lda FontZeros,y
        sta PF2
        nop
        nop
        lda #0
        sta PF0
        lda HudCars
        sta PF1
        nop
        nop
        lda #0
        sta PF2
        sta WSYNC
        bit $80
        bit $80
        nop
        nop
        nop
        lda #0
        sta PF0
        lda Hud,y
        sta PF1
        lda FontZeros,y
        sta PF2
        nop
        nop
        lda #0
        sta PF0
        lda HudCars
        sta PF1
        nop
        nop
        lda #0
        sta PF2
        sta WSYNC
        iny
        cpy #5
        bne HudLine
        lda #0
        sta PF0
        sta PF1
        sta PF2
        ldx #3
HudBlank2:
        sta WSYNC
        dex
        bne HudBlank2
        ldy #2
Row:
        ; Preparation line: no sprites, no PF. No table page crossings in visible writes.
        lda #0
        sta GRP1
        sta PF0
        sta PF1
        sta PF2
        cpy PlayerY
        bne P0Absent
        lda #$7E
        sta G0
        lda HeadTop
        sta Top0
        jmp P0Done
P0Absent:
        sta G0
        sta Top0
P0Done:
        cpy EnemyY
        bne P1Absent
        lda #$7E
        sta G1
        lda EnemyTop
        sta Top1
        jmp P1Done
P1Absent:
        lda #0
        sta G1
        sta Top1
P1Done:
        ldx WRow,y
        sta WSYNC
        ; Dot line 1, player top.
        lda #$08
        sta COLUPF
        lda Top0
        sta GRP0
        nop
        TRACK
        sta WSYNC
        ; Dot line 2, opposing locomotive top.
        lda #$08
        sta COLUPF
        lda Top1
        sta GRP1
        nop
        TRACK
        sta WSYNC
        ; Physical barrier red.
        IF BANK = 1
        lda #$0E
        ELSE
        lda #$46
        ENDIF
        sta COLUPF
        lda G0
        sta GRP0
        nop
        BARRIER
        sta WSYNC
        ; Physical barrier white.
        lda #$0E
        sta COLUPF
        lda G1
        sta GRP1
        nop
        BARRIER
        sta WSYNC
        ; Wagon silhouettes, independently accumulated PF masks.
        IF BANK = 1
        lda #$0E
        ELSE
        lda #$1C
        ENDIF
        sta COLUPF
        lda G0
        and #$24
        sta GRP0
        WAGON
        sta WSYNC
        IF BANK = 1
        lda #$0E
        ELSE
        lda #$1C
        ENDIF
        sta COLUPF
        lda G1
        and #$24
        sta GRP1
        WAGON
        sta WSYNC
        IF BANK = 1
        lda #$0E
        ELSE
        lda #$1C
        ENDIF
        sta COLUPF
        lda #0
        sta GRP0
        nop
        nop
        WAGON
        sta WSYNC
        iny
        cpy #24
        beq VisibleEnd
        jmp Row
VisibleEnd:
        lda #2
        sta VBLANK
        lda #0
        sta GRP0
        sta GRP1
        sta PF0
        sta PF1
        sta PF2
        lda #36
        sta TIM64T
        jsr Update
        jsr BuildHud
        jsr Audio
Over:
        lda INTIM
        bne Over
        sta WSYNC
        jmp Frame
Init:
        lda #0
        sta State
        sta Score
        sta Phase
        sta Armed
        sta Queue
        sta Contact
        sta SfxTimer
        sta Sfx
        sta Hist
        lda #3
        sta Car
        lda #1
        sta Lap
        lda #14
        sta Speed
        lda #32
        sta EPhase
        ldx #1
        lda #95
InitTail:
        sta Hist,x
        sec
        sbc #1
        inx
        cpx #10
        bne InitTail
        rts
Update:
        lda SWCHB
        and #1
        bne NoReset
        jsr Init
        rts
NoReset:
        lda State
        beq Active
        lda INPT4
        bpl Restart
        rts
Restart:
        jsr Init
        rts
Active:
        lda SWCHA
        and #$10
        beq SetOuter
        lda SWCHA
        and #$40
        beq SetOuter
        lda SWCHA
        and #$20
        beq SetInner
        lda SWCHA
        and #$80
        bne Tick
SetInner:
        lda #2
        bne SetQueue
SetOuter:
        lda #1
SetQueue:
        sta Queue
Tick:
        inc Phase
        lda Phase
        cmp Speed
        bcs MoveTick
        rts
MoveTick:
        lda #0
        sta Phase
        ldx Hist
        lda NextNode,x
        sta NodeDest
        lda Queue
        beq Step
        cmp #1
        bne TryInner
        lda OutNode,x
        jmp TryDest
TryInner:
        lda InNode,x
TryDest:
        cmp #$FF
        beq CheckJunction
        sta NodeDest
        lda #0
        sta Queue
        jmp Step
CheckJunction:
        lda OutNode,x
        and InNode,x
        cmp #$FF
        beq Step
        lda #0
        sta Queue
Step:
        ldx #8
ShiftTail:
        lda Hist,x
        sta Hist+1,x
        dex
        bpl ShiftTail
        lda NodeDest
        sta Hist
        dec EPhase
        lda EPhase
        and #63
        sta EPhase
        jsr EnemyPosition
        jsr ScanContacts
        sta HitMask
        lda Contact
        eor #$FF
        and HitMask
        beq NoHit
        dec Car
        lda #1
        sta Sfx
        lda #16
        sta SfxTimer
        lda Car
        bne NoHit
        lda #1
        sta State
        lda #40
        sta SfxTimer
NoHit:
        lda HitMask
        sta Contact
        lda State
        bne Done
        ldx Hist
        lda NodeFlag,x
        and #2
        beq NoArm
        lda #1
        sta Armed
NoArm:
        lda NodeFlag,x
        and #1
        beq Done
        lda Armed
        beq Done
        lda #0
        sta Armed
        ldx Car
        lda Points,x
        sed
        clc
        adc Score
        bcc ScoreOK
        lda #$99
ScoreOK:
        sta Score
        cld
        lda #3
        sta Car
        ; Reappearance at station must not create a fresh penalty on restored cars.
        jsr ScanContacts
        sta Contact
        inc Lap
        lda Speed
        cmp #8
        beq StationSound
        dec Speed
StationSound:
        lda #2
        sta Sfx
        lda #24
        sta SfxTimer
Done:
        rts
Points:
        .byte 0,1,2,5
EnemyPosition:
        lda EPhase
        clc
        adc #96
        tax
        lda NodeX,x
        sta EnemyX
        lda NodeY,x
        sta EnemyY
        rts
ScanContacts:
        lda #0
        sta HitMask
        lda Car
        asl
        clc
        adc Car
        sta TailLimit
        ldy #0
ContactLoop:
        ldx Hist,y
        lda Hazard,x
        ora HitMask
        sta HitMask
        lda NodeY,x
        cmp EnemyY
        bne NextContact
        lda NodeX,x
        sec
        sbc EnemyX
        clc
        adc #1
        cmp #3
        bcs NextContact
        lda HitMask
        ora #$80
        sta HitMask
NextContact:
        iny
        cpy TailLimit
        bcc ContactLoop
        beq ContactLoop
        lda HitMask
        rts
BuildWagons:
        lda #0
        ldx #47
ClearWag:
        sta WRow,x
        dex
        bpl ClearWag
        sta Slot
        lda Car
        beq WagDone
        asl
        clc
        adc Car
        sta Index
WagLoop:
        ldx Index
        lda Hist,x
        tax
        jsr SetWagCell
        ; second cell on horizontal portions, following actual recorded trail.
        ldx Index
        lda Hist,x
        tax
        lda NodeY,x
        sta Tmp2
        ldx Index
        dex
        lda Hist,x
        tax
        lda NodeY,x
        cmp Tmp2
        bne WagSkip
        jsr SetWagCell
WagSkip:
        lda Index
        sec
        sbc #3
        sta Index
        bne WagLoop
WagDone:
        rts
SetWagCell:
        lda NodeX,x
        sta Tmp
        lda NodeY,x
        tay
        lda WRow,y
        bne ExistingRow
        lda Slot
        clc
        adc #6
        sta Slot
        sta WRow,y
ExistingRow:
        ldy Tmp
        clc
        adc ByteIndex,y
        tax
        lda BitMask,y
        ora WagMasks,x
        sta WagMasks,x
        rts
BuildHud:
        lda Score
        and #$0F
        sta Tmp
        asl
        asl
        clc
        adc Tmp
        sta Tmp
        lda Score
        lsr
        lsr
        lsr
        lsr
        sta Tmp2
        asl
        asl
        clc
        adc Tmp2
        sta Tmp2
        ldy #0
MakeDigit:
        ldx Tmp2
        lda FontLeft,x
        ldx Tmp
        ora FontRight,x
        sta Hud,y
        inc Tmp
        inc Tmp2
        iny
        cpy #5
        bne MakeDigit
        ldx Car
        lda CarHUD,x
        sta HudCars
        rts
SetPositions:
        lda State
        beq ActivePos
        lda #$FF
        sta PlayerY
        sta EnemyY
        rts
ActivePos:
        jsr EnemyPosition
        ldx Hist
        lda NodeY,x
        sta PlayerY
        lda NodeX,x
        sta Tmp
        ldx Hist+1
        lda NodeX,x
        cmp Tmp
        bcc HeadRight
        lda #$70
        bne HeadShape
HeadRight:
        lda #$0E
HeadShape:
        sta HeadTop
        lda Tmp
        asl
        asl
        sec
        sbc #2
        ldx #0
        jsr PositionX
        lda EPhase
        clc
        adc #1
        and #63
        clc
        adc #96
        tax
        lda NodeX,x
        cmp EnemyX
        bcc EnemyRight
        lda #$70
        bne EnemyShape
EnemyRight:
        lda #$0E
EnemyShape:
        sta EnemyTop
        lda EnemyX
        asl
        asl
        sec
        sbc #2
        ldx #1
        jsr PositionX
        sta WSYNC
        sta HMOVE
        rts
PositionX:
        sta WSYNC
        sec
PosLoop:
        sbc #15
        bcs PosLoop
        eor #7
        asl
        asl
        asl
        asl
        sta HMP0,x
        sta RESP0,x
        rts
Audio:
        lda State
        bne SilentEngine
        lda #4
        sta AUDC0
        lda #29
        sta AUDF0
        lda #2
        bne SetEngine
SilentEngine:
        lda #0
SetEngine:
        sta AUDV0
        lda SfxTimer
        beq SilenceSfx
        dec SfxTimer
        lda Sfx
        cmp #2
        beq StationTone
        lda #8
        sta AUDC1
        lda #8
        sta AUDF1
        lda #8
        bne SetSfxVol
StationTone:
        lda #4
        sta AUDC1
        lda SfxTimer
        and #15
        sta AUDF1
        lda #5
        bne SetSfxVol
SilenceSfx:
        lda #0
SetSfxVol:
        sta AUDV1
        rts
        include "tables.inc"
        org $FFFA
        .word Reset,Reset,Reset
