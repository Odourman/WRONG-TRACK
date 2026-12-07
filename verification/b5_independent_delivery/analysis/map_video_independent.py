from independent_model import *
import numpy as np,subprocess,collections,math
from PIL import Image,ImageDraw
root=D/'ci_B5/pv-nine'; rom=(D/'ci_B5/rom.bin').read_bytes();rs=parse(root/'pv-state.csv')
sy=[]
for b in range(4):
 sy.append({w[0]:int(w[1],16) for l in (D/f'build/production/romdev_v/build/bank{b}.sym').read_text().splitlines() if (w:=l.split()) and len(w)>1 and len(w[1])==4 and all(c in '0123456789abcdef' for c in w[1])})
def tab(b,l,n):o=4096*b+(sy[b][l]&4095);return np.frombuffer(rom[o:o+n],np.uint8)
def mask(b):
 d=np.array([tab(b,f'Rail{i}',48) for i in range(6)]).T;v=[]
 for off in [0,3]:v.extend([(d[:,off]>>i)&1 for i in range(4,8)]+[(d[:,off+1]>>i)&1 for i in range(7,-1,-1)]+[(d[:,off+2]>>i)&1 for i in range(8)])
 return np.array(v).T.astype(bool)
ms=[mask(b) for b in range(4)]
proc=subprocess.Popen(['ffmpeg','-v','error','-i',str(root/'longplay.mp4'),'-vf','scale=160:224:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
frames=0;counts=Counter();witness=[];shots=[];seen=set();first=None;synthetic={};sz=160*224*3
while True:
 raw=proc.stdout.read(sz)
 if not raw:break
 assert len(raw)==sz; a=np.frombuffer(raw,np.uint8).reshape(224,160,3);i=frames;frames+=1;counts['black_frames']+=int(a.max()<25)
 # PixelRenderer captures the previous rendered scene: row for prior update, not new state at frame boundary.
 s=rs[i+11];scr=s['state'];b=s['mapped_bank'];counts[f'screen_{scr}']+=1
 if scr==0 and i>20:tags=['title']
 elif scr==2:tags=['gameover']
 elif s['anim'] in (24,16,8,1):tags=[f'explosion {s["anim"]}']
 else:
  tags=[]
  if s['cargo']==3 and s['phase']==4:tags.append(f'full train map {b}')
  if s['cargo']==0 and s['level'] in (1,9) and s['phase']==1:tags.append(f'level {s["level"]}')
  if s['deliveryflash']>0 and s['risk']:tags.append('risk delivery')
  if s['deliveryflash']>0 and not s['risk']:tags.append('safe delivery')
 for tag in tags:
  if tag not in seen:seen.add(tag);shots.append((i,tag,a.copy()))
 if scr!=1:continue
 m=ms[b][5:43];p=a[34:184:4,2::4].astype(np.int16);bg=a[34:184:4,0:1].astype(np.int16);dist=np.max(np.abs(p-bg),axis=2);counts[f'map{b}_cell_checks']+=int(m.sum());missing=m&(dist<=45);counts[f'map{b}_low_contrast_cells']+=int(missing.sum());counts[f'map{b}_frames']+=1
 if missing.any() and len(witness)<30:witness.append((i,b,np.argwhere(missing).tolist()))
 if b==0 and first is None and not s['anim'] and not s['deliveryflash'] and not missing.any():
  first=a.copy();other=ms[1][5:43];wrong=~other&m;# synthetic observations use actual image, not modified ROM
  mod=dist.copy();mod[wrong]=0
  synthetic['wrong_map']={'frame_index':i,'actual_missing':int(missing.sum()),'modified_missing':int((m&(mod<=45)).sum()),'deleted_cell_count':int(wrong.sum())}
  q=np.argwhere(m)[0];mod2=dist.copy();mod2[tuple(q)]=0;synthetic['deleted_rail_cell']={'actual_missing':0,'modified_missing':int((m&(mod2<=45)).sum()),'cell':q.tolist()}
proc.wait();assert proc.returncode==0
canvas=Image.new('RGB',(4*256,math.ceil(len(shots)/4)*363),'#171c26');dr=ImageDraw.Draw(canvas)
for i,(f,t,a) in enumerate(shots):x=i%4*256;y=i//4*363;im=Image.fromarray(a).resize((240,336),Image.Resampling.NEAREST);canvas.paste(im,(x+8,y));dr.text((x+8,y+338),f'{t} / video frame {f}',fill='white')
canvas.save(D/'B5_INDEPENDENT_CONTACT.png');out={'frames':frames,'counts':dict(counts),'witness_low_contrast':witness,'synthetic_observation_negatives':synthetic,'alignment':'video index i mapped to state row index i+11 (pre-render previous state)','shot_labels':[(i,t) for i,t,a in shots]}
(D/'map_video_independent.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2)[:7000])
