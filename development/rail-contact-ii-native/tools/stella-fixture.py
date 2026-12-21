"""Step two independent native Stella libretro instances on identical control input."""
import collections as C, csv, gzip, hashlib, json, os, struct, sys, wave
from pathlib import Path
import numpy as np
B=Path(__file__).parent
root=Path.cwd()
tape=Path(sys.argv[1]).read_bytes()
length=int(sys.argv[2]) if len(sys.argv)>2 else len(tape)//2
base=sys.argv[3] if len(sys.argv)>3 else 'REF'
candidate=sys.argv[4] if len(sys.argv)>4 else 'A'
run=B / ('fixture-'+candidate+'-'+base+'-'+Path(sys.argv[1]).stem)
run.mkdir(exist_ok=True)
(run/'fixture.csv').unlink(missing_ok=True)
code=(B/'stella-window.py').read_text().split('# Passive native capture, recorded controller inputs only.')[0]
def init(tag):
 import sys
 keep=sys.argv
 try:
  sys.argv=['stella-window.py',str(B/'cores'/f'{tag}.so'),str(B/f'build-{tag}'/'WRONG_TRACK_NTSC_F6.bin'),keep[1],str(length),str(run)]
  d={}
  exec(code,d)
  cl=d['core']
  cl.retro_get_memory_data.restype=d['C'].c_void_p
  cl.retro_health_scanlines.restype=d['C'].c_uint
  cl.retro_get_memory_size.restype=d['C'].c_size_t
  assert cl.retro_get_memory_size(2)==128
  d['ram']=cl.retro_get_memory_data(2)
  return d
 finally:
  sys.argv=keep

a,b=init(base),init(candidate)
assert a['av'].rate==b['av'].rate and a['av'].fps==b['av'].fps
start,stop=map(int,os.getenv('WT_MEDIA','0:0').split(':'))
indices=Path(os.getenv('WT_SAMPLES','/no-file'))
watch=set(map(int,indices.read_text().split())) if indices.is_file() else set()
class Audio:
 def __init__(self):self.current=[]
 def writeframesraw(self,x):self.current.append(x)
