# Reproducerbara forskningskällor – Final Convergence

Full source and intermediate listings in archive. Paths reference the prior frozen research archive and approved toolchain; GitHub portable B1/B4/B5 generators are the native build route. Local harness is bounded, not full emulator.

## B2MAP.patch
SHA-256 `7fc2efe81e8da230e83c11532872479b4cff1b4e18a4cd8c49d85c5bf5c9d593`
```diff
--- tables.inc
+++ tables.inc
@@ -1,11 +1,17 @@
         IF BANK = 0
 GraphPacked:
-        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
-        .byte $00,$11,$15,$11,$11,$15,$11,$31,$00,$04,$03,$00,$00,$03,$00,$30
-        .byte $00,$04,$03,$00,$00,$03,$00,$30,$00,$04,$11,$11,$15,$11,$11,$31
-        .byte $00,$04,$00,$00,$03,$00,$00,$30,$00,$04,$00,$00,$03,$00,$00,$30
-        .byte $00,$04,$00,$00,$11,$11,$11,$31,$00,$04,$00,$00,$00,$00,$00,$30
-        .byte $00,$24,$22,$22,$22,$22,$22,$22,$00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$11,$15,$11,$11,$15,$11,$31
+        .byte $00,$04,$03,$00,$00,$03,$10,$31
+        .byte $00,$04,$03,$00,$00,$03,$40,$30
+        .byte $00,$04,$11,$11,$15,$11,$41,$30
+        .byte $00,$04,$00,$00,$03,$00,$00,$30
+        .byte $00,$04,$00,$00,$03,$00,$00,$30
+        .byte $00,$04,$00,$00,$11,$11,$11,$31
+        .byte $00,$04,$00,$00,$00,$00,$00,$30
+        .byte $00,$24,$22,$22,$22,$22,$22,$22
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 BaseColor:
         .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08,$08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
 BaseColorArmed:
@@ -155,26 +161,26 @@
         .byte $00,$00,$00,$00,$00,$00,$00,$00
         .byte $00,$00,$00,$00,$00,$00,$00,$00
 Rail1:
-        .byte $00,$00,$00,$00,$00,$06,$ff,$99
-        .byte $99,$99,$ff,$99,$99,$99,$99,$99
-        .byte $f9,$99,$9f,$99,$99,$99,$9f,$90
-        .byte $90,$f0,$90,$90,$f0,$90,$90,$90
-        .byte $90,$f0,$90,$90,$f0,$90,$ff,$94
-        .byte $94,$94,$ff,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$7f
+        .byte $44,$45,$44,$44,$44,$44,$44,$44
+        .byte $44,$44,$44,$47,$40,$40,$40,$40
+        .byte $40,$40,$40,$40,$40,$40,$40,$40
+        .byte $40,$40,$40,$40,$40,$40,$40,$7f
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 Rail2:
-        .byte $00,$00,$00,$00,$00,$00,$ff,$00
-        .byte $00,$00,$ff,$00,$00,$00,$00,$00
-        .byte $00,$60,$ff,$96,$96,$90,$ff,$90
-        .byte $90,$f0,$90,$90,$90,$90,$f0,$90
-        .byte $90,$90,$f0,$00,$00,$00,$ff,$2a
-        .byte $2a,$2a,$ff,$51,$51,$51,$51,$27
+        .byte $00,$00,$00,$00,$00,$00,$00,$ff
+        .byte $00,$a2,$41,$41,$00,$00,$00,$52
+        .byte $27,$22,$00,$ff,$20,$20,$20,$20
+        .byte $20,$20,$20,$20,$20,$20,$20,$e0
+        .byte $00,$80,$c0,$80,$00,$00,$00,$ff
+        .byte $00,$00,$00,$51,$51,$51,$51,$27
 Rail3:
-        .byte $00,$00,$00,$00,$00,$60,$f0,$90
-        .byte $90,$90,$f0,$90,$90,$f0,$90,$90
-        .byte $90,$90,$f0,$90,$90,$90,$f0,$00
-        .byte $00,$00,$00,$00,$00,$00,$f0,$f0
-        .byte $90,$00,$f0,$00,$00,$00,$f0,$20
-        .byte $20,$20,$f0,$10,$10,$10,$10,$70
+        .byte $00,$00,$00,$00,$00,$00,$00,$f0
+        .byte $20,$20,$20,$20,$20,$20,$20,$20
+        .byte $20,$20,$20,$f0,$00,$00,$00,$00
+        .byte $00,$00,$00,$80,$c0,$80,$00,$f0
+        .byte $00,$00,$10,$00,$00,$00,$00,$f0
+        .byte $00,$00,$00,$10,$10,$10,$10,$70
 CrashRender:
         lda CrashAnim
         beq RenderNormal
@@ -254,19 +260,19 @@
         rts
         align 256
 Rail4:
-        .byte $00,$00,$00,$00,$00,$00,$ff,$f2
-        .byte $02,$02,$ff,$02,$02,$03,$02,$02
-        .byte $03,$3e,$ff,$02,$02,$02,$ff,$3e
-        .byte $02,$03,$02,$02,$03,$0f,$ff,$82
-        .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
-        .byte $52,$52,$ff,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$ff
+        .byte $01,$01,$01,$1f,$11,$11,$11,$11
+        .byte $11,$11,$11,$f1,$01,$39,$29,$39
+        .byte $01,$01,$01,$15,$89,$15,$01,$ff
+        .byte $01,$01,$01,$01,$01,$01,$01,$ff
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 Rail5:
-        .byte $00,$00,$00,$00,$00,$00,$03,$02
-        .byte $02,$02,$03,$02,$02,$03,$02,$02
-        .byte $03,$02,$03,$02,$02,$02,$03,$02
-        .byte $02,$03,$02,$02,$03,$02,$03,$02
-        .byte $02,$02,$03,$02,$03,$02,$03,$02
-        .byte $02,$02,$03,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 HudLives:
         .byte $00,$10,$30,$70
 HudCargo:
--- graphs.json
+++ graphs.json
@@ -62,8 +62,8 @@
       74,
       255,
       255,
-      255,
-      255,
+      62,
+      63,
       79,
       255,
       255,
@@ -78,7 +78,7 @@
       90,
       255,
       255,
-      255,
+      61,
       255,
       95,
       255,
@@ -94,8 +94,8 @@
       91,
       92,
       93,
-      94,
-      95,
+      77,
+      255,
       111,
       255,
       255,
@@ -388,284 +388,6 @@
       255,
       255
     ],
-    "edges": [
-      [
-        34,
-        35
-      ],
-      [
-        35,
-        36
-      ],
-      [
-        36,
-        37
-      ],
-      [
-        37,
-        38
-      ],
-      [
-        38,
-        39
-      ],
-      [
-        39,
-        40
-      ],
-      [
-        40,
-        41
-      ],
-      [
-        41,
-        42
-      ],
-      [
-        42,
-        43
-      ],
-      [
-        43,
-        44
-      ],
-      [
-        44,
-        45
-      ],
-      [
-        45,
-        46
-      ],
-      [
-        46,
-        47
-      ],
-      [
-        47,
-        63
-      ],
-      [
-        63,
-        79
-      ],
-      [
-        79,
-        95
-      ],
-      [
-        95,
-        111
-      ],
-      [
-        111,
-        127
-      ],
-      [
-        127,
-        143
-      ],
-      [
-        143,
-        159
-      ],
-      [
-        159,
-        175
-      ],
-      [
-        175,
-        174
-      ],
-      [
-        174,
-        173
-      ],
-      [
-        173,
-        172
-      ],
-      [
-        172,
-        171
-      ],
-      [
-        171,
-        170
-      ],
-      [
-        170,
-        169
-      ],
-      [
-        169,
-        168
-      ],
-      [
-        168,
-        167
-      ],
-      [
-        167,
-        166
-      ],
-      [
-        166,
-        165
-      ],
-      [
-        165,
-        164
-      ],
-      [
-        164,
-        163
-      ],
-      [
-        163,
-        162
-      ],
-      [
-        162,
-        146
-      ],
-      [
-        146,
-        130
-      ],
-      [
-        130,
-        114
-      ],
-      [
-        114,
-        98
-      ],
-      [
-        98,
-        82
-      ],
-      [
-        82,
-        66
-      ],
-      [
-        66,
-        50
-      ],
-      [
-        50,
-        34
-      ],
-      [
-        36,
-        52
-      ],
-      [
-        52,
-        68
-      ],
-      [
-        68,
-        84
-      ],
-      [
-        84,
-        85
-      ],
-      [
-        85,
-        86
-      ],
-      [
-        86,
-        87
-      ],
-      [
-        87,
-        88
-      ],
-      [
-        88,
-        89
-      ],
-      [
-        89,
-        90
-      ],
-      [
-        90,
-        91
-      ],
-      [
-        91,
-        92
-      ],
-      [
-        92,
-        93
-      ],
-      [
-        93,
-        94
-      ],
-      [
-        94,
-        95
-      ],
-      [
-        42,
-        58
-      ],
-      [
-        58,
-        74
-      ],
-      [
-        74,
-        90
-      ],
-      [
-        88,
-        104
-      ],
-      [
-        104,
-        120
-      ],
-      [
-        120,
-        136
-      ],
-      [
-        136,
-        137
-      ],
-      [
-        137,
-        138
-      ],
-      [
-        138,
-        139
-      ],
-      [
-        139,
-        140
-      ],
-      [
-        140,
-        141
-      ],
-      [
-        141,
-        142
-      ],
-      [
-        142,
-        143
-      ]
-    ],
     "A": 4,
     "B": 10,
     "C": 8

```

## B2UIA.patch
SHA-256 `a1ebb3dc3e372358641e9a1424d8a0791657eccf2672d27ca1d5a63558b73350`
```diff
--- game.asm
+++ game.asm
@@ -863,10 +863,9 @@
 HighDone:
         IF BANK < 2
         jsr Q4Progress
-        nop
-        nop
-        nop
-        nop
+        bcc CheckCollision
+        lda #6
+        sta Sfx
         nop
         nop
         nop
@@ -876,8 +875,8 @@
         inc Delivered
         lda Delivered
         cmp #3
+        bcc CheckCollision
         ENDIF
-        bcc CheckCollision
         lda #0
         sta Delivered
         lda Level
@@ -1257,6 +1256,19 @@
         dex
         bpl NoLevel
         rts
+        IF BANK < 2
+LevelVisible:
+        ldx Level
+        ldy DigOffset,x
+        ldx #4
+LevelLoop:
+        lda FontHigh+4,y
+        sta LevelGlyph,x
+        dey
+        dex
+        bpl LevelLoop
+        jmp QuotaMeter
+        ELSE
 LevelVisible:
         ldx Level
         ldy DigOffset,x
@@ -1269,6 +1281,7 @@
         cpx #5
         bne LevelLoop
         rts
+        ENDIF
 HudPair:
         sta HudTmp
         lda #0
@@ -1289,6 +1302,23 @@
         ldy #0
         IF BANK < 2
         jmp HudPairHoist
+QuotaMeter:
+        ldx Level
+        lda Q4Quota,x
+        sec
+        sbc Delivered
+        tax
+        ldy DigOffset,x
+        ldx #0
+QuotaLoop:
+        lda FontLow,y
+        ora LevelGlyph,x
+        sta LevelGlyph,x
+        iny
+        inx
+        cpx #5
+        bne QuotaLoop
+        rts
         ds $F78F-*, $EA
         ELSE
 HudPairLoop:
@@ -1318,10 +1348,17 @@
         bne MuteMotor
         lda #8
         sta AUDC0
+        IF BANK < 2
+        lda Phase
+        ora #16
+        sta AUDF0
+        and #3
+        ELSE
         lda #17
         sta AUDF0
         lda Phase
         and #3
+        ENDIF
         beq MotorBeat
         lda #1
         bne MotorVol
--- tables.inc
+++ tables.inc
@@ -259,7 +259,7 @@
         .byte $03,$3e,$ff,$02,$02,$02,$ff,$3e
         .byte $02,$03,$02,$02,$03,$0f,$ff,$82
         .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
-        .byte $52,$52,$ff,$00,$00,$00,$00,$00
+        .byte $52,$52,$ff,$00,$10,$00,$10,$00
 Rail5:
         .byte $00,$00,$00,$00,$00,$00,$03,$02
         .byte $02,$02,$03,$02,$02,$03,$02,$02
@@ -269,8 +269,7 @@
         .byte $02,$02,$03,$00,$00,$00,$00,$00
 HudLives:
         .byte $00,$10,$30,$70
-HudCargo:
-        .byte $00,$10,$30,$70
+HudCargo = HudLives
 Points:
         .byte $00,$10,$40,$90
 RiskPoints:
@@ -282,9 +281,10 @@
 GateLimits:
         .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54
 SfxType:
-        .byte $00,$04,$04,$04,$08,$06
+        .byte $00,$04,$04,$04,$08,$06,$04
 SfxPitch:
-        .byte $00,$04,$00,$0b,$00,$07
+        .byte $00,$04,$00,$0b,$00,$07,$0e
+        ds 2,0
 BoardBG:
         .byte $00
 DigOffset:
@@ -718,7 +718,7 @@
         .byte $43,$7e,$ff,$42,$42,$42,$ff,$3e
         .byte $02,$03,$02,$02,$03,$0f,$ff,$82
         .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
-        .byte $52,$52,$ff,$00,$00,$00,$00,$00
+        .byte $52,$52,$ff,$00,$10,$00,$10,$00
 Rail5:
         .byte $00,$00,$00,$00,$00,$00,$03,$02
         .byte $02,$02,$03,$02,$02,$03,$02,$02
@@ -728,8 +728,7 @@
         .byte $02,$02,$03,$00,$00,$00,$00,$00
 HudLives:
         .byte $00,$10,$30,$70
-HudCargo:
-        .byte $00,$10,$30,$70
+HudCargo = HudLives
 Points:
         .byte $00,$10,$40,$90
 RiskPoints:
@@ -741,9 +740,10 @@
 GateLimits:
         .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54
 SfxType:
-        .byte $00,$04,$04,$04,$08,$06
+        .byte $00,$04,$04,$04,$08,$06,$04
 SfxPitch:
-        .byte $00,$04,$00,$0b,$00,$07
+        .byte $00,$04,$00,$0b,$00,$07,$0e
+        ds 2,0
 BoardBG:
         .byte $20
 DigOffset:

```

