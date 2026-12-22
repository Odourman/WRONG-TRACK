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
OTimer=$f4
VTimer=$f5
OFlag=$d7
VFlag=$d8
DXIdx=$eb
DYBit=$ec
Cptr=$ed
HitLo=$f4
HitHi=$f5
        org $f000
        jmp Contact
        jmp Commit
        jmp Prepare
        jmp ReturnBank
Contact:
        lda #0
        sta TouchCount
        sta EnvCount
        lda Lives
        and #$30
        beq *+5
        jmp ReturnBank
        lda HeadY1
        sec
        sbc HeadY0
        clc
        adc #3
        cmp #7
        bcs Skip0
        tay
        lda Bits,y
        sta DYBit
        lda HeadX1
        sec
        sbc HeadX0
        clc
        adc #7
        cmp #15
        bcs Skip0
        sta DXIdx
        lda #1
        sta EnvCount
        ldy HeadDir0
        lda PtrLo,y
        sta Cptr
        lda PtrHi,y
        sta Cptr+1
        ldx HeadDir1
        lda Offset15,x
        clc
        adc DXIdx
        tay
        lda (Cptr),y
        and DYBit
        beq Skip0
        jmp ContactTouch
Skip0:
        lda YCoords+3
        cmp #193
        bcc *+5
        jmp Skip3
        lsr
        sec
        sbc HeadY0
        clc
        adc #3
        cmp #7
        bcs Skip1
        tay
        lda Bits,y
        sta DYBit
        lda XCoords+3
        asl
        asl
        asl
        clc
        adc #23
        sec
        sbc HeadX0
        cmp #15
        bcs Skip1
        sta DXIdx
        lda #1
        sta EnvCount
        ldy HeadDir0
        lda PtrLo,y
        sta Cptr
        lda PtrHi,y
        sta Cptr+1
        ldx #4
        lda #$3c
        clc
        adc DXIdx
        tay
        lda (Cptr),y
        and DYBit
        beq Skip1
        jmp ContactTouch
Skip1:
        lda YCoords+4
        cmp #193
        bcc *+5
        jmp Skip3
        lsr
        sec
        sbc HeadY0
        clc
        adc #3
        cmp #7
        bcs Skip2
        tay
        lda Bits,y
        sta DYBit
        lda XCoords+4
        asl
        asl
        asl
        clc
        adc #23
        sec
        sbc HeadX0
        cmp #15
        bcs Skip2
        sta DXIdx
        lda #1
        sta EnvCount
        ldy HeadDir0
        lda PtrLo,y
        sta Cptr
        lda PtrHi,y
        sta Cptr+1
        ldx #4
        lda #$3c
        clc
        adc DXIdx
        tay
        lda (Cptr),y
        and DYBit
        beq Skip2
        jmp ContactTouch
Skip2:
        lda YCoords+5
        cmp #193
        bcs Skip3
        lsr
        sec
        sbc HeadY0
        clc
        adc #3
        cmp #7
        bcs Skip3
        tay
        lda Bits,y
        sta DYBit
        lda XCoords+5
        asl
        asl
        asl
        clc
        adc #23
        sec
        sbc HeadX0
        cmp #15
        bcs Skip3
        sta DXIdx
        lda #1
        sta EnvCount
        ldy HeadDir0
        lda PtrLo,y
        sta Cptr
        lda PtrHi,y
        sta Cptr+1
        ldx #4
        lda #$3c
        clc
        adc DXIdx
        tay
        lda (Cptr),y
        and DYBit
        beq Skip3
        jmp ContactTouch
Skip3:
        lda YCoords+0
        cmp #193
        bcc *+5
        jmp ContactDone
        lsr
        sta DXIdx
        lda HeadY1
        sec
        sbc DXIdx
        clc
        adc #3
        cmp #7
        bcs Skip4
        tay
        lda Bits,y
        sta DYBit
        lda XCoords+0
        asl
        asl
        asl
        clc
        adc #9
        sta DXIdx
        lda HeadX1
        sec
        sbc DXIdx
        cmp #15
        bcs Skip4
        sta DXIdx
        lda #1
        sta EnvCount
        lda #<Contact4
        sta Cptr
        lda #>Contact4
        sta Cptr+1
        ldx HeadDir1
        lda Offset15,x
        clc
        adc DXIdx
        tay
        lda Contact4,y
        and DYBit
        beq Skip4
        jmp ContactTouch
Skip4:
        lda XCoords+3
        cmp XCoords+0
        bne Skip5
        lda YCoords+3
        cmp #193
        bcs Skip7
        adc #7
        sec
        sbc YCoords+0
        cmp #15
        bcs Skip5
Env5: jmp Env15
Skip5:
        lda XCoords+4
        cmp XCoords+0
        bne Skip6
        lda YCoords+4
        cmp #193
        bcs Skip7
        adc #7
        sec
        sbc YCoords+0
        cmp #15
        bcs Skip6
Env6: jmp Env15
Skip6:
        lda XCoords+5
        cmp XCoords+0
        bne Skip7
        lda YCoords+5
        cmp #193
        bcs Skip7
        adc #7
        sec
        sbc YCoords+0
        cmp #15
        bcs Skip7
