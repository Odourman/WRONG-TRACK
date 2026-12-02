#!/usr/bin/env python3
"""Lossless frame audit and representative screenshots for ROM VI Gopher capture."""
import json, sys, hashlib
from pathlib import Path
import numpy as np
from PIL import Image
raw=Path(sys.argv[1]); out=Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=True)
size=160*224*3; data=np.fromfile(raw,dtype=np.uint8)
if not len(data) or len(data)%size: raise SystemExit('capture is not a non-empty whole number of RGB frames')
frames=data.reshape(-1,224,160,3)
summary=[]; previous=None
for i,f in enumerate(frames):
 h=hashlib.sha256(f.tobytes()).hexdigest()
 nonblack=int(np.count_nonzero(np.any(f!=0,axis=2)))
 changed=None if previous is None else int(np.count_nonzero(np.any(f!=previous,axis=2)))
 summary.append({'frame':i,'sha256':h,'nonblack_pixels':nonblack,'changed_pixels_vs_previous':changed})
 previous=f
for sec in [0,5,10,20,30,60,90,120,180,240,300]:
 n=min(int(sec*60),len(frames)-1)
 Image.fromarray(frames[n]).resize((800,1120),Image.Resampling.NEAREST).save(out/f'frame-{sec:03d}s.png')
report={'frames':len(frames),'seconds_at_60fps':len(frames)/60,'geometry':'160x224 RGB24','frame_hashes':summary,'zero_change_frames':sum(1 for x in summary if x['changed_pixels_vs_previous']==0),'raw_sha256':hashlib.sha256(data).hexdigest()}
(out/'frame_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='frame_hashes'},indent=2))
