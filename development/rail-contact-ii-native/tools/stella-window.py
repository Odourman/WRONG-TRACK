"""Actual Stella libretro step and ownership measurements, synthetic fixtures."""
import ctypes as C
import hashlib,json,pathlib,sys,wave
root=pathlib.Path(sys.argv[1])
rom=pathlib.Path(sys.argv[2])
route=pathlib.Path(sys.argv[3])
count=int(sys.argv[4])
out=pathlib.Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
core=C.CDLL(str(root.resolve()))
env_t=C.CFUNCTYPE(C.c_bool,C.c_uint,C.c_void_p)
vid_t=C.CFUNCTYPE(None,C.c_void_p,C.c_uint,C.c_uint,C.c_size_t)
sample_t=C.CFUNCTYPE(None,C.c_int16,C.c_int16)
batch_t=C.CFUNCTYPE(C.c_size_t,C.c_void_p,C.c_size_t)
poll_t=C.CFUNCTYPE(None)
input_t=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)
class Var(C.Structure):
 _fields_=[('key',C.c_char_p),('value',C.c_char_p)]
class Game(C.Structure):
 _fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]
class Geom(C.Structure):
 _fields_=[('w',C.c_uint),('h',C.c_uint),('maxw',C.c_uint),('maxh',C.c_uint),('aspect',C.c_float)]
class Av(C.Structure):
 _fields_=[('geom',Geom),('fps',C.c_double),('rate',C.c_double)]
options={b'stella_console':b'ntsc',b'stella_phosphor':b'off',b'stella_stereo':b'on',
         b'stella_filter':b'disabled',b'stella_palette':b'standard'}
keys={}; frame=0; vid=None; last=None; frames=0; pcm_samples=0; audio_counts=[]; error=None; geometry=[]
@env_t
def env(cmd,data):
 if cmd==10:return C.cast(data,C.POINTER(C.c_int))[0]==1
 if cmd==15:
  v=C.cast(data,C.POINTER(Var)).contents
  if v.key in options:v.value=options[v.key];return True
 if cmd==17:
  C.cast(data,C.POINTER(C.c_bool))[0]=False
  return True
 return cmd in (8,11,16,32,35,37)
@vid_t
def video(data,w,h,pitch):
 global vid,last,frames,error
 if data:
  buf=C.string_at(data,pitch*h)
  last=b''.join(buf[y*pitch:y*pitch+w*4] for y in range(h))
  geometry[:] = [w,h]
@sample_t
def sample(l,r):
 global pcm_samples
 import struct
 pcm.writeframesraw(struct.pack('<hh',l,r));pcm_samples+=1
@batch_t
def batch(data,n):
 global pcm_samples
 pcm.writeframesraw(C.string_at(data,n*4));pcm_samples+=n
 return n
@poll_t
def poll():pass
@input_t
def controllers(port,device,index,key):
 return keys.get((port,key),0) if device==1 else 0
for fn,fn_type,callback in [('environment',env_t,env),('video_refresh',vid_t,video),
    ('audio_sample',sample_t,sample),('audio_sample_batch',batch_t,batch),('input_poll',poll_t,poll),
    ('input_state',input_t,controllers)]:
 f=getattr(core,'retro_set_'+fn)
 f.argtypes=[fn_type];f(callback)
core.retro_init()
core.retro_set_controller_port_device(0,1)
core.retro_set_controller_port_device(1,1)
raw_rom=rom.read_bytes(); buf=C.create_string_buffer(raw_rom)
core.retro_load_game.argtypes=[C.POINTER(Game)];core.retro_load_game.restype=C.c_bool
assert core.retro_load_game(C.byref(Game(str(rom.resolve()).encode(),C.addressof(buf),len(raw_rom),None)))
av=Av()
core.retro_get_system_av_info(C.byref(av))
assert av.fps>50 and av.rate>8000
print('AV',av.fps,av.rate,av.geom.w,av.geom.h,flush=True)
# Passive native capture, recorded controller inputs only.
import os
tape=route.read_bytes()
assert len(tape)>=2*count
class Silent:
 def writeframesraw(self,x): pass
silent=Silent(); pcm=silent
ranges=[]
for raw_window in os.environ.get("WT_WINDOWS","").split(","):
 if not raw_window: continue
 i,j=map(int,raw_window.split(":"))
 assert 5<=i<j<=count
 raw=(out/f"{i}-{j}.bgra").open("wb")
 audio=wave.open(str(out/f"{i}-{j}.wav"),"wb")
 audio.setparams((2,2,round(av.rate),0,"NONE","not compressed"))
 ranges.append((i,j,raw,audio))
core.retro_get_memory_data.restype=C.c_void_p
core.retro_health_scanlines.restype=C.c_uint
ram=core.retro_get_memory_data(2)
with (out/"ram.tsv").open("w") as log:
 for n in range(count):
  keys={(port,key):1 for port,buttons in enumerate(tape[2*n:2*n+2]) for bit,key in enumerate((0,10,3,2,4,5,6,7)) if buttons>>bit&1}
  active=next((r for r in ranges if r[0]<=n<r[1]),None)
  pcm=active[3] if active else silent
  core.retro_run()
  b=C.string_at(ram,128); sc=core.retro_health_scanlines()
  log.write(f"{n}\t{sc}\t{b.hex()}\n")
  if active:
   assert geometry==[160,228] and len(last)==160*228*4
   active[2].write(last)
for _,_,r,a in ranges:r.close();a.close()
core.retro_unload_game();core.retro_deinit()
(out/"result.json").write_text(json.dumps({"sha256":hashlib.sha256(raw_rom).hexdigest(),"frames":count,"media_fps":av.fps,"audio_rate":av.rate},sort_keys=True)+"\n")