Env7: jmp Env15
Skip7:
        lda YCoords+1
        cmp #193
        bcc *+5
        jmp ContactDone
        lsr
        sta DXIdx
        lda HeadY1
        sec
        sbc DXIdx
        clc
        adc #3
        cmp #7
        bcs Skip8
        tay
        lda Bits,y
        sta DYBit
        lda XCoords+1
        asl
        asl
        asl
        clc
        adc #9
        sta DXIdx
        lda HeadX1
        sec
        sbc DXIdx
        cmp #15
        bcs Skip8
        sta DXIdx
        lda #1
        sta EnvCount
        lda #<Contact4
        sta Cptr
        lda #>Contact4
        sta Cptr+1
        ldx HeadDir1
        lda Offset15,x
        clc
        adc DXIdx
        tay
        lda Contact4,y
        and DYBit
        beq Skip8
        jmp ContactTouch
Skip8:
        lda XCoords+3
        cmp XCoords+1
        bne Skip9
        lda YCoords+3
        cmp #193
        bcs Skip11
        adc #7
        sec
        sbc YCoords+1
        cmp #15
        bcs Skip9
Env9: jmp Env15
Skip9:
        lda XCoords+4
        cmp XCoords+1
        bne Skip10
        lda YCoords+4
        cmp #193
        bcs Skip11
        adc #7
        sec
        sbc YCoords+1
        cmp #15
        bcs Skip10
Env10: jmp Env15
Skip10:
        lda XCoords+5
        cmp XCoords+1
        bne Skip11
        lda YCoords+5
        cmp #193
        bcs Skip11
        adc #7
        sec
        sbc YCoords+1
        cmp #15
        bcs Skip11
Env11: jmp Env15
Skip11:
        lda YCoords+2
        cmp #193
        bcc *+5
        jmp ContactDone
        lsr
        sta DXIdx
        lda HeadY1
        sec
        sbc DXIdx
        clc
        adc #3
        cmp #7
        bcs Skip12
        tay
        lda Bits,y
        sta DYBit
        lda XCoords+2
        asl
        asl
        asl
        clc
        adc #9
        sta DXIdx
        lda HeadX1
        sec
        sbc DXIdx
        cmp #15
        bcs Skip12
        sta DXIdx
        lda #1
        sta EnvCount
        lda #<Contact4
        sta Cptr
        lda #>Contact4
        sta Cptr+1
        ldx HeadDir1
        lda Offset15,x
        clc
        adc DXIdx
        tay
        lda Contact4,y
        and DYBit
        beq Skip12
        jmp ContactTouch
Skip12:
        lda XCoords+3
        cmp XCoords+2
        bne Skip13
        lda YCoords+3
        cmp #193
        bcs Skip15
        adc #7
        sec
        sbc YCoords+2
        cmp #15
        bcs Skip13
Env13: jmp Env15
Skip13:
        lda XCoords+4
        cmp XCoords+2
        bne Skip14
        lda YCoords+4
        cmp #193
        bcs Skip15
        adc #7
        sec
        sbc YCoords+2
        cmp #15
        bcs Skip14
Env14: jmp Env15
Skip14:
        lda XCoords+5
        cmp XCoords+2
        bne Skip15
        lda YCoords+5
        cmp #193
        bcs Skip15
        adc #7
        sec
        sbc YCoords+2
        cmp #15
        bcs Skip15
Env15: lda #1
        sta EnvCount
        sta TouchCount
Skip15:
ContactDone: jmp ReturnBank
ContactTouch:
        lda #1
        sta TouchCount
        jmp ReturnBank
Bits:
        .byte $01,$02,$04,$08,$10,$20,$40
Offset15:
        .byte $00,$0f,$1e,$2d,$3c
PtrLo: .byte <Contact0,<Contact1,<Contact2,<Contact3,<Contact4
PtrHi: .byte >Contact0,>Contact1,>Contact2,>Contact3,>Contact4
; Result-only board replacement: 136 WSYNC rows between the
; same header/HUD phases. Does not borrow prepared score pointers.
ResultBoard:
        sta $02
        lda #0
        sta $0a
        lda FreightQueue
        and #3
        tax
        ldy ResultGroup-1,x
ResultChosen:
        jsr ResultIntro
        ldx #5
        stx Row
ResultRow:
        ldx #5
ResultLine:
        sta $02
        lda ResultPF0,y
        sta $0d
        lda ResultPF1,y
        sta $0e
        lda ResultPF2,y
        sta $0f
        REPEAT 7
        nop
        REPEND
        lda ResultPF3,y
        sta $0d
        lda ResultPF4,y
        sta $0e
        lda ResultPF5,y
        sta $0f
        dex
        bne ResultLine
        iny
        dec Row
        bne ResultRow
        sta $02
        ldx #15
        cpy #20
        beq ResultBottom
        lda #HUD_INK          ; paint only winner, not the restart prompt
        sta $08
        jsr ResultClear
        ldy #15
        ldx #5
        stx Row
        bne ResultRow
ResultBottom:
        ldx #41
        jsr ResultClear
        jmp ResultReturn
ResultGroup: .byte 0,5,10
ResultBlank:
        sta $02
ResultClear:
        lda #0
        sta $0d
        sta $0e
        sta $0f
        dex
        bne ResultBlank
        rts
ResultPF0:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$e0,$20,$60,$20,$20
ResultPF1:
        .byte $c4,$ac,$c4,$84,$8e,$ce,$a2,$c4,$88,$8e,$01,$01,$01,$01,$01,$76,$25,$26,$25,$75
ResultPF2:
        .byte $10,$10,$50,$50,$a0,$10,$10,$50,$50,$a0,$19,$aa,$9a,$aa,$a9,$0e,$02,$06,$02,$0e
