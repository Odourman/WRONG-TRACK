#!/usr/bin/env python3
"""Stella 8 libretro gameplay runner; records state + actual frame-latched controls."""
import ctypes as C, sys, json, gzip, csv, random, subprocess, wave, struct, hashlib, os
from pathlib import Path
from PIL import Image
CORE=os.environ.get('STELLA_LIBRETRO','stella_libretro.so')
if len(sys.argv)<5: raise SystemExit('usage: agent_runner.py ROM frames OUT PROFILE [seed] [video.mp4] [sampleframes comma-list]')
rom=Path(sys.argv[1]); total=int(sys.argv[2]); out=Path(sys.argv[3]); profile=sys.argv[4]; seed=int(sys.argv[5]) if len(sys.argv)>5 else 20261130
video_path=Path(sys.argv[6]) if len(sys.argv)>6 and sys.argv[6] else None
samples=set(map(int,sys.argv[7].split(','))) if len(sys.argv)>7 else set()
out.mkdir(parents=True,exist_ok=True); core=C.CDLL(CORE)
ENV=C.CFUNCTYPE(C.c_bool,C.c_uint,C.c_void_p); VIDEO=C.CFUNCTYPE(None,C.c_void_p,C.c_uint,C.c_uint,C.c_size_t)
AUDIO=C.CFUNCTYPE(None,C.c_int16,C.c_int16); ABATCH=C.CFUNCTYPE(C.c_size_t,C.POINTER(C.c_int16),C.c_size_t); IPOLL=C.CFUNCTYPE(None); ISTATE=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)
@ENV
def env(cmd,data):
    if cmd==10: C.cast(data,C.POINTER(C.c_int)).contents.value=1; return True
    if cmd==3: C.cast(data,C.POINTER(C.c_bool)).contents.value=True; return True
    if cmd==11: return True
    return False
held=set(); recording=False; audio_counts=[0,0]; audio_file=open(out/(profile+'.s16le'),'wb'); video_count=[0]; frame_dims=[None]; video_raw=None
if video_path: video_raw=open(out/(profile+'.rgb24'),'wb')
@VIDEO
def video(p,w,h,pitch):
    if not recording or not p:return
    raw=C.string_at(p,pitch*h); frame_dims[0]=(w,h,pitch)
    im=Image.frombytes('RGBA',(w,h),raw,'raw',('BGRA',pitch,1)).convert('RGB')
    video_count[0]+=1
    if video_path: video_raw.write(im.tobytes())
    if video_count[0]-1 in samples: im.save(out/f'frame_{video_count[0]-1:06}.png')
@AUDIO
def aud(l,r):
    if recording: audio_counts[0]+=1;audio_counts[1]+=int(bool(l or r));audio_file.write(struct.pack('<hh',l,r))
@ABATCH
def audbatch(p,n):
    if recording and n:
        raw=C.string_at(p,4*n);audio_file.write(raw);vals=C.cast(p,C.POINTER(C.c_int16*(2*n))).contents
        audio_counts[0]+=n;audio_counts[1]+=sum(1 for j in range(n) if vals[2*j] or vals[2*j+1])
    return n
@IPOLL
def poll():pass
@ISTATE
def state(port,device,index,i):return int(i in held) if port==0 and device==1 and index==0 else 0
for name,args,rest in [('retro_set_environment',[ENV],None),('retro_set_video_refresh',[VIDEO],None),('retro_set_audio_sample',[AUDIO],None),('retro_set_audio_sample_batch',[ABATCH],None),('retro_set_input_poll',[IPOLL],None),('retro_set_input_state',[ISTATE],None),('retro_init',[],None),('retro_load_game',[C.c_void_p],C.c_bool),('retro_run',[],None),('retro_get_memory_data',[C.c_uint],C.c_void_p),('retro_get_memory_size',[C.c_uint],C.c_size_t),('retro_deinit',[],None)]:
 f=getattr(core,name);f.argtypes=args;f.restype=rest
