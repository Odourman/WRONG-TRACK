#!/usr/bin/env python3
"""A1 exact source/ROM delta and targeted runtime audit."""
import csv,gzip,hashlib,json,re,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
R=Path('lab/railway_a1')
A=Path('lab/railway_graphics_i/A')
VI=Path('production/romdev_vi/checkpoints/B_STEAM_ENGINE/ROMDEV_VI_B_NTSC.bin')
P=Path('out')
def sha(b):return hashlib.sha256(b).hexdigest()
def data(p):return p.read_bytes()
def audit_build():
    a=data(A/'WRONG_TRACK_RAIL_A_NTSC.bin'); vi=data(VI); b=data(R/'WRONG_TRACK_RAIL_A1_NTSC.bin')
    assert len(a)==len(b)==len(vi)==16384
    assert sha(a)=='6e215a26df58a719d1d6adad6e70ea3296c1cb0ae878eef1ff91d30cdbafb014'
    assert sha(vi)=='c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004'
    assert [(i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y]==[(6717,255,243)]
    assert a[6717]^b[6717]==12 and (b[6717]&12)==(vi[6717]&12)
    sa=(A/'tables.inc').read_text(); sb=(R/'tables.inc').read_text()
    pos=sa.index('IF BANK = 1'); start=sa.index('Rail1:',pos); end=sa.index('Rail2:',start)
    matches=list(re.finditer(r'\$[0-9a-fA-F]{2}',sa[start:end])); assert len(matches)==48
    m=matches[13]; i=start+m.start(); j=start+m.end()
    assert sa[i:j]=='$ff' and sb==sa[:i]+'$f3'+sa[j:]
    for n,expected in [('VI',vi),('A',a),('A1',b)]:
        assert data(P/n/'rom.bin')==expected
    result={'rom_bytes':16384,'mapper':'F6','region':'NTSC','cartridge_ram':0,'A_sha256':sha(a),'VI_sha256':sha(vi),'A1_sha256':sha(b),'offset_decimal':6717,'offset_hex':'0x1A3D','bank':1,'bank_offset_hex':'0xA3D','table':'Rail1','row':13,'columns':[8,9],'A_byte':'FF','A1_byte':'F3','VI_byte':'92','xor_mask':'0C','changed_bytes':1,'changed_bits':2,'source_token_changes':1}
    (P/'delta.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
def audit_runtime():
    reports={n:json.loads((P/n/'directed.json').read_text()) for n in ('VI','A','A1')}
    raw={}
    for n,d in reports.items():
        assert d['active_frames']==2000 and d['all_raster_histogram']=={'262':2000+d['screen_frames']}
        assert d['tia_boundary_timing_pass'] and d['min_sp']>=250
        for k,v in d.items():
            if k.endswith('_errors') or k=='clipped_sprite_pixels':assert v==0,(n,k,v)
        for f in ('directed.inputs.bin','audio.u8'):assert data(P/n/f)==data(P/'VI'/f),(n,f)
        assert gzip.decompress(data(P/n/'directed.csv.gz'))==gzip.decompress(data(P/'VI'/'directed.csv.gz'))
        raw[n]=np.memmap(P/n/'capture.rgb',dtype=np.uint8,mode='r').reshape(-1,224,160,3)
    with gzip.open(P/'VI'/'directed.csv.gz','rt') as f: rows=list(csv.DictReader(f))
    assert all(len(x)==len(rows) for x in raw.values())
    rect=(slice(64,68),slice(32,40))
    changed_frames=changed_pixels=0; candidates=[]
    for i,r in enumerate(rows):
        a,b,v=raw['A'][i],raw['A1'][i],raw['VI'][i]
        diff=np.any(a!=b,axis=2); expected=np.zeros_like(diff)
        # Compare actual pixels, including transition frames. The only possible
        # A1 effect is the intersection of A-vs-VI difference and authorized ROI.
        expected[rect]=np.any(a[rect]!=v[rect],axis=2)
        assert np.array_equal(diff,expected),(i,r,int(diff.sum()),int(expected.sum()))
        assert np.array_equal(b[rect],v[rect]),i
        if diff.any():
            changed_frames+=1;changed_pixels+=int(diff.sum())
            if r['screen']=='1' and r['bank']=='1' and i>0 and rows[i-1]['bank']=='1':candidates.append(i)
    assert changed_frames>0 and candidates
    i=1898 if 1898 in candidates else candidates[len(candidates)//2]
    canvas=Image.new('RGB',(3*640,920),'#101010'); draw=ImageDraw.Draw(canvas)
    for k,n in enumerate(('VI','A','A1')):
        im=Image.fromarray(np.array(raw[n][i]));im.save(P/f'{n}-frame-{i}-lossless.png')
        canvas.paste(im.resize((640,896),Image.Resampling.NEAREST),(k*640,24));draw.text((k*640+8,5),f'{n} | frame {i}',fill='white')
    canvas.save(P/'VI-A-A1-comparison.png')
    result={'active_frames_per_rom':2000,'captured_frames_per_rom':len(rows),'all_traces_identical':True,'audio_identical':True,'audio_sha256':sha(data(P/'A1'/'audio.u8')),'input_sha256':sha(data(P/'A1'/'directed.inputs.bin')),'changed_frames':changed_frames,'changed_pixels':changed_pixels,'unexpected_pixels':0,'missing_expected_pixels':0,'roi':{'x':[32,39],'y':[64,67]},'comparison_frame':i,'reports':reports}
    (P/'runtime.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='reports'},indent=2))
if __name__=='__main__': {'build':audit_build,'runtime':audit_runtime}[sys.argv[1]]()
