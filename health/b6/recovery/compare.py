import csv,json,sys,hashlib,collections,math
from pathlib import Path
root=Path(sys.argv[1]);policy=sys.argv[2];profile=sys.argv[3]
a,b=[root/v for v in ('B5','B6')]
def read(p):return json.loads(p.read_text())
def rows(p):return list(csv.DictReader(p.open()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report={'profile':profile};errors=[]
def require(x,name):
 if not x:errors.append(name)
def equal(name):
 x=sha(a/name);y=sha(b/name);report[name]={'B5':x,'B6':y,'equal':x==y};require(x==y,name)
for name in [policy+'.inputs.bin','pv-state.csv','rgb-sha256.csv','tia_write_windows.json']:equal(name)
j,k=[read(p/(policy+'.json')) for p in (a,b)]
for label,d in [('B5',j),('B6',k)]:
 require(d['min_sp']>=251,label+' SP')
 require(d['all_raster_histogram']=={'262':d['active_frames']+d['screen_frames']},label+' raster')
 require(d['guard_errors']==0,label+' guard')
 require(d['min_overscan_timer']>0,label+' timer')
 require(all(x==0 for key,x in d.items() if key.endswith('_errors')),label+' oracle errors')
 require(d['pv_result_pixel_errors']==0,label+' result pixel')
 require(d['tia_boundary_timing_pass'],label+' TIA deadline')
 report[label]=d
if profile.startswith('pv-nine'):require(len(k['levels'])==9,'nine levels')
report['timer_target_met']=k['min_overscan_timer']>=4
# Compare actual bus writes by ordinal; timing is not normalized away.
aa,bb=[rows(p/'all-audio-writes.csv') for p in (a,b)]
keys=['frame','addr','value','anim','sfx','timer','state','phase']
def key(r):return tuple(r[x] for x in keys)
require(len(aa)==len(bb),'audio write count')
require([key(r) for r in aa]==[key(r) for r in bb],'audio register/event order/value')
hist=collections.Counter(); byevent=collections.defaultdict(collections.Counter)
for x,y in zip(aa,bb):
 if key(x)!=key(y):continue
 delta=(int(y['scanline'])-int(x['scanline']))*228+int(y['clock'])-int(x['clock'])
 hist[delta]+=1; byevent[x['sfx']+'/'+x['addr']][delta]+=1
report['audio_writes']={'B5':len(aa),'B6':len(bb),'delta_color_clocks':dict(hist),'by_sfx_register':{k:dict(v) for k,v in byevent.items()}}
pcm=[(p/'audio.u8').read_bytes() for p in (a,b)]
require(len(pcm[0])==len(pcm[1]),'PCM length')
diff=collections.Counter(int(y)-int(x) for x,y in zip(*pcm));n=sum(diff.values())
report['PCM']={'samples':[len(x) for x in pcm],'sha256':[hashlib.sha256(x).hexdigest() for x in pcm],'equal':pcm[0]==pcm[1],'different_samples':n-diff.get(0,0),'peak_abs_difference':max(map(abs,diff),default=0),'rms_difference':math.sqrt(sum(x*x*c for x,c in diff.items())/max(n,1)),'difference_histogram':dict(diff)}
# Actual first-entry timer measurements. Keep raw CSV, report matched phase deltas.
t1,t2=[rows(p/'timer-phase.csv') for p in (a,b)]
def tkey(r):return (r['frame'],r['site'])
m={tkey(r):r for r in t1};t=collections.defaultdict(collections.Counter)
for r in t2:
 q=m.get(tkey(r))
 if q:t[r['site']][int(r['intim'])-int(q['intim'])]+=1
report['timer_deltas']=dict((k,dict(v)) for k,v in t.items())
report['errors']=errors
(root/'comparison.json').write_text(json.dumps(report,indent=2,sort_keys=True))
print(json.dumps({'profile':profile,'errors':errors,'B5min':j['min_overscan_timer'],'B6min':k['min_overscan_timer'],'PCM':report['PCM'],'audio_delta':report['audio_writes']['delta_color_clocks']},indent=2))
if errors:sys.exit(2)
