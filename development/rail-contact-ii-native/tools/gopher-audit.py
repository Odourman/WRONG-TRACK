from pathlib import Path
import collections as C,json, hashlib
root=Path(__file__).parent
out={}
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
for t in sorted(Path('arc/inputs').glob('*.tape')):
 name=t.stem
 a,b=[root/f'GO-{v}-{name}.tsv' for v in ['REF','A']]
 ja,jb=[p.with_suffix('.log.json') for p in (a,b)]
 if not all(p.is_file() and p.stat().st_size for p in (ja,jb)):continue
 j1,j2=[json.loads(p.read_text()) for p in (ja,jb)]
 assert j1==j2 and j2['frames']==t.stat().st_size//2,(name,j1,j2)
 assert sha(a)==sha(b)
 assert sha(a.with_suffix('.tsv.tia'))==sha(b.with_suffix('.tsv.tia'))
 cases=C.Counter();witness={}; prior=None;sizes=C.Counter()
 for l in b.open():
  ff,lines,z=l.split();r=bytes.fromhex(z);f=int(ff)
  if f<5:continue
  assert lines=='262'
  if (r[75]&3) and (r[75]&12):
   p0,p1=[tuple(r[o:o+3]) for o in (81,84)]
   x,y,d=p0;u,v,e=p1
   if d<4 and e<4:
    g=None
    if x==u and y==v:g='same_xy_same_heading' if d==e else 'same_xy_diff_heading'
    elif abs(x-u)<8 and abs(y-v)<4:g='partial_overlap'
    if g:
     cases[g]+=1;witness.setdefault(g,f);witness[g+'_last']=f
     if g=='same_xy_same_heading' and prior and prior[0]==f-1 and prior[1]==g:
      cases['fair_bit_alternation' if bool(prior[2]&0x80)!=bool(r[68]&0x80) else 'fair_bit_stable']+=1
    prior=(f,g,r[68])
   raw= (r[67]&24)//8+(r[68]&24)//8+3-((r[74]>>4)&7).bit_count()
   sizes[raw]+=1
   if raw==9:witness.setdefault('nine',f)
 # Old generic guard_errors counters are not applicable (it examined live $EF..$F3).
 j2.pop('guard_errors',None)
 out[name]=dict(frame_count=j2['frames'],ram_and_timing_equal=True,register_audio_equal=True,max_stack=j2['stack'],overscan_intim=j2['overscan_initial_intim'],vblank_intim=j2['vblank_initial_intim'],raster=j2['scanlines'],baseline_reference_and_candidate_sha256=sha(a),sound_register_sha256=sha(a.with_suffix('.tsv.tia')),overlap=cases,cart_occupancy=sizes,witness=witness)
print(json.dumps(out,indent=2))
