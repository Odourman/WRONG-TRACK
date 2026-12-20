from pathlib import Path
import sys
D=Path(sys.argv[1])/'src'
def s(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=D/'bank0.asm';t=p.read_text()
t=s(t,'''        lda ($ef),y
        bpl BallHold
        sta $1f            ; value 2 sets, 4 clears: no writes on intermediate rows
BallHold:
''','''        lda ($ef),y
        sta $1f            ; D1 stream, same eight cycles at every row
''')
t=s(t,'        dec $f0\nBallSelectDone:','        inc $f0\nBallSelectDone:')
a=t.index('BallPoseLane:');b=t.index('GlyphHigh:',a)
ref=Path('/tmp/III_SEAM_ROW157_NATIVE/build/bank0.bin').read_bytes()
t=t[:a]+'''BallPoseLane:              ; F597 (the preceding rail line byte is unused)
        and $fc15         ; shared byte $1f; odd control stream remains clear
        ora #$40          ; seam X in [64,95]
        jmp Position
        .byte $02,$95,$02,$00,$02 ; y158,160,162 hold ENABL, odd addresses
'''+t[b:]
a=t.index('BallPoseLane:');pr=t[:a];after=t[a:]
last=pr.rfind('        .byte');x=pr[last:].rstrip().split(',')
if len(x[-1].strip())!=3: raise RuntimeError(x)
pr=pr[:last]+','.join(x[:-1])+'\n'
p.write_text(pr+after)
p=D/'bank1.asm';t=p.read_text()
t=s(t,'        cmp #59\n        beq BallRestoreRTS','        cmp #3\n        beq BallRestoreRTS')
t=s(t,'BallAddressReset:\n        lda #59\n        sta $ef\n        lda #$f6','BallAddressReset:\n        lda #3\n        sta $ef\n        lda #$f4')
p.write_text(t)
p=D/'bank2.asm';t=p.read_text()
t=s(t,'        lda #59\n        sta $ef\n        lda #$f6','        lda #3\n        sta $ef\n        lda #$f4')
p.write_text(t)