ResultPF3:
        .byte $d0,$90,$90,$90,$c0,$d0,$90,$90,$90,$c0,$90,$a0,$b0,$a0,$20,$e0,$e0,$a0,$a0,$a0
        align 256
Contact0:
        .byte $00,$0c,$1e,$3e,$3f,$3f,$7e,$7f,$3f,$7e,$7e,$3e,$3c,$18,$00,$00
        .byte $00,$0e,$1f,$3f,$7f,$7e,$3f,$7f,$7f,$3e,$3e,$1e,$0c,$00,$00,$00
        .byte $1c,$3e,$7f,$3f,$3f,$7e,$3e,$3e,$7c,$3c,$3c,$18,$10,$00,$00,$38
        .byte $7c,$7e,$3f,$7f,$7f,$7e,$3e,$7e,$7c,$38,$30,$00,$00,$3e,$7f,$7f
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7e,$3e,$3c
Contact1:
        .byte $00,$18,$3c,$3e,$3e,$7f,$7f,$7e,$3f,$7f,$7e,$7c,$38,$00,$00,$00
        .byte $00,$1c,$3e,$7f,$7f,$7f,$3e,$7f,$7f,$7f,$3e,$1c,$00,$00,$00,$00
        .byte $38,$7c,$7e,$3f,$7f,$7f,$7e,$3e,$7e,$7c,$38,$30,$00,$00,$00,$70
        .byte $78,$7c,$3e,$7f,$7f,$7f,$3e,$7c,$78,$70,$00,$00,$00,$7c,$7e,$7f
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7c,$00
Contact2:
        .byte $04,$0c,$1e,$1e,$1f,$3e,$3e,$3f,$7e,$7e,$7f,$3e,$1c,$00,$00,$00
        .byte $06,$0e,$1f,$3f,$3e,$3f,$7f,$7f,$7e,$3f,$1f,$0e,$00,$00,$00,$0c
        .byte $1e,$3e,$3f,$3f,$7e,$7f,$3f,$7e,$7e,$3e,$3c,$18,$00,$00,$18,$3c
        .byte $3e,$3e,$7f,$7f,$7e,$3f,$7f,$7e,$7c,$38,$00,$00,$1e,$3e,$3f,$3f
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3e,$00
        org $f4e1
BallInit:
        lda #70
        sta $f1
        lda #108
        sta $f2
        lda #0
        sta $ef
        lda #$f4
        sta $f0
BallPrepareReturn:
        jmp ReturnBank
BallPrepareTail:
        ldx $f2
        bpl BallPrepareReturn
        jmp BallPrepareGateway
        org $f4fd
BallPrepareGateway:
        lda $fff9
        align 256
Contact3:
        .byte $00,$06,$0e,$1f,$3f,$3e,$3f,$7f,$7f,$7e,$3f,$1f,$0e,$00,$00,$00
        .byte $00,$07,$0f,$1f,$3e,$7f,$7f,$7f,$3e,$1f,$0f,$07,$00,$00,$00,$00
        .byte $0e,$1f,$3f,$7f,$7e,$3f,$7f,$7f,$3e,$3e,$1e,$0c,$00,$00,$00,$1c
        .byte $3e,$7f,$7f,$7f,$3e,$7f,$7f,$7f,$3e,$1c,$00,$00,$00,$1f,$3f,$7f
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3f,$1f,$00
Contact4:
        .byte $1e,$3e,$3f,$3f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3e,$00,$00
        .byte $1f,$3f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$3f,$1f,$00,$00,$3e
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7e,$3e,$3c,$00,$7c,$7e
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7e,$7c,$00,$7f,$7f,$7f,$7f
        .byte $7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f,$7f
Pool=$80
Blocked=$90
PoolN=$a0
DrawN=$a1
RankID=$d9
Chosen0=$a3
Chosen1=$a4
Chosen2=$a5
Seat=$da
Node=$db
Incoming=$dc
Allowed=$dd
DefaultDir=$de
AltDir=$df
CostPtr=$e0
CostA=$e2
CostB=$e3
Temp=$e4
Commit:
        lda FreightClock
        beq FreightTickDone
        dec FreightClock
FreightTickDone:
        lda Lives
        and #$10
        bne SkipShift0
        lda Hist0+2
        sta Hist0+3
        lda Hist0+1
        sta Hist0+2
        lda Hist0+0
        sta Hist0+1
        lda Hist0+4
        sta Hist0+0
SkipShift0:
        lda Lives
        and #$20
        bne SkipShift1
        lda Hist1+2
        sta Hist1+3
        lda Hist1+1
        sta Hist1+2
        lda Hist1+0
        sta Hist1+1
        lda Hist1+4
        sta Hist1+0
SkipShift1:
        lda Goods2
        and #$70
        bne CommitKeepPool
        sta $f5
CommitKeepPool:
        lda #0
        sta Seat
        lda Lives
        and #$10
        bne SkipRoute0
        ldx Hist0
        lda Hist0+1
        jsr SelectRoute
        sta Hist0+4
SkipRoute0:
        lda Lives
        and #$20
        bne CommitDone
RouteDuo:
        lda #1
        sta Seat
        ldx Hist1
        lda Hist1+1
        jsr SelectRoute
StoreRoute1:
        sta Hist1+4
