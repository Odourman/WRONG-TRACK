from pathlib import Path
from collections import Counter
import gzip,zipfile,json,sys
out=Path(sys.argv[1]); H=Path('../wt-motion-v/delivery/WRONG_TRACK_RALS_V_EVIDENS.zip')
P={}
with zipfile.ZipFile(H) as z:
 for p in sorted(out.glob('*.json')):
  r=p.stem;k=f'native-candidates/G_MITT_GL_KNUT.{r}'
  d=json.loads(p.read_bytes()); c={}; samples={}
  for em,f,g in [('gopher',k+'.tsv.gz',out/f'{r}.tsv'),('stella',k+'.stella.ram.tsv.gz',out/f'{r}.stella/ram.tsv')]:
   L=gzip.decompress(z.read(f)).decode().splitlines();R=g.read_text().splitlines()
   n=Counter();sample=[];memory=Counter();rc={}
   for i,(l,m) in enumerate(zip(L,R,strict=True)):
    if i<5:continue
    ff,h,a=l.split();f2,hh,b=m.split()
    assert int(ff)==int(f2)==i
    x,y=bytes.fromhex(a),bytes.fromhex(b)
    dif=[(128+j,u,v) for j,(u,v) in enumerate(zip(x,y)) if u!=v]
    game=[(j,u,v) for j,u,v in dif if 0xb9<=j<=0xd8 and j!=0xc6]
    n['mature']+=1;n['raster_diffs']+=h!=hh;n['game_state_outside_render_flags_diff']+=bool(game)
    n['render_flag_diff']+=x[0x46]!=y[0x46]
    n['stack_canary_f4_invalid']+=y[0x74]==0 # F4 is a pool byte, collected but not used as a guard
    n['max_load_nine_two']+=bool((x[75]&3) and (x[75]&12) and not x[75]&48 and ((x[67]>>3&3)+(x[68]>>3&3)+3-(x[74]>>4&7).bit_count())==9)
    memory.update(j for j,_,_ in dif)
    if (game or h!=hh) and len(sample)<16:sample.append((i,h,hh,game))
   n.pop('stack_canary_f4_invalid')
   c[em]=dict(n);samples[em]={'first_game_or_raster_differences':sample,'differing_addresses':{hex(j):u for j,u in sorted(memory.items())}}
  Q=gzip.decompress(z.read(k+'.tsv.tia.gz')).decode().splitlines(); W=(out/f'{r}.tsv.tia').read_text().splitlines()
  audio=[(i,u,v) for i,(u,v) in enumerate(zip(Q,W)) if u.split()[:5]!=v.split()[:5]]
  base_motion=gzip.decompress(z.read(k+'.gopher.log.gz')).decode().splitlines(); dual_motion=(out/f'{r}.log').read_text().splitlines()
  def motion(rows):
   for l in rows:
    a=l.split()
    if a[0]=='MOTION':yield int(a[1]),tuple(bytes.fromhex(t) for t in a[5:8])
  A=dict(motion(base_motion));B=dict(motion(dual_motion));rec={'left':[],'right':[]}
  for i in sorted(set(A)&set(B)):
   e,l,r2=A[i];ee,ll,rr=B[i]
   if e!=ee or e[:2]!=bytes((29,37)):continue
   if l[1] in (0x80,0xc0) and ll[1]==l[1]&0x7f and l[:1]+l[2:]==ll[:1]+ll[2:] and r2==rr:rec['left'].append(i)
   if r2[1] in (0x80,0xc0) and rr[1]==r2[1]&0x7f and r2[:1]+r2[2:]==rr[:1]+rr[2:] and l==ll:rec['right'].append(i)
  P[r]={'native':c,'stack':d['stack'],'audio_ref_writes':len(Q),'audio_new_writes':len(W),'audio_differences':len(audio),'audio_first_differences':audio[:6],'raster':d['scanlines'],'memory':samples,'exact_dual_removal_witness':rec}
Path('cp4/'+Path(sys.argv[1]).name+'-full.json').write_text(json.dumps(P,indent=2))
for r,k in P.items():print(r,k['native'],k['audio_differences'],k['raster'],[(w,len(d)) for w,d in k['exact_dual_removal_witness'].items()],k['memory']['gopher']['first_game_or_raster_differences'][:1])
