        processor 6502
Ends=$80
L1=$8d
L2=$9a
R1=$a7
R2=$b4
Hist0=$c1
Next0=$c4
Hist1=$c5
Next1=$c8
Joy0=$c9
Joy1=$ca
Phase=$cb
Audio=$cc
Timer=$cd
OverTimer=$ce
Count=$cf
InsertVal=$d0
Obj=$d1
Stop=$d2
StartY=$ee
Seed=$d3
Delay=$f4
Hits=$f5
XVal=$d4
HeadX0=$d5
HeadY0=$d6
HeadDir0=$d7
HeadX1=$d8
HeadY1=$d9
HeadDir1=$da
XCoords=$df
YCoords=$e5
From=$eb
To=$ec
PosX=$ed
PosY=$ee
Ptr0=$df
Ptr1=$e1
Counter0=$e3
Counter1=$e4
Row=$e5
ScheduleIndex=$e6
Flags=$cc
SpawnA=$cd
SpawnB=$ce
Clock=$cf
Score=$dd
Goods=$de
TouchCount=$db
EnvCount=$dc
        org $f000
Reset:  sei
        cld
        ldx #$ff
        txs
        lda #0
        ldx #$7f
ClearR: sta $80,x
        dex
        bpl ClearR
        ldx #$2c
ClearT: sta $00,x
        dex
        bpl ClearT
        lda #$a5
        sta $ef
        sta $f0
        sta $f1
        sta $f2
        sta $f3
        lda #1
        sta $0a
        lda #$2a
        sta $08
        lda #$1e
        sta $06
        lda #$9c
        sta $07
        lda #$f0
        sta Goods
        lda $282
        and #2
        beq Duo
        lda $0d
        bmi Solo
Duo:    lda #$40
        sta Flags
Solo:   inc Seed
        jsr InitMotion
        lda #$87
        sta Joy1
        jsr BuildEnds
Frame:  lda #2
        sta $01
        sta $00
        sta $02
        sta $02
        sta $02
        lda #0
        sta $00
        lda #44
        sta $296
        lda Flags
        and #$20
        beq NormalBg
        jsr EndBackground
NormalBg: ldx Delay
        beq NotFlashing
        lda #$42
NotFlashing: sta $09
        lda Phase
        bne GridAlready
        lda TouchCount
        bpl GridAlready
        jsr BuildGridFinish
GridAlready: jsr Effects
        ldx #0
        jsr ContactWork
        jsr BuildMasks
        lda Flags
        and #7
        clc
        adc #1
        and #7
        sta InsertVal
        lda Flags
        and #$f8
        ora InsertVal
        sta Flags
        lda #8
        sta $15
        lda Audio
        and #7
        ora #16
        sta $17
        lda Flags
        and #$20
        bne MuteMotor
        lda Flags
        and #3
        bne MotorQuiet
        lda #3
        bne MotorSet
MotorQuiet: lda #1
        bne MotorSet
MuteMotor: lda #0
MotorSet: sta $19
        lda Score
        and #15
        tax
        lda Bar1,x
        sta $e7
        lda Bar2,x
        sta $e8
        lda Score
        lsr
        lsr
        lsr
        lsr
        tax
        lda Bar1,x
        sta $e9
        lda Bar2,x
        sta $ea
        lda HeadX0
        sec
        sbc #3
        ldx #0
        jsr Position
        lda HeadX1
        sec
        sbc #3
        ldx #1
        jsr Position
        sta $02
        sta $2a
; All object coordinates have been consumed. Alias the scratch block for the visible kernel.
        lda #0
        sta Ptr0
        sta Ptr1
        sta Row
        sta ScheduleIndex
        lda HeadDir0
        clc
        adc #>Shape0
        sta Ptr0+1
        lda HeadDir1
        clc
        adc #>Shape0
        sta Ptr1+1
        lda HeadY0
        eor #$ff
        clc
        adc #1
        sta Counter0
        lda HeadY1
        eor #$ff
        clc
        adc #1
        sta Counter1
        jsr GatePointer
Wait:   lda $284
        bne Wait
        lda #0
        sta $01
EvenPre: ldy Counter0
        lda (Ptr0),y
Even:   sta $02
        sta $1b
        ldy Counter1
        lda (Ptr1),y
        sta $1c
        ldy Row
        lda (From),y
        sta $0e
        lda Rail2,y
        sta $0f
        inc Counter0
        inc Counter1
        iny
        sty Row
        ldx ScheduleIndex
        cpy #13
        bcc HUDOdd
        tya
        cmp Ends,x
        bne Odd
        inx
        stx ScheduleIndex
