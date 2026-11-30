#!/usr/bin/env python3
"""Run the final ROM in Stella and inject controlled RIOT states for each collision slot.
This is a directed collision-handler test, not evidence of a naturally steered hit in gameplay.
"""
import ctypes as C, hashlib, json, os
from pathlib import Path
CORE=os.environ.get('STELLA_LIBRETRO','stella_libretro.so')
ROM=Path(__file__).parents[1]/'production/evidence/WRONG_TRACK_NTSC.bin'
core=C.CDLL(CORE)
ENV=C.CFUNCTYPE(C.c_bool,C.c_uint,C.c_void_p)
VIDEO=C.CFUNCTYPE(None,C.c_void_p,C.c_uint,C.c_uint,C.c_size_t)
AUDIO=C.CFUNCTYPE(None,C.c_int16,C.c_int16)
ABATCH=C.CFUNCTYPE(C.c_size_t,C.POINTER(C.c_int16),C.c_size_t)
POLL=C.CFUNCTYPE(None)
STATE=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)
@ENV
def env(cmd,data):
    if cmd==10: C.cast(data,C.POINTER(C.c_int)).contents.value=1; return True
    if cmd==3: C.cast(data,C.POINTER(C.c_bool)).contents.value=True; return True
    return cmd==11
@VIDEO
def video(data,w,h,pitch): pass
@AUDIO
def audio(l,r): pass
@ABATCH
def audiobatch(p,n): return n
@POLL
def poll(): pass
@STATE
def state(port,device,index,i): return 0
for name,args,rest in [('retro_set_environment',[ENV],None),('retro_set_video_refresh',[VIDEO],None),('retro_set_audio_sample',[AUDIO],None),('retro_set_audio_sample_batch',[ABATCH],None),('retro_set_input_poll',[POLL],None),('retro_set_input_state',[STATE],None),('retro_init',[],None),('retro_load_game',[C.c_void_p],C.c_bool),('retro_run',[],None),('retro_get_memory_data',[C.c_uint],C.c_void_p),('retro_get_memory_size',[C.c_uint],C.c_size_t),('retro_deinit',[],None)]:
    f=getattr(core,name);f.argtypes=args;f.restype=rest
class GameInfo(C.Structure): _fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]
data=ROM.read_bytes();buffer=C.create_string_buffer(data);info=GameInfo(str(ROM).encode(),C.cast(buffer,C.c_void_p),len(data),b'F6')
core.retro_set_environment(env);core.retro_set_video_refresh(video);core.retro_set_audio_sample(audio);core.retro_set_audio_sample_batch(audiobatch);core.retro_set_input_poll(poll);core.retro_set_input_state(state);core.retro_init()
if not core.retro_load_game(C.byref(info)): raise SystemExit('Stella ROM load failed')
core.retro_run()
ptr=core.retro_get_memory_data(2);size=core.retro_get_memory_size(2)
if not ptr or size<128: raise SystemExit('RIOT system RAM not exposed')
ram=(C.c_ubyte*size).from_address(ptr)
def setram(addr,val):ram[addr&127]=val
def getram(addr):return int(ram[addr&127])
results=[]
for target in range(4):
    for addr,val in [(0xAE,1),(0xAF,0),(0xB0,5),(0xDF,3),(0xDD,3),(0xDC,0),(0xDB,0x24),(0xE2,0),(0xE3,80),(0xB5,80),(0xE4,0),(0xE1,0)]:setram(addr,val)
    for i in range(7):setram(0xD4+i,0x23+i)
    setram(0xD4+target*2,0x8A)
    core.retro_run()
    row={'target_index':target,'expected_crash_kind':target+1,'actual_crash_kind':getram(0xE4),'lives_after':getram(0xDF),'cargo_after':getram(0xDD),'flash_after':getram(0xE2),'rom_sha256':hashlib.sha256(data).hexdigest()}
    row['pass']=row['actual_crash_kind']==row['expected_crash_kind'] and row['lives_after']==2 and row['cargo_after']==0 and row['flash_after']==24
    results.append(row)
core.retro_deinit()
out={'rom_bytes':len(data),'rom_sha256':hashlib.sha256(data).hexdigest(),'method':'Actual Stella 8 libretro frame execution after controlled RIOT RAM injection; target hist[0], hist[2], hist[4], hist[6] in turn with closed crossing.','results':results,'pass':all(r['pass'] for r in results)}
print(json.dumps(out,indent=2));Path(__file__).with_name('collision_injection_results.json').write_text(json.dumps(out,indent=2)+'\n')
if not out['pass']:raise SystemExit(1)
