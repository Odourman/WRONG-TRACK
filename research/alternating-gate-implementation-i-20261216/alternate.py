from pathlib import Path
import shutil,subprocess,hashlib,json,difflib
from build_ag1 import R,S,D,DASM,replace
orig=D/'AG1-M';d=D/'AG1-M-ABS';d.mkdir(exist_ok=True)
s=(orig/'bank0.asm').read_text()
s=replace(s,'RailPtr=$d7 ; phase-local alias, after ArtPtr to last board row\n','')
s=replace(s,'        lda (RailPtr),y\n        sta $0e','        lda Closed,y\n        sta.w $0e')
s=replace(s,'''AGSelectRail:
        lda #0
        sta RailPtr
        lda #>Closed
        sta RailPtr+1
        bit Lives''','''AGSelectRail:
        lda #>Closed
        bit Lives''')
# Preserve all helper addresses so only selector and ordinary even pre differ.
s=replace(s,'AGOpenGate:\n','        org $f537\nAGOpenGate:\n')
(d/'bank0.asm').write_text(s)
for i in [1,2,3]:shutil.copyfile(orig/f'bank{i}.asm',d/f'bank{i}.asm')
for i in range(4):
 p=subprocess.run([str(DASM),f'bank{i}.asm','-f3',f'-obank{i}.bin',f'-lbank{i}.lst',f'-sbank{i}.sym'],cwd=d,capture_output=True,text=True);(d/f'build{i}.log').write_text(p.stdout+p.stderr);assert p.returncode==0,(i,p.stdout,p.stderr)
 assert (d/f'bank{i}.bin').stat().st_size==4096
rom=b''.join((d/f'bank{i}.bin').read_bytes() for i in range(4));(d/'game.bin').write_bytes(rom)
res={'name':d.name,'size':len(rom),'sha256':hashlib.sha256(rom).hexdigest(),'bank_diff':[sum(a!=b for a,b in zip((S/f'bank{i}.bin').read_bytes(),(d/f'bank{i}.bin').read_bytes())) for i in range(4)]};(d/'identity.json').write_text(json.dumps(res,indent=2));print(res)
(d/'FR1-W_delta.diff').write_text(''.join(''.join(difflib.unified_diff((S/f'bank{i}.asm').read_text().splitlines(True),(d/f'bank{i}.asm').read_text().splitlines(True),f'FR1-W/bank{i}.asm',f'{d.name}/bank{i}.asm')) for i in range(4)))