Odd:    sta $02
        lda L1,x
        sta $0e
        lda L2,x
        sta $0f
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda R1,x
        sta $0e
        lda R2,x
        sta $0f
        iny
        cpy #192
        beq Finish
        sty Row
        jmp EvenPre
HUDOdd:    sta $02
        lda $e7,x
        sta $0e
        lda $e8,x
        sta $0f
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        lda $e9,x
        sta $0e
        lda $ea,x
        sta $0f
        iny
        sty Row
        jmp EvenPre
Finish: sta $02
        lda #2
        sta $01
        lda #0
        sta $1b
        sta $1c
        sta $0e
        sta $0f
        lda #37
        sta $296
BuildOver:
        lda $282
        and #1
        bne *+5
        jmp RestartGame
        lda Flags
        and #$20
        beq Active
        lda $0c
        and $0d
        bmi Frozen
        jmp RestartGame
Frozen: jsr Motion
        jsr BuildEnds
        jmp WaitOver
Active: bit Joy1
        bpl *+5
        jmp StartScreen
        lda Delay
        beq DoWork
        ora #$80
        sta Delay
        jsr Motion
        lda Delay
        and #$7f
        sta Delay
        dec Delay
        jsr BuildEnds
        jmp WaitOver
DoWork: ldx #1
        jsr ContactWork
        lda Flags
        and #$20
        bne Frozen
        jsr RouteWork
        jsr Motion
        lda Phase
        bne OrdinaryEnds
        lda TouchCount
        bpl GridReady
        jsr BuildGridMark
GridReady: jmp WaitOver
OrdinaryEnds: and #1
        beq RebuildEnds
        lda Flags
        and #$10
        beq WaitOver
RebuildEnds: jsr BuildEnds
WaitOver: lda $284
        bne WaitOver
        jmp Frame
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
BuildEnds:
        lda Phase
        bne *+5
        jmp BuildGridEnds
        lda #1
        sta Ends
        lda YCoords+0
        sta Ends+1
        clc
        adc #8
        sta Ends+2
        lda YCoords+1
        sta Ends+3
        clc
        adc #8
        sta Ends+4
        lda YCoords+2
        sta Ends+5
        clc
        adc #8
        sta Ends+6
        lda YCoords+3
        sta Ends+7
        clc
        adc #8
        sta Ends+8
        lda YCoords+4
        sta Ends+9
        clc
        adc #4
        sta Ends+10
        lda YCoords+5
        sta Ends+11
        clc
        adc #4
        sta Ends+12
; fixed 12-input sorting network, initial sentinel untouched


        lda Ends+3
        cmp Ends+1
        bcs SwapSkip2
        ldx Ends+1
        stx Ends+3
        sta Ends+1
SwapSkip2:
        lda Ends+4
        cmp Ends+2
        bcs SwapSkip3
        ldx Ends+2
        stx Ends+4
        sta Ends+2
SwapSkip3:
        lda Ends+3
        cmp Ends+2
        bcs SwapSkip4
        ldx Ends+2
        stx Ends+3
        sta Ends+2
SwapSkip4:


        lda Ends+7
        cmp Ends+5
        bcs SwapSkip7
        ldx Ends+5
        stx Ends+7
        sta Ends+5
SwapSkip7:
        lda Ends+8
        cmp Ends+6
        bcs SwapSkip8
        ldx Ends+6
        stx Ends+8
        sta Ends+6
SwapSkip8:
        lda Ends+7
        cmp Ends+6
        bcs SwapSkip9
        ldx Ends+6
        stx Ends+7
        sta Ends+6
SwapSkip9:
        lda Ends+5
        cmp Ends+1
        bcs SwapSkip10
        ldx Ends+1
        stx Ends+5
        sta Ends+1
SwapSkip10:
        lda Ends+7
        cmp Ends+3
        bcs SwapSkip11
        ldx Ends+3
        stx Ends+7
        sta Ends+3
SwapSkip11:
        lda Ends+5
        cmp Ends+3
        bcs SwapSkip12
        ldx Ends+3
        stx Ends+5
        sta Ends+3
SwapSkip12:
        lda Ends+6
        cmp Ends+2
        bcs SwapSkip13
        ldx Ends+2
        stx Ends+6
        sta Ends+2
