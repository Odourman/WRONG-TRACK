#!/usr/bin/env python3
"""Portable reproduction of VERIFICATION II's executed independent RGB checks.

This version reads the verified complete ZIP directly and uses fresh DASM
bank*.sym files (pass --symbols). The original local run additionally exported
anomaly PNGs and per-frame CSVs; this reconstruction writes per-frame CSVs and
JSON totals. It has not itself been rerun. No ROM execution or modification.
Requires Python 3 and NumPy.
"""
import argparse, csv, gzip, hashlib, io, json, zipfile
from pathlib import Path
from collections import Counter
import numpy as np

p=argparse.ArgumentParser()
p.add_argument('archive',type=Path)
p.add_argument('symbols',type=Path,help='directory containing independently rebuilt bank0.sym..bank3.sym')
p.add_argument('capture',choices=['romiii','romiv','romv','longplay'])
p.add_argument('output',type=Path)
a=p.parse_args()
a.output.mkdir(parents=True,exist_ok=True)
z=zipfile.ZipFile(a.archive)
name=a.capture
policy='expert' if name=='longplay' else 'directed'
with z.open(f'verification/{name}/{policy}.csv.gz') as f:
    rows=[{k:int(v) for k,v in t.items()} for t in csv.DictReader(io.TextIOWrapper(gzip.GzipFile(fileobj=f),encoding='utf-8'))]
rendered=[rows[0]]+rows[:-1]
rom=z.read('release/WRONG_TRACK_ROMDEV_V_NTSC.bin')
assert len(rom)==16384 and hashlib.sha256(rom).hexdigest()=='c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72'
syms=[]
for j in range(4):
    s={}
    for line in (a.symbols/f'bank{j}.sym').read_text().splitlines():
        f=line.split()
        if len(f)>=2:
            try:s[f[0]]=int(f[1],16)
            except ValueError:pass
    syms.append(s)
def data(bank,label,count,offset=0):
    pos=bank*4096+syms[bank][label]-0xf000+offset
    return rom[pos:pos+count]
def pf(bank):
    d=np.array([list(data(bank,f'Rail{i}',48)) for i in range(6)],dtype='u1').T
    p=[]
    for off in [0,3]:
        p += [((d[:,off]>>i)&1) for i in range(4,8)]+[((d[:,off+1]>>i)&1) for i in range(7,-1,-1)]+[((d[:,off+2]>>i)&1) for i in range(8)]
    return np.array(p).T.repeat(4,axis=0).repeat(4,axis=1).astype(bool)
maps=np.stack([pf(b)[20:172] for b in range(4)])
assert not maps[:,:,0].any()
assert (maps[0]!=maps[1]).any()
mut=maps[0].copy()
mut[tuple(np.argwhere(mut)[100])]=False
assert (mut!=maps[0]).sum()==1
E=(255<<16)|(255<<8)|41
W=(72<<16)|(212<<8)|72
shapes={s:np.unpackbits(np.frombuffer(data(0,s,6 if s!='ShapeM' else 2,48),dtype='u1')[:,None],axis=1).astype(bool) for s in ('Shape0','Shape0V','Shape1','ShapeM')}
def coord(t,i):
    c=t[f'h{i}']; target=t['dest'] if i==0 else t[f'h{i-1}']
    d=target-c; phase=t['phase']; x=4+8*(c&15); y=4*(c>>4)-1
    if d==1:x+=phase
    elif d==-1:x-=phase
    elif d==16:y+=phase//2
    elif d==-16:y-=phase//2
    return x,y,d
def objects(t):
    x,y,d=coord(t,0);wide=abs(d)==1
    shape=shapes['Shape0' if wide else 'Shape0V'];shape=shape[:,::-1] if d==-1 else shape
    yield ('P0',x-3 if wide else x,12+4*y,shape.repeat(4,axis=0),E)
    cargo=t['cargo']; straight=cargo>0 and wide and all(t[f'h{i-1}']-t[f'h{i}']==d for i in range(1,2*cargo+1))
    for i in range(1,cargo+1):
        x,y,_=coord(t,2*i)
        if i==1 or straight:yield (f'P1_{i}',x,12+4*y,shapes['Shape1'].repeat(4,axis=0),W)
        else:yield (f'M{i-2}',x,13+4*y,np.ones((8,8),bool),E if i==2 else W)