## B3MAPUI.patch
SHA-256 `eae3ab57cfba93e74b7b043a1f9d605ff154472bf99322eac853052297c9d142`
```diff
--- game.asm
+++ game.asm
@@ -863,10 +863,9 @@
 HighDone:
         IF BANK < 2
         jsr Q4Progress
-        nop
-        nop
-        nop
-        nop
+        bcc CheckCollision
+        lda #6
+        sta Sfx
         nop
         nop
         nop
@@ -876,8 +875,8 @@
         inc Delivered
         lda Delivered
         cmp #3
+        bcc CheckCollision
         ENDIF
-        bcc CheckCollision
         lda #0
         sta Delivered
         lda Level
@@ -1257,6 +1256,19 @@
         dex
         bpl NoLevel
         rts
+        IF BANK < 2
+LevelVisible:
+        ldx Level
+        ldy DigOffset,x
+        ldx #4
+LevelLoop:
+        lda FontHigh+4,y
+        sta LevelGlyph,x
+        dey
+        dex
+        bpl LevelLoop
+        jmp QuotaMeter
+        ELSE
 LevelVisible:
         ldx Level
         ldy DigOffset,x
@@ -1269,6 +1281,7 @@
         cpx #5
         bne LevelLoop
         rts
+        ENDIF
 HudPair:
         sta HudTmp
         lda #0
@@ -1289,6 +1302,23 @@
         ldy #0
         IF BANK < 2
         jmp HudPairHoist
+QuotaMeter:
+        ldx Level
+        lda Q4Quota,x
+        sec
+        sbc Delivered
+        tax
+        ldy DigOffset,x
+        ldx #0
+QuotaLoop:
+        lda FontLow,y
+        ora LevelGlyph,x
+        sta LevelGlyph,x
+        iny
+        inx
+        cpx #5
+        bne QuotaLoop
+        rts
         ds $F78F-*, $EA
         ELSE
 HudPairLoop:
@@ -1318,10 +1348,17 @@
         bne MuteMotor
         lda #8
         sta AUDC0
+        IF BANK < 2
+        lda Phase
+        ora #16
+        sta AUDF0
+        and #3
+        ELSE
         lda #17
         sta AUDF0
         lda Phase
         and #3
+        ENDIF
         beq MotorBeat
         lda #1
         bne MotorVol
--- tables.inc
+++ tables.inc
@@ -1,11 +1,17 @@
         IF BANK = 0
 GraphPacked:
-        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
-        .byte $00,$11,$15,$11,$11,$15,$11,$31,$00,$04,$03,$00,$00,$03,$00,$30
-        .byte $00,$04,$03,$00,$00,$03,$00,$30,$00,$04,$11,$11,$15,$11,$11,$31
-        .byte $00,$04,$00,$00,$03,$00,$00,$30,$00,$04,$00,$00,$03,$00,$00,$30
-        .byte $00,$04,$00,$00,$11,$11,$11,$31,$00,$04,$00,$00,$00,$00,$00,$30
-        .byte $00,$24,$22,$22,$22,$22,$22,$22,$00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$11,$15,$11,$11,$15,$11,$31
+        .byte $00,$04,$03,$00,$00,$03,$10,$31
+        .byte $00,$04,$03,$00,$00,$03,$40,$30
+        .byte $00,$04,$11,$11,$15,$11,$41,$30
+        .byte $00,$04,$00,$00,$03,$00,$00,$30
+        .byte $00,$04,$00,$00,$03,$00,$00,$30
+        .byte $00,$04,$00,$00,$11,$11,$11,$31
+        .byte $00,$04,$00,$00,$00,$00,$00,$30
+        .byte $00,$24,$22,$22,$22,$22,$22,$22
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 BaseColor:
         .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08,$08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
 BaseColorArmed:
@@ -155,26 +161,26 @@
         .byte $00,$00,$00,$00,$00,$00,$00,$00
         .byte $00,$00,$00,$00,$00,$00,$00,$00
 Rail1:
-        .byte $00,$00,$00,$00,$00,$06,$ff,$99
-        .byte $99,$99,$ff,$99,$99,$99,$99,$99
-        .byte $f9,$99,$9f,$99,$99,$99,$9f,$90
-        .byte $90,$f0,$90,$90,$f0,$90,$90,$90
-        .byte $90,$f0,$90,$90,$f0,$90,$ff,$94
-        .byte $94,$94,$ff,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$7f
+        .byte $44,$45,$44,$44,$44,$44,$44,$44
+        .byte $44,$44,$44,$47,$40,$40,$40,$40
+        .byte $40,$40,$40,$40,$40,$40,$40,$40
+        .byte $40,$40,$40,$40,$40,$40,$40,$7f
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 Rail2:
-        .byte $00,$00,$00,$00,$00,$00,$ff,$00
-        .byte $00,$00,$ff,$00,$00,$00,$00,$00
-        .byte $00,$60,$ff,$96,$96,$90,$ff,$90
-        .byte $90,$f0,$90,$90,$90,$90,$f0,$90
-        .byte $90,$90,$f0,$00,$00,$00,$ff,$2a
-        .byte $2a,$2a,$ff,$51,$51,$51,$51,$27
+        .byte $00,$00,$00,$00,$00,$00,$00,$ff
+        .byte $00,$a2,$41,$41,$00,$00,$00,$52
+        .byte $27,$22,$00,$ff,$20,$20,$20,$20
+        .byte $20,$20,$20,$20,$20,$20,$20,$e0
+        .byte $00,$80,$c0,$80,$00,$00,$00,$ff
+        .byte $00,$00,$00,$51,$51,$51,$51,$27
 Rail3:
-        .byte $00,$00,$00,$00,$00,$60,$f0,$90
-        .byte $90,$90,$f0,$90,$90,$f0,$90,$90
-        .byte $90,$90,$f0,$90,$90,$90,$f0,$00
-        .byte $00,$00,$00,$00,$00,$00,$f0,$f0
-        .byte $90,$00,$f0,$00,$00,$00,$f0,$20
-        .byte $20,$20,$f0,$10,$10,$10,$10,$70
+        .byte $00,$00,$00,$00,$00,$00,$00,$f0
+        .byte $20,$20,$20,$20,$20,$20,$20,$20
+        .byte $20,$20,$20,$f0,$00,$00,$00,$00
+        .byte $00,$00,$00,$80,$c0,$80,$00,$f0
+        .byte $00,$00,$10,$00,$00,$00,$00,$f0
+        .byte $00,$00,$00,$10,$10,$10,$10,$70
 CrashRender:
         lda CrashAnim
         beq RenderNormal
@@ -254,23 +260,22 @@
         rts
         align 256
 Rail4:
-        .byte $00,$00,$00,$00,$00,$00,$ff,$f2
-        .byte $02,$02,$ff,$02,$02,$03,$02,$02
-        .byte $03,$3e,$ff,$02,$02,$02,$ff,$3e
-        .byte $02,$03,$02,$02,$03,$0f,$ff,$82
-        .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
-        .byte $52,$52,$ff,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$ff
+        .byte $01,$01,$01,$1f,$11,$11,$11,$11
+        .byte $11,$11,$11,$f1,$01,$39,$29,$39
+        .byte $01,$01,$01,$15,$89,$15,$01,$ff
+        .byte $01,$01,$01,$01,$01,$01,$01,$ff
+        .byte $00,$00,$00,$00,$10,$00,$10,$00
 Rail5:
-        .byte $00,$00,$00,$00,$00,$00,$03,$02
-        .byte $02,$02,$03,$02,$02,$03,$02,$02
-        .byte $03,$02,$03,$02,$02,$02,$03,$02
-        .byte $02,$03,$02,$02,$03,$02,$03,$02
-        .byte $02,$02,$03,$02,$03,$02,$03,$02
-        .byte $02,$02,$03,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 HudLives:
         .byte $00,$10,$30,$70
-HudCargo:
-        .byte $00,$10,$30,$70
+HudCargo = HudLives
 Points:
         .byte $00,$10,$40,$90
 RiskPoints:
@@ -282,9 +287,10 @@
 GateLimits:
         .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54
 SfxType:
-        .byte $00,$04,$04,$04,$08,$06
+        .byte $00,$04,$04,$04,$08,$06,$04
 SfxPitch:
-        .byte $00,$04,$00,$0b,$00,$07
+        .byte $00,$04,$00,$0b,$00,$07,$0e
+        ds 2,0
 BoardBG:
         .byte $00
 DigOffset:
@@ -718,7 +724,7 @@
         .byte $43,$7e,$ff,$42,$42,$42,$ff,$3e
         .byte $02,$03,$02,$02,$03,$0f,$ff,$82
         .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
-        .byte $52,$52,$ff,$00,$00,$00,$00,$00
+        .byte $52,$52,$ff,$00,$10,$00,$10,$00
 Rail5:
         .byte $00,$00,$00,$00,$00,$00,$03,$02
         .byte $02,$02,$03,$02,$02,$03,$02,$02
@@ -728,8 +734,7 @@
         .byte $02,$02,$03,$00,$00,$00,$00,$00
 HudLives:
         .byte $00,$10,$30,$70
-HudCargo:
-        .byte $00,$10,$30,$70
+HudCargo = HudLives
 Points:
         .byte $00,$10,$40,$90
 RiskPoints:
@@ -741,9 +746,10 @@
 GateLimits:
         .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54
 SfxType:
-        .byte $00,$04,$04,$04,$08,$06
+        .byte $00,$04,$04,$04,$08,$06,$04
 SfxPitch:
-        .byte $00,$04,$00,$0b,$00,$07
+        .byte $00,$04,$00,$0b,$00,$07,$0e
+        ds 2,0
 BoardBG:
         .byte $20
 DigOffset:
--- graphs.json
+++ graphs.json
@@ -62,8 +62,8 @@
       74,
       255,
       255,
-      255,
-      255,
+      62,
+      63,
       79,
       255,
       255,
@@ -78,7 +78,7 @@
       90,
       255,
       255,
-      255,
+      61,
       255,
       95,
       255,
@@ -94,8 +94,8 @@
       91,
       92,
       93,
-      94,
-      95,
+      77,
+      255,
       111,
       255,
       255,
@@ -388,284 +388,6 @@
       255,
       255
     ],
-    "edges": [
-      [
-        34,
-        35
-      ],
-      [
-        35,
-        36
-      ],
-      [
-        36,
-        37
-      ],
-      [
-        37,
-        38
-      ],
-      [
-        38,
-        39
-      ],
-      [
-        39,
-        40
-      ],
-      [
-        40,
-        41
-      ],
-      [
-        41,
-        42
-      ],
-      [
-        42,
-        43
-      ],
-      [
-        43,
-        44
-      ],
-      [
-        44,
-        45
-      ],
-      [
-        45,
-        46
-      ],
-      [
-        46,
-        47
-      ],
-      [
-        47,
-        63
-      ],
-      [
-        63,
-        79
-      ],
-      [
-        79,
-        95
-      ],
-      [
-        95,
-        111
-      ],
-      [
-        111,
-        127
-      ],
-      [
-        127,
-        143
-      ],
-      [
-        143,
-        159
-      ],
-      [
-        159,
-        175
-      ],
-      [
-        175,
-        174
-      ],
-      [
-        174,
-        173
-      ],
-      [
-        173,
-        172
-      ],
-      [
-        172,
-        171
-      ],
-      [
-        171,
-        170
-      ],
-      [
-        170,
-        169
-      ],
-      [
-        169,
-        168
-      ],
-      [
-        168,
-        167
-      ],
-      [
-        167,
-        166
-      ],
-      [
-        166,
-        165
-      ],
-      [
-        165,
-        164
-      ],
-      [
-        164,
-        163
-      ],
-      [
-        163,
-        162
-      ],
-      [
-        162,
-        146
-      ],
-      [
-        146,
-        130
-      ],
-      [
-        130,
-        114
-      ],
-      [
-        114,
-        98
-      ],
-      [
-        98,
-        82
-      ],
-      [
-        82,
-        66
-      ],
-      [
-        66,
-        50
-      ],
-      [
-        50,
-        34
-      ],
-      [
-        36,
-        52
-      ],
-      [
-        52,
-        68
-      ],
-      [
-        68,
-        84
-      ],
-      [
-        84,
-        85
-      ],
-      [
-        85,
-        86
-      ],
-      [
-        86,
-        87
-      ],
-      [
-        87,
-        88
-      ],
-      [
-        88,
-        89
-      ],
-      [
-        89,
-        90
-      ],
-      [
-        90,
-        91
-      ],
-      [
-        91,
-        92
-      ],
-      [
-        92,
-        93
-      ],
-      [
-        93,
-        94
-      ],
-      [
-        94,
-        95
-      ],
-      [
-        42,
-        58
-      ],
-      [
-        58,
-        74
-      ],
-      [
-        74,
-        90
-      ],
-      [
-        88,
-        104
-      ],
-      [
-        104,
-        120
-      ],
-      [
-        120,
-        136
-      ],
-      [
-        136,
-        137
-      ],
-      [
-        137,
-        138
-      ],
-      [
-        138,
-        139
-      ],
-      [
-        139,
-        140
-      ],
-      [
-        140,
-        141
-      ],
-      [
-        141,
-        142
-      ],
-      [
-        142,
-        143
-      ]
-    ],
     "A": 4,
     "B": 10,
     "C": 8

```

## B4.patch
SHA-256 `3f0d74b15e8cde13b30691e36da190f558672fe848599a7efe03bcb4edcfcb39`
```diff
--- game.asm
+++ game.asm
@@ -863,10 +863,9 @@
 HighDone:
         IF BANK < 2
         jsr Q4Progress
-        nop
-        nop
-        nop
-        nop
+        bcc CheckCollision
+        lda #6
+        sta Sfx
         nop
         nop
         nop
@@ -876,8 +875,8 @@
         inc Delivered
         lda Delivered
         cmp #3
+        bcc CheckCollision
         ENDIF
-        bcc CheckCollision
         lda #0
         sta Delivered
         lda Level
@@ -1159,6 +1158,10 @@
 Fallback:
         lda #$80
         sta Mode
+        IF BANK < 2
+        lda #$20
+        sta NUSIZ1
+        ENDIF
         ldx #2
         jsr Coord
         lda ObjX
@@ -1257,6 +1260,19 @@
         dex
         bpl NoLevel
         rts
+        IF BANK < 2
+LevelVisible:
+        ldx Level
+        ldy DigOffset,x
+        ldx #4
+LevelLoop:
+        lda FontHigh+4,y
+        sta LevelGlyph,x
+        dey
+        dex
+        bpl LevelLoop
+        jmp QuotaMeter
+        ELSE
 LevelVisible:
         ldx Level
         ldy DigOffset,x
@@ -1269,6 +1285,7 @@
         cpx #5
         bne LevelLoop
         rts
+        ENDIF
 HudPair:
         sta HudTmp
         lda #0
@@ -1289,6 +1306,23 @@
         ldy #0
         IF BANK < 2
         jmp HudPairHoist
+QuotaMeter:
+        ldx Level
+        lda Q4Quota,x
+        sec
+        sbc Delivered
+        tax
+        ldy DigOffset,x
+        ldx #0
+QuotaLoop:
+        lda FontLow,y
+        ora LevelGlyph,x
+        sta LevelGlyph,x
+        iny
+        inx
+        cpx #5
+        bne QuotaLoop
+        rts
         ds $F78F-*, $EA
         ELSE
 HudPairLoop:
@@ -1318,10 +1352,17 @@
         bne MuteMotor
         lda #8
         sta AUDC0
+        IF BANK < 2
+        lda Phase
+        ora #16
+        sta AUDF0
+        and #3
+        ELSE
         lda #17
         sta AUDF0
         lda Phase
         and #3
+        ENDIF
         beq MotorBeat
         lda #1
         bne MotorVol
@@ -1358,8 +1399,12 @@
 PositionX:
         cpx #2
         bcc PlayerBias
+        IF BANK < 2
+        jmp MissileBias
+        ELSE
         clc
         adc #1
+        ENDIF
 PlayerBias:
         cmp #3
         bcs PosClampOK
--- tables.inc
+++ tables.inc
@@ -1,11 +1,17 @@
         IF BANK = 0
 GraphPacked:
-        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
-        .byte $00,$11,$15,$11,$11,$15,$11,$31,$00,$04,$03,$00,$00,$03,$00,$30
-        .byte $00,$04,$03,$00,$00,$03,$00,$30,$00,$04,$11,$11,$15,$11,$11,$31
-        .byte $00,$04,$00,$00,$03,$00,$00,$30,$00,$04,$00,$00,$03,$00,$00,$30
-        .byte $00,$04,$00,$00,$11,$11,$11,$31,$00,$04,$00,$00,$00,$00,$00,$30
-        .byte $00,$24,$22,$22,$22,$22,$22,$22,$00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$11,$15,$11,$11,$15,$11,$31
+        .byte $00,$04,$03,$00,$00,$03,$10,$31
+        .byte $00,$04,$03,$00,$00,$03,$40,$30
+        .byte $00,$04,$11,$11,$15,$11,$41,$30
+        .byte $00,$04,$00,$00,$03,$00,$00,$30
+        .byte $00,$04,$00,$00,$03,$00,$00,$30
+        .byte $00,$04,$00,$00,$11,$11,$11,$31
+        .byte $00,$04,$00,$00,$00,$00,$00,$30
+        .byte $00,$24,$22,$22,$22,$22,$22,$22
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 BaseColor:
         .byte $08,$08,$08,$08,$08,$8a,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08,$08,$8a,$08,$c6,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$8a,$08,$08,$08,$08,$08,$08,$08,$0a,$0a,$0a,$0a,$0a
 BaseColorArmed:
@@ -112,26 +118,28 @@
 HudRebuild:
         jmp MakeHud
 Q4Progress:
-        lda Level
-        cmp #3
-        bcc Q4Early
-        lda Delivered
-        clc
-        adc Cargo
+        ldx Level
+        lda #1
+        cpx #3
+        bcc Q4Add
+        lda Cargo
+Q4Add:
+        clc
+        adc Delivered
         sta Delivered
-        ldx Level
         cmp Q4Quota,x
-        jmp Q4Clear
-Q4Early:
-        inc Delivered
-        lda Delivered
-        cmp #3
-Q4Clear:
         lda #0
         sta Cargo
         rts
 Q4Quota:
         .byte 0,3,3,3,4,4,5,5,6,6
+MissileBias:
+        adc #0
+        cpx #3
+        bcc BiasReady
+        adc #1
+BiasReady:
+        jmp PlayerBias
         ds $F9C0-*,0
 RailColorWarningArmed:
         .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
@@ -155,26 +163,26 @@
         .byte $00,$00,$00,$00,$00,$00,$00,$00
         .byte $00,$00,$00,$00,$00,$00,$00,$00
 Rail1:
-        .byte $00,$00,$00,$00,$00,$06,$ff,$99
-        .byte $99,$99,$ff,$99,$99,$99,$99,$99
-        .byte $f9,$99,$9f,$99,$99,$99,$9f,$90
-        .byte $90,$f0,$90,$90,$f0,$90,$90,$90
-        .byte $90,$f0,$90,$90,$f0,$90,$ff,$94
-        .byte $94,$94,$ff,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$7f
+        .byte $44,$45,$44,$44,$44,$44,$44,$44
+        .byte $44,$44,$44,$47,$40,$40,$40,$40
+        .byte $40,$40,$40,$40,$40,$40,$40,$40
+        .byte $40,$40,$40,$40,$40,$40,$40,$7f
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 Rail2:
-        .byte $00,$00,$00,$00,$00,$00,$ff,$00
-        .byte $00,$00,$ff,$00,$00,$00,$00,$00
-        .byte $00,$60,$ff,$96,$96,$90,$ff,$90
-        .byte $90,$f0,$90,$90,$90,$90,$f0,$90
-        .byte $90,$90,$f0,$00,$00,$00,$ff,$2a
-        .byte $2a,$2a,$ff,$51,$51,$51,$51,$27
+        .byte $00,$00,$00,$00,$00,$00,$00,$ff
+        .byte $00,$a2,$41,$41,$00,$00,$00,$52
+        .byte $27,$22,$00,$ff,$20,$20,$20,$20
+        .byte $20,$20,$20,$20,$20,$20,$20,$e0
+        .byte $00,$80,$c0,$80,$00,$00,$00,$ff
+        .byte $00,$00,$00,$51,$51,$51,$51,$27
 Rail3:
-        .byte $00,$00,$00,$00,$00,$60,$f0,$90
-        .byte $90,$90,$f0,$90,$90,$f0,$90,$90
-        .byte $90,$90,$f0,$90,$90,$90,$f0,$00
-        .byte $00,$00,$00,$00,$00,$00,$f0,$f0
-        .byte $90,$00,$f0,$00,$00,$00,$f0,$20
-        .byte $20,$20,$f0,$10,$10,$10,$10,$70
+        .byte $00,$00,$00,$00,$00,$00,$00,$f0
+        .byte $20,$20,$20,$20,$20,$20,$20,$20
+        .byte $20,$20,$20,$f0,$00,$00,$00,$00
+        .byte $00,$00,$00,$80,$c0,$80,$00,$f0
+        .byte $00,$00,$10,$00,$00,$00,$00,$f0
+        .byte $00,$00,$00,$10,$10,$10,$10,$70
 CrashRender:
         lda CrashAnim
         beq RenderNormal
@@ -254,23 +262,22 @@
         rts
         align 256
 Rail4:
-        .byte $00,$00,$00,$00,$00,$00,$ff,$f2
-        .byte $02,$02,$ff,$02,$02,$03,$02,$02
-        .byte $03,$3e,$ff,$02,$02,$02,$ff,$3e
-        .byte $02,$03,$02,$02,$03,$0f,$ff,$82
-        .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
-        .byte $52,$52,$ff,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$ff
+        .byte $01,$01,$01,$1f,$11,$11,$11,$11
+        .byte $11,$11,$11,$f1,$01,$39,$29,$39
+        .byte $01,$01,$01,$15,$89,$15,$01,$ff
+        .byte $01,$01,$01,$01,$01,$01,$01,$ff
+        .byte $00,$00,$00,$00,$10,$00,$10,$00
 Rail5:
-        .byte $00,$00,$00,$00,$00,$00,$03,$02
-        .byte $02,$02,$03,$02,$02,$03,$02,$02
-        .byte $03,$02,$03,$02,$02,$02,$03,$02
-        .byte $02,$03,$02,$02,$03,$02,$03,$02
-        .byte $02,$02,$03,$02,$03,$02,$03,$02
-        .byte $02,$02,$03,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
+        .byte $00,$00,$00,$00,$00,$00,$00,$00
 HudLives:
         .byte $00,$10,$30,$70
-HudCargo:
-        .byte $00,$10,$30,$70
+HudCargo = HudLives
 Points:
         .byte $00,$10,$40,$90
 RiskPoints:
@@ -282,9 +289,10 @@
 GateLimits:
         .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54
 SfxType:
-        .byte $00,$04,$04,$04,$08,$06
+        .byte $00,$04,$04,$04,$08,$06,$04
 SfxPitch:
-        .byte $00,$04,$00,$0b,$00,$07
+        .byte $00,$04,$00,$0b,$00,$07,$0e
+        ds 2,0
 BoardBG:
         .byte $00
 DigOffset:
@@ -571,26 +579,28 @@
 HudRebuild:
         jmp MakeHud
 Q4Progress:
-        lda Level
-        cmp #3
-        bcc Q4Early
-        lda Delivered
-        clc
-        adc Cargo
+        ldx Level
+        lda #1
+        cpx #3
+        bcc Q4Add
+        lda Cargo
+Q4Add:
+        clc
+        adc Delivered
         sta Delivered
-        ldx Level
         cmp Q4Quota,x
-        jmp Q4Clear
-Q4Early:
-        inc Delivered
-        lda Delivered
-        cmp #3
-Q4Clear:
         lda #0
         sta Cargo
         rts
 Q4Quota:
         .byte 0,3,3,3,4,4,5,5,6,6
+MissileBias:
+        adc #0
+        cpx #3
+        bcc BiasReady
+        adc #1
+BiasReady:
+        jmp PlayerBias
         ds $F9C0-*,0
 RailColorWarningArmed:
         .byte $08,$08,$08,$08,$08,$f8,$08,$4a,$08,$08,$08,$08,$08,$08,$08,$08
@@ -718,7 +728,7 @@
         .byte $43,$7e,$ff,$42,$42,$42,$ff,$3e
         .byte $02,$03,$02,$02,$03,$0f,$ff,$82
         .byte $82,$02,$ff,$0f,$03,$02,$ff,$52
-        .byte $52,$52,$ff,$00,$00,$00,$00,$00
+        .byte $52,$52,$ff,$00,$10,$00,$10,$00
 Rail5:
         .byte $00,$00,$00,$00,$00,$00,$03,$02
         .byte $02,$02,$03,$02,$02,$03,$02,$02
@@ -728,8 +738,7 @@
         .byte $02,$02,$03,$00,$00,$00,$00,$00
 HudLives:
         .byte $00,$10,$30,$70
-HudCargo:
-        .byte $00,$10,$30,$70
+HudCargo = HudLives
 Points:
         .byte $00,$10,$40,$90
 RiskPoints:
@@ -741,9 +750,10 @@
 GateLimits:
         .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54
 SfxType:
-        .byte $00,$04,$04,$04,$08,$06
+        .byte $00,$04,$04,$04,$08,$06,$04
 SfxPitch:
-        .byte $00,$04,$00,$0b,$00,$07
+        .byte $00,$04,$00,$0b,$00,$07,$0e
+        ds 2,0
 BoardBG:
         .byte $20
 DigOffset:
--- graphs.json
+++ graphs.json
@@ -62,8 +62,8 @@
       74,
       255,
       255,
-      255,
-      255,
+      62,
+      63,
       79,
       255,
       255,
@@ -78,7 +78,7 @@
       90,
       255,
       255,
-      255,
+      61,
       255,
       95,
       255,
@@ -94,8 +94,8 @@
       91,
       92,
       93,
-      94,
-      95,
+      77,
+      255,
       111,
       255,
       255,
@@ -388,284 +388,6 @@
       255,
       255
     ],
-    "edges": [
-      [
-        34,
-        35
-      ],
-      [
-        35,
-        36
-      ],
-      [
-        36,
-        37
-      ],
-      [
-        37,
-        38
-      ],
-      [
-        38,
-        39
-      ],
-      [
-        39,
-        40
-      ],
-      [
-        40,
-        41
-      ],
-      [
-        41,
-        42
-      ],
-      [
-        42,
-        43
-      ],
-      [
-        43,
-        44
-      ],
-      [
-        44,
-        45
-      ],
-      [
-        45,
-        46
-      ],
-      [
-        46,
-        47
-      ],
-      [
-        47,
-        63
-      ],
-      [
-        63,
-        79
-      ],
-      [
-        79,
-        95
-      ],
-      [
-        95,
-        111
-      ],
-      [
-        111,
-        127
-      ],
-      [
-        127,
-        143
-      ],
-      [
-        143,
-        159
-      ],
-      [
-        159,
-        175
-      ],
-      [
-        175,
-        174
-      ],
-      [
-        174,
-        173
-      ],
-      [
-        173,
-        172
-      ],
-      [
-        172,
-        171
-      ],
-      [
-        171,
-        170
-      ],
-      [
-        170,
-        169
-      ],
-      [
-        169,
-        168
-      ],
-      [
-        168,
-        167
-      ],
-      [
-        167,
-        166
-      ],
-      [
-        166,
-        165
-      ],
-      [
-        165,
-        164
-      ],
-      [
-        164,
-        163
-      ],
-      [
-        163,
-        162
-      ],
-      [
-        162,
-        146
-      ],
-      [
-        146,
-        130
-      ],
-      [
-        130,
-        114
-      ],
-      [
-        114,
-        98
-      ],
-      [
-        98,
-        82
-      ],
-      [
-        82,
-        66
-      ],
-      [
-        66,
-        50
-      ],
-      [
-        50,
-        34
-      ],
-      [
-        36,
-        52
-      ],
-      [
-        52,
-        68
-      ],
-      [
-        68,
-        84
-      ],
-      [
-        84,
-        85
-      ],
-      [
-        85,
-        86
-      ],
-      [
-        86,
-        87
-      ],
-      [
-        87,
-        88
-      ],
-      [
-        88,
-        89
-      ],
-      [
-        89,
-        90
-      ],
-      [
-        90,
-        91
-      ],
-      [
-        91,
-        92
-      ],
-      [
-        92,
-        93
-      ],
-      [
-        93,
-        94
-      ],
-      [
-        94,
-        95
-      ],
-      [
-        42,
-        58
-      ],
-      [
-        58,
-        74
-      ],
-      [
-        74,
-        90
-      ],
-      [
-        88,
-        104
-      ],
-      [
-        104,
-        120
-      ],
-      [
-        120,
-        136
-      ],
-      [
-        136,
-        137
-      ],
-      [
-        137,
-        138
-      ],
-      [
-        138,
-        139
-      ],
-      [
-        139,
-        140
-      ],
-      [
-        140,
-        141
-      ],
-      [
-        141,
-        142
-      ],
-      [
-        142,
-        143
-      ]
-    ],
     "A": 4,
     "B": 10,
     "C": 8

```

