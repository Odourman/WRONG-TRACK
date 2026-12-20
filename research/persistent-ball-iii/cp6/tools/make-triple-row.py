from pathlib import Path
import shutil,re
P=Path(__file__).resolve().parents[1]
src=P/'III_SEAM_BOTH_29_77'; dst=P/'III_SEAM_TRIPLE_29_77_109'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def swap(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
t=swap(t,'BallPose0:\n        sta $2b\n        jmp BallPose1','BallPose0:\n        sta $2b\n        jmp BallSelectPtr')
a=t.index('        org $f51c'); b=t.index('GlyphHigh:',a)
ref=Path(src/'build/bank0.bin').read_bytes()[0x51c:0x5a4]
def dat(a,b):return ''.join('        .byte '+','.join(f'${d:02x}' for d in ref[i-0x51c:min(i+16,b)-0x51c])+'\n' for i in range(a,b,16))
t=t[:a]+'''        org $f51c
        .byte $80,$00,$00,$00,$95
BallSelectPtr:             ; F521; only OFF or low bytes on odd table addresses here.
        ldy $ef
        bpl BallSelectDone
        ldy #1
        sty $ef
        .byte $2c,$00,$00 ; align the DEC opcode on an even table address
        dec $f0
BallSelectDone:
        jmp BallPose1
        org $f531
'''+dat(0x531,0x568)+'''BallPoseLane:              ; F568..F56E; Position low operand at F56D is ON.
        and #$1f
        ora #$40          ; seam X in [64,95]
        jmp Position
'''+dat(0x56f,0x575)+'''        .byte $80         ; F575 OFF on y116
'''+dat(0x576,0x5a4)+t[b:]
p.write_text(t)
p=dst/'src/bank1.asm';t=p.read_text()
t=swap(t,'        cmp #77\n        bne BallNextSlot','        cmp #77\n        beq BallScanLane\n        cmp #109\n        bne BallNextSlot')
a=t.index('BallFineTagged:');b=t.index('        align 256',a)
t=t[:a]+'''BallAddressReset:
        lda #59
        sta $ef
        lda #$f6
        sta $f0
        rts
'''+t[b:]
t=swap(t,'        lda #59\n        sta $ef\nBallRestoreRTS:', '        jmp BallAddressReset\nBallRestoreRTS:')
t=swap(t,'        org $ff80','''        org $ff6b
BallFineTagged:
        and #$1f
        sta $f1
        ldy Tmp2
        lda YCoords,y
        sta Tmp0
        and #$e0
        ora $f1
        sta $f1
        jmp BallFineStore
        org $ff80''')
p.write_text(t)
p=dst/'src/bank3.asm';t=p.read_text()
a=t.index('BallLaneGate:');b=t.index('        org $f50d',a)
t=t[:a]+'''BallLaneGate:
        lda $f1
        and #$e0
        bne BallLaneEntry
        lda #16
BallLaneEntry:
        ora #13
        jmp BallElig1
'''+t[b:]
p.write_text(t)