CommitDone:jmp ReturnBank
SelectRoute:stx Node
        sta Temp
        txa
        sec
        sbc Temp
        ldy #0
        cmp #1
        beq GotDir
        iny
        cmp #16
        beq GotDir
        iny
        cmp #255
        beq GotDir
        iny
GotDir:sty Incoming
        lda BackMask,y
        and NeighborMask,x
        sta Allowed
        lda DirBit,y
        and Allowed
        bne DefaultReady
        iny
        tya
        and #3
        tay
        lda DirBit,y
        and Allowed
        bne DefaultReady
        lda Allowed
        tax
        ldy FirstDir,x
DefaultReady:lda DirBit,y
        cmp Allowed
        beq UseY
        sty DefaultDir
        lda Seat
        beq ReadLeft
        bit Lives
        bpl AI
        lda $280
        and #15
        bpl ReadDir
ReadLeft:
        lda $280
        lsr
        lsr
        lsr
        lsr
ReadDir:tax
        ldy InputDir,x
        bmi UseDefault
        lda DirBit,y
        and Allowed
        bne UseY
UseDefault:ldy DefaultDir
UseY:   lda Delta,y
        clc
        adc Node
        rts
AI:     lda DirBit,y
        eor #15
        and Allowed
        beq UseDefault
        tax
        lda FirstDir,x
        sta AltDir
        ldx Node
        lda JuncID,x
        asl
        asl
        ora Incoming
        tax
        lda StateID,x
        tax
        lda Cost0Lo,x
        sta CostPtr
        lda Cost0Hi,x
        sta CostPtr+1
        stx Temp
        jsr MinCost
        sta CostA
        ldx Temp
        lda Cost1Lo,x
        sta CostPtr
        lda Cost1Hi,x
        sta CostPtr+1
        jsr MinCost
        sta CostB
        cmp CostA
        bcs UseDefault
        ldy AltDir
        jmp UseY
MinCost:
        lda Joy1
        and #$78
        beq SeekFree
        ldy #16
        lda (CostPtr),y
        rts
SeekFree:
        lda #$ff
        sta RankID
        lda Goods2
        and #$10
        bne MinSkip0
        lda Goods01
        and #15
        tay
        lda (CostPtr),y
        sta RankID
MinSkip0:
        lda Goods2
        and #$20
        bne MinSkip1
        lda Goods01
        lsr
        lsr
        lsr
        lsr
        tay
        lda (CostPtr),y
        cmp RankID
        bcs MinSkip1
        sta RankID
MinSkip1:
        lda Goods2
        and #$40
        bne MinSkip2
        lda Goods2
        and #15
        tay
        lda (CostPtr),y
        cmp RankID
        bcc MinReturn
MinSkip2:lda RankID
MinReturn:rts
Eligible=$f4
EligibleH=$f5
NValid=$db
Rank=$dc
Prepare:
        ; AI now computes on the committed node; this phase owns eligibility only.
        lda FreightQueue
        beq PrepReady
        lda FreightClock
        cmp #2
        bcc PrepKeepEligibility
PrepReady:
        lda #$40
        sta $f5
PrepKeepEligibility:
        jmp BallPrepareTail
CGFree=$e5
CGSlot=$86
CGCount=$e8
CGTemp=$e9
CGNew=$ea
FillGoods:lda Goods2
        and #$70
        bne FillStart
        rts
FillStart:lda Goods01
        and #15
        sta CGFree
        lda Goods01
        lsr
        lsr
        lsr
        lsr
        sta CGFree+1
        lda Goods2
        and #15
        sta CGFree+2
        jsr CountPool
        sta CGCount
        ldx #0
FillSlot:
        lda Goods2
        and PendingSlot,x
        beq FillNext
        stx Temp
        jsr PickSite
        bcc FillFail
        ldx Temp
        sty CGFree,x
        lda Phase
        beq FillInitial
        lda PendingSlot,x
        eor #$ff
        and Goods2
        sta Goods2
        dec FreightQueue
        beq FillPack
        lda Seed
        and #FreightJitter
        adc #(FreightBase-1) ; successful PickSite left C set
        sta FreightClock
        bne FillPack
FillInitial:
        ; Exclude only before another pick. Last selected ID isn't read
        ; from Eligible between this return and rebuilding the next pool.
        lda Goods2
        and LaterSlot,x
        beq FillNext
        jsr ExcludeSite
        dec CGCount
FillNext:
        inx
        cpx #3
        bne FillSlot
FillPack:
        lda CGFree+1
        asl
        asl
        asl
        asl
        ora CGFree
        sta Goods01
        lda Goods2
        and #$f0
        ldy Phase
        bne PackRemaining
        and #$80
PackRemaining:
        ora CGFree+2
        sta Goods2
        rts
PendingSlot: .byte $10,$20,$40
LaterSlot: .byte $60,$40,$00
FillFail:lda Phase
        bne FillRetry
        lda Delay
        ora #$80
        sta Delay
FillRetry:
        rts
ExcludeSite:lda Eligible
        and ClearLo,y
        sta Eligible
        lda EligibleH
        and ClearHi,y
        sta EligibleH
        rts
CountPool:lda Eligible
        and #15
        tax
        lda Pop4,x
        sta NValid
        lda Eligible
        lsr
        lsr
        lsr
        lsr
        tax
        lda Pop4,x
        clc
        adc NValid
        sta NValid
        lda EligibleH
        and #15
        tax
        lda Pop4,x
        clc
        adc NValid
        sta NValid
        lda EligibleH
        lsr
        lsr
        lsr
        lsr
        tax
        lda Pop4,x
        clc
        adc NValid
        sta NValid
        rts