## bank_overlay.py
SHA-256 `498b4e5d976fde2e838c89a62241bd8c7603d6f389fd4306deadd0b71fca9f2c`
```python
"""Native DASM experiment over frozen B1. Stack-free dispatch into Game Over bank and return.
B1 CFG dead byte sets cover all overwritten helper ranges; entry hook intentionally replaces live LDA BoardBG.
No stack/extra RAM; Y dead until explicit LDY #0. X is retained as Bank. Not an integration recommendation.
"""
from pathlib import Path
import subprocess,hashlib,json
D=Path('/mnt/data/convergence');P=D/'B1BANK';P.mkdir(exist_ok=True);data=(D/'B1.bin').read_bytes();dasm='/mnt/data/toolchain/kit/bin/dasm'
patches={0:{0xf06c:(3,'jmp $f396'),0xf396:(6,'ldx $af\n nop\n lda $fff8'),0xf5e8:(4,'tya\n jmp $f06f'),0xf5f6:(2,'bcc $f5e8')},1:{0xf06c:(3,'jmp $f396'),0xf396:(6,'ldx $af\n nop\n lda $fff8'),0xf5e8:(4,'tya\n jmp $f06f'),0xf5f6:(2,'bcc $f5e8')},2:{0xf39c:(10,'lda $f3aa,x\n tay\n clc\n jmp $f5f3\n nop\n nop'),0xf3aa:(2,'.byte $00,$20'),0xf5f3:(3,'lda $fff6,x')},3:{}}
# screen helper length 4+2+2+3 CPU cycles, bytes 3+1+1+3+1+1=10. All fragments explicitly assembled.
for b in range(4):
 orig=data[b*4096:b*4096+4096];a=[' processor 6502',' org $f000'];i=0
 for j,(addr,(n,code)) in enumerate(sorted(patches[b].items())):
  off=addr-0xf000;assert i<=off
  if off>i:
   part=f'b{b}_{j}.raw';(P/part).write_bytes(orig[i:off]);a.append(' incbin "'+part+'"')
  a.append(f' if * != ${addr:04x}\n err\n endif');a.append(' '+code);a.append(f' if * != ${addr+n:04x}\n err\n endif');i=off+n
 if i<4096:
  part=f'b{b}_tail.raw';(P/part).write_bytes(orig[i:]);a.append(' incbin "'+part+'"')
 (P/f'b{b}.asm').write_text('\n'.join(a)+'\n');subprocess.run([dasm,f'b{b}.asm','-f3',f'-ob{b}.bin',f'-lb{b}.lst',f'-sb{b}.sym'],cwd=P,check=True,stdout=subprocess.DEVNULL)
rom=b''.join((P/f'b{b}.bin').read_bytes() for b in range(4));assert len(rom)==16384;assert all(rom[i]==data[i] or any(a-0xf000<=i%4096<a-0xf000+n for a,(n,_) in patches[i//4096].items()) for i in range(len(rom)));(D/'B1BANK.bin').write_bytes(rom);print(hashlib.sha256(rom).hexdigest())

```

## build_convergence.py
SHA-256 `f88a7c253e0d2f6c752f191163d352966c93976d363d757b18e5c77f9fe9e93b`
```python
"""Research-only generator: frozen G2KLA + G2HH + G2ST + Q4; no product files edited."""
from pathlib import Path
import shutil,subprocess,re,hashlib,json
R=Path('/mnt/data'); C=R/'closure'; O=R/'convergence'; DASM=R/'toolchain/kit/bin/dasm'
def once(s,a,b):
 assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
def cond(new,old):return '        IF BANK < 2\n'+new+'        ELSE\n'+old+'        ENDIF\n'
def transform(base,q4=True,hud=False,stack=False,progress=False,audio=False):
 a=(base/'production/game.asm').read_text();t=(base/'production/tables.inc').read_text()
 if stack:
  a=once(a,'        jsr ClearPresentation\n','        jmp ClearPresentation\nInitResume:\n');a=once(a,'        jsr CaptureCrash\n','        jmp CaptureCrash\nCrashResume:\n')
  old='        sta CrashAnim\n        rts\nClearPresentation:\n        sta CrashKind\n        sta DeliveryFlash\n        sta CrashAnim\n        rts\nMotorAllowed:'
  new='        sta CrashAnim\n        jmp CrashResume\nClearPresentation:\n        sta CrashKind\n        sta DeliveryFlash\n        sta CrashAnim\n        jmp InitResume\nMotorAllowed:'
  assert t.count(old)==4;t=t.replace(old,new)
 helpers=''
 if hud:
  a=once(a,'        jsr MakeHud\n',cond('        jsr HudFast\n','        jsr MakeHud\n'))
  start=a.index('HudPairLoop:\n');end=a.index('AudioTick:\n',start);old=a[start:end];a=a[:start]+cond('        jmp HudPairHoist\n        ds $F78F-*, $EA\n',old)+a[end:]
  ht=(C/'G2HH/production/tables.inc').read_text();helpers+=ht[ht.index('HudPairHoist:\n'):ht.index('        ds $F8C0-*,0\n')];helpers+=ht[ht.index('HudFast:\n'):ht.index('        ds $F9C0-*,0\n')]
 if q4:
  old='        lda #0\n        sta Cargo\n        inc Delivered\n        lda Delivered\n        cmp #3\n';new='        jsr Q4Progress\n'+'        nop\n'*7
  a=once(a,old+'        bcc CheckCollision',cond(new,old)+'        bcc CheckCollision')
  qt=(R/'research/G2HQ3/production/tables.inc').read_text();q=qt[qt.index('Q3Progress:\n'):qt.index('        ds $F9C0-*,0\n')];q=q.replace('Q3','Q4').replace('.byte 0,3,3,4,4,5,5,6,6,7','.byte 0,3,3,3,4,4,5,5,6,6');helpers+=q
  # Only active banks: title/game over code and data remain a separate concern.
  for b in [0,1]:
   p=t.index(f'        IF BANK = {b}\n');e=t.index('        ENDIF',p);blk=t[p:e];blk=once(blk,'        .byte $80,$80,$78,$74,$70,$68,$64,$5C,$54,$4C','        .byte $80,$80,$7c,$78,$74,$70,$6c,$64,$5c,$54');t=t[:p]+blk+t[e:]
 assert t.count('        ds $F9C0-*,0\n')==2;t=t.replace('        ds $F9C0-*,0\n',helpers+'        ds $F9C0-*,0\n')
 if audio:
  # Phase-based pitch changes; replace immediate with 2-cycle zp read and range mapping using freed padding (see separate experiment).
  old='        lda #17\n        sta AUDF0\n';new='        lda MotorPitch\n        sta AUDF0\n';a=once(a,old,new)
  # use phase directly plus bias by swapping phase load earlier: same fixed byte footprint via in-bank helper.
  a=a.replace('        lda MotorPitch\n','        lda Phase\n') # low frequencies are deliberately exploratory; do not promote
 return a,t

def build(name,base,**kwargs):
 p=O/name
 for d in ['production','src','tools']:(p/d).mkdir(parents=True,exist_ok=True)
 a,t=transform(base,**kwargs);(p/'production/game.asm').write_text(a);(p/'src/main.asm').write_text(a);(p/'production/tables.inc').write_text(t)
 for file in ['production/graphs.json','tools/build_romdev_v.py']:shutil.copy(base/file,p/file)
 r=subprocess.run(['python',str(p/'tools/build_romdev_v.py'),str(DASM)],cwd=p,capture_output=True,text=True);(p/'build.log').write_text(r.stdout+r.stderr);assert r.returncode==0,(name,r.stdout[-2000:],r.stderr[-2000:]);b=(p/'production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();assert len(b)==16384;(O/(name+'.bin')).write_bytes(b);print(name,hashlib.sha256(b).hexdigest(),flush=True)
if __name__=='__main__':
 build('Q4SOFT',C/'G2K',q4=True)
 build('B1',C/'G2KLA',q4=True,hud=True,stack=True)

```

## capture.sh
SHA-256 `d5646f96d10646d81f4af49b5c7b97afddc812c2616d9bc8b9a19fc637e4826f`
```bash
#!/bin/bash
set -euo pipefail
D=/mnt/data/convergence; K=/mnt/data/toolchain/kit; v="$1"; rom="$D/$v.bin"; [[ "$v" != G2 ]] || rom=/mnt/data/research/G2.bin
out="$D/stella_$v"; mkdir -p "$out/home"; export HOME="$out/home" PATH="$K/bin:$PATH" LD_LIBRARY_PATH="$K/lib" SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy
cd "$out"
stella -fullscreen 0 -vsync 0 -video software -autopause 0 -bs F6 -format NTSC -audio.enabled 0 -speed 1 "$rom" >stella.log 2>&1 &
p=$!; trap 'kill -KILL "$p" 2>/dev/null || true' EXIT
for i in $(seq 1 80); do w=$(xdotool search --onlyvisible --pid "$p" 2>/dev/null | tail -1 || true); [[ -n "$w" ]] && break; sleep .1; done
[[ -n "$w" ]]; xdotool windowfocus "$w"; sleep 1
cap(){ /usr/bin/magick-im7.q16 import -window "$w" "$1.png"; }
cap title; xdotool keydown space; sleep .18; xdotool keyup space
sleep 1; cap play_1; sleep 2; cap play_3; sleep 2; cap play_5
xdotool key F2; sleep 1; cap reset
kill -0 "$p"; echo CAPTURE_COMPLETE

```