SwapSkip13:
        lda Ends+8
        cmp Ends+4
        bcs SwapSkip14
        ldx Ends+4
        stx Ends+8
        sta Ends+4
SwapSkip14:
        lda Ends+6
        cmp Ends+4
        bcs SwapSkip15
        ldx Ends+4
        stx Ends+6
        sta Ends+4
SwapSkip15:
        lda Ends+3
        cmp Ends+2
        bcs SwapSkip16
        ldx Ends+2
        stx Ends+3
        sta Ends+2
SwapSkip16:
        lda Ends+5
        cmp Ends+4
        bcs SwapSkip17
        ldx Ends+4
        stx Ends+5
        sta Ends+4
SwapSkip17:
        lda Ends+7
        cmp Ends+6
        bcs SwapSkip18
        ldx Ends+6
        stx Ends+7
        sta Ends+6
SwapSkip18:


        lda Ends+11
        cmp Ends+9
        bcs SwapSkip21
        ldx Ends+9
        stx Ends+11
        sta Ends+9
SwapSkip21:
        lda Ends+12
        cmp Ends+10
        bcs SwapSkip22
        ldx Ends+10
        stx Ends+12
        sta Ends+10
SwapSkip22:

        lda Ends+11
        cmp Ends+10
        bcs SwapSkip24
        ldx Ends+10
        stx Ends+11
        sta Ends+10
SwapSkip24:
        lda Ends+9
        cmp Ends+1
        bcs SwapSkip25
        ldx Ends+1
        stx Ends+9
        sta Ends+1
SwapSkip25:
        lda Ends+9
        cmp Ends+5
        bcs SwapSkip26
        ldx Ends+5
        stx Ends+9
        sta Ends+5
SwapSkip26:
        lda Ends+11
        cmp Ends+3
        bcs SwapSkip27
        ldx Ends+3
        stx Ends+11
        sta Ends+3
SwapSkip27:
        lda Ends+11
        cmp Ends+7
        bcs SwapSkip28
        ldx Ends+7
        stx Ends+11
        sta Ends+7
SwapSkip28:
        lda Ends+5
        cmp Ends+3
        bcs SwapSkip29
        ldx Ends+3
        stx Ends+5
        sta Ends+3
SwapSkip29:
        lda Ends+9
        cmp Ends+7
        bcs SwapSkip30
        ldx Ends+7
        stx Ends+9
        sta Ends+7
SwapSkip30:
        lda Ends+10
        cmp Ends+2
        bcs SwapSkip31
        ldx Ends+2
        stx Ends+10
        sta Ends+2
SwapSkip31:
        lda Ends+10
        cmp Ends+6
        bcs SwapSkip32
        ldx Ends+6
        stx Ends+10
        sta Ends+6
SwapSkip32:
        lda Ends+12
        cmp Ends+4
        bcs SwapSkip33
        ldx Ends+4
        stx Ends+12
        sta Ends+4
SwapSkip33:
        lda Ends+12
        cmp Ends+8
        bcs SwapSkip34
        ldx Ends+8
        stx Ends+12
        sta Ends+8
SwapSkip34:
        lda Ends+6
        cmp Ends+4
        bcs SwapSkip35
        ldx Ends+4
        stx Ends+6
        sta Ends+4
SwapSkip35:
        lda Ends+10
        cmp Ends+8
        bcs SwapSkip36
        ldx Ends+8
        stx Ends+10
        sta Ends+8
SwapSkip36:
        lda Ends+3
        cmp Ends+2
        bcs SwapSkip37
        ldx Ends+2
        stx Ends+3
        sta Ends+2
SwapSkip37:
        lda Ends+5
        cmp Ends+4
        bcs SwapSkip38
        ldx Ends+4
        stx Ends+5
        sta Ends+4
SwapSkip38:
        lda Ends+7
        cmp Ends+6
        bcs SwapSkip39
        ldx Ends+6
        stx Ends+7
        sta Ends+6
SwapSkip39:
        lda Ends+9
        cmp Ends+8
        bcs SwapSkip40
        ldx Ends+8
        stx Ends+9
        sta Ends+8
SwapSkip40:
        lda Ends+11
        cmp Ends+10
        bcs SwapSkip41
        ldx Ends+10
        stx Ends+11
        sta Ends+10
SwapSkip41:
; Collapse duplicate endpoints and convert in-place to exclusive ends.
        lda #1
        sta InsertVal
        ldx #1
        ldy #0
