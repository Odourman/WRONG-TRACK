"""Reproducible checks against native Stella BGRA raster captures, no mocks."""
from pathlib import Path
import numpy as np,json
from PIL import Image,ImageDraw,ImageFont
import sys
R=Path(sys.argv[1]); W=Path(sys.argv[2]); A=Path(sys.argv[3])
def crop(p,fr):
 for f in p.glob('*.bgra'):
  a,b=map(int,f.stem.split('-'))
  if a<=fr<b:
   s=np.memmap(f,mode='r',dtype='uint8').reshape((b-a,228,160,4))
   return np.array(s[fr-a,:,:,:3][:,:,::-1])
 raise ValueError((p,fr))
details=[]
cases=[
 ('1-271-2-0',3805,'1P','Lok 2','$B6',[55,149,118]),
 ('1-271-2-0',6329,'1P','Lok 2','$B6',[55,149,118]),
 ('1-271-2-0',14382,'1P','Lok 1','$36',[192,97,47]),
 ('2-917-3-3',3175,'2P','Lok 1','$36',[192,97,47]),
 ('2-917-3-3',23856,'2P','Lok 2','$B6',[55,149,118]),
 ('2-917-3-3',17459,'2P','Oavgjort',None,None),
 ('2-419-1-1',11699,'2P','Lok 1','$36',[192,97,47]),
 ('2-641-2-3',14315,'2P','Lok 2','$B6',[55,149,118]),
 ('2-641-2-3',22683,'2P','Oavgjort',None,None)]
def ram(p,fr):
 return bytes.fromhex((p/'ram.tsv').read_text().splitlines()[fr].split()[2])
for t,fr,mode,label,code,rgb in cases:
 p=R/t;q=W/t/'CP7'
 x=crop(q,fr);y=crop(p,fr)
 changed=(x!=y).any(-1); rows=np.flatnonzero(changed.any(1))
 assert np.array_equal((x!=0).any(-1),(y!=0).any(-1)),(t,fr)
 if rgb:
  assert rows.tolist()==list(range(72,97)),(t,fr,rows)
  assert (y[changed]==rgb).all(),(t,fr)
  assert (x[changed]==[205,155,62]).all(),(t,fr)
 else:assert not rows.size,(t,fr)
 h=ram(p,fr)
 a,b=[int.from_bytes(h[i:i+2],'little') for i in (0x4d,0x4f)]
 assert (a>b)-(a<b)==(1 if label=='Lok 1' else -1 if label=='Lok 2' else 0)
 details.append(dict(route=t,frame=fr,mode=mode,label=label,TIA=code,RGB=rgb,changed_pixels=int(changed.sum()),score=[a,b],remaining_lives=h[0x4b]&15))
x0=crop(A,10773);x1=crop(R/'2-641-2-3',10773)
same=(x0!=x1).any(-1); uy,ux=np.nonzero(same)
assert set(uy)=={105,107,109,111,113} and (x0[same]==[205,175,74]).all() and (x1[same]==0).all()
assert (x1[np.arange(107,114,2),116:120]==[205,175,74]).all()
assert (x1[np.arange(125,132,2),124:128]==[205,175,74]).all()
assert not x1[np.arange(105,114,2),124:128].any()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
im=Image.new('RGB',(960,760),'#141518');d=ImageDraw.Draw(im)
for i,(t,fr,mode,label,code,rgb) in enumerate(cases[:6]):
 a=crop(R/t,fr)[57:145]
 left=(i%3)*320;top=(i//3)*380
 d.text((left+12,top+12),f'{mode} · {label} · {code or "originalfärg"}',font=F,fill='white')
 im.paste(Image.fromarray(a).resize((320,300),Image.Resampling.NEAREST),(left,top+42))
im.crop((0,0,960,730)).save(R/'WRONG_TRACK_GAME_FREEZE_WINNER.png')
im=Image.new('RGB',(672,280),'#141518');d=ImageDraw.Draw(im)
for j,(t,data) in enumerate([('CP7: bommen ser ut som gods',x0),('Korrigerad: bom och gods åtskilda',x1)]):
 d.text((j*336+10,9),t,font=F,fill='white')
 a=Image.fromarray(data[91:141,99:141,:]).resize((252,230),Image.Resampling.NEAREST)
 im.paste(a,(j*336+28,40))
im.save(R/'WRONG_TRACK_GAME_FREEZE_GHOST.png')
res=dict(verified_result_cases=details,ghost=dict(route="2-641-2-3",frame=10773,removed_pixels=int(same.sum()),rows=sorted(set(map(int,uy))),real_wagon_kept=True,free_wagon_kept=True))
(R/'native-pixel-oracle.json').write_text(json.dumps(res,indent=2)); print(json.dumps(res))
