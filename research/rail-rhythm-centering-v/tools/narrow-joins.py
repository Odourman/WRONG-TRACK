from pathlib import Path
import shutil,json
cfg={32:0x40,80:0x41,112:0x41,160:0x40}
def asm(seq):
 return ''.join('        .byte '+','.join(f'${n:02x}' for n in seq[i:i+16])+'\n' for i in range(0,len(seq),16))
for old,new in [('F_MITT_REN_VAKT','G_MITT_GL_KNUT'),('E_MITT_VAKT','H_MITT_GL_KNUT'),('A_JAMN_RYTM','K_JAMN_GL_KNUT'),('B_LUFTIG_RYTM','L_LUFTIG_GL_KNUT')]:
 i=Path('variants')/old;p=Path('variants')/new
 p.mkdir(exist_ok=True,parents=True);shutil.copytree(i/'src',p/'src',dirs_exist_ok=True);shutil.copyfile(i/'build.sh',p/'build.sh')
 oldb=(i/'build/bank0.bin').read_bytes()
 b=p/'src/bank0.asm';text=b.read_text()
 for base,org,end in [(0x500,'f51c','GlyphHigh'),(0x700,'f71c','RevHigh')]:
  data=list(oldb[base+28:base+164])
  for yy,mask in cfg.items():
   assert data[yy-28]&mask==mask
   data[yy-28]&=~mask
  prefix,t=text.split('        org $'+org+'\n',1);_,tail=t.split(end+':\n',1)
  text=prefix+'        org $'+org+'\n'+asm(data)+end+':\n'+tail
 b.write_text(text)
 meta=json.loads((i/'layout.json').read_text())
 meta.update(variant=new,parent=old,intersection_bits_removed={str(k):v for k,v in cfg.items()})
 (p/'layout.json').write_text(json.dumps(meta,indent=2))
