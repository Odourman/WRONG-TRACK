from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'D_DUAL_SELECTIVE';dst=root/'D_DUAL_MASKGUARD'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank3.asm';t=p.read_text()
a='''        align 256
Bucket:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00'''
b='''        align 256
; Bucket inputs are raw car rows before rank encoding. NodeY >=28, DY<=16
; and car rows are odd, so even a north edge from the top cannot read <13.
Bucket = $f800
BallElig2:
        ldx $f2
        lda $14,x
        and #$bf
        cmp #$80
        jmp BallGuardResult
        org $f80b
        .byte $00,$00,$00,$00,$00'''
assert t.count(a)==1;t=t.replace(a,b)
a='''BallElig2:
        ldx $f2
        lda $14,x
        bpl BallReject2
        jmp BallSet
BallReject2:
        jmp ReturnBank
; LSB[0] is never read: every Extract* entry is BEQ-gated and repeats only on nonzero.
LSB = $f900
        org $f901
        .byte $01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01'''
b='''BallGuardResult:
        bne BallReject2
        lda $14,x
        jmp BallSet
BallReject2:
        jmp ReturnBank
        align 256
LSB:
        .byte $00,$01,$03,$01,$05,$01,$03,$01,$07,$01,$03,$01,$05,$01,$03,$01'''
assert t.count(a)==1;t=t.replace(a,b);p.write_text(t)