class Info(C.Structure):_fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]
data=rom.read_bytes();buf=C.create_string_buffer(data);info=Info(str(rom).encode(),C.cast(buf,C.c_void_p),len(data),b'F6')
# Optional video runs are encoded from actual Stella frames and the same TIA audio callback.
if video_path: video_path.parent.mkdir(parents=True,exist_ok=True)
core.retro_set_environment(env);core.retro_set_video_refresh(video);core.retro_set_audio_sample(aud);core.retro_set_audio_sample_batch(audbatch);core.retro_set_input_poll(poll);core.retro_set_input_state(state);core.retro_init()
if not core.retro_load_game(C.byref(info)):raise SystemExit('Stella libretro load failed')
# Run Stella's reset vectors once, before sampling initialized RAM or recording.
core.retro_run()
recording=True
ptr=core.retro_get_memory_data(2);size=core.retro_get_memory_size(2)
if not ptr or size<128:raise SystemExit('Stella core did not expose system RAM')
ram=(C.c_ubyte*size).from_address(ptr); graph=json.loads((Path(__file__).parent/'graphs.json').read_text());rng=random.Random(seed)
def m(a):return ram[a&127]
def bcd(v):return 10*(v>>4)+(v&15)
def score():return 100*bcd(m(0xb2))+bcd(m(0xde))
def high():return 100*bcd(m(0xb4))+bcd(m(0xb3))
S={'frames':total,'active_frames':0,'levels':{},'banks':{},'level_transitions':0,'deliveries':0,'safe_deliveries':0,'risk_deliveries':0,'three_wagon_deliveries':0,'crashes':0,'lives_lost':0,'gameovers':0,'starts':0,'max_cargo':0,'max_score':0,'high_score':0,'audio_samples':0,'audio_nonzero_samples':0,'player_inputs':{'UP':0,'DOWN':0,'FIRE':0,'NONE':0},'raster_lines_reported_by_core':228,'seed':seed,'agent':profile,'rom_sha256':hashlib.sha256(data).hexdigest()}
prevscreen=m(0xae);prevlevel=m(0xb0);prevdel=m(0xb1);prevscore=score();prevlives=m(0xdf);prevcargo=m(0xdd);prevphase=m(0xdc);prevdest=m(0xdb);screen_age=0;laps=0;risk=False;first=True;third=True;late=False;events=[]
f=gzip.open(out/(profile+'.csv.gz'),'wt',newline='');writer=csv.writer(f);writer.writerow(['frame','screen','bank','level','phase','dest','cargo','score','high','lives','clock','delivered','input','head_dir','head_wide','crash_kind','sfx','emulator_video_frame'])
for fr in range(total):
 screen=m(0xae);bank=m(0xaf);level=m(0xb0);delivered=m(0xb1);phase=m(0xdc);dest=m(0xdb);cargo=m(0xdd);clock=m(0xe3);lives=m(0xdf);sc=score();hi=high()
 if screen==prevscreen:screen_age+=1
 else:
  screen_age=0
  if screen==1:S['starts']+=1
  elif screen==2:S['gameovers']+=1
 if screen==1:
  S['active_frames']+=1;S['levels'][str(level)]=S['levels'].get(str(level),0)+1;S['banks'][str(bank)]=S['banks'].get(str(bank),0)+1;S['max_cargo']=max(S['max_cargo'],cargo);S['max_score']=max(S['max_score'],sc);S['high_score']=max(S['high_score'],hi)
  if level!=prevlevel:S['level_transitions']+=1
  if prevphase==7 and prevcargo>0 and prevdest in (0x5d,0x8e):
   S['deliveries']+=1
   if prevdest==0x5d:S['safe_deliveries']+=1
   elif prevdest==0x8e:S['risk_deliveries']+=1
   if prevcargo==3:S['three_wagon_deliveries']+=1
  if m(0xdf)<prevlives:S['lives_lost']+=prevlives-m(0xdf);S['crashes']+=prevlives-m(0xdf)
  g=graph[bank&1];down=False
  if dest==0x20+g['A'] and phase==0:
   laps+=1
   if profile=='novice':risk=laps%4==0;first=laps%3!=0;third=laps%2==0;late=laps%9==0
   elif profile=='cautious':risk=False;first=True;third=True;late=False
   elif profile=='aggressive':risk=True;first=True;third=True;late=laps%4==0
   elif profile=='expert':risk=lives>=2 and laps%3!=0;first=True;third=True;late=False
   elif profile=='strategic':risk=lives>=2 and laps%4==0;first=True;third=True;late=(lives==1 and laps%5==0)
   elif profile=='cargo_gate':risk=level>=5;first=True;third=True;late=(level>=5 and laps%3==0)
   elif profile.startswith('gate'):
    mode=int(profile[4:]);risk=level>=5;first=True;third=True;late=False
    if level>=5:
     if mode&1:first=laps%2==0
     if mode&2:third=laps%2==0
     if mode&4:late=laps%2==0
   elif profile=='random':risk=bool(rng.getrandbits(1));first=bool(rng.getrandbits(1));third=bool(rng.getrandbits(1));late=rng.randrange(16)==0
   elif profile=='adversarial':risk=laps%2==0;first=laps%3!=0;third=laps%4==0;late=not first
   elif profile.startswith('combo'):
    bits=int(profile[5:]);risk=bool(bits&1);first=bool(bits&2);third=bool(bits&4);late=False
   else:raise ValueError(f'unknown profile: {profile}')
   events.append({'frame':fr,'level':level,'cargo':cargo,'clock':clock,'lives':lives,'risk':risk,'first':first,'third':third,'late':late})
  down=(dest==0x20+g['A'] and first) or (dest==0x20+g['B'] and third) or (risk and dest==0x50+g['C'])
  if late and m(0xd4)==0x20+g['A'] and dest==0x21+g['A'] and phase>=1:down=True
  held.clear();held.add(5 if down else 4);inputname='DOWN' if down else 'UP'
 else:
  held.clear()
  if screen_age==(2 if profile=='adversarial' else 100):held.add(0);inputname='FIRE'
  else:inputname='NONE'
 S['player_inputs'][inputname]+=1
 # Frame-latched trace contains the actual joystick state; per-frame compressed raw CSV.
 writer.writerow([fr,screen,bank,level,phase,dest,cargo,sc,hi,lives,clock,delivered,inputname,m(0xbd),m(0xc3),m(0xe4),m(0xb7),video_count[0]])
 prevscreen=screen;prevlevel=level;prevdel=delivered;prevscore=sc;prevlives=lives;prevcargo=cargo;prevphase=phase;prevdest=dest
 core.retro_run()
