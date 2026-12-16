#!/usr/bin/env python3
"""Read the extracted AG1 diagnosis ZIP. Standard library only, no emulator changes."""
import argparse, collections, struct, pathlib, bisect
p=argparse.ArgumentParser()
p.add_argument("archive_directory", type=pathlib.Path)
args=p.parse_args()
counts=collections.defaultdict(collections.Counter)
errors=[]
for d in sorted((args.archive_directory/"runs").glob("*/*")):
    if not (d/"header.bin").exists():
        continue
    name=d.name
    if name.startswith("physical-") and name.endswith(("-original","-count12","-side0","-side1")) and "-ledger-" not in name:
        group="original" if name.endswith("-original") else "modified"
    elif name.startswith("route6-count"):
        group="count_matrix"
    elif "-diag-acc" in name:
        group="accumulator"
    elif "-diag-guard" in name:
        group="guard_ablation"
    else:
        continue
    h=struct.unpack("<15Q",(d/"header.bin").read_bytes()[:120])
    r=list(struct.iter_unpack("<4Q128s",(d/"frames.bin").read_bytes()[:h[1]*160]))
    w=list(struct.iter_unpack("<QHB5x",(d/"bus.bin").read_bytes()[:h[8]*16]))
    ts=[x[0] for x in w]
    def active(x):
        z=x[4][0x4b]
        return bool(z&3 and z&12 and not x[4][0x43]&128)
    for i,(x,y) in enumerate(zip(r,r[1:])):
        if not (active(x) and active(y)):
            continue
        lo,hi=x[0],y[0]
        bus=[(q-lo,ad,val) for q,ad,val in w[bisect.bisect_left(ts,lo):bisect.bisect_left(ts,hi)]]
        over=next(q for q,ad,val in bus if ad==0x296 and val==37)
        first=next(q for q,ad,val in bus if q>over and ad==2)
        deadline=(260*228-1-x[3])//3*3
        lines=(hi-lo)//228
        predicted=(first+x[3])//228+3
        counts[group,d.parent.name][lines]+=1
        if predicted!=lines:
            errors.append((d.name,i,predicted,lines))
        if lines!=262:
            print("FAIL",group,d.parent.name,d.name,i,lines,"overscan_c",(first-over)//3,"late_c",(first-deadline)//3)
for k,v in sorted(counts.items()):
    print(k,dict(v))
print("prediction_mismatches",errors)
assert not errors
