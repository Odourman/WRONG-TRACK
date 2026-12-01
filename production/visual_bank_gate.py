#!/usr/bin/env python3
"""Independent framebuffer classifier. It judges PNG pixels, not RAM/bank assertions."""
import subprocess,sys,json,os
from pathlib import Path
from PIL import Image,ImageChops
import numpy as np
GOPHER=os.environ.get('GOPHER','gopher2600')
if len(sys.argv)<4:raise SystemExit('usage: visual_bank_gate.py OLD_ROM FIXED_ROM OUTDIR')
old,fixed=Path(sys.argv[1]),Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
def capture(rom,name,setup):
 commands=['STEP FRAME']*4+['STICK LEFT FIRE','STEP FRAME','STICK LEFT NOFIRE']+['STEP FRAME']*8+setup+['STEP FRAME']*6+['TV FRAME','SCREENSHOT '+str((out/(name+'.png')).resolve()),'QUIT']
 p=subprocess.run([GOPHER,'HEADLESS',str(rom.resolve())],input='\n'.join(commands)+'\n',text=True,capture_output=True,timeout=60)
 log=p.stdout+p.stderr
 if 'total: 262' not in log:raise RuntimeError(f'{name}: emulator did not report 262 scanlines: {log[-500:]}')
 return Image.open(out/(name+'.png')).convert('RGB')
# Negative control forces the two known bad active-state bank selections.
neg2=capture(old,'NEG_III_active_forced_bank2',['POKE 0xae 1','POKE 0xaf 2'])
neg3=capture(old,'NEG_III_active_forced_bank3',['POKE 0xae 1','POKE 0xaf 3'])
# Corrected candidate: active level 1/2 and deliberately invalid bank requests.
map0=capture(fixed,'GOLDEN_IV_active_level1',['POKE 0xae 1','POKE 0xb0 1','POKE 0xaf 0'])
map1=capture(fixed,'GOLDEN_IV_active_level2',['POKE 0xae 1','POKE 0xb0 2','POKE 0xaf 1'])
pos2=capture(fixed,'POS_IV_active_forced_bank2',['POKE 0xae 1','POKE 0xaf 2'])
pos3=capture(fixed,'POS_IV_active_forced_bank3',['POKE 0xae 1','POKE 0xaf 3'])
title=capture(fixed,'POS_IV_title',['POKE 0xae 0','POKE 0xaf 3'])
over=capture(fixed,'POS_IV_gameover',['POKE 0xae 2','POKE 0xaf 2'])
# Restrict to actual map area; known fixed rail palette colors are isolated from dynamic engine/HUD.
colors={(136,136,136),(81,93,255),(52,163,52),(236,51,51),(184,184,184),(227,227,227)}
def exact_rgb_mask(a, allowed):
    """Membership of complete RGB tuples, never independent channels."""
    rgb=np.asarray(a,dtype=np.uint8)
    packed=(rgb[...,0].astype(np.uint32)<<16)|(rgb[...,1].astype(np.uint32)<<8)|rgb[...,2].astype(np.uint32)
    keys=np.array([(r<<16)|(g<<8)|b for r,g,b in allowed],dtype=np.uint32)
    return np.isin(packed,keys)
# Regression controls for the previously flawed np.isin(...).all(axis=2) check.
_rgb_cases=np.array([[(136,136,136),(81,93,255),(136,93,52),(52,51,227)]],dtype=np.uint8)
_rgb_expected=np.array([[True,True,False,False]])
if not np.array_equal(exact_rgb_mask(_rgb_cases,colors),_rgb_expected):
    raise SystemExit('exact RGB tuple regression control failed')
def railmask(im):
 a=np.asarray(im.crop((90,95,900,590)))
 return exact_rgb_mask(a,colors)
def stats(im):
 m=railmask(im);a=np.asarray(im.crop((90,95,900,590)))
 return {'rail_pixels':int(m.sum()),'green_fill_pixels':int(((a[:,:,1]>70)&(a[:,:,1]>a[:,:,0]*1.35)&(a[:,:,1]>a[:,:,2]*1.1)).sum()),'shape':list(a.shape)}
def similarity(a,b):
 ma,mb=railmask(a),railmask(b);union=np.logical_or(ma,mb).sum()
 return float(np.logical_and(ma,mb).sum()/union) if union else 1.0
# Old ROM must reveal menu artwork as a rail-map mismatch; fixed bank2/3 requests must stay on bank0.
checks={'negative_bank2_is_not_map0':similarity(neg2,map0),'negative_bank3_is_not_map0':similarity(neg3,map0),'fixed_active_bank2_matches_map0':similarity(pos2,map0),'fixed_active_bank3_matches_map0':similarity(pos3,map0),'level1_vs_level2_difference':1-similarity(map0,map1),'title_vs_map0':similarity(title,map0),'gameover_vs_map0':similarity(over,map0)}
result={'scenes':{n:stats(i) for n,i in [('old_active_bank2',neg2),('old_active_bank3',neg3),('fixed_level1',map0),('fixed_level2',map1),('fixed_active_forced2',pos2),('fixed_active_forced3',pos3),('title',title),('gameover',over)]},'checks':checks}
result['pass']=checks['negative_bank2_is_not_map0']<0.8 and checks['negative_bank3_is_not_map0']<0.8 and checks['fixed_active_bank2_matches_map0']>0.995 and checks['fixed_active_bank3_matches_map0']>0.995 and checks['level1_vs_level2_difference']>0.05 and checks['title_vs_map0']<0.8 and checks['gameover_vs_map0']<0.8
(out/'VISUAL_BANK_GATE.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if not result['pass']:raise SystemExit(2)
