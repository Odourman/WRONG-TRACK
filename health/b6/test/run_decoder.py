from pathlib import Path
import subprocess,os,re,json,hashlib,shutil
from stock_fixtures import run,ram
D=Path(__file__).parent;R=D.parents[1];old=R/'verification/verification_b5/decoder_fixture0/harness.asm';results=[]
for v in ['B5','H1']:
 B=R/v/'production'; rom=(B/'romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();graphs=json.loads((B/'graphs.json').read_text())
 for b in range(2):
  p=D/f'{v}_decoder{b}';p.mkdir(exist_ok=True);data=rom[b*4096:(b+1)*4096]
  for n,bs in [('next',bytes(graphs[b]['next'])+b'\xff'*64),('alt',bytes(graphs[b]['alt'])+b'\xff'*64),('exact',data[0x800:0xa00])]: (p/f'{n}.bin').write_bytes(bs)
  shutil.copyfile(old,p/'harness.asm');subprocess.run([str(R/'toolchain/kit/bin/dasm'),'harness.asm','-f3','-oharness.bin','-sharness.sym','-lharness.lst'],cwd=p,check=True,capture_output=True)
  image=(p/'harness.bin').read_bytes();assert image[0x800:0xa00]==data[0x800:0xa00]
  end=int(re.search(r'^Done\s+([0-9a-f]+)',(p/'harness.sym').read_text(),re.M)[1],16)
  txt=run(p/'harness.bin',[f'BREAK PC 0x{end:04x}','RUN','RAM','CPU'],f'{v}_decoder{b}_actual');rs=ram(txt);assert len(rs)==1 and rs[0][6]==0xa5
  row=rs[0];results.append(dict(version=v,bank=b,domain_cases=192,domain_next_errors=row[1],domain_alt_errors=row[0],stack_errors=row[2],outside_domain_cases=64,outside_next_not_ff=row[5],outside_alt_not_ff=row[4],fixture_sha=hashlib.sha256(image).hexdigest()));print(results[-1])
(D/'decoder_actual.json').write_text(json.dumps(results,indent=2)+'\n')
assert all(x['domain_next_errors']==x['domain_alt_errors']==x['stack_errors']==0 for x in results)
assert all(x['outside_next_not_ff']==x['outside_alt_not_ff']==0 for x in results if x['version']=='H1')
assert sum(x['outside_next_not_ff'] for x in results if x['version']=='B5')==76