PickSite:lda CGCount
        bne PickNonEmpty
        clc
        rts
PickNonEmpty:sta NValid
        ldx Seed
        lda Jump7,x
        sta Seed
        lda #0
        lsr NValid
        bcc PickShift0
        clc
        adc Seed
PickShift0:ror
        lsr NValid
        bcc PickShift1
        clc
        adc Seed
PickShift1:ror
        lsr NValid
        bcc PickShift2
        clc
        adc Seed
PickShift2:ror
        lsr NValid
        bcc PickShift3
        clc
        adc Seed
PickShift3:ror
        lsr NValid
        bcc PickShift4
        clc
        adc Seed
PickShift4:ror
        lsr
        lsr
        lsr
        tay
        lda #0
        sta CGNew
        lda Eligible
        and #15
        tax
        tya
        sec
        sbc Pop4,x
        bcc PickNibble
        tay
        lda #4
        sta CGNew
        lda Eligible
        lsr
        lsr
        lsr
        lsr
        tax
        tya
        sec
        sbc Pop4,x
        bcc PickNibble
        tay
        lda #8
        sta CGNew
        lda EligibleH
        and #15
        tax
        tya
        sec
        sbc Pop4,x
        bcc PickNibble
        tay
        lda #12
        sta CGNew
        lda EligibleH
        lsr
        lsr
        lsr
        lsr
        tax
PickNibble:txa
        asl
        asl
        sta CGTemp
        tya
        ora CGTemp
        tax
        lda SelectBit,x
        clc
        adc CGNew
        tay
        sec
        rts
SelectBit:
        .byte $ff,$ff,$ff,$ff,$00,$ff,$ff,$ff,$01,$ff,$ff,$ff,$00,$01,$ff,$ff
        .byte $02,$ff,$ff,$ff,$00,$02,$ff,$ff,$01,$02,$ff,$ff,$00,$01,$02,$ff
        .byte $03,$ff,$ff,$ff,$00,$03,$ff,$ff,$01,$03,$ff,$ff,$00,$01,$03,$ff
        .byte $02,$03,$ff,$ff,$00,$02,$03,$ff,$01,$02,$03,$ff,$00,$01,$02,$03
ClearLo:
        .byte $fe,$fd,$fb,$f7,$ef,$df,$bf,$7f,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
ClearHi:
        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$fe,$fd,$fb,$f7,$ef,$df,$bf,$7f
Pop4:
        .byte $00,$01,$01,$02,$01,$02,$02,$03,$01,$02,$02,$03,$02,$03,$03,$04
ColdReadyAddress=$fd8f
HUD_BOOT_INK=$2a
        org $f90a
HudTripleProof2:
        lda #91
        cmp $84             ; Ends+4. The three following spans cover the gate.
        bcc HudTripleReject2
        lda $87             ; Ends+7
        cmp #100
        bcc HudTripleReject2
        lda $98             ; Left+5
        ora $ab             ; Right+5
        ora $99
        ora $ac
        ora $9a
        ora $ad
        cmp #1              ; only 00/01 masks and not all empty
        bne HudTripleReject2
        lda $df             ; original ArtPtr normalized P1 start
        sbc #84             ; equal CMP #1 has carry set
        cmp #16
        bcc HudTripleReject2
        jmp HudTriplePassTiming2
        org $f932
HudTripleReject2:
        sta $02             ; enter existing HUD preproof scanline y59
HudTripleRejectBank2:
        sta $fff9           ; Bank3 F937: resume the existing selector
        org $f937
HudTriplePassBank2:
        sta $fff9           ; Bank3 F93A: commit existing pure renderer
        org $f940
HudTripleEnter2:
        bit Lives
        bvs HudTripleReject2
        jmp HudTripleProof2
HudTriplePassTiming2:
        sta $02              ; keep original HudGateWait WSYNC -> y59
        sta $02              ; keep original HShow1 WSYNC -> y60
        jmp HudTriplePassBank2
        org $f952
NeighborMask:
        .byte $03,$05,$05,$05,$05,$05,$05,$05,$05,$05,$06,$00,$00,$00,$00,$00
        .byte $0a,$00,$00,$00,$00,$00,$00,$00,$00,$00,$0a,$00,$00,$00,$00,$00
        .byte $0a,$00,$00,$00,$00,$00,$00,$00,$00,$00,$0a,$00,$00,$00,$00,$00
        .byte $0b,$05,$07,$05,$05,$05,$05,$05,$07,$05,$0e,$00,$00,$00,$00,$00
        .byte $0a,$00,$0a,$00,$00,$00,$00,$00,$0a,$00,$0a,$00,$00,$00,$00,$00
        .byte $0b,$05,$0d,$05,$05,$05,$05,$05,$0d,$05,$0e,$00,$00,$00,$00,$00
        .byte $0a,$00,$00,$00,$00,$00,$00,$00,$00,$00,$0a,$00,$00,$00,$00,$00
        .byte $0a,$00,$00,$00,$00,$00,$00,$00,$00,$00,$0a,$00,$00,$00,$00,$00
        .byte $09,$05,$05,$05,$05,$05,$05,$05,$05,$05,$0c