Compact: lda Ends,x
        cmp InsertVal
        beq SkipDup
        cmp #193
        beq CompactDone
        sta InsertVal
        sta Ends,y
        iny
SkipDup: inx
        cpx #13
        bne Compact
CompactDone: lda #193
        sta Ends,y
        iny
        rts
; Clear only the 52 mask bytes, then OR each object's constant mask over its intervals.
BuildMasks:
        lda #0
        sta L1+0
        sta L1+1
        sta L1+2
        sta L1+3
        sta L1+4
        sta L1+5
        sta L1+6
        sta L1+7
        sta L1+8
        sta L1+9
        sta L1+10
        sta L1+11
        sta L1+12
        sta L1+13
        sta L1+14
        sta L1+15
        sta L1+16
        sta L1+17
        sta L1+18
        sta L1+19
        sta L1+20
        sta L1+21
        sta L1+22
        sta L1+23
        sta L1+24
        sta L1+25
        sta L1+26
        sta L1+27
        sta L1+28
        sta L1+29
        sta L1+30
        sta L1+31
        sta L1+32
        sta L1+33
        sta L1+34
        sta L1+35
        sta L1+36
        sta L1+37
        sta L1+38
        sta L1+39
        sta L1+40
        sta L1+41
        sta L1+42
        sta L1+43
        sta L1+44
        sta L1+45
        sta L1+46
        sta L1+47
        sta L1+48
        sta L1+49
        sta L1+50
        sta L1+51
        lda #0
        sta Obj
MaskObj: ldy Obj
        lda YCoords,y
        cmp #193
        bcs NextObj
        sta StartY
        clc
        adc Heights,y
        sta Stop
        ldx #0
FindStart: lda Ends,x
        cmp StartY
        bcc NextStart
        beq NextStart
        stx StartY
        jmp FindStop
NextStart: inx
        bne FindStart
FindStop: lda Ends,x
        cmp Stop
        bcs StopFound
        inx
        bne FindStop
StopFound: stx Stop
        ldy Obj
        lda XCoords,y
        tay
        lda PrimaryOffset,y
        clc
        adc StartY
        tax
        lda PrimaryOffset,y
        clc
        adc Stop
        sta XVal
        lda PrimaryBits,y
        sta InsertVal
Paint1: lda InsertVal
        ora L1,x
        sta L1,x
        cpx XVal
        beq Secondary
        inx
        bne Paint1
Secondary: lda SecondaryBits,y
        beq NextObj
        sta InsertVal
        lda SecondaryOffset,y
        clc
        adc StartY
        tax
        lda SecondaryOffset,y
        clc
        adc Stop
        sta XVal
Paint2: lda InsertVal
        ora L1,x
        sta L1,x
        cpx XVal
        beq NextObj
        inx
        bne Paint2
NextObj: inc Obj
        lda Obj
        cmp #6
        bne MaskObj
        rts
StartScreen: lda $0c
        and $0d
        bpl Begin
        lda $282
        and #2
        bne NoSelect
        lda #$40
        sta Flags
NoSelect: lda Seed
        lsr
        bcc StoreSeed
        eor #$b8
StoreSeed: sta Seed
        jsr Motion
        jsr BuildEnds
        jmp WaitOver
Begin:  lda $0d
        bmi StartNow
        lda #$40
        sta Flags
StartNow: jmp RestartGame
GatePointer: lda #0
        sta From
        ldx #>Rail1
        lda Clock
        and #15
        cmp #10
        bcc GateSet
        ldx #$fe
        cmp #13
        bcc GateSet
        ldx #$ff
        bit Joy0
        bpl GateSet
        ldx #>Rail1
GateSet: stx To
        rts
Heights: .byte 8,8,8,8,4,4
        align 256
Rail1:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$cb,$c3,$c3,$c3
        .byte $c3,$c3,$cb,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        align 256
Rail2:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$00,$00,$e0,$e0,$e0,$e0,$f0,$f0,$f0,$f0,$e0,$e0
        .byte $e0,$e0,$e0,$e0,$c0,$c0,$c0,$c0,$c0,$c0,$00,$00,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        align 256
Shape0:
        .byte $30,$7e,$7f,$24,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        align 256
Shape1:
        .byte $18,$3c,$7e,$66,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        align 256
Shape2:
        .byte $24,$fe,$7e,$0c,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        align 256
Shape3:
        .byte $66,$7e,$3c,$18,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        align 256
