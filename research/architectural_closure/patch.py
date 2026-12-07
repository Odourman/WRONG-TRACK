#!/usr/bin/env python3
"""Apply isolated research variant to generated G2/G2H source. Exact DASM ROM hashes are enforced by CI."""
from pathlib import Path
import re,sys
def patchonce(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
def conditional(new,old):return '        IF BANK < 2\n'+new+'        ELSE\n'+old+'        ENDIF\n'
def kernel(a,t,local=False):
 start=a.index('SRow:\n');end=a.index('EndS:\n',start);old=a[start:end];s=old
 s=patchonce(s,'''        lda (M0Ptr),y
        sta M0G
        lda (M1Ptr),y
        sta M1G
        sta WSYNC
        lda M0G
        sta ENAM0
        lda M1G
        sta ENAM1
''','''        lda (M0Ptr),y
        tax
        lda (M1Ptr),y
        sta WSYNC
        stx ENAM0
        sta ENAM1
''')
 ls=s.index('        stx ENAM0');le=s.index('        sta WSYNC',ls);part=s[ls:le]
 part=patchonce(part,'        nop\n','        bit $80\n')
 part=patchonce(part,'        sta G0\n        dey\n','        sta G0\n        lda (G1Ptr),y\n        sta G1\n        dey\n')
 s=s[:ls]+part+s[le:]
 s=patchonce(s,'        iny\n        lda (G1Ptr),y\n        sta G1\n        dey\n','')
 if local:
  s=patchonce(s,'        nop\n'*7,'        lda (ColorPtr),y\n        tax\n        bit $80\n')
  j=s.index('        lda (ColorPtr),y\n        tax');k=s.index('        sta WSYNC',j)
  part=s[j:k];part=patchonce(part,'        sta PF1\n        lda Rail5,y\n','        sta PF1\n        stx COLUPF\n        lda ($80),y\n        sta COLUPF\n        lda Rail5,y\n');s=s[:j]+part+s[k:]
  s=patchonce(s,'        iny\n        lda (ColorPtr),y\n        sta COLUPF\n','        iny\n        lda ($80),y\n        sta COLUPF\n')
 s+='        ds $F182-*, $EA\n';a=a[:start]+conditional(s,old)+a[end:]
 if local:
  old2='EndD:\n        lda (ColorPtr),y\n        sta COLUPF\n        jmp SRow\n'
  a=patchonce(a,old2,conditional(old2.replace('(ColorPtr)','($80)'),old2))
  sel='''        lda ColorOffsets,x
        sta ColorPtr
        lda ColorHigh,x
        sta ColorPtr+1
'''
  a=patchonce(a,sel,conditional('        jmp SetColorPtrs\n        ds 7,$EA\n',sel)+'ColorPtrsReady:\n')
  for b in [0,1]:
   p=t.index(f'        IF BANK = {b}\n');q=t.index('        ENDIF',p);blk=t[p:q]
   def vals(n):
    z=re.search('^'+n+r':\n((?:\s*\.byte[^\n]*\n)+)',blk,re.M);return [int(x,16) for x in re.findall(r'\$([0-9a-fA-F]{2})',z.group(1))]
   base=[vals('RailColor'),vals('RailColorArmed')];assert all(len(x)==48 for x in base)
   for sfx in ['Warning','Closed']:
    for i,arm in enumerate(['','Armed']):
     n=vals('RailColor'+sfx+arm);assert all(x==y for j,(x,y) in enumerate(zip(n,base[i])) if j!=31)
   for x in base:x[31]=0x08
   add='BaseColor:\n        .byte '+','.join('$%02x'%x for x in base[0])+'\nBaseColorArmed:\n        .byte '+','.join('$%02x'%x for x in base[1])+'\n'
   blk=patchonce(blk,'        ds $F8C0-*,0\n',add+'        ds $F8C0-*,0\n')
   helper='''SetColorPtrs:
        lda ColorOffsets,x
        sta ColorPtr
        lda ColorHigh,x
        sta ColorPtr+1
        txa
        and #1
        tax
        lda BaseOffsets,x
        sta $80
        lda #>BaseColor
        sta $81
        jmp ColorPtrsReady
BaseOffsets:
        .byte <BaseColor,<BaseColorArmed
'''
   blk=patchonce(blk,'        ds $F9C0-*,0\n',helper+'        ds $F9C0-*,0\n');t=t[:p]+blk+t[q:]
 return a,t
def hud(a,t):
 start=a.index('HudPairLoop:\n');end=a.index('AudioTick:\n',start);old=a[start:end]
 a=a[:start]+conditional('        jmp HudPairHoist\n        ds $F78F-*, $EA\n',old)+a[end:]
 helper='''HudPairHoist:
        lda HudReverse
        bne HudPairRev
HudPairNorm:
        ldx HudA
        lda FontHigh,x
        ldx HudB
        ora FontLow,x
        sta (HudPtr),y
        inc HudA
        inc HudB
        iny
        cpy #5
        bne HudPairNorm
        rts
HudPairRev:
        ldx HudA
        lda FontRevLow,x
        ldx HudB
        ora FontRevHigh,x
        sta (HudPtr),y
        inc HudA
        inc HudB
        iny
        cpy #5
        bne HudPairRev
        rts
'''
 assert t.count('        ds $F8C0-*,0\n')==2
 t=t.replace('        ds $F8C0-*,0\n',helper+'        ds $F8C0-*,0\n')
 return a,t
def art(a,t):
 a,t=kernel(a,t,True)
 for b in [0,1]:
  p=t.index(f'        IF BANK = {b}\n');q=t.index('        ENDIF',p);blk=t[p:q]
  blk=patchonce(blk,'$18,$3C,$7E,$5A','$24,$7E,$5A,$7E')
  blk=patchonce(blk,'$81,$24,$42,$18,$81','$00,$24,$18,$24,$00')
  blk=patchonce(blk,'        lda #$6C\n','        lda #$06\n')
  t=t[:p]+blk+t[q:]
 return a,t
p=Path(sys.argv[2]);a=(p/'game.asm').read_text();t=(p/'tables.inc').read_text()
fn={'G2K':lambda a,t:kernel(a,t),'G2KL':lambda a,t:kernel(a,t,True),'G2HH':hud,'G2KLA':art}[sys.argv[1]]
a,t=fn(a,t);(p/'game.asm').write_text(a);(p/'tables.inc').write_text(t)