JuncID:
; Entries $00..$2f cannot reach AI: both original degree <= 2 and
; legal incoming remove one edge before the JuncID load.
ColdPowerSetup: sei
        cld
        ldx #$ff
        txs
        lda #0
        ldx #$7f
Clear: sta $80,x
        dex
        bpl Clear
        ldx #$2c
CT:     sta $00,x
        dex
        bpl CT
        lda #1
        sta $0a
        lda #HUD_BOOT_INK
        sta $08
        lda #$1e
        sta $06
        lda #$9c
        sta $07
        jmp ColdPowerTail
        org JuncID+$30


        .byte $00,$ff,$01,$ff,$ff,$ff,$ff,$ff,$02,$ff,$03,$ff,$ff,$ff,$ff,$ff
; Entire row $40..$4f has degree <= 2.
RefillCheck:
        lda FreightQueue
        beq RefillNo
        lda FreightClock
        bne RefillNo
        jmp RefillPhase1
RefillNo:
        jmp PoolBank
        org JuncID+$50
        .byte $04,$ff,$05,$ff,$ff,$ff,$ff,$ff,$06,$ff,$07,$ff,$ff,$ff,$ff,$ff
; Entries $60..$7f are likewise unreachable for route choice.
ColdPowerTail:
        lda #$a5
        ldx #4
Guard:  sta $ef,x
        sta $f6,x
        sta $fb,x
        dex
        bpl Guard
        lda #18
        sta Seed
        lda #$20               ; as original ColdPowerOn: require a release before FIRE
        sta Lives
        lda #>(ColdReadyAddress-1)
        pha
        lda #<(ColdReadyAddress-1)
        pha
        jmp ReturnBank
        org JuncID+$80

        .byte $ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff,$ff
StateID:
        .byte $ff,$00,$01,$02,$03,$ff,$04,$05,$06,$ff,$07,$08,$09,$0a,$ff,$0b
        .byte $ff,$0c,$0d,$0e,$0f,$10,$11,$ff,$12,$13,$14,$ff,$15,$16,$ff,$17
DirBit:
        .byte $01,$02,$04,$08
BackMask:
        .byte $0b,$07,$0e,$0d
FirstDir:
        .byte $ff,$00,$01,$00,$02,$00,$01,$00,$03,$00,$01,$00,$02,$00,$01,$00
InputDir:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$01,$01,$03,$ff
Delta:
        .byte $01,$10,$ff,$f0
Jump7:
        .byte $00,$c8,$e1,$29,$b3,$7b,$52,$9a,$17,$df,$f6,$3e,$a4,$6c,$45,$8d
        .byte $2e,$e6,$cf,$07,$9d,$55,$7c,$b4,$39,$f1,$d8,$10,$8a,$42,$6b,$a3
        .byte $5c,$94,$bd,$75,$ef,$27,$0e,$c6,$4b,$83,$aa,$62,$f8,$30,$19,$d1
        .byte $72,$ba,$93,$5b,$c1,$09,$20,$e8,$65,$ad,$84,$4c,$d6,$1e,$37,$ff
        .byte $b8,$70,$59,$91,$0b,$c3,$ea,$22,$af,$67,$4e,$86,$1c,$d4,$fd,$35
        .byte $96,$5e,$77,$bf,$25,$ed,$c4,$0c,$81,$49,$60,$a8,$32,$fa,$d3,$1b
        .byte $e4,$2c,$05,$cd,$57,$9f,$b6,$7e,$f3,$3b,$12,$da,$40,$88,$a1,$69
        .byte $ca,$02,$2b,$e3,$79,$b1,$98,$50,$dd,$15,$3c,$f4,$6e,$a6,$8f,$47
        .byte $01,$c9,$e0,$28,$b2,$7a,$53,$9b,$16,$de,$f7,$3f,$a5,$6d,$44,$8c
        .byte $2f,$e7,$ce,$06,$9c,$54,$7d,$b5,$38,$f0,$d9,$11,$8b,$43,$6a,$a2
        .byte $5d,$95,$bc,$74,$ee,$26,$0f,$c7,$4a,$82,$ab,$63,$f9,$31,$18,$d0
        .byte $73,$bb,$92,$5a,$c0,$08,$21,$e9,$64,$ac,$85,$4d,$d7,$1f,$36,$fe
        .byte $b9,$71,$58,$90,$0a,$c2,$eb,$23,$ae,$66,$4f,$87,$1d,$d5,$fc,$34
        .byte $97,$5f,$76,$be,$24,$ec,$c5,$0d,$80,$48,$61,$a9,$33,$fb,$d2,$1a
        .byte $e5,$2d,$04,$cc,$56,$9e,$b7,$7f,$f2,$3a,$13,$db,$41,$89,$a0,$68
        .byte $cb,$03,$2a,$e2,$78,$b0,$99,$51,$dc,$14,$3d,$f5,$6f,$a7,$8e,$46
