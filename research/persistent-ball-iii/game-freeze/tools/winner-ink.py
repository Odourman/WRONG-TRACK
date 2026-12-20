"""Winner ink scoped to the first result message; existing Y/winner and tie logic unchanged."""
from pathlib import Path
import sys
D=Path(sys.argv[1]); S=D/'src'
(S/'palette.inc').write_text('''LOCO_RED = $36
LOCO_TURQUOISE = $b6
HUD_INK = $2a
''')
p=D/'build.sh';t=p.read_text();p.write_text(t.replace('-f3 -o','-f3 -I"$src/" -o'))
p=S/'bank0.asm';t=p.read_text()
t=t.replace('        processor 6502\n','        processor 6502\n        include "palette.inc"\n',1).replace('        lda #$36\n        ldy #$b6\nInkOut:', '        lda #LOCO_RED\n        ldy #LOCO_TURQUOISE\nInkOut:').replace('        lda #$2a\n        sta $08', '        lda #HUD_INK\n        sta $08')
p.write_text(t)
p=S/'bank2.asm';t=p.read_text();t=t.replace('        processor 6502\n','        processor 6502\n        include "palette.inc"\n',1)
t=t.replace('ResultChosen:\n        ldx #29\n        jsr ResultBlank','ResultChosen:\n        jsr ResultIntro')
t=t.replace('        beq ResultBottom\n        jsr ResultClear','        beq ResultBottom\n        lda #HUD_INK          ; paint only winner, not the restart prompt\n        sta $08\n        jsr ResultClear')
t=t.replace('        org $ff66\n','''        org $ff52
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
''')
p.write_text(t)
