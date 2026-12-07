#!/usr/bin/env python3
"""Isolated research generator from frozen G1T. No production changes."""
from pathlib import Path
import re,json,shutil,sys
root=Path("lab/graphics_math_20261207")
src=root/"G1/production"; out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
asm=(src/"game.asm").read_text(); tab=(root/"G1T/tables.inc").read_text()
graphs=json.loads((src/"graphs.json").read_text())
old="""        lda Next,x
        sta Dest
        lda Alt,x"""
new="""        IF BANK < 2
        jsr NextAltPacked
        nop
        nop
        nop
        nop
        nop
        ELSE
"""+old+"""
        ENDIF"""
lookup="""NextAltPacked:
        txa
        lsr
        tay
        lda GraphPacked,y
        bcc PackedLow
        lsr
        lsr
        lsr
        lsr
PackedLow:
        and #$0f
        tay
        beq PackedInvalid
        txa
        clc
        adc PackedDelta,y
        sta Dest
        cpy #5
        bne PackedNoAlt
        txa
        clc
        adc #$10
        rts
PackedInvalid:
        lda #$ff
        sta Dest
        rts
PackedNoAlt:
        lda #$ff
        rts
PackedDelta:
        .byte 0,1,$ff,$10,$f0,1
"""
hud="""HudFast:
        lda GameState
        cmp #1
        bne HudRebuild
        lda Phase
        beq HudRebuild
        lda CrashAnim
        cmp #24
        beq HudRebuild
        rts
HudRebuild:
        jmp MakeHud
"""
if sys.argv[1]!="G1T":
    assert asm.count(old)==1
    asm=asm.replace(old,new)
    if sys.argv[1]=="G2H":
        asm=asm.replace("        jsr MakeHud\n","        IF BANK < 2\n        jsr HudFast\n        ELSE\n        jsr MakeHud\n        ENDIF\n")
    for bank,m in enumerate(graphs):
        codes=[]
        for i,(n,a) in enumerate(zip(m["next"],m["alt"])):
            if a!=255:
                assert n==i+1 and a==i+16
                c=5
            elif n==255: c=0
            else: c={1:1,-1:2,16:3,-16:4}[n-i]
            codes.append(c)
        bs=bytes(codes[i]|codes[i+1]<<4 for i in range(0,len(codes),2));assert len(bs)==96
        for i in range(192):
            c=(bs[i//2]>>(4*(i%2)))&15
            assert (255 if c==0 else i+[0,1,-1,16,-16,1][c])==m["next"][i]
            assert (i+16 if c==5 else 255)==m["alt"][i]
        start=tab.index(f"        IF BANK = {bank}\n")
        end=tab.index("        ENDIF",start)+len("        ENDIF")
        block=tab[start:end]
        rows="".join("        .byte "+",".join("$"+format(x,"02x") for x in bs[i:i+16])+"\n" for i in range(0,96,16))
        block,n=re.subn(r"Next:\n.*?(?=RailColorWarning:)","GraphPacked:\n"+rows+"        ds $F8C0-*,0\n",block,flags=re.S);assert n==1
        block,n=re.subn(r"Alt:\n.*?(?=RailColorWarningArmed:)",lookup+(hud if sys.argv[1]=="G2H" else "")+"        ds $F9C0-*,0\n",block,flags=re.S);assert n==1
        tab=tab[:start]+block+tab[end:]
(out/"game.asm").write_text(asm);(out/"tables.inc").write_text(tab);shutil.copy(src/"graphs.json",out/"graphs.json")