Cost0Lo: .byte <(Costs0+0),<(Costs0+17),<(Costs0+34),<(Costs0+51),<(Costs0+68),<(Costs0+85),<(Costs0+102),<(Costs0+119),<(Costs0+136),<(Costs0+153),<(Costs0+170),<(Costs0+187),<(Costs0+204),<(Costs0+221),<(Costs0+238),<(Costs0+255),<(Costs0+272),<(Costs0+289),<(Costs0+306),<(Costs0+323),<(Costs0+340),<(Costs0+357),<(Costs0+374),<(Costs0+391)
Cost0Hi: .byte >(Costs0+0),>(Costs0+17),>(Costs0+34),>(Costs0+51),>(Costs0+68),>(Costs0+85),>(Costs0+102),>(Costs0+119),>(Costs0+136),>(Costs0+153),>(Costs0+170),>(Costs0+187),>(Costs0+204),>(Costs0+221),>(Costs0+238),>(Costs0+255),>(Costs0+272),>(Costs0+289),>(Costs0+306),>(Costs0+323),>(Costs0+340),>(Costs0+357),>(Costs0+374),>(Costs0+391)
Cost1Lo: .byte <(Costs1+0),<(Costs1+17),<(Costs1+34),<(Costs1+51),<(Costs1+68),<(Costs1+85),<(Costs1+102),<(Costs1+119),<(Costs1+136),<(Costs1+153),<(Costs1+170),<(Costs1+187),<(Costs1+204),<(Costs1+221),<(Costs1+238),<(Costs1+255),<(Costs1+272),<(Costs1+289),<(Costs1+306),<(Costs1+323),<(Costs1+340),<(Costs1+357),<(Costs1+374),<(Costs1+391)
Cost1Hi: .byte >(Costs1+0),>(Costs1+17),>(Costs1+34),>(Costs1+51),>(Costs1+68),>(Costs1+85),>(Costs1+102),>(Costs1+119),>(Costs1+136),>(Costs1+153),>(Costs1+170),>(Costs1+187),>(Costs1+204),>(Costs1+221),>(Costs1+238),>(Costs1+255),>(Costs1+272),>(Costs1+289),>(Costs1+306),>(Costs1+323),>(Costs1+340),>(Costs1+357),>(Costs1+374),>(Costs1+391)
Costs0:
        .byte $0a,$0e,$10,$11,$06,$06,$09,$0d,$01,$05,$08,$0a,$05,$08,$0a,$0e
        .byte $06,$02,$06,$08,$0b,$18,$16,$13,$0f,$1b,$17,$14,$12,$1d,$1a,$18
        .byte $14,$14,$02,$06,$08,$0b,$18,$16,$13,$0f,$1b,$17,$14,$12,$1d,$1a
        .byte $18,$14,$14,$14,$10,$0e,$0b,$10,$00,$03,$07,$0f,$0b,$08,$08,$13
        .byte $12,$10,$0c,$02,$04,$08,$0a,$0d,$00,$08,$0b,$0f,$03,$07,$0a,$0c
        .byte $07,$0a,$0c,$10,$08,$14,$10,$0e,$0b,$10,$00,$03,$07,$0f,$0b,$08
        .byte $08,$13,$12,$10,$0c,$02,$0e,$0a,$08,$05,$0e,$0c,$09,$01,$0d,$09
        .byte $06,$04,$0f,$0c,$0a,$06,$08,$0a,$0e,$10,$13,$06,$04,$01,$11,$09
        .byte $09,$0c,$0e,$0d,$10,$12,$12,$02,$0e,$0a,$08,$05,$0e,$0c,$09,$01
        .byte $0d,$09,$06,$04,$0f,$0c,$0a,$06,$08,$10,$10,$0e,$0b,$0c,$0a,$07
        .byte $07,$0b,$07,$04,$02,$0d,$0a,$08,$04,$06,$10,$10,$0e,$0b,$0c,$0a
        .byte $07,$07,$0b,$07,$04,$02,$0d,$0a,$08,$04,$06,$0c,$08,$06,$03,$10
        .byte $12,$15,$19,$11,$15,$18,$1a,$15,$18,$1a,$1e,$14,$1e,$1a,$18,$15
        .byte $1a,$18,$15,$11,$19,$15,$12,$10,$03,$06,$08,$0c,$14,$04,$08,$0a
        .byte $0d,$02,$04,$07,$0b,$07,$07,$0a,$0c,$0b,$0e,$10,$10,$06,$04,$08
        .byte $0a,$0d,$02,$04,$07,$0b,$07,$07,$0a,$0c,$0b,$0e,$10,$10,$06,$12
        .byte $12,$10,$0d,$0e,$0c,$09,$09,$11,$01,$04,$06,$13,$10,$0e,$0a,$02
        .byte $06,$0a,$0c,$0f,$04,$06,$09,$0d,$01,$09,$0c,$0e,$05,$08,$0a,$0e
        .byte $08,$06,$0a,$0c,$0f,$04,$06,$09,$0d,$01,$09,$0c,$0e,$05,$08,$0a
        .byte $0e,$08,$10,$0c,$0a,$07,$0c,$0a,$07,$03,$0f,$0b,$08,$00,$0d,$0a
        .byte $08,$04,$08,$0c,$10,$12,$13,$08,$08,$0b,$0f,$07,$03,$00,$10,$0b
        .byte $0e,$10,$14,$02,$0c,$10,$12,$13,$08,$08,$0b,$0f,$07,$03,$00,$10
        .byte $0b,$0e,$10,$14,$02,$14,$18,$1a,$1d,$12,$14,$17,$1b,$0f,$13,$16
        .byte $18,$0b,$08,$06,$02,$14,$14,$18,$1a,$1d,$12,$14,$17,$1b,$0f,$13
        .byte $16,$18,$0b,$08,$06,$02,$14,$0e,$0a,$08,$05,$0a,$08,$05,$01,$0d
        .byte $09,$06,$06,$11,$10,$0e,$0a,$06
