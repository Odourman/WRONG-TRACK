from pathlib import Path
from collections import Counter
import json
a=Path('/tmp/wt-motion-v-native');b=Path('/tmp/wt-ball-ii-bprestress')
key='G_MITT_GL_KNUT'
out={}
for p in sorted(b.glob('*.json')):
 r=p.stem;s=json.loads(p.read_bytes());z=Counter()
 for name,left,right in [('gopher',a/f'{key}.{r}.tsv',b/f'{r}.tsv'),('stella',a/f'{key}.{r}.stella/ram.tsv',b/f'{r}.stella/ram.tsv')]:
  pointer=Counter()
  for i,(l,k) in enumerate(zip(left.open(),right.open(),strict=True)):
   if i<5:continue
   f,h,m=l.split();ff,hh,mm=k.split()
   assert i==int(f)==int(ff),(r,i)
   x,y=bytes.fromhex(m),bytes.fromhex(mm)
   d={j+128 for j,(u,v) in enumerate(zip(x,y)) if u!=v}
   z[name+'_frames']+=1
   z[name+'_raster_diffs']+=h!=hh
   z[name+'_protected_ram_diffs']+=x[57:89]!=y[57:89]
   z[name+'_other_ram_diffs']+=bool(d-{0xef,0xf0})
   z[name+'_old_guard_f1_f3_diffs']+=y[0x71:0x74]!=b'\xa5'*3
   pointer[y[0x6f:0x71].hex()]+=1
   if x[75]&3 and x[75]&12 and not x[75]&48 and ((x[67]>>3&3)+(x[68]>>3&3)+3-(x[74]>>4&7).bit_count())==9:z[name+'_9_and_2']+=1
  z[name+'_ptr_encodings']=dict(pointer)
 q=(a/f'{key}.{r}.tsv.tia').read_bytes();w=(b/f'{r}.tsv.tia').read_bytes()
 z['audio_counts']=[q.count(b'\n'),w.count(b'\n')]
 z['audio_exact']=q==w
 z['stack']=s['stack']
 z['scanlines']=s['scanlines']
 z['vblank_min_INTIM']=min(map(int,s['vblank_initial_intim']))
 z['overscan_min_INTIM']=min(map(int,s['overscan_initial_intim']))
 out[r]=dict(z)
Path('evidence/B_PTR_PRE_STRESS.json').write_text(json.dumps(out,indent=2))
for k,v in out.items():print(k,v)
