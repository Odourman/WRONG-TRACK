import sys,json,collections,numpy as np
from pathlib import Path
R=Path(__file__).parent; B=R/'base'; E=R/'evidence'; sys.path.insert(0,str(B/'final/references'));import analyze
D=np.dtype([('t','<u8'),('a','<u2'),('v','u1'),('pad','V5')]); AD=np.dtype([('t','<u8'),('x','u1'),('y','u1'),('pad','V6')])
def cut(w,lo,hi):return w[np.searchsorted(w['t'],lo):np.searchsorted(w['t'],hi)]
def seq(arr,lo,hi,regs=None,relative=True):
 return [(int(q['t'])-lo if relative else 0,int(q['a']),int(q['v'])) for q in cut(arr,lo,hi) if regs is None or int(q['a']) in regs]
def compare(a,b):
 c=collections.Counter(); bad=[]; bound=collections.defaultdict(list);dif=collections.Counter()
 ag=analyze.epochs(a)[2];bg=analyze.epochs(b)[2];ap=np.fromfile(a/'pixels.bin',dtype=np.uint8);bp=np.fromfile(b/'pixels.bin',dtype=np.uint8);aw=np.fromfile(a/'bus.bin',dtype=D);bw=np.fromfile(b/'bus.bin',dtype=D);aa=np.fromfile(a/'audio.bin',dtype=AD);ba=np.fromfile(b/'audio.bin',dtype=AD)
 c['groups_a']=len(ag);c['groups_b']=len(bg)
 for i,(x,y) in enumerate(zip(ag,bg)):
  if not x['over'] or not y['over'] or not x['blank'] or not y['blank']:c['unmatched']+=1;continue
  # Test phase and render consumer persistent bytes, exclude side bit only if allowed. W fixtures all A.
  xb=x['blank'][1];yb=y['blank'][1];pers=list(range(0x39,0x46))+list(range(0x47,0x51));pd=[k for k in pers if xb[k]!=yb[k]]
  if pd: c['unmatched_persistent']+=1;bad.append([i,'persistent',[(hex(k+128),xb[k],yb[k]) for k in pd]]);continue
  if xb[:0x39]!=yb[:0x39]: c['unmatched_masks']+=1;bad.append([i,'mask']);continue
  c['matched']+=1
  st=x['over'][0]-72-164*228;ct=y['over'][0]-72-164*228
  orig=ap[st:st+136*228].reshape(136,228);actual=bp[ct:ct+136*228].reshape(136,228);diff=orig[:,67:227]!=actual[:,67:227]
  c['board_pixels']+=136*160;c['wrong_board']+=int(diff.sum());c['exact_board']+=not diff.any()
  c['pre_raw_equal']+=np.array_equal(ap[x['reload'][0]:st],bp[y['reload'][0]:ct]);c['post_raw_equal']+=np.array_equal(ap[st+136*228:x['over'][0]],bp[ct+136*228:y['over'][0]])
  regs=[0x10,0x11,0x20,0x21,0x2a,0x0b,0x0c,0x04,0x05,0x06,0x07]
  c['prepos_equal']+=seq(aw,x['reload'][0],st,regs)==seq(bw,y['reload'][0],ct,regs)
  rg=[2,8,14,15,27,28];s1=seq(aw,st,st+136*228,rg);s2=seq(bw,ct,ct+136*228,rg)
  c['board_TIA_tuples']+=len(s1);c['board_TIA_exact']+=s1==s2
  if s1!=s2: bad.append([i,'TIA',len(s1),len(s2)])
  if diff.any():bad.append([i,'board',int(diff.sum())])
  # aligned interval reload44 to reload37 (not whole frame; includes all actual channel samples here)
  aq=cut(aa,x['reload'][0],x['over'][0]);bq=cut(ba,y['reload'][0],y['over'][0]);c['audio_value_equal']+=np.array_equal(aq[['x','y']],bq[['x','y']]);c['audio_samples']+=len(aq)
  for yy in range(28,164):
   t=ct+(yy-28)*228;row=cut(bw,t,t+228);ws=[int(q['t'])-t for q in row if q['a']==2];c['board_rows']+=1;c['one_WSYNC']+=len(ws)==1
   for q in row:
    if int(q['a']) in rg:bound[f'{yy%2}/{hex(int(q["a"]))}'].append(int(q['t'])-t)
  for j,k in enumerate(xb):
   if k!=yb[j]:dif[hex(128+j)]+=1
 return dict(c),bad,{k:[min(v),max(v),len(v)] for k,v in bound.items()},dict(dif)
if __name__=='__main__':
 version=sys.argv[1];total=collections.Counter();out={};allbound={}
 for d in sorted((E/'runs'/version).glob('*')):
  a=B/'runs/W2d'/d.name
  if not (a/'pixels.bin').exists():continue
  c,bad,bound,ram=compare(a,d);total.update(c);out[d.name]={'counts':c,'bad':bad,'bounds':bound,'ram_diff':ram}
  for k,v in bound.items():
   if k in allbound:allbound[k]=[min(allbound[k][0],v[0]),max(allbound[k][1],v[1]),allbound[k][2]+v[2]]
   else:allbound[k]=v
 result={'total':dict(total),'bounds':allbound,'fixtures':out};(E/f'{version}_matched.json').write_text(json.dumps(result,indent=2));print(json.dumps({'total':dict(total),'bounds':allbound,'bad':[(k,v['bad'][:3]) for k,v in out.items() if v['bad']]},indent=2))
