import csv, json, hashlib, collections, zipfile, io
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt,stft
R=Path(__file__).parent; base=R.parent; fs=31440
bands=[(40,150),(150,400),(400,1000),(1000,2500),(2500,6000),(6000,15720)]
def q(a):return [float(x) for x in np.percentile(a,[0,5,50,95,99,100])] if len(a) else []
def db(a,b):return 10*np.log10(np.maximum(b,1e-12)/np.maximum(a,1e-12))
def audit(read,policy):
 def get(v,n):return read(v+'/'+n)
 def text(v,n):return get(v,n).decode()
 out={}; keys=['frame','addr','value','anim','sfx','timer','state','phase']
 traces=[list(csv.DictReader(io.StringIO(text(v,'all-audio-writes.csv')))) for v in ['B5','B6']]
 a,b=traces; assert len(a)==len(b)
 match=all(tuple(x[k] for k in keys)==tuple(y[k] for k in keys) for x,y in zip(a,b));assert match
 hist=collections.Counter(); eventhist=collections.defaultdict(collections.Counter); crash=collections.defaultdict(dict)
 for x,y in zip(a,b):
  delta=(int(y['scanline'])-int(x['scanline']))*228+int(y['clock'])-int(x['clock']);hist[delta]+=1;eventhist[x['sfx']+'/'+x['addr']][delta]+=1
  if int(y['anim'])>0 and y['addr'] in ('25','26'):crash[y['frame']][y['addr']]=int(y['value'])
 out['writes']=len(a);out['register_event_equal']=match;out['colorclock_delta']=dict(hist);out['delta_by_sfx_addr']={k:dict(v) for k,v in eventhist.items()};out['crash_volume_frames']=len(crash);out['crash_motor_nonzero']=sum(x.get('25',0)!=0 for x in crash.values());out['crash_effect_nonzero']=sum(x.get('26',0)!=0 for x in crash.values())
 raw=[np.frombuffer(get(v,'audio.u8'),dtype=np.uint8) for v in ('B5','B6')];assert len(raw[0])==len(raw[1]);out['raw_samples']=len(raw[0]);out['pcm_different']=int(np.count_nonzero(raw[0]!=raw[1]));out['raw_sha256']=[hashlib.sha256(x).hexdigest() for x in raw]
 out['parity']={n:get('B5',n)==get('B6',n) for n in ('pv-state.csv','rgb-sha256.csv','tia_write_windows.json',policy+'.inputs.bin')}
 assert all(out['parity'].values())
 j=[json.loads(get(v,policy+'.json')) for v in ['B5','B6']];out['profile_summary']=j
 # Frame-aligned PCM, warmup offset derived independently from captured frame count.
 frames=list(csv.DictReader(io.StringIO(text('B5','rgb-sha256.csv'))));n=len(frames);trim=len(raw[0])-524*n;assert 0<=trim<=7000
 out['trim']=trim;out['frames']=n
 f=[sosfilt(butter(2,40,fs=fs,btype='highpass',output='sos'),x.astype(float)[trim:]) for x in raw]
 # power spectral density in 2048-sample Hann windows (~65 ms), 50% overlap.
 P=[]
 for x in f:
  freqs,_,z=stft(x,fs=fs,nperseg=2048,noverlap=1024,boundary=None,padded=False)
  P.append(abs(z)**2)
 out['energy_delta_db']=float(db(np.mean(f[0]**2),np.mean(f[1]**2)))
 out['spectral_bands']={}
 for lo,hi in bands:
  mask=(freqs>=lo)&(freqs<hi);u,v=[p[mask].sum(axis=0) for p in P]; threshold=max(u.max(),v.max())*1e-3;valid=(u>threshold)&(v>threshold);d=db(u[valid],v[valid]);out['spectral_bands'][f'{lo}-{hi}']={'global_db':float(db(u.mean(),v.mean())),'active_windows':int(valid.sum()),'signed_db_quantiles':q(d),'abs_db_quantiles':q(abs(d)), 'over_3db':int(np.sum(abs(d)>3))}
 for length in (524,3144,15720):
  m=len(f[0])//length; powers=[np.mean(x[:m*length].reshape(m,length)**2,axis=1) for x in f];u,v=powers;thr=max(u.max(),v.max())*1e-3;valid=(u>thr)&(v>thr);d=db(u[valid],v[valid]);out[f'envelope_{length}_samples']={'active_windows':int(valid.sum()),'abs_db_quantiles':q(abs(d)),'signed_db_quantiles':q(d),'over_3db':int(np.sum(abs(d)>3)), 'active_silent_mismatch':int(np.sum((u>thr)!=(v>thr)))}
 # Analyze energy per frame using audio event register state from prior frame.
 per=[np.mean(x.reshape(n,524)**2,axis=1) for x in f];states={int(x['frame']):x for x in a if x['addr']=='26'};groups=collections.defaultdict(list)
 for i,row in enumerate(frames):
  prior=states.get(int(row['frame'])-1)
  if prior:groups[('crash' if int(prior['anim']) else 'sfx'+prior['sfx'])].append(i)
 out['event_envelope']={}
 for k,idx in groups.items():
  u,v=[p[idx] for p in per];thr=max(u.max(),v.max())*1e-3;valid=(u>thr)&(v>thr);d=db(u[valid],v[valid]);out['event_envelope'][k]={'count':len(idx),'energy_db':float(db(u.mean(),v.mean())),'abs_frame_db_quantiles':q(abs(d)),'over_3db':int(np.sum(abs(d)>3))}
 return out
results={}
for policy in ['pv-nine','strategic','cautious','random']:
 with zipfile.ZipFile(base.parent/f'HEALTH-paired-{policy}.zip') as z:
  # Check all inner hashes before analysis.
  for line in z.read('SHA256SUMS.txt').decode().splitlines():
   h,n=line.split('  ',1);assert hashlib.sha256(z.read(n.removeprefix('./'))).hexdigest()==h,n
  results['health-'+policy]=audit(z.read,policy)
results['health-reset']=audit(lambda n:(base/'health/local-reset'/n).read_bytes(),'pv-nine')
for policy in ('stress','balance-expert'):
 if (R/policy/'B6'/f'{policy}.json').exists():results['fresh-'+policy]=audit(lambda n:(R/policy/n).read_bytes(),policy)
(R/'audio-analysis.json').write_text(json.dumps(results,indent=2))
for k,v in results.items():
 print(k,'frames',v['frames'],'writes',v['writes'],'timing',v['colorclock_delta'],'energy',round(v['energy_delta_db'],4),'crash',v['crash_volume_frames'],v['crash_motor_nonzero'],v['crash_effect_nonzero'])
 print('100ms envelope abs dB',v['envelope_3144_samples']['abs_db_quantiles'],'max band global',max(abs(x['global_db']) for x in v['spectral_bands'].values()),'max band 95pct',max((x['abs_db_quantiles'][3] for x in v['spectral_bands'].values() if x['abs_db_quantiles']),default=0))
 print('min INTIM',[j['min_overscan_timer'] for j in v['profile_summary']], 'levels',v['profile_summary'][1]['levels'])
