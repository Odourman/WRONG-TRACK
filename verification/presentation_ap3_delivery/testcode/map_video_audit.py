"""Independent lossy-video map occupancy cross-check; only missing expected track cells.
Does not infer TIA pixel-exact colors from compressed footage."""
from pathlib import Path
import sys, subprocess, json, numpy as np
from audit import load
from PIL import Image
R=Path(sys.argv[1]);D=R/'fresh/PV-AP3';rom=(D/'rom.bin').read_bytes()
def mask(rom,b):
 offsets=[0xa00,0xa30,0xa60,0xa90,0xc00,0xc30];d=np.array([list(rom[b*4096+o:b*4096+o+48]) for o in offsets]).T;v=[]
 for off in [0,3]:v.extend([(d[:,off]>>i)&1 for i in range(4,8)]+[(d[:,off+1]>>i)&1 for i in range(7,-1,-1)]+[(d[:,off+2]>>i)&1 for i in range(8)])
 return np.array(v).T.astype(bool)[5:43]
ms=[mask(rom,b) for b in [0,1]]
def eval_map(rgb,m):
 # Cell centres, away from compressed tile borders. Rail foreground remains
 # distinguishable from the background even under a bright locomotive sprite.
 cell=rgb[34:184:4,2::4].astype(np.int16);bg=rgb[34:184:4,0:1].astype(np.int16);fg=np.max(np.abs(cell-bg),axis=2)>45
 return int((m&~fg).sum())
p=D/'pv-nine';r=load(p/'pv-nine.csv.gz');q=subprocess.Popen(['ffmpeg','-v','error','-i',str(p/'longplay.mp4'),'-vf','scale=160:224:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);n=0;bad=0;checks=0;missing=0;witness=[];sz=160*224*3
while True:
 b=q.stdout.read(sz)
 if not b:break
 n+=1
 if n<2 or r[n-2]['screen']!=1:continue
 t=r[n-2];m=ms[(t['level']-1)%2];a=np.frombuffer(b,dtype=np.uint8).reshape(224,160,3);k=eval_map(a,m);checks+=int(m.sum());missing+=k;bad+=bool(k)
 if k and len(witness)<30:witness.append([n,t['level'],k])
q.wait();assert q.returncode==0
# Actual historical negative image vs frozen VI map, not AP3 map (geometry differs).
h=R/'historical/III/deliver';vi=(h/'WRONG_TRACK_ROMDEV_VI_NTSC.bin').read_bytes();a=np.array(Image.open(h/'romiii_map_missing_4718.png').convert('RGB').resize((160,224),Image.Resampling.NEAREST));import csv,gzip
hr=next(x for x in csv.DictReader(gzip.open(h/'romiii_frames.csv.gz','rt')) if x['frame0']=='4718');neg=eval_map(a,mask(vi,(int(hr['render_level'])-1)%2))
res={'all_decoded_frames':n,'expected_track_cell_checks':checks,'missing_cells':missing,'frames_with_missing':bad,'witnesses':witness,'III_historical_actual_image_missing_cells':neg,'III_historical_frame':hr};(R/'map-video-audit.json').write_text(json.dumps(res,indent=2));print(res)