for c in (a,b):c['pcm']=Audio()
audio_hash=hashlib.sha256()
WIDTH=160; HEIGHT=228; N=WIDTH*HEIGHT*4
assert 0<=start<=stop<=length
wf=wave.open(str(run/'audio.wav'),'wb') if stop else None
if wf:wf.setparams((2,2,round(a['av'].rate),0,'NONE','not compressed'))
movie=gzip.open(run/'video.bgra.gz','wb',compresslevel=1) if stop else None
k=C.Counter();scans=C.Counter();colorpairs=C.Counter();rows=C.Counter();unexpected=C.Counter();examples={};live_phase=C.Counter();fmt=['frame','raster','input0','input1','ram','changed','xout','colorout','minx','maxx','miny','maxy','pcm_samples']
with gzip.open(run/'frames.csv.gz','wt',compresslevel=1) as out:
 w=csv.writer(out);w.writerow(fmt)
 for i in range(length):
  keys={(port,key):1 for port,buttons in enumerate(tape[2*i:2*i+2]) for bit,key in enumerate((0,10,3,2,4,5,6,7)) if buttons>>bit&1}
  if 160<=i<288:
   block,frame = divmod(i-160,8)
   target=(16,40,112,136)[block%4]
   y=40+(block//4)
   d=block//4
   setup=(target,y,d,target,y,d)
   if frame in (4,7): setup=(target,y,d,target+5,y,d)
   if frame in (5,6): setup=(target,y,d,target,y,(d+2)%4)
   for c in (a,b):
    ram=c['C'];assert ram.string_at(c['ram']+75,1)[0]&15==15
    ram.memmove(c['ram']+81,bytes(setup),6)
  for c in (a,b):
   c['keys']=keys
   c['pcm'].current=[]
   c['core'].retro_run()
  r1,r2=[c['C'].string_at(c['ram'],128) for c in (a,b)]
  sa,sb=[c['core'].retro_health_scanlines() for c in (a,b)]
  pa,pb=[b''.join(c['pcm'].current) for c in (a,b)]
  audio_hash.update(pb)
  k['ram_diff']+=r1!=r2;k['pcm_diff']+=pa!=pb;k['raster_diff']+=sa!=sb
  scans[str(sb)]+=1
  if i>=5:k['mature_non262']+=sb!=262
  k['pcm_samples']+=len(pb)//4
  xy=('','','','');delta=xout=cout=0
  if a['last'] and b['last']:
   assert len(a['last'])==len(b['last'])==N
   if a['last']!=b['last']:
    aa=np.frombuffer(a['last'],dtype='<u4').reshape(HEIGHT,WIDTH)
    bb=np.frombuffer(b['last'],dtype='<u4').reshape(HEIGHT,WIDTH)
    y,x=np.nonzero(aa!=bb)
    xmin,xmax,ymin,ymax=map(int,[x.min(),x.max(),y.min(),y.max()]);xy=(xmin,xmax,ymin,ymax)
    allowed=((x>=16)&(x<24))|((x>=40)&(x<48))|((x>=112)&(x<120))|((x>=136)&(x<144))
    delta=len(x); xout=int((~allowed).sum())
    k['changed_frames']+=1;k['changed_pixels']+=delta;k['outside_x_pixels']+=xout
    for z in np.unique(y): rows[int(z)]+=1
    for z in np.unique(y[~allowed]):unexpected[int(z)]+=1
    colors = np.array([aa[y,x],bb[y,x]],dtype='u4')
    for s,cnt in zip(*np.unique(colors[0].astype('u8') | (colors[1].astype('u8')<<32),return_counts=True)):
     v=int(s); key=f'{v&0xffffffff:08x}>{v>>32:08x}'; colorpairs[key]+=int(cnt)
     if key not in examples:
      examples[key]=i
      watch.add(i)
    if xout and 'outside_x' not in examples:
     examples['outside_x']=i;watch.add(i)
   if start<=i<stop:
    movie.write(b['last'])
    wf.writeframesraw(pb)
   if i in watch:
    (run/f'img{i:06d}-ref.bgra').write_bytes(a['last'])
    (run/f'img{i:06d}-a.bgra').write_bytes(b['last'])
  else:
   k['nonmatching_video_availability']+=bool(a['last'])!=bool(b['last'])
  if movie and start<=i<stop: w.writerow((i,sb,*tape[2*i:2*i+2],r2.hex(),delta,xout,cout,*xy,len(pb)//4))
  elif xout or r1!=r2 or pa!=pb: w.writerow((i,sb,*tape[2*i:2*i+2],r2.hex(),delta,xout,cout,*xy,len(pb)//4))
  if 160<=i<288:
   stat=np.frombuffer(b['last'],dtype='<u4').reshape(228,160)[2*setup[1]+12:2*setup[1]+25,max(0,target-6):target+16]
   P=[int((stat==c).sum()) for c in (0xc0612f,0x379576)]
   with (run/'fixture.csv').open('a') as z: z.write(','.join(map(str,[i,*setup,*P,r2[68]>>7]))+'\n')
  live_phase[(r2[0x4b]&0x60)>>5]+=1
 if wf:wf.close(); movie.close()
out=dict(stat=dict(k),scans=dict(scans),ram_coverage_flags=dict(live_phase),sha256_A=hashlib.sha256(b['raw_rom']).hexdigest(),sha256_base=hashlib.sha256(a['raw_rom']).hexdigest(),diff_colors=colorpairs,diff_rows=rows,outside_x_rows=unexpected,witnesses=examples,pcm_sha=audio_hash.hexdigest(),fps=b['av'].fps,sample_rate=b['av'].rate,input_frames=length)
(run/'result.json').write_text(json.dumps(out,indent=2))
for c in (a,b):c['core'].retro_unload_game();c['core'].retro_deinit()
print(run.name,dict(k),flush=True)
