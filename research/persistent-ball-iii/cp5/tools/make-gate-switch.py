from pathlib import Path
import shutil,re
P=Path(__file__).resolve().parents[1]
src=P/'III_SEAM_BOTH_29_77'; dst=P/'III_GATE_SWITCH_PROOF'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def swap(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
a,b=t.split('        org $f61c\n',1);tab,c=b.split('GlyphLow:\n',1)
n=[int(x,16) for x in re.findall(r'\$([a-f0-9]{2})',tab)];assert len(n)==136
for i in range(1,len(n),2): n[i]={77:0x82,85:0x80}.get(28+i,0)
t=a+'        org $f61c\n'+''.join('        .byte '+','.join(f'${d:02x}' for d in n[i:i+16])+'\n' for i in range(0,len(n),16))+'GlyphLow:\n'+c
t=swap(t,'cpy #100\n        bne GEPre\n        jmp EvenPre','cpy #100\n        bne GEPre\n        jmp TestLateGate')
t=swap(t,'Finish: sta $02\n        jmp HUDBottom','Finish: jmp TestGateRestore\n        nop')
a='''        .byte $00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00
        .byte $80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00
        .byte $00,$00,$80,$00,$00,$00,$00,$00,$80,$00,$00,$00,$00,$00,$80,$00'''
b='''TestLateGate:               ; open rail line data 33..59 unused by gate window
        lda $ef
        sta $f3
        lda #62
        sta $ef
        jmp EvenPre
TestGateRestore:
        sta $02
        lda $f3
        sta $ef
        jmp HUDBottom
        org $f54c'''
# exact end relative to original sequence of 11+16+16 bytes is f54c
t=swap(t,a,b)
p.write_text(t)
