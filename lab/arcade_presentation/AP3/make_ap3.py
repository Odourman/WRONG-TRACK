from pathlib import Path
import re
root=Path(__file__).parent
p=root/'production/game.asm'; a=p.read_text();t=(root/'production/tables.inc').read_text()
old='        lda SfxType,x\n        sta AUDC1'; assert a.count(old)==1
a=a.replace(old,'        jmp EffectDispatch\nEffectStore:\n        sta AUDC1')
# Preserve all frame/kernel entry addresses by keeping the same byte count at the call site.
old='NormalEngineColor:\n        lda EngineColors,x\n        rts\n        align 256'
new='''NormalEngineColor:
        lda EngineColors,x
        rts
EffectDispatch:
        cpx #4
        bne NormalEffect
        lda #8
        sta AUDC1
        lda SfxTimer
        eor #31
        sta AUDF1
        lda SfxTimer
        lsr
        clc
        adc #1
        sta AUDV1
        rts
NormalEffect:
        lda SfxType,x
        jmp EffectStore
        align 256'''
assert t.count(old)==4;t=t.replace(old,new)
# Preserve exact page sizes and pointer addresses. Five rows; origin unchanged.
assert t.count('        .byte $24,$7e,$ff,$5a\n        ds 48,0')==4
t=t.replace('        .byte $24,$7e,$ff,$5a\n        ds 48,0','        .byte $24,$5a,$ff,$7e,$24\n        ds 47,0')
assert t.count('        .byte $81,$24,$18,$42\n        ds 41,0')==4
t=t.replace('        .byte $81,$24,$18,$42\n        ds 41,0','        .byte $81,$24,$42,$18,$81\n        ds 40,0')
# Bright initial attack, amber fire, red debris and light smoke, without full-screen flash.
t=t.replace('BlastYellow:\n        lda #$1e','BlastYellow:\n        lda #$1e').replace('BlastOrange:\n        lda #$2a','BlastOrange:\n        lda #$2c').replace('BlastRed:\n        lda #$46','BlastRed:\n        lda #$48')
# BEST has distinct warm gold; SCORE retains original bright yellow. No "new best" semantics added.
assert t.count('ResultBestLine:\n        sta WSYNC\n        lda #$1e')==1
t=t.replace('ResultBestLine:\n        sta WSYNC\n        lda #$1e','ResultBestLine:\n        sta WSYNC\n        lda #$2e')
# Shorter, centred restart label: four full PF cells safe margin on both sides.
font={'F':['111','100','110','100','100'],'I':['111','010','010','010','111'],'R':['110','101','110','101','101'],'E':['111','100','110','100','111'],':':['000','010','000','010','000'],' ':['000']*5,'G':['111','100','101','101','111'],'O':['111','101','101','101','111']}
def pack(bits):return [int(bits[0:4][::-1],2)<<4,int(bits[4:12],2),int(bits[12:20][::-1],2),int(bits[20:24][::-1],2)<<4,int(bits[24:32],2),int(bits[32:40][::-1],2)]
rows=[]
for y in range(5):
 bits='0'.join(font[ch][y] for ch in 'FIRE: GO');x=(40-len(bits))//2;rows.append(pack('0'*x+bits+'0'*(40-len(bits)-x)))
start=t.index('        IF BANK = 2');end=t.index('        IF BANK = 3');b=t[start:end]
for i in range(6):
 pat=rf'(Rail{i}:\n)((?:        \.byte [^\n]*\n)+)';m=re.search(pat,b);vals=[int(z,16) for z in re.findall(r'\$([0-9a-fA-F]{2})',m[2])];assert len(vals)==48
 for y in range(5):vals[42+y]=rows[y][i]
 payload=''.join('        .byte '+','.join(f'${v:02x}' for v in vals[k:k+8])+'\n' for k in range(0,48,8));b=b[:m.start(2)]+payload+b[m.end(2):]
# Stronger red title, slightly brighter instruction.
for name in ['RailColor','RailColorArmed','RailColorClosed','RailColorClosedArmed']:
 m=re.search(rf'({name}:\n)((?:        \.byte [^\n]*\n)+)',b);vals=[int(z,16) for z in re.findall(r'\$([0-9a-fA-F]{2})',m[2])];assert len(vals)==48;vals[2:7]=[0x48]*5;vals[42:47]=[0x0c]*5
 payload=''.join('        .byte '+','.join(f'${v:02x}' for v in vals[k:k+8])+'\n' for k in range(0,48,8));b=b[:m.start(2)]+payload+b[m.end(2):]
t=t[:start]+b+t[end:]
p.write_text(a);(root/'src/main.asm').write_text(a);(root/'production/tables.inc').write_text(t)