## cfg.py
SHA-256 `fdca03223ba5ff85673cc49a4cfe76065d99f4718c1072f9dbf6b230ebcb8af9`
```python
"""Context-sensitive reachable-instruction CFG for frozen G2 and successors.
Branches are conservative except bank-screen invariant and immediately constant LDA/branch.
No illegal indirect jump, IRQ or software stack pushes in source. Bank dispatch root
is after F6 read hotspot; reset root in every bank. No claim of global exact WCET.
"""
from pathlib import Path
from collections import defaultdict,deque,Counter
import re,json,csv,sys
R=Path('/mnt/data');D=R/'convergence';base=Path(sys.argv[1]) if len(sys.argv)>1 else R/'research/G2';name=base.name
op=set('adc and asl bcc bcs beq bit bmi bne bpl brk bvc bvs clc cld cli clv cmp cpx cpy dec dex dey eor inc inx iny jmp jsr lda ldx ldy lsr nop ora pha php pla plp rol ror rti rts sbc sec sed sei sta stx sty tax tay tsx txa txs tya'.split()); br=set('bcc bcs beq bmi bne bpl bvc bvs'.split())
def load(p):
 inst={};sym={k:int(v,16) for k,v in re.findall(r'^(\S+)\s+([0-9a-f]{4})\s',(p.with_suffix('.sym')).read_text(),re.M)}
 for l in p.read_text().splitlines():
  m=re.match(r'^\s*\d+\s+([0-9a-f]{4})\s+(.*)',l)
  if not m:continue
  tokens=m[2].split();bs=[]
  while tokens and re.fullmatch('[0-9a-f]{2}\\*?',tokens[0]):bs.append(int(tokens.pop(0).strip('*'),16))
  if tokens and tokens[0].lower() in op and bs:
   addr=int(m[1],16);assert addr not in inst
   inst[addr]=(tokens[0].lower(),''.join(tokens[1:]),bytes(bs))
 return inst,sym
banks=[load(base/'production/romdev_v/build'/f'bank{i}.lst') for i in range(4)]
roots=[(b,0xf000,()) for b in range(4)]+[(b,0xf048,()) for b in range(4)];q=deque(roots);seen=set(roots);edges={};prev={x:None for x in roots};maxdepth=0;deepest=[];invalid=[];crossings=[]
while q:
 node=q.popleft();b,p,stack=node;ins,sym=banks[b]
 if p not in ins:invalid.append(node);continue
 o,arg,bs=ins[p];n=p+len(bs);nxt=[]
 if len(stack)>maxdepth:maxdepth=len(stack);deepest=[node]
 elif len(stack)==maxdepth:deepest.append(node)
 if p==0xf045 and o=='lda' and arg.upper()=='$FFF6,X':
  assert not stack;nxt=[(i,n,()) for i in range(4)]
 elif o=='jsr':nxt=[(b,int.from_bytes(bs[1:],'little'),stack+(n,))]
 elif o=='rts':
  if stack:nxt=[(b,stack[-1],stack[:-1])]
  else:invalid.append(node)
 elif o=='jmp':nxt=[(b,int.from_bytes(bs[1:],'little'),stack)]
 elif o in br:
  off=int.from_bytes(bs[1:],'little',signed=True);target=n+off
  if n>>8!=target>>8:crossings.append((b,p,target))
  # stable pre-render/update entry screen bank invariant (reset path stops at mapper)
  if arg in ('ActiveScene','ActiveUpdate','RenderActive') and o=='beq':nxt=[(b,target if b<2 else n,stack)]
  elif arg=='NoFlash' and o=='beq':nxt=[(b,target,stack)] # LDA #0 directly preceding
  else:nxt=[(b,target,stack),(b,n,stack)]
 elif o in ('brk','rti','pha','pla','php','plp'):invalid.append(node)
 else:nxt=[(b,n,stack)]
 edges[node]=nxt
 for s in nxt:
  if s not in seen:seen.add(s);prev[s]=node;q.append(s)
assert not invalid,invalid[:10]
# maximal nested JSR call signatures, with exact return-address stacks.
maxdepth=max(len(n[2]) for n in seen);stackpaths=[]
for b in range(4):
 paths=sorted({n[2] for n in seen if n[0]==b and len(n[2])==maxdepth})
 for stack in paths:
  calls=[]
  for ret in stack:
   p=ret-3;calls.append({'callsite':hex(p),'target':banks[b][0][p][1]})
  stackpaths.append({'bank':b,'calls':calls})
# conservatively collect ROM data address ranges; zero page references separately. Any indexed absolute read can touch up to +255.
# Indirect ROM reads in this source use known ColorPtr/G0Ptr/G1Ptr/M0Ptr/M1Ptr; include entire corresponding pages.
res=[];dead_ranges=[]; ram_access=[]
for b,(ins,sym) in enumerate(banks):
 reached={n[1] for n in seen if n[0]==b}; rb=set();allcode=set(); dataread=set()
 for p,(o,arg,bs) in ins.items():
  allcode.update(range(p,p+len(bs)))
  if p not in reached:continue
  rb.update(range(p,p+len(bs)))
  if o in ('lda','ldx','ldy','adc','sbc','cmp','cpx','cpy','and','ora','eor','bit','inc','dec','asl','lsr','rol','ror','sta','stx','sty') and len(bs)>1 and not arg.startswith('#'):
   if len(bs)==3 and bs[1]|bs[2]<<8>=0xf000:
    addr=bs[1]|bs[2]<<8;dataread.update(range(addr,min(0x10000,addr+(256 if ',' in arg else 1))))
   elif '(' in arg and o not in ('sta','stx','sty'):
    pages={'ColorPtr':['RailColor','RailColorArmed','RailColorWarning','RailColorWarningArmed','RailColorClosed','RailColorClosedArmed'],'G0Ptr':['Shape0','Shape0V','ExplosionA'],'G1Ptr':['Shape1'],'M0Ptr':['ShapeM'],'M1Ptr':['ShapeM'],'$80':['BaseColor','BaseColorArmed']}
    ptr=arg.split('(')[1].split(')')[0];assert ptr in pages,(b,p,arg)
    for key in pages[ptr]:
     if key in sym:
      a=sym[key]&0xff00;dataread.update(range(a,a+256))
   elif len(bs)==2 and 0x80<=bs[1]<=0xff:ram_access.append((b,hex(p),o,arg,hex(bs[1])))
 # A code byte that might be read as ROM data is not reclaimed. Reserve F6 hotspots/vectors.
 dead=allcode-rb-dataread-set(range(0xfff5,0x10000));ranges=[]
 for a in sorted(dead):
  if not ranges or a!=ranges[-1][1]+1:ranges.append([a,a])
  else:ranges[-1][1]=a
 for a,z in ranges:dead_ranges.append((b,hex(a),hex(z),z-a+1))
 res.append({'bank':b,'instruction_count':len(ins),'reachable_instruction_count':len(reached),'instruction_bytes':len(allcode),'unreachable_instruction_bytes':len(allcode-rb),'unreachable_not_rom_read_bytes':len(dead),'contiguous_ranges':len(ranges),'largest':max([z-a+1 for a,z in ranges] or [0])})
# raw direct stack-safe source inventory.
output={'base':name,'context_nodes':len(seen),'edges':sum(map(len,edges.values())),'max_nested_jsr':maxdepth,'static_min_sp':0xff-maxdepth*2,'max_stackpaths':stackpaths,'banks':res,'page_crossing_branches_reachable':sorted(set((b,hex(p),hex(t)) for b,p,t in crossings)),'limitations':'Conservative branches, no exact loop counts, known stable screen bank assumptions, indirect ROM pages overapproximated, no async interrupts. Does not prove arbitrary corrupted RAM or global exact WCET.'}
(D/(name+'_cfg.json')).write_text(json.dumps(output,indent=2));(D/(name+'_dead_ranges.csv')).write_text('bank,start,end,bytes\n'+'\n'.join(','.join(map(str,row)) for row in dead_ranges)+'\n')
(D/(name+'_ram_access.csv')).write_text('bank,pc,opcode,operand,base_address\n'+'\n'.join(','.join(map(str,row)) for row in ram_access)+'\n');print(json.dumps(output,indent=2))

```

## fix_start_hud.py
SHA-256 `6d0263270e4e38f48fe9f388b2c8570e8133529aa868fb1505cddc0853567ede`
```python
"""B5: seed exact level 1, remaining 3 HUD at title/game-over→gameplay start.
No code address movement, no gameplay-bank changes, no new RAM, same restart Init rule.
"""
from pathlib import Path
import shutil,subprocess,hashlib,difflib
D=Path('/mnt/data/convergence');P=D/'B5';S=D/'B4';R=D.parent
for d in ['production','src','tools']:(P/d).mkdir(parents=True,exist_ok=True)
a=(S/'production/game.asm').read_text();old='''        ELSE
LevelVisible:
        ldx Level
        ldy DigOffset,x
        ldx #0
LevelLoop:
        lda FontHigh,y
        sta LevelGlyph,x
        iny
        inx
        cpx #5
        bne LevelLoop
        rts
        ENDIF
HudPair:
''';new='''        ELSE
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
''';assert a.count(old)==1;a=a.replace(old,new)
(P/'production/game.asm').write_text(a);(P/'src/main.asm').write_text(a)
for f in ['production/tables.inc','production/graphs.json','tools/build_romdev_v.py']:shutil.copy(S/f,P/f)
r=subprocess.run(['python',str(P/'tools/build_romdev_v.py'),str(R/'toolchain/kit/bin/dasm')],cwd=P,text=True,capture_output=True);(P/'build.log').write_text(r.stdout+r.stderr);assert r.returncode==0,(r.stdout[-3000:],r.stderr[-3000:]);rom=(P/'production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();assert len(rom)==16384 and rom[:8192]==(D/'B4.bin').read_bytes()[:8192];(D/'B5.bin').write_bytes(rom);print('B5',hashlib.sha256(rom).hexdigest());
# Full exact B1→B5 patch for portable GitHub generator.
d=''
for f in ['game.asm','tables.inc','graphs.json']:
 d+=''.join(difflib.unified_diff((D/'B1/production'/f).read_text().splitlines(True),(P/'production'/f).read_text().splitlines(True),fromfile=f,tofile=f))
(D/'B5_DELTA.txt').write_text(d)

```

## gap_probe.py
SHA-256 `3a203894a906fac22929436cbf39d26a80f67ac052750304594da1c45a54dffe`
```python
"""Context-sensitive reachable-instruction CFG for frozen G2 and successors.
Branches are conservative except bank-screen invariant and immediately constant LDA/branch.
No illegal indirect jump, IRQ or software stack pushes in source. Bank dispatch root
is after F6 read hotspot; reset root in every bank. No claim of global exact WCET.
"""
from pathlib import Path
from collections import defaultdict,deque,Counter
import re,json,csv,sys
R=Path('/mnt/data');D=R/'convergence';base=Path(sys.argv[1]) if len(sys.argv)>1 else R/'research/G2';name=base.name
op=set('adc and asl bcc bcs beq bit bmi bne bpl brk bvc bvs clc cld cli clv cmp cpx cpy dec dex dey eor inc inx iny jmp jsr lda ldx ldy lsr nop ora pha php pla plp rol ror rti rts sbc sec sed sei sta stx sty tax tay tsx txa txs tya'.split()); br=set('bcc bcs beq bmi bne bpl bvc bvs'.split())
def load(p):
 inst={};sym={k:int(v,16) for k,v in re.findall(r'^(\S+)\s+([0-9a-f]{4})\s',(p.with_suffix('.sym')).read_text(),re.M)}
 for l in p.read_text().splitlines():
  m=re.match(r'^\s*\d+\s+([0-9a-f]{4})\s+(.*)',l)
  if not m:continue
  tokens=m[2].split();bs=[]
  while tokens and re.fullmatch('[0-9a-f]{2}\\*?',tokens[0]):bs.append(int(tokens.pop(0).strip('*'),16))
  if tokens and tokens[0].lower() in op and bs:
   addr=int(m[1],16);assert addr not in inst
   inst[addr]=(tokens[0].lower(),''.join(tokens[1:]),bytes(bs))
 return inst,sym
banks=[load(base/'production/romdev_v/build'/f'bank{i}.lst') for i in range(4)]
roots=[(b,0xf000,()) for b in range(4)]+[(b,0xf048,()) for b in range(4)];q=deque(roots);seen=set(roots);edges={};prev={x:None for x in roots};maxdepth=0;deepest=[];invalid=[];crossings=[]
while q:
 node=q.popleft();b,p,stack=node;ins,sym=banks[b]
 if p not in ins:invalid.append(node);continue
 o,arg,bs=ins[p];n=p+len(bs);nxt=[]
 if len(stack)>maxdepth:maxdepth=len(stack);deepest=[node]
 elif len(stack)==maxdepth:deepest.append(node)
 if p==0xf045 and o=='lda' and arg.upper()=='$FFF6,X':
  assert not stack;nxt=[(i,n,()) for i in range(4)]
 elif o=='jsr':nxt=[(b,int.from_bytes(bs[1:],'little'),stack+(n,))]
 elif o=='rts':
  if stack:nxt=[(b,stack[-1],stack[:-1])]
  else:invalid.append(node)
 elif o=='jmp':nxt=[(b,int.from_bytes(bs[1:],'little'),stack)]
 elif o in br:
  off=int.from_bytes(bs[1:],'little',signed=True);target=n+off
  if n>>8!=target>>8:crossings.append((b,p,target))
  # stable pre-render/update entry screen bank invariant (reset path stops at mapper)
  if arg in ('ActiveScene','ActiveUpdate','RenderActive') and o=='beq':nxt=[(b,target if b<2 else n,stack)]
  elif arg=='NoFlash' and o=='beq':nxt=[(b,target,stack)] # LDA #0 directly preceding
  else:nxt=[(b,target,stack),(b,n,stack)]
 elif o in ('brk','rti','pha','pla','php','plp'):invalid.append(node)
 else:nxt=[(b,n,stack)]
 edges[node]=nxt
 for s in nxt:
  if s not in seen:seen.add(s);prev[s]=node;q.append(s)
assert not invalid,invalid[:10]
# maximal nested JSR call signatures, with exact return-address stacks.
maxdepth=max(len(n[2]) for n in seen);stackpaths=[]
for b in range(4):
 paths=sorted({n[2] for n in seen if n[0]==b and len(n[2])==maxdepth})
 for stack in paths:
  calls=[]
  for ret in stack:
   p=ret-3;calls.append({'callsite':hex(p),'target':banks[b][0][p][1]})
  stackpaths.append({'bank':b,'calls':calls})
# conservatively collect ROM data address ranges; zero page references separately. Any indexed absolute read can touch up to +255.
# Indirect ROM reads in this source use known ColorPtr/G0Ptr/G1Ptr/M0Ptr/M1Ptr; include entire corresponding pages.
res=[];dead_ranges=[]; ram_access=[]; gaps=[]
for b,(ins,sym) in enumerate(banks):
 reached={n[1] for n in seen if n[0]==b}; rb=set();allcode=set(); dataread=set()
 for p,(o,arg,bs) in ins.items():
  allcode.update(range(p,p+len(bs)))
  if p not in reached:continue
  rb.update(range(p,p+len(bs)))
  if o in ('lda','ldx','ldy','adc','sbc','cmp','cpx','cpy','and','ora','eor','bit','inc','dec','asl','lsr','rol','ror','sta','stx','sty') and len(bs)>1 and not arg.startswith('#'):
   if len(bs)==3 and bs[1]|bs[2]<<8>=0xf000:
    addr=bs[1]|bs[2]<<8;dataread.update(range(addr,min(0x10000,addr+(256 if ',' in arg else 1))))
   elif '(' in arg and o not in ('sta','stx','sty'):
    pages={'ColorPtr':['RailColor','RailColorArmed','RailColorWarning','RailColorWarningArmed','RailColorClosed','RailColorClosedArmed'],'G0Ptr':['Shape0','Shape0V','ExplosionA'],'G1Ptr':['Shape1'],'M0Ptr':['ShapeM'],'M1Ptr':['ShapeM'],'$80':['BaseColor','BaseColorArmed']}
    ptr=arg.split('(')[1].split(')')[0];assert ptr in pages,(b,p,arg)
    for key in pages[ptr]:
     if key in sym:
      a=sym[key]&0xff00;dataread.update(range(a,a+256))
   elif len(bs)==2 and 0x80<=bs[1]<=0xff:ram_access.append((b,hex(p),o,arg,hex(bs[1])))
 # A code byte that might be read as ROM data is not reclaimed. Reserve F6 hotspots/vectors.
 gaps.append(set(range(0xf000,0xfff5))-rb-dataread);dead=allcode-rb-dataread-set(range(0xfff5,0x10000));ranges=[]
 for a in sorted(dead):
  if not ranges or a!=ranges[-1][1]+1:ranges.append([a,a])
  else:ranges[-1][1]=a
 for a,z in ranges:dead_ranges.append((b,hex(a),hex(z),z-a+1))
 res.append({'bank':b,'instruction_count':len(ins),'reachable_instruction_count':len(reached),'instruction_bytes':len(allcode),'unreachable_instruction_bytes':len(allcode-rb),'unreachable_not_rom_read_bytes':len(dead),'contiguous_ranges':len(ranges),'largest':max([z-a+1 for a,z in ranges] or [0])})
def ranges(s):
 r=[]
 for a in sorted(s):
  if not r or a!=r[-1][1]+1:r.append([a,a])
  else:r[-1][1]=a
 return [[hex(a),hex(z),z-a+1] for a,z in r]
print('all banks',ranges(set.intersection(*gaps)))
print('gameplay',ranges(gaps[0]&gaps[1]));print('screen',ranges(gaps[2]&gaps[3]));
(D/'B1_conservative_gap_sets.json').write_text(json.dumps({'all':ranges(set.intersection(*gaps)),'banks':[ranges(x) for x in gaps]},indent=2))

```

## holdout.py
SHA-256 `48fc7c20b3dbdb5c56347dbbf95606b41a3e05295aaf5435fe01d69b03635777`
```python
"""Previously unused seeds; new profile set, fixed before running. Pure logical model."""
import model_q4 as m,itertools,multiprocessing as mp,csv,statistics as st,json
from pathlib import Path
D=Path('/mnt/data/convergence');orig=m.tick
# explicitly implement Q5 only for the comparison, from calibrated model logic
s=(D/'model_q4.py').read_text();s=s[:s.index("if __name__=='__main__':")];s=s.replace("s['delivered']+=d","if L>=3 and variant=='Q5':q=[0,0,0,3,3,4,4,5,5,6][L];d=c\n   s['delivered']+=d")
exec(s)
curves=['F2','Q2','Q3','Q4','Q5'];profiles=['safe','oracle','safe_late','strategic','blue','novice','expert_miss','random'];seeds=range(901,907)
def task(t):
 c,p,i=t;globals()['limits']=[128,128,124,120,116,112,108,100,92,84] if c in ('Q4','Q5') else [128,128,120,116,112,104,100,92,84,76];return run(c,p,i,18000)
if __name__=='__main__':
 with mp.Pool(6) as pool:r=list(pool.imap(task,itertools.product(curves,profiles,seeds),chunksize=4))
 with (D/'holdout_runs.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=r[0]);w.writeheader();w.writerows(r)
 summary=[]
 for c,p in itertools.product(curves,profiles):
  a=[x for x in r if (x['variant'],x['profile'])==(c,p)];tt=[x['t9'] for x in a if x['t9']];summary.append(dict(curve=c,profile=p,n=len(a),L9=len(tt),median_t9=st.median(tt) if tt else None,median_score=st.median(x['score'] for x in a),median_crashes=st.median(x['crashes'] for x in a)))
 (D/'holdout_summary.json').write_text(json.dumps(summary,indent=2));print('DONE',len(r));print(json.dumps([x for x in summary if x['profile'] in ('safe','oracle','novice','expert_miss')],indent=2))

```