Costs1:
        .byte $0a,$0e,$10,$0d,$00,$02,$05,$09,$05,$05,$08,$0a,$09,$0c,$0e,$0e
        .byte $04,$0a,$0e,$10,$11,$06,$06,$09,$0d,$01,$05,$08,$0a,$05,$08,$0a
        .byte $0e,$06,$0a,$0e,$10,$0d,$00,$02,$05,$09,$05,$05,$08,$0a,$09,$0c
        .byte $0e,$0e,$04,$08,$0c,$0e,$0f,$06,$08,$0b,$0b,$03,$03,$06,$08,$07
        .byte $0a,$0c,$0c,$04,$08,$0c,$0e,$0f,$06,$08,$0b,$0b,$03,$03,$06,$08
        .byte $07,$0a,$0c,$0c,$04,$04,$08,$0a,$0d,$00,$08,$0b,$0f,$03,$07,$0a
        .byte $0c,$07,$0a,$0c,$10,$08,$0e,$0e,$0c,$09,$0a,$0a,$09,$05,$09,$05
        .byte $02,$02,$0d,$0c,$0a,$06,$04,$0e,$0e,$0c,$09,$0a,$0a,$09,$05,$09
        .byte $05,$02,$02,$0d,$0c,$0a,$06,$04,$0a,$0e,$10,$13,$06,$04,$01,$11
        .byte $09,$09,$0c,$0e,$0d,$10,$12,$12,$02,$0c,$08,$06,$03,$10,$12,$15
        .byte $19,$11,$15,$18,$1a,$15,$18,$1a,$1e,$14,$0c,$10,$0e,$0b,$08,$06
        .byte $03,$07,$0b,$07,$04,$04,$0f,$0e,$0c,$08,$04,$0c,$10,$0e,$0b,$08
        .byte $06,$03,$07,$0b,$07,$04,$04,$0f,$0e,$0c,$08,$04,$08,$0c,$0e,$0f
        .byte $04,$04,$07,$0b,$07,$03,$06,$08,$0b,$0e,$10,$0c,$04,$1e,$1a,$18
        .byte $15,$1a,$18,$15,$11,$19,$15,$12,$10,$03,$06,$08,$0c,$14,$08,$0c
        .byte $0e,$0f,$04,$04,$07,$0b,$07,$03,$06,$08,$0b,$0e,$10,$0c,$04,$06
        .byte $0a,$0c,$0d,$02,$02,$05,$09,$05,$09,$0a,$0a,$09,$0c,$0e,$0e,$04
        .byte $12,$12,$10,$0d,$0e,$0c,$09,$09,$11,$01,$04,$06,$13,$10,$0e,$0a
        .byte $02,$06,$0a,$0c,$0d,$02,$02,$05,$09,$05,$09,$0a,$0a,$09,$0c,$0e
        .byte $0e,$04,$0c,$0c,$0a,$07,$08,$06,$03,$03,$0b,$0b,$08,$06,$0f,$0e
        .byte $0c,$08,$04,$10,$0c,$0a,$07,$0c,$0a,$07,$03,$0f,$0b,$08,$00,$0d
        .byte $0a,$08,$04,$08,$0c,$0c,$0a,$07,$08,$06,$03,$03,$0b,$0b,$08,$06
        .byte $0f,$0e,$0c,$08,$04,$0e,$0a,$08,$05,$0a,$08,$05,$01,$0d,$09,$06
        .byte $06,$11,$10,$0e,$0a,$06,$0e,$0e,$0c,$09,$0a,$08,$05,$05,$09,$05
        .byte $02,$00,$0d,$10,$0e,$0a,$04,$0e,$0e,$0c,$09,$0a,$08,$05,$05,$09
        .byte $05,$02,$00,$0d,$10,$0e,$0a,$04
        include "freight-timing.inc"
RefillPhase1:
        jsr FillGoods
        lda #0
        sta $f5
        lda #1
        sta Flags
        jmp PoolBank
        org $ff52
ResultIntro:
        cpy #10               ; tie retains current original HUD ink
        beq ResultIntroBlank
        lda #LOCO_RED
        cpy #0                ; consume existing score-selected row group
        beq ResultIntroWrite
        lda #LOCO_TURQUOISE
ResultIntroWrite:
        sta $08
ResultIntroBlank:
        ldx #29
        jmp ResultBlank      ; tail call, original stack depth
        org $ff66
        jmp ResultBoard
ResultReturn:
        lda $fff6
ResultPF4:
        .byte $a2,$32,$2a,$26,$a2,$a2,$32,$2a,$26,$a2,$10,$10,$50,$50,$a0,$74,$46,$65,$44,$74
        org $ff80
RuleBank: lda $fff7
        jmp $fc00
        org $ff86
ReleaseBank: lda $fff7
        jmp $fd20
        org $ff8c
GoodsBank: lda $fff9
        jmp $fc00
PoolBank: lda $fff7
        jmp RefillCheck
        org $ff98
InitialFillBank: lda $fff8
        jmp $ff9e
        org $ff9e
        jsr FillGoods
        jmp BallInit
        org $ffa4
AudioBank: lda $fff7
        jmp $fe62
        org $ffaa
ResultPF5:
        .byte $07,$01,$03,$04,$07,$07,$01,$03,$04,$07,$00,$00,$00,$00,$00,$2a,$2a,$2a,$2b,$3a
        org $ffc0
ResetStub: lda $fff8
        jmp ColdPowerSetup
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