PrimaryOffset:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$0d,$0d,$0d,$0d
        .byte $0d,$0d,$0d,$0d,$27,$27,$27,$27,$27,$27,$27,$1a,$1a,$1a,$1a,$1a
        .byte $1a,$1a,$1a,$00,$00,$00,$00,$00
PrimaryBits:
        .byte $00,$00,$00,$00,$c0,$60,$30,$18,$0c,$06,$03,$01,$03,$06,$0c,$18
        .byte $30,$60,$c0,$80,$c0,$60,$30,$18,$0c,$06,$03,$01,$03,$06,$0c,$18
        .byte $30,$60,$c0,$00,$00,$00,$00,$00
SecondaryOffset:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$0d,$00,$00,$00,$00
        .byte $00,$00,$00,$27,$00,$00,$00,$00,$00,$00,$00,$27,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
SecondaryBits:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$01,$00,$00,$00,$00
        .byte $00,$00,$00,$80,$00,$00,$00,$00,$00,$00,$00,$01,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00
BuildGridEnds:
        jsr BuildGridMark
        jmp BuildGridFinish
BuildGridMark:
        lda #0
        ldx #9
GridClear: sta L1,x
        dex
        bne GridClear
        ldx #0
GridMark: lda YCoords,x
        cmp #193
        bcs GridSkip
        lsr
        lsr
        lsr
        lsr
        tay
        lda #1
        cpx #4
        bcc GridSet
        asl
GridSet: ora L1,y
        sta L1,y
GridSkip: inx
        cpx #6
        bne GridMark
        rts
BuildGridFinish: ldx #0
        ldy #1
        lda #29
        sta StartY
GridLane: lda L1,y
        beq GridNext
        sta Stop
        and #1
        beq GridGoods
        lda StartY
        sta Ends,x
        inx
GridGoods: lda Stop
        and #2
        beq GridWagonEnd
        lda StartY
        clc
        adc #2
        sta Ends,x
        inx
        adc #4
        sta Ends,x
        inx
GridWagonEnd: lda Stop
        and #1
        beq GridNext
        lda StartY
        clc
        adc #8
        sta Ends,x
        inx
GridNext: lda StartY
        clc
        adc #16
        sta StartY
        iny
        cpy #10
        bne GridLane
        lda #193
        sta Ends,x
        rts
RestartGame: lda Flags
        and #$40
        tay
        lda Seed
        pha
        lda #0
        sta Delay
        sta Hits
        ldx #29
RestartClear: sta $c1,x
        dex
        bpl RestartClear
        sty Flags
        pla
        sta Seed
RestartSolo: jsr InitMotion
        jsr BuildEnds
        jmp WaitOver
Bar1:
        .byte $00,$80,$c0,$e0,$f0,$f8,$fc,$fe,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
Bar2:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$01,$03,$07,$0f,$1f,$3f,$7f
Effects: lda #0
        sta $1a
        lda Phase
        cmp #13
        bne NoGateSound
        lda Flags
        and #16
        bne CrashEffect
NoGateSound: lda TouchCount
        bpl EffectDone
        and #3
        beq EffectDone
        cmp #2
        beq CrashEffect
        lda #8
        ldx #12
        bne WriteEffect
CrashEffect: lda #4
        ldx #15
WriteEffect: sta $18
        stx $1a
        lda #3
        sta $16
EffectDone: rts
EndBackground:
        lda Score
        and #15
        sta InsertVal
        lda Score
        lsr
        lsr
        lsr
        lsr
        cmp InsertVal
        beq DrawBg
        bcc P0Winner
        bcs P1Winner
P0Fatal: lda Joy1
        bmi DrawBg
P1Winner: lda #$92
        rts
P0Winner: lda #$12
        rts
DrawBg: lda #$02
        rts
Bank0End:
        org $fe00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$cb,$c3,$cb,$c3
        .byte $cb,$c3,$cb,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        org $ff00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$cb,$c3,$cf,$c3
        .byte $cf,$c3,$cb,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$c3,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0
        .byte $c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$c0,$ff,$ff,$ff,$ff
        .byte $ff,$ff,$ff,$ff,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00

        org $ffd0
ResetStub: lda $fff6
        jmp $f000
InitMotion: lda $fff7
        jmp $f000
Motion: lda $fff7
        jmp $f003
ReturnBank: lda $fff6
        rts
ContactWork: lda $fff8
        jmp $f000
RouteWork: lda $fff9
        jmp $f000
        org $fffa
        .word ResetStub,ResetStub,ResetStub
