import csv,itertools,collections,json,sys,gzip,hashlib
from pathlib import Path
import numpy as np
from PIL import Image
from audit import audit, expected
R=Path(sys.argv[1]);out={};effects={};err=[]
for v in ['F2','AP2','AP3']:
 for p in ['pv-nine','strategic']:
  d=R/'fresh'/('PV-'+v)/p; r=[{k:int(y) for k,y in x.items()} for x in csv.DictReader(open(d/'pv-audio.csv'))]; non=[];cr=[];cnt=collections.Counter();errors=[];motor=0
  for frame,g in itertools.groupby(r,lambda x:x['frame']):
   g=list(g); m={x['addr']:x for x in g};
   if len(m)!=len(g):errors.append([frame,'duplicate'])
   if 25 in m:
    x=m[25];w=0 if x['state']!=1 or (v!='F2' and x['anim']>0) else (3 if x['phase']%4==0 else 1); motor+=1
    if x['value']!=w or (w and (m.get(21,{}).get('value'),m.get(23,{}).get('value'))!=(8,17)):errors.append([frame,'motor',x,w])
   if 26 not in m:continue
   x=m[26];s,t=x['sfx'],x['timer'];vol=x['value']
   if not vol:continue
   a=(m.get(22,{}).get('value'),m.get(24,{}).get('value'),vol);cnt[s]+=1
   exp=(8,31^t,t//2+1) if s==4 and v=='AP3' else ((0,4,4,4,8,6)[s],((0,4,0,11,0,7)[s]+t)&31,t//4+2)
   if a!=exp:errors.append([frame,'effect',s,t,a,exp])
   if s==4:cr.append(t)
   else:non.append((s,t,*a))
  if cr!=list(range(27,-1,-1))*(len(cr)//28):errors.append(['crash envelope incomplete'])
  effects[v,p]=non
  state=list(csv.DictReader(open(d/'pv-state.csv')));badguard=sum(int(x['guard'])!=165 for x in state);bankbad=sum(int(x['mapped_bank'])!=int(x['bank']) for x in state)
  j=json.load(open(d/(p+'.json')));out[v+'-'+p]={'register_writes':len(r),'motor_frames_checked':motor,'positive_effect_frames':dict(cnt),'complete_crash_envelopes':len(cr)//28,'audio_errors':len(errors),'witness':errors[:10],'guard_samples':len(state),'guard_errors':badguard,'mapped_bank_mismatch_postupdate':bankbad,'min_sp':j['min_sp'],'min_blank_timer':j['min_blank_timer'],'min_overscan_timer':j['min_overscan_timer'],'pixel_checks':j['pixel_checks'],'pixel_errors':j['pixel_errors'],'hud_checks':j['hud_checks'],'hud_errors':j['hud_errors'],'explosion_pixels':j.get('explosion_pixels',0),'explosion_errors':j.get('explosion_errors',0),'raw_result_pixel_checks':j.get('pv_result_pixel_checks',0),'raw_result_pixel_errors':j.get('pv_result_pixel_errors',0)}
for p in ['pv-nine','strategic']:
 out[p+'-noncrash-parity']={v:effects[v,p]==effects['F2',p] for v in ['AP2','AP3']}
# Reanalyse previously executed negative ROM traces with independent logic oracle.
for s in ['lives','score']:
 d=R/'archive/evidence/controls/AP3'/('negative-'+s);a=audit(d/'directed.csv.gz');out['archived-negative-'+s]={'sha256':hashlib.sha256((d/'rom.bin').read_bytes()).hexdigest(),'errors':a['errors'],'witness':a['witness'][:4]}
# Actual historical negative-run rows, not fresh execution.
for v in ['romiii','romiv','romv-parity','romvi-parity']:
 p=R/'historical/III/deliver'/(v+'_frames.csv.gz');r=[{k:int(y) for k,y in x.items()} for x in csv.DictReader(gzip.open(p,'rt'))];out['historical-'+v]={'rows':len(r),'map_missing_frames':sum(x['missing_map']>0 for x in r),'hud_engine_pixels':sum(x['hud_engine'] for x in r),'hud_wagon_pixels':sum(x['hud_wagon'] for x in r),'clip_frames':sum(x['clip']>0 for x in r)}
# Confirm actual IV image contains yellow engine pixels in HUD, and VI comparison does not.
for v in ['romiv_hud_245.png','romvi-parity_three_wagons_201.png']:
 a=np.array(Image.open(R/'historical/III/deliver'/v).convert('RGB').resize((160,224),Image.Resampling.NEAREST));m=(a==[255,255,41]).all(axis=2);out[v]={'engine_color_hud_pixels':int(m[:36].sum()+m[184:].sum())}
# Compare actual static map tables, sprites and colors across all three exact ROMs.
def bdata(v,bank,label,n):
 d=R/'fresh'/('PV-'+v);sy={x.split()[0]:int(x.split()[1],16) for x in (d/f'bank{bank}.sym').read_text().splitlines() if len(x.split())>1 and x.split()[1].lower().isalnum() and all(c in '0123456789abcdef' for c in x.split()[1].lower())};rom=(d/'rom.bin').read_bytes();o=bank*4096+(sy[label]&4095);return rom[o:o+n]
labels={**{f'Rail{i}':48 for i in range(6)},'Next':192,'Alt':192,'Shape0':102,'Shape0V':102,'Shape1':102,'ShapeM':98,'RailColor':48,'RailColorArmed':48,'RailColorClosed':48,'RailColorClosedArmed':48,'RailColorWarning':48,'RailColorWarningArmed':48}
# Next/Alt overlap other tables if sized too broadly: actual 192 nodes match grid size.
out['gameplay_tables']={v:{str(b):{k:sum(a!=z for a,z in zip(bdata('F2',b,k,n),bdata(v,b,k,n))) for k,n in labels.items()} for b in [0,1]} for v in ['AP2','AP3']}
# A crossbar cells: PF1 bits 3 and 2, cols 8/9.
out['AP3-map2-crossbar']={'row13_cols8_9':[int(bool(bdata('AP3',1,'Rail1',48)[13]&(1<<i))) for i in [3,2]]}
(R/'closure-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
