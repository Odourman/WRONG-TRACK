from pathlib import Path
import shutil,re
root=Path(__file__).resolve().parents[1]
src=root/'B_PTR_PREWSYNC';dst=root/'E_VERTICAL_OUTER'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def sw(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
t=sw(t,'BallPose2:\n        lda #70','BallPose2:\n        lda $f1')
pre,b=t.split('        org $f61c\n',1);table,rest=b.split('GlyphLow:\n',1)
n=[int(x,16) for x in re.findall(r'\$([a-f0-9]{2})',table)]
assert len(n)==136
for i in range(1,len(n),2):n[i]={43:0x82,51:0x80}.get(28+i,0)
t=pre+'        org $f61c\n'+''.join('        .byte '+','.join(f'${d:02x}' for d in n[i:i+16])+'\n' for i in range(0,len(n),16))+'GlyphLow:\n'+rest
p.write_text(t)
p=dst/'src/bank1.asm';t=p.read_text()
t=sw(t,'CoordReturn:\n        jmp ReturnBank','CoordReturn:\n        jmp OuterBallPlan')
a='        align 256\nWest0:'
b='''        org $f5bb
OuterBallPlan:
        lda #108
        sta $f2
        lda #14
        sta $f1
        lda #29
        sta $f3
        lda Joy1
        and #$18
        cmp #8
        bne OuterDone
        lda Lives
        and #$20
        bne OuterDone
        lda Hist1
        sec
        sbc Hist1+1
        cmp #16
        beq OuterVertical
        cmp #240
        bne OuterDone
OuterVertical:
        lda YCoords+3
        cmp #29
        bcc OuterDone
        cmp #44
        bcs OuterDone
        sta $f3
        jmp OuterColumn
OuterDone:
        jmp ReturnBank
        align 256
West0:'''
t=sw(t,a,b)
i=t.index('        align 256',t.index('ZDone5:'))
t=t[:i]+'''        org $f7ca
OuterColumn:
        lda XCoords+3
        beq OuterLeft
        cmp #15
        bne OuterReject
        lda #138
        sta $f1
        lda #147
        bne OuterScan
OuterLeft:
        lda #128
OuterScan:
        sta $f2
        jmp OuterOccupancy
OuterReject:
        jmp OuterUnsafe
'''+t[i:]
t=sw(t,'        align 256\nNodeY:', '''        org $fac8
OuterOccupancy:
        lda XCoords+3
        sta Tmp0
        ldx #8
OuterOther:
        cpx #3
        beq OuterNext
        lda XCoords,x
        cmp Tmp0
        bne OuterNext
        lda YCoords,x
        sec
        sbc $f3
        clc
        adc #7
        cmp #15
        bcc OuterUnsafe
OuterNext:
        dex
        bpl OuterOther
        jmp ReturnBank
OuterUnsafe:
        lda #108
        sta $f2
        jmp ReturnBank
        align 256
NodeY:''')
t=sw(t,'''        lda $ef
        cmp #1
        bne BallPreWait
        lda #$80
        sta Left+1
        lda #11
        sta $ef''','''        lda $ef
        cmp #25
        beq BallPreWait
        ldx $f2
        lda #1
        sta $14,x
        lda #25
        sta $ef''')
p.write_text(t)
p=dst/'src/bank2.asm';t=p.read_text()
t=sw(t,'BallInit:\n        lda #11','BallInit:\n        lda #25')
t=sw(t,'PrepKeepEligibility:\n        jmp ReturnBank','PrepKeepEligibility:\n        jmp OuterBallPrepare')
i=t.index('        align 256',t.index('BallInit:'))
t=t[:i]+'''OuterBallPrepare:
        ldx $f2
        bpl OuterBallReturn
        jmp PaintBank
OuterBallReturn:
        jmp ReturnBank
'''+t[i:]
p.write_text(t)
p=dst/'src/bank3.asm';t=p.read_text()
t=sw(t,'''BallElig1:
        lda Ends
        cmp #29
        bne ReturnBank
        lda Ends+1
        cmp #37
        bne ReturnBank
        jmp BallElig2''','''BallElig1:
        lda Ends
        cmp $f3
        bne ReturnBank
        adc #7             ; carry is set by the matching CMP
        cmp Ends+1
        bne ReturnBank
        jmp BallElig2''')
t=sw(t,'''        align 256
Bucket:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00''','''        align 256
; Bucket inputs are raw car rows >=13, before rank encoding.
Bucket = $f800
BallElig2:
        ldx $f2
        lda $14,x
        cmp #1
        jmp OuterBallPulse
        org $f809
        .byte $00,$00,$00,$00,$00,$00,$00''')
t=sw(t,'''BallElig2:
        lda Left+1
        cmp #$80
        bne BallReject2
        jmp BallSet''','''OuterBallPulse:
        bne BallReject2
        lda #44
        sbc $f3
        jmp BallSet''')
t=sw(t,'''BallSet:
        ldy #1
        sty $ef
        bne BallMask''','''BallSet:
        sta $ef
        bne BallMask''')
t=sw(t,'''        lda #0
        sta Left+1
        jmp ReturnBank''','''        lda #0
        sta $14,x
        jmp ReturnBank''')
p.write_text(t)