## logic_ext.c
SHA-256 `6b039e7bd8999f27971928b8f78fcc58bb5574df3ad5348b5a1995dc611fa224`
```c
/* Independent restricted NMOS 6502 instruction harness for the exact F6 ROM.
 * Executes real cartridge instructions Reset, Frame bank-select prefix, Update,
 * MakeHud and AudioTick. No TIA raster, RIOT timing or cycle-accurate bus.
 * Thus calls to Update are LOGIC ticks, never Atari emulator/video frames.
 * RAM is mirrored at 0x80..ff and stack 0x180..1ff. Fail on unsupported opcode.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
typedef uint8_t u8;typedef uint16_t u16;
static u8 rom[16384],ram[128],tia[64],A,X,Y,SP,P,bank,swcha,swchb,inpt4;
static u16 PC; static unsigned long long ins,cy; static int minsp=255;
enum{C=1,Z=2,I=4,D=8,V=64,N=128};
static u8 rd(u16 a){a&=0x1fff;if(a>=0x1000){if(a>=0x1ff6&&a<=0x1ff9)bank=a-0x1ff6;return rom[bank*4096+(a&4095)];}if(a==0x280)return swcha;if(a==0x282)return swchb;if((a&0x280)==0x80)return ram[a&127];if((a&0x80)==0&& (a&0xf)==0xc)return inpt4;fprintf(stderr,"unexpected read %04x PC=%04x\n",a,PC);exit(3);}
static void wr(u16 a,u8 x){a&=0x1fff;if((a&0x280)==0x80){ram[a&127]=x;return;}if((a&0x80)==0){tia[a&63]=x;return;}fprintf(stderr,"unexpected write %04x\n",a);exit(3);}
static void nz(u8 x){P=(P&~(N|Z))|(x?0:Z)|(x&N);}static void carry(int c){P=(P&~C)|(c?C:0);}static u8 get(){return rd(PC++);}static u16 word(){u8 lo=get();return lo|((u16)get()<<8);}static void push(u8 v){wr(0x100|SP--,v);if(SP<minsp)minsp=SP;}static u8 pop(){return rd(0x100|++SP);}static void cmp(u8 a,u8 b){carry(a>=b);nz(a-b);}static void branch(int yes){int8_t d=(int8_t)get();if(yes){u16 old=PC;PC+=d;cy+=1+((old>>8)!=(PC>>8));}}
static void adc(u8 b){unsigned c=P&C;unsigned sum=A+b+c;u8 binary=sum;P=(P&~V)|((~(A^b)&(A^binary)&128)?V:0);if(P&D){unsigned lo=(A&15)+(b&15)+c;unsigned high=(A>>4)+(b>>4);if(lo>9){lo+=6;high++;}if(high>9)high+=6;carry(high>15);A=(high<<4)|(lo&15);nz(binary);}else{carry(sum>255);A=binary;nz(A);}}
static void sbc(u8 b){if(P&D){fprintf(stderr,"decimal SBC unsupported\n");exit(3);}adc(b^255);}
static const unsigned char cyclebase[256]={[0xa9]=2,[0xa2]=2,[0xa0]=2,[0x29]=2,[0x49]=2,[0x09]=2,[0x69]=2,[0xe9]=2,[0xc9]=2,[0xe0]=2,[0xc0]=2,[0xe8]=2,[0xca]=2,[0xc8]=2,[0x88]=2,[0xaa]=2,[0x8a]=2,[0xa8]=2,[0x98]=2,[0x9a]=2,[0x0a]=2,[0x4a]=2,[0x18]=2,[0x38]=2,[0xd8]=2,[0xf8]=2,[0x78]=2,[0xf0]=2,[0xd0]=2,[0x90]=2,[0xb0]=2,[0x10]=2,[0x30]=2,[0xea]=2,[0xa5]=3,[0xa6]=3,[0xa4]=3,[0x85]=3,[0x86]=3,[0x84]=3,[0x25]=3,[0x65]=3,[0xe5]=3,[0xc5]=3,[0xe4]=3,[0x4c]=3,[0xb5]=4,[0xad]=4,[0xbd]=4,[0xb9]=4,[0xae]=4,[0xb4]=4,[0xbc]=4,[0x95]=4,[0x8d]=4,[0x1d]=4,[0x79]=4,[0x7d]=4,[0x9d]=5,[0x99]=5,[0xe6]=5,[0xc6]=5,[0xb1]=5,[0x15]=4,[0xdd]=4,[0x91]=6,[0x20]=6,[0x60]=6};
static void step(){u16 addr,old=PC;u8 op=get(),v;ins++;if(!cyclebase[op]){fprintf(stderr,"unsupported opcode %02x PC %04x\n",op,old);exit(3);}cy+=cyclebase[op];switch(op){
case 0xa9:A=get();nz(A);break;case 0xa5:A=rd(get());nz(A);break;case 0xb5:A=rd((u8)(get()+X));nz(A);break;case 0xad:A=rd(word());nz(A);break;case 0xbd:addr=word();cy+=((addr&255)+X>255);A=rd(addr+X);nz(A);break;case 0xb9:addr=word();cy+=((addr&255)+Y>255);A=rd(addr+Y);nz(A);break;
case 0xb1:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);cy+=((addr&255)+Y>255);A=rd(addr+Y);nz(A);break;case 0xa2:X=get();nz(X);break;case 0xa6:X=rd(get());nz(X);break;case 0xae:X=rd(word());nz(X);break;case 0xa0:Y=get();nz(Y);break;case 0xa4:Y=rd(get());nz(Y);break;case 0xb4:Y=rd((u8)(get()+X));nz(Y);break;case 0xbc:addr=word();cy+=((addr&255)+X>255);Y=rd(addr+X);nz(Y);break;
case 0x85:wr(get(),A);break;case 0x95:addr=(u8)(get()+X);wr(addr,A);break;case 0x8d:wr(word(),A);break;case 0x9d:addr=word();wr(addr+X,A);break;case 0x99:addr=word();wr(addr+Y,A);break;case 0x91:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);wr(addr+Y,A);break;case 0x86:wr(get(),X);break;case 0x84:wr(get(),Y);break;
case 0x29:A&=get();nz(A);break;case 0x25:A&=rd(get());nz(A);break;case 0x49:A^=get();nz(A);break;case 0x15:A|=rd((u8)(get()+X));nz(A);break;case 0x09:A|=get();nz(A);break;case 0x1d:addr=word();cy+=((addr&255)+X>255);A|=rd(addr+X);nz(A);break;case 0x79:addr=word();cy+=((addr&255)+Y>255);adc(rd(addr+Y));break;case 0x7d:addr=word();cy+=((addr&255)+X>255);adc(rd(addr+X));break;case 0x69:adc(get());break;case 0x65:adc(rd(get()));break;case 0xe9:sbc(get());break;case 0xe5:sbc(rd(get()));break;
case 0xdd:addr=word();cy+=((addr&255)+X>255);cmp(A,rd(addr+X));break;case 0xc9:cmp(A,get());break;case 0xc5:cmp(A,rd(get()));break;case 0xe0:cmp(X,get());break;case 0xe4:cmp(X,rd(get()));break;case 0xc0:cmp(Y,get());break;
case 0xe6:addr=get();v=rd(addr)+1;wr(addr,v);nz(v);break;case 0xc6:addr=get();v=rd(addr)-1;wr(addr,v);nz(v);break;case 0xe8:X++;nz(X);break;case 0xca:X--;nz(X);break;case 0xc8:Y++;nz(Y);break;case 0x88:Y--;nz(Y);break;case 0xaa:X=A;nz(X);break;case 0x8a:A=X;nz(A);break;case 0xa8:Y=A;nz(Y);break;case 0x98:A=Y;nz(A);break;case 0x9a:SP=X;break;
case 0x0a:carry(A&128);A<<=1;nz(A);break;case 0x4a:carry(A&1);A>>=1;nz(A);break;case 0x18:P&=~C;break;case 0x38:P|=C;break;case 0xd8:P&=~D;break;case 0xf8:P|=D;break;case 0x78:P|=I;break;
case 0xf0:branch(P&Z);break;case 0xd0:branch(!(P&Z));break;case 0x90:branch(!(P&C));break;case 0xb0:branch(P&C);break;case 0x10:branch(!(P&N));break;case 0x30:branch(P&N);break;case 0x4c:PC=word();break;case 0x20:addr=word();v=(PC-1)>>8;push(v);push((u8)(PC-1));PC=addr;break;case 0x60:addr=pop();addr|=(u16)pop()<<8;PC=addr+1;break;case 0xea:break;default:fprintf(stderr,"unimplemented opcode %02x at %04x bank %d\n",op,old,bank);exit(3);}}
static void until(u16 end){for(int i=0;i<20000;i++){if(PC==end)return;step();}fprintf(stderr,"instruction limit PC %04x end %04x\n",PC,end);exit(3);}
static void call(u16 a){u8 before=SP;push(0xee);push(0xed);PC=a;until(0xeeee);assert(SP==before);}
#define M(a) ram[(a)&127]
static int bcd(u8 x){assert((x&15)<10&&(x>>4)<10);return (x>>4)*10+(x&15);}static int score(){return 100*bcd(M(0xb2))+bcd(M(0xde));}static int high(){return 100*bcd(M(0xb4))+bcd(M(0xb3));}


int main(int argc,char **argv){assert(argc==6);FILE*f=fopen(argv[1],"rb");assert(f&&fread(rom,1,16384,f)==16384);fclose(f);f=fopen(argv[2],"rb");assert(f&&fread(ram,1,128,f)==128);fclose(f);FILE*i=fopen(argv[3],"rb"),*o=fopen(argv[4],"wb");assert(i&&o);int fast=atoi(argv[5]);int c,k=0;unsigned long long max=0;int sp=255;while((c=fgetc(i))!=EOF){
 swcha=255;swchb=255;inpt4=255;if(c&1)swcha&=~0x20;else swcha&=~0x10;if(c&2)inpt4=0;
 A=X=Y=P=0;SP=255;minsp=255;cy=0;bank=M(0xae)==0?3:M(0xae)==2?2:(M(0xb0)-1)&1;M(0xaf)=bank;
 call(0xf36a);cy+=6;call(fast&&bank<2?0xf97b:0xf6e5);cy+=6;call(0xf78f);cy+=6;assert(SP==255&&M(0xf9)==0xa5);if(cy>max)max=cy;if(minsp<sp)sp=minsp;
 fwrite(ram,1,128,o);fwrite(tia+0x15,1,6,o);k++;}
 fclose(i);fclose(o);printf("logic_ticks=%d max_cycles=%llu min_SP=%02x\n",k,max,sp);}

```

## logic_extended.py
SHA-256 `a33d61cefeb8087fcd4350dd116fb1af5c0c50a3e8197ec593a16d31f8f54b61`
```python
from pathlib import Path
import model_q4 as m,subprocess,json,hashlib,random,re
R=Path("/mnt/data");D=R/"convergence"
m.limits=[128,128,124,120,116,112,108,100,92,84]
init=(R/'research/G2_paired.ram.bin').read_bytes()[:128];
fields={'state':0xae,'level':0xb0,'delivered':0xb1,'gate':0xb5,'warn':0xb6,'risk':0xc4,'anim':0xc7,'dest':0xdb,'phase':0xdc,'cargo':0xdd,'lives':0xdf,'armed':0xe0,'fireprev':0xe1,'flash':0xe2,'clock':0xe3,'kind':0xe4,'deliveryflash':0xf8,**{f'h{i}':0xd4+i for i in range(7)}}
res=[]
for v in ('B2UIA','B3MAPUI','B4'):
 m.G=json.loads((D/v/'production/graphs.json').read_text())
 for pol in ('safe','oracle','mixed','random'):
  rng=random.Random(9217);s=m.init();s['fireprev']=1;raw=bytearray();expect=[];level9=None
  for n in range(24000):
   g=m.G[(s['level']-1)%2];x=s['dest'];ph=s['phase'];down=x==0x20+g['A'] or x==0x20+g['B'];
   if pol in ('oracle','mixed') and x==0x50+g['C']:
    pred=(s['clock']+(0x5e-x)*8-ph)&127;down=s['gate']==128 or pred+23<s['gate']
    if pol=='mixed' and rng.random()<.08:down=not down
   if pol=='random':down=rng.random()<.5
   raw.append(int(down));m.tick(s,down,False,'Q4');expect.append(s.copy());
   if s['level']==9 and level9 is None:level9=n+1
   if s['state']==2:break
  (D/f'{v}_{pol}.inputs.bin').write_bytes(raw)
  if True:
   out=D/f'{v}_{pol}.ext.bin';log=subprocess.check_output([str(D/'logic_ext'),str(D/f'{v}.bin'),str(D/'initial.ram'),str(D/f'{v}_{pol}.inputs.bin'),str(out),'1'],text=True);data=out.read_bytes();assert len(data)==134*len(raw)
   errs={};first={}; huderrors=0; hudchecks=0; aud=__import__("collections").Counter(); font=[[7,5,5,5,7],[2,6,2,2,7],[6,1,7,4,7],[6,1,3,1,6],[5,5,7,1,1],[7,4,6,1,6],[3,4,7,5,7],[7,1,2,2,2],[7,5,7,5,7],[7,5,7,1,6]]
   for i,b in enumerate(expect):
    a=data[i*134:i*134+128];actual={k:a[v-128] for k,v in fields.items()};actual['score']=m.bcd(a[0xb2-128])*100+m.bcd(a[0xde-128]);actual['best']=m.bcd(a[0xb4-128])*100+m.bcd(a[0xb3-128]);
    if i>=8 and b['state']==1:
     remaining=[0,3,3,3,4,4,5,5,6,6][b['level']]-b['delivered']; want=bytes((font[b['level']][r]<<5)|(font[remaining][r]<<1) for r in range(5)); hudchecks+=5; huderrors+=sum(x!=y for x,y in zip(want,a[0x3e:0x43]))
    aud[(a[0xb7-128],data[i*134+130],data[i*134+131],data[i*134+132],data[i*134+133])]+=1
    for k in actual:
     if actual[k]!=b[k]:errs[k]=errs.get(k,0)+1;first.setdefault(k,[i+1,actual[k],b[k]])
   r=dict(variant=v,policy=pol,ticks=len(raw),t9=level9,level=s['level'],score=s['score'],errors=errs,first=first,log=log.strip(),hudchecks=hudchecks,huderrors=huderrors,audio_register_samples=[list(k)+[v] for k,v in aud.items()],scope='restricted 6502 instruction harness; not raster frames');res.append(r);print(r,flush=True)
(D/'logic_extended_results.json').write_text(json.dumps(res,indent=2))

```

## logic_run.c
SHA-256 `e7a54d4d9a131abc63d4bf3b4a703930da999f3d272f082e3aac1d72b0f69693`
```c
/* Independent restricted NMOS 6502 instruction harness for the exact F6 ROM.
 * Executes real cartridge instructions Reset, Frame bank-select prefix, Update,
 * MakeHud and AudioTick. No TIA raster, RIOT timing or cycle-accurate bus.
 * Thus calls to Update are LOGIC ticks, never Atari emulator/video frames.
 * RAM is mirrored at 0x80..ff and stack 0x180..1ff. Fail on unsupported opcode.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
typedef uint8_t u8;typedef uint16_t u16;
static u8 rom[16384],ram[128],tia[64],A,X,Y,SP,P,bank,swcha,swchb,inpt4;
static u16 PC; static unsigned long long ins,cy; static int minsp=255;
enum{C=1,Z=2,I=4,D=8,V=64,N=128};
static u8 rd(u16 a){a&=0x1fff;if(a>=0x1000){if(a>=0x1ff6&&a<=0x1ff9)bank=a-0x1ff6;return rom[bank*4096+(a&4095)];}if(a==0x280)return swcha;if(a==0x282)return swchb;if((a&0x280)==0x80)return ram[a&127];if((a&0x80)==0&& (a&0xf)==0xc)return inpt4;fprintf(stderr,"unexpected read %04x PC=%04x\n",a,PC);exit(3);}
static void wr(u16 a,u8 x){a&=0x1fff;if((a&0x280)==0x80){ram[a&127]=x;return;}if((a&0x80)==0){tia[a&63]=x;return;}fprintf(stderr,"unexpected write %04x\n",a);exit(3);}
static void nz(u8 x){P=(P&~(N|Z))|(x?0:Z)|(x&N);}static void carry(int c){P=(P&~C)|(c?C:0);}static u8 get(){return rd(PC++);}static u16 word(){u8 lo=get();return lo|((u16)get()<<8);}static void push(u8 v){wr(0x100|SP--,v);if(SP<minsp)minsp=SP;}static u8 pop(){return rd(0x100|++SP);}static void cmp(u8 a,u8 b){carry(a>=b);nz(a-b);}static void branch(int yes){int8_t d=(int8_t)get();if(yes){u16 old=PC;PC+=d;cy+=1+((old>>8)!=(PC>>8));}}
static void adc(u8 b){unsigned c=P&C;unsigned sum=A+b+c;u8 binary=sum;P=(P&~V)|((~(A^b)&(A^binary)&128)?V:0);if(P&D){unsigned lo=(A&15)+(b&15)+c;unsigned high=(A>>4)+(b>>4);if(lo>9){lo+=6;high++;}if(high>9)high+=6;carry(high>15);A=(high<<4)|(lo&15);nz(binary);}else{carry(sum>255);A=binary;nz(A);}}
static void sbc(u8 b){if(P&D){fprintf(stderr,"decimal SBC unsupported\n");exit(3);}adc(b^255);}
static const unsigned char cyclebase[256]={[0xa9]=2,[0xa2]=2,[0xa0]=2,[0x29]=2,[0x49]=2,[0x09]=2,[0x69]=2,[0xe9]=2,[0xc9]=2,[0xe0]=2,[0xc0]=2,[0xe8]=2,[0xca]=2,[0xc8]=2,[0x88]=2,[0xaa]=2,[0x8a]=2,[0xa8]=2,[0x98]=2,[0x9a]=2,[0x0a]=2,[0x4a]=2,[0x18]=2,[0x38]=2,[0xd8]=2,[0xf8]=2,[0x78]=2,[0xf0]=2,[0xd0]=2,[0x90]=2,[0xb0]=2,[0x10]=2,[0x30]=2,[0xea]=2,[0xa5]=3,[0xa6]=3,[0xa4]=3,[0x85]=3,[0x86]=3,[0x84]=3,[0x25]=3,[0x65]=3,[0xe5]=3,[0xc5]=3,[0xe4]=3,[0x4c]=3,[0xb5]=4,[0xad]=4,[0xbd]=4,[0xb9]=4,[0xae]=4,[0xb4]=4,[0xbc]=4,[0x95]=4,[0x8d]=4,[0x1d]=4,[0x79]=4,[0x7d]=4,[0x9d]=5,[0x99]=5,[0xe6]=5,[0xc6]=5,[0xb1]=5,[0xdd]=4,[0x91]=6,[0x20]=6,[0x60]=6};
static void step(){u16 addr,old=PC;u8 op=get(),v;ins++;if(!cyclebase[op]){fprintf(stderr,"unsupported opcode %02x PC %04x\n",op,old);exit(3);}cy+=cyclebase[op];switch(op){
case 0xa9:A=get();nz(A);break;case 0xa5:A=rd(get());nz(A);break;case 0xb5:A=rd((u8)(get()+X));nz(A);break;case 0xad:A=rd(word());nz(A);break;case 0xbd:addr=word();cy+=((addr&255)+X>255);A=rd(addr+X);nz(A);break;case 0xb9:addr=word();cy+=((addr&255)+Y>255);A=rd(addr+Y);nz(A);break;
case 0xb1:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);cy+=((addr&255)+Y>255);A=rd(addr+Y);nz(A);break;case 0xa2:X=get();nz(X);break;case 0xa6:X=rd(get());nz(X);break;case 0xae:X=rd(word());nz(X);break;case 0xa0:Y=get();nz(Y);break;case 0xa4:Y=rd(get());nz(Y);break;case 0xb4:Y=rd((u8)(get()+X));nz(Y);break;case 0xbc:addr=word();cy+=((addr&255)+X>255);Y=rd(addr+X);nz(Y);break;
case 0x85:wr(get(),A);break;case 0x95:addr=(u8)(get()+X);wr(addr,A);break;case 0x8d:wr(word(),A);break;case 0x9d:addr=word();wr(addr+X,A);break;case 0x99:addr=word();wr(addr+Y,A);break;case 0x91:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);wr(addr+Y,A);break;case 0x86:wr(get(),X);break;case 0x84:wr(get(),Y);break;
case 0x29:A&=get();nz(A);break;case 0x25:A&=rd(get());nz(A);break;case 0x49:A^=get();nz(A);break;case 0x09:A|=get();nz(A);break;case 0x1d:addr=word();cy+=((addr&255)+X>255);A|=rd(addr+X);nz(A);break;case 0x79:addr=word();cy+=((addr&255)+Y>255);adc(rd(addr+Y));break;case 0x7d:addr=word();cy+=((addr&255)+X>255);adc(rd(addr+X));break;case 0x69:adc(get());break;case 0x65:adc(rd(get()));break;case 0xe9:sbc(get());break;case 0xe5:sbc(rd(get()));break;
case 0xdd:addr=word();cy+=((addr&255)+X>255);cmp(A,rd(addr+X));break;case 0xc9:cmp(A,get());break;case 0xc5:cmp(A,rd(get()));break;case 0xe0:cmp(X,get());break;case 0xe4:cmp(X,rd(get()));break;case 0xc0:cmp(Y,get());break;
case 0xe6:addr=get();v=rd(addr)+1;wr(addr,v);nz(v);break;case 0xc6:addr=get();v=rd(addr)-1;wr(addr,v);nz(v);break;case 0xe8:X++;nz(X);break;case 0xca:X--;nz(X);break;case 0xc8:Y++;nz(Y);break;case 0x88:Y--;nz(Y);break;case 0xaa:X=A;nz(X);break;case 0x8a:A=X;nz(A);break;case 0xa8:Y=A;nz(Y);break;case 0x98:A=Y;nz(A);break;case 0x9a:SP=X;break;
case 0x0a:carry(A&128);A<<=1;nz(A);break;case 0x4a:carry(A&1);A>>=1;nz(A);break;case 0x18:P&=~C;break;case 0x38:P|=C;break;case 0xd8:P&=~D;break;case 0xf8:P|=D;break;case 0x78:P|=I;break;
case 0xf0:branch(P&Z);break;case 0xd0:branch(!(P&Z));break;case 0x90:branch(!(P&C));break;case 0xb0:branch(P&C);break;case 0x10:branch(!(P&N));break;case 0x30:branch(P&N);break;case 0x4c:PC=word();break;case 0x20:addr=word();v=(PC-1)>>8;push(v);push((u8)(PC-1));PC=addr;break;case 0x60:addr=pop();addr|=(u16)pop()<<8;PC=addr+1;break;case 0xea:break;default:fprintf(stderr,"unimplemented opcode %02x at %04x bank %d\n",op,old,bank);exit(3);}}
static void until(u16 end){for(int i=0;i<20000;i++){if(PC==end)return;step();}fprintf(stderr,"instruction limit PC %04x end %04x\n",PC,end);exit(3);}
static void call(u16 a){u8 before=SP;push(0xee);push(0xed);PC=a;until(0xeeee);assert(SP==before);}
#define M(a) ram[(a)&127]
static int bcd(u8 x){assert((x&15)<10&&(x>>4)<10);return (x>>4)*10+(x&15);}static int score(){return 100*bcd(M(0xb2))+bcd(M(0xde));}static int high(){return 100*bcd(M(0xb4))+bcd(M(0xb3));}


int main(int argc,char **argv){assert(argc==6);FILE*f=fopen(argv[1],"rb");assert(f&&fread(rom,1,16384,f)==16384);fclose(f);f=fopen(argv[2],"rb");assert(f&&fread(ram,1,128,f)==128);fclose(f);FILE*i=fopen(argv[3],"rb"),*o=fopen(argv[4],"wb");assert(i&&o);int fast=atoi(argv[5]);int c,k=0;unsigned long long max=0;int sp=255;while((c=fgetc(i))!=EOF){
 swcha=255;swchb=255;inpt4=255;if(c&1)swcha&=~0x20;else swcha&=~0x10;if(c&2)inpt4=0;
 A=X=Y=P=0;SP=255;minsp=255;cy=0;bank=M(0xae)==0?3:M(0xae)==2?2:(M(0xb0)-1)&1;M(0xaf)=bank;
 call(0xf36a);cy+=6;call(fast&&bank<2?0xf97b:0xf6e5);cy+=6;call(0xf78f);cy+=6;assert(SP==255&&M(0xf9)==0xa5);if(cy>max)max=cy;if(minsp<sp)sp=minsp;
 fwrite(ram,1,128,o);k++;}
 fclose(i);fclose(o);printf("logic_ticks=%d max_cycles=%llu min_SP=%02x\n",k,max,sp);}

```

