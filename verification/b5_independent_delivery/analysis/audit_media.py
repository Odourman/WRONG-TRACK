from independent_model import *
import numpy as np,subprocess,math,hashlib
from PIL import Image,ImageDraw
from collections import defaultdict
root=D/'ci_B5'; results={}
for p in ['pv-nine','strategic','cautious','random']:
 data=parse(root/p/'pv-audio.csv'); frames=defaultdict(list)
 for r in data:frames[r['frame']].append(r)
 errors=[];n=0;counts=Counter();writebounds=defaultdict(list)
 for frame,rr in frames.items():
  # state and timer attached to each actual register write; volume is final write.
  regs={r['addr']:r['value'] for r in rr};m=next(r for r in rr if r['addr']==25);e=next(r for r in rr if r['addr']==26);mt=m['state']==1 and m['anim']==0
  want={25:(3 if m['phase']%4==0 else 1) if mt else 0}
  if mt:want[21]=8
  if mt:
   # Actual screen-bank code may write fixed pitch 17 on initial transition.
   bank=(m['pc']>>12)&1 # PC virtual addresses identical; accept only frame-state transition value separately.
   if regs.get(23) not in (16+m['phase'],17 if m['phase']==0 else -1):errors.append((frame,'motor_pitch',regs.get(23),16+m['phase']))
   n+=1
  if 22 in regs:
   typ=e['sfx'];t=e['timer'];counts[f'sfx{typ}']+=1
   if typ==4:want.update({22:8,24:t^31,26:t//2+1})
   else:want.update({22:[0,4,4,4,8,6,4][typ],24:([0,4,0,11,0,7,14][typ]+t)&31,26:t//4+2})
  else:want[26]=0;counts['muted_effect']+=1
  for a,v in want.items():
   n+=1
   if regs.get(a)!=v:errors.append((frame,a,regs.get(a),v))
  for r in rr:writebounds[r['addr']].append(r['scanline']*228+r['clock'])
 results[p]={'frames_with_writes':len(frames),'register_writes':len(data),'checks':n,'errors':errors[:25],'error_count':len(errors),'effect_frames':dict(counts),'raster_clock_range':{str(k):[min(v),max(v)] for k,v in writebounds.items()}}
p=root/'pv-nine';raw=np.fromfile(p/'audio.u8',dtype=np.uint8);a=json.loads((p/'alignment.json').read_text());al=raw[a['trim_samples']:];assert len(al)==a['frames']*524
v=p/'longplay.mp4'; # all coded video frames decoded; per-frame hash preserved
subprocess.run(['ffmpeg','-v','error','-y','-i',str(v),'-map','0:v','-f','framemd5',str(D/'decoded_video_framemd5.txt')],check=True)
lines=[x for x in (D/'decoded_video_framemd5.txt').read_text().splitlines() if x and not x.startswith('#')];orig=[x for x in (p/'frames.md5').read_text().splitlines() if x and not x.startswith('#')]
pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(v),'-map','0:a','-f','f32le','-']),dtype='<f4');peak=float(np.max(np.abs(pcm)))
# Exact decoded-video frame count, not equality to pre-encoding RGB (lossy).
results['media']={'frames_expected':a['frames'],'frames_decoded':len(lines),'raw_frame_hashes':len(orig),'raw_audio_samples':len(raw),'aligned_samples':len(al),'alignment_trim_samples':a['trim_samples'],'sample_rate':a['sample_rate'],'raw_min':int(al.min()),'raw_max':int(al.max()),'raw_zero_count':int(np.sum(al==0)),'raw_255_count':int(np.sum(al==255)),'aac_pcm_samples':len(pcm),'aac_peak':peak,'aac_peak_dbfs':20*math.log10(peak),'aac_clipped_samples':int(np.sum(np.abs(pcm)>=1)), 'video_sha256':hashlib.sha256(v.read_bytes()).hexdigest()}
# representative actual frames, state-based select. Subtract first 12 warmup frames, then index zero.
rs=parse(p/'pv-state.csv');w=[];seen=set()
for row in rs[12:]:
 tags=[]
 if row['state']==0 and row['frame']>30:tags=['title']
 if row['state']==2:tags=['gameover']
 if row['state']==1:
  if row['anim'] in (24,16,8,1):tags=[f'explosion {row["anim"]}']
  elif row['anim']==0:
   if row['cargo']==3 and row['phase']==4:tags.append(f'full train map {row["mapped_bank"]}')
   if row['cargo']==0 and row['level'] in (1,9) and row['phase']==0:tags.append(f'level {row["level"]}')
   if row['deliveryflash']>0 and row['risk']:tags.append('risk delivery')
   if row['deliveryflash']>0 and not row['risk']:tags.append('safe delivery')
 for tag in tags:
  if tag not in seen:seen.add(tag);w.append((row['frame']-13,tag,row['frame']))
sel=sorted(w)[:16];imgs=[]
for i,t,f in sel:
 q=D/f'visual_{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(i/60),'-i',str(v),'-frames:v','1',str(q)],check=True);im=Image.open(q).convert('RGB');im.thumbnail((240,336));imgs.append((im,t,f))
canvas=Image.new('RGB',(4*256,math.ceil(len(imgs)/4)*363),'#171c26');dr=ImageDraw.Draw(canvas)
for i,(im,t,f) in enumerate(imgs):x=(i%4)*256;y=(i//4)*363;canvas.paste(im,(x+8,y));dr.text((x+8,y+338),f'{t} / frame {f}',fill='white')
canvas.save(D/'B5_INDEPENDENT_CONTACT.png');results['media']['visual_frames']=sel
(D/'media_audit.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2)[:12000])