cnt=Counter(); digest=hashlib.sha256(); trans=[]
with z.open(f'verification/{name}.rgb') as raw, (a.output/f'{name}_frames.csv').open('w',newline='') as cf:
    w=csv.writer(cf)
    w.writerow(['capture_index','render_screen','render_level','reported_bank','expected_bank','map_missing_pixels','map_excess_not_train','engine_hud','wagon_hud','sprite_missing_map','sprite_excess_map','transition'])
    for base in range(0,len(rows),128):
        m=min(128,len(rows)-base); b=raw.read(m*107520)
        assert len(b)==m*107520; digest.update(b)
        ar=np.frombuffer(b,dtype='u1').reshape(m,224,160,3)
        rgb=(ar[...,0].astype(np.uint32)<<16)|(ar[...,1].astype(np.uint32)<<8)|ar[...,2].astype(np.uint32)
        mp=rgb[:,32:184]; fore=mp!=mp[:,:,:1]
        for j,t in enumerate(rendered[base:base+m]):
            i=base+j; active=t['screen']==1
            bank=(t['level']-1)%2 if active else 3 if t['screen']==0 else 2
            transition=i>0 and any(t[k]!=rendered[i-1][k] for k in ('screen','level','bank'))
            cnt['frames']+=1;cnt['active' if active else 'title' if t['screen']==0 else 'game_over']+=1
            cnt['transition_frames']+=transition
            ex=maps[bank];fo=fore[j];miss=int((ex&~fo).sum());extra=fo&~ex
            train=np.zeros((224,160),bool);sm=0
            eng=rgb[j]==E;wag=rgb[j]==W
            if active and name!='romiii':
                for key,x,y,mask,col in objects(t):
                    yy,xx=np.where(mask);yy+=y;xx+=x
                    ok=(yy>=0)&(yy<224)&(xx>=0)&(xx<160);yy=yy[ok];xx=xx[ok]
                    train[yy,xx]=True;ing=(yy>=32)&(yy<184)
                    bad=int((rgb[j,yy[ing],xx[ing]]!=col).sum())
                    sm+=bad;cnt['sprite_pixels_expected_in_map']+=int(ing.sum())
                    cnt['sprite_pixels_missing_in_map']+=bad
                    cnt['nominal_sprite_pixels_clipped_below_map']+=int((yy>=184).sum())
            hud_e=int(eng[:36].sum()+eng[184:].sum()) if active else 0
            hud_w=int(wag[:36].sum()+wag[184:].sum()) if active else 0
            extra_map=int((extra&~(eng[32:184]|wag[32:184])).sum()) if active and name!='romiii' else int(extra.sum())
            stray=int(((eng|wag)[32:184]&~train[32:184]).sum()) if active and name!='romiii' else 0
            if active:
                cnt['map_missing_pixels']+=miss
                cnt['map_extra_nontrain_pixels']+=extra_map
                cnt['active_frames_map_mismatch']+=bool(miss+extra_map)
                cnt['active_frames_map_mismatch_gt256']+=miss+extra_map>256
                cnt['active_frames_missing_rail_gt256']+=miss>256
                cnt['invalid_active_bank_frames']+=t['bank'] in (2,3)
                cnt['engine_hud_pixels']+=hud_e;cnt['wagon_hud_pixels']+=hud_w
                cnt['engine_hud_frames']+=bool(hud_e);cnt['wagon_hud_frames']+=bool(hud_w)
                cnt['sprite_excess_map_pixels']+=stray;cnt['sprite_excess_map_frames']+=bool(stray)
                cnt['sprite_missing_map_frames']+=bool(sm)
            else:cnt['menu_frames_map_mismatch']+=bool(miss+extra_map)
            if transition:trans.append({'index':i,'screen':t['screen'],'level':t['level'],'missing':miss,'extra':extra_map,'hud_e':hud_e,'hud_w':hud_w,'sprite_missing':sm,'sprite_extra':stray})
            w.writerow([i,t['screen'],t['level'],t['bank'],bank,miss,extra_map,hud_e,hud_w,sm,stray,int(transition)])
    assert not raw.read(1)
result={'capture':name,'frames':len(rows),'raw_sha256':digest.hexdigest(),'counts':dict(cnt),'transitions':trans,'limitation':'III train masks not reconstructed; only missing rail geometry is a clean negative metric. Pixel checks cannot distinguish objects that share RGB; not a new emulator run.'}
(a.output/f'{name}_independent.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