## logic_run.py
SHA-256 `962cf83606a705b981e53c13e29fe222e05353672121ef207342bc521e30ec7c`
```python
from pathlib import Path
import model_q4 as m,subprocess,json,hashlib,random,re
R=Path('/mnt/data');D=R/'convergence'
src=(R/'closure/overscan_cycle.c').read_text();src=src[:src.index('static FILE *state_out;')].replace('[0x91]=6','[0xdd]=4,[0x91]=6').replace('case 0xc9:cmp(A,get());','case 0xdd:addr=word();cy+=((addr&255)+X>255);cmp(A,rd(addr+X));break;case 0xc9:cmp(A,get());').replace('assert(cyclebase[op]);','if(!cyclebase[op]){fprintf(stderr,"unsupported opcode %02x PC %04x\\n",op,old);exit(3);}')+r'''
int main(int argc,char **argv){assert(argc==6);FILE*f=fopen(argv[1],"rb");assert(f&&fread(rom,1,16384,f)==16384);fclose(f);f=fopen(argv[2],"rb");assert(f&&fread(ram,1,128,f)==128);fclose(f);FILE*i=fopen(argv[3],"rb"),*o=fopen(argv[4],"wb");assert(i&&o);int fast=atoi(argv[5]);int c,k=0;unsigned long long max=0;int sp=255;while((c=fgetc(i))!=EOF){
 swcha=255;swchb=255;inpt4=255;if(c&1)swcha&=~0x20;else swcha&=~0x10;if(c&2)inpt4=0;
 A=X=Y=P=0;SP=255;minsp=255;cy=0;bank=M(0xae)==0?3:M(0xae)==2?2:(M(0xb0)-1)&1;M(0xaf)=bank;
 call(0xf36a);cy+=6;call(fast&&bank<2?0xf97b:0xf6e5);cy+=6;call(0xf78f);cy+=6;assert(SP==255&&M(0xf9)==0xa5);if(cy>max)max=cy;if(minsp<sp)sp=minsp;
 fwrite(ram,1,128,o);k++;}
 fclose(i);fclose(o);printf("logic_ticks=%d max_cycles=%llu min_SP=%02x\n",k,max,sp);}
''';(D/'logic_run.c').write_text(src);subprocess.run(['gcc','-O2',str(D/'logic_run.c'),'-o',str(D/'logic_run')],check=True)
m.limits=[128,128,124,120,116,112,108,100,92,84]
init=(R/'research/G2_paired.ram.bin').read_bytes()[:128];(D/'initial.ram').write_bytes(init)
fields={'state':0xae,'level':0xb0,'delivered':0xb1,'gate':0xb5,'warn':0xb6,'risk':0xc4,'anim':0xc7,'dest':0xdb,'phase':0xdc,'cargo':0xdd,'lives':0xdf,'armed':0xe0,'fireprev':0xe1,'flash':0xe2,'clock':0xe3,'kind':0xe4,'deliveryflash':0xf8,**{f'h{i}':0xd4+i for i in range(7)}}
res=[]
for pol in ('safe','oracle','mixed','random'):
 rng=random.Random(9217);s=m.init();s['fireprev']=1;raw=bytearray();expect=[];level9=None
 for n in range(24000):
  g=m.G[(s['level']-1)%2];x=s['dest'];ph=s['phase'];down=x==0x20+g['A'] or x==0x20+g['B'];
  if pol in ('oracle','mixed') and x==0x50+g['C']:
   pred=(s['clock']+(0x5e-x)*8-ph)&127;down=s['gate']==128 or pred+23<s['gate']
   if pol=='mixed' and rng.random()<.08:down=not down
  if pol=='random':down=rng.random()<.5
  raw.append(int(down));m.tick(s,down,False,'Q4');expect.append(s.copy());
  if s['level']==9 and level9 is None:level9=n+1
  if s['state']==2:break
 (D/f'{pol}.inputs.bin').write_bytes(raw)
 for v in ('Q4SOFT','B1'):
  out=D/f'{v}_{pol}.logic.ram';log=subprocess.check_output([str(D/'logic_run'),str(D/f'{v}.bin'),str(D/'initial.ram'),str(D/f'{pol}.inputs.bin'),str(out),str(int(v=='B1'))],text=True);data=out.read_bytes();assert len(data)==128*len(raw)
  errs={};first={}
  for i,b in enumerate(expect):
   a=data[i*128:(i+1)*128];actual={k:a[v-128] for k,v in fields.items()};actual['score']=m.bcd(a[0xb2-128])*100+m.bcd(a[0xde-128]);actual['best']=m.bcd(a[0xb4-128])*100+m.bcd(a[0xb3-128]);
   for k in actual:
    if actual[k]!=b[k]:errs[k]=errs.get(k,0)+1;first.setdefault(k,[i+1,actual[k],b[k]])
  r=dict(variant=v,policy=pol,ticks=len(raw),t9=level9,level=s['level'],score=s['score'],errors=errs,first=first,log=log.strip(),scope='restricted 6502 instruction harness; not raster frames');res.append(r);print(r,flush=True)
(D/'logic_results.json').write_text(json.dumps(res,indent=2))

```

## make_matrix.py
SHA-256 `5b4c3dd6f3a03b04197203af7cbe39be19325d267a2caedd9cbd7f57bd87dd36`
```python
import csv
from pathlib import Path
R=Path('/mnt/data');D=R/'convergence'
# Retain the previous individual 17-column research record; add a disposition, fresh evidence, decision and required gate for each ID.
u={
'G01':('B1 CI-delverifierad','Lokal COLUPF från G2KL/G2KLA i integrerad B1. 23 000 aktiva frames, 262 linjer, inga rapporterade oraclefel.','Behåll lokal puls; utöka endast efter läsbarhetsprov.','Fysisk färg- och rasterkontroll; mänsklig läsbarhet.'),
'G02':('B4 experiment, begränsad','88 same-Y full trains; 286 fyrvägsöverlapp i B1-trace; B4 centrerar 4-CC M1 i fallback, M0 8 CC. Straight-kopior oförändrade.','Behåll P1-kopior + missilefallback. Avvisa försvinnande vagn och påtvingad unik bitmap.','Full pixel- och synlighetskontroll för B4; inga nya individuella P1-masker bevisade.'),
'G03':('B4 experiment, begränsad','B2MAP/B4 ger ny ortogonal geometri, verifierad rail-layer adjacency; faktisk Stella-bild.','Föredra tydliga sammanhängande spår framför dubbelräls utan tidsmarginal.','Visuell jämförelse; kurvor/dubbelräls ej lösta generellt.'),
'G04':('B4 experiment, begränsad','B2MAP/B4: åtta isolerade formmarkörer, inga falska grafkanter i rälslagret.','Testa markerad växelzon och behåll befintlig färgsignal.','Tolka växelposition och val i blindat användarprov.'),
'G05':('B4 experiment, begränsad','Formmarkörer i detour-kartan; stationer kvar vid 5d/8e.','Behåll stationernas semantik; förklara symbol i titeln.','Mänsklig klassificering av stationer.'),
'G06':('B4 experiment, begränsad','Formkodning av godsmarkörer demonstrerad i Stella; platssemantik i modellen.','Använd separata former, inte nya oanalyserade pickupregler.','Mänsklig igenkänning; överensstämmelse med pickuporacle.'),
'G07':('B1 CI-delverifierad','G2KLA:s alternativa lokmask, 3 320 088 B1 spritepixelkontroller totalt.','Behåll B1-mask som kandidat, fråga MAIN om estetik.','Mänsklig silhuettbedömning; fysisk TV.'),
'G08':('B1 CI-delverifierad','B1:s sena grå partikelmask kontrollerad i verklig CI, noll explosionfel.','Behåll grå avtoning; ny röktextur ej nödvändig.','Visuell upplevelse samt full jämförande kraschvideo.'),
'G09':('Delvis','Lokal färgpuls + B4 isolerade symboler, ingen färgseendegrupp.','Färg + form, inte färg ensam.','Färgseendesimulering och mänskliga skärmar.'),
'G10':('B4 experiment, begränsad','Ny bank0-karta med längre säker väg; bank1 oförändrad.','Två strategiskt olika layoutbanker först; tredje karta inte krav.','B4 full kampanj och mänsklig variation.'),
'B01':('B1 Q4 CI, produktregel öppen','Q4 safe 9232, oracle 5088; säkra vägen kollisionsfri i holdout. B4 9584/5088.','Tillåt säker väg; undvik obligatorisk risk.','Mänskligt val, ingen dominant tråkig rutin.'),
'B02':('Delvis','Q4 mjukare deterministisk bomkurva; inga nya slumpmönster i B1/B4.','Behåll läsbart deterministiskt mönster; slumptiming avvaktas.','Testa skicklighet, förståelse och förutsägbarhet.'),
'B03':('B4 experiment, begränsad','Ny detour 3→7 noder, +32 ticks per säkerstation-utgång; två samtidiga layoutbanker.','Strategisk variation genom faktisk rutt, inte fler kartor för sakens skull.','Full grafik/graf, spelkampanj och fysiskt prov; tredje dynamiska karta ej byggd.'),
'B04':('Öppen','Q4/B4 behåller nivå 9 och befintligt tak.','Undvik oändlig hastighetsökning innan läsbarhet och långtidstest.','Mänsklig expert och progression efter nivå 9.'),
'B05':('B1 CI-delverifierad','Q4 lastkredit från nivå 3; 136432 faktiska logikticks B1/Q4 och 46000 CI frames.','Behåll Q4 som diagnostisk kandidat; F2 reserv.','Mänsklig balans och MAIN-beslut före produktregel.'),
'B06':('Öppen','Tak 9999 kvar; tidigare F2 40528, Q3 36040 ticks till tak.','Ingen ändring av poängformat utan HUD-/resultatbudget och långtidstest.','Verifiera mättnad och rekordhantering över taket.'),
'B07':('Öppen, modellerad','240 nya holdout, Q4 nybörjare 0/6 mot tidigare 4/6; säker/oracle tydligt åtskilda.','Ingen mänsklig balansclaim. Q4 preliminär och F2 reserv.','Blindat mänskligt nybörjar/expertprov.'),
'B08':('Delvis','Detour behåller godspositioner; tidigare eventpositionssvep, ingen ny godsplacering i B4.','Pröva kartdeltan först när nya placeringar bevisar spelvärde.','Nåbarhet och alla pickup-/leveransfall.'),
'B09':('Accepterad begränsning tills motiverat','Inga nya hinder/bonusar; integrerad ROM nära fast bankgräns.','Prioritera spelbarhet framför nya objekt.','Separat designbeslut och regression om behov uppstår.'),
'B10':('Öppen','CI 46k aktiva frames och 240 holdout, inte mänsklig retention.','Mät verkliga frivilliga omspelningar.','Mänskliga långtidstest.'),
'U01':('Öppen','Titelbank B1/B4 oförändrad, inga nya riskinstruktioner.','Kort titelguide för säker/risk och kvot; använd screen-bank budget först efter separat test.','Förståelse före spel utan muntlig hjälp.'),
'U02':('Delvis','B4 symboler och B2UIA nivåfeedback; ingen mänsklig semantik bevisad.','Förklara säker respektive riskleverans med form + kort text.','Mänskliga val första två nivåer.'),
'U03':('Delvis','B1 lokal signal; B4 statiska symboler (ej dynamisk signalform).','Behåll formkodning, färgkomplement.','Mänskligt färgseendetest; dynamiska signaler ej kvalificerade.'),
'U04':('Öppen','Ingen full vald-väg-indikator; lokal signal endast.','Undvik hela-rad highlight; kvalificera separat lokal switchindikator.','Spelaren identifierar faktiskt vald rutt före växel.'),
'U05':('B2UIA/B4 begränsad praktisk','Kvot återstående som LVL n:r; 993290 HUD-byte-kontroller i begränsad exekvering utan fel, faktisk Stella.','Inför endast efter full raster/CI och förståelsetest.','Visa n:r för varje leverans/levelreset; ingen sifferspill eller timingfel.'),
'U06':('Delvis','B1 bär G1T:s förbättrade pip-masker; 831005 HUD-kontroller.','Lägg symbolförklaring på titeln; bevara piparnas exakta värden.','Mänsklig igenkänning av liv och last.'),
'U07':('Delvis','B1 lokal explosion, crash origin verifierad, grå avtoning.','Behåll lokal orsak; utvärdera eventuell diskret signaltext.','Spelaren förklarar kollision utan stöd.'),
'U08':('Öppen','Titelbank oförändrad.','Korta instruktioner, undvik textmängd.','Mänskligt läsprov, titel-raster och input.'),
'L01':('B2UIA/B4 experiment','Motor AUDF0 16..23 kopplat till Phase; faktiskt maskinkodsregisterprov.','Diskret variation; separera från kraschljud.','Full raw PCM och lyssning; ingen subjektiv förbättring bevisad.'),
'L02':('Öppen','B1 vs Q4 raw PCM 70.219% exakt, RMSE 12.954 u8, samma registervärden/tidsförskjutning.','Kvalificera faktisk vågform och lyssna; inte bara register.','Blindat A/B, TIA-konsol.'),
'L03':('B2UIA/B4 experiment','Sfx=6 nivåövergång, separat pitch; befintlig Sfx=4 kraschprioritet.','Behåll enkel nivåcue som experiment.','Lyssning, faktisk TIA/PCM, prioritet vid krasch/leverans.'),
'L04':('Öppen','NEW BEST ej implementerad; ingen förändring av bestregeln.','Senare screen-bank cue bara vid ny faktisk rekordhändelse.','Rekord, tie, reset och kraschprioritet.'),
'L05':('Delvis','Ny B1 faktisk TIA-longplay med dokumenterad alignment och gain 0.65; AAC-peak behöver verifieras.','Behåll rå PCM och dokumenterad export.','Mät klippning i ny export; bevara raw audio.'),
'L06':('Delvis','4:21 B1-longplay, raw timing/PCM jämfört; B4 nya motorregler endast delvis testade.','Mät och lyssna hela pass, inte korta isolerade toner.','Mänsklig långtidslyssning.'),
'T01':('B1 CI-delverifierad','G2K och lokal färg kombinerade: SRow 71/74/66/72; 262 linjer i 24452 kompletta B1 frames.','Lås kernel; håll minst observerad 4 overscan, 18 blank i B1.','Separat WCET, fysisk latch och full regression för ny kod.'),
'T02':('B1 CI-delverifierad','SP FB i B1, F9 i Q4SOFT; CFG max 2 JSR; guard F9 A5.','Bevara stackguard; återanvänd inte återvunna byte före bevis.','Alla states, reset, bankpassager och worst-case SP.'),
'T03':('Accepterad hårdvarubegränsning','PF-cellbredd 4 CC; B4 formmarkörer i befintliga 288 byte per karta.','Prioritera sammanhängande spår; undvik ogrundad dubblering av detaljupplösning.','Ingen falsk förbindelse, mänsklig läsbarhet.'),
'T04':('Accepterad hårdvarubegränsning','B1-spår 792 full-lastframes; 286 fyrvägsöverlapp, 704 fallback.','P1+NUSIZ, missilefallback; B4 bredder separat.','Alla objekt synliga och pixeltest; ingen flicker.'),
'T05':('Delvis','Same-Y-konflikt räknad, B1 CI positions-/pixeloracle noll fel.','Ingen godtycklig dynamisk omlokalisering utan exakta TIA-deadlines.','Worst-case horisontell multiplex och position.'),
'T06':('Öppen','B1/Q4 488? komplettera: 48 904 full rasterframes, 46 000 aktiva. Ej full WCET.','Behåll full regression, fuzz och page-crossing analys.','Oberoende full TIA och hårdvarukampanj.'),
'V01':('Utanför RESEARCH','CI och avgränsade tester, inte oberoende verification.','MAIN beställer oberoende verifiering av exakt fryst kandidat.','Oberoende källor, ROM hash och emulator.'),
'V02':('Forskningsbevis','B1 faktisk 15 668-frame TIA-longplay, 261.13 s; G1T tidigare bevarad.','Bevara nya och gamla videos; oberoende verifiering separat.','Representativa policies, controllerlogg, raw PCM.'),
'V03':('Omklassificering rekommenderas','Tidigare konservativ BFS visar 3 av 8 nåbara klasser per karta; B4 ny karta kräver ny reachability.','Naturliga nåbara fall, diagnostisk injektion för onåbara. Ingen artificiell regeländring.','Oberoende BFS för varje godkänd graf och klockwitness.'),
'V04':('Öppen','Holdout simulerar novice, Q4 0/6, inte människor.','Mänskligt nybörjarprov utan muntlig hjälp.','Förståelse, kontroll, retention.'),
'V05':('Öppen','Oracle är informationsfull modell, inte mänsklig expert.','Mänskligt expert- och långtidstest F2/Q4/Q5.','Vinst, risk, utnyttjande, trötthet.'),
'V06':('Öppen','Gopher/Stella, inte fysisk Atari.','Fysisk NTSC-konsol före release.','Rasterstabilitet, ljud, kontroller.'),
'V07':('Öppen','Faktiska emulatorbilder; inga varierade skärmar/paletter testade.','CRT/LCD och färgseendeprov.','Förståelse över paletter och signaler.'),
'V08':('Utanför RESEARCH','Ingen produktintegration eller promotion.','MAIN efter oberoende och mänsklig/fysisk kvalificering.','Uttryckligt MAIN-beslut.')}
# B5 final CI supersedes only B4 failure, not the negative evidence itself.
for key in ['G02','G03','G04','G05','G06','G10','B03']:
 status,e,rec,gate=u[key];u[key]=('B5 CI-delverifierad',e+' B5: 23 000 aktiva frames, 0 pixel-, HUD-, positions- och rasterfel; semantisk bedömning kvar.',rec,gate.replace('B4 full kampanj och ','').replace('Full pixel- och synlighetskontroll för B4; ','').replace('B4 full kampanj','B5 oberoende prov'))
u['U05']=('B5 CI-delverifierad','B4 hade 360 start-/omstarts-HUD-fel; B5 seedar nivå 1:3 i båda screen-banker och klarar 831005 HUD-kontroller. Utökad logik: 993290 HUD-byte-kontroller utan fel.','Inför n:r som kvalificerad arkitekturfunktion, med kort titelförklaring.','Oberoende full raster/CI och mänskligt förståelsetest.')
u['L01']=('B5 CI-delverifierad','Motor AUDF0 16..23; B5 faktisk TIA-longplay. 8 210 032 alignade samples jämfört med B1, 46.409% exakta, RMSE 16.531 u8.','Behåll som experiment för lyssning; separat motorfeedback.','Blindat lyssningsprov, ljud och fysisk TIA.')
u['L03']=('B5 CI-delverifierad','19 nivåövergångar gav Sfx 6; 24 krascher gav Sfx 4; inga fel i cue-state. Faktisk TIA-inspelning.','Kvalificera enkel nivåcue, bevara crash-prioritet.','Mänsklig lyssning; oberoende samtliga cue-övergångar.')
u['L05']=('CI-export mätt','B1 AAC peak -1.512 dBFS, B5 -1.863 dBFS; actual raw PCM bevarad.','Behåll dokumenterad gain 0.65 och rådata.','Reproducera export och mät peak för nya inspelningar.')
u['L06']=('Delvis','B5 full 261.13 s TIA-longplay, registertiming och PCM kvantifierade.','Mät och lyssna hela pass, inte korta isolerade toner.','Mänsklig långtidslyssning.')
u['T01']=('B5 CI-delverifierad','B5 SRow 71/74/66/72; 24 452 kompletta 262-linjeframes; min overscan 3, blank 18. B1 har min overscan 4.','B5 max scope; B1 som timingreserv, G2K som oförändrad teknisk reserv.','Global WCET och fysisk latch återstår.')
u['T02']=('B5 CI-delverifierad','SP FB i B1/B4/B5, F9 i Q4SOFT; B1 CFG max två JSR. B1BANK 1600 riktade emulatorframes utan extra stack.','Bevara F9 A5 guard; återanvänd inte stackbyte.','Oberoende full state, reset och bankpassage.')
u['T06']=('Öppen','69 000 aktiva PASS-frames i B1/Q4SOFT/B5; separat B4 FAIL 23 000 aktiva. 97 808 kompletta rasterframes totalt. Global WCET ej bevisad.','Bevara negativ B4 och identiska oracle i B5; fuzz och fysisk timing.','Oberoende full TIA och hårdvarukampanj.')
u['V02']=('Forskningsbevis','B1 och B5 vardera faktisk 15 668-frame TIA-longplay, 261.13 s; G1T tidigare bevarad.','Arkivera videor, rådata och controllerlogg.','Oberoende representativa replays.')
u['V03']=('Omklassificering rekommenderas','B5 BFS bank0 1104 tillstånd/1126 edges; bank1 1088/1110. Samma 3 av 8 nåbara klasser per karta; B4 verkliga 22 outer/lok och 2 gate/vagn1.','Naturliga nåbara fall, diagnostisk injektion för onåbara. Ingen artificiell regeländring.','Oberoende BFS och verklig gate/lok-klockwitness.')
old=list(csv.DictReader(open(R/'closure/SOLUTION_MATRIX_48_FINAL.csv',encoding='utf-8-sig')));assert len(old)==len(u)==48 and set(x['ID'] for x in old)==set(u)
u['T06']=tuple(v.replace('488? komplettera: ','') for v in u['T06'])
cols=['Konvergensstatus','Ny evidens','Slutlig forskningsrekommendation','Kvarvarande acceptans']
for x in old:x.update(dict(zip(cols,u[x['ID']])))
with open(R/'SOLUTION_MATRIX_48_CONVERGENCE.csv','w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(old[0]));w.writeheader();w.writerows(old)
lines=['# WRONG TRACK! – 48-punktsmatris, Final Convergence','', 'Forskningsstatus, inte produktgodkännande. Föregående 17 kolumner bevaras i CSV; här visas fyra nya individuella kolumner.','', '| ID | Problem | Konvergensstatus | Ny evidens | Rekommendation | Kvarvarande acceptans |','|---|---|---|---|---|---|']
for x in old:lines.append('| '+' | '.join(str(x[k]).replace('|','/').replace('\n',' ') for k in ['ID','Problem enligt MAIN']+cols)+' |')
(R/'SOLUTION_MATRIX_48_CONVERGENCE.md').write_text('\n'.join(lines)+'\n')
print('matrix',len(old),'rows',len(old[0]),'columns')

```