# end of actual frame run
S['audio_samples']=audio_counts[0];S['audio_nonzero_samples']=audio_counts[1];S['video_frames']=video_count[0]
f.close();audio_file.close()
if video_raw: video_raw.close()
# Store raw stereo sound as WAV first; the same PCM is muxed into the H.264 capture.
raw=(out/(profile+'.s16le')).read_bytes()
with wave.open(str(out/(profile+'.wav')),'wb') as wf:wf.setnchannels(2);wf.setsampwidth(2);wf.setframerate(31440);wf.writeframes(raw)
if video_path:
 rc=subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-threads','2','-f','rawvideo','-pix_fmt','rgb24','-s','160x228','-r','60','-i',str(out/(profile+'.rgb24')),'-i',str(out/(profile+'.wav')),'-vf','scale=320:456:flags=neighbor','-c:v','libx264','-preset','ultrafast','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest',str(video_path)],capture_output=True,text=True);S['ffmpeg_exit_code']=rc.returncode;S['ffmpeg_stderr']=rc.stderr[-1000:]
 if rc.returncode==0 and os.environ.get('WT_KEEP_RAW')!='1':
  (out/(profile+'.rgb24')).unlink(missing_ok=True)
  (out/(profile+'.s16le')).unlink(missing_ok=True)
(out/(profile+'.json')).write_text(json.dumps({'run':S,'decision_events':events},indent=2)+'\n');print(json.dumps(S,sort_keys=True))
core.retro_deinit()
