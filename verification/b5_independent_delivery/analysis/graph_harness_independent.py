from pathlib import Path
import subprocess,os,re,json,hashlib
from stock_fixtures import D,B,ROM,G,sym,run,ram
rom=ROM.read_bytes();graphs=json.loads((B/'graphs.json').read_text());results=[]
# Test same machine code and surrounding data, including out-of-domain reads, in separate 4K fixture.
asm='''        processor 6502
        org $F000
        sei
        cld
        ldx #$ff
        txs
        lda #0
        ldx #7
Clr:
        sta $80,x
        dex
        bpl Clr
        ldx #0
Again:
        jsr $F900
        cmp ExpA,x
        beq Aok
        cpx #192
        bcs Aoutside
        inc $80
        jmp Aok
Aoutside:
        inc $84
Aok:
        lda $db
        cmp ExpN,x
        beq Nok
        cpx #192
        bcs Noutside
        inc $81
        jmp Nok
Noutside:
        inc $85
Nok:
        stx $83
        tsx
        cpx #$ff
        beq StackOk
        inc $82
StackOk:
        ldx $83
        inx
        bne Again
        lda #$a5
        sta $86
Done:
        jmp Done
        org $F600
ExpN:
        incbin "next.bin"
        org $F700
ExpA:
        incbin "alt.bin"
        org $F800
        incbin "exact.bin"
        org $FFFC
        .word $F000,$F000
'''
for b in range(2):
 p=D/f'decoder_fixture{b}';p.mkdir(exist_ok=True);data=rom[b*4096:(b+1)*4096]
 for n,bs in [('next',bytes(graphs[b]['next'])+b'\xff'*64),('alt',bytes(graphs[b]['alt'])+b'\xff'*64),('exact',data[0x800:0xa00])]: (p/f'{n}.bin').write_bytes(bs)
 (p/'harness.asm').write_text(asm);subprocess.run(['/mnt/data/toolchain/kit/bin/dasm','harness.asm','-f3','-oharness.bin','-sharness.sym','-lharness.lst'],cwd=p,check=True,capture_output=True)
 image=(p/'harness.bin').read_bytes();assert image[0x800:0xa00]==data[0x800:0xa00]
 end=int(re.search(r'^Done\s+([0-9a-f]+)',(p/'harness.sym').read_text(),re.M)[1],16)
 t=run(p/'harness.bin',[f'BREAK PC 0x{end:04x}','RUN','RAM','CPU'],f'decoder_fixture{b}_actual');rs=ram(t);assert len(rs)==1 and rs[0][6]==0xa5
 row=rs[0];results.append(dict(bank=b,domain_cases=192,domain_next_errors=row[1],domain_alt_errors=row[0],stack_errors=row[2],outside_domain_cases=64,outside_next_not_ff=row[5],outside_alt_not_ff=row[4],fixture_sha=hashlib.sha256(image).hexdigest()));print(results[-1])
(D/'decoder_actual.json').write_text(json.dumps(results,indent=2))
