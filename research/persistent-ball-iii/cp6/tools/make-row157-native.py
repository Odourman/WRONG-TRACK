from pathlib import Path
import shutil
P=Path(__file__).resolve().parents[1]
src=P/'III_SEAM_TRIPLE_RESYNC';dst=Path('/tmp/III_SEAM_ROW157_NATIVE')
shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
def swap(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
p=dst/'src/bank0.asm';t=p.read_text()
a=t.index('BallPoseLane:');b=t.index('GlyphHigh:',a)
ref=Path(src/'build/bank0.bin').read_bytes()
raw=Path(P/'III_SEAM_BOTH_29_77/build/bank0.bin').read_bytes()
def dat(v,a,b):return ''.join('        .byte '+','.join(f'${d:02x}' for d in v[i:min(i+16,b)])+'\n' for i in range(a,b,16))
t=t[:a]+dat(raw,0x568,0x598)+'''BallPoseLane:              ; F598..F59E; Position low operand at F59D is ON.
        and #$1f
        ora #$40          ; seam X in [64,95]
        jmp Position
'''+dat(raw,0x59f,0x5a4)+t[b:]
t=swap(t,'        sta $0e\n        sta $0f\n        sta $0d\n        lda #5\n        sta $df','        sta $0e\n        sta $0f\n        sta $1f           ; clear Ball after its terminal y163 row\n        lda #5\n        sta $df')
p.write_text(t)
p=dst/'src/bank1.asm';t=p.read_text()
a=t.index('        lda YCoords,y\n        cmp #29'); b=t.index('BallScanLane:',a)
t=t[:a]+'''        lda YCoords,y
        cmp #157
        bne BallNextSlot
'''+t[b:]
p.write_text(t)
p=dst/'src/bank3.asm';t=p.read_text();i=t.index('BallLaneGate:');j=t.index('        org $f50d',i)
t=t[:i]+'''BallLaneGate:
        lda #157
        jmp BallElig1
'''+t[j:];p.write_text(t)