## map_detour.py
SHA-256 `8375ea1a2512d8509d8e5e4b8065e56419a0464998520f55383eb72ed1908af3`
```python
"""One strategically different replacement layout, built on B1. Runtime parity selection remains.
   No new RAM, kernel or event addresses. Form markers separate from rail connectivity."""
from pathlib import Path
import json,shutil,subprocess,re,hashlib,copy,collections
R=Path('/mnt/data');D=R/'convergence';S=D/'B1';P=D/'B2MAP';P.mkdir(exist_ok=True)
s=(R/'closure/map_generator.py').read_text();s=s[s.index('def graph('):s.index('maps=[]')];s=s.replace("for g in orig:assert graph(g['A'],g['B'],g['C'])=={k:v for k,v in g.items() if k!='edges'}",'');exec(s)
gs=json.loads((S/'production/graphs.json').read_text());base=gs[0];g=copy.deepcopy(base);g.pop('edges',None)
for v,w in [(0x5d,0x4d),(0x4d,0x3d),(0x3d,0x3e),(0x3e,0x3f),(0x5e,255)]:g['next'][v]=w
arr,cells,edges=raster(g);bs=packed(g)
def dist(g,start,end):
 q=collections.deque([(start,0)]);seen={start}
 while q:
  v,d=q.popleft()
  if v==end:return d
  for w in (g['next'][v],g['alt'][v]):
   if w!=255 and w not in seen:seen.add(w);q.append((w,d+1))
def reachable(g,start):return [v for v in range(192) if dist(g,start,v)!=None]
assert set(reachable(g,0x23))=={i for i in range(192) if g['next'][i]!=255}
assert all(dist(g,0x23,i)!=None for i in (0x56,0x89,0x8b,0x5d,0x8e,0x8a,0x2c))
assert dist(g,0x5d,0x6f)==dist(base,0x5d,0x6f)+4
# Place isolated shapes on new map; exact raster proof applies to rail layer BEFORE symbols.
track=set()
def loc(x,y):
 h=x//20;q=x%20;j,bit=(0,4+q) if q<4 else ((1,11-q) if q<12 else (2,q-12));return 3*h+j,bit
for y in range(48):
 for x in range(40):
  j,b=loc(x,y)
  if arr[j][y]&(1<<b):track.add((x,y))
shapes={'crate':{(1,0),(0,1),(1,1),(2,1),(1,2)},'safe_station':{(x,y) for x in range(3) for y in range(3) if x in (0,2) or y in (0,2)},'risk_station':{(0,0),(2,0),(1,1),(0,2),(2,2)},'switch':{(0,0),(2,0),(1,1),(1,2)}}
items=[(0x20+g['A'],'switch'),(0x20+g['B'],'switch'),(0x50+g['C'],'switch'),(0x56,'crate'),(0x89,'crate'),(0x8b,'crate'),(0x5d,'safe_station'),(0x8e,'risk_station')]
def halo(cs):return {(x+dx,y+dy) for x,y in cs for dx,dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]}
blocked=halo(track);opts=[]
for node,kind in items:
 x0,y0=2*(node%16)+1,4*(node//16)-1;op=[]
 for x in range(4,36):
  for y in range(5,40):
   pix={(x+a,y+b) for a,b in shapes[kind]};d=abs(x+1-x0)+abs(y+1-y0)
   if d<=9 and not pix&blocked:op.append((d,x,y,pix))
 opts.append(sorted(op,key=lambda q:(q[0],q[2],q[1]))[:40])
best=None;cost=10**9;visit=0;order=sorted(range(len(items)),key=lambda i:len(opts[i]))
def go(i,occupied,sol,c):
 global best,cost,visit
 visit+=1
 if visit>100000 or c+sum(opts[k][0][0] for k in order[i:])>=cost:return
 if i==len(order):best=sol.copy();cost=c;return
 k=order[i]
 for d,x,y,pix in opts[k]:
  if not pix&occupied:sol[k]=(x,y,pix);go(i+1,occupied|halo(pix),sol,c+d)
go(0,set(),{},0);assert best is not None
for x,y in set().union(*(q[2] for q in best.values())):
 j,b=loc(x,y);arr[j][y]|=1<<b
# exact same-size tables, replace bank 0 only. Preserve glyph rows.
for sub in ['production','src','tools']:(P/sub).mkdir(exist_ok=True)
for f in ['production/game.asm','src/main.asm','tools/build_romdev_v.py']:shutil.copy(S/f,P/f)
t=(S/'production/tables.inc').read_text();end=t.index('        ENDIF');b=t[:end]
def rep(name,vals):
 global b
 pat=r'(?m)^'+name+r':\n((?:\s*\.byte[^\n]*\n)+)';m=re.search(pat,b);assert m,name
 old=[int(x,16) for x in re.findall(r'\$([0-9a-f]{2})',m.group(1),re.I)];assert len(old)==len(vals)
 out=''.join('        .byte '+','.join('$%02x'%v for v in vals[i:i+8])+'\n' for i in range(0,len(vals),8));b=b[:m.start(1)]+out+b[m.end(1):];return old
rep('GraphPacked',list(bs))
for i in range(6):
 m=re.search(r'(?m)^Rail'+str(i)+r':\n((?:\s*\.byte[^\n]*\n)+)',b);old=[int(x,16) for x in re.findall(r'\$([0-9a-f]{2})',m.group(1),re.I)];arr[i][43:]=old[43:];rep('Rail'+str(i),arr[i])
(P/'production/tables.inc').write_text(b+t[end:]);(P/'production/graphs.json').write_text(json.dumps([g,gs[1]],indent=2));subprocess.run(['python',str(P/'tools/build_romdev_v.py'),str(R/'toolchain/kit/bin/dasm')],cwd=P,check=True,stdout=(P/'build.log').open('w'))
rom=(P/'production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();assert len(rom)==16384 and rom[4096:]==(D/'B1.bin').read_bytes()[4096:];(D/'B2MAP.bin').write_bytes(rom)
results={'sha256':hashlib.sha256(rom).hexdigest(),'graph_nodes':len(reachable(g,0x23)),'rail_cells':cells,'rail_edges':edges,'safe_station_to_outer_6f_original':dist(base,0x5d,0x6f),'safe_station_to_outer_6f_new':dist(g,0x5d,0x6f),'additional_travel_ticks':32,'risk_entry_to_gate_original':dist(base,0x58,0x8a),'risk_entry_to_gate_new':dist(g,0x58,0x8a),'graph_bytes':len(bs),'pf_bytes':288,'marker_search_nodes':visit,'marker_cost':cost,'markers':[{'node':hex(items[i][0]),'kind':items[i][1],'position':list(best[i][:2]),'cells':sorted(best[i][2])}for i in range(len(items))],'scope':'bank0 replacement in B1, level parity still selects 2 maps; centerline and form markers, not product art or additional third runtime map'}
assert results['risk_entry_to_gate_original']==results['risk_entry_to_gate_new'];(D/'map_detour.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))

```

## model_q4.py
SHA-256 `30d00d70b0bd91c926442621343595518425627c794f022f087c386dc31f6e48`
```python
"""Pure Python logical model, calibrated against archived actual G1T traces.
Not an emulator and not human evidence. No TIA timing or audio model."""
import csv,json,random,statistics as st
from pathlib import Path
from collections import Counter
R=Path('/mnt/data/research'); G=json.loads(Path('/mnt/data/graphics_input/G1T/production/graphs.json').read_text()); limits=[128,128,120,116,112,104,100,92,84,76]
fields=['state','level','delivered','gate','warn','risk','anim','dest','phase','cargo','lives','armed','fireprev','flash','clock','kind','deliveryflash']+[f'h{i}' for i in range(7)]+['score','best']
def bcd(x):return (x>>4)*10+(x&15)
def load(r):
 s={k:int(r[k]) for k in fields if k not in ('score','best')};s['score']=bcd(int(r['score_hi']))*100+bcd(int(r['score_lo']));s['best']=bcd(int(r['best_hi']))*100+bcd(int(r['best_lo']));return s
def path(s):
 s.update(dest=0x24,phase=0,armed=0);s.update({f'h{i}':x for i,x in enumerate([0x23,0x22,0x32,0x42,0x52,0x62,0x72])})
def init(best=0,state=1):
 s=dict(state=state,level=1,delivered=0,gate=128,warn=128,risk=0,anim=0,cargo=0,lives=3,fireprev=0,flash=0,clock=0,kind=0,deliveryflash=0,score=0,best=best);path(s);return s
def tick(s,down,fire,variant='F2'):
 if s['state']!=1:
  if fire and not s['fireprev']:
   s.update(init(s['best']));s['fireprev']=1
  elif not fire:s['fireprev']=0
  return
 if s['anim']:
  s['anim']-=1
  if s['anim']==0 and s['lives']==0:s['state']=2;s['fireprev']=1
  return
 s['clock']=(s['clock']+1)&255
 if s['deliveryflash']:
  s['deliveryflash']-=1
  if not s['deliveryflash']:s['risk']=0
 s['flash']=max(0,s['flash']-1);s['armed']=int(down)
 if fire and not s['fireprev']:s['armed']^=1
 s['fireprev']=int(fire);s['phase']+=1
 if s['phase']==8:
  s['phase']=0
  for i in range(6,0,-1):s[f'h{i}']=s[f'h{i-1}']
  x=s['dest'];s['h0']=x; g=G[(s['level']-1)%2];s['dest']=g['next'][x]
  if g['alt'][x]!=255 and s['armed']:s['dest']=g['alt'][x];s['armed']=0
  if x in (0x56,0x89,0x8b):s['cargo']=min(3,s['cargo']+1)
  if x in (0x5d,0x8e) and s['cargo']:
   c=s['cargo'];risk=int(x==0x8e);s['risk']=risk;s['deliveryflash']=18 if risk else 12;s['score']=min(9999,s['score']+([0,20,60,120] if risk else [0,10,40,90])[c]);s['best']=max(s['best'],s['score']);s['cargo']=0
   L=s['level'];q=3;d=1
   if L>=3 and variant=='Q2':q=[0,0,0,5,5,6,7,8,9,10][L];d=c+risk
   elif L>=3 and variant=='Q3':q=[0,0,0,4,4,5,5,6,6,7][L];d=c
   if L>=3 and variant=='Q4':q=[0,0,0,3,4,4,5,5,6,6][L];d=c
   s['delivered']+=d
   if s['delivered']>=q:
    s['delivered']=0;s['level']=min(9,L+1);s['gate']=limits[s['level']];s['warn']=s['gate']-32;path(s);return
 if s['flash']==0:
  for i in range(0,s['cargo']*2+1,2):
   x=s[f'h{i}']
   if x==0x2c or (x==0x8a and s['clock']&127>=s['gate']):
    s['kind']=i//2+1;s['anim']=24;s['cargo']=0;s['flash']=24;s['lives']-=1
    if s['lives']==0:s['fireprev']=1
    break

def check():
 results={}
 for name in ['pv-nine','strategic']:
  p=Path('/mnt/data/g1t_ci')/name; rows=list(csv.DictReader((p/'pv-state.csv').open()));inputs=(p/(name+'.inputs.bin')).read_bytes(); mism=Counter();first={}
  for i in range(len(rows)-1):
   s=load(rows[i]);target=load(rows[i+1]);v=inputs[i];tick(s,v&1,v&2)
   for k in fields:
    if s[k]!=target[k]:mism[k]+=1;first.setdefault(k,[i+1,s[k],target[k]])
  results[name]={'transitions':len(rows)-1,'field_count':len(fields),'mismatches':dict(mism),'first':first}
 return results

def run(variant,profile,seed,n=24000):
 rng=random.Random(seed);s=init();maxlev=1;t9=None;crash=0;maxscore=0;risk=False;first=True;third=True;late=False;lap=0;cap=None;prevlev=1;deliv=0;last=0
 for t in range(n):
  if s['state']==2:break
  g=G[(s['level']-1)%2];x=s['dest'];ph=s['phase'];down=False
  if x==0x20+g['A'] and ph==0:
   lap+=1;risk=profile=='risk' or profile=='mixed' and rng.random()<.66 or profile=='novice' and rng.random()<.2 or profile=='adversarial';first=profile not in ('novice','adversarial') or rng.random()<(.75 if profile=='novice' else .25);third=profile not in ('novice','adversarial') or rng.random()<(.7 if profile=='novice' else .2)
   if profile=='safe':risk=False
   if profile=='safe_late':risk=False;first=lap%7!=0
   if profile=='strategic':risk=s['lives']>=2 and (s['cargo']>=1 or lap%2==1);first=(lap+(s['level']-1)%2)%4!=0;third=(lap+s['level'])%3!=0
   if profile=='expert_miss':first=rng.random()>.03;third=rng.random()>.03
  if profile in ('oracle','blue','expert_miss') and x==0x50+g['C'] and ph==0:
   pred=(s['clock']+(0x5e-x)*8-ph)&127;risk=s['gate']==128 or pred+(31 if profile=='blue' else 23)<s['gate']
   if profile=='expert_miss' and rng.random()<.05:risk=not risk
  if profile=='random':down=rng.random()<.5
  else:
   down=(x==0x20+g['A'] and first) or (x==0x20+g['B'] and third) or (x==0x50+g['C'] and risk)
   if profile=='late_reaction' and ph<7:down=False
   if profile=='late_reaction' and x==0x50+g['C']:down=ph>=7 and s['gate']==128
  old=s['lives'];oldscore=s['score'];tick(s,down,False,variant);crash+=old>s['lives'];deliv+=s['score']>oldscore;maxscore=max(maxscore,s['score']);maxlev=max(maxlev,s['level']);
  if s['level']==9 and t9 is None:t9=t+1
  if s['score']==9999 and cap is None:cap=t+1
 return dict(variant=variant,profile=profile,seed=seed,frames=t+1,level=maxlev,t9=t9,crashes=crash,score=maxscore,cap=cap,deliveries=deliv)
if __name__=='__main__':
 a=check();print(json.dumps(a,indent=2));(R/'model_calibration.json').write_text(json.dumps(a,indent=2));assert all(not x['mismatches'] for x in a.values())
 rows=[];profiles=['safe','safe_late','oracle','blue','expert_miss','risk','mixed','novice','strategic','random','adversarial','late_reaction']
 for v in ['F2','Q2','Q3']:
  for p in profiles:
   for seed in range(12):rows.append(run(v,p,seed))
 with (R/'balance_model_runs.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 summary=[]
 for v in ['F2','Q2','Q3']:
  for p in profiles:
   a=[r for r in rows if r['variant']==v and r['profile']==p];ts=[r['t9'] for r in a if r['t9']];summary.append(dict(variant=v,profile=p,n=len(a),L9=sum(r['level']==9 for r in a),median_t9=st.median(ts) if ts else None,median_score=st.median(r['score'] for r in a),median_crashes=st.median(r['crashes'] for r in a),median_lifetime=st.median(r['frames'] for r in a),cap=sum(r['cap'] is not None for r in a)))
 with (R/'balance_model_summary.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
 print('MODEL_COMPLETE',len(rows))

```

