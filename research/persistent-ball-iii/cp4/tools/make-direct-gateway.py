from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'D_DUAL_AUDIOEXACT';dst=root/'III_DIRECT_PREP_GATE'
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
p=dst/'src/bank2.asm';t=p.read_text()
a='''        sta $f0
        jmp ReturnBank
BallPrepareTail:
        ldx $f2
        bpl BallPrepareReturn
        jmp PaintBank
BallPrepareReturn:
        jmp ReturnBank
        align 256
Contact3:'''
b='''        sta $f0
BallPrepareReturn:
        jmp ReturnBank
BallPrepareTail:
        ldx $f2
        bpl BallPrepareReturn
        jmp BallPrepareGateway
        org $f4fd
BallPrepareGateway:
        lda $fff9
        align 256
Contact3:'''
assert t.count(a)==1;p.write_text(t.replace(a,b))
p=dst/'src/bank3.asm';t=p.read_text()
a='''BoundHi8:
        .byte $00,$00,$00,$00,$00,$00,$00,$00,$01,$01,$02,$02,$04,$04,$08,$08'''
b='''; Raw input lower bound is 13 even for a north departure from NodeY=28:
; it subtracts at most DY=16 and ORs the result with 1. No rank passed here.
BoundHi8 = $f500
BallPrepareArrival:
        jmp BallElig1
        org $f503
        .byte $00,$00,$00,$00,$00,$01,$01,$02,$02,$04,$04,$08,$08'''
assert t.count(a)==1
p.write_text(t.replace(a,b))
