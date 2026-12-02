#!/usr/bin/env python3
"""Independent exact-RGB map-presence oracle for lossless Gopher output."""
import csv, gzip, json, sys
from pathlib import Path
import numpy as np

if len(sys.argv)!=4: raise SystemExit("usage: visual_map_oracle.py raw.rgb probe.csv.gz report.json")
raw,csvpath,report=map(Path,sys.argv[1:])
data=np.fromfile(raw,dtype=np.uint8); size=160*224*3
if len(data)%size: raise SystemExit("raw video is not whole lossless frames")
frames=data.reshape((-1,224,160,3))
with gzip.open(csvpath,"rt",newline="") as f: rows=list(csv.DictReader(f))
if len(rows)!=len(frames): raise SystemExit(f"capture alignment mismatch: frames={len(frames)} rows={len(rows)}")
# Complete RGB tuples for track ties, rail, switches, stations and scenery.
# No per-channel membership or lossy video decoding is used.
colors={(136,136,136),(81,93,255),(52,163,52),(236,51,51),(184,184,184),(227,227,227)}
cases=np.array([[(136,136,136),(81,93,255),(136,93,52),(52,51,227)]],dtype=np.uint8)
packed=(cases[...,0].astype(np.uint32)<<16)|(cases[...,1].astype(np.uint32)<<8)|cases[...,2]
keys=np.array([(r<<16)|(g<<8)|b for r,g,b in colors],dtype=np.uint32)
if not np.array_equal(np.isin(packed,keys),np.array([[True,True,False,False]])):
    raise SystemExit("RGB tuple negative control failed")
active=[]; fail=[]; bank_rows={}; previous_scene=None
for idx,row in enumerate(rows):
    if int(row['screen'])!=1:
        previous_scene=None
        continue
    bank=int(row['bank']); level=int(row['level']); im=frames[idx]
    a=im[44:200,:,:]
    rgb=(a[...,0].astype(np.uint32)<<16)|(a[...,1].astype(np.uint32)<<8)|a[...,2]
    count=int(np.count_nonzero(np.isin(rgb,keys)))
    item={"capture_frame":idx,"bank":bank,"level":level,"rail_pixels":count}
    active.append(item);bank_rows[str(bank)]=bank_rows.get(str(bank),0)+1
    # The first sampled frame after title/start/bank/level change is the kernel
    # transition frame and can contain only its first scanlines. Begin the
    # scene-map check on the next stable frame; do not mask steady-state frames.
    scene=(bank,level)
    stable=(previous_scene==scene)
    previous_scene=scene
    if stable and count<2000: fail.append(item)
result={"raw_frames":len(frames),"active_frames_classified":len(active),"active_bank_counts":bank_rows,"minimum_rail_pixels":min((x['rail_pixels'] for x in active),default=0),"active_map_failures":len(fail),"rgb_tuple_negative_controls":"PASS","failures_first_20":fail[:20],"pass":bool(active) and not fail}
report.parent.mkdir(parents=True,exist_ok=True);report.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
if not result['pass']: raise SystemExit(2)