## reachability_new.py
SHA-256 `d8af71254cf3fcffdc75136edfa83df6d2c7a23cea90f05ceae172fd882bb21d`
```python
"""Finite overapproximation of all natural G1T/G2 collisions. No injection.
Graph fixed; arbitrary switch selection, arbitrary gate open/closed each active tick,
unlimited lives, optional level-reset after any loaded delivery. Actual pauses are
stuttering in active state and omitted. This is a conservative superset of all
controller paths and level/time schedules in G1T/F2/Q2/Q3, NOT CPU WCET.
"""
from pathlib import Path
import collections,json,csv
ROOT=Path('/mnt/data');graphs=json.loads((ROOT/'convergence/B5/production/graphs.json').read_text());INIT=(0x23,0x22,0x32,0x42,0x52,0x62,0x72);result=[]
for bi,g in enumerate(graphs):
 start=(INIT,0x24,0,0,0) # hist,dest,phase,cargo,flash
 q=collections.deque([start]);seen={start};prev={start:None};types={};edges=0;reset_edges=0
 def push(s,ns,choice):
  global edges
  edges+=1
  if ns not in seen:seen.add(ns);prev[ns]=(s,choice);q.append(ns)
 while q:
  s=q.popleft();h,d,p,c,f=s; p+=1;f=max(0,f-1)
  if p==8:
   h=(d,)+h[:-1];p=0; choices=[(g['next'][d],0)]
   if g['alt'][d]!=255:choices.append((g['alt'][d],1))
  else:choices=[(d,0)]
  for nd,sw in choices:
   cc=c
   if p==0 and h[0] in (0x56,0x89,0x8b):cc=min(3,cc+1)
   if p==0 and h[0] in (0x5d,0x8e) and cc:
    cc=0;reset_edges+=1;push(s,start,('delivery-reset',sw))
   for closed in [False,True] if not f and 0x8a in h[::2][:cc+1] else [False]:
    hazard=None
    if not f:
     for i in range(0,cc*2+1,2):
      if h[i]==0x2c or (h[i]==0x8a and closed):hazard=(h[i],i//2);break
    if hazard is not None:
     if hazard not in types:
      # Path length/witness from arbitrary gate choices; not necessarily feasible physical clock.
      path=[];cur=s
      while prev[cur] is not None:cur,choice=prev[cur];path.append(choice)
      types[hazard]={'abstract_steps':len(path)+1,'last_state':{'history':list(h),'dest':nd,'phase':p,'cargo':cc,'flash':f},'abstract_path':list(reversed(path))+[(sw,closed,'crash')]}
     ns=(h,nd,p,0,24)
    else:ns=(h,nd,p,cc,f)
    push(s,ns,(sw,closed))
 result.append({'bank':bi,'reachable_abstract_states':len(seen),'edges':edges,'reset_edges':reset_edges,'possible':{f'{k[0]:02x}/vehicle{k[1]}':v for k,v in types.items()},'impossible':[f'{h:02x}/vehicle{i}' for h in [0x2c,0x8a] for i in range(4) if (h,i) not in types]})
 print(bi,len(seen),edges,[(hex(x),y) for x,y in types],flush=True)
# Actual G1T trace witness: state transition into crash, h index correct on crash frame.
real={}
for policy in ['pv-nine','strategic']:
 rows=list(csv.DictReader((ROOT/'convergence/CI_B4'/policy/'pv-state.csv').open()))
 for i in range(1,len(rows)):
  r=rows[i];old=rows[i-1]
  if int(r['anim'])==24 and int(old['anim'])!=24:
   idx=int(r['kind'])-1;h=int(r[f'h{idx*2}']);key=f'{h:02x}/vehicle{idx}'
   real.setdefault(key,[]).append({'policy':policy,'frame':i,'bank':int(r['bank']),'clock':int(r['clock']),'gate':int(r['gate']),'phase':int(r['phase'])})
output={'abstraction':'arbitrary gate and switch, unlimited lives, optional delivery reset; stuttering explosion removed; exact history, phase, cargo, flash, collision order','banks':result,'concrete_B4_trace_witnesses':real}
(ROOT/'convergence/B5_reachability.json').write_text(json.dumps(output,indent=2));print('actual',[(x,len(v)) for x,v in real.items()])

```

## replay_q4.py
SHA-256 `5f97d66cea49f2b085210c8f4a82cd37e96b9c4415573eb9527fe4c471c66b4e`
```python
"""Use previously calibrated model to generate input, execute full Gopher ROM, compare checkpoints. Injected active start only; no human/independent proof."""
from pathlib import Path
import sys,subprocess,os,time,re,json,hashlib
sys.path.insert(0,'/mnt/data/research');import model_q4 as m
D=Path('/mnt/data/convergence');R=D.parent;v=sys.argv[1];pol=sys.argv[2];n=int(sys.argv[3]);rom=D/(v+'.bin');var='Q4'
m.limits=[128,128,124,120,116,112,108,100,92,84]
if v in ('B2MAP','B3MAPUI','B4'):m.G=json.loads((D/v/'production/graphs.json').read_text())
r=(R/'research/G2_paired.ram.bin').read_bytes()[:128]; s=m.init();s['fireprev']=1;cmds=['POKE 0xae 0x01','POKE 0xaf 0x00','POKE 0xe1 0x01','POKE 0x90 '+' '.join(f'0x{x:02x}' for x in r[0x10:0x2e]),'POKE 0xbe '+' '.join(f'0x{x:02x}' for x in r[0x3e:0x43]),'STEP FRAME','RAM','TV'];checks=[s.copy()];prev=None;level9=None
for i in range(n):
 g=m.G[(s['level']-1)%2];x=s['dest'];ph=s['phase'];down=x==0x20+g['A'] or x==0x20+g['B'];
 if pol=='oracle' and x==0x50+g['C']:
  # predictor changes with phase but Clock and Phase advance together
  pred=(s['clock']+(0x5e-x)*8-ph)&127;down=s['gate']==128 or pred+23<s['gate']
 if down!=prev:
  cmds.extend(['STICK LEFT NOUP','STICK LEFT DOWN'] if down else ['STICK LEFT NODOWN','STICK LEFT UP']);prev=down
 cmds+=['STEP FRAME'];m.tick(s,down,False,var)
 if s['level']==9 and level9 is None:level9=i+1
 if (i+1)%8==0:cmds+=['RAM','TV'];checks.append(s.copy())
cmds+=['QUIT'];stem=f'{v}_{pol}_model';p=D/(stem+'.script');p.write_text('\n'.join(cmds)+'\n');out=D/(stem+'.log');env=dict(os.environ,HOME=str(R/'research/gopher_home'))
with out.open('w') as f:
 proc=subprocess.Popen([str(R/'toolchain/kit/bin/gopher2600'),'HEADLESS',str(rom)],stdin=subprocess.PIPE,stdout=f,stderr=subprocess.STDOUT,text=True,env=env);proc.stdin.write('BREAK PC 0xf024\nRUN\n');proc.stdin.flush();time.sleep(.4);proc.stdin.write(f'CLEAR BREAKS\nSCRIPT {p}\n');proc.stdin.flush();assert proc.wait(timeout=600)==0
ram=[];cur=[];lines=[]
for line in out.open():
 if re.match(r'^000000[0-7]0\s',line):
  cur.extend(bytes.fromhex(line.split('|')[0].split(maxsplit=1)[1]));
  if len(cur)==128:ram.append(bytes(cur));cur=[]
 k=re.search(r'top: (\d+), bottom: (\d+), total: (\d+)',line)
 if k:lines.append(int(k[3]))
assert len(ram)==len(checks),(len(ram),len(checks));fields={'state':0xae,'level':0xb0,'delivered':0xb1,'gate':0xb5,'warn':0xb6,'risk':0xc4,'anim':0xc7,'dest':0xdb,'phase':0xdc,'cargo':0xdd,'lives':0xdf,'armed':0xe0,'fireprev':0xe1,'flash':0xe2,'clock':0xe3,'kind':0xe4,'deliveryflash':0xf8,**{f'h{i}':0xd4+i for i in range(7)}}
errors={};first={}
for i,(a,b) in enumerate(zip(ram,checks)):
 actual={k:a[v-128] for k,v in fields.items()};actual['score']=m.bcd(a[0xb2-128])*100+m.bcd(a[0xde-128]);actual['best']=m.bcd(a[0xb4-128])*100+m.bcd(a[0xb3-128]);
 for k in actual:
  if actual[k]!=b[k]:errors[k]=errors.get(k,0)+1;first.setdefault(k,[i*8,actual[k],b[k]])
(D/(stem+'.ram.bin')).write_bytes(b''.join(ram));res={'rom_sha256':hashlib.sha256(rom.read_bytes()).hexdigest(),'frames':n,'checkpoints':len(checks),'model_level9':level9,'actual_max_level':max(a[0xb0-128] for a in ram),'actual_last_score':m.bcd(ram[-1][0xb2-128])*100+m.bcd(ram[-1][0xde-128]),'raster':sorted(set(lines[1:])),'guard':sorted(set(a[0xf9-128] for a in ram)),'errors':errors,'first':first,'scope':'initial active state injection; model-authored UP/DOWN joystick; checkpoints every 8 frames; not natural FIRE'};(D/(stem+'.json')).write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))

```

## ui_audio.py
SHA-256 `2450f482f0f1d8a3b25062595882ab16c90dae0d17c5abfb4118e2fa30abd9e3`
```python
"""B2UIA: exact quota remaining beside level digit, phase motor pitch, level cue. B3MAPUI combines same with detour.
Existing crash priority preserved; no new RAM. Helpers use reachable-proven assembler filler, not stack or scratch aliasing."""
from pathlib import Path
import shutil,subprocess,re,hashlib,json
R=Path('/mnt/data');D=R/'convergence'
def once(s,a,b):assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
def cond(n,o):return '        IF BANK < 2\n'+n+'        ELSE\n'+o+'        ENDIF\n'
def build(name,base):
 p=D/name;src=D/base
 for d in ['production','src','tools']:(p/d).mkdir(parents=True,exist_ok=True)
 a=(src/'production/game.asm').read_text();t=(src/'production/tables.inc').read_text()
 old='''LevelVisible:
        ldx Level
        ldy DigOffset,x
        ldx #0
LevelLoop:
        lda FontHigh,y
        sta LevelGlyph,x
        iny
        inx
        cpx #5
        bne LevelLoop
        rts
'''
 new='''LevelVisible:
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
''';a=once(a,old,cond(new,old))
 helper='''QuotaMeter:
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
'''
 a=once(a,'        jmp HudPairHoist\n        ds $F78F-*, $EA\n','        jmp HudPairHoist\n'+helper+'        ds $F78F-*, $EA\n')
 old='''        lda #17
        sta AUDF0
        lda Phase
        and #3
''';new='''        lda Phase
        ora #16
        sta AUDF0
        and #3
''';a=once(a,old,cond(new,old))
 old='''        IF BANK < 2
        jsr Q4Progress
        nop
        nop
        nop
        nop
        nop
        nop
        nop
        ELSE
        lda #0
        sta Cargo
        inc Delivered
        lda Delivered
        cmp #3
        ENDIF
        bcc CheckCollision
''';new='''        IF BANK < 2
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
''';a=once(a,old,new)
 for bank in [0,1]:
  st=t.index(f'        IF BANK = {bank}\n');end=t.index('        ENDIF',st);b=t[st:end]
  # same Rail4 length; separator between level digit and quota remaining.
  pat=r'(?m)^Rail4:\n((?:\s*\.byte[^\n]*\n)+)';m=re.search(pat,b);vals=[int(x,16) for x in re.findall(r'\$([0-9a-f]{2})',m.group(1),re.I)];assert len(vals)==48 and vals[43:]==[0]*5
  vals[44]=vals[46]=0x10;rows=''.join('        .byte '+','.join('$%02x'%v for v in vals[i:i+8])+'\n' for i in range(0,48,8));b=b[:m.start(1)]+rows+b[m.end(1):]
  b=once(b,'HudCargo:\n        .byte $00,$10,$30,$70\n','HudCargo = HudLives\n')
  b=once(b,'        .byte $00,$04,$04,$04,$08,$06\n','        .byte $00,$04,$04,$04,$08,$06,$04\n')
  b=once(b,'        .byte $00,$04,$00,$0b,$00,$07\n','        .byte $00,$04,$00,$0b,$00,$07,$0e\n        ds 2,0\n')
  t=t[:st]+b+t[end:]
 (p/'production/game.asm').write_text(a);(p/'src/main.asm').write_text(a);(p/'production/tables.inc').write_text(t)
 for f in ['production/graphs.json','tools/build_romdev_v.py']:shutil.copy(src/f,p/f)
 r=subprocess.run(['python',str(p/'tools/build_romdev_v.py'),str(R/'toolchain/kit/bin/dasm')],cwd=p,text=True,capture_output=True);(p/'build.log').write_text(r.stdout+r.stderr);assert r.returncode==0,(r.stdout[-3000:],r.stderr[-3000:]);rom=(p/'production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();assert len(rom)==16384 and rom[8192:]==(D/(base+'.bin')).read_bytes()[8192:];(D/(name+'.bin')).write_bytes(rom);print(name,hashlib.sha256(rom).hexdigest())
if __name__=='__main__':build('B2UIA','B1');build('B3MAPUI','B2MAP')

```

## wagon_compact.py
SHA-256 `3cc40da833ef0deb7dfe5728b114d5b45323c0f6da5fe1e416377143d14ff19a`
```python
"""B4: conservative width distinction for third wagon in fallback. Straight NUSIZ copies unchanged.
   Compact Q4 helper frees explicit bytes for centered missile positioning. No added RAM."""
from pathlib import Path
import shutil,subprocess,re,hashlib,json
R=Path('/mnt/data');D=R/'convergence';S=D/'B3MAPUI';P=D/'B4'
def once(s,a,b):assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
def cond(n,o):return '        IF BANK < 2\n'+n+'        ELSE\n'+o+'        ENDIF\n'
a=(S/'production/game.asm').read_text();t=(S/'production/tables.inc').read_text()
a=once(a,'Fallback:\n        lda #$80\n        sta Mode\n','Fallback:\n        lda #$80\n        sta Mode\n        IF BANK < 2\n        lda #$20\n        sta NUSIZ1\n        ENDIF\n')
old='''        clc
        adc #1
PlayerBias:
''';new='''        jmp MissileBias
PlayerBias:
''';a=once(a,old,cond('        jmp MissileBias\n','        clc\n        adc #1\n')+'PlayerBias:\n')
old='''Q4Progress:
        lda Level
        cmp #3
        bcc Q4Early
        lda Delivered
        clc
        adc Cargo
        sta Delivered
        ldx Level
        cmp Q4Quota,x
        jmp Q4Clear
Q4Early:
        inc Delivered
        lda Delivered
        cmp #3
Q4Clear:
        lda #0
        sta Cargo
        rts
'''
new='''Q4Progress:
        ldx Level
        lda #1
        cpx #3
        bcc Q4Add
        lda Cargo
Q4Add:
        clc
        adc Delivered
        sta Delivered
        cmp Q4Quota,x
        lda #0
        sta Cargo
        rts
''';assert t.count(old)==2;t=t.replace(old,new)
# PositionX CMP #2 leaves C=1 for missile indices 2 or 3. Preserve existing +1 for M0, +3 for M1.
helper='''MissileBias:
        adc #0
        cpx #3
        bcc BiasReady
        adc #1
BiasReady:
        jmp PlayerBias
'''
assert t.count('        ds $F9C0-*,0\n')==2;t=t.replace('        ds $F9C0-*,0\n',helper+'        ds $F9C0-*,0\n')
for d in ['production','src','tools']:(P/d).mkdir(parents=True,exist_ok=True)
(P/'production/game.asm').write_text(a);(P/'src/main.asm').write_text(a);(P/'production/tables.inc').write_text(t)
for f in ['production/graphs.json','tools/build_romdev_v.py']:shutil.copy(S/f,P/f)
r=subprocess.run(['python',str(P/'tools/build_romdev_v.py'),str(R/'toolchain/kit/bin/dasm')],cwd=P,text=True,capture_output=True);(P/'build.log').write_text(r.stdout+r.stderr);assert r.returncode==0,(r.stdout[-3000:],r.stderr[-3000:]);rom=(P/'production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();assert len(rom)==16384 and rom[8192:]==(D/'B3MAPUI.bin').read_bytes()[8192:];(D/'B4.bin').write_bytes(rom);print('B4',hashlib.sha256(rom).hexdigest())

```
