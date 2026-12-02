#!/usr/bin/env python3
"""Independent exact-RGB scan of lossless 160x224 emulator frame captures."""
import json, sys
from pathlib import Path
import numpy as np

if len(sys.argv) != 4:
    raise SystemExit("usage: hud_rgb_oracle.py ROMIV|ROMV raw.rgb positive|negative")
variant, path, expected = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
if expected not in ("positive", "negative"): raise SystemExit("expected positive or negative")
# The fixed NTSC palette value of ROM IV/V's engine color (TIA $1e) from the
# pinned Gopher2600 renderer. RGB tuple membership is exact, with no channelwise
# approximation. The lower HUD boundary begins at output row 184; scan from that exact boundary.
sprite_rgb={(255,255,41)}
# Scan both HUD bands, including the lower boundary rows 184-223. Yellow is the active locomotive's unique sprite color;
# blue/red HUD accents are intentionally excluded because they share colors
# with other TIA objects in the map.
# Explicit regression cases: these are accepted by the former channelwise test.
colors={(136,136,136),(81,93,255),(52,163,52),(236,51,51),(184,184,184),(227,227,227)}
cases=np.array([[(136,136,136),(81,93,255),(136,93,52),(52,51,227)]],dtype=np.uint8)
packed=(cases[...,0].astype(np.uint32)<<16)|(cases[...,1].astype(np.uint32)<<8)|cases[...,2]
keys=np.array([(r<<16)|(g<<8)|b for r,g,b in colors],dtype=np.uint32)
if not np.array_equal(np.isin(packed,keys),np.array([[True,True,False,False]])):
    raise SystemExit("exact RGB tuple negative controls failed")
data=np.fromfile(path,dtype=np.uint8)
frame_bytes=160*224*3
if len(data)==0 or len(data)%frame_bytes: raise SystemExit(f"bad raw RGB length: {len(data)}")
frames=data.reshape((-1,224,160,3))
trip=(frames[...,0].astype(np.uint32)<<16)|(frames[...,1].astype(np.uint32)<<8)|frames[...,2]
engine=(255<<16)|(255<<8)|41
# Ignore startup frames only for measured per-active-frame rate? The report
# still includes whole capture and reports exact count of affected frames.
hud=np.concatenate((trip[:,:36,:],trip[:,184:224,:]),axis=1)
pixel_count=int(np.count_nonzero(hud==engine))
frame_count=int(np.count_nonzero(np.any(hud==engine,axis=(1,2))))
result={"variant":variant,"raw_frames":len(frames),"raw_bytes":len(data),"hud_regions_y":[[0,35],[184,223]],"tested_sprite_rgb":[[255,255,41]],"frames_with_sprite_rgb_in_hud":frame_count,"sprite_rgb_hud_pixels":pixel_count,"exact_rgb_negative_controls":"PASS","pass": frame_count==0 if expected=="positive" else frame_count>0}
out=path.with_suffix(path.suffix+".hud-oracle.json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
if not result["pass"]: raise SystemExit(2)
